import json
from rules import MITRE_ATTACK_MAPPING
from risk_engine import calculate_risk
from alert_manager import create_alert
from escalation_engine import escalate_alert
from exporter import export_alerts


# ---------- LOADERS ----------

def load_threat_intel():
    with open("intel/threat_intel.json", "r") as f:
        return json.load(f)


def load_events():
    with open("events.json", "r") as f:
        return json.load(f)


# ---------- DETECTION ENGINE ----------

def match_events(events, intel_feed):
    alerts = []

    for event in events:
        for intel in intel_feed:
            if event["source_ip"] == intel["indicator"]:

                # MITRE mapping
                mitre = MITRE_ATTACK_MAPPING.get(
                    intel["attack_type"], {}
                )

                # Count occurrences
                occurrences = sum(
                    1 for e in events
                    if e["source_ip"] == intel["indicator"]
                )

                # Risk scoring
                risk_score, severity = calculate_risk(
                    intel["confidence"],
                    occurrences
                )

                alert_details = {
                    "timestamp": event["timestamp"],
                    "source_ip": event["source_ip"],
                    "user": event["user"],
                    "event_type": event["event_type"],
                    "threat": intel["threat"],
                    "attack_type": intel["attack_type"],
                    "confidence": intel["confidence"],
                    "occurrences": occurrences,
                    "mitre": mitre,
                    "risk_score": risk_score,
                    "severity": severity
                }

                # Wrap in SOC alert lifecycle
                alerts.append(create_alert(alert_details))

    return alerts


# ---------- MAIN ----------

if __name__ == "__main__":
    events = load_events()
    threat_intel = load_threat_intel()

    # Step 1: Detect
    raw_alerts = match_events(events, threat_intel)

    # Step 2: Escalate
    final_alerts = [escalate_alert(a) for a in raw_alerts]

    # Step 3: Export
    exported_file = export_alerts(final_alerts)

    # Output
    print("\n🚨 THREATLENS — FINAL SOC ALERTS 🚨\n")
    print(json.dumps(final_alerts, indent=4))
    print(f"\n📁 Alerts exported to: {exported_file}")









