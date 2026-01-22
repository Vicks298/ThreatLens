import uuid
from datetime import datetime


def create_alert(enriched_alert):
    alert_id = f"ALERT-{uuid.uuid4().hex[:8].upper()}"
    now = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")

    return {
        "alert_id": alert_id,
        "status": "NEW",
        "first_seen": enriched_alert["timestamp"],
        "last_seen": enriched_alert["timestamp"],
        "created_at": now,
        "updated_at": now,
        "details": enriched_alert
    }
