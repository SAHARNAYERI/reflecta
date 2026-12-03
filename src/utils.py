"""
============================================================
Reflecta
Utility Core
============================================================
"""

from typing import Any



def estimate_mood_score(emotional_signal: Any) -> float:
    """
    Estimate emotional score from text.
    Range:
        0.0 = negative
        0.5 = neutral
        1.0 = positive
    """

    if not emotional_signal:
        return 0.5


    text = str(emotional_signal).lower()



    positive_words = [
        "happy",
        "positive",
        "hope",
        "motivated",
        "confident",
        "calm",
        "excited",
        "growth",
        "success",
        "good"
    ]


    negative_words = [
        "sad",
        "negative",
        "fear",
        "worried",
        "stress",
        "anxiety",
        "failure",
        "bad",
        "lost",
        "doubt"
    ]



    score = 0.5



    for word in positive_words:
        if word in text:
            score += 0.05



    for word in negative_words:
        if word in text:
            score -= 0.05



    score = max(
        0,
        min(score,1)
    )


    return round(
        score,
        2
    )
