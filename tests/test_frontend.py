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
            next(slider for slider in app.select_slider if slider.label == "Cooperation level").set_value("low").run()
            next(button for button in app.button if button.label == "Start new consultation").click().run()
            self.assertFalse(app.exception)
            self.assertEqual(post.call_args.kwargs["json"]["cooperation_level"], "low")

    def test_outdated_backend_cannot_start_a_misconfigured_session(self):
        with patch("requests.get", return_value=response({"openai_configured": True, "cases_loaded": 2})):
            app = AppTest.from_file(
                str(Path(__file__).resolve().parent.parent / "frontend" / "streamlit_app.py"),
                default_timeout=15,
            ).run()
        self.assertTrue(next(button for button in app.button if button.label == "Start new consultation").disabled)
        self.assertTrue(any("Restart the backend" in error.value for error in app.error))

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
            app.multiselect[0].set_value(["anxious", "confused", "conservative"]).run()
            next(button for button in app.button if button.label == "Start new consultation").click().run()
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


if __name__ == "__main__":
    unittest.main()
