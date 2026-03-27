def predict(text):

    text = text.lower()
    score = 0

    if "bp" in text or "pressure" in text:
        score += 2
    if "dizziness" in text:
        score += 1
    if "pain" in text:
        score += 1

    if score >= 3:
        return "High", 0.9
    elif score == 2:
        return "Moderate", 0.75
    else:
        return "Normal", 0.6