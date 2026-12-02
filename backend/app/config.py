import os
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
PATIENT_MODEL = os.getenv("OPENAI_PATIENT_MODEL", "gpt-6.2-sol")
ASSISTANT_MODEL = os.getenv("OPENAI_ASSISTANT_MODEL", "gpt-6-luna")
ASSESSOR_MODEL = os.getenv("OPENAI_ASSESSOR_MODEL", "gpt-6.2-astra")
SCENARIO_MODEL = os.getenv("OPENAI_SCENARIO_MODEL", ASSESSOR_MODEL)
TRANSCRIBE_MODEL = os.getenv("OPENAI_TRANSCRIBE_MODEL", "gpt-transcribe")
TTS_MODEL = os.getenv("OPENAI_TTS_MODEL", "gpt-4o-mini-tts")
TTS_VOICE = os.getenv("OPENAI_TTS_VOICE", "coral")
CASES_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "cases")

# Latency tuning. Set OPENAI_REASONING_EFFORT="" to disable if your model rejects the parameter.
REASONING_EFFORT = os.getenv("OPENAI_REASONING_EFFORT", "low")
OPENAI_TIMEOUT = float(os.getenv("OPENAI_TIMEOUT", "45"))
