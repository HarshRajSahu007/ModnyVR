import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from pydantic import ValidationError

from backend.app import agents
from backend.app.main import CASES
from backend.app.schemas import ScoreBreakdown


class AgentTests(unittest.IsolatedAsyncioTestCase):
    async def test_patient_receives_only_patient_known_context_and_all_history(self):
        create = AsyncMock(return_value=SimpleNamespace(output_text="Three weeks."))
        client = SimpleNamespace(responses=SimpleNamespace(create=create))
        history = [{"role": "user", "content": f"Question {i}"} for i in range(20)]
        with patch.object(agents, "client", client):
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
        with patch.object(agents, "client", client):
            with self.assertRaisesRegex(RuntimeError, "structured guidance"):
                await agents.assistant_guidance(CASES["blepharitis"], [], "How long?")

    async def test_assessment_is_instructed_not_to_reveal_diagnosis(self):
        parse = AsyncMock(return_value=SimpleNamespace(output_parsed=object()))
        client = SimpleNamespace(responses=SimpleNamespace(parse=parse))
        with patch.object(agents, "client", client):
            await agents.assess_session(CASES["blepharitis"], [])
        prompt = parse.await_args.kwargs["input"][0]["content"]
        self.assertIn("Do not name or reveal the diagnosis", prompt)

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


if __name__ == "__main__":
    unittest.main()
