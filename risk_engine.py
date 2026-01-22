def calculate_risk(confidence, occurrences):
    base = {
        "Low": 2,
        "Medium": 5,
        "High": 8
    }.get(confidence, 1)

    score = base + occurrences

    if score >= 12:
        severity = "HIGH"
    elif score >= 7:
        severity = "MEDIUM"
    else:
        severity = "LOW"

    return score, severity
