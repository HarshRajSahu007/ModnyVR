# ModnyVR Multi-Agent Architecture

---

## 1. Architectural Overview

ModnyVR uses a **pre-session context compilation** model with **three distinct AI roles** sharing a single immutable synthetic patient case:

1. **Virtual Patient** *(Priority 1 — Active per turn)*
2. **Virtual Assistance** *(Priority 2 — Private per-turn / on-demand coach)*
3. **Virtual Assessor** *(Stretch / Future — End-of-session evaluator)*

Rather than performing runtime Retrieval-Augmented Generation (RAG) during live voice turns, the system generates and freezes one synthetic patient profile at session creation, then compiles **separate, role-bounded contexts** before conversation begins.

```text
Approved Knowledge Library (A: Personality, B: Guidelines, C: Condition JSONs)
        │
        ▼
Synthetic Patient Generator  ──►  Immutable Session Case (frozen at startup)
        │
        ▼
Pre-Session Context Compiler (no runtime RAG)
   ├──► Virtual Patient Context    (patient_profile, opening_statement, clinical_facts only)
   ├──► Virtual Assistance Context (full case + expected_history + expected_examination + red_flags)
   └──► Virtual Assessor Context   (full case + rubric + full transcript including commands)
```

---

## 2. Agent Roles & Responsibilities

### 2.1 Virtual Patient (`patient_reply` in `backend/app/agents.py`)

- **Purpose:** Role-play one synthetic patient in first person during an optometry consultation.
- **Behaviour:**
  - Responds naturally, concisely (typically 1–3 sentences), and consistently with the compiled `patient_profile` (`personality`, `anxiety_level`, `communication_style`).
  - Practices **progressive disclosure**: reveals facts only when asked a relevant question or when it naturally follows.
  - Stays strictly in character; if a clinical fact is unknown or out of scope, states uncertainty rather than inventing facts.
- **Outputs:** Conversational text (synthesized to speech via TTS in `main.py`).

### 2.2 Virtual Assistance (`assistant_guidance` in `backend/app/agents.py`)

- **Purpose:** Act as a **private educational coach** observing the consultation without speaking as the patient or grading the student.
- **Behaviour:**
  - Reviews the latest student turn and prior transcript.
  - Identifies relevant history domains not yet covered (`missed_questions`, max 3).
  - Suggests one natural next question (`suggested_next_question`) and examination guidance (`examination_prompt`) grounded in `expected_examination`.
  - Surfaces safety notes deferred to educator-approved protocols (`safety_note`) without naming the condition.
- **Outputs:** Structured `AssistantGuidance` JSON (`observation`, `missed_questions`, `suggested_next_question`, `examination_prompt`, `safety_note`, `confidence`).

### 2.3 Virtual Assessor (`assess_session` in `backend/app/agents.py` — Stretch / Future)

- **Purpose:** Provide structured post-consultation educational feedback based solely on recorded transcript evidence.
- **Behaviour:**
  - Scores 7 rubric categories (`0–4` integers or `null` when not assessable via `ScoreBreakdown`):
    1. `communication_and_empathy`
    2. `presenting_complaint_and_symptom_analysis`
    3. `relevant_ocular_and_general_history`
    4. `red_flag_screening`
    5. `examination_planning`
    6. `clinical_reasoning`
    7. `explanation_and_management_communication`
  - Treats unasked topics as *not assessed* rather than negative findings, and treats examination commands (e.g., `look_up`) as instructions only—not proof an examination occurred.
  - Excludes `null` categories from progress totals and shows category coverage; numeric scores are formative, not formal grades.
  - Includes an explicit educational caveat (`assessor_caveat`).
- **Outputs:** Structured `AssessmentReport` JSON.

---

## 3. Role Access Matrix (What Each Role Can and Cannot Access)

Enforcing access boundaries in **application code** (not prompts alone) is critical to prevent diagnostic leakage. In `backend/app/agents.py`, `patient_known_context(case)` explicitly filters the case dictionary before passing it to the Virtual Patient, whereas `case_context(case)` passes the full case to Assistance and Assessor.

| Data / Knowledge Field                                     |              Virtual Patient              |             Virtual Assistance             |       Virtual Assessor *(Future)*       |                   Public Client / Student UI                   |
| :--------------------------------------------------------- | :----------------------------------------: | :----------------------------------------: | :----------------------------------------: | :------------------------------------------------------------: |
| `patient_profile` (name, age, traits, anxiety, style)    |               **Full**               |          **Partial / Full**          |               **Full**               | **Partial** (`name`, `age` only via `public_case`) |
| `opening_statement`                                      |               **Full**               |               **Full**               |               **Full**               |               **Full** (at session start)               |
| `clinical_facts` (patient-reportable symptoms & history) |               **Full**               |               **Full**               |               **Full**               |              **Progressive** (via dialogue)              |
| `condition` / `case_id` (diagnosis label)              |              **MASKED**              |    **Full** *(must not reveal)*    |    **Full** *(must not reveal)*    |                **MASKED** during session                |
| `expected_history` & `disclosure_map`                  |              **MASKED**              |               **Full**               |               **Full**               |                        **MASKED**                        |
| `expected_examination` & hidden slit-lamp findings       |              **MASKED**              |               **Full**               |               **Full**               |                        **MASKED**                        |
| `red_flags` & `management_learning_points`             |              **MASKED**              |               **Full**               |               **Full**               |                        **MASKED**                        |
| `educator_note` & scoring rubric                         |              **MASKED**              |         **MASKED / Partial**         |               **Full**               |                        **MASKED**                        |
| Conversation history (`student` / `patient` turns)     | **Filtered** *(excludes commands)* |               **Full**               |               **Full**               |                         **Full**                         |
| Examination commands (`look_up`, `look_down`, etc.)    |              **MASKED**              | **Full** *(visible in transcript)* | **Full** *(visible in transcript)* |                         **Full**                         |

### Key Non-Negotiable Boundaries

1. **No Diagnosis or Slit-Lamp Leakage to Patient:** The Virtual Patient never receives `condition`, `expected_examination`, `red_flags`, or `management_learning_points`.
2. **No Grading by Assistance:** Virtual Assistance guides and prompts; it does not assign rubric scores or reveal the diagnosis.
3. **Stable Ground Truth:** Direct sessions and checkup-selected cases for the two included conditions generate a draft case from the pathology knowledge; `compile_case()` copies it with the requested traits. The checkup-selected case is not reconciled with the entered findings. A snapshot is saved in SQLite, but active sessions cannot be resumed after a restart.
4. **Concurrency Control:** Each session uses an `asyncio.Lock` so transcript updates and turn numbering cannot race.

---

## 4. Role Switching, Input Routing & Execution Flow

The orchestrator in `backend/app/main.py` (`process_turn`, `submit_turn`, `finish_session`) deterministically routes every student input without relying on an LLM router:

```text
Student Input (Text or Audio → STT)
        │
        ├──[Matches LOOK_COMMAND regex]──────────────────────────► Command Handler
        │   (e.g. "look up", "please look left")                  - Records kind="command" (e.g. "look_up")
        │                                                         - Appends to transcript (for Assistance/Assessor)
        │                                                         - NO patient LLM call, NO TTS audio
        │
        ├──[Normal conversational input while status=="active"]──► Concurrent Turn Execution (asyncio.TaskGroup)
        │                                                         ├─► Task 1: Virtual Patient (patient_reply → TTS)
        │                                                         └─► Task 2: Virtual Assistance (assistant_guidance)
        │                                                         - Appends student + patient turns to transcript
        │                                                         - Returns patient text, audio_base64, guidance, latency_ms
        │
        └──[POST /sessions/{id}/finish]──────────────────────────► Virtual Assessor (assess_session)
            (requires ≥ 1 conversation turn)                      - Evaluates full transcript + case
                                                                  - Marks session status="completed" (idempotent)
```

### Routing Rules

1. **Examination Command Path (`LOOK_COMMAND`):**
   - Standalone commands (`look up`, `look down`, `look left`, `look right`, with optional `please`) are intercepted before any LLM call.
   - They are excluded from the `history` passed to `patient_reply()` so the patient does not reply to slit-lamp positioning instructions, but they **are** kept in `session["transcript"]` so Assistance and Assessor know what instructions were issued.
   - Combined instructions + questions (e.g., *"Look up for me—does that hurt?"*) do not match `fullmatch` and are routed as normal conversation.
2. **Conversational Path (Patient + Assistance in Parallel):**
   - `patient_reply()` receives only `patient_known_context(case)` + conversation history (excluding commands).
   - Once `patient_text` is generated, TTS (`synthesize_speech`) runs in `patient_with_audio()`.
   - In parallel (`asyncio.TaskGroup`), `assistant_guidance()` evaluates the full `case_context(case)` + full `transcript` + `student_text`.
   - If TTS fails, `speech_with_fallback()` returns an explicit `audio_error` warning while preserving the text turn and guidance.
3. **End-of-Session Path (Assessor):**
   - Triggered explicitly by `POST /sessions/{session_id}/finish`.
   - Requires at least one `kind == "conversation"` turn; subsequent calls return the cached `session["report"]`.

---

## 5. Team Integration Interfaces

| Teammate                         | Deliverable                   | Interface with `agent_architecture.md`                                                                                                             |
| :------------------------------- | :---------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Lewis** (Member A)       | `virtual_patient_prompt.md` | Defines the system prompt rules inside `patient_reply()`, constrained to `patient_known_context(case)`.                                          |
| **Khostsetseg** (Member C) | `clinical_knowledge.json`   | Defines pathology schemas (Blepharitis, Pterygium) with explicit separation between patient-reportable `clinical_facts` and clinician-only fields. |
| **Maria** (Member D)       | `patient_generator.py`      | Generates and freezes the synthetic session profile (`compile_case` / generator) consumed by the pre-session compiler.                             |
| **Member E**               | Voice AI prototype            | Connects STT output into `POST /sessions/{id}/turn` and plays `audio_base64` output while tracking end-of-speech to first-audio latency.         |

---

## 6. Planned Improvements & Verification Checklist

- **Prompt & Leakage Testing:** Add automated unit/adversarial tests verifying `patient_known_context()` never includes `condition`, `expected_examination`, or `red_flags`, and that the Virtual Patient does not leak diagnoses across multi-turn conversations.
- **Explicit Assistance Mode (Optional Extension):** Allow students to address the Virtual Assistance directly (e.g., via a UI toggle or push-to-talk "Ask Coach" button) without polluting the Virtual Patient's conversation history.
- **Unreal Engine Command Bus (Stretch):** Emit structured examination command events (`look_up`, `look_down`, `look_left`, `look_right`) over WebSocket/REST to the Unreal Engine slit-lamp client.
