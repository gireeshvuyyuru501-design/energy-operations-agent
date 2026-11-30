"""Credential-free tests for the two tool implementations."""

from pathlib import Path
import runpy
import unittest

TOOLS = runpy.run_path(str(Path(__file__).resolve().parents[1] / "energy_agent" / "tools.py"))
lookup = TOOLS["lookup_equipment_alert"]
guidance = TOOLS["retrieve_maintenance_guidance"]


class ToolTests(unittest.TestCase):
    def test_requested_pump_uses_its_own_alert_and_guidance(self):
        alert = lookup(" p-204 ")
        self.assertTrue(alert["found"])
        self.assertEqual(alert["equipment_id"], "P-204")
        self.assertEqual(alert["observed_mm_s"], 8.1)
        self.assertEqual(guidance(alert["condition"])["source_id"], "DEMO-SOP-VIB-01")

    def test_second_pump_has_distinct_evidence(self):
        alert = lookup("P-205")
        self.assertEqual(alert["alert_id"], "ALT-205")
        self.assertEqual(guidance(alert["condition"])["source_id"], "DEMO-SOP-TEMP-01")

    def test_missing_data_does_not_fall_back_to_another_record(self):
        self.assertEqual(lookup("P-999"), {"found": False, "equipment_id": "P-999"})
        self.assertFalse(guidance("unknown condition")["found"])
