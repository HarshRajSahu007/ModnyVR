import { useEffect, useRef, useState } from "react";
import { api, speak, stopAudio } from "./api.js";
import Explore, { Quote, ExploreFab } from "./Explore.jsx";
import VrInfo from "./VrInfo.jsx";
import { RankFab, RankPage, Toasts, ScannerHUD, XPSummary, CountUp, progress, useProgress, rankOf } from "./Progress.jsx";

const LINKS = [["home", "Home"], ["game", "Consultation"], ["report", "My report"], ["history", "History & progress"]];
const pretty = s => s.replace(/_/g, " ").replace(/^./, c => c.toUpperCase());

function download(name, text, type = "text/plain") {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([text], { type })); a.download = name; a.click();
}

const lashes = () => Array.from({ length: 9 }, (_, i) => {
  const t = 0.12 + i * 0.095, u = 1 - t, x = u * u * 8 + 2 * t * u * 100 + t * t * 192, y = u * u * 60 + 2 * t * u * -10 + t * t * 60;
  return <g key={i}><line x1={x} y1={y} x2={x + (x - 100) * 0.06} y2={y - 9} stroke="#12294d" strokeWidth="1.6" /><circle cx={x + (x - 100) * 0.07} cy={y - 10} r="2.1" fill="#fff" stroke="#cdd6e6" strokeWidth=".5" /></g>;
});

function Eye({ look = [0, 0], size = 260, pupil = 13, view = "none" }) {
  return (
    <svg viewBox="0 0 200 120" width={size} className="eye" aria-label="Patient's eye">
      <path d="M8 60 Q100 -10 192 60 Q100 130 8 60Z" fill="#fff" stroke="#12294d" strokeWidth="3" />
      <g style={{ transform: `translate(${look[0] * 22}px, ${look[1] * 14}px)`, transition: "transform .5s cubic-bezier(.3,1.4,.5,1)" }}>
        <circle cx="100" cy="60" r="30" fill="#4a7fc1" /><circle cx="100" cy="60" r="30" fill="none" stroke="#2a5a9c" strokeWidth="3" />
        <circle cx="100" cy="60" r={pupil} fill="#0e1d36" style={{ transition: "r .7s ease" }} /><circle cx="108" cy="52" r="5" fill="#fff" opacity=".85" />
      </g>
      {view === "wing_growth" && <g><path d="M176 46 Q152 52 127 60 Q152 69 176 76 Z" fill="#e9a5a0" stroke="#c9736d" strokeWidth="1" opacity=".93" />
        <path d="M172 52 Q150 58 130 60 M172 70 Q150 63 130 61 M170 60 L134 60" stroke="#c9473f" strokeWidth=".9" fill="none" opacity=".8" /></g>}
      {view === "lid_margin" && <g><path d="M8 60 Q100 -10 192 60" fill="none" stroke="#cf4a42" strokeWidth="7" opacity=".55" /><path d="M8 60 Q100 130 192 60" fill="none" stroke="#cf4a42" strokeWidth="5" opacity=".4" />{lashes()}</g>}
      <path d="M8 60 Q100 -10 192 60" fill="none" stroke="#12294d" strokeWidth="4" className="lid" />
    </svg>
  );
}

// Home hero eye: glances around on its own (animation only; respects reduced motion).
function IdleEye() {
  const P = [[0, 0], [0.8, -0.3], [0, 0], [-0.8, 0.2], [0, 0.5], [0, 0]]; const [i, setI] = useState(0);
  useEffect(() => { if (matchMedia("(prefers-reduced-motion: reduce)").matches) return; const t = setInterval(() => setI(x => (x + 1) % P.length), 2200); return () => clearInterval(t); }, []);
  return <Eye size={320} look={P[i]} />;
}

function Wake({ onReady }) {
  const [state, setState] = useState("waking");
  useEffect(() => { api.wake().then(h => { setState(h.openai_configured ? "ok" : "nokey"); onReady?.(); }).catch(() => setState("down")); }, []);
  if (state === "ok") return null;
  const msg = { waking: "Waking the server. The first visit after a quiet spell can take up to a minute.",
    nokey: "The server is up, but no OpenAI key is set, so patient replies won't work yet.",
    down: "Couldn't reach the server. Check that the backend is running and VITE_API_URL is right." }[state];
  return <div className={"banner " + state}>{msg}</div>;
}

function Home() {
  return (
    <>
      <section className="hero">
        <div>
          <p className="kicker">Clinical learning lab</p>
          <h1>Take the history. Examine the eye. Find the diagnosis.</h1>
          <p className="lead">Interview a virtual patient, decide how anxious and cooperative they are, examine the eye, then get feedback from AI agents that work from a clinical knowledge base.</p>
          <div className="row"><a className="btn" href="#game">Start a consultation</a><a className="btn ghost" href="#history">See my progress</a></div>
        </div>
        <div className="stage"><IdleEye /></div>
      </section>
      <Quote />
      <section className="cards">
        {[["01", "Tune the patient", "Set anxiety, cooperation and personality traits yourself, each from low to high."],
          ["02", "Take the history", "Talk or type, ask for eye movements, use the penlight. A private guide nudges you when you miss something."],
          ["03", "Learn from it", "Scored feedback, the conditions the AI agents predict from your findings, the real case revealed afterwards, and your progress over time."]].map(([n, t, d]) =>
          <article key={n} className="card"><span className="kicker">{n}</span><h3>{t}</h3><p>{d}</p></article>)}
      </section>
      <VrInfo />
      <p className="fine">Synthetic education only. Not for real-patient diagnosis or treatment. Patient speech is AI-generated.</p>
    </>
  );
}

const TOPICS = [["onset", "When it started", /how long|when did|start|begin|since|ago/i], ["symptoms", "Pain, itch or redness", /pain|hurt|itch|grit|red|burn|water|discharge|sore/i],
  ["vision", "Changes in vision", /vision|sight|blur|see\b/i], ["flags", "Red-flag symptoms", /sudden|flash|float|curtain|shadow|loss/i],
  ["eyehx", "Eye history", /surgery|glasses|contact|previous|injur|history/i], ["health", "Health and medicines", /medic|allerg|diabet|health|condition|tablet/i],
  ["life", "Work and lifestyle", /work|job|sun|wind|screen|outdoor|smok|hobby/i], ["exam", "Examined the eye", /look (up|down|left|right)|examin|let me check/i]];
const KIND = /sorry|understand|worr|thank|please|must be|sounds|reassur|no rush|take your time/i;

const LOW3 = [["low", "Low"], ["medium", "Medium"], ["high", "High"]], OFF4 = [["", "Off"], ["low", "Low"], ["medium", "Medium"], ["high", "High"]];
const TRAIT_LIST = [["talkative", "Talkative", "Chatty, drifts off topic"], ["reserved", "Reserved", "Short answers, needs gentle follow-up"],
  ["confused", "Confusion", "Misreads medical terms"], ["conservative", "Conservative", "Cautious about new approaches"],
  ["uncooperative", "Sceptical", "Hesitant at first, not hostile"], ["calm", "Calm", "Measured and steady"],
  ["impatient", "Impatient", "Short on time, wants quick answers"], ["forgetful", "Forgetful", "Unsure of dates and details"],
  ["hard_of_hearing", "Hard of hearing", "Needs questions repeated or spoken clearly"], ["embarrassed", "Embarrassed", "Shy about the problem, slow to open up"]];
// Dropdown list: anxiety is driven by the Anxiety level slider, every other trait by its own level.
const DROPDOWN = [["anxious", "Anxious"], ...TRAIT_LIST.map(([k, l]) => [k, l])];
const PRESETS = [["Easy", "low", "high"], ["Standard", "medium", "medium"], ["Challenging", "high", "low"]];

function buildRequest(st) {
  const levels = { ...st.levels }; const traits = Object.keys(levels).filter(k => levels[k]);
  if (st.anxiety !== "low") { traits.push("anxious"); levels.anxious = st.anxiety; }
  if (!traits.length) { traits.push("calm"); levels.calm = "medium"; }
  return { case_id: st.case || undefined, personality: traits[0], personality_traits: traits, anxiety_level: st.anxiety,
    cooperation_level: st.coop, trait_levels: levels, student_name: st.name || "Student optometrist" };
}

function Slider({ label, hint, steps, value, onChange }) {
  const idx = Math.max(0, steps.findIndex(x => x[0] === value));
  return (
    <div className="metric" title={hint}><div className="mhead"><label>{label}</label><b className="lvlname">{steps[idx][1]}</b></div>
      <input type="range" min="0" max={steps.length - 1} step="1" value={idx} onChange={e => onChange(steps[+e.target.value][0])} aria-label={label} />
      <div className="ticks">{steps.map(x => <span key={x[0] || "off"}>{x[1]}</span>)}</div>
    </div>
  );
}

function TraitDropdown({ st, setSt }) {
  const [open, setOpen] = useState(false); const ref = useRef();
  useEffect(() => { const h = e => !ref.current?.contains(e.target) && setOpen(false); addEventListener("mousedown", h); return () => removeEventListener("mousedown", h); }, []);
  const on = k => k === "anxious" ? st.anxiety !== "low" : !!st.levels[k];
  const chosen = DROPDOWN.filter(([k]) => on(k));
  const set = (k, v) => setSt(p => k === "anxious" ? { ...p, anxiety: v ? (p.anxiety === "low" ? "medium" : p.anxiety) : "low" }
    : { ...p, levels: { ...p.levels, [k]: v ? (p.levels[k] || "medium") : undefined } });
  const all = () => setSt(p => ({ ...p, anxiety: p.anxiety === "low" ? "medium" : p.anxiety, levels: Object.fromEntries(TRAIT_LIST.map(([k]) => [k, p.levels[k] || "medium"])) }));
  const none = () => setSt(p => ({ ...p, anxiety: "low", levels: {} }));
  return (
    <div className="ms" ref={ref}>
      <div className="msbox" role="button" tabIndex={0} aria-haspopup="listbox" aria-expanded={open} onClick={() => setOpen(!open)} onKeyDown={e => (e.key === "Enter" || e.key === " ") && (e.preventDefault(), setOpen(!open))}>
        {chosen.length ? chosen.map(([k, l]) => <span key={k} className="tagx">{l}<b role="button" aria-label={"Remove " + l} onClick={e => { e.stopPropagation(); set(k, false); }}>×</b></span>) : <span className="muted">Choose traits…</span>}
        <span className="caret">{open ? "▴" : "▾"}</span>
      </div>
      {open && <div className="menu" role="listbox">
        <label className="opt all"><input type="checkbox" checked={chosen.length === DROPDOWN.length} onChange={e => e.target.checked ? all() : none()} />Select all</label>
        {DROPDOWN.map(([k, l]) => <label key={k} className="opt"><input type="checkbox" checked={on(k)} onChange={e => set(k, e.target.checked)} />{l}</label>)}
      </div>}
    </div>
  );
}

function Setup({ st, setSt, kb, busy, err, onStart }) {
  const prof = kb?.profiles?.find(p => p.anxiety === st.anxiety && p.cooperation === st.coop);
  const setLevel = (t, v) => setSt(p => ({ ...p, levels: { ...p.levels, [t]: v || undefined } }));
  return (
    <section className="panel setup">
      <p className="kicker">Set up the patient</p><h2>Patient traits</h2>
      <p className="muted">Set every value yourself. The patient's condition is chosen at random and stays hidden. After the consultation, the AI agents predict what it could be.</p>
      <h4>Quick presets</h4>
      <div className="chips">{PRESETS.map(([n, a, c]) => <button key={n} className="chip sm" onClick={() => setSt(p => ({ ...p, anxiety: a, coop: c }))}>{n}</button>)}</div>
      <h4>Choose traits</h4>
      <p className="muted sm">Pick which traits this patient has. Each chosen trait starts at Medium; fine-tune it in the levels below.</p>
      <TraitDropdown st={st} setSt={setSt} />
      <h4>Set the levels</h4>
      <div className="metrics">
        <Slider label="Anxiety level" steps={LOW3} value={st.anxiety} onChange={v => setSt(p => ({ ...p, anxiety: v }))} />
        <Slider label="Cooperation" steps={LOW3} value={st.coop} onChange={v => setSt(p => ({ ...p, coop: v }))} />
        {TRAIT_LIST.map(([k, l, d]) => <Slider key={k} label={l} hint={d} steps={OFF4} value={st.levels[k] || ""} onChange={v => setLevel(k, v)} />)}
      </div>
      {prof && <p className="profile">Profile {prof.id} · {prof.name}</p>}
      <p className="muted sm">The dropdown and the sliders stay in step: choosing a trait sets it to Medium, and moving a slider to Off removes it. Anxiety counts as a trait when it is Medium or High.</p>
      <label>Your name</label><input value={st.name} placeholder="Student optometrist" onChange={e => setSt(p => ({ ...p, name: e.target.value }))} />
      {err && <p className="err">{err}</p>}
      <button className="btn" disabled={busy} onClick={onStart}>{busy ? "Calling them in…" : "Start consultation"}</button>
    </section>
  );
}

const norm = x => (x || "").toLowerCase().trim();
function DiffView({ d, actual }) {
  const top = d.conditions[0], match = actual && top && (norm(top.condition).includes(norm(actual)) || norm(actual).includes(norm(top.condition)));
  return (
    <div className="diff"><p>{d.summary}</p>
      {d.conditions.map((c, i) => <div key={i} className="cond"><b>{c.condition}</b><span className={"tag " + c.likelihood}>{c.likelihood}</span>{!c.in_reference_records && <span className="tag other">other condition</span>}
        <p><b>Points towards:</b> {c.supporting_evidence.join("; ") || "nothing specific yet"}</p><p><b>Against or still missing:</b> {c.against_or_missing.join("; ") || "nothing noted"}</p></div>)}
      <div className="three"><div><h4>Key findings</h4><List items={d.key_findings} /></div><div><h4>Still to ask or examine</h4><List items={d.missing_information} /></div><div><h4>Next steps</h4><List items={d.suggested_next_steps} /></div></div>
      <p className="muted sm"><b>Information quality:</b> {d.information_quality_note}</p>
      {actual && top && <p className={"verdict " + (match ? "yes" : "no")}>{match ? `The analysis ranked ${top.condition} first, which matches the actual case.` : `The analysis ranked ${top.condition} first. The actual case was ${actual}.`}</p>}
      <p className="fine">{d.caveat}</p></div>
  );
}

const QUICK = ["Hello, what brings you in today?", "How long has this been bothering you?", "Is there any pain, redness or watering?", "Has your vision changed at all?", "Do you wear glasses or contact lenses?", "Tell me about your work and daily routine."];
const fmt = n => `${Math.floor(n / 60)}:${String(n % 60).padStart(2, "0")}`;

function Patient({ rapport, speaking }) {
  const m = rapport > 66 ? 0 : rapport > 36 ? 1 : 2;
  const mouth = ["M38 70 Q50 81 62 70", "M40 72 L60 72", "M39 77 Q50 66 61 77"][m];
  const [l, r] = m === 2 ? [[29, 45, 43, 40], [57, 40, 71, 45]] : [[29, 42, 43, 42], [57, 42, 71, 42]];
  return (
    <svg viewBox="0 0 100 100" className={"face" + (speaking ? " talk" : "")} aria-hidden="true">
      <circle cx="50" cy="54" r="38" fill="#f0c9a6" /><path d="M11 50 Q12 10 50 10 Q88 10 89 50 Q72 27 50 29 Q28 27 11 50Z" fill="#4a3a30" />
      <circle cx="36" cy="55" r="4" fill="#2b2b2b" /><circle cx="64" cy="55" r="4" fill="#2b2b2b" />
      <path d={`M${l[0]} ${l[1]} L${l[2]} ${l[3]}M${r[0]} ${r[1]} L${r[2]} ${r[3]}`} stroke="#4a3a30" strokeWidth="3" strokeLinecap="round" />
      <path className="mouth" d={mouth} stroke="#8a4b3c" strokeWidth="3.2" fill="none" strokeLinecap="round" />
    </svg>
  );
}

function Game({ setReport }) {
  const [setup, setSetup] = useState({ case: "", anxiety: "medium", coop: "medium", levels: {}, name: "" });
  const [exam, setExam] = useState(null); const [analysis, setAnalysis] = useState(null); const [cases, setCases] = useState([]); const [kb, setKb] = useState(null); const [notes, setNotes] = useState(""); const [dx, setDx] = useState("");
  const [s, setS] = useState(null); const [log, setLog] = useState([]); const [guide, setGuide] = useState(null); const [guideBusy, setGuideBusy] = useState(false);
  const [look, setLook] = useState([0, 0]); const [lit, setLit] = useState(false);
  const [text, setText] = useState(""); const [busy, setBusy] = useState(false); const [err, setErr] = useState(""); const [note, setNote] = useState("");
  const [asked, setAsked] = useState([]); const [rapport, setRapport] = useState(45); const [turns, setTurns] = useState(0);
  const [muted, setMuted] = useState(false); const [speaking, setSpeaking] = useState(false); const [secsIn, setSecsIn] = useState(0);
  const [rec, setRec] = useState(null); const [level, setLevel] = useState(0); const [recSecs, setRecSecs] = useState(0);
  const end = useRef(); const mutedRef = useRef(false);
  const [hudOn, setHudOn] = useState(true); const dirs = useRef(new Set()); const fx = useRef({ kind: 0, light: false, analysed: false });
  const pg = useProgress(), rk = rankOf(pg.xp);
  useEffect(() => { if (end.current) end.current.scrollTop = end.current.scrollHeight; }, [log, busy]);
  useEffect(() => { if (!s) return; const t = setInterval(() => setSecsIn(x => x + 1), 1000); return () => clearInterval(t); }, [s]);
  useEffect(() => () => stopAudio(), []);
  useEffect(() => { if (s && turns > 0 && rapport > 66) progress.unlock("calm"); }, [rapport, turns]);
  useEffect(() => { api.cases().then(setCases).catch(() => {}); api.traits().then(setKb).catch(() => {}); }, []);

  const say = (b64, t, failed, force) => {
    if (mutedRef.current && !force) return;
    speak(b64, t, { start: () => setSpeaking(true), end: () => setSpeaking(false) }).then(m =>
      setNote(m === "none" ? "Your browser can't play the patient's voice, so read the replies instead."
        : m === "voice" && failed ? "The AI voice isn't available on the server right now (check your speech model and billing). Using your browser's voice instead." : ""));
  };
  const toggleMute = () => { mutedRef.current = !muted; setMuted(!muted); if (!muted) { stopAudio(); setSpeaking(false); } };
  const run = async fn => { setBusy(true); setErr(""); try { await fn(); } catch (e) { setErr(e.message); } setBusy(false); };

  const start = () => run(async () => {
    const r = await api.start(buildRequest(setup));
    setAsked([]); setTurns(0); setSecsIn(0); setGuide(null); setLit(false); setLook([0, 0]);
    setNotes(""); setDx(""); setExam(null); setAnalysis(null); setRapport(Math.min(100, { low: 62, medium: 45, high: 30 }[setup.anxiety] + { low: -8, medium: 0, high: 8 }[setup.coop])); setS(r);
    setLog([]); // the student speaks first; the patient only replies
    progress.begin(); dirs.current = new Set(); fx.current = { kind: 0, light: false, analysed: false };
  });
  const track = q => {
    const hit = TOPICS.filter(([k, , re]) => re.test(q) && !asked.includes(k)).map(([k]) => k);
    setAsked(a => [...a, ...hit]); setTurns(n => n + 1);
    if (turns === 0) progress.unlock("first_words");
    if (hit.length) progress.award(10 * hit.length, hit.length > 1 ? `${hit.length} new topics covered` : "New topic covered");
    if (KIND.test(q) && fx.current.kind < 5) { fx.current.kind++; progress.award(8, "Empathy shown"); progress.unlock("listener"); }
    if (asked.length + hit.length >= 6) progress.unlock("thorough");
    setRapport(r => Math.max(0, Math.min(100, r + hit.length * 4 + (KIND.test(q) ? 8 : 0) - (q.trim().split(/\s+/).length < 3 && !/^look/i.test(q) ? 3 : 0))));
  };
  const mood = rapport > 66 ? "Relaxed" : rapport > 36 ? "Settling in" : "On edge";
  const send = (audio, override) => run(async () => {
    const msg = (override ?? text).trim(); if (!msg && !audio) return;
    // Show the student's question immediately; the patient's reply is added when it arrives.
    const pid = "q" + Date.now() + Math.random();
    setLog(l => [...l, { who: "you", t: msg || "🎤 Transcribing…", pid }]); setText("");
    let r; try { r = await api.turn(s.session_id, msg, audio); } catch (e) { setLog(l => l.filter(m => m.pid !== pid)); if (msg && !audio) setText(msg); throw e; }
    const t = r.turn;
    setLog(l => [...l.map(m => m.pid === pid ? { ...m, t: t.student_text } : m), ...(t.patient_text ? [{ who: "patient", t: t.patient_text, a: r.audio_base64 }] : [])]);
    const cmd = (t.student_text.match(/look\s+(up|down|left|right)/i) || [])[1]?.toLowerCase();
    if (cmd) {
      setLook({ up: [0, -1], down: [0, 1], left: [-1, 0], right: [1, 0] }[cmd]);
      if (!dirs.current.has(cmd)) { dirs.current.add(cmd); progress.award(4, "Gaze: " + cmd, true); if (dirs.current.size === 4) progress.unlock("sweep"); }
    }
    track(t.student_text);
    if (t.assistant_guidance) setGuide(t.assistant_guidance);
    else if (t.kind === "conversation") { setGuideBusy(true); api.guidance(s.session_id).then(g => setGuide(g.assistant_guidance)).catch(() => {}).finally(() => setGuideBusy(false)); }
    setText(""); if (t.patient_text) say(r.audio_base64, t.patient_text, !!r.audio_error);
  });
  const mic = async () => {
    if (rec) { rec.stop(); return; }
    setErr(""); stopAudio(); setSpeaking(false);
    let stream;
    let ctx;
    let tick;
    try {
      if (!navigator.mediaDevices?.getUserMedia) {
        setErr("Microphone recording requires a secure browser connection. Use HTTPS or type instead.");
        return;
      }
      ctx = new AudioContext();
      if (ctx.state === "suspended") await ctx.resume();
      stream = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true } });
      const an = ctx.createAnalyser(); an.fftSize = 512; ctx.createMediaStreamSource(stream).connect(an);
      const buf = new Uint8Array(an.fftSize); const t0 = Date.now();
      tick = setInterval(() => { an.getByteTimeDomainData(buf); let v = 0; for (const x of buf) v = Math.max(v, Math.abs(x - 128) / 128); setLevel(v); setRecSecs(Math.round((Date.now() - t0) / 1000)); }, 100);
      const mimeType = ["audio/webm;codecs=opus", "audio/mp4", "audio/ogg;codecs=opus"]
        .find(type => MediaRecorder.isTypeSupported(type));
      const m = new MediaRecorder(stream, mimeType ? { mimeType } : undefined), parts = [];
      const recordedType = (m.mimeType || mimeType || "audio/webm").split(";")[0];
      m.ondataavailable = e => e.data.size && parts.push(e.data);
      m.onstop = () => {
        clearInterval(tick); stream.getTracks().forEach(t => t.stop()); ctx.close(); setRec(null); setLevel(0); setRecSecs(0);
        if (Date.now() - t0 < 900) return setErr("That was too short. Press the mic, speak, then press Stop.");
        if (!parts.length) return setErr("No audio was captured. Check that the right microphone is selected in your browser, or type instead.");
        const ext = recordedType === "audio/mp4" ? "mp4" : recordedType === "audio/ogg" ? "ogg" : "webm";
        send(new File(parts, `turn.${ext}`, { type: recordedType }));
      };
      m.start(); setRec(m);
    } catch (error) {
      if (tick) clearInterval(tick);
      stream?.getTracks().forEach(track => track.stop());
      if (ctx && ctx.state !== "closed") ctx.close();
      setErr(error.name === "NotAllowedError"
        ? "Microphone access was blocked. Allow it in the browser, or type instead."
        : error.name === "NotFoundError"
          ? "No microphone was found. Connect one or type instead."
          : "Could not start microphone recording. Check your browser microphone settings, or type instead.");
    }
  };
  const examine = () => run(async () => { setExam(await api.examine(s.session_id)); setAsked(a => a.includes("exam") ? a : [...a, "exam"]); progress.award(25, "Eye examined"); progress.unlock("sharp"); });
  const analyse = () => run(async () => { const r = await api.differential(s.session_id); setAnalysis(r.differential); if (!fx.current.analysed) { fx.current.analysed = true; progress.award(15, "Diagnostic analysis run"); progress.unlock("analyst"); } });
  const penlight = () => { if (!lit && !fx.current.light) { fx.current.light = true; progress.award(10, "Pupil reaction checked"); progress.unlock("light"); } setLit(l => !l); setAsked(a => a.includes("exam") ? a : [...a, "exam"]); };
  const finish = () => run(async () => {
    stopAudio();
    const diffP = api.differential(s.session_id).then(x => x.differential).catch(() => null);
    const r = await api.finish(s.session_id);
    const sc = Object.values(r.report?.scores ?? {}).filter(v => typeof v === "number");
    const prog = progress.finish(sc.length ? sc.reduce((a, b) => a + b, 0) / (sc.length * 4) : 0);
    const [rv, df] = await Promise.all([api.review(s.session_id).catch(() => null), diffP]);
    setReport({ ...r.report, progress: prog, review: rv, differential: df, exam, notes, dx, patient: s.patient, setup, sid: s.session_id, when: new Date().toLocaleString() }); location.hash = "report";
  });

  if (!s) return <Setup st={setup} setSt={setSetup} kb={kb} busy={busy} err={err} onStart={start} />;
  return (
    <div className="game">
      <section className="panel stagecol">
        <div className="who"><Patient rapport={rapport} speaking={speaking} />
          <div><p className="kicker">{s.patient.patient_name}, {s.patient.patient_age}</p><b className="moodtxt">{mood}</b><p className="muted sm">⏱ {fmt(secsIn)} in the room</p></div>
          <button className="icon" onClick={toggleMute} title={muted ? "Unmute patient" : "Mute patient"} aria-label="Toggle patient voice">{muted ? "🔇" : "🔊"}</button></div>
        <div className={"stage room" + (lit ? " lit" : "")}><span className="lamp" /><Eye look={look} pupil={lit ? 7 : 13} view={exam?.view} /><ScannerHUD on={hudOn} look={look} lit={lit} examined={!!exam} />
          <button className={"hudbtn" + (hudOn ? " on" : "")} onClick={() => setHudOn(!hudOn)} aria-pressed={hudOn} aria-label="Toggle scanner overlay" title="Toggle scanner overlay">◎</button></div>
        <button className="btn ghost sm" style={{ width: "100%", marginTop: 10 }} onClick={penlight}>{lit ? "💡 Penlight off" : "🔦 Shine penlight (check pupil reaction)"}</button>
        <div className="row" style={{ marginTop: 8 }}><button className="btn sm" disabled={busy || !!exam} onClick={examine}>{exam ? "✓ Eye examined" : "🔍 Examine the eye"}</button>
          <button className="btn ghost sm" disabled={busy || turns < 1} onClick={analyse} title="Needs at least one question">Analyse findings</button></div>
        {exam && <div className="findings"><b>{exam.instrument}: what you see</b><ul>{exam.findings.map((f, i) => <li key={i}>{f}</li>)}</ul><p className="fine">{exam.source}</p></div>}
        <p className="muted center sm">Ask them to look in a direction, or use the pad.</p>
        <div className="pad">
          {[["↑", "look up", [0, -1]], ["←", "look left", [-1, 0]], ["•", "", [0, 0]], ["→", "look right", [1, 0]], ["↓", "look down", [0, 1]]].map(([a, c, v], i) =>
            <button key={i} className={"padbtn p" + i} disabled={busy} onClick={() => c ? send(null, c) : setLook(v)}>{a}</button>)}
        </div>
        <div className="hud"><div className="meter"><span>Patient at ease</span><i><u style={{ width: rapport + "%" }} /></i></div>
          <div className="meter xpm"><span>Session +{pg.session.xp} XP · {rk.name}</span><i><u style={{ width: rk.pct + "%" }} /></i></div>
          <h4>Case notes · {asked.length}/{TOPICS.length} · {turns} turns</h4>
          <ul className="quest">{TOPICS.map(([k, l]) => <li key={k} className={asked.includes(k) ? "done" : ""}>{l}</li>)}</ul></div>
        <button className="btn ghost" disabled={busy} onClick={finish}>End and get feedback</button>
      </section>
      <section className="panel chat">
        {note && <p className="notice">{note}</p>}
        <div className="log" ref={end}>
          {!log.length && !busy && <p className="waiting"><b>{s.patient.patient_name} is waiting.</b><br />Greet them and ask your first question, by voice or by typing.</p>}
          {log.map((m, i) => <div key={i} className={"bubble " + m.who}><b>{m.who === "you" ? "You" : s.patient.patient_name}</b>{m.t}
            {m.who === "patient" && <button className="replay" title="Hear again" aria-label="Replay" onClick={() => say(m.a, m.t, false, true)}>🔊</button>}</div>)}
          {busy && !rec && <div className="bubble patient typing"><i /><i /><i /></div>}
        </div>
        {err && <p className="err">{err}</p>}
        <div className="chipsrow">{QUICK.map(q => <button key={q} className="chip sm" disabled={busy || !!rec} onClick={() => send(null, q)}>{q}</button>)}</div>
        <div className="compose">
          {rec ? <div className="listening"><span className="lvl"><u style={{ width: Math.min(100, level * 160) + "%" }} /></span>Listening… {fmt(recSecs)} · speak, then press Stop</div>
            : <input value={text} placeholder="Ask your question…" onChange={e => setText(e.target.value)} onKeyDown={e => e.key === "Enter" && !busy && send()} />}
          <button className={"btn mic" + (rec ? " rec" : "")} onClick={mic} disabled={busy && !rec} aria-label={rec ? "Stop recording" : "Record question"}>
            {rec ? "■ Stop" : <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><rect x="9" y="3" width="6" height="11" rx="3" /><path d="M5 11a7 7 0 0 0 14 0M12 18v3" /></svg>}</button>
          {!rec && <button id="send" className="btn" disabled={busy} onClick={() => send()}>{busy ? "…" : "Send"}</button>}
        </div>
      </section>
      <aside className="panel coach">
        <p className="kicker">Private guide</p>
        {!guide ? (guideBusy ? <p className="muted">Thinking about your question…</p> : <div className="starter"><p className="muted">Hints appear after your first question. Only you can see them.</p><h4>Good ways to open</h4><ul><li>Introduce yourself and confirm their name.</li><li>Start open: “What brings you in today?”</li><li>Then narrow: onset, which eye, pain, vision.</li></ul></div>) : <>
          {guideBusy && <p className="muted sm">Updating…</p>}
          <p>{guide.observation}</p><h4>Try next</h4><p>{guide.suggested_next_question}</p>
          {guide.missed_questions?.length > 0 && <><h4>Not yet asked</h4><ul>{guide.missed_questions.map((q, i) => <li key={i}>{q}</li>)}</ul></>}
          <h4>Examination</h4><p>{guide.examination_prompt}</p><p className="note">{guide.safety_note}</p></>}
        <h4>My working notes</h4><textarea rows={4} value={notes} placeholder="Findings, thoughts, things to follow up…" onChange={e => setNotes(e.target.value)} />
        <h4>Working diagnosis</h4><input value={dx} placeholder="What do you think it is so far?" onChange={e => setDx(e.target.value)} />
      </aside>
      {analysis && <div className="modal" onClick={() => setAnalysis(null)}><div className="camcard wide" onClick={e => e.stopPropagation()}>
        <p className="kicker">Diagnostic analysis · based on what you have found so far</p>{!exam && <p className="note">You haven't examined the eye yet, so this relies on the history alone.</p>}
        <DiffView d={analysis} /><div className="row"><button className="btn" onClick={() => setAnalysis(null)}>Back to the consultation</button></div></div></div>}
    </div>
  );
}

const List = ({ items }) => items?.length ? <ul>{items.map((x, i) => <li key={i}>{x}</li>)}</ul> : null;

function Report({ r }) {
  if (!r) return <section className="panel narrow"><h2>No report yet</h2><p className="muted">Finish a consultation and your feedback will land here.</p><a className="btn" href="#game">Start one</a></section>;
  const scoreEntries = Object.entries(r.scores ?? {});
  const scoredEntries = scoreEntries.filter(([, value]) => typeof value === "number");
  const total = scoredEntries.reduce((sum, [, value]) => sum + value, 0);
  const max = scoredEntries.length * 4, rv = r.review, kb = rv?.knowledge;
  const scoreSummary = scoredEntries.length
    ? `${total}/${max} (${scoredEntries.length}/${scoreEntries.length} categories assessed)`
    : "No categories could be scored from the available evidence";
  const txt = [`ModnyVR consultation report${r.when ? " · " + r.when : ""}`, r.patient ? `Patient: ${r.patient.patient_name}, ${r.patient.patient_age}` : "",
    rv ? `Condition: ${rv.condition}` : "", `Score: ${scoreSummary}`, "", r.overall_summary, "", "Scores (0-4):", ...scoreEntries.map(([k, v]) => `- ${pretty(k)}: ${v ?? "Not assessed"}`),
    "", "Strengths:", ...r.strengths.map(x => "- " + x), "", "Missed opportunities:", ...r.missed_opportunities.map(m => `- ${m.area}: ${m.issue} ${m.why_it_matters}`),
    "", "Communication: " + r.communication_feedback, "Examination: " + r.examination_feedback, "Red flags: " + r.red_flag_review, "Reasoning: " + r.clinical_reasoning,
    "", "Learning plan:", ...r.suggested_learning_plan.map(x => "- " + x),
    ...(rv ? ["", `Topics covered: ${rv.covered}/${rv.total}`, ...rv.coverage.map(c => `- ${c.asked ? "[x]" : "[ ]"} ${c.topic}`)] : []),
    ...(r.differential ? ["", "Diagnostic analysis:", ...r.differential.conditions.map(c => `- ${c.condition} (${c.likelihood}): ${c.supporting_evidence.join("; ")}`)] : []),
    ...(r.dx ? ["", "My working diagnosis: " + r.dx] : []), ...(r.notes ? ["My notes: " + r.notes] : []), "", r.assessor_caveat].join("\n");
  return (
    <section className="panel report">
      <p className="kicker">Your feedback{r.when ? " · " + r.when : ""}</p><h2>How it went</h2>
      <div className="totalrow"><span className="bignum">{scoredEntries.length ? <><CountUp to={total} /><small>/{max}</small></> : "N/A"}</span><p>{r.overall_summary}<br /><small>{scoreSummary}. Scores are formative feedback, not a formal grade.</small></p></div>
      {r.progress && <XPSummary p={r.progress} />}
      <div className="scores">{scoreEntries.map(([k, v]) => <div key={k}><span>{pretty(k)}</span><i><u style={{ width: typeof v === "number" ? v * 25 + "%" : "0%" }} /></i><b>{typeof v === "number" ? `${v}/4` : "N/A"}</b></div>)}</div>
      {r.differential && <div className="predict"><p className="kicker">Predicted conditions</p><h3>What the evidence points to</h3><DiffView d={r.differential} actual={rv?.condition} /></div>}
      <h4>What you did well</h4><List items={r.strengths} />
      <h4>Missed along the way</h4>{r.missed_opportunities.map((m, i) => <div key={i} className="cond"><b>{m.area}</b><p>{m.issue} {m.why_it_matters}</p>{m.evidence && <p className="quote">{m.evidence}</p>}</div>)}
      <div className="three"><div><h4>Communication</h4><p>{r.communication_feedback}</p></div><div><h4>Examination</h4><p>{r.examination_feedback}</p></div><div><h4>Red flags</h4><p>{r.red_flag_review}</p></div></div>
      <h4>Clinical reasoning</h4><p>{r.clinical_reasoning}</p>
      <h4>What to work on next</h4><List items={r.suggested_learning_plan} />
      {r.evidence_quotes?.length > 0 && <><h4>From your transcript</h4>{r.evidence_quotes.map((q, i) => <p key={i} className="quote">{q}</p>)}</>}
      {rv && <div className="reveal"><p className="kicker">Case revealed</p><h3>{rv.condition}</h3>
        {(r.dx || r.notes) && <p><b>Your working diagnosis:</b> {r.dx || "none entered"}{r.notes ? <><br /><b>Your notes:</b> {r.notes}</> : null}</p>}
        <h4>Topics you covered · {rv.covered}/{rv.total}</h4><div className="chips">{rv.coverage.map(c => <span key={c.topic} className={"chip sm static" + (c.asked ? " on" : "")}>{c.asked ? "✓ " : ""}{c.topic}</span>)}</div>
        <div className="three"><div><h4>Expected history</h4><List items={rv.expected_history} /></div><div><h4>Expected examination</h4><List items={rv.expected_examination} /></div><div><h4>Red flags to know</h4><List items={rv.red_flags} /></div></div>
        {kb && <><h4>From the knowledge base</h4>{kb.description && <p>{kb.description}</p>}
          <div className="three"><div><h4>Reported symptoms</h4><List items={kb.reported_symptoms} /></div><div><h4>What patients notice</h4><List items={kb.observed_features} /></div><div><h4>History to take</h4><List items={kb.history_taking} /></div></div>
          {kb.risk_factors?.length > 0 && <><h4>Risk factors</h4><List items={kb.risk_factors} /></>}
          {kb.differentials?.length > 0 && <><h4>Differentials</h4><List items={kb.differentials} /></>}
          {kb.limitations?.length > 0 && <details className="fine"><summary>Limits of this material</summary><List items={kb.limitations} /></details>}</>}
        <h4>Explaining it to the patient</h4><List items={rv.management_learning_points} /><p className="fine">{rv.caveat}</p></div>}
      <p className="fine">{r.assessor_caveat}</p>
      <div className="row"><button className="btn" onClick={() => download("consultation-report.txt", txt)}>Download</button>
        <button className="btn ghost" onClick={() => download("consultation-report.json", JSON.stringify(r, null, 2), "application/json")}>JSON</button>
        <button className="btn ghost" onClick={() => print()}>Print / PDF</button><a className="btn ghost" href="#game">Try another patient</a></div>
    </section>
  );
}

function History({ setReport }) {
  const [h, setH] = useState(null); const [p, setP] = useState(null); const [err, setErr] = useState("");
  useEffect(() => { api.history().then(setH).catch(e => setErr(e.message)); api.progress().then(setP).catch(() => {}); }, []);
  const open = id => api.savedReport(id).then(r => { setReport({ ...r, patient: null, when: new Date(r.created_at).toLocaleString() }); location.hash = "report"; }).catch(e => setErr(e.message));
  return (
    <div className="two">
      <section className="panel"><p className="kicker">Your progress</p><h2>{p?.sessions ? `${p.sessions} consultation${p.sessions > 1 ? "s" : ""} scored` : "Nothing scored yet"}</h2>
        {p?.sessions > 0 && <><div className="scores">{Object.entries(p.averages).map(([k, v]) => <div key={k}><span>{pretty(k)}</span><i><u style={{ width: v * 25 + "%" }} /></i><b>{v}</b></div>)}</div>
          <h4>Total score per session</h4><div className="trend">{p.trend.map((t, i) => <i key={i} title={t.max ? `${t.total}/${t.max}` : "No categories assessed"} style={{ height: (t.max ? Math.max(6, t.total / t.max * 100) : 0) + "%" }} />)}</div></>}
        {!p?.sessions && <p className="muted">Finish a consultation and your averages will build up here.</p>}</section>
      <section className="panel"><p className="kicker">Saved on the server</p><h2>Past consultations</h2>{err && <p className="err">{err}</p>}
        {h && !h.length && <p className="muted">Nothing here yet.</p>}
        {h?.map(c => <div key={c.id} className="cond"><b>{c.patient}</b><span className={"tag " + (c.has_report ? "low" : "moderate")}>{c.has_report ? "scored" : c.status}</span>
          <p>{new Date(c.created_at).toLocaleString()} · anxiety {c.setup.anxiety_level || "?"}, cooperation {c.setup.cooperation_level || "?"} {c.has_report && <a href="#history" onClick={() => open(c.id)}><u>Open report</u></a>}</p></div>)}</section>
    </div>
  );
}

function Kebab() {
  const [open, setOpen] = useState(false); const [rec, setRec] = useState(null); const [note, setNote] = useState(""); const ref = useRef();
  useEffect(() => { const h = e => !ref.current?.contains(e.target) && setOpen(false); addEventListener("mousedown", h); return () => removeEventListener("mousedown", h); }, []);
  const record = async () => {
    if (rec) { rec.stop(); setOpen(false); return; }
    if (!navigator.mediaDevices?.getDisplayMedia) { setNote("Screen recording isn't supported on this browser. Try Chrome or Edge on a computer."); return; }
    try {
      const stream = await navigator.mediaDevices.getDisplayMedia({ video: true, audio: true });
      const m = new MediaRecorder(stream), parts = [];
      m.ondataavailable = e => e.data.size && parts.push(e.data);
      m.onstop = () => { stream.getTracks().forEach(t => t.stop()); setRec(null); download("modnyvr-recording.webm", new Blob(parts, { type: "video/webm" }), "video/webm"); };
      stream.getVideoTracks()[0].onended = () => m.state !== "inactive" && m.stop();
      m.start(); setRec(m); setNote(""); setOpen(false);
    } catch { setNote("Recording was cancelled or blocked."); }
  };
  return (
    <div className="kebab" ref={ref}>
      {rec && <span className="recdot">● REC</span>}
      <button className="dots" aria-label="More options" onClick={() => setOpen(!open)}>⋮</button>
      {open && <div className="menu kmenu">
        <button className="kitem" onClick={() => { setOpen(false); setTimeout(() => print(), 60); }}>🖨&nbsp; Print</button>
        <button className="kitem" onClick={record}>{rec ? "⏹ Stop recording" : "⏺ Record screen"}</button>
        {note && <p className="note" style={{ padding: "4px 12px" }}>{note}</p>}</div>}
    </div>
  );
}

export default function App() {
  const [page, setPage] = useState(location.hash.slice(1) || "home"); const [open, setOpen] = useState(false); const [report, setReport] = useState(null);
  useEffect(() => { const h = () => { setPage(location.hash.slice(1) || "home"); setOpen(false); scrollTo(0, 0); }; addEventListener("hashchange", h); return () => removeEventListener("hashchange", h); }, []);
  return (
    <>
      <nav className="nav"><a className="brand" href="#home"><span className="mark">✦</span><span>modnyvr<small>Clinical learning lab</small></span></a>
        <ul className={open ? "open" : ""}>{LINKS.map(([k, l]) => <li key={k}><a className={page === k ? "active" : ""} href={"#" + k}>{l}</a></li>)}</ul>
        <div className="tools"><Kebab /><button className="burger" onClick={() => setOpen(!open)} aria-label="Menu">☰</button></div></nav>
      <Wake />
      <Toasts />
      {page !== "explore" && <ExploreFab />}
      {page !== "rank" && <RankFab />}
      <main>{{ home: <Home />, game: <Game setReport={setReport} />, report: <Report r={report} />, history: <History setReport={setReport} />, explore: <Explore />, rank: <RankPage /> }[page] || <Home />}</main>
    </>
  );
}
