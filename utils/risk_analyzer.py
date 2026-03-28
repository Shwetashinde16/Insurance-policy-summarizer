def analyze_risk(text):

    risky_words = [
        "exclusion",
        "not covered",
        "waiting period",
        "penalty",
        "deductible",
        "co-pay",
        "limitation"
    ]

    score = 0

    for word in risky_words:
        if word in text.lower():
            score += 1

    if score <= 2:
        return "Low Risk 🟢"

    elif score <= 5:
        return "Moderate Risk 🟡"

    else:
        return "High Risk 🔴"