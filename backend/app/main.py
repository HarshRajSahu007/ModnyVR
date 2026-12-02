import asyncio
import base64
import json
import logging
import os
import random
import re
import secrets
import time
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, Optional, get_args

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from openai import AsyncOpenAI

from . import db, review
from .agents import (analyse_checkup, assess_session, assistant_guidance, differential_analysis, generate_scenario,
                     matching_case_id, patient_reply, to_case)
from .agents.differential.agent import patient_settings
from .agents.scenario.patient_generator import SIMULATION_DATA, generate_patient_case
from .config import CASES_DIR, OPENAI_API_KEY, TRANSCRIBE_MODEL, TTS_MODEL, TTS_VOICE
from .schemas import BehaviourAxis, CheckupInput, ScenarioRequest, StartSessionRequest

logger = logging.getLogger(__name__)
app = FastAPI(title="ModnyVR Voice Patient Simulator", version="0.2.0")
app.add_middleware(CORSMiddleware, allow_origins=os.getenv("ALLOWED_ORIGINS", "*").split(","), allow_methods=["*"], allow_headers=["*"])
api_client = AsyncOpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None
SESSIONS: Dict[str, Dict[str, Any]] = {}
CHECKUPS: Dict[str, Dict[str, Any]] = {}
SCENARIOS: Dict[str, Dict[str, Any]] = {}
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


def compile_case(case, personalities, anxiety_level, cooperation_level=None, trait_levels=None, behaviour_axes=None):
    compiled = json.loads(json.dumps(case))
    compiled["patient_profile"]["personality"] = personalities
    compiled["patient_profile"]["anxiety_level"] = anxiety_level
    rng = random.SystemRandom()
    overrides = behaviour_axes or {}
    compiled["patient_profile"]["behaviour_axes"] = {
        axis: overrides[axis] if axis in overrides else rng.choice(("low", "medium", "high"))
        for axis in get_args(BehaviourAxis)
    }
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
        "impatient": "Short on time and keen to get to the point. Gets restless with long or repeated questions; settles if the student is efficient and explains why they ask.",
        "forgetful": "Unsure about exact dates, medicines and past events. Says so honestly rather than inventing details; may recall more when prompted gently.",
        "hard_of_hearing": "Sometimes mishears questions, asks the student to repeat or speak more clearly. Not a clinical sign of the eye condition.",
        "embarrassed": "Shy or self-conscious about the problem. Gives guarded answers at first and opens up when the student is warm and non-judgemental.",
    }
    strength = {"low": "[mild] ", "high": "[strong] "}
    levels = {t: (trait_levels or {}).get(t, "medium") for t in personalities}
    if trait_levels:
        compiled["patient_profile"]["trait_levels"] = levels
    compiled["patient_profile"]["communication_style"] = " ".join(strength.get(levels[trait], "") + styles[trait] for trait in personalities) or (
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
        "cooperation_level_supported": True, "checkup_flow_supported": True,
    }


@app.get("/cases")
async def list_cases():
    return [{"case_id": c["case_id"], "condition": c["condition"]} for c in CASES.values()]


@app.post("/sessions")
async def create_session(request: StartSessionRequest, defer_audio: bool = False, student_first: bool = False):
    if not CASES:
        raise HTTPException(status_code=503, detail="No cases are available.")
    if request.scenario_id is not None:
        scenario = SCENARIOS.get(request.scenario_id)
        if scenario is None:
            raise HTTPException(status_code=404, detail="Unknown scenario_id")
        base_case = scenario["case"]
    else:
        available = [case_id for case_id in SIMULATION_DATA if case_id in CASES]
        if request.case_id is None and not available:
            raise HTTPException(status_code=503, detail="No knowledge-based cases are available.")
        case_id = request.case_id if request.case_id is not None else secrets.choice(available)
        if case_id not in CASES:
            raise HTTPException(status_code=404, detail="Unknown case_id")
        base_case = (generate_patient_case(CASES[case_id])
                     if case_id in SIMULATION_DATA else CASES[case_id])
    personalities = request.personality_traits if request.personality_traits is not None else [request.personality]
    case = compile_case(
        base_case, list(dict.fromkeys(personalities)), request.anxiety_level, request.cooperation_level,
        request.trait_levels, request.behaviour_axes,
    )
    sid = str(uuid.uuid4())
    opening = case["opening_statement"]
    SESSIONS[sid] = {
        "session_id": sid, "created_at": datetime.now(timezone.utc).isoformat(),
        "status": "active", "student_name": request.student_name, "case": case,
        "transcript": [] if student_first else [{"role": "patient", "content": opening, "kind": "patient_opening"}],
        "turns": [], "report": None, "lock": asyncio.Lock(),
    }
    db.save_session(SESSIONS[sid])
    audio_bytes, audio_error = (b"", None) if (defer_audio or student_first) else await speech_with_fallback(opening, sid)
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


async def process_turn(session, student_text, with_guidance=True):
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

    if with_guidance:
        async with asyncio.TaskGroup() as tasks:
            patient_task = tasks.create_task(patient_with_audio())
            guidance_task = tasks.create_task(
                assistant_guidance(session["case"], session["transcript"], student_text)
            )
        patient_text, audio_bytes, audio_error = patient_task.result()
        guidance = guidance_task.result().model_dump()
    else:  # fast path: the private guide is fetched separately via /guidance
        patient_text, audio_bytes, audio_error = await patient_with_audio()
        guidance = None
    session["transcript"].extend([
        {"role": "student", "content": student_text, "kind": "student"},
        {"role": "patient", "content": patient_text, "kind": "patient"},
    ])
    turn = {
        "turn_number": len(session["turns"]) + 1, "kind": "conversation",
        "student_text": student_text, "patient_text": patient_text,
        "assistant_guidance": guidance, "timestamp": timestamp,
    }
    session["turns"].append(turn)
    return turn, audio_bytes, audio_error


@app.post("/sessions/{session_id}/turn")
async def submit_turn(session_id: str, text: str = Form(default=""),
                      audio: Optional[UploadFile] = File(default=None), fast: bool = Form(default=False)):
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
            turn, audio_bytes, audio_error = await process_turn(session, student_text, with_guidance=not fast)
        except HTTPException:
            raise
        except Exception:
            logger.exception("Turn processing failed for session %s", session_id)
            raise HTTPException(status_code=502, detail="The AI service could not process this turn. Check backend logs and model access.")
    db.save_session(session)
    return {
        "turn": turn,
        "audio_base64": base64.b64encode(audio_bytes).decode("ascii") if audio_bytes else None,
        "audio_error": audio_error,
        "latency_ms": round((time.perf_counter() - started) * 1000),
    }


@app.post("/sessions/{session_id}/guidance")
async def turn_guidance(session_id: str):
    """Private coaching for the latest turn. Runs after the patient has already replied, so it never delays the conversation."""
    session = get_existing_session(session_id)
    async with session["lock"]:  # snapshot only; the slow model call happens outside the lock
        convo = [t for t in session["turns"] if t["kind"] == "conversation"]
        if not convo:
            raise HTTPException(status_code=400, detail="Ask a question first.")
        case, transcript, last, number = session["case"], list(session["transcript"]), convo[-1]["student_text"], convo[-1]["turn_number"]
    if api_client is None:
        raise HTTPException(status_code=503, detail="OPENAI_API_KEY is not configured.")
    try:
        guidance = await assistant_guidance(case, transcript, last)
    except Exception:
        logger.exception("Guidance failed for session %s", session_id)
        raise HTTPException(status_code=502, detail="The private guide could not respond. Check backend logs.")
    guidance = guidance.model_dump()
    for turn in session["turns"]:
        if turn["turn_number"] == number:
            turn["assistant_guidance"] = guidance
    return {"turn_number": number, "assistant_guidance": guidance}


@app.get("/sessions/{session_id}/opening_audio")
async def opening_audio(session_id: str):
    session = get_existing_session(session_id)
    audio_bytes, audio_error = await speech_with_fallback(session["case"]["opening_statement"], session_id)
    return {"audio_base64": base64.b64encode(audio_bytes).decode("ascii") if audio_bytes else None, "audio_error": audio_error}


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
        db.save_session(session)
        return {"status": "completed", "report": session["report"]}


@app.get("/traits")
async def traits():
    """Anxiety and cooperation descriptions and the nine combined profiles, from the knowledge base."""
    return review.traits_payload()


@app.get("/sessions/{session_id}/review")
async def session_review(session_id: str):
    session = get_existing_session(session_id)
    async with session["lock"]:
        if session["status"] != "completed":
            raise HTTPException(status_code=409, detail="Finish the consultation first. The case is revealed after feedback.")
        out = review.case_review(session["case"], session["transcript"])
        out["examined"] = bool(session.get("exam_findings"))
        return out


@app.get("/history")
async def history():
    return db.history()


@app.get("/history/{session_id}/report")
async def saved_report(session_id: str):
    report = db.get_report(session_id)
    if not report:
        raise HTTPException(status_code=404, detail="No saved report for that consultation.")
    return report


@app.get("/progress")
async def progress():
    return db.progress()


@app.post("/sessions/{session_id}/examine")
async def examine_eye(session_id: str):
    """The student looks at the eye. Returns what the examination shows, without naming the condition."""
    session = get_existing_session(session_id)
    async with session["lock"]:
        if session["status"] != "active":
            raise HTTPException(status_code=409, detail="Consultation has already ended.")
        exam = review.exam_findings(session["case"])
        session["exam_findings"] = exam["findings"]
        return exam


@app.post("/sessions/{session_id}/differential")
async def session_differential(session_id: str):
    """Ranks possible eye conditions (not limited to the case files) from the evidence gathered so far."""
    session = get_existing_session(session_id)
    async with session["lock"]:
        if not any(turn["kind"] == "conversation" for turn in session["turns"]):
            raise HTTPException(status_code=400, detail="Ask at least one question before analysing your findings.")
        stamp = (len(session["turns"]), len(session.get("exam_findings", [])))
        if session.get("differential") and session.get("differential_stamp") == stamp:
            return {"differential": session["differential"], "examined": bool(session.get("exam_findings")), "cached": True}
        if api_client is None:
            raise HTTPException(status_code=503, detail="OPENAI_API_KEY is not configured.")
        try:
            report = await differential_analysis(
                patient_settings(session["case"]), session["transcript"], session.get("exam_findings", [])
            )
        except Exception:
            logger.exception("Differential analysis failed for session %s", session_id)
            raise HTTPException(status_code=502, detail="The diagnostic analysis failed. Check backend logs and model access.")
        session["differential"] = report.model_dump()
        session["differential_stamp"] = stamp
        return {"differential": session["differential"], "examined": bool(session.get("exam_findings"))}


# ---- Eye checkup -> AI results -> scenario ------------------------------------------------

def get_existing(store, key, label):
    item = store.get(key)
    if item is None:
        raise HTTPException(status_code=404, detail=f"{label} not found")
    return item


@app.post("/checkups")
async def create_checkup(checkup: CheckupInput):
    """Steps 1-3: the student's checkup input goes in; the AI clinical results report comes out."""
    if not checkup.has_content():
        raise HTTPException(status_code=400, detail="Enter at least one symptom or examination finding.")
    if api_client is None:
        raise HTTPException(status_code=503, detail="OPENAI_API_KEY is not configured.")
    try:
        report = await analyse_checkup(checkup)
    except Exception:
        logger.exception("Checkup analysis failed")
        raise HTTPException(status_code=502, detail="The clinical results could not be generated. Check backend logs and model access.")
    checkup_id = str(uuid.uuid4())
    CHECKUPS[checkup_id] = {"input": checkup, "report": report.model_dump()}
    return {"checkup_id": checkup_id, "report": CHECKUPS[checkup_id]["report"]}


@app.get("/checkups/{checkup_id}")
async def get_checkup(checkup_id: str):
    item = get_existing(CHECKUPS, checkup_id, "Checkup")
    return {"checkup_id": checkup_id, "input": item["input"].model_dump(), "report": item["report"]}


@app.post("/checkups/{checkup_id}/scenario")
async def create_scenario(checkup_id: str, request: ScenarioRequest):
    """Step 4: select a matching case file, or generate a synthetic scenario, for a suspected condition."""
    item = get_existing(CHECKUPS, checkup_id, "Checkup")
    conditions = [c["condition"] for c in item["report"]["conditions"]]
    if not conditions:
        raise HTTPException(status_code=409, detail="The results report has no suspected conditions.")
    condition = request.condition if request.condition is not None else conditions[0]
    if condition not in conditions:
        raise HTTPException(status_code=400, detail="Choose one of the suspected conditions from the results report.")
    case_id = matching_case_id(condition, CASES)
    if case_id:
        case = (generate_patient_case(CASES[case_id]) if case_id in SIMULATION_DATA
                else json.loads(json.dumps(CASES[case_id])))
        source = "selected"
    else:
        if api_client is None:
            raise HTTPException(status_code=503, detail="OPENAI_API_KEY is not configured.")
        try:
            generated = await generate_scenario(condition, item["input"])
        except Exception:
            logger.exception("Scenario generation failed")
            raise HTTPException(status_code=502, detail="The scenario could not be generated. Check backend logs and model access.")
        case, source = to_case(generated, f"generated-{uuid.uuid4().hex[:8]}"), "generated"
    scenario_id = str(uuid.uuid4())
    SCENARIOS[scenario_id] = {"case": case, "checkup_id": checkup_id, "source": source}
    return {"scenario_id": scenario_id, "source": source, "condition": case["condition"],
            "patient": {**public_case(case), "occupation": case["patient_profile"].get("occupation", "")},
            "opening_statement": case["opening_statement"]}
