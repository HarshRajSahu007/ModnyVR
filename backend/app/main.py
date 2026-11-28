import asyncio
import base64
import json
import logging
import os
import re
import secrets
import time
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, Optional

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from openai import AsyncOpenAI

from .agents import assess_session, assistant_guidance, patient_reply
from .config import CASES_DIR, OPENAI_API_KEY, TRANSCRIBE_MODEL, TTS_MODEL, TTS_VOICE
from .schemas import StartSessionRequest

logger = logging.getLogger(__name__)
app = FastAPI(title="ModnyVR Voice Patient Simulator", version="0.2.0")
api_client = AsyncOpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None
SESSIONS: Dict[str, Dict[str, Any]] = {}
MAX_AUDIO_BYTES = 24 * 1024 * 1024
LOOK_COMMAND = re.compile(
    r"^(?:please\s+)?look\s+(up|down|left|right)(?:\s+please)?[.!]?$",
    re.IGNORECASE,
)


def load_cases():
    found = {}
    for name in sorted(os.listdir(CASES_DIR)):
        if name.endswith(".json"):
            with open(os.path.join(CASES_DIR, name), encoding="utf-8") as file:
                item = json.load(file)
            case_id = item["case_id"]
            if case_id in found:
                raise ValueError(f"Duplicate case_id: {case_id}")
            found[case_id] = item
    return found


CASES = load_cases()


def compile_case(case, personalities, anxiety_level, cooperation_level=None):
    compiled = json.loads(json.dumps(case))
    compiled["patient_profile"]["personality"] = personalities
    compiled["patient_profile"]["anxiety_level"] = anxiety_level
    if cooperation_level is not None:
        compiled["patient_profile"]["cooperation_level"] = cooperation_level
    styles = {
        "calm": "Calm, cooperative and measured. Answers clearly without volunteering everything.",
        "anxious": "Worried about symptoms and possible sight loss. Needs calm reassurance but still answers questions.",
        "reserved": "Quiet and concise. Needs specific, gentle follow-up questions.",
        "talkative": "Friendly and verbose, sometimes gives tangential details. Responds to redirection.",
        "confused": "Occasionally misunderstands medical jargon. Ask for clarification and use plain language.",
        "conservative": "Cautious about unfamiliar approaches and prefers clear explanations before agreeing.",
        "uncooperative": "Initially hesitant and sceptical, but not hostile. Builds trust when treated respectfully.",
    }
    compiled["patient_profile"]["communication_style"] = " ".join(styles[trait] for trait in personalities) or (
        "Cooperative and natural. Answers questions without volunteering everything."
    )
    return compiled


def public_case(case):
    return {
        "patient_name": case["patient_profile"]["name"],
        "patient_age": case["patient_profile"]["age"],
    }


def get_existing_session(session_id):
    session = SESSIONS.get(session_id)
    if session is None:
        raise HTTPException(status_code=404, detail="Session not found")
    return session


@app.get("/health")
async def health():
    return {
        "status": "ok", "openai_configured": bool(OPENAI_API_KEY),
        "cases_loaded": len(CASES), "session_setup_version": 2,
        "cooperation_level_supported": True,
    }


@app.get("/cases")
async def list_cases():
    return [{"case_id": c["case_id"], "condition": c["condition"]} for c in CASES.values()]


@app.post("/sessions")
async def create_session(request: StartSessionRequest):
    if not CASES:
        raise HTTPException(status_code=503, detail="No cases are available.")
    case_id = request.case_id if request.case_id is not None else secrets.choice(list(CASES))
    if case_id not in CASES:
        raise HTTPException(status_code=404, detail="Unknown case_id")
    personalities = request.personality_traits if request.personality_traits is not None else [request.personality]
    case = compile_case(
        CASES[case_id], list(dict.fromkeys(personalities)), request.anxiety_level, request.cooperation_level
    )
    sid = str(uuid.uuid4())
    opening = case["opening_statement"]
    SESSIONS[sid] = {
        "session_id": sid, "created_at": datetime.now(timezone.utc).isoformat(),
        "status": "active", "student_name": request.student_name, "case": case,
        "transcript": [{"role": "patient", "content": opening, "kind": "patient_opening"}],
        "turns": [], "report": None, "lock": asyncio.Lock(),
    }
    audio_bytes, audio_error = await speech_with_fallback(opening, sid)
    return {
        "session_id": sid, "status": "active", "patient": public_case(case),
        "opening_statement": opening, "message": "Synthetic consultation started.",
        "audio_base64": base64.b64encode(audio_bytes).decode("ascii") if audio_bytes else None,
        "audio_error": audio_error,
    }


@app.get("/sessions/{session_id}")
async def get_session(session_id: str):
    session = get_existing_session(session_id)
    async with session["lock"]:
        return {
            "session_id": session_id, "status": session["status"],
            "patient": public_case(session["case"]), "transcript": session["transcript"],
            "turns": session["turns"], "report": session["report"],
        }


async def transcribe_audio(audio: UploadFile) -> str:
    if api_client is None:
        raise HTTPException(status_code=503, detail="OPENAI_API_KEY is not configured.")
    content = await audio.read(MAX_AUDIO_BYTES + 1)
    if not content:
        raise HTTPException(status_code=400, detail="Empty audio upload.")
    if len(content) > MAX_AUDIO_BYTES:
        raise HTTPException(status_code=413, detail="Audio exceeds the 24 MiB upload limit.")
    result = await api_client.audio.transcriptions.create(
        model=TRANSCRIBE_MODEL,
        file=(audio.filename or "student_audio.wav", content, audio.content_type or "audio/wav"),
    )
    return result.text.strip()


async def synthesize_speech(text: str) -> bytes:
    if api_client is None:
        raise RuntimeError("OPENAI_API_KEY is not configured.")
    speech = await api_client.audio.speech.create(
        model=TTS_MODEL, voice=TTS_VOICE, input=text,
        instructions="Speak naturally as a real adult patient in a conversational clinical consultation.",
    )
    if not speech.content:
        raise RuntimeError("Speech service returned empty audio.")
    return speech.content


async def speech_with_fallback(text: str, session_id: str):
    try:
        return await synthesize_speech(text), None
    except Exception:
        logger.exception("Speech synthesis failed for session %s", session_id)
        return b"", "Patient speech could not be generated; check backend logs and speech model access."


async def process_turn(session, student_text):
    if session["status"] != "active":
        raise HTTPException(status_code=409, detail="Consultation has already ended.")
    if not student_text.strip():
        raise HTTPException(status_code=400, detail="No speech was transcribed.")

    match = LOOK_COMMAND.fullmatch(student_text.strip())
    timestamp = datetime.now(timezone.utc).isoformat()
    if match:
        turn = {
            "turn_number": len(session["turns"]) + 1, "kind": "command",
            "command": f"look_{match.group(1).lower()}", "student_text": student_text,
            "patient_text": "", "assistant_guidance": None, "timestamp": timestamp,
        }
        session["transcript"].append({"role": "student", "content": student_text, "kind": "command"})
        session["turns"].append(turn)
        return turn, b"", None

    if api_client is None:
        raise HTTPException(status_code=503, detail="OPENAI_API_KEY is not configured.")
    history = [
        {"role": "assistant" if entry["role"] == "patient" else "user", "content": entry["content"]}
        for entry in session["transcript"] if entry["kind"] != "command"
    ]
    async def patient_with_audio():
        patient_text = await patient_reply(session["case"], history, student_text)
        audio_bytes, audio_error = await speech_with_fallback(patient_text, session["session_id"])
        return patient_text, audio_bytes, audio_error

    async with asyncio.TaskGroup() as tasks:
        patient_task = tasks.create_task(patient_with_audio())
        guidance_task = tasks.create_task(
            assistant_guidance(session["case"], session["transcript"], student_text)
        )
    patient_text, audio_bytes, audio_error = patient_task.result()
    guidance = guidance_task.result()
    session["transcript"].extend([
        {"role": "student", "content": student_text, "kind": "student"},
        {"role": "patient", "content": patient_text, "kind": "patient"},
    ])
    turn = {
        "turn_number": len(session["turns"]) + 1, "kind": "conversation",
        "student_text": student_text, "patient_text": patient_text,
        "assistant_guidance": guidance.model_dump(), "timestamp": timestamp,
    }
    session["turns"].append(turn)
    return turn, audio_bytes, audio_error


@app.post("/sessions/{session_id}/turn")
async def submit_turn(session_id: str, text: str = Form(default=""),
                      audio: Optional[UploadFile] = File(default=None)):
    started = time.perf_counter()
    session = get_existing_session(session_id)
    async with session["lock"]:
        if session["status"] != "active":
            raise HTTPException(status_code=409, detail="Consultation has already ended.")
        if audio is not None:
            try:
                student_text = await transcribe_audio(audio)
            except HTTPException:
                raise
            except Exception:
                logger.exception("Audio transcription failed for session %s", session_id)
                raise HTTPException(status_code=502, detail="Could not transcribe the recording. Check backend logs, transcription model access, and billing.")
        else:
            student_text = text.strip()
        try:
            if not student_text:
                detail = "No speech was transcribed. Check your microphone and try recording again." if audio is not None else "Provide text or an audio recording."
                raise HTTPException(status_code=400, detail=detail)
            turn, audio_bytes, audio_error = await process_turn(session, student_text)
        except HTTPException:
            raise
        except Exception:
            logger.exception("Turn processing failed for session %s", session_id)
            raise HTTPException(status_code=502, detail="The AI service could not process this turn. Check backend logs and model access.")
    return {
        "turn": turn,
        "audio_base64": base64.b64encode(audio_bytes).decode("ascii") if audio_bytes else None,
        "audio_error": audio_error,
        "latency_ms": round((time.perf_counter() - started) * 1000),
    }


@app.post("/sessions/{session_id}/finish")
async def finish_session(session_id: str):
    session = get_existing_session(session_id)
    async with session["lock"]:
        if session["status"] == "completed":
            return {"status": "completed", "report": session["report"]}
        if not any(turn["kind"] == "conversation" for turn in session["turns"]):
            raise HTTPException(status_code=400, detail="Ask at least one question before assessment.")
        if api_client is None:
            raise HTTPException(status_code=503, detail="OPENAI_API_KEY is not configured.")
        try:
            report = await assess_session(session["case"], session["transcript"])
        except Exception:
            logger.exception("Assessment failed for session %s", session_id)
            raise HTTPException(status_code=502, detail="Assessment failed. Check backend logs and model access.")
        session["report"] = report.model_dump()
        session["status"] = "completed"
        return {"status": "completed", "report": session["report"]}
