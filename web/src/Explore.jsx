import { useEffect, useState } from "react";
import { api } from "./api.js";

// ---- One-line teaching quote for Home (new one on every refresh) -------------------------
const QUOTES = ["Start open, then narrow down.", "Sudden changes in vision always deserve a closer look.", "Plain words first, medical terms second.",
  "A question you skipped is missing information, not a normal finding.", "Always ask about contact lenses in a red, painful eye.", "One eye or both? Ask early, then confirm by looking.",
  "Listen to the whole story before you reach for a diagnosis.", "Calm patients tell you more. Reassure, then ask.", "Check understanding: ask the patient to tell it back in their own words."];
export function Quote() {
  const [q] = useState(() => QUOTES[Math.floor(Math.random() * QUOTES.length)]);
  return <p className="quote1" title={q}>“{q}”</p>;
}

export function ExploreFab() {
  return <a className="fab" href="#explore">✦ Explore</a>;
}

// ---- Tool 1: eye anatomy ------------------------------------------------------------------
const PARTS = {
  conjunctiva: ["Conjunctiva", "Thin clear membrane over the white of the eye and inside the lids.", "Red, itchy or watery eyes often start here (conjunctivitis, pterygium)."],
  cornea: ["Cornea", "Clear front window. It does most of the eye's focusing.", "Scratches, infection and dry eye show up here."],
  iris: ["Iris and pupil", "The coloured ring that widens or narrows the pupil to control light.", "Penlight reactions help check the pupil pathway."],
  lens: ["Lens", "Fine-tunes focus for near and far. It stiffens and clouds with age.", "Cataract is clouding of the lens."],
  sclera: ["Sclera", "The tough white outer wall that protects the eye.", "Episcleritis and scleritis cause deep redness."],
  retina: ["Retina", "Light-sensing layer at the back. The macula gives sharp central vision.", "Flashes, floaters or a curtain need prompt assessment."],
  nerve: ["Optic nerve", "Carries signals from the retina to the brain.", "Glaucoma slowly damages it, often without early symptoms."],
};
function Anatomy() {
  const [k, setK] = useState("cornea"); const [n, t, c] = PARTS[k];
  const pick = key => ({ onClick: () => setK(key), className: "part" + (k === key ? " on" : ""), tabIndex: 0, role: "button", "aria-label": PARTS[key][0], onKeyDown: e => e.key === "Enter" && setK(key) });
  return (
    <div className="tool2"><svg viewBox="0 0 300 200" className="anat" aria-label="Cross-section of the eye">
      <circle cx="170" cy="100" r="78" fill="#fffdf7" stroke="#12294d" strokeWidth="3" {...pick("sclera")} />
      <path d="M170 22 A78 78 0 0 0 108 62" fill="none" stroke="#e9a5a0" strokeWidth="5" {...pick("conjunctiva")} />
      <path d="M108 62 Q70 100 108 138 Q92 100 108 62Z" fill="#cfe4f6" stroke="#12294d" strokeWidth="2.5" {...pick("cornea")} />
      <path d="M118 66 L118 82 M118 118 L118 134" stroke="#4a7fc1" strokeWidth="9" strokeLinecap="round" {...pick("iris")} />
      <ellipse cx="132" cy="100" rx="9" ry="17" fill="#e8d9a8" stroke="#12294d" strokeWidth="2" {...pick("lens")} />
      <path d="M232 40 A78 78 0 0 1 232 160" fill="none" stroke="#c9473f" strokeWidth="6" {...pick("retina")} />
      <circle cx="244" cy="100" r="4" fill="#fff" stroke="#c9473f" />
      <rect x="248" y="104" width="38" height="14" rx="5" fill="#9aa8bd" stroke="#12294d" strokeWidth="2" {...pick("nerve")} />
    </svg>
      <div><p className="kicker">Tap a part</p><h3>{n}</h3><p>{t}</p><p className="note"><b>Why it matters:</b> {c}</p></div></div>
  );
}

// ---- Tool 2: Snellen chart ----------------------------------------------------------------
const ROWS = [["20/200", "E", 64], ["20/100", "FP", 46], ["20/70", "TOZ", 34], ["20/50", "LPED", 26], ["20/40", "PECFD", 21], ["20/30", "EDFCZP", 17], ["20/25", "FELOPZD", 14], ["20/20", "DEFPOTEC", 11]];
function Snellen() {
  const [r, setR] = useState(4); const acc = ROWS[r][0];
  const [a, b] = acc.split("/"), decimal = (+a / +b).toFixed(2), logmar = Math.log10(+b / +a).toFixed(2);
  return (
    <div className="tool2"><div className="chart">{ROWS.map(([ac, l, px], i) =>
      <button key={ac} className={"srow" + (i === r ? " on" : "")} style={{ fontSize: px }} onClick={() => setR(i)} aria-label={"Row " + ac}>{l.split("").join(" ")}</button>)}</div>
      <div><p className="kicker">Pick a row</p><h3>{acc}</h3><p>Decimal <b>{decimal}</b> · logMAR <b>{logmar}</b></p>
        <p className="muted">At 6 m, someone with 20/40 reads at 6 m what a normal eye reads at 12 m. Record the smallest row read, and note any misses (for example 20/40-2).</p>
        <p className="fine">Illustrative sizes only. Screen size changes, so this is not for real testing.</p></div></div>
  );
}

// ---- Tool 3: Amsler grid ------------------------------------------------------------------
function Amsler() {
  const N = 20; const [m, setM] = useState({});
  const flip = i => setM(p => ({ ...p, [i]: !p[i] })); const count = Object.values(m).filter(Boolean).length;
  return (
    <div className="tool2"><div className="amsler" style={{ gridTemplateColumns: `repeat(${N},1fr)` }}>{Array.from({ length: N * N }, (_, i) =>
      <i key={i} className={m[i] ? "mk" : ""} onClick={() => flip(i)} />)}<span className="dot" /></div>
      <div><p className="kicker">Central vision check</p><h3>Amsler grid</h3><p>Cover one eye, look at the dot, and tap any squares that look wavy, missing or blurred.</p>
        <p><b>{count}</b> square{count === 1 ? "" : "s"} marked. {count > 0 && "Distortion near the centre can point to macular problems and needs clinical follow-up."}</p>
        <button className="btn ghost sm" onClick={() => setM({})}>Clear</button></div></div>
  );
}

// ---- Tool 4: triage drill -----------------------------------------------------------------
const TRIAGE = [
  ["Gritty, mildly red eyes in the morning with lid crusting. No pain, normal vision.", "routine"],
  ["Sudden shower of floaters with flashes of light in one eye.", "urgent"],
  ["Child with sticky lids and mild discharge for 3 days. No pain, vision normal.", "soon"],
  ["Painful red eye, blurred vision and light sensitivity after wearing contact lenses.", "urgent"],
  ["Itchy watery eyes in both eyes every spring.", "routine"],
  ["Sudden painless loss of vision in one eye.", "urgent"],
];
function Triage() {
  const [i, setI] = useState(0); const [pick, setPick] = useState(null); const [score, setScore] = useState(0);
  const done = i >= TRIAGE.length;
  if (done) return <div><h3>{score}/{TRIAGE.length} correct</h3><p className="muted">Use this as practice only. Real triage follows your clinic's approved protocol.</p><button className="btn" onClick={() => { setI(0); setScore(0); setPick(null); }}>Play again</button></div>;
  const [q, a] = TRIAGE[i];
  const choose = v => { if (pick) return; setPick(v); if (v === a) setScore(s => s + 1); };
  return (
    <div><p className="kicker">Case {i + 1} of {TRIAGE.length}</p><h3 className="q">{q}</h3>
      <div className="chips">{["routine", "soon", "urgent"].map(v => <button key={v} className={"chip" + (pick === v ? (v === a ? " good" : " bad") : pick && v === a ? " good" : "")} onClick={() => choose(v)}>{v[0].toUpperCase() + v.slice(1)}</button>)}</div>
      {pick && <><p className="note">{pick === a ? "Correct." : `Not quite. This is usually ${a}.`}</p><button className="btn sm" onClick={() => { setI(i + 1); setPick(null); }}>Next</button></>}
    </div>
  );
}

// ---- Tool 5: say it simply ----------------------------------------------------------------
const SIMPLE = [["Do you have photophobia?", "Do bright lights bother your eyes?"], ["Any epiphora?", "Are your eyes watering a lot?"], ["Is there any diplopia?", "Do you ever see double?"],
  ["When did the symptoms onset?", "When did you first notice this?"], ["Do you have a history of ocular surgery?", "Have you ever had an operation on your eyes?"], ["Is it unilateral?", "Is it just one eye, or both?"]];
function Simply() {
  const [shown, setShown] = useState({});
  return (
    <div className="swaps">{SIMPLE.map(([j, p], i) => <button key={i} className="swap" onClick={() => setShown(s => ({ ...s, [i]: !s[i] }))}>
      <span className="jar">{j}</span><span className={"say" + (shown[i] ? " show" : "")}>{shown[i] ? p : "Tap to reveal the plain version"}</span></button>)}</div>
  );
}

const TOOLS = [["anat", "🫀", "Eye anatomy", "Tap each part and see why it matters.", Anatomy], ["snellen", "🔤", "Acuity chart", "Rows, decimals and logMAR.", Snellen],
  ["amsler", "▦", "Amsler grid", "Mark distortion in central vision.", Amsler], ["triage", "🚦", "Triage drill", "Routine, soon or urgent?", Triage], ["simple", "💬", "Say it simply", "Swap jargon for plain words.", Simply]];

export default function Explore() {
  const [open, setOpen] = useState(null); const tool = TOOLS.find(t => t[0] === open), Tool = tool?.[4];
  return (
    <section className="explore">
      <p className="kicker">Explore</p><h2>More ways to practise</h2>
      <p className="muted">Quick tools that sit beside the consultation. Nothing here changes your sessions or scores.</p>
      <div className="toolgrid">{TOOLS.map(([k, ic, t, d]) => <button key={k} className={"toolcard" + (open === k ? " on" : "")} onClick={() => setOpen(open === k ? null : k)}>
        <span className="ic">{ic}</span><b>{t}</b><small>{d}</small></button>)}</div>
      {Tool && <div className="panel toolpanel"><div className="toolhead"><h3>{tool[2]}</h3><button className="linkbtn" onClick={() => setOpen(null)}>Close ✕</button></div><Tool /></div>}
      <p className="fine">Educational tools only. Not for real-patient diagnosis or triage.</p>
    </section>
  );
}
