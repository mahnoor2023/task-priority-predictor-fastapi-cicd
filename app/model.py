HIGH_WORDS = ("exam", "deadline", "submit", "urgent", "interview", "test")


def predict_priority(text: str, hours_left: int) -> dict:
    clean = text.lower()
    score = 0.2

    for word in HIGH_WORDS:
        if word in clean:
            score += 0.25

    if hours_left <= 24:
        score += 0.35
    elif hours_left <= 72:
        score += 0.15

    score = min(round(score, 2), 0.99)

    if score >= 0.7:
        label = "high"
    elif score >= 0.45:
        label = "medium"
    else:
        label = "low"

    return {"priority": label, "confidence": score}
