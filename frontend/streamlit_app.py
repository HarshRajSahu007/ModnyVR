import base64
import binascii
import html
import os

import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()
BACKEND = os.getenv("BACKEND_URL", "http://localhost:8000").rstrip("/")
HTTP_TIMEOUT = float(os.getenv("BACKEND_TIMEOUT_SECONDS", "20"))
TURN_TIMEOUT = float(os.getenv("TURN_TIMEOUT_SECONDS", "180"))

st.set_page_config(page_title="ModnyVR | Virtual Patient", page_icon="✦", layout="wide")
st.markdown("""
<style>
    .stApp { background: #f8f4ea; color: #12294d; font-family: "Segoe UI", sans-serif; }
    .block-container { max-width: 1360px; padding-top: 2.2rem; padding-bottom: 4rem; }
    [data-testid="stSidebar"] { background: #e6eefa; border-right: 1px solid #dde7f5; }
    [data-testid="stSidebar"] [data-testid="stSidebarContent"] { padding-top: 2rem; }
    h1, h2, h3, h4 { color: #12294d !important; letter-spacing: -0.035em; }
    p, label { color: #2c3e5c; }
    .brand { display: flex; align-items: center; gap: 12px; margin-bottom: 1.5rem; }
    .brand-mark { width: 42px; height: 42px; display: grid; place-items: center;
        background: #1f4f99; color: white; border-radius: 13px; font-size: 23px; }
    .brand-name { font-size: 20px; font-weight: 750; color: #12294d; letter-spacing: -.05em; }
    .brand-sub { color: #6b7a90; font-size: 10px; font-weight: 700;
        letter-spacing: .16em; text-transform: uppercase; }
    .eyebrow { color: #1f4f99; font-size: 11px; font-weight: 750;
        letter-spacing: .16em; text-transform: uppercase; margin-bottom: 10px; }
    .hero { border-radius: 24px; padding: 48px 46px; color: #fff;
        background: radial-gradient(circle at 88% 12%, #5b8fd6 0, transparent 34%),
        linear-gradient(120deg, #12294d, #1f4f99); }
    .hero .eyebrow { color: #c9dcf5; }
    .hero h1 { color: white !important; font-size: clamp(2.4rem, 5vw, 4rem);
        line-height: 1.05; max-width: 680px; margin: 0 0 20px; font-weight: 700; }
    .hero p { color: #dbe8fa; font-size: 1.05rem; line-height: 1.65; max-width: 600px; margin: 0; }
    .hero-foot { color: #c9dcf5; margin-top: 30px; font-size: .79rem; letter-spacing: .03em; }
    .section-label { color: #6b7a90; font-size: 11px; font-weight: 750;
        letter-spacing: .14em; text-transform: uppercase; margin: 1.8rem 0 .65rem; }
    .feature { min-height: 220px; background: white; border: 1px solid #dde7f5;
        border-radius: 17px; padding: 22px; box-shadow: 0 5px 20px rgba(30, 70, 58, .035); }
    .feature-number { color: #1f4f99; font-size: 12px; font-weight: 750; }
    .feature-title { color: #12294d; font-size: 16px; font-weight: 700; margin: 12px 0 7px; }
    .feature-copy { color: #6b7a90; font-size: 13px; line-height: 1.55; }
    .consult-header { background: #fff; border: 1px solid #dde7f5; border-radius: 20px;
        padding: 24px 28px; margin-bottom: 1.25rem; display: flex; justify-content: space-between;
        align-items: center; gap: 16px; flex-wrap: wrap; }
    .consult-header h1 { font-size: 1.9rem; margin: 0 0 5px; line-height: 1.15; }
    .consult-header p { color: #6b7a90; margin: 0; font-size: .9rem; }
    .status-pill { background: #e3edfb; color: #2a5fae; border: 1px solid #c9dcf5;
        border-radius: 99px; padding: 8px 13px; font-size: 12px; font-weight: 700; white-space: nowrap; }
    .message { border-radius: 16px; padding: 15px 18px; margin: 10px 0; line-height: 1.6;
        font-size: .95rem; overflow-wrap: anywhere; }
    .message-label { display: block; font-size: 10px; font-weight: 800; letter-spacing: .13em;
        text-transform: uppercase; margin-bottom: 5px; }
    .patient { background: #e8f0fb; color: #12294d; border: 1px solid #dbe8fa; }
    .patient .message-label { color: #2a5fae; }
    .student { background: #f4f1e8; color: #2c3e5c; border: 1px solid #e3eaf5; margin-left: 12%; }
    .student .message-label { color: #6b7a90; }
    .command { background: #faf4e5; color: #725b27; border: 1px solid #f0e2bc; }
    .command .message-label { color: #a77c20; }
    .st-key-conversation_card, .st-key-assistant_card { background: #fff; border-color: #dde7f5 !important;
        border-radius: 20px; box-shadow: 0 5px 24px rgba(30, 70, 58, .035); }
    div.stButton > button { border-radius: 11px; font-weight: 650; min-height: 44px; }
    div.stButton > button[kind="primary"] { background: #1f4f99; border-color: #1f4f99; color: white; }
    div.stButton > button[kind="primary"] p { color: white; }
    div.stButton > button[kind="primary"]:hover { background: #173d78; border-color: #173d78; color: white; }
    [data-testid="stCaptionContainer"] p { color: #6b7a90; }
    .steps { display: flex; gap: 8px; flex-wrap: wrap; margin: 0 0 1.4rem; }
    .step { border: 1px solid #dde7f5; background: #fff; color: #6b7a90; border-radius: 99px;
        padding: 7px 13px; font-size: 12px; font-weight: 700; }
    .step.done { background: #e3edfb; color: #2a5fae; border-color: #c9dcf5; }
    .step.now { background: #1f4f99; color: #fff; border-color: #1f4f99; }
    .cond-card { background: #fff; border: 1px solid #dde7f5; border-radius: 14px; padding: 14px 18px; margin: 8px 0; }
    .tag { display: inline-block; border-radius: 99px; padding: 2px 10px; font-size: 11px; font-weight: 750;
        margin-left: 8px; background: #e3edfb; color: #2a5fae; }
    .tag.high { background: #fde8e6; color: #a3332b; } .tag.moderate { background: #faf4e5; color: #8a6a1d; }
    .safety { color: #6b7a90; font-size: 12px; line-height: 1.6; margin: 1rem 0 0; }
    @media (max-width: 640px) {
        .block-container { padding-top: 1rem; }
        .hero { padding: 32px 24px; }
        .consult-header { padding: 20px; }
        .student { margin-left: 4%; }
    }
</style>
""", unsafe_allow_html=True)

for key, default in [
    ("session_id", None), ("conversation", []), ("last_turn", None), ("report", None),
    ("patient", None), ("last_audio", None), ("last_audio_error", None),
    ("autoplay_audio", False), ("last_latency_ms", None),
    ("stage", "checkup"), ("checkup_id", None), ("results", None), ("scenario", None),
]:
    if key not in st.session_state:
        st.session_state[key] = default


def format_api_error(response):
    if response is None:
        return "The backend returned an unexpected response."
    try:
        payload = response.json()
        detail = payload.get("detail", payload) if isinstance(payload, dict) else payload
        if isinstance(detail, (dict, list)):
            return str(detail)
        if detail:
            return str(detail)
    except ValueError:
        pass
    text = getattr(response, "text", "").strip()
    return text or f"Request failed with HTTP {getattr(response, 'status_code', 'unknown status')}."


def get(path):
    response = requests.get(BACKEND + path, timeout=HTTP_TIMEOUT)
    if not response.ok:
        raise RuntimeError(format_api_error(response))
    try:
        return response.json()
    except ValueError:
        raise RuntimeError("The backend returned invalid JSON.")


def post(path, **kwargs):
    kwargs.setdefault("timeout", TURN_TIMEOUT)
    response = requests.post(BACKEND + path, **kwargs)
    if not response.ok:
        raise RuntimeError(format_api_error(response))
    try:
        return response.json()
    except ValueError:
        raise RuntimeError("The backend returned invalid JSON.")


def safe_text(value):
    return html.escape(str(value or ""), quote=True)


STAGES = ["Eye checkup", "AI results", "Results report", "Case scenario", "Practice consultation", "Assessment"]


def current_step():
    if st.session_state.report:
        return 6
    if st.session_state.session_id:
        return 5
    return {"checkup": 1, "results": 3, "scenario": 4}[st.session_state.stage]


def render_steps():
    now = current_step()
    pills = "".join(
        f'<span class="step {"done" if i + 1 < now else "now" if i + 1 == now else ""}">{i + 1}. {name}</span>'
        for i, name in enumerate(STAGES)
    )
    st.markdown(f'<div class="steps">{pills}</div>', unsafe_allow_html=True)


def reset_flow():
    for key in ["session_id", "last_turn", "report", "patient", "last_audio", "last_audio_error",
                "last_latency_ms", "checkup_id", "results", "scenario"]:
        st.session_state[key] = None
    st.session_state.conversation = []
    st.session_state.autoplay_audio = False
    st.session_state.stage = "checkup"


with st.sidebar:
    st.markdown("""
    <div class="brand">
        <div class="brand-mark">✦</div>
        <div><div class="brand-name">modnyvr</div><div class="brand-sub">Clinical learning lab</div></div>
    </div>
    <div class="eyebrow">Your practice session</div>
    """, unsafe_allow_html=True)
    st.subheader("Set the scene")
    st.caption("Examine, analyse, then practise on a scenario built from your findings.")
    try:
        health = get("/health")
        if not isinstance(health, dict):
            raise RuntimeError("The backend returned an invalid health response.")
        cases_available = isinstance(health.get("cases_loaded"), int) and health["cases_loaded"] > 0
        setup_supported = health.get("session_setup_version") == 2
        connected = True
    except (requests.RequestException, RuntimeError) as error:
        connected = False
        cases_available = False
        setup_supported = False
        st.error(f"Could not connect to the backend: {error}")
    if connected and not cases_available:
        st.error("No cases are available. Check the backend configuration.")
    if connected and not setup_supported:
        st.error("Restart the backend to enable randomized cases and multiple patient traits.")
    if connected and health.get("checkup_flow_supported") is not True:
        st.warning("Restart the backend to enable the eye-checkup flow.")
    if st.button("Skip checkup: use a random case", use_container_width=True,
                 disabled=not (cases_available and setup_supported) or bool(st.session_state.session_id)):
        st.session_state.scenario = None
        st.session_state.stage = "scenario"
        st.rerun()
    if st.button("Start over", use_container_width=True):
        reset_flow()
        st.rerun()
    st.divider()
    st.markdown('<div class="eyebrow">System status</div>', unsafe_allow_html=True)
    if connected:
        st.success("Backend connected")
        if health.get("openai_configured") is not True:
            st.warning("OpenAI key is missing.")
        else:
            st.caption("OpenAI key configured")
    st.markdown(
        '<p class="safety">Synthetic education only. Not for real-patient diagnosis or treatment. '
        'Patient speech is AI-generated.</p>', unsafe_allow_html=True,
    )

TRAITS = ["anxious", "calm", "reserved", "talkative", "confused", "conservative", "uncooperative"]
CHECKUP_FIELDS = [
    ("presenting_symptoms", "Presenting symptoms", "e.g. gritty, red right eye for 3 weeks, worse in the morning"),
    ("visual_acuity", "Visual acuity", "e.g. R 6/6, L 6/6 unaided"),
    ("lids_and_lashes", "Lids and lashes", "e.g. crusting at the lash bases, red lid margins"),
    ("conjunctiva_and_sclera", "Conjunctiva and sclera", "e.g. fleshy triangular growth on the nasal side"),
    ("cornea", "Cornea", "e.g. clear, no staining"),
    ("pupils_and_anterior_chamber", "Pupils and anterior chamber", "e.g. PERRLA, chamber deep and quiet"),
    ("other_findings", "Other findings", "anything else from the checkup"),
]

if not st.session_state.session_id:
    render_steps()
    stage = st.session_state.stage

    if stage == "checkup":
        st.markdown('<div class="eyebrow">Step 1 · Eye examination / checkup</div>', unsafe_allow_html=True)
        st.header("Enter your examination findings")
        st.caption("Use synthetic or teaching findings only. Fill in what you have; blank fields count as "
                   "not examined, not as normal.")
        with st.form("checkup_form"):
            eye = st.radio("Eye", ["right", "left", "both", "not stated"], index=3, horizontal=True)
            values = {key: st.text_area(label, placeholder=hint, height=70) for key, label, hint in CHECKUP_FIELDS}
            submitted = st.form_submit_button("Analyse findings", type="primary", use_container_width=True,
                                              disabled=not (connected and health.get("checkup_flow_supported") is True))
        if submitted:
            if not any(v.strip() for v in values.values()):
                st.warning("Enter at least one symptom or examination finding.")
            else:
                try:
                    with st.spinner("The AI is analysing your findings..."):
                        data = post("/checkups", json={"eye": eye, **values})
                    if not isinstance(data, dict) or not data.get("checkup_id") or not isinstance(data.get("report"), dict):
                        raise RuntimeError("The backend returned an incomplete results response.")
                    st.session_state.checkup_id = data["checkup_id"]
                    st.session_state.results = data["report"]
                    st.session_state.stage = "results"
                    st.rerun()
                except (requests.RequestException, RuntimeError) as error:
                    st.error(f"Analysis failed: {error}")
        st.markdown('<p class="safety">Synthetic education only. Not for real-patient diagnosis or treatment.</p>',
                    unsafe_allow_html=True)

    elif stage == "results":
        results = st.session_state.results
        st.markdown('<div class="eyebrow">Steps 2 and 3 · AI-generated clinical results report</div>', unsafe_allow_html=True)
        st.header("Clinical results report")
        st.write(results.get("summary", ""))
        st.caption(f"Urgency indicated by the findings: **{results.get('urgency', 'unclear')}**")
        for item in results.get("conditions", []):
            other = "" if item.get("in_reference_records") else '<span class="tag">other condition</span>'
            st.markdown(
                f'<div class="cond-card"><b>{safe_text(item.get("condition"))}</b>'
                f'<span class="tag {safe_text(item.get("likelihood"))}">{safe_text(item.get("likelihood"))} likelihood</span>'
                f'<span class="tag">severity: {safe_text(item.get("severity"))}</span>{other}</div>',
                unsafe_allow_html=True,
            )
            with st.expander("Symptoms, severity indicators, findings and differentials"):
                for title, key in [("Typical symptoms", "typical_symptoms"), ("Severity indicators", "severity_indicators"),
                                   ("Supporting findings", "supporting_findings"), ("Against or still missing", "against_or_missing"),
                                   ("Differential diagnoses", "differential_diagnoses")]:
                    st.markdown(f"**{title}**")
                    for line in item.get(key) or ["None noted."]:
                        st.write("• " + line)
        first, second, third = st.columns(3)
        for column, title, key in [(first, "Red flags noted", "red_flags_noted"),
                                   (second, "Missing information", "missing_information"),
                                   (third, "Suggested next steps", "suggested_next_steps")]:
            with column:
                st.subheader(title)
                for line in results.get(key) or ["None noted."]:
                    st.write("• " + line)
        st.caption(results.get("information_quality_note", ""))
        st.warning(results.get("caveat", "Educational reasoning aid only; not a diagnosis."))
        names = [c["condition"] for c in results.get("conditions", [])]
        chosen = st.selectbox("Build a practice patient for", names, help="Defaults to the most likely condition.") if names else None
        back, go = st.columns(2)
        if back.button("Edit findings", use_container_width=True):
            st.session_state.stage = "checkup"
            st.rerun()
        if go.button("Build case scenario", type="primary", use_container_width=True, disabled=chosen is None):
            try:
                with st.spinner("Preparing a matching patient..."):
                    scenario = post(f"/checkups/{st.session_state.checkup_id}/scenario", json={"condition": chosen})
                if not isinstance(scenario, dict) or not scenario.get("scenario_id"):
                    raise RuntimeError("The backend returned an incomplete scenario response.")
                st.session_state.scenario = scenario
                st.session_state.stage = "scenario"
                st.rerun()
            except (requests.RequestException, RuntimeError) as error:
                st.error(f"Scenario failed: {error}")

    else:
        scenario = st.session_state.scenario
        st.markdown('<div class="eyebrow">Step 4 · Case scenario and patient traits</div>', unsafe_allow_html=True)
        st.header("Your practice patient")
        if scenario:
            origin = "Matched to an existing case file" if scenario.get("source") == "selected" else "Generated from your results"
            patient = scenario.get("patient", {})
            st.markdown(
                f'<div class="cond-card"><b>{safe_text(patient.get("patient_name"))}</b>, {safe_text(patient.get("patient_age"))}'
                f' &nbsp;·&nbsp; {safe_text(patient.get("occupation"))}<span class="tag">{safe_text(origin)}</span><br>'
                f'Scenario for suspected: <b>{safe_text(scenario.get("condition"))}</b><br>'
                f'<i>"{safe_text(scenario.get("opening_statement"))}"</i></div>', unsafe_allow_html=True)
        else:
            st.info("A random case will be chosen and its diagnosis kept hidden.")
        st.subheader("Patient traits")
        traits = st.multiselect(
            "Patient traits", TRAITS, default=["anxious"], format_func=str.capitalize,
            help="Choose any combination. Conservative means cautious about unfamiliar approaches.",
        )
        trait_levels = {}
        if traits:
            columns = st.columns(min(3, len(traits)))
            for index, trait in enumerate(traits):
                trait_levels[trait] = columns[index % len(columns)].select_slider(
                    f"{trait.capitalize()} strength", ["low", "medium", "high"], value="medium", key=f"level_{trait}")
        anxiety = st.select_slider("Anxiety level", ["low", "medium", "high"], value="high")
        cooperation = None
        if connected and health.get("cooperation_level_supported") is True:
            cooperation = st.select_slider("Cooperation level", ["low", "medium", "high"], value="medium")
        student = st.text_input("Student name", "Student optometrist")
        back, go = st.columns(2)
        if back.button("Back", use_container_width=True):
            st.session_state.stage = "results" if st.session_state.results else "checkup"
            st.rerun()
        if go.button("Start practice consultation", type="primary", use_container_width=True,
                     disabled=not (cases_available and setup_supported)):
            try:
                with st.spinner("Preparing your patient..."):
                    session_options = {"personality_traits": traits, "anxiety_level": anxiety, "student_name": student}
                    if trait_levels:
                        session_options["trait_levels"] = trait_levels
                    if scenario:
                        session_options["scenario_id"] = scenario["scenario_id"]
                    if cooperation is not None:
                        session_options["cooperation_level"] = cooperation
                    data = post("/sessions", json=session_options)
                if not isinstance(data, dict) or not data.get("session_id") or not isinstance(data.get("patient"), dict):
                    raise RuntimeError("The backend returned an incomplete session response.")
                opening = data.get("opening_statement")
                if not isinstance(opening, str) or not opening.strip():
                    raise RuntimeError("The backend returned no opening statement.")
                st.session_state.session_id = data["session_id"]
                st.session_state.patient = data["patient"]
                st.session_state.conversation = [{"role": "patient", "content": opening}]
                st.session_state.last_turn = None
                st.session_state.report = None
                st.session_state.last_audio = data.get("audio_base64")
                st.session_state.last_audio_error = data.get("audio_error")
                st.session_state.autoplay_audio = bool(st.session_state.last_audio)
                st.session_state.last_latency_ms = None
                st.rerun()
            except (requests.RequestException, RuntimeError) as error:
                st.error(str(error))
    st.stop()

render_steps()
patient_name = safe_text(st.session_state.patient.get("patient_name", "Synthetic patient"))
status = "Consultation complete" if st.session_state.report else "Consultation in progress"
st.markdown(
    '<div class="brand"><div class="brand-mark">✦</div><div><div class="brand-name">modnyvr</div>'
    '<div class="brand-sub">Clinical learning lab</div></div></div>'
    f'<div class="consult-header"><div><div class="eyebrow">Virtual consultation</div>'
    f'<h1>Meet your patient</h1><p>{patient_name} &nbsp;·&nbsp; Synthetic patient</p></div>'
    f'<div class="status-pill">{status}</div></div>',
    unsafe_allow_html=True,
)

left, right = st.columns([1.7, 1], gap="large")
with left:
    with st.container(border=True, key="conversation_card"):
        st.markdown('<div class="eyebrow">The consultation</div>', unsafe_allow_html=True)
        st.subheader("Patient conversation")
        st.caption("Listen closely, ask questions, and let the story unfold.")
        for msg in st.session_state.conversation:
            role = msg["role"]
            style = "patient" if role == "patient" else "command" if role == "command" else "student"
            label = "Patient" if role == "patient" else "Look-direction command" if role == "command" else "You"
            st.markdown(
                f'<div class="message {style}"><span class="message-label">{label}</span>'
                f'{safe_text(msg.get("content"))}</div>', unsafe_allow_html=True,
            )
        if st.session_state.last_audio:
            try:
                audio_bytes = base64.b64decode(st.session_state.last_audio, validate=True)
                if audio_bytes:
                    st.caption("AI-generated patient voice. If playback does not start, press play.")
                    st.audio(audio_bytes, format="audio/mpeg", autoplay=st.session_state.autoplay_audio)
                    st.session_state.autoplay_audio = False
                else:
                    st.warning("Audio playback is unavailable for this response.")
            except (ValueError, binascii.Error):
                st.warning("Audio playback is unavailable for this response.")
        if st.session_state.last_audio_error:
            st.warning(f"Patient voice unavailable: {st.session_state.last_audio_error} The text response is available above.")
        if st.session_state.last_latency_ms is not None:
            st.caption(f"Turn latency: {st.session_state.last_latency_ms} ms")
        st.divider()
        st.markdown('<div class="eyebrow">Your turn</div>', unsafe_allow_html=True)
        st.subheader("Speak to your patient")
        st.caption("Record, stop, then send. Your recording is transcribed and sent as text.")
        input_key = f"{st.session_state.session_id}_{len(st.session_state.conversation)}"
        audio = st.audio_input("Record your question", key=f"mic_{input_key}", disabled=st.session_state.report is not None)
        if audio is not None:
            st.caption("Recording ready. Send it, or delete it to type instead.")
        typed = st.text_input(
            "Or type a question", placeholder="What would you like to ask?",
            key=f"text_{input_key}", disabled=st.session_state.report is not None,
        )
        if st.button("Send to patient", type="primary", use_container_width=True, disabled=st.session_state.report is not None):
            try:
                if audio is not None and typed.strip():
                    st.warning("Use either the recording or the typed question. Delete one before sending.")
                    st.stop()
                if audio is None and not typed.strip():
                    st.warning("Record or type a question first.")
                    st.stop()
                with st.spinner("Listening and preparing a response..."):
                    if audio is not None:
                        data = post(
                            f"/sessions/{st.session_state.session_id}/turn",
                            files={"audio": ("student_question.wav", audio.getvalue(), "audio/wav")},
                        )
                    else:
                        data = post(f"/sessions/{st.session_state.session_id}/turn", data={"text": typed})
                if not isinstance(data, dict) or not isinstance(data.get("turn"), dict):
                    raise RuntimeError("The backend returned an incomplete turn response.")
                turn = data["turn"]
                kind = turn.get("kind", "conversation")
                st.session_state.conversation.append({
                    "role": "command" if kind == "command" else "student", "content": turn.get("student_text", ""),
                })
                if kind != "command" and turn.get("patient_text"):
                    st.session_state.conversation.append({"role": "patient", "content": turn["patient_text"]})
                st.session_state.last_audio = None if kind == "command" else data.get("audio_base64")
                st.session_state.last_turn = turn
                st.session_state.last_audio_error = data.get("audio_error")
                st.session_state.autoplay_audio = bool(st.session_state.last_audio)
                latency = data.get("latency_ms", turn.get("latency_ms"))
                st.session_state.last_latency_ms = latency if isinstance(latency, (int, float)) else None
                st.rerun()
            except (requests.RequestException, RuntimeError) as error:
                st.error(f"Turn failed: {error}")
        if st.button("End consultation and assess", use_container_width=True, disabled=st.session_state.report is not None):
            try:
                with st.spinner("Reviewing your consultation..."):
                    result = post(f"/sessions/{st.session_state.session_id}/finish")
                st.session_state.report = result["report"]
                st.rerun()
            except (requests.RequestException, RuntimeError, KeyError) as error:
                st.error(str(error))

with right:
    with st.container(border=True, key="assistant_card"):
        st.markdown('<div class="eyebrow">Here to support you</div>', unsafe_allow_html=True)
        st.subheader("Private assistant")
        st.caption("For your eyes only. Never spoken to the patient.")
        last = st.session_state.last_turn
        if last and last.get("kind") == "command":
            st.info("Look-direction command received. No patient response or private assistant guidance is generated.")
        elif last:
            guidance = last.get("assistant_guidance")
            if isinstance(guidance, dict):
                st.info(guidance.get("observation", ""))
                if guidance.get("missed_questions"):
                    st.markdown("**Potential gaps to explore**")
                    for item in guidance["missed_questions"]:
                        st.write("• " + item)
                if guidance.get("suggested_next_question"):
                    st.markdown("**A possible next question**")
                    st.success(guidance["suggested_next_question"])
                if guidance.get("examination_prompt"):
                    st.markdown("**Examination prompt**")
                    st.write(guidance["examination_prompt"])
                if guidance.get("safety_note"):
                    st.warning(guidance["safety_note"])
            else:
                st.info("No assistant guidance was returned for this turn.")
        else:
            st.info("Your assistant will share guidance after your first question.")
        st.divider()
        st.caption("Start with open questions, clarify the history, and respond to your patient's concerns.")

if st.session_state.report:
    report = st.session_state.report
    st.divider()
    st.markdown('<div class="eyebrow">Your learning review</div>', unsafe_allow_html=True)
    st.header("Consultation feedback")
    st.write(report.get("overall_summary", ""))
    scores = report.get("scores", {})
    if scores:
        st.subheader("Performance rubric")
        columns = st.columns(min(4, len(scores)))
        for index, (name, value) in enumerate(scores.items()):
            score_label = f"{value}/4" if value is not None else "Not assessed"
            columns[index % len(columns)].metric(name.replace("_", " ").title(), score_label)
        scored_count = sum(value is not None for value in scores.values())
        st.caption(f"{scored_count}/{len(scores)} categories assessed. Scores are formative feedback, not a formal grade.")
    first, second = st.columns(2)
    with first:
        st.subheader("Strengths")
        for item in report.get("strengths", []):
            st.write("• " + item)
        st.subheader("Missed opportunities")
        for item in report.get("missed_opportunities", []):
            st.markdown("**" + item.get("area", item.get("item", "")) + "**")
            if item.get("issue"):
                st.write(item["issue"])
            st.write(item.get("why_it_matters", ""))
            if item.get("evidence"):
                st.caption("Evidence: " + item["evidence"])
    with second:
        for title, key in [
            ("Clinical reasoning", "clinical_reasoning"), ("Communication", "communication_feedback"),
            ("Examination", "examination_feedback"), ("Red-flag review", "red_flag_review"),
        ]:
            st.subheader(title)
            st.write(report.get(key, ""))
    st.subheader("Learning plan")
    for item in report.get("suggested_learning_plan", []):
        st.write("• " + item)
    if report.get("evidence_quotes"):
        with st.expander("Transcript evidence"):
            for quote in report["evidence_quotes"]:
                st.write(quote)
    st.warning(report.get("assessor_caveat", "Educational feedback only; requires educator review."))
    if st.button("Clear and start another case"):
        reset_flow()
        st.rerun()
