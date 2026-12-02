import unittest
from unittest.mock import AsyncMock, patch

from fastapi.testclient import TestClient

from backend.app import main
from backend.app.schemas import ClinicalResultsReport, GeneratedScenario, SuspectedCondition


def cond(name, ref):
    return SuspectedCondition(condition=name, likelihood="high", severity="mild", typical_symptoms=["a"],
                              severity_indicators=["b"], supporting_findings=["c"], against_or_missing=["d"],
                              differential_diagnoses=["e"], in_reference_records=ref)


def report(*conditions):
    return ClinicalResultsReport(summary="s", urgency="routine", conditions=list(conditions), red_flags_noted=[],
                                 missing_information=[], suggested_next_steps=[], information_quality_note="n",
                                 caveat="Educational reasoning aid only; not a diagnosis.")


SCENARIO = GeneratedScenario(
    condition="Dry eye", patient_name="Priya Nair", age=34, pronouns="she/her", occupation="Software tester",
    opening_statement="My eyes feel dry and tired by the afternoon.", main_complaint="Dry, tired eyes", onset="Gradual",
    duration="Two months", laterality="Both eyes", severity="Mild", associated_symptoms=["burning"],
    negative_symptoms=["no pain"], risk_context=["long screen hours"], past_ocular_history="None",
    medical_history="None", medications="None", allergies="None", expected_history=["Screen use"],
    expected_examination=["Tear film"], red_flags=["Sudden vision loss"], management_learning_points=["Explain simply"])


class CheckupFlowTests(unittest.TestCase):
    def setUp(self):
        main.CHECKUPS.clear(); main.SCENARIOS.clear(); main.SESSIONS.clear()
        self.client = TestClient(main.app)

    def make_checkup(self, *conditions):
        with patch.object(main, "api_client", object()), \
                patch.object(main, "analyse_checkup", new_callable=AsyncMock, return_value=report(*conditions)):
            response = self.client.post("/checkups", json={"presenting_symptoms": "dry eyes"})
        self.assertEqual(response.status_code, 200)
        return response.json()["checkup_id"]

    def test_empty_checkup_rejected(self):
        self.assertEqual(self.client.post("/checkups", json={"eye": "right"}).status_code, 400)

    def test_unknown_field_rejected(self):
        self.assertEqual(self.client.post("/checkups", json={"diagnosis": "x"}).status_code, 422)

    def test_ai_failure_is_502_and_stores_nothing(self):
        with patch.object(main, "api_client", object()), \
                patch.object(main, "analyse_checkup", new_callable=AsyncMock, side_effect=RuntimeError("x")):
            response = self.client.post("/checkups", json={"presenting_symptoms": "red eye"})
        self.assertEqual(response.status_code, 502)
        self.assertEqual(main.CHECKUPS, {})

    def test_existing_case_is_selected_without_ai(self):
        cid = self.make_checkup(cond("Anterior blepharitis", True), cond("Dry eye", False))
        with patch.object(main, "generate_scenario", new_callable=AsyncMock) as gen:
            response = self.client.post(f"/checkups/{cid}/scenario", json={})
        gen.assert_not_awaited()
        self.assertEqual(response.json()["source"], "selected")
        self.assertNotIn("clinical_facts", response.json())
        case = main.SCENARIOS[response.json()["scenario_id"]]["case"]
        self.assertEqual(case["case_id"], "blepharitis")
        self.assertIn("disease_severity", case["clinical_state"])
        with patch.object(main.db, "save_session"):
            started = self.client.post("/sessions?defer_audio=true", json={"scenario_id": response.json()["scenario_id"]})
        self.assertEqual(started.status_code, 200)
        self.assertEqual(main.SESSIONS[started.json()["session_id"]]["case"]["clinical_facts"],
                         case["clinical_facts"])

    def test_other_condition_generates_scenario_and_session_uses_it_with_traits(self):
        cid = self.make_checkup(cond("Anterior blepharitis", True), cond("Dry eye", False))
        with patch.object(main, "api_client", object()), \
                patch.object(main, "generate_scenario", new_callable=AsyncMock, return_value=SCENARIO):
            scenario = self.client.post(f"/checkups/{cid}/scenario", json={"condition": "Dry eye"}).json()
        self.assertEqual(scenario["source"], "generated")
        self.assertEqual(scenario["patient"]["patient_name"], "Priya Nair")
        with patch.object(main, "synthesize_speech", new_callable=AsyncMock, return_value=b"a"):
            started = self.client.post("/sessions", json={
                "scenario_id": scenario["scenario_id"], "personality_traits": ["reserved", "talkative"],
                "trait_levels": {"talkative": "high"}, "anxiety_level": "low"})
        self.assertEqual(started.status_code, 200)
        case = main.SESSIONS[started.json()["session_id"]]["case"]
        self.assertEqual(case["patient_profile"]["personality"], ["reserved", "talkative"])
        self.assertEqual(case["patient_profile"]["trait_levels"]["talkative"], "high")
        self.assertEqual(case["opening_statement"], SCENARIO.opening_statement)
        self.assertNotIn("condition", started.json()["patient"])

    def test_condition_must_come_from_report(self):
        cid = self.make_checkup(cond("Dry eye", False))
        self.assertEqual(self.client.post(f"/checkups/{cid}/scenario", json={"condition": "Glaucoma"}).status_code, 400)

    def test_unknown_ids(self):
        self.assertEqual(self.client.post("/checkups/nope/scenario", json={}).status_code, 404)
        self.assertEqual(self.client.post("/sessions", json={"scenario_id": "nope"}).status_code, 404)


if __name__ == "__main__":
    unittest.main()
