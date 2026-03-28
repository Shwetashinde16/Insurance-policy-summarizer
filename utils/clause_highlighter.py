def highlight_risky_sentences(sentences):

    risky_words = [
        "not covered",
        "waiting period",
        "penalty",
        "deductible",
        "co-pay",
        "limitation",
        "exclusion"
    ]

    risky = []

    for sentence in sentences:

        for word in risky_words:

            if word in sentence.lower():
                risky.append(sentence)
                break

    return risky