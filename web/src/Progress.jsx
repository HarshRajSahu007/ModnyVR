import { useEffect, useState, useSyncExternalStore } from "react";

// ---- Clinician progress: XP, ranks and achievements (kept in this browser only) ------------------
const KEY = "modnyvr.progress.v1";
export const RANKS = [[0, "Trainee"], [100, "Junior Clinician"], [250, "Clinician"], [500, "Senior Clinician"], [900, "Consultant"]];
export const BADGES = [
  ["first_words", "💬", "First Contact", "Ask your first question."],
  ["listener", "🤝", "Active Listener", "Show empathy to the patient."],
  ["calm", "🌿", "Calm Room", "Get the patient to Relaxed."],
  ["thorough", "📋", "Thorough History", "Cover 6 of the 8 case-note topics."],
  ["sweep", "👁", "Full Sweep", "Ask for all four gaze directions."],
  ["light", "🔦", "Pupil Check", "Use the penlight."],
  ["sharp", "🔍", "Sharp Eye", "Examine the eye."],
  ["analyst", "🧠", "Analyst", "Run a diagnostic analysis."],
  ["closed", "✅", "Case Closed", "Finish a consultation."],
  ["top", "🏆", "Top Marks", "Score 80% or more."],
  ["regular", "⭐", "Regular", "Finish 3 consultations."],
];

const blank = () => ({ xp: 0, done: 0, badges: {} });
const load = () => {
  try { const v = JSON.parse(localStorage.getItem(KEY)); if (v && typeof v.xp === "number") return { xp: v.xp, done: v.done | 0, badges: v.badges || {} }; } catch {}
  return blank();
};

let core = load(), toasts = [], session = { xp: 0 }, snap, uid = 0;
const subs = new Set();
const build = () => (snap = { ...core, toasts, session });
build();
const emit = () => { build(); try { localStorage.setItem(KEY, JSON.stringify(core)); } catch {} subs.forEach(f => f()); };
const subscribe = f => { subs.add(f); return () => subs.delete(f); };
export const useProgress = () => useSyncExternalStore(subscribe, () => snap);

export function rankOf(xp) {
  let i = 0; RANKS.forEach(([t], k) => { if (xp >= t) i = k; });
  const lo = RANKS[i][0], nx = RANKS[i + 1];
  return { i, name: RANKS[i][1], next: nx ? nx[0] : null, nextName: nx?.[1], pct: nx ? Math.round(((xp - lo) / (nx[0] - lo)) * 100) : 100 };
}

function toast(t) {
  const id = ++uid; toasts = [...toasts, { ...t, id }].slice(-4);
  setTimeout(() => { toasts = toasts.filter(x => x.id !== id); emit(); }, 3700);
}
function award(n, why, quiet) {
  const before = rankOf(core.xp).i;
  core = { ...core, xp: core.xp + n }; session = { xp: session.xp + n };
  if (!quiet) toast({ icon: "✦", title: `+${n} XP`, text: why });
  const after = rankOf(core.xp);
  if (after.i > before) toast({ kind: "rank", icon: "◈", title: "Rank up", text: `You are now ${after.name}` });
  emit();
}
function unlock(id) {
  const b = BADGES.find(x => x[0] === id);
  if (!b || core.badges[id]) return;
  core = { ...core, badges: { ...core.badges, [id]: Date.now() } };
  toast({ kind: "badge", icon: b[1], title: "Achievement unlocked", text: b[2] });
  award(10, b[2], true);
}
function begin() { session = { xp: 0 }; emit(); }
function finish(ratio) {
  award(50, "Consultation completed");
  core = { ...core, done: core.done + 1 };
  const bonus = Math.round(ratio * 50); if (bonus) award(bonus, "Score bonus");
  unlock("closed"); if (core.done >= 3) unlock("regular"); if (ratio >= 0.8) unlock("top");
  emit();
  return { xp: session.xp, total: core.xp, rank: rankOf(core.xp).name };
}
function reset() { core = blank(); session = { xp: 0 }; emit(); }
export const progress = { award, unlock, begin, finish, reset };

// ---- UI ----------------------------------------------------------------------------------------
export function Toasts() {
  const p = useProgress();
  return (
    <div className="toasts" role="status" aria-live="polite">
      {p.toasts.map(t => <div key={t.id} className={"toast " + (t.kind || "")}><span className="ti">{t.icon}</span><div><b>{t.title}</b><small>{t.text}</small></div></div>)}
    </div>
  );
}

const CIRC = 2 * Math.PI * 34;
export function Profile() {
  const p = useProgress(), r = rankOf(p.xp), got = Object.keys(p.badges).length;
  return (
    <section className="panel pf">
      <div className="pf-top">
        <svg viewBox="0 0 80 80" className="xpring" aria-hidden="true">
          <circle cx="40" cy="40" r="34" className="xp-track" />
          <circle cx="40" cy="40" r="34" className="xp-fill" style={{ strokeDasharray: CIRC, strokeDashoffset: CIRC * (1 - r.pct / 100) }} />
          <text x="40" y="47" textAnchor="middle">{r.i + 1}</text>
        </svg>
        <div className="pf-info">
          <p className="kicker">Clinician profile</p><h3>{r.name}</h3>
          <p className="muted sm">{r.next ? `${r.next - p.xp} XP to ${r.nextName}` : "Top rank reached"}</p>
        </div>
        <div className="statrow"><div><b>{p.xp}</b><small>Total XP</small></div><div><b>{p.done}</b><small>Consultations</small></div><div><b>{got}/{BADGES.length}</b><small>Achievements</small></div></div>
      </div>
      <div className="pf-badges">
        {BADGES.map(([id, ic, name, desc], i) => (
          <div key={id} className={"bdg" + (p.badges[id] ? " on" : "")} style={{ animationDelay: i * 45 + "ms" }} title={p.badges[id] ? "Unlocked" : "Locked"}>
            <span>{ic}</span><b>{name}</b><small>{desc}</small>
          </div>
        ))}
      </div>
      <p className="fine" style={{ marginTop: 14 }}>Earn XP by taking a thorough history, showing empathy, examining the eye and finishing consultations. Saved in this browser only. {got + p.xp > 0 && <button className="linkbtn" onClick={() => window.confirm("Reset your XP and achievements?") && progress.reset()}>Reset progress</button>}</p>
    </section>
  );
}

export function XPSummary({ p }) {
  const r = rankOf(p.total);
  return <div className="xpsum"><b className="gain">+{p.xp} XP</b><span>Total {p.total} XP · <b>{r.name}</b>{r.next ? ` · ${r.next - p.total} XP to ${r.nextName}` : ""}</span></div>;
}

export function CountUp({ to, ms = 900 }) {
  const [v, setV] = useState(0);
  useEffect(() => {
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) return setV(to);
    let raf, t0; const step = t => { t0 ??= t; const k = Math.min(1, (t - t0) / ms); setV(Math.round(to * (1 - Math.pow(1 - k, 3)))); if (k < 1) raf = requestAnimationFrame(step); };
    raf = requestAnimationFrame(step); return () => cancelAnimationFrame(raf);
  }, [to, ms]);
  return <>{v}</>;
}

// Scanner overlay for the patient's eye. The reticle follows the gaze; the readouts mirror what the eye is doing.
export function ScannerHUD({ on, look, lit, examined }) {
  const [burst, setBurst] = useState(false);
  useEffect(() => { if (!examined) return; setBurst(true); const t = setTimeout(() => setBurst(false), 1800); return () => clearTimeout(t); }, [examined]);
  if (!on) return null;
  const dir = look[1] < 0 ? "UP" : look[1] > 0 ? "DOWN" : look[0] < 0 ? "LEFT" : look[0] > 0 ? "RIGHT" : "CENTRE";
  return (
    <div className={"hud3" + (burst ? " burst" : "")} aria-hidden="true">
      <span className="hc tl" /><span className="hc tr" /><span className="hc bl" /><span className="hc br" />
      <span className="sweep" />
      <div className="frame"><span className="rt" style={{ left: 50 + look[0] * 11 + "%", top: 50 + look[1] * 11.67 + "%" }} /></div>
      <span className="ro tl"><em className="live" />{burst ? "SCANNING" : "LIVE"}</span>
      <span className="ro bl" title="Simulated reading">PUPIL {lit ? "3.8" : "6.2"} MM</span>
      <span className="ro br">GAZE {dir}</span>
    </div>
  );
}

export function RankFab() { return <a className="fab rankfab" href="#rank">◈ Rank</a>; }

const XP_GUIDE = [["New history topic covered", "+10"], ["Empathy shown (up to 5 per consultation)", "+8"], ["Eye examined", "+25"], ["Penlight pupil check", "+10"], ["Diagnostic analysis", "+15"],
  ["Each new gaze direction", "+4"], ["Consultation finished", "+50"], ["Score bonus", "up to +50"], ["Each achievement", "+10"]];
export function RankPage() {
  const p = useProgress(), r = rankOf(p.xp);
  return (
    <section className="rankpage">
      <p className="kicker">Rank</p><h2>Your clinician rank</h2>
      <p className="muted">Practise consultations to earn XP, climb the ranks and unlock achievements. Nothing here changes your scores.</p>
      <div className="ladder">{RANKS.map(([t, n], i) => <div key={n} className={"rung" + (i <= r.i ? " on" : "") + (i === r.i ? " now" : "")}><b>{n}</b><small>{t} XP</small></div>)}</div>
      <Profile />
      <section className="panel pf"><h4 style={{ marginTop: 0 }}>How to earn XP</h4>
        <div className="xpguide">{XP_GUIDE.map(([a, b]) => <div key={a}><span>{a}</span><b>{b}</b></div>)}</div></section>
    </section>
  );
}
