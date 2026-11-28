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
    .stApp { background: #f5f7f6; color: #1b3435; font-family: "Segoe UI", sans-serif; }
    .block-container { max-width: 1360px; padding-top: 2.2rem; padding-bottom: 4rem; }
    [data-testid="stSidebar"] { background: #eaf1ee; border-right: 1px solid #d5e3dd; }
    [data-testid="stSidebar"] [data-testid="stSidebarContent"] { padding-top: 2rem; }
    h1, h2, h3, h4 { color: #173c38 !important; letter-spacing: -0.035em; }
    p, label { color: #304c49; }
    .brand { display: flex; align-items: center; gap: 12px; margin-bottom: 1.5rem; }
    .brand-mark { width: 42px; height: 42px; display: grid; place-items: center;
        background: #176f60; color: white; border-radius: 13px; font-size: 23px; }
    .brand-name { font-size: 20px; font-weight: 750; color: #173c38; letter-spacing: -.05em; }
    .brand-sub { color: #66827a; font-size: 10px; font-weight: 700;
        letter-spacing: .16em; text-transform: uppercase; }
    .eyebrow { color: #16806b; font-size: 11px; font-weight: 750;
        letter-spacing: .16em; text-transform: uppercase; margin-bottom: 10px; }
    .hero { border-radius: 24px; padding: 48px 46px; color: #fff;
        background: radial-gradient(circle at 88% 12%, #4b9e8c 0, transparent 34%),
        linear-gradient(120deg, #123f3c, #1d6e5f); }
    .hero .eyebrow { color: #b7e5d7; }
    .hero h1 { color: white !important; font-size: clamp(2.4rem, 5vw, 4rem);
        line-height: 1.05; max-width: 680px; margin: 0 0 20px; font-weight: 700; }
    .hero p { color: #dbefe9; font-size: 1.05rem; line-height: 1.65; max-width: 600px; margin: 0; }
    .hero-foot { color: #b7e5d7; margin-top: 30px; font-size: .79rem; letter-spacing: .03em; }
    .section-label { color: #6a827c; font-size: 11px; font-weight: 750;
        letter-spacing: .14em; text-transform: uppercase; margin: 1.8rem 0 .65rem; }
    .feature { min-height: 220px; background: white; border: 1px solid #e0eae5;
        border-radius: 17px; padding: 22px; box-shadow: 0 5px 20px rgba(30, 70, 58, .035); }
    .feature-number { color: #16806b; font-size: 12px; font-weight: 750; }
    .feature-title { color: #173c38; font-size: 16px; font-weight: 700; margin: 12px 0 7px; }
    .feature-copy { color: #6b817b; font-size: 13px; line-height: 1.55; }
    .consult-header { background: #fff; border: 1px solid #e0eae5; border-radius: 20px;
        padding: 24px 28px; margin-bottom: 1.25rem; display: flex; justify-content: space-between;
        align-items: center; gap: 16px; flex-wrap: wrap; }
    .consult-header h1 { font-size: 1.9rem; margin: 0 0 5px; line-height: 1.15; }
    .consult-header p { color: #718781; margin: 0; font-size: .9rem; }
    .status-pill { background: #e3f3eb; color: #237b60; border: 1px solid #cce9d9;
        border-radius: 99px; padding: 8px 13px; font-size: 12px; font-weight: 700; white-space: nowrap; }
    .message { border-radius: 16px; padding: 15px 18px; margin: 10px 0; line-height: 1.6;
        font-size: .95rem; overflow-wrap: anywhere; }
    .message-label { display: block; font-size: 10px; font-weight: 800; letter-spacing: .13em;
        text-transform: uppercase; margin-bottom: 5px; }
    .patient { background: #e9f4ef; color: #193e35; border: 1px solid #d6eae0; }
    .patient .message-label { color: #218267; }
    .student { background: #f2f5f5; color: #2b4441; border: 1px solid #e5ece9; margin-left: 12%; }
    .student .message-label { color: #758b84; }
    .command { background: #faf4e5; color: #725b27; border: 1px solid #f0e2bc; }
    .command .message-label { color: #a77c20; }
    .st-key-conversation_card, .st-key-assistant_card { background: #fff; border-color: #e0eae5 !important;
        border-radius: 20px; box-shadow: 0 5px 24px rgba(30, 70, 58, .035); }
    div.stButton > button { border-radius: 11px; font-weight: 650; min-height: 44px; }
    div.stButton > button[kind="primary"] { background: #176f60; border-color: #176f60; color: white; }
    div.stButton > button[kind="primary"] p { color: white; }
    div.stButton > button[kind="primary"]:hover { background: #115b4e; border-color: #115b4e; color: white; }
    [data-testid="stCaptionContainer"] p { color: #536e67; }
    .safety { color: #758b84; font-size: 12px; line-height: 1.6; margin: 1rem 0 0; }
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


with st.sidebar:
    st.markdown("""
    <div class="brand">
        <div class="brand-mark">✦</div>
        <div><div class="brand-name">modnyvr</div><div class="brand-sub">Clinical learning lab</div></div>
    </div>
    <div class="eyebrow">Your practice session</div>
    """, unsafe_allow_html=True)
    st.subheader("Set the scene")
    st.caption("Each consultation begins with a randomly selected, undisclosed case.")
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
    traits = st.multiselect(
        "Patient traits",
        ["anxious", "calm", "reserved", "talkative", "confused", "conservative", "uncooperative"],
        default=["anxious"], format_func=str.capitalize,
        help="Choose any combination. Conservative means cautious about unfamiliar approaches.",
    )
    anxiety = st.select_slider("Anxiety level", ["low", "medium", "high"], value="high")
    cooperation = None
    if connected and health.get("cooperation_level_supported") is True:
        cooperation = st.select_slider("Cooperation level", ["low", "medium", "high"], value="medium")
    student = st.text_input("Student name", "Student optometrist")
    if connected and not cases_available:
        st.error("No cases are available. Check the backend configuration.")
    if connected and not setup_supported:
        st.error("Restart the backend to enable randomized cases and multiple patient traits.")
    if st.button("Start new consultation", type="primary", use_container_width=True, disabled=not (cases_available and setup_supported)):
        try:
            with st.spinner("Preparing your patient..."):
                session_options = {
                    "personality_traits": traits, "anxiety_level": anxiety, "student_name": student,
                }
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

if not st.session_state.session_id:
    st.markdown("""
    <div class="hero">
        <div class="eyebrow">A safe space to learn</div>
        <h1>Better conversations.<br>More confident care.</h1>
        <p>Practice your clinical conversations with a virtual patient, get thoughtful guidance,
        and build confidence one consultation at a time.</p>
        <div class="hero-foot">VOICE + TEXT &nbsp; / &nbsp; PRIVATE GUIDANCE &nbsp; / &nbsp; REFLECTIVE FEEDBACK</div>
    </div>
    <div class="section-label">Your learning experience</div>
    """, unsafe_allow_html=True)
    for column, number, title, copy in zip(
        st.columns(3),
        ["01 / MEET", "02 / EXPLORE", "03 / REFLECT"],
        ["A patient, not a case label", "A conversation that adapts", "Feedback that helps you grow"],
        [
            "Begin with an unknown scenario and discover the story through your questions.",
            "Talk or type naturally. A private assistant helps you identify opportunities to explore.",
            "Finish the consultation to review your strengths and areas for further practice.",
        ],
    ):
        with column:
            st.markdown(
                f'<div class="feature"><div class="feature-number">{number}</div>'
                f'<div class="feature-title">{title}</div><div class="feature-copy">{copy}</div></div>',
                unsafe_allow_html=True,
            )
    st.info("Choose patient traits in the sidebar, then start a consultation. For microphone recording, use Chrome or Edge.")
    st.stop()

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
            columns[index % len(columns)].metric(name.replace("_", " ").title(), f"{value}/4")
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
        for key in ["session_id", "last_turn", "report", "patient", "last_audio", "last_audio_error", "last_latency_ms"]:
            st.session_state[key] = None
        st.session_state.conversation = []
        st.session_state.autoplay_audio = False
        st.rerun()
