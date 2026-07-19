"""
app.py
------
MindPulse - AI-Powered Mental Wellness Monitoring System
A Flask web application that lets a user log short daily check-ins,
uses a trained ML model + a lexicon-based sentiment scorer to detect
their emotional state, stores the history, and shows a simple trend
dashboard with supportive (non-clinical) recommendations.

Run:
    python app.py
Then open http://127.0.0.1:5000 in your browser.
"""

import os
import joblib
from flask import Flask, render_template, request, redirect, url_for, session, jsonify

from utils import db
from utils.sentiment import score_text, sentiment_label
from utils.recommendations import get_tips, risk_flag, CRISIS_NOTE

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model", "mood_classifier.joblib")

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key-change-me")

# Load the trained model once at startup.
if not os.path.exists(MODEL_PATH):
    raise RuntimeError(
        "Model file not found. Please run `python model/train_model.py` first "
        "(see README.md)."
    )
model = joblib.load(MODEL_PATH)

db.init_db()


def predict_mood(text: str):
    proba = model.predict_proba([text])[0]
    classes = model.classes_
    best_idx = proba.argmax()
    return classes[best_idx], float(proba[best_idx])


@app.route("/", methods=["GET"])
def home():
    if "username" not in session:
        return redirect(url_for("login"))
    return redirect(url_for("checkin"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        if username:
            session["username"] = username
            return redirect(url_for("checkin"))
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("login"))


@app.route("/checkin", methods=["GET", "POST"])
def checkin():
    if "username" not in session:
        return redirect(url_for("login"))

    result = None
    if request.method == "POST":
        text = request.form.get("entry_text", "").strip()
        if text:
            mood, confidence = predict_mood(text)
            sscore = score_text(text)
            db.add_entry(session["username"], text, mood, confidence, sscore)
            result = {
                "mood": mood,
                "confidence": round(confidence * 100, 1),
                "sentiment_score": sscore,
                "sentiment_label": sentiment_label(sscore),
                "tips": get_tips(mood),
            }

    entries = db.get_entries(session["username"], limit=10)
    return render_template("checkin.html", result=result, entries=entries, username=session["username"])


@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        return redirect(url_for("login"))

    entries = db.get_entries(session["username"], limit=200)
    entries_chrono = list(reversed(entries))  # oldest -> newest for charts

    moods_only = [e["mood"] for e in entries_chrono]
    flagged = risk_flag(moods_only)

    mood_counts = {}
    for e in entries_chrono:
        mood_counts[e["mood"]] = mood_counts.get(e["mood"], 0) + 1

    chart_labels = [e["created_at"][:16].replace("T", " ") for e in entries_chrono]
    chart_scores = [e["sentiment_score"] for e in entries_chrono]

    return render_template(
        "dashboard.html",
        username=session["username"],
        entries=entries_chrono,
        mood_counts=mood_counts,
        chart_labels=chart_labels,
        chart_scores=chart_scores,
        flagged=flagged,
        crisis_note=CRISIS_NOTE,
    )


@app.route("/api/predict", methods=["POST"])
def api_predict():
    """Simple JSON API endpoint, handy for testing or integrating the
    model with another frontend."""
    data = request.get_json(force=True, silent=True) or {}
    text = data.get("text", "").strip()
    if not text:
        return jsonify({"error": "text field is required"}), 400

    mood, confidence = predict_mood(text)
    sscore = score_text(text)
    return jsonify({
        "mood": mood,
        "confidence": round(confidence, 4),
        "sentiment_score": sscore,
        "sentiment_label": sentiment_label(sscore),
        "tips": get_tips(mood),
    })


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
