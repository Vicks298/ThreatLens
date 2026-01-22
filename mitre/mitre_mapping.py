from rules import MITRE_ATTACK_MAPPING

def map_to_mitre(threat_type):
    return MITRE_ATTACK_MAPPING.get(
        threat_type,
        {
            "tactic": "Unknown",
            "technique": "Unknown",
            "technique_id": "N/A"
        }
    )
