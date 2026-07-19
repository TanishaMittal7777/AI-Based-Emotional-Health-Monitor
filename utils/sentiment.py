"""
sentiment.py
------------
A small, dependency-free lexicon-based sentiment scorer. It complements
the ML mood classifier by giving a numeric polarity score in the range
[-1.0, 1.0], which is used for trend charts on the dashboard.

This is intentionally simple (no downloads / internet access required)
so the project can run fully offline.
"""

import re

POSITIVE_WORDS = {
    "good", "great", "happy", "joy", "joyful", "excited", "grateful",
    "content", "calm", "relaxed", "peaceful", "proud", "love", "loved",
    "amazing", "wonderful", "cheerful", "motivated", "energetic", "blessed",
    "thrilled", "confident", "hopeful", "optimistic", "fine", "better",
    "smile", "smiling", "laugh", "laughed", "success", "enjoy", "enjoyed",
}

NEGATIVE_WORDS = {
    "sad", "down", "low", "cry", "crying", "empty", "lonely", "hopeless",
    "depressed", "anxious", "worried", "worry", "nervous", "panic",
    "panicked", "scared", "afraid", "stressed", "overwhelmed", "burnt",
    "exhausted", "tired", "angry", "furious", "mad", "irritated",
    "annoyed", "frustrated", "resentful", "hate", "hurt", "pain",
    "upset", "restless", "dread", "fear", "fail", "failing", "failed",
    "disappointed", "alone", "hopelessness", "worthless", "numb",
}

INTENSIFIERS = {"very", "extremely", "really", "so", "completely", "totally"}
NEGATIONS = {"not", "no", "never", "n't", "cannot", "can't", "isn't", "don't"}

_word_re = re.compile(r"[a-zA-Z']+")


def score_text(text: str) -> float:
    """Return a sentiment polarity score between -1.0 (very negative)
    and 1.0 (very positive) for the given text."""
    if not text or not text.strip():
        return 0.0

    words = [w.lower() for w in _word_re.findall(text)]
    if not words:
        return 0.0

    score = 0
    negate_next = False
    intensify_next = False

    for word in words:
        if word in NEGATIONS:
            negate_next = True
            continue
        if word in INTENSIFIERS:
            intensify_next = True
            continue

        value = 0
        if word in POSITIVE_WORDS:
            value = 1
        elif word in NEGATIVE_WORDS:
            value = -1

        if value != 0:
            if negate_next:
                value *= -1
            if intensify_next:
                value *= 1.5
            score += value

        negate_next = False
        intensify_next = False

    # Normalize by the number of words examined (with a floor to
    # avoid huge swings on very short text) then clip to [-1, 1].
    normalized = score / max(6, len(words))
    return max(-1.0, min(1.0, round(normalized, 3)))


def sentiment_label(score: float) -> str:
    if score >= 0.15:
        return "Positive"
    if score <= -0.15:
        return "Negative"
    return "Neutral"
