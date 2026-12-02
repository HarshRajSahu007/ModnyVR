import asyncio
import json
import random
import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from fastapi.testclient import TestClient

from backend.app import main
from backend.app.schemas import BehaviourAxis
from typing import get_args


class SessionTests(unittest.TestCase):
    def setUp(self):
        main.SESSIONS.clear()
        self.client = TestClient(main.app)
        with patch.object(main, "synthesize_speech", new_callable=AsyncMock, return_value=b"opening audio"):
            response = self.client.post("/sessions", json={"case_id": "blepharitis"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["audio_base64"], "b3BlbmluZyBhdWRpbw==")
        self.session_id = response.json()["session_id"]
        self.url = f"/sessions/{self.session_id}"

    def test_command_is_recorded_without_ai_or_speech(self):
        with patch.object(main, "patient_reply", new_callable=AsyncMock) as patient:
            response = self.client.post(self.url + "/turn", data={"text": "Please look up."})
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["turn"]["command"], "look_up")
        self.assertEqual(payload["turn"]["kind"], "command")
        self.assertIsNone(payload["audio_base64"])
        patient.assert_not_awaited()
        self.assertEqual(self.client.post(self.url + "/finish").status_code, 400)

    def test_question_containing_look_up_is_not_a_command(self):
        patient = AsyncMock(return_value="About three weeks.")
        guidance = AsyncMock(return_value=SimpleNamespace(model_dump=lambda: {"observation": "ok"}))
        with patch.object(main, "api_client", object()), patch.object(main, "patient_reply", patient), \
                patch.object(main, "assistant_guidance", guidance), \
                patch.object(main, "synthesize_speech", new_callable=AsyncMock, return_value=b"audio"):
            response = self.client.post(self.url + "/turn", data={"text": "Could you look up my symptoms?"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["turn"]["kind"], "conversation")
        self.assertEqual(patient.await_args.args[1][0]["content"],
                         main.SESSIONS[self.session_id]["case"]["opening_statement"])
        self.assertEqual(response.json()["audio_base64"], "YXVkaW8=")
        self.assertGreaterEqual(response.json()["latency_ms"], 0)

    def test_ai_failure_does_not_commit_a_turn(self):
        with patch.object(main, "api_client", object()), \
                patch.object(main, "patient_reply", new_callable=AsyncMock, side_effect=RuntimeError("failure")), \
                patch.object(main, "assistant_guidance", new_callable=AsyncMock):
            response = self.client.post(self.url + "/turn", data={"text": "How long?"})
        self.assertEqual(response.status_code, 502)
        session = self.client.get(self.url).json()
        self.assertEqual(len(session["transcript"]), 1)
        self.assertEqual(session["turns"], [])

    def test_speech_failure_preserves_completed_text_turn(self):
        guidance = SimpleNamespace(model_dump=lambda: {"observation": "ok"})
        with patch.object(main, "api_client", object()), \
                patch.object(main, "patient_reply", new_callable=AsyncMock, return_value="Three weeks."), \
                patch.object(main, "assistant_guidance", new_callable=AsyncMock, return_value=guidance), \
                patch.object(main, "synthesize_speech", new_callable=AsyncMock, side_effect=RuntimeError("failure")):
            response = self.client.post(self.url + "/turn", data={"text": "How long?"})
        self.assertEqual(response.status_code, 200)
        self.assertIsNotNone(response.json()["audio_error"])
        self.assertEqual(len(self.client.get(self.url).json()["turns"]), 1)

    def test_opening_speech_failure_preserves_session(self):
        with patch.object(main, "synthesize_speech", new_callable=AsyncMock, side_effect=RuntimeError("failure")):
            response = self.client.post("/sessions", json={"case_id": "blepharitis"})
        self.assertEqual(response.status_code, 200)
        self.assertIsNone(response.json()["audio_base64"])
        self.assertIsNotNone(response.json()["audio_error"])
        self.assertEqual(self.client.get("/sessions/" + response.json()["session_id"]).status_code, 200)

    def test_random_case_combines_traits_without_revealing_diagnosis(self):
        with patch.object(main.secrets, "choice", return_value="pterygium") as choice, \
                patch.object(main, "synthesize_speech", new_callable=AsyncMock, return_value=b"opening audio"):
            response = self.client.post("/sessions", json={
                "personality_traits": ["confused", "conservative", "anxious"],
                "anxiety_level": "high",
            })
        self.assertEqual(response.status_code, 200)
        choice.assert_called_once()
        self.assertEqual(set(choice.call_args.args[0]), set(main.CASES))
        payload = response.json()
        case = main.SESSIONS[payload["session_id"]]["case"]
        self.assertEqual(case["case_id"], "pterygium")
        self.assertEqual(case["patient_profile"]["personality"], ["confused", "conservative", "anxious"])
        self.assertIn("misunderstands", case["patient_profile"]["communication_style"])
        self.assertIn("Cautious", case["patient_profile"]["communication_style"])
        self.assertIn("Worried", case["patient_profile"]["communication_style"])
        self.assertNotIn("condition", payload["patient"])
        self.assertNotIn("case_id", payload["patient"])
        self.assertNotIn("condition", self.client.get("/sessions/" + payload["session_id"]).json()["patient"])

    def test_session_keeps_generated_case_and_examination_stable(self):
        case = main.SESSIONS[self.session_id]["case"]
        before = json.loads(json.dumps(case))
        first = self.client.post(self.url + "/examine")
        second = self.client.post(self.url + "/examine")
        self.assertEqual(first.status_code, 200)
        self.assertEqual(first.json(), second.json())
        self.assertEqual(first.json()["findings"], before["clinical_state"]["exam_findings"])
        self.assertEqual(main.SESSIONS[self.session_id]["case"], before)

    def test_symptom_severities_remain_stable_across_patient_turns(self):
        generated = main.generate_patient_case(main.CASES["pterygium"], random.Random(7))
        details = generated["clinical_facts"]["symptom_details"]
        self.assertGreater(len({item["severity"] for item in details}), 1)
        patient = AsyncMock(return_value="I can tell you more about that.")
        with patch.object(main, "generate_patient_case", return_value=generated), \
                patch.object(main, "api_client", object()), \
                patch.object(main, "patient_reply", patient), \
                patch.object(main, "synthesize_speech", new_callable=AsyncMock, return_value=b"audio"):
            started = self.client.post("/sessions?defer_audio=true", json={"case_id": "pterygium"})
            sid = started.json()["session_id"]
            for question in ("How do your eyes feel?", "How strong is that?"):
                response = self.client.post(f"/sessions/{sid}/turn", data={"text": question, "fast": "true"})
                self.assertEqual(response.status_code, 200)
        self.assertEqual(patient.await_count, 2)
        for call in patient.await_args_list:
            self.assertEqual(call.args[0]["clinical_facts"]["symptom_details"], details)
        self.assertEqual(main.SESSIONS[sid]["case"]["clinical_facts"]["symptom_details"], details)

    def test_behaviour_axes_are_assigned_once_and_allow_api_overrides(self):
        response = self.client.post("/sessions?defer_audio=true", json={
            "case_id": "pterygium",
            "personality_traits": ["reserved"],
            "trait_levels": {"reserved": "high"},
            "behaviour_axes": {"verbosity": "low", "decision_involvement": "high"},
        })
        self.assertEqual(response.status_code, 200)
        sid = response.json()["session_id"]
        profile = main.SESSIONS[sid]["case"]["patient_profile"]
        axes = profile["behaviour_axes"]
        self.assertEqual(set(axes), set(get_args(BehaviourAxis)))
        self.assertEqual(axes["verbosity"], "low")
        self.assertEqual(axes["decision_involvement"], "high")
        self.assertTrue(all(level in ("low", "medium", "high") for level in axes.values()))
        self.client.post(f"/sessions/{sid}/examine")
        self.assertEqual(main.SESSIONS[sid]["case"]["patient_profile"]["behaviour_axes"], axes)
        self.assertEqual(profile["trait_levels"], {"reserved": "high"})

    def test_behaviour_axes_are_sampled_and_invalid_overrides_rejected(self):
        profiles = []
        for seed in range(5):
            with patch.object(main.random, "SystemRandom", return_value=random.Random(seed)):
                profiles.append(main.compile_case(main.CASES["blepharitis"], ["calm"], "low")
                                ["patient_profile"]["behaviour_axes"])
        self.assertGreater(len({tuple(profile.values()) for profile in profiles}), 1)
        for axes in ({"verbosity": "extreme"}, {"unknown_axis": "high"}):
            response = self.client.post("/sessions?defer_audio=true", json={"behaviour_axes": axes})
            self.assertEqual(response.status_code, 422)

    def test_explicit_case_and_legacy_personality_are_supported(self):
        with patch.object(main.secrets, "choice") as choice, \
                patch.object(main, "synthesize_speech", new_callable=AsyncMock, return_value=b"opening audio"):
            response = self.client.post("/sessions", json={"case_id": "blepharitis", "personality": "reserved"})
        self.assertEqual(response.status_code, 200)
        choice.assert_not_called()
        case = main.SESSIONS[response.json()["session_id"]]["case"]
        self.assertEqual(case["patient_profile"]["personality"], ["reserved"])
        self.assertEqual(main.CASES["blepharitis"]["patient_profile"]["personality"], "anxious")

    def test_missing_cases_and_invalid_personality_traits_are_reported(self):
        with patch.object(main, "CASES", {}):
            self.assertEqual(self.client.post("/sessions", json={}).status_code, 503)
        response = self.client.post("/sessions", json={"personality_traits": ["confused", "invalid"]})
        self.assertEqual(response.status_code, 422)

    def test_personality_axes_are_preserved_for_all_combinations(self):
        for anxiety in ("low", "medium", "high"):
            for cooperation in ("low", "medium", "high"):
                with self.subTest(anxiety=anxiety, cooperation=cooperation), \
                        patch.object(main, "synthesize_speech", new_callable=AsyncMock, return_value=b"audio"):
                    response = self.client.post("/sessions", json={
                        "case_id": "blepharitis", "anxiety_level": anxiety,
                        "cooperation_level": cooperation,
                    })
                    self.assertEqual(response.status_code, 200)
                    profile = main.SESSIONS[response.json()["session_id"]]["case"]["patient_profile"]
                    self.assertEqual(profile["anxiety_level"], anxiety)
                    self.assertEqual(profile["cooperation_level"], cooperation)
        response = self.client.post("/sessions", json={"cooperation_level": "invalid"})
        self.assertEqual(response.status_code, 422)
        self.assertNotIn("cooperation_level", main.CASES["blepharitis"]["patient_profile"])

    def test_legacy_requests_do_not_assign_cooperation(self):
        profile = main.SESSIONS[self.session_id]["case"]["patient_profile"]
        self.assertNotIn("cooperation_level", profile)

    def test_recording_is_transcribed_and_sent_to_patient(self):
        transcription = AsyncMock(return_value=SimpleNamespace(text="  When did it begin?  "))
        client = SimpleNamespace(audio=SimpleNamespace(transcriptions=SimpleNamespace(create=transcription)))
        patient = AsyncMock(return_value="Three weeks ago.")
        guidance = SimpleNamespace(model_dump=lambda: {})
        with patch.object(main, "api_client", client), patch.object(main, "patient_reply", patient), \
                patch.object(main, "assistant_guidance", new_callable=AsyncMock, return_value=guidance), \
                patch.object(main, "synthesize_speech", new_callable=AsyncMock, return_value=b"reply audio"):
            response = self.client.post(self.url + "/turn", files={"audio": ("question.wav", b"wav data", "audio/wav")})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["turn"]["student_text"], "When did it begin?")
        self.assertEqual(patient.await_args.args[2], "When did it begin?")
        self.assertEqual(transcription.await_args.kwargs["file"], ("question.wav", b"wav data", "audio/wav"))
        self.assertEqual(response.json()["audio_base64"], "cmVwbHkgYXVkaW8=")

    def test_transcription_failures_are_reported_without_committing(self):
        for result, status, message in [
            (RuntimeError("failure"), 502, "Could not transcribe"),
            (SimpleNamespace(text="  "), 400, "No speech was transcribed"),
        ]:
            with self.subTest(status=status):
                transcription = AsyncMock(side_effect=result) if isinstance(result, Exception) else AsyncMock(return_value=result)
                client = SimpleNamespace(audio=SimpleNamespace(transcriptions=SimpleNamespace(create=transcription)))
                with patch.object(main, "api_client", client):
                    response = self.client.post(self.url + "/turn", files={"audio": ("question.wav", b"audio", "audio/wav")})
                self.assertEqual(response.status_code, status)
                self.assertIn(message, response.json()["detail"])
                self.assertEqual(self.client.get(self.url).json()["turns"], [])

    def test_finish_is_idempotent_and_blocks_further_turns(self):
        guidance = SimpleNamespace(model_dump=lambda: {})
        report = SimpleNamespace(model_dump=lambda: {"overall_summary": "Feedback"})
        assessor = AsyncMock(return_value=report)
        with patch.object(main, "api_client", object()), \
                patch.object(main, "patient_reply", new_callable=AsyncMock, return_value="Three weeks."), \
                patch.object(main, "assistant_guidance", new_callable=AsyncMock, return_value=guidance), \
                patch.object(main, "synthesize_speech", new_callable=AsyncMock, return_value=b"audio"), \
                patch.object(main, "assess_session", assessor):
            self.client.post(self.url + "/turn", data={"text": "How long?"})
            first = self.client.post(self.url + "/finish")
            second = self.client.post(self.url + "/finish")
            self.assertEqual(first.json(), second.json())
            self.assertEqual(self.client.post(self.url + "/turn", data={"text": "Look up"}).status_code, 409)
            assessor.assert_awaited_once()

    def test_bad_inputs_are_reported(self):
        self.assertEqual(self.client.post(self.url + "/turn", data={"text": " "}).status_code, 400)
        self.assertEqual(self.client.post("/sessions", json={"case_id": "missing"}).status_code, 404)
        self.assertEqual(self.client.post("/sessions", json={"case_id": "blepharitis", "personality": "invalid"}).status_code, 422)
        with patch.object(main, "api_client", None):
            self.assertEqual(self.client.post(self.url + "/turn", data={"text": "How long?"}).status_code, 503)
        with patch.object(main, "api_client", object()), patch.object(main, "MAX_AUDIO_BYTES", 3):
            response = self.client.post(self.url + "/turn", files={"audio": ("sample.wav", b"1234", "audio/wav")})
        self.assertEqual(response.status_code, 413)


class ConcurrentSessionTests(unittest.IsolatedAsyncioTestCase):
    async def test_parallel_turns_are_serialized(self):
        main.SESSIONS.clear()
        with patch.object(main, "synthesize_speech", new_callable=AsyncMock, return_value=b"opening audio"):
            session = await main.create_session(main.StartSessionRequest(case_id="blepharitis"))
        session_id = session["session_id"]
        seen_history = []

        async def patient(case, history, text):
            seen_history.append([item["content"] for item in history])
            await asyncio.sleep(0.01)
            return "Answer " + text

        guidance = SimpleNamespace(model_dump=lambda: {})
        with patch.object(main, "api_client", object()), patch.object(main, "patient_reply", patient), \
                patch.object(main, "assistant_guidance", new_callable=AsyncMock, return_value=guidance), \
                patch.object(main, "synthesize_speech", new_callable=AsyncMock, return_value=b"audio"):
            await asyncio.gather(
                main.submit_turn(session_id, text="First", audio=None),
                main.submit_turn(session_id, text="Second", audio=None),
            )
        self.assertEqual([turn["student_text"] for turn in main.SESSIONS[session_id]["turns"]], ["First", "Second"])
        self.assertIn("Answer First", seen_history[1])


if __name__ == "__main__":
    unittest.main()
