import unittest
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from pydantic import ValidationError

from backend.app import agents
from backend.app.agents import shared
from backend.app.main import CASES
from backend.app.schemas import ScoreBreakdown


class AgentTests(unittest.IsolatedAsyncioTestCase):
    async def test_patient_receives_only_patient_known_context_and_all_history(self):
        create = AsyncMock(return_value=SimpleNamespace(output_text="Three weeks."))
        client = SimpleNamespace(responses=SimpleNamespace(create=create))
        history = [{"role": "user", "content": f"Question {i}"} for i in range(20)]
        with patch.object(shared, "client", client):
            self.assertEqual(await agents.patient_reply(CASES["blepharitis"], history, "How long?"), "Three weeks.")
        messages = create.await_args.kwargs["input"]
        prompt = messages[0]["content"]
        self.assertIn("Alex Morgan", prompt)
        self.assertNotIn("Blepharitis", prompt)
        self.assertNotIn("expected_examination", prompt)
        self.assertIn({"role": "user", "content": "Question 0"}, messages)

    async def test_assistant_rejects_missing_structured_output(self):
        parse = AsyncMock(return_value=SimpleNamespace(output_parsed=None))
        client = SimpleNamespace(responses=SimpleNamespace(parse=parse))
        with patch.object(shared, "client", client):
            with self.assertRaisesRegex(RuntimeError, "structured guidance"):
                await agents.assistant_guidance(CASES["blepharitis"], [], "How long?")

    async def test_patient_prompt_uses_assigned_axes_and_behavior_guidance(self):
        create = AsyncMock(return_value=SimpleNamespace(output_text="I am a little worried."))
        client = SimpleNamespace(responses=SimpleNamespace(create=create))
        case = deepcopy(CASES["blepharitis"])
        case["patient_profile"].update(anxiety_level="medium", cooperation_level="low")
        with patch.object(shared, "client", client):
            await agents.patient_reply(case, [], "How do you feel?")
        prompt = create.await_args.kwargs["input"][0]["content"]
        self.assertIn('"anxiety_level": "medium"', prompt)
        self.assertIn('"cooperation_level": "low"', prompt)
        self.assertIn("Cooperation low: engage hesitantly", prompt)
        self.assertIn("preserve the baseline and all", prompt)
        self.assertNotIn("expected_examination", prompt)
        self.assertNotIn("clinical_configuration_id", prompt)
        self.assertNotIn("Standalone blepharitis record", prompt)

    async def test_patient_prompt_uses_extended_behaviour_profile(self):
        create = AsyncMock(return_value=SimpleNamespace(output_text="Could you explain that test?"))
        client = SimpleNamespace(responses=SimpleNamespace(create=create))
        case = deepcopy(CASES["blepharitis"])
        case["patient_profile"]["behaviour_axes"] = {
            "information_preference": "high", "verbosity": "low", "initial_trust": "medium"
        }
        with patch.object(shared, "client", client):
            await agents.patient_reply(case, [], "May I examine your eyes?")
        prompt = create.await_args.kwargs["input"][0]["content"]
        self.assertIn('"information_preference": "high"', prompt)
        self.assertIn("**Information preference:**", prompt)
        self.assertIn("take precedence", prompt)
        self.assertNotIn("expected_examination", prompt)

    async def test_patient_prompt_includes_patient_experience_and_symptom_severities(self):
        create = AsyncMock(return_value=SimpleNamespace(output_text="The itching is quite strong."))
        client = SimpleNamespace(responses=SimpleNamespace(create=create))
        case = deepcopy(CASES["blepharitis"])
        case["clinical_facts"]["symptom_details"] = [
            {"symptom": "itchy eyelids", "severity": "high"},
            {"symptom": "watery eyes", "severity": "low"},
        ]
        case["clinical_state"] = {"exam_findings": ["SECRET SLIT LAMP FINDING"]}
        with patch.object(shared, "client", client):
            await agents.patient_reply(case, [], "How do your eyes feel?")
        prompt = create.await_args.kwargs["input"][0]["content"]
        self.assertIn("PATIENT EXPERIENCE GUIDANCE:", prompt)
        self.assertIn("Some people hesitate to raise a concern", prompt)
        self.assertIn('"severity": "high"', prompt)
        self.assertIn('"severity": "low"', prompt)
        self.assertNotIn("SECRET SLIT LAMP FINDING", prompt)
        self.assertNotIn("How the private assistant should use this guide", prompt)

    async def test_generated_patient_prompt_contains_assigned_descriptions_not_diagnosis_or_findings(self):
        from random import Random
        from backend.app.agents.scenario.patient_generator import generate_patient_case

        create = AsyncMock(return_value=SimpleNamespace(output_text="It bothers me sometimes."))
        with patch.object(shared, "client", SimpleNamespace(responses=SimpleNamespace(create=create))):
            for condition in ("blepharitis", "pterygium"):
                case = generate_patient_case(CASES[condition], Random(7))
                await agents.patient_reply(case, [], "How do you feel?")
                prompt = create.await_args.kwargs["input"][0]["content"]
                for symptom in case["clinical_facts"]["symptom_details"]:
                    self.assertIn(symptom["description"], prompt)
                self.assertNotIn(condition, prompt.lower())
                self.assertNotIn('"clinical_state"', prompt)
                self.assertNotIn('"disease_severity"', prompt)
                self.assertIn("Respond naturally to reassurance or poor communication", prompt)

    async def test_assessment_is_instructed_not_to_reveal_diagnosis(self):
        parse = AsyncMock(return_value=SimpleNamespace(output_parsed=object()))
        client = SimpleNamespace(responses=SimpleNamespace(parse=parse))
        with patch.object(shared, "client", client):
            await agents.assess_session(CASES["blepharitis"], [])
        prompt = parse.await_args.kwargs["input"][0]["content"]
        self.assertIn("Do not name or reveal the diagnosis", prompt)
        self.assertIn("Avoids unnecessary interruption", prompt)
        self.assertIn("Do not add scores", prompt)
        self.assertIn("integer from 0-4 or null", prompt)
        self.assertIn("Do not treat a spoken action command as", prompt)
        self.assertIn("CURATED REFERENCE NOTES, NOT LIVE WEB ACCESS", prompt)
        self.assertIn("Downing SM. Validity", prompt)
        self.assertIn("Do not cite these general education sources to justify clinical advice", prompt)
        self.assertNotIn("clinical_configuration_id", prompt)

    async def test_assistant_receives_only_matching_condition_background(self):
        parse = AsyncMock(return_value=SimpleNamespace(output_parsed=object()))
        client = SimpleNamespace(responses=SimpleNamespace(parse=parse))
        with patch.object(shared, "client", client):
            for case_id, expected, other in (
                ("blepharitis", "History of flakes along the eyelid", "Patient observation of blood vessels on the eye"),
                ("pterygium", "Patient observation of blood vessels on the eye", "History of flakes along the eyelid"),
            ):
                with self.subTest(case_id=case_id):
                    await agents.assistant_guidance(CASES[case_id], [], "How long?")
                    prompt = parse.await_args.kwargs["input"][0]["content"]
                    self.assertIn(expected, prompt)
                    self.assertNotIn(other, prompt)
                    self.assertIn("Never assume a possible symptom", prompt)
                    self.assertIn("Active listening", prompt)
                    self.assertIn("PATIENT EXPERIENCE AND EXAMINATION COMMUNICATION", prompt)
                    self.assertIn("seek consent", prompt)
                    self.assertIn("<!-- simulation-data -->", prompt)
                    self.assertNotIn("clinical_configuration_id", prompt)

    async def test_assistant_reports_missing_condition_background(self):
        parse = AsyncMock(return_value=SimpleNamespace(output_parsed=object()))
        case = deepcopy(CASES["blepharitis"])
        case["case_id"] = "new_case"
        with patch.object(shared, "client", SimpleNamespace(responses=SimpleNamespace(parse=parse))):
            await agents.assistant_guidance(case, [], "How long?")
        self.assertIn("No condition-specific background is available", parse.await_args.kwargs["input"][0]["content"])

    def test_invalid_knowledge_section_fails_explicitly(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "knowledge.md"
            path.write_text("No structured data", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Expected exactly one conditions section"):
                shared.load_knowledge_section(path, "conditions")
            path.write_text(
                "<!-- archive-data: clinical_knowledge.json#conditions -->\n\n```json\ninvalid\n```",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "Invalid JSON"):
                shared.load_knowledge_section(path, "conditions")

    def test_out_of_range_scores_are_rejected(self):
        scores = {
            "communication_and_empathy": 4,
            "presenting_complaint_and_symptom_analysis": 2,
            "relevant_ocular_and_general_history": 2,
            "red_flag_screening": 1,
            "examination_planning": 0,
            "clinical_reasoning": 3,
            "explanation_and_management_communication": 2,
        }
        self.assertEqual(ScoreBreakdown(**scores).communication_and_empathy, 4)
        scores["communication_and_empathy"] = 5
        with self.assertRaises(ValidationError):
            ScoreBreakdown(**scores)

    def test_not_assessed_scores_are_nullable(self):
        scores = {
            "communication_and_empathy": None,
            "presenting_complaint_and_symptom_analysis": 2,
            "relevant_ocular_and_general_history": None,
            "red_flag_screening": 1,
            "examination_planning": None,
            "clinical_reasoning": 3,
            "explanation_and_management_communication": None,
        }
        result = ScoreBreakdown(**scores)
        self.assertIsNone(result.communication_and_empathy)
        self.assertEqual(result.presenting_complaint_and_symptom_analysis, 2)


if __name__ == "__main__":
    unittest.main()
