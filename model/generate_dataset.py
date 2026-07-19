"""
generate_dataset.py
--------------------
Generates a synthetic but realistic dataset of short journal / check-in
entries labelled with an emotional state. This dataset is used to train
the TF-IDF + Logistic Regression mood classifier used by the app.

Run:
    python model/generate_dataset.py
Produces:
    model/dataset.csv
"""

import csv
import random

random.seed(42)

TEMPLATES = {
    "Happy": [
        "I feel really good today, everything went smoothly.",
        "I am so happy, I finally finished my project on time.",
        "Today was amazing, I spent time with my friends and laughed a lot.",
        "I feel grateful and content with my life right now.",
        "I got a great grade on my exam and I'm thrilled about it.",
        "Feeling super energetic and motivated this morning.",
        "I had a wonderful day, everything felt just right.",
        "I'm proud of myself for completing my goals this week.",
        "Life feels good, I woke up smiling today.",
        "I enjoyed a peaceful walk and felt truly happy.",
        "My family surprised me and I feel loved and joyful.",
        "I aced my presentation and I'm on top of the world.",
        "Spending the weekend with loved ones made me really cheerful.",
        "I feel excited about the new opportunities coming my way.",
        "Everything is falling into place and I feel blessed.",
    ],
    "Sad": [
        "I feel really down today, nothing seems to be going right.",
        "I miss my old friends and it makes me sad.",
        "I feel like crying, everything feels heavy today.",
        "I lost something important to me and I feel empty inside.",
        "I feel lonely even when I'm around people.",
        "Nothing excites me anymore, I just feel low.",
        "I feel like I disappointed everyone around me.",
        "I've been feeling blue for the past few days.",
        "I feel unmotivated and everything feels pointless.",
        "I keep thinking about what went wrong and it hurts.",
        "I feel disconnected from everyone lately.",
        "I cried myself to sleep last night.",
        "I feel like no one understands what I'm going through.",
        "My energy is completely drained and I feel hopeless.",
        "I feel like I'm not good enough no matter what I do.",
    ],
    "Anxious": [
        "I can't stop worrying about my exam tomorrow.",
        "My heart is racing and I feel nervous about the interview.",
        "I feel a constant sense of dread about the future.",
        "I keep overthinking every small decision I make.",
        "I feel restless and can't calm my mind down.",
        "I'm scared something bad is going to happen.",
        "My hands are shaking, I feel really anxious right now.",
        "I feel panicked whenever I think about the deadline.",
        "I can't sleep because my thoughts keep racing.",
        "I feel on edge and can't relax at all today.",
        "I'm worried I will fail and let everyone down.",
        "I feel a tightness in my chest whenever I think about work.",
        "I keep imagining the worst possible outcome.",
        "I feel nervous meeting new people at the event.",
        "My mind won't stop spiraling with worst case scenarios.",
    ],
    "Stressed": [
        "I have so many deadlines and I don't know how I'll manage.",
        "Work has been overwhelming and I feel completely burnt out.",
        "I feel pressured with too many responsibilities at once.",
        "I barely have time to breathe with all these assignments.",
        "I feel exhausted trying to balance everything in my life.",
        "There is too much going on and I can't keep up.",
        "I feel tense all the time because of my workload.",
        "I'm juggling too many things and it's draining me.",
        "I feel like I'm constantly running out of time.",
        "The pressure at my job is becoming too much to handle.",
        "I feel overloaded with tasks and can't focus properly.",
        "My schedule is packed and I feel like I'm falling apart.",
        "I feel stretched thin between studies and family duties.",
        "I can't find a moment to relax with all this pressure.",
        "I feel like I'm about to break from all this stress.",
    ],
    "Angry": [
        "I am so frustrated with how things turned out today.",
        "I feel furious about the way I was treated.",
        "Everything is irritating me today, I just want to scream.",
        "I feel angry that no one listens to me.",
        "I'm mad about the unfair decision that was made.",
        "I feel irritated by every little thing right now.",
        "I got into an argument and I still feel furious.",
        "I feel resentful about how my efforts were ignored.",
        "I'm annoyed that things never go as planned.",
        "I feel like snapping at everyone around me today.",
        "The unfair treatment at work made me really angry.",
        "I feel a burning frustration I can't shake off.",
        "I'm tired of being disrespected and it makes me furious.",
        "I feel enraged about the situation at home.",
        "I can't believe how inconsiderate people were today, I'm livid.",
    ],
    "Neutral": [
        "Today was a normal day, nothing special happened.",
        "I went to work, came back home, and had dinner.",
        "I finished my regular chores and watched some TV.",
        "It was an average day, nothing much to report.",
        "I attended my classes and studied for a couple of hours.",
        "I had a quiet day at home, just relaxing.",
        "Nothing much happened today, just the usual routine.",
        "I completed my tasks and went to bed early.",
        "I had lunch with a coworker and finished my errands.",
        "Just another regular day at the office.",
        "I read a book for a while and then went for a walk.",
        "The day was calm and uneventful overall.",
        "I organized my room and caught up on emails.",
        "I cooked dinner and spent time on a hobby.",
        "It was a fairly ordinary day, nothing out of the routine.",
    ],
}

PREFIXES = ["", "Honestly, ", "To be real, ", "Today, ", "Lately, ", "I think ", "Right now, "]


def build_dataset(rows_per_class_multiplier=4):
    rows = []
    for label, sentences in TEMPLATES.items():
        for sentence in sentences:
            for _ in range(rows_per_class_multiplier):
                prefix = random.choice(PREFIXES)
                text = (prefix + sentence[0].lower() + sentence[1:]) if prefix else sentence
                rows.append((text, label))
    random.shuffle(rows)
    return rows


def main():
    rows = build_dataset()
    with open("model/dataset.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["text", "label"])
        writer.writerows(rows)
    print(f"Generated {len(rows)} rows -> model/dataset.csv")


if __name__ == "__main__":
    main()
