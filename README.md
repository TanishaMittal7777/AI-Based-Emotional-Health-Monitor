# 🌿 MindPulse — AI-Powered Mental Wellness Monitoring System

MindPulse is a web app that lets a person log short daily "check-ins" in
plain text. A machine-learning model reads the emotional tone of the entry,
classifies it into a mood category, tracks it over time, and shows a simple
trend dashboard with supportive, non-clinical suggestions.

Built as a Generative AI / Machine Learning course project.

> ⚠️ **Disclaimer:** MindPulse is an academic/educational project. It is
> **not** a medical device and does not diagnose or treat any condition. If
> you or someone you know is in crisis, please contact a licensed mental
> health professional or your local emergency/helpline services.

---

## ✨ Features

- **Free-text daily check-ins** — write a few sentences about your day.
- **AI mood classification** — a TF-IDF + Logistic Regression model
  (scikit-learn) predicts one of 6 emotional states: `Happy`, `Sad`,
  `Anxious`, `Stressed`, `Angry`, `Neutral`, with a confidence score.
- **Lexicon-based sentiment scoring** — an independent polarity score
  (-1 to +1) used to plot mood trends over time.
- **Personal dashboard** — line chart of sentiment over time + doughnut
  chart of mood distribution (Chart.js), plus a full entry history table.
- **Gentle recommendations** — rule-based, mood-specific coping tips shown
  after every check-in.
- **Simple risk heuristic** — flags the dashboard with a supportive banner
  if recent entries trend negative for several check-ins in a row.
- **Local & private** — all data is stored in a local SQLite database; no
  external services or accounts required.
- **REST API endpoint** (`/api/predict`) for testing the model directly or
  wiring it into another frontend.

---

## 🧠 Tech Stack

| Layer              | Technology                                   |
|---------------------|-----------------------------------------------|
| Backend framework   | Python 3, Flask                               |
| Machine learning     | scikit-learn (TF-IDF Vectorizer + Logistic Regression) |
| Data handling        | pandas, joblib (model persistence)            |
| Sentiment scoring    | Custom lexicon-based scorer (pure Python, no external NLP downloads) |
| Database             | SQLite (via Python's built-in `sqlite3`)      |
| Frontend             | HTML5, CSS3 (custom, no framework), Jinja2 templates |
| Charts               | Chart.js (CDN)                                |
| Fonts                | Google Fonts — Fraunces & Work Sans           |

---

## 📁 Project Structure

```
mindpulse-ai-wellness-monitor/
├── app.py                      # Flask application (routes, API)
├── requirements.txt            # Python dependencies
├── model/
│   ├── generate_dataset.py     # Builds the labeled training dataset
│   ├── train_model.py          # Trains and saves the ML model
│   ├── dataset.csv             # Generated training data (created by script)
│   └── mood_classifier.joblib  # Trained model (created by script)
├── utils/
│   ├── sentiment.py            # Lexicon-based sentiment scorer
│   ├── recommendations.py      # Mood -> wellness tips + risk heuristic
│   └── db.py                   # SQLite helper functions
├── templates/                  # Jinja2 HTML templates
│   ├── base.html
│   ├── login.html
│   ├── checkin.html
│   └── dashboard.html
├── static/
│   └── style.css               # App styling
├── data/                       # SQLite DB is created here at runtime
└── README.md
```

---

## 🚀 How to Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/TanishaMittal7777/mindpulse-ai-wellness-monitor.git
cd mindpulse-ai-wellness-monitor
```

### 2. Create a virtual environment (recommended)
```bash
python3 -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Generate the training data and train the ML model
```bash
python model/generate_dataset.py
python model/train_model.py
```
This creates `model/dataset.csv` and `model/mood_classifier.joblib`.
You should see an accuracy report printed in the terminal.

### 5. Run the app
```bash
python app.py
```

### 6. Open in your browser
```
http://127.0.0.1:5000
```
Enter any name to start a session (no signup needed), then go to
**Check-in** and write a short entry to see the AI's mood prediction.
Visit **Dashboard** after a few entries to see your trend charts.

---

## 🔌 API Usage

You can also query the model directly:

```bash
curl -X POST http://127.0.0.1:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "I feel overwhelmed with all my deadlines this week"}'
```

Response:
```json
{
  "mood": "Stressed",
  "confidence": 0.87,
  "sentiment_score": -0.42,
  "sentiment_label": "Negative",
  "tips": ["Break your tasks into smaller steps...", "..."]
}
```

---

## 🎓 How It Works (Summary)

1. **Dataset** — `model/generate_dataset.py` builds a labeled dataset of
   short journal-style sentences across 6 mood categories.
2. **Training** — `model/train_model.py` vectorizes the text with TF-IDF
   (unigrams + bigrams) and trains a Logistic Regression classifier,
   wrapped in a single scikit-learn `Pipeline` and saved with `joblib`.
3. **Inference** — `app.py` loads the saved pipeline once at startup and
   calls `model.predict_proba()` on each new check-in to get the mood
   label and a confidence score.
4. **Sentiment score** — `utils/sentiment.py` runs an independent,
   dependency-free lexicon scorer to produce a numeric trend value used
   purely for the dashboard's line chart.
5. **Storage** — every check-in (text, mood, confidence, sentiment score,
   timestamp) is saved to a local SQLite database per username.
6. **Recommendations** — `utils/recommendations.py` maps the predicted
   mood to a short list of general wellness tips, and applies a simple
   heuristic to flag a run of negative check-ins on the dashboard.

---

## 🛠️ Possible Future Improvements

- Swap the TF-IDF model for a fine-tuned transformer (e.g. DistilBERT) for
  higher accuracy on more varied, real-world text.
- Add user authentication instead of a name-only session.
- Add voice-note check-ins with speech-to-text.
- Deploy to a cloud host (Render, Railway, PythonAnywhere) with a
  production database (PostgreSQL).

---

## 📄 License

This project is licensed under the MIT License — see [LICENSE](LICENSE).
