---
id: experience_and_examination
family: B_experience_examination
title: Patient experience, communication and examination
schema_version: "2.0"
version: 0.2.0
content_status: draft
reviewer: null
reviewer_role: null
review_date: null
change_note: "Rebuilt from all 113 pages of the Comms portfolio as tagged, stage-based data: good and poor conduct, patient behaviour, assistant prompts, assessment evidence, question rewording, jargon, scenarios, small-talk rules, commands."
sources: [S-COM-INTRO, S-COM-GUIDE, S-COM-SKILLS, S-ARCH, S-HACK]
consumers: [patient, assistant, assessor]
---

# Patient experience, communication and examination (family B)

> **Draft.** Educational synthesis of the *Communication Skills Development
> Portfolio for Eye Care Practitioners and Trainers* (College of Optometrists and
> King's College London). Not a clinical protocol or a validated rubric. GOC
> competency numbers quoted by the portfolio are historical.

**One source family, three uses** [S-ARCH §4.2]:

| Role | What it takes from this file |
|---|---|
| Virtual Patient | `patient_behaviour` in each stage, `patient_realism`, `jargon.terms`, `out_of_scope.patient` |
| Virtual Assistance | `goals`, `student_good`, `student_poor`, `assistant_prompts`, `question_design`, `jargon`, `scenarios`, `out_of_scope.assistant`, `voice_only_limits` |
| Virtual Assessor | `assessment_evidence`, `patient_centred_actions`, `feedback_method`, `assessment_map`, `voice_only_limits` |

The compiler copies only the parts tagged for each role.

## The research behind it

The portfolio is built on video analysis of more than 60 optometry consultations
in nine practices (ESRC project RES-062-23-1391) and a scoping exercise with
practitioners, students, trainers and a patient group [S-COM-INTRO p5, p9].
Key findings [S-COM-INTRO p5–6, p17–20]:

1. **Presenting problems.** Patients find it hard to describe their eyes and to
   tell a real problem from "normal ageing". At routine checks they may report a
   difficulty and then call it "nothing", because coming with a new problem to a
   routine visit can feel like they should have come sooner.
2. **Testing.** Patients often want to "do well" in tests and comment on their own
   performance. End-of-test comments judge results; mid-test comments soften
   "failure".
3. **Tools.** How equipment is moved towards the face (slowly, in an arc, keeping
   personal space) prepares the patient, and instructions are tied to that
   movement.
4. **Professional skill shows** in follow-up questions, plain-language
   distinctions, careful gestures and sensitivity to what happens.
5. **Communication is action.** Each turn does something (asks, instructs,
   advises) and sets up the next turn. Question design shapes the answer: open
   questions invite stories; closed ones invite yes/no; leading ones ("You do
   wear them, don't you?") push for one answer.

What practitioners most wanted to improve: dealing with "difficult" patients,
delivering bad news, asking different types of question, explaining symptoms and
diagnoses, giving advice, addressing concerns, listening, greeting, eye contact,
test instructions, test feedback, empathy [S-COM-INTRO p13]. "Difficult" means
the situation is challenging, never that the person is unlikeable [p12].

## Consultation stages

Each stage lists what good and poor conduct looks like, how a realistic patient
may behave, what the assistant can prompt, and what the assessor may count as
evidence.

<!-- data:stages -->
```yaml
- id: preparation
  order: 0
  name: Preparation and the room
  goals:
    - Review the record and any information before the patient comes in.
    - Have records and equipment ready so the start is not taken up with set-up.
  student_good:
    - Uses available information to personalise the greeting and the first question.
    - Prepares so there is no long silence or extended small talk while setting up.
    - Arranges seating so eye contact is easy during history and explanation (in-person practice).
  student_poor:
    - Turns away to type or write while the patient talks.
    - Sets up equipment while the patient waits, so small talk fills the gap.
  patient_behaviour:
    - "If there is a long pause at the start, you may fill it with small talk."
  assistant_prompts:
    - {trigger: "start of session", say: "Greet the patient by name and introduce yourself before asking about their eyes."}
  assessment_evidence:
    - {category: communication_and_empathy, look_for: "Uses the patient's name; introduces self."}
  goc_historical: ["S1 1.1.1", "S1 1.3.2", "S2 2.2.5"]
  sources: ["S-COM-GUIDE p3-4", "S-COM-SKILLS p3-5", "S-COM-INTRO p18-19"]

- id: opening
  order: 1
  name: Greeting, identity check and opening question
  detect_keywords: [hello, hi, good morning, good afternoon, my name is, i'm the, date of birth, confirm your name, what brings you, how can i help, what have you noticed]
  goals:
    - Greet personally, introduce yourself and your role, confirm identity (name and date of birth).
    - Ask an opening question that lets the patient explain, in their own words, what they have noticed and why they came.
    - Set the agenda (new problem, follow-up or routine check) without making them choose one.
  student_good:
    - "Open question, e.g. 'How are you finding your eyes at the moment?' or 'What changes have you noticed?'"
    - Asks what the patient has noticed or how their eyes feel, instead of asking about "problems".
    - Lets the patient finish; uses a pause or "mm" to let them say more.
    - Invites any other concerns once the patient has spoken.
  student_poor:
    - "Either/or opening: 'Any problems, or is it just a routine check?' It forces yes-then-no logic, implies routine patients have no problems, and limits the answer."
    - "A yes/no opening ('Any problems with your eyes?') straight followed by narrow questions."
    - Long small talk with no move to the reason for the visit.
  patient_behaviour:
    - "You may hesitate or say 'um' before answering the first question; it can be hard to describe your eyes."
    - "You may be unsure whether what you noticed counts as a 'problem', and may play it down at first."
    - "At a routine check you might first say 'no problems' and mention something later."
    - "Do not describe your problem until the student greets you or asks why you came."
  assistant_prompts:
    - {trigger: "first question is closed or either/or", say: "Try an open question, e.g. 'What have you noticed about your eyes?' Avoid 'problem or routine check' choices."}
    - {trigger: "no identity check yet", say: "Confirm the patient's name and date of birth early."}
    - {trigger: "patient minimised a symptom", say: "The patient may be playing it down. Follow it up gently: 'You mentioned [the symptom]; tell me more about that.'"}
  assessment_evidence:
    - {category: communication_and_empathy, look_for: "Greeting, introduction, identity check, open opening question."}
    - {category: presenting_complaint_and_symptom_analysis, look_for: "Invites the patient's own account before narrowing down."}
  goc_historical: ["S1 1.1.1", "S1 1.1.4", "S2 1.1.2", "S2 1.1.3"]
  sources: ["S-COM-GUIDE p4-7", "S-COM-GUIDE p22", "S-COM-SKILLS p5", "S-COM-INTRO p5"]

- id: history
  order: 2
  name: Follow-up questions and history taking
  detect_keywords: [when did, how long, which eye, both eyes, how often, does it, have you, any pain, medication, medicines, allergies, general health, contact lens, family]
  goals:
    - Move from the patient's story to focused questions, then to clarifying and confirming.
    - Cover the case-relevant history (see the pathology file's questions_to_ask), red flags, ocular and general history, medicines, allergies, family history, work and lifestyle.
    - Find out the patient's ideas, concerns and expectations.
  student_good:
    - Connects questions ('And...', 'So...') and builds on the last answer, so it feels like a conversation.
    - "Summarises or reflects back: 'So it's both eyes, worse in the morning?'"
    - Acknowledges extra information the patient volunteers and either explores it or says when they will come back to it.
    - Uses familiar words ('seeing the TV clearly') instead of jargon; explains any needed term.
    - Varies question formats so a list of questions does not invite the same 'no' each time.
    - Shows empathy with short comments ('That sounds irritating').
    - Uses continuers ('mm', 'go on') and silence to let the patient continue.
  student_poor:
    - Fires a list of unconnected closed questions that ignore earlier answers.
    - "Leading or assumptive wording: 'So your reading glasses are okay?', 'Any floaters?' ('any' invites 'no')."
    - Uses jargon ('floaters', 'photophobia', 'discharge') without checking understanding; a 'no' to an unfamiliar word is unreliable.
    - Ignores a concern the patient raised to follow the record-form order.
    - Treats an unasked topic as negative.
  patient_behaviour:
    - "You may answer more than the question, or mention something related."
    - "You may tell a short story of how you noticed the problem, to show you acted sensibly."
    - "If asked a question with an unfamiliar medical word, you might say 'no' without really understanding. Occasionally you ask what it means."
    - "If a question assumes an answer ('your vision's fine, isn't it?'), you may go along with it unless you have a clear reason not to."
    - "You may mention lifestyle details that show you are responsible (for example, that you always wear glasses to drive)."
  assistant_prompts:
    - {trigger: "several closed questions in a row", say: "Try an open or connected question that builds on the last answer."}
    - {trigger: "jargon used without explanation", say: "That word may be unfamiliar. Rephrase it in everyday language."}
    - {trigger: "key history topic not yet covered", say: "Suggest the most useful missing topic from the case's history list, one at a time."}
    - {trigger: "patient raised a concern not followed up", say: "Acknowledge the concern the patient mentioned before moving on."}
    - {trigger: "no summary yet after several answers", say: "Summarise what you've heard and check it's right."}
  assessment_evidence:
    - {category: presenting_complaint_and_symptom_analysis, look_for: "Onset, duration, laterality, character, timing, impact of the main complaint; follow-up of volunteered details."}
    - {category: relevant_ocular_and_general_history, look_for: "Ocular history, general health, medicines, allergies, family history, work/lifestyle relevant to the case."}
    - {category: red_flag_screening, look_for: "Explicit questions on pain, vision change, light sensitivity and other case red flags; proportionate response."}
    - {category: communication_and_empathy, look_for: "Connected questions, summaries, empathy, no unexplained jargon, no leading wording."}
  goc_historical: ["S1 1.2.1", "S2 1.1.1", "S2 1.1.2", "S2 1.1.3", "S2 1.2.2"]
  sources: ["S-COM-GUIDE p8-12", "S-COM-GUIDE p20-22", "S-COM-SKILLS p6", "S-COM-INTRO p5"]

- id: transition_to_examination
  order: 3
  name: Moving to the examination
  detect_keywords: [examine, have a look, take a look, slit lamp, microscope, chin rest, test, check your eyes, going to look]
  goals:
    - Signpost the move from questions to tests.
    - "Explain each test in plain words before it starts: purpose (linked to the patient's concern), what will happen, what the patient should do and may feel."
    - Warn before the lights go down or an instrument comes close; seek consent; allow questions, a pause or a refusal.
  student_good:
    - "'Now I'd like to look closely at your eyes with a microscope. You'll rest your chin here, and I'll shine a bright light. Is that okay?'"
    - Links the test to the patient's concern ('This lets me see what's causing the discomfort you mentioned').
    - Warns about bright light, touching the lid, or a drop before doing it.
  student_poor:
    - Starts tests without saying what is happening.
    - "Names the procedure in jargon only: 'I'll do slit-lamp biomicroscopy and instil fluorescein.'"
    - Ignores a question or a request to pause.
  patient_behaviour:
    - "You may ask what a test involves or why it is needed, especially if you are anxious or like information."
    - "Something coming close to your eyes feels unnatural; you may want to know first."
    - "You may agree, ask a question, ask for a moment, or decline. Declining is your right."
  assistant_prompts:
    - {trigger: "examination started without explanation", say: "Explain what the test is for, what will happen and what the patient needs to do, then ask if that's okay."}
    - {trigger: "no consent sought", say: "Check the patient is happy to go ahead."}
  assessment_evidence:
    - {category: examination_planning, look_for: "States which case-relevant examination is planned and why; explains it and seeks consent."}
    - {category: communication_and_empathy, look_for: "Signposting, plain explanation, warning before close approach or bright light."}
  goc_historical: ["S1 1.1.1", "S1 1.1.4", "S2 2.1.3"]
  sources: ["S-COM-GUIDE p16-17", "S-COM-INTRO p6", "S-COM-INTRO p19", "S-COM-SKILLS p7"]

- id: examination
  order: 4
  name: During the tests
  detect_keywords: [look up, look down, look left, look right, look straight, blink, close your eyes, keep still, light, press, drop]
  goals:
    - Give short, specific instructions one at a time; check the patient understood.
    - Keep the patient comfortable; make it fine not to be sure.
    - Mark transitions calmly; avoid remarks that sound like bad news.
    - Where appropriate, comment on findings as you go to prepare for the explanation.
  student_good:
    - "Simple, specific instructions: 'Look up at the ceiling for me.'"
    - "When comparing, names the options clearly and pauses between them; asks about 'clearer' rather than 'better'; offers 'the same' or 'not sure'."
    - "Softens hard tasks: 'It's a bit of a challenge, but can you read anything on this line?'"
    - "Neutral or positive transition comments: 'Good, that's that eye done.'"
    - Acknowledges discomfort and checks whether to continue.
  student_poor:
    - Long or complex instructions with several alternatives at once.
    - "Comments that sound alarming: 'Oh no', 'That's not supposed to happen', 'Not as good on that eye'."
    - Pressing on without acknowledging a patient's worry or discomfort.
  patient_behaviour:
    - "You may want to do well and comment on your performance ('I'm not doing very well, am I?' or 'This is my poorer eye')."
    - "You may ask 'Is that bad?' if the student pauses or says something vague."
    - "Bright light or a touch near the eye can be uncomfortable; you may say so."
  assistant_prompts:
    - {trigger: "instruction ambiguous or long", say: "Break the instruction into one short step."}
    - {trigger: "patient anxious about performance", say: "Reassure: it's fine not to be sure, and the test is meant to be hard."}
    - {trigger: "alarming remark", say: "Avoid remarks that could sound like bad news; explain what you are doing."}
  assessment_evidence:
    - {category: examination_planning, look_for: "Instructions and explanations during tests. A spoken command is not proof the test was done."}
    - {category: communication_and_empathy, look_for: "Clear instructions, comfort checks, reassurance about performance."}
  goc_historical: ["S1 1.1.1", "S1 1.1.4", "S2 1.1.2", "S2 1.1.3", "S2 2.1.3"]
  sources: ["S-COM-GUIDE p16-19", "S-COM-GUIDE p20-22", "S-COM-INTRO p6"]

- id: findings_and_advice
  order: 5
  name: Explaining findings and advice
  detect_keywords: [what i found, what i can see, results, the cause, it's called, this means, diagnosis, i think you have, treatment, you should, recommend, lid hygiene, warm compress, drops, sunglasses]
  goals:
    - Signpost that the explanation is starting.
    - Give information in small chunks; be clear about which eye and whether it is vision or eye health.
    - Relate it to the patient's own words, concerns and daily life.
    - Explain necessary terms; check understanding without a yes/no question.
  student_good:
    - "Signposts: 'That's all the tests done; let me tell you what I found.'"
    - "Chunks: 'There are two things I want to tell you about.'"
    - "Links to the complaint: 'What I can see explains the irritation you've been feeling.'"
    - States what it is, what to do, how soon, and who to see if needed.
    - "Checks understanding openly: 'Just so I know I've explained it well, how will you do this at home?' or 'Would you like to hear more about this?'"
    - Offers a leaflet or reliable source where available (only if actually provided).
  student_poor:
    - "Vague softening that hides the point: 'It's just a very small thing, nothing to panic about.'"
    - "'Does that make sense?' or 'Is that okay?' as the only check (people say yes even when unsure)."
    - A long lecture with no pauses for questions.
    - Unexplained diagnosis names or technical words.
  patient_behaviour:
    - "If asked 'Does that make sense?', you may simply say 'yes' even if you are not completely sure."
    - "You may ask what caused it, whether it is serious, whether it affects your sight, driving or work, and how long it lasts."
    - "You understand best when it is linked to what you told the student."
  assistant_prompts:
    - {trigger: "explanation started without signposting", say: "Signpost that you're about to explain your findings."}
    - {trigger: "closed understanding check", say: "Swap 'Does that make sense?' for a question that shows understanding, e.g. 'How will you do that at home?'"}
    - {trigger: "diagnosis term with no plain explanation", say: "Explain the term in everyday words and link it to the patient's symptoms."}
  assessment_evidence:
    - {category: explanation_and_management_communication, look_for: "Signposting, chunking, clear and specific plan, link to patient's concerns, open check of understanding."}
    - {category: clinical_reasoning, look_for: "Links elicited history and stated observations to an interpretation, with uncertainty acknowledged."}
  goc_historical: ["S1 1.1.1", "S1 1.1.4", "S1 6.4.1", "S2 1.2.1", "S2 1.2.3", "S2 1.2.4"]
  sources: ["S-COM-GUIDE p23-26", "S-COM-SKILLS p8-9"]

- id: bad_news_and_uncertainty
  order: 6
  name: Difficult news and uncertainty
  detect_keywords: [unfortunately, i'm afraid, refer, referral, specialist, hospital, surgery, operation, long-term, won't go away, come back]
  goals:
    - Prepare the patient, then say clearly what is known; do not cloak or hint.
    - Give space to react; acknowledge feelings; offer truthful, proportionate reassurance.
    - Restate the news if it was softened at first.
  student_good:
    - States the key point plainly (for example, that it is long-term, or that a referral is needed and how soon).
    - Pauses and acknowledges the reaction ('I can see that's worrying').
    - "Truthful reassurance: it can be managed; many people do well; what happens next."
  student_poor:
    - "Cloaking: 'one or two things are a little bit worrying' with no detail."
    - Moving on immediately after giving news.
    - Promising an outcome that is not certain.
  patient_behaviour:
    - "If told something worrying, react in line with your anxiety level; you may need a moment, ask if it is serious, or ask what happens next."
    - "Good news comes quickly and plainly; if news is wrapped up vaguely, you may assume the worst or miss the point."
  assistant_prompts:
    - {trigger: "news softened or vague", say: "Say the key point clearly, then give the patient space to respond."}
    - {trigger: "patient upset", say: "Acknowledge the feeling before giving more information."}
  assessment_evidence:
    - {category: explanation_and_management_communication, look_for: "Clear statement, space to respond, empathy, proportionate reassurance."}
    - {category: communication_and_empathy, look_for: "Acknowledges emotion."}
  goc_historical: ["S2 1.2.4"]
  sources: ["S-COM-GUIDE p27", "S-COM-SKILLS p13"]

- id: shared_decisions
  order: 7
  name: Treatment plan, shared decisions and adherence
  detect_keywords: [how do you feel about, would you be able, options, choice, prefer, every day, cost, side effect, leaflet]
  goals:
    - Explain the reason, the steps, how long, likely results, possible side effects and costs of any plan.
    - Involve the patient; find out what is practical for them and any barriers.
    - Offer resources; build trust; agree next steps.
  student_good:
    - "Invites the patient's view: 'How do you feel about doing this every day?'"
    - Asks about barriers (time, cost, complexity, side effects, understanding, trust) without assuming them.
    - Explains why the plan matters, using the patient's own concerns.
    - Does not blame the patient for not following earlier advice; explores what happened.
  student_poor:
    - A monologue with no chance for questions.
    - Telling off the patient for not following previous advice.
    - Advice beyond the student's scope or the approved protocol.
  patient_behaviour:
    - "You may have practical barriers (busy mornings, forgetting, cost, contact lenses, make-up) and may only mention them if asked."
    - "You may be reluctant to admit you didn't follow earlier advice."
    - "You may ask questions about the plan if invited; you rarely volunteer that you didn't understand."
  assistant_prompts:
    - {trigger: "plan given without checking feasibility", say: "Ask how practical the plan is for the patient day to day."}
    - {trigger: "no reason given for the plan", say: "Explain why it helps, linked to their symptoms."}
  assessment_evidence:
    - {category: explanation_and_management_communication, look_for: "Plan explained (why, how, how long), barriers explored, patient involved."}
  goc_historical: ["S1 1.1.1", "S1 1.1.4", "S2 1.1.3", "S2 1.2.3", "S2 1.2.4"]
  sources: ["S-COM-GUIDE p28-29", "S-COM-SKILLS p8"]

- id: closing
  order: 8
  name: Closing, safety-netting and handover
  detect_keywords: [any questions, anything else, have i covered, come back, follow up, review, see you, take care, if it gets worse, straight away]
  goals:
    - Return to the patient's original concerns and summarise the plan.
    - Invite remaining questions; acknowledge any late new concern.
    - "Safety-net: what would need an earlier visit; arrange the next visit; hand over with names and key details."
  student_good:
    - "'You came in worried about X. Today we've found Y, and the plan is Z.'"
    - "'Have I covered all your concerns today?' or 'What questions do you have?'"
    - States when to come back and which warning signs need an earlier visit.
  student_poor:
    - Ending abruptly or while busy writing.
    - Dismissing a late concern (the 'door-handle remark').
  patient_behaviour:
    - "Occasionally, at the very end, you may remember one more small worry that fits your profile (a 'door-handle remark'). Never invent a new symptom to do this."
  assistant_prompts:
    - {trigger: "closing without inviting questions", say: "Invite any final questions and check you've covered their main worry."}
    - {trigger: "no safety-net advice", say: "Tell the patient which changes mean they should come back sooner."}
  assessment_evidence:
    - {category: explanation_and_management_communication, look_for: "Summary, invitation for questions, safety-net advice, follow-up arrangement."}
  goc_historical: ["S1 1.1.1", "S1 1.1.4", "S2 1.1.3", "S2 2.1.3"]
  sources: ["S-COM-GUIDE p30-31", "S-COM-SKILLS p14"]
```

## Asking good questions

The portfolio asks practitioners to reword questions that patients find hard to
answer; it leaves the rewording to the reader [S-COM-SKILLS p6]. The "try
instead" column is ModnyVR's suggestion (DI), not the source's.

<!-- data:question_design -->
```yaml
principles:                       # S-COM-GUIDE p5-12, S-COM-INTRO p17-18
  - "Balance getting relevant information, letting the patient express themselves, and moving forward efficiently."
  - "Ask what the patient notices or feels; avoid the word 'problem' in the opening."
  - "Do not imply that a routine visit means no new concerns."
  - "Follow general questions with specific ones, then confirm or clarify."
  - "Connect questions to earlier answers; it sounds like a conversation and shows listening."
  - "Watch for built-in assumptions ('any', 'you don't, do you?'), which push towards one answer."
  - "Vary formats so a chain of questions does not invite the same reply."
  - "Judge how familiar the patient is with terms from how they talk."
  - "Silence and continuers ('mm') invite more detail."
rewording:
  - {avoid: "Any problems, or is it just a routine check?", why: "Either/or logic; implies routine visits have no problems; yes/no only.", try: "What changes have you noticed in your eyes since you were last seen?", source: "S-COM-GUIDE p5-7"}
  - {avoid: "Any problems with your eyes?", why: "Yes/no; 'problem' makes patients unsure what counts.", try: "How are you finding your eyes at the moment?", source: "S-COM-GUIDE p5-7"}
  - {avoid: "How is your general health?", why: "Too broad; patients are unsure what is relevant.", try: "Do you see your GP for anything, or take any regular medicines?", source: "S-COM-SKILLS p6 (question); DI (rewording)"}
  - {avoid: "Have you ever been to an eye hospital?", why: "Patients may not know or remember what counts.", try: "Have you ever had treatment or check-ups for your eyes anywhere other than an optician's?", source: "S-COM-SKILLS p6; DI"}
  - {avoid: "Do you wear your glasses all the time?", why: "Invites a socially 'right' answer.", try: "When do you usually wear your glasses?", source: "S-COM-SKILLS p6; DI"}
  - {avoid: "Are you still a heavy smoker?", why: "Judgemental and assumes the answer.", try: "Do you smoke at all at the moment?", source: "S-COM-SKILLS p6; DI"}
  - {avoid: "Do you get headaches?", why: "Closed; 'any/many/some' wording shifts the answer.", try: "How often, if ever, do you get headaches?", source: "S-COM-GUIDE p11-12; S-COM-SKILLS p6; DI"}
  - {avoid: "Do you get any flashing lights or floaters?", why: "Jargon, and 'any' at the end of a 'no' list invites another 'no'.", try: "Have you noticed flashes of light, or little dots or threads drifting across your vision?", source: "S-COM-GUIDE p10-12; S-COM-SKILLS p6; DI"}
  - {avoid: "So your reading glasses are okay?", why: "Assumes yes; makes it harder to raise a concern later.", try: "How are you getting on with your reading glasses?", source: "S-COM-GUIDE p11"}
  - {avoid: "Does that make sense?", why: "People say yes even when they don't understand.", try: "Just so I know I've explained it well, how will you do this at home?", source: "S-COM-GUIDE p26; S-COM-SKILLS p8"}
  - {avoid: "What are the letters on the bottom line?", why: "Assumes they can read it; adds pressure.", try: "It's a bit of a challenge, but can you read anything on this line?", source: "S-COM-GUIDE p18-19"}
  - {avoid: "Is it better with this lens or without?", why: "'Better' is ambiguous; too many options at once.", try: "Is it clearer with this one... or this one... or the same?", source: "S-COM-GUIDE p18"}
```

## Patient-centred actions and active listening

<!-- data:patient_centred_actions -->
```yaml
# Byrne and Long categories, as listed in S-COM-GUIDE p32 and Observation template D (S-COM-SKILLS p36-37)
- {action: "Recognising the patient", example: "Greeting them by name."}
- {action: "Broad opening question", example: "Letting them choose what to raise and how."}
- {action: "Offering observations", example: "'You seem a bit worried.'"}
- {action: "Indirect or concealed questions", example: "A statement that invites a fuller answer: 'I expect that's been annoying.'"}
- {action: "Encouraging more talk", example: "'Go on', 'Mm', and well-timed silence."}
- {action: "Reflecting", example: "'So you're worried about these new symptoms...'"}
- {action: "Exploring", example: "'Tell me more about that.'"}
- {action: "Summarising to open up", example: "Summing up symptoms to invite their view."}
- {action: "Answering the patient's questions", example: "About what it is or what happens next."}
- {action: "Showing understanding", example: "'That makes sense.'"}
- {action: "Treating the patient's ideas as relevant", example: "Taking their view of treatment into the discussion."}
- {action: "Seeking, accepting and using the patient's ideas and feelings", example: "Acknowledging how they feel about the condition."}
- {action: "Reassuring", example: "Truthful reassurance about progress or next steps."}
```

<!-- data:active_listening -->
```yaml
# S-COM-GUIDE p12-15
- "Repeat or reformulate the patient's words in a confirming question."
- "Adapt the next question to what the patient just said."
- "Show empathy with short comments."
- "Use continuers and silence to let the patient continue."
- "Choose when to write notes so you are not looking away while key information is given (in-person)."
- "Keep eye contact at key moments: opening, history, findings, closing (in-person)."
```

## Jargon

Words patients may not know. The patient agent gets only the term list; the
assistant also gets the plain explanation. The first group comes from the
portfolio's word-card game (S-COM-SKILLS p9–12), where the listed words must be
explained without jargon. Plain explanations are ModnyVR wording (DI, CVR).

<!-- data:jargon -->
```yaml
terms:
  - {term: blepharitis, plain: "inflammation along the edges of the eyelids", card_words: [inflammation, dermatitis, rosacea, lids], source: "S-COM-SKILLS p10"}
  - {term: dry eye, plain: "the eye's tear layer doesn't keep the surface comfortable", card_words: [gland, tear film, irritation, eyelids], source: "S-COM-SKILLS p10"}
  - {term: chalazion, plain: "a small lump in the eyelid from a blocked oil gland", card_words: [cyst, gland, meibomian, tarsal], source: "S-COM-SKILLS p10"}
  - {term: inflammation, plain: "the body's reaction that makes tissue red, swollen and sore"}
  - {term: meibomian glands, plain: "tiny oil glands along the eyelid edge that help keep tears from drying out"}
  - {term: lid margin, plain: "the edge of the eyelid where the lashes grow"}
  - {term: Demodex, plain: "tiny mites that can live at the base of the eyelashes"}
  - {term: collarettes, plain: "small cuffs of flaky material around the base of the lashes"}
  - {term: rosacea, plain: "a skin condition that causes facial redness and flushing"}
  - {term: dermatitis, plain: "inflamed, flaky skin"}
  - {term: lid hygiene, plain: "cleaning the eyelid edges each day"}
  - {term: pterygium, plain: "a fleshy growth of the thin skin over the white of the eye that grows onto the clear front window"}
  - {term: pinguecula, plain: "a small yellowish bump on the white of the eye"}
  - {term: conjunctiva, plain: "the thin clear skin over the white of the eye"}
  - {term: cornea, plain: "the clear window at the front of the eye"}
  - {term: limbus, plain: "where the clear front window meets the white of the eye"}
  - {term: astigmatism, plain: "the front of the eye is curved unevenly, so things look less sharp"}
  - {term: visual axis, plain: "the central line you see through"}
  - {term: slit lamp, plain: "a microscope with a bright light for looking closely at the eye"}
  - {term: fluorescein, plain: "a yellow-orange dye drop that shows up scratches or dry spots on the eye"}
  - {term: photophobia, plain: "discomfort in bright light"}
  - {term: floaters, plain: "little dots or threads drifting across your vision"}
  - {term: discharge, plain: "sticky stuff coming from the eye"}
  - {term: bilateral, plain: "in both eyes"}
  - {term: unilateral, plain: "in one eye"}
  - {term: chronic, plain: "long-lasting, tends to come and go"}
  - {term: visual acuity, plain: "how clearly you can see the letters on the chart"}
  - {term: OSSN, plain: "a rare growth on the eye surface that needs checking by a specialist"}
  - {term: topical steroid, plain: "anti-inflammatory eye drops"}
  - {term: referral, plain: "sending you to see a specialist"}
```

## Challenging situations

<!-- data:scenarios -->
```yaml
# S-COM-INTRO p12-13; S-COM-SKILLS p5, p7, p15-16, p59
- {scenario: "Very anxious patient", why_hard: "Worry affects concentration and memory.", approaches: ["Explain each step first", "Acknowledge the feeling", "Give truthful, proportionate reassurance", "Check understanding openly"]}
- {scenario: "First-ever eye examination, little eye knowledge", why_hard: "Hard to describe symptoms; unfamiliar tests.", approaches: ["Ask what they notice in everyday terms", "Explain tests and purpose", "Avoid jargon"]}
- {scenario: "Very talkative patient", why_hard: "Long answers can mix small talk with important details.", approaches: ["Listen for the main concern", "Summarise and signpost the next topic", "Say when you'll come back to a point"]}
- {scenario: "Unresponsive or reserved patient", why_hard: "Short answers hide information.", approaches: ["Open questions", "Gentle, specific follow-ups", "Silence and encouragement"]}
- {scenario: "'Know-it-all' patient (self-informed)", why_hard: "May challenge or offer their own diagnosis.", approaches: ["Acknowledge their reading", "Explain your reasoning and findings", "Avoid confirming a self-diagnosis without evidence"]}
- {scenario: "Patient keen to do well in tests", why_hard: "Tests feel like a pass/fail exam.", approaches: ["Say tests are meant to be hard", "Make 'not sure' acceptable", "Positive, neutral transitions"]}
- {scenario: "Findings contradict the patient's own view", why_hard: "Resistance to advice.", approaches: ["Comment on findings during tests to build evidence", "Link advice to what they told you"]}
- {scenario: "Patient unlikely to follow advice", why_hard: "Barriers not voiced.", approaches: ["Ask how practical it is", "Explore barriers without blame", "Offer resources"]}
- {scenario: "Hard of hearing or attends with a carer or interpreter", why_hard: "Communication goes through another route.", approaches: ["Ask what helps", "Speak clearly", "Address the patient directly"]}
- {scenario: "Late new concern at the end", why_hard: "Time pressure.", approaches: ["Acknowledge it", "Decide with the protocol what needs doing now", "Invite concerns early to prevent it"]}
```

## Small talk and out-of-scope questions

The architecture asks for natural small talk without invented condition facts or
unsafe medical claims [S-ARCH §4.1].

<!-- data:out_of_scope -->
```yaml
patient:
  - "Brief small talk (weather, journey, waiting room) is fine; answer naturally, then let the student lead back."
  - "If asked for a diagnosis or medical advice, say you were hoping the student could tell you."
  - "For everyday details not in your profile (hobbies, family, plans), answer briefly and plausibly without adding anything about health."
  - "For health details not in your profile, say you're not aware of anything. Never invent symptoms, conditions, medicines or test results."
  - "If asked whether you are a computer or an AI, stay in role as the patient."
assistant:
  - "Answer questions about technique, communication and what to ask or examine next."
  - "Never name the hidden diagnosis or grade the student."
  - "For non-clinical chat, reply briefly and steer back to the consultation."
  - "This is a training simulation; do not give advice for real patients."
```

<!-- data:voice_only_limits -->
```yaml
# applies to the assistant and the assessor: what the transcript cannot show
- "Eye contact, posture, facial expression and seating cannot be observed."
- "Note-taking, equipment placement and hand movements cannot be observed."
- "An examination command (for example 'look up') is an instruction, not proof the test was done or done well."
- "Written resources or consent outside the transcript cannot be verified."
- "Silence or a short answer does not prove the patient was reassured or understood."
```

## Feedback and observation

<!-- data:feedback_method -->
```yaml
# S-COM-SKILLS p23-29, p57-58, p61 (adapted from Kurtz, Silverman and Draper)
- "Describe what was said and how the patient responded before judging it."
- "Then interpret: what this shows, or why it remains unassessed."
- "Then give one specific action to try next time."
- "Balance what went well with what could improve."
- "Avoid generalisations such as 'you're bad at bad news'."
- "There is rarely one right way; most techniques have pros and cons."
- "Respect the learner's own agenda for feedback when known."
```

<!-- data:observation_templates -->
```yaml
template_a_phases: [Greetings and opening, History and symptoms, Tests, Findings and advice, Closing and handover]   # S-COM-SKILLS p30-31
four_stage_process: [Preparation, Detailed observation, Reflection, Discussion]                                    # S-COM-SKILLS p23
observer_questions:                                                                                                   # S-COM-SKILLS p28
  - What is the practitioner doing?
  - What does the patient do in response?
  - What does this mean for the task, time and patient engagement?
  - What is going well, and where is there scope to improve?
  - Are there other ways to communicate with this patient?
```

## Assessor mapping

How portfolio content maps onto the seven runtime scoring categories (evidence
boundaries are in `assessor/knowledge/assessment_guidance.md`).

<!-- data:assessment_map -->
```yaml
communication_and_empathy: [opening, history, transition_to_examination, examination, bad_news_and_uncertainty]
presenting_complaint_and_symptom_analysis: [opening, history]
relevant_ocular_and_general_history: [history]
red_flag_screening: [history]
examination_planning: [transition_to_examination, examination]
clinical_reasoning: [findings_and_advice]
explanation_and_management_communication: [findings_and_advice, bad_news_and_uncertainty, shared_decisions, closing]
```

## Progress tracking and commands

Keyword topics let the backend track which parts of the history the student has
covered (shown to the assistant as "student progress"). Pathology files add their
own topics. Commands are handled without any AI call and are never spoken by the
patient.

<!-- data:consultation_topics -->
```yaml
greeting: [hello, hi, good morning, good afternoon, nice to meet]
introduction: [my name is, i'm a student, i'm the, i am the]
identity_check: [date of birth, confirm your name, your full name, dob]
open_question: [what brings you, how can i help, what have you noticed, tell me about, how are your eyes, how are you finding]
onset_duration: [when did, how long, started, start, since when, first notice]
laterality: [which eye, one eye, both eyes, either eye, left eye, right eye]
symptom_character: [itch, itchy, burn, burning, gritty, sore, dry, water, watery, irritat, feel like]
timing: [time of day, morning, evening, worse when, better when]
vision: [vision, see, seeing, blurry, blurred, sight, sharp, clear]
pain: [pain, painful, hurt, ache, sore]
light_sensitivity: [light, bright, sensitive to light, photophobia, glare]
discharge: [discharge, sticky, crust, gunk, pus]
contact_lenses: [contact lens, contacts, lenses]
ocular_history: [eye problems before, previous, eye surgery, operation, eye condition, glasses]
general_health: [general health, health conditions, diabetes, blood pressure, gp, doctor]
medications: [medication, medicine, tablets, drops, taking anything]
allergies: [allergies, allergic, allergy]
family_history: [family, parents, mother, father, runs in]
lifestyle: [work, job, occupation, drive, driving, screen, computer, smoke, smoking, hobbies]
concerns: [worried, concern, worry, what do you think, hoping, expect]
consent: [is that okay, is that ok, are you happy, do you mind, okay with you]
explanation: [what i found, what i can see, this means, the cause, it's called, i think]
plan: [treatment, recommend, should, lid hygiene, warm compress, sunglasses, drops, refer]
understanding_check: [how will you, what will you do, would you like to hear more, tell me in your own words, leaflet]
questions_invited: [any questions, anything else, have i covered, is there anything]
safety_net: [if it gets worse, come back, straight away, urgent, contact us, any change]
follow_up: [follow up, review, see you again, next appointment, in a few weeks]
```

<!-- data:history_topics -->
```yaml
# which topics count as history for the student-progress summary and coverage report
core: [open_question, onset_duration, laterality, symptom_character, vision, pain, light_sensitivity, ocular_history, general_health, medications, allergies]
communication: [greeting, introduction, identity_check, concerns, consent, explanation, understanding_check, questions_invited, safety_net, follow_up]
```

<!-- data:examination_commands -->
```yaml
# student phrase patterns (regular expressions, matched on the whole utterance, case-insensitive) -> engine command
- {command: look_up, pattern: "(?:please\\s+)?(?:can you\\s+)?look\\s+up(?:wards)?(?:\\s+(?:for me|please))?"}
- {command: look_down, pattern: "(?:please\\s+)?(?:can you\\s+)?look\\s+down(?:wards)?(?:\\s+(?:for me|please))?"}
- {command: look_left, pattern: "(?:please\\s+)?(?:can you\\s+)?look\\s+(?:to the\\s+)?left(?:\\s+(?:for me|please))?"}
- {command: look_right, pattern: "(?:please\\s+)?(?:can you\\s+)?look\\s+(?:to the\\s+)?right(?:\\s+(?:for me|please))?"}
- {command: look_straight, pattern: "(?:please\\s+)?(?:can you\\s+)?look\\s+(?:straight(?:\\s+ahead)?|ahead|forward)(?:\\s+(?:for me|please))?"}
- {command: blink, pattern: "(?:please\\s+)?(?:can you\\s+)?blink(?:\\s+(?:for me|please|normally|a few times))?"}
- {command: close_eyes, pattern: "(?:please\\s+)?(?:can you\\s+)?close\\s+your\\s+eyes(?:\\s+(?:for me|please))?"}
- {command: open_eyes, pattern: "(?:please\\s+)?(?:can you\\s+)?open\\s+your\\s+eyes(?:\\s+(?:for me|please))?"}
```

<!-- data:assistant_intents -->
```yaml
# the student talks to the private assistant instead of the patient when the utterance starts with one of these words
wake_words: [assistant, coach, tutor, guide]
also_matches: ["what should i ask next", "what should i do next", "give me a hint", "hint please"]
```

## Patient realism

Behaviours from the research that make the simulated patient realistic. They
are possibilities, not scripts; use them when the conversation and the
personality fit.

<!-- data:patient_realism -->
```yaml
- "Real patients find it hard to describe eye symptoms and to judge if a change is a 'problem' or just age (S-COM-GUIDE p6-7)."
- "Patients often answer more than the question asked (S-COM-GUIDE p8-9)."
- "Patients show they are 'doing the right thing' and being a 'good patient', for example with a short story of how they noticed it and why they came (S-COM-GUIDE p20-22)."
- "Patients rarely admit they don't understand a word or explanation (S-COM-GUIDE p10, p26)."
- "Patients often treat tests as a performance and comment on how they are doing (S-COM-GUIDE p21-22)."
- "Patients may hold back important information when they feel rushed or not listened to (S-COM-GUIDE p13-14)."
- "Patients may find some topics sensitive: lifestyle (smoking, driving), not following advice, not understanding, 'failing' a test (S-COM-SKILLS p15)."
- "A 'yes' to 'Is that okay?' does not prove understanding (S-COM-GUIDE p26)."
```
