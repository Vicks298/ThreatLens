import json
from mitre.mitre_mapping import map_to_mitre

def load_threat_intel():
    with open("intel/threat_intel.json", "r") as f:
        return json.load(f)

def analyze_indicators():
    intel = load_threat_intel()
    detections = []

    for item in intel:
        mitre = map_to_mitre(item["threat"])

        detections.append({
            "indicator": item["indicator"],
            "type": item["type"],
            "threat": item["threat"],
            "confidence": item["confidence"],
            "mitre": mitre
        })

    return detections


if __name__ == "__main__":
    results = analyze_indicators()
    for r in results:
        print(r)
