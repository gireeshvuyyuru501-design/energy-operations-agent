"""Read-only tools backed by synthetic equipment records."""

ALERTS = {
    "P-204": {
        "alert_id": "ALT-204",
        "equipment_id": "P-204",
        "condition": "high vibration",
        "observed_mm_s": 8.1,
        "demo_threshold_mm_s": 6.0,
    },
    "P-205": {
        "alert_id": "ALT-205",
        "equipment_id": "P-205",
        "condition": "high temperature",
        "observed_c": 84,
        "demo_threshold_c": 75,
    },
}

GUIDANCE = {
    "high vibration": {
        "source_id": "DEMO-SOP-VIB-01",
        "next_check": "Review the recent vibration trend and confirm the sensor reading with the maintenance team.",
    },
    "high temperature": {
        "source_id": "DEMO-SOP-TEMP-01",
        "next_check": "Review the temperature trend and confirm the sensor reading with the maintenance team.",
    },
}


def lookup_equipment_alert(equipment_id: str) -> dict:
    """Find the demo alert for an exact equipment ID such as P-204."""
    normalized_id = equipment_id.strip().upper()
    alert = ALERTS.get(normalized_id)
    if alert is None:
        return {"found": False, "equipment_id": normalized_id}
    return {"found": True, **alert}


def retrieve_maintenance_guidance(condition: str) -> dict:
    """Find demo guidance for the condition returned by the alert tool."""
    normalized_condition = condition.strip().lower()
    guidance = GUIDANCE.get(normalized_condition)
    if guidance is None:
        return {"found": False, "condition": normalized_condition}
    return {"found": True, "condition": normalized_condition, **guidance}
