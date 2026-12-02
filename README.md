# ModnyVR Voice Patient Simulator

An educational prototype with a FastAPI orchestrator, a synthetic patient, a
private per-turn coaching assistant and an end-of-session assessor. A basic
Streamlit interface supports typed questions or recorded microphone turns.
Each new consultation selects a case at random without showing its diagnosis.

## Important limitations

- **Not clinical software.** The cases, examination suggestions, scores and
  feedback are synthetic drafts and need review and approval by a qualified
  optometrist or ophthalmologist before teaching or assessment use.
- All patient voices are AI-generated. Model output may be inaccurate,
  inconsistent or incomplete; scores are not validated assessments.
- Use synthetic information only. Transcript and case data are sent to OpenAI;
  check your organization's privacy and data policies before use. Do not enter
  real patient information.
- This is a local, single-process prototype: active sessions live only in memory
  and cannot be resumed after restart. SQLite stores history, reports and a
  full synthetic case snapshot. There is no authentication or access control. Do not
  expose either service to an untrusted network, and do not run multiple
  backend workers expecting shared sessions.
- Microphone input is a manually recorded turn, not continuous listening.
  Approximately one second of silence detection, interruption/barge-in, real
  streaming, and direct audio-to-audio conversation are not implemented.
  Response latency is not guaranteed.

## Setup on Windows

Requires Python 3.11 or newer. From this project directory in PowerShell:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Use another installed Python version if 3.13 is unavailable. Edit `.env` and
set `OPENAI_API_KEY` to a valid key with access to the configured models and
appropriate billing. Never commit or share the key. Start the services from
the project directory so `.env` is found:

```powershell
# Terminal 1
.\.venv\Scripts\python.exe -m uvicorn backend.app.main:app --port 8000

# Terminal 2
.\.venv\Scripts\python.exe -m streamlit run frontend\streamlit_app.py
```

Open the URL printed by Streamlit; the backend health endpoint is
http://localhost:8000/health. The health check reports configuration, not
whether the key, billing, or model access actually works.

## Eye-checkup flow (Streamlit app)

The Streamlit app now runs a six-step flow, shown as a progress bar:

1. **Eye checkup**: the student enters symptoms and examination findings (eye, acuity, lids, conjunctiva, cornea, pupils, other). Blank fields count as not examined.
2. **AI-generated results**: `POST /checkups` runs the clinical results agent (`agents/checkup/`). It may suggest any eye condition, not only the two case files; those are marked "other condition".
3. **Clinical results report**: suspected conditions with likelihood, severity, typical symptoms, severity indicators, supporting findings, what is missing, and differential diagnoses, plus urgency and red flags.
4. **Case scenario**: `POST /checkups/{id}/scenario` generates a patient from the matching pathology (pterygium, blepharitis), or has the scenario agent (`agents/scenario/`) generate a synthetic patient for another chosen condition. **Patient traits** (multi-select, a strength of low/medium/high per trait, anxiety, cooperation) are set on this screen.
5. **Practice consultation**: `POST /sessions` with `scenario_id`, then the existing voice/text consultation with the private assistant.
6. **Assessment**: the existing assessor report.

"Skip checkup: use a random case" generates a new synthetic patient for a randomly
selected condition. Checkups and scenarios are held in memory like active
sessions. The checkup flow generates a new patient for a matching pathology,
but does not reconcile that patient with the entered findings. For other
conditions the scenario agent uses the checkup to generate a draft. Generated
scenarios need educator review. The React app in `web/` is unchanged.

## Demo

1. Select any combination of patient traits, an anxiety level and a cooperation
   level, then start a consultation. A case is selected randomly; with only two included cases,
   repeats are possible.
2. The patient opening is spoken when available. Allow microphone access,
   record your question, stop recording, and press **Send to patient**. The
   recording is transcribed and the text is sent to the patient model. You
   can type instead; clear the recording before sending a typed question.
3. Patient replies play automatically when available. If your browser blocks
   autoplay, press play on the audio player. Check the displayed transcript
   and private assistant guidance, and repeat as needed.
4. End the consultation to generate the structured feedback report.

Standalone commands such as `look up`, `please look left`, `look down` and
`look right` are recorded as examination commands and produce no patient speech.
The API returns `command` values such as `look_up`; it does **not** operate a
visual patient or execute examination actions. An Unreal or other client must
implement that integration. Combined instructions and questions are treated
as conversation, not commands.

Each turn returns `latency_ms`: elapsed backend time from receipt of the turn
request through transcription, patient response, coaching and speech
generation, including waiting for the session lock. It excludes microphone
recording, network transfer and browser playback, so it is not end-to-end
silence-to-speech latency. Speech synthesis and coaching run concurrently once
the patient response is ready. If speech generation fails, the completed text
turn remains available and an explicit warning is returned.

Use Chrome or Edge for microphone recording: VS Code's integrated browser may
fail to finish a recording. If recording fails, check browser microphone permission and the selected input
device. If transcription or patient speech fails, check the backend logs,
OpenAI model access, and billing. The health check cannot verify these.

## Configuration

The `.env.example` lists model and voice settings. Model access and pricing
depend on your OpenAI project; select models available to you. The Speech API
model `gpt-4o-mini-tts` is scheduled to shut down on 6 January 2027; OpenAI
recommends migrating to Realtime, which requires a different API workflow.
Consult the current [OpenAI audio documentation](https://developers.openai.com/api/docs/guides/text-to-speech).

## API and extending cases

- `GET /health` and `GET /cases`
- `POST /sessions` with optional `personality_traits` (a list), `anxiety_level`
  and `student_name`; it also accepts an optional `cooperation_level` of
  `low`, `medium` or `high`. Omitting it preserves the legacy trait-based
  behaviour. Each session also samples eight independent behavioural
  dimensions: verbosity, openness, information preference, decision
  involvement, initial trust, time pressure, emotional expression and
  reassurance preference. The optional `behaviour_axes` object can override
  any of these using their snake_case names and `low`, `medium` or `high`.
  Existing explicitly selected traits take precedence over conflicting
  generated dimensions. These are unvalidated simulation choices, not
  population statistics or psychological diagnoses. They stay fixed in the
  case, while the patient's responses can adapt to the consultation. The
  existing frontend has not been changed to expose these extra controls.
  Omitting `case_id` randomly selects an available knowledge-based condition.
  Sessions for the two included conditions generate a synthetic identity,
  subtype, side, disease severity, symptom burden and patient-reportable
  symptoms from the pathology files. Each symptom has its own severity and
  description; `clinical_facts.severity` describes the main complaint only.
  Disease severity and symptom burden are loosely linked, not equivalent.
  Symptoms not selected are recorded as not noticed by the patient, not
  proof that an examination finding is absent. All sampling weights and
  levels are drafts requiring clinical review, not population statistics.
  Findings and case facts are fixed for the session; a case snapshot is saved
  to SQLite but does not enable session resumption. An explicit
  `case_id` and the legacy single `personality` field remain supported for
  integrations. When both personality fields are provided, `personality_traits`
  takes precedence. The response includes patient name and age but not the
  case ID or diagnosis, plus the opening statement and, when available,
  `audio_base64` or `audio_error`.
- `GET /sessions/{session_id}`
- `POST /sessions/{session_id}/turn` using multipart form `text` or `audio`
- `POST /sessions/{session_id}/finish`

Audio uploads are limited to 24 MiB. Commands are returned in the turn response
and included in the transcript for assessment; conversational history sent to
the patient excludes those commands. Concurrent requests for a session are
serialized; ending a session is idempotent.

The hidden case is an educational UX feature, not access control: `GET /cases`
and the local case files still expose the case list, and generated guidance or
feedback can include case-specific clues.

## Agent knowledge

The patient, assistant and assessor implementations are in separate
`backend\app\agents` folders. Patient personality guidance is loaded from
`patient\knowledge\personality_and_behaviour.md` when the backend starts.
`backend\knowledge\C_pathologies\blepharitis.md` and `pterygium.md` provide
the draft structured pathology choices. The generator also uses the supporting
files in `backend\knowledge\shared` and consultation topics in
`backend\knowledge\B_experience_and_examination`. The private assistant
receives the shorter matching summary in `scenario\knowledge` and
`assistant\knowledge\experience_and_examination.md`. The patient receives
only that document's marked patient-experience section, in addition to its
personality guidance and filtered patient-known facts.
These new files cite the supplied source documents and remain unapproved.
`assistant\knowledge\example_disease.md` and
`assessor\knowledge\characteristics.md` preserve the archive's structured data,
including its 36 scenario records, schema, source references and validation
report. The assistant reads selected communication guidance and, for the two
included cases, symptoms and history prompts from the matching condition.
The assessor reads proposed communication criteria as context for its existing
rubric. The archive's full files, scenario records and source quotations are
not sent to the models. The patient does not receive pathology background or
the assistant-only parts of the communication guide.

The scenario generator builds the case used by the patient, assistant and
assessor; it is not restricted to the assessor. The separate AI scenario writer
for other checkup conditions defaults to the assessor's configured model but
can use `OPENAI_SCENARIO_MODEL` independently. This is a model setting, not
assessor-only access.

The backend reads these Markdown files at startup; it does not open the ZIP at
runtime. Malformed or missing active sections prevent startup. The assistant
reports unavailable condition background in its prompt for other case IDs;
new cases need a reviewed mapping before source-specific background is used.

The personality guidance is adapted from the supplied
`clinical_knowledge_v0.3.zip` (personality axes, profiles and dynamic behaviour).
The source calls the middle level `moderate`; this app calls it `medium`.
These proposals and the source's clinical knowledge and assessment rubric
await expert review. The source's 36 scenarios are not used for session
selection and its proposed rubric does not replace the existing scores.
Background is not proof that a symptom or finding applies to the assigned case.
Behaviour changes are model-guided, not guaranteed or validated state
transitions. Restart the backend after editing active knowledge.

Add a JSON file in `backend\cases` following the existing case structure and
using a unique `case_id`, then restart the backend. The session compiles a
stable copy of the selected case and personality before the role-specific
prompts are generated. Only put patient-known information in `patient_profile`,
`opening_statement` and `clinical_facts`: these fields are passed to the patient
model. Keep diagnosis, examination findings and teaching-only information in
other fields. Clinical content and prompts require educator review;
the prototype does not use retrieval-augmented generation.

## Tests

From the project directory:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

These tests mock OpenAI calls; an actual voice consultation additionally
requires a working API key, model access, microphone and audio playback.

## React web app

`web/` is the Vite + React practice game. It talks to the FastAPI backend and keeps the Streamlit app working as before.

- **Practice**: choose a random hidden case or pick one from the backend case files, set anxiety and cooperation (descriptions come from the knowledge base), and tune personality traits from off to high.
- **During the consultation**: voice or text, eye-movement commands, penlight, a private guide, working notes and a working diagnosis.
- **After**: scored feedback from the assessor agent, the condition revealed from the case file and knowledge base, topic coverage, and a download (text, JSON or PDF via print).
- **History and progress**: saved in SQLite (`backend/modnyvr.db`; set `DB_PATH` to move it).

```bash
# backend, from the project root
python -m uvicorn backend.app.main:app --port 8000
# frontend
cd web && cp .env.example .env && npm install && npm run dev
```

On Render, set `VITE_API_URL` (frontend build) and `ALLOWED_ORIGINS` (backend). New endpoints: `/traits`, `/sessions/{id}/review`, `/history`, `/progress`.
`POST /sessions` also accepts `trait_levels`, for example `{"talkative": "high"}`. Requests without it behave as before.

### Examination and diagnostic analysis

- `POST /sessions/{id}/examine` returns what the eye shows for the hidden case (slit-lamp style findings from the knowledge base, never the condition name). The React eye is drawn to match.
- `POST /sessions/{id}/differential` runs the diagnostic reasoning agent (`backend/app/agents/differential/`). It sees only the transcript, the examination findings shown and the patient settings. It ranks possible conditions from that evidence and is not limited to the case files: other eye conditions are marked "other condition".
- The final report compares the analysis with the actual case.
