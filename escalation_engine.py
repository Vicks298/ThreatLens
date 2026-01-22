def escalate_alert(alert):
    severity = alert["details"]["severity"]
    risk_score = alert["details"]["risk_score"]

    if severity == "MEDIUM" and risk_score >= 10:
        alert["details"]["severity"] = "HIGH"
        alert["status"] = "ESCALATED"

    return alert
