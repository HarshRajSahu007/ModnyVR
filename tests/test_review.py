import unittest

from backend.app import review
from backend.app.main import CASES, compile_case


class ReviewAndTraitTests(unittest.TestCase):
    def test_traits_come_from_knowledge_base(self):
        data = review.traits_payload()
        self.assertEqual(set(data["axes"]), {"anxiety", "cooperation"})
        self.assertEqual(set(data["axes"]["anxiety"]), {"low", "medium", "high"})
        self.assertEqual(len(data["profiles"]), 9)

    def test_trait_levels_reach_the_patient_profile(self):
        case = compile_case(CASES["pterygium"], ["talkative"], "high", "low", {"talkative": "high"})
        profile = case["patient_profile"]
        self.assertEqual(profile["trait_levels"], {"talkative": "high"})
        self.assertIn("[strong]", profile["communication_style"])

    def test_legacy_requests_have_no_trait_levels(self):
        case = compile_case(CASES["pterygium"], ["calm"], "low")
        self.assertNotIn("trait_levels", case["patient_profile"])

    def test_case_review_uses_case_file_and_knowledge_base(self):
        transcript = [{"role": "student", "content": "How long has it been there?", "kind": "student"}]
        result = review.case_review(CASES["pterygium"], transcript)
        self.assertEqual(result["condition"], "Pterygium")
        self.assertTrue(any(c["topic"] == "duration" and c["asked"] for c in result["coverage"]))
        self.assertIsNotNone(result["knowledge"]["description"])

    def test_commands_do_not_count_as_questions(self):
        transcript = [{"role": "student", "content": "look up", "kind": "command"}]
        self.assertEqual(review.case_review(CASES["blepharitis"], transcript)["covered"], 0)


if __name__ == "__main__":
    unittest.main()


class ExaminationAndDifferentialTests(unittest.IsolatedAsyncioTestCase):
    def test_examination_findings_do_not_name_the_condition(self):
        for case in CASES.values():
            exam = review.exam_findings(case)
            self.assertNotIn(case["condition"].lower(), " ".join(exam["findings"]).lower())
            self.assertTrue(exam["findings"])

    async def test_differential_prompt_excludes_hidden_case_facts(self):
        from types import SimpleNamespace
        from unittest.mock import AsyncMock, patch
        from backend.app import agents
        from backend.app.agents import shared

        parse = AsyncMock(return_value=SimpleNamespace(output_parsed="ok"))
        client = SimpleNamespace(responses=SimpleNamespace(parse=parse))
        transcript = [{"role": "student", "content": "How long?", "kind": "student"}]
        with patch.object(shared, "client", client):
            await agents.differential_analysis({"anxiety_level": "high"}, transcript, ["Eyelid redness"])
        prompt = parse.await_args.kwargs["input"][0]["content"]
        self.assertIn("Eyelid redness", prompt)
        self.assertNotIn("Alex Morgan", prompt)
        self.assertNotIn("disclosure_map", prompt)
