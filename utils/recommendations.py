"""
recommendations.py
-------------------
Simple rule-based recommendation engine that maps a detected mood to a
set of supportive, general-wellness suggestions. This is NOT medical
advice - see the disclaimer in the README and in the app footer.
"""

TIPS = {
    "Happy": [
        "Keep a note of what made today good - it helps on harder days.",
        "Share your good mood with a friend or family member.",
        "Consider journaling what contributed to this positive feeling.",
    ],
    "Sad": [
        "Try reaching out to someone you trust and talk about how you feel.",
        "A short walk outside or some sunlight can gently lift your mood.",
        "Be kind to yourself - low days are normal and temporary.",
    ],
    "Anxious": [
        "Try a slow breathing exercise: inhale for 4s, hold 4s, exhale 6s.",
        "Ground yourself by naming 5 things you can see, 4 you can touch.",
        "Write down what's worrying you - it can make it feel more manageable.",
    ],
    "Stressed": [
        "Break your tasks into smaller steps and tackle one at a time.",
        "Take a 5-10 minute break away from your screen.",
        "Consider whether anything on your list can be delayed or delegated.",
    ],
    "Angry": [
        "Step away from the situation for a few minutes before reacting.",
        "Try some physical movement (stretching, a short walk) to release tension.",
        "Write down what triggered this feeling to reflect on later.",
    ],
    "Neutral": [
        "A steady day is a good time to plan something you enjoy.",
        "Consider a quick check-in with yourself: how are you really feeling?",
    ],
}

CRISIS_NOTE = (
    "If you are having thoughts of self-harm or feel unsafe, please reach "
    "out to a mental health professional or a local emergency/helpline "
    "immediately. This app is an educational project and is not a "
    "substitute for professional care."
)


def get_tips(mood: str):
    return TIPS.get(mood, TIPS["Neutral"])


def risk_flag(recent_moods, negative_moods=("Sad", "Anxious", "Stressed", "Angry"), threshold=4):
    """Very simple heuristic: flag if the last N entries are mostly
    negative moods, so the UI can nudge the user to consider extra
    support. This is a coarse heuristic for demo purposes only."""
    if len(recent_moods) < threshold:
        return False
    last_n = recent_moods[-threshold:]
    negative_count = sum(1 for m in last_n if m in negative_moods)
    return negative_count >= threshold - 1
