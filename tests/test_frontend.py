import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from streamlit.testing.v1 import AppTest


def response(payload):
    return Mock(ok=True, json=Mock(return_value=payload))


class FrontendVoiceTests(unittest.TestCase):
    def test_cooperation_selector_is_sent_when_backend_supports_it(self):
        health = {"openai_configured": True, "cases_loaded": 2, "session_setup_version": 2,
                  "cooperation_level_supported": True}
        session = {"session_id": "session", "patient": {"patient_name": "Alex"},
                   "opening_statement": "Hello"}
        with patch("requests.get", return_value=response(health)), \
                patch("requests.post", return_value=response(session)) as post:
            app = AppTest.from_file(
                str(Path(__file__).resolve().parent.parent / "frontend" / "streamlit_app.py"),
                default_timeout=15,
            ).run()
            next(button for button in app.button if button.label.startswith("Skip checkup")).click().run()
            next(slider for slider in app.select_slider if slider.label == "Cooperation level").set_value("low").run()
            next(button for button in app.button if button.label == "Start practice consultation").click().run()
            self.assertFalse(app.exception)
            self.assertEqual(post.call_args.kwargs["json"]["cooperation_level"], "low")

    def test_outdated_backend_cannot_start_a_misconfigured_session(self):
        with patch("requests.get", return_value=response({"openai_configured": True, "cases_loaded": 2})):
            app = AppTest.from_file(
                str(Path(__file__).resolve().parent.parent / "frontend" / "streamlit_app.py"),
                default_timeout=15,
            ).run()
        self.assertTrue(next(button for button in app.button if button.label.startswith("Skip checkup")).disabled)
        self.assertTrue(any("Restart the backend" in warning.value for warning in app.warning))

    def test_opening_and_reply_autoplay_and_clear_question(self):
        def get(url, **kwargs):
            self.assertTrue(url.endswith("/health"))
            return response({"openai_configured": True, "cases_loaded": 2, "session_setup_version": 2})

        def post(url, **kwargs):
            if url.endswith("/sessions"):
                self.assertNotIn("case_id", kwargs["json"])
                self.assertNotIn("cooperation_level", kwargs["json"])
                self.assertEqual(kwargs["json"]["personality_traits"], ["anxious", "confused", "conservative"])
                return response({
                    "session_id": "session", "patient": {"condition": "Hidden diagnosis", "patient_name": "Alex"},
                    "opening_statement": "Hello", "audio_base64": "b3BlbmluZw==",
                })
            self.assertEqual(kwargs["data"], {"text": "Question"})
            return response({
                "turn": {"kind": "conversation", "student_text": "Question", "patient_text": "Answer"},
                "audio_base64": "cmVwbHk=",
            })

        with patch("requests.get", side_effect=get), patch("requests.post", side_effect=post):
            app = AppTest.from_file(
                str(Path(__file__).resolve().parent.parent / "frontend" / "streamlit_app.py"),
                default_timeout=15,
            ).run()
            next(button for button in app.button if button.label.startswith("Skip checkup")).click().run()
            app.multiselect[0].set_value(["anxious", "confused", "conservative"]).run()
            next(button for button in app.button if button.label == "Start practice consultation").click().run()
            self.assertFalse(app.exception)
            self.assertFalse(any("Hidden diagnosis" in element.value for element in app.markdown))
            self.assertTrue(app.get("audio")[0].proto.autoplay)

            app.run()
            self.assertFalse(app.get("audio")[0].proto.autoplay)
            next(field for field in app.text_input if field.label == "Or type a question").input("Question")
            next(button for button in app.button if button.label == "Send to patient").click().run()
            self.assertFalse(app.exception)
            self.assertTrue(app.get("audio")[0].proto.autoplay)
            self.assertEqual(next(field for field in app.text_input if field.label == "Or type a question").value, "")


REPORT = {
    "summary": "Findings fit an irritated lid margin.", "urgency": "routine",
    "conditions": [{"condition": "Anterior blepharitis", "likelihood": "high", "severity": "mild",
                    "typical_symptoms": ["Gritty eyes"], "severity_indicators": ["Crusting"],
                    "supporting_findings": ["Crusted lashes"], "against_or_missing": ["Corneal staining"],
                    "differential_diagnoses": ["Dry eye"], "in_reference_records": True},
                   {"condition": "Dry eye", "likelihood": "moderate", "severity": "mild", "typical_symptoms": [],
                    "severity_indicators": [], "supporting_findings": [], "against_or_missing": [],
                    "differential_diagnoses": [], "in_reference_records": False}],
    "red_flags_noted": [], "missing_information": ["Tear break-up time"], "suggested_next_steps": ["Follow protocol"],
    "information_quality_note": "Limited input.", "caveat": "Educational reasoning aid only; not a diagnosis.",
}


class CheckupFlowTests(unittest.TestCase):
    def test_checkup_to_scenario_to_consultation_with_traits(self):
        health = {"openai_configured": True, "cases_loaded": 2, "session_setup_version": 2,
                  "cooperation_level_supported": True, "checkup_flow_supported": True}
        calls = []

        def post(url, **kwargs):
            calls.append((url.rsplit("/", 3)[-3:], kwargs.get("json")))
            if url.endswith("/checkups"):
                return response({"checkup_id": "c1", "report": REPORT})
            if url.endswith("/scenario"):
                return response({"scenario_id": "s1", "source": "selected", "condition": "Anterior blepharitis",
                                 "patient": {"patient_name": "Sam", "patient_age": 50, "occupation": "Teacher"},
                                 "opening_statement": "My eyes are sore."})
            return response({"session_id": "x", "patient": {"patient_name": "Sam"}, "opening_statement": "My eyes are sore."})

        with patch("requests.get", return_value=response(health)), patch("requests.post", side_effect=post):
            app = AppTest.from_file(
                str(Path(__file__).resolve().parent.parent / "frontend" / "streamlit_app.py"), default_timeout=15,
            ).run()
            next(a for a in app.text_area if a.label == "Presenting symptoms").input("gritty red eyes")
            next(b for b in app.button if b.label == "Analyse findings").click().run()
            self.assertFalse(app.exception)
            self.assertTrue(any("Anterior blepharitis" in m.value for m in app.markdown))
            next(b for b in app.button if b.label == "Build case scenario").click().run()
            self.assertFalse(app.exception)
            app.multiselect[0].set_value(["reserved", "talkative"]).run()
            next(s for s in app.select_slider if s.label == "Talkative strength").set_value("high").run()
            next(b for b in app.button if b.label == "Start practice consultation").click().run()
            self.assertFalse(app.exception)
        self.assertEqual(calls[0][1]["presenting_symptoms"], "gritty red eyes")
        self.assertEqual(calls[1][1], {"condition": "Anterior blepharitis"})
        start = calls[2][1]
        self.assertEqual(start["scenario_id"], "s1")
        self.assertEqual(start["trait_levels"], {"reserved": "medium", "talkative": "high"})

    def test_empty_checkup_is_not_sent(self):
        health = {"openai_configured": True, "cases_loaded": 2, "session_setup_version": 2, "checkup_flow_supported": True}
        with patch("requests.get", return_value=response(health)), patch("requests.post") as post:
            app = AppTest.from_file(
                str(Path(__file__).resolve().parent.parent / "frontend" / "streamlit_app.py"), default_timeout=15,
            ).run()
            next(b for b in app.button if b.label == "Analyse findings").click().run()
            post.assert_not_called()
            self.assertTrue(any("at least one" in w.value for w in app.warning))


if __name__ == "__main__":
    unittest.main()
