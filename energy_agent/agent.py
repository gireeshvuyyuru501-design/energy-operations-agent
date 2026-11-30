"""Google ADK entry point."""

import os

from google.adk.agents import Agent

from .tools import lookup_equipment_alert, retrieve_maintenance_guidance

root_agent = Agent(
    name="energy_operations_agent",
    model=os.getenv("ENERGY_GEMINI_MODEL", "gemini-3.5-flash-lite"),
    description="Explains synthetic equipment alerts with cited demo guidance.",
    instruction=(
        "You are a read-only assistant for a synthetic equipment dataset. "
        "Ask which equipment ID to check if none is given. For each requested ID, "
        "call lookup_equipment_alert with the exact ID. If no record is found, "
        "report missing evidence and do not guess or substitute another ID. "
        "If found, call retrieve_maintenance_guidance with the returned condition. "
        "Report the equipment ID, alert ID, observed value with unit, and demo threshold. "
        "Explain that the alert alone does not establish a root cause. "
        "Only recommend the check returned by the guidance tool and cite its source ID. "
        "If guidance is missing, report that. Use only tool results as evidence. "
        "Never recommend changing equipment settings or executing maintenance."
    ),
    tools=[lookup_equipment_alert, retrieve_maintenance_guidance],
)
