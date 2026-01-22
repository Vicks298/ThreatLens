import json
from datetime import datetime


def export_alerts(alerts):
    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    filename = f"alerts_{timestamp}.json"

    with open(filename, "w") as f:
        json.dump(alerts, f, indent=4)

    return filename
