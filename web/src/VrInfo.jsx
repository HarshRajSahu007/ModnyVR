import { useEffect, useRef, useState } from "react";

// ---- Home showcase: animated VR headset with the game's features floating around it (visual only) ----
const P = {
  mic: <><rect x="9" y="3" width="6" height="11" rx="3" /><path d="M5 11a7 7 0 0 0 14 0M12 18v3" /></>,
  face: <><circle cx="12" cy="12" r="9" /><path d="M8 14q4 4 8 0" /><circle cx="9" cy="10" r=".7" fill="currentColor" /><circle cx="15" cy="10" r=".7" fill="currentColor" /></>,
  note: <><rect x="5" y="4" width="14" height="17" rx="2" /><path d="M9 4V3h6v1M9 10h6M9 14h6M9 18h3" /></>,
  eye: <><path d="M2 12Q12 3 22 12Q12 21 2 12Z" /><circle cx="12" cy="12" r="3" /></>,
  bolt: <path d="M13 2L5 14h6l-1 8 8-12h-6z" />,
  chart: <><path d="M3 21h18" /><rect x="4.5" y="14" width="3.5" height="6" /><rect x="10.3" y="10" width="3.5" height="10" /><rect x="16" y="6" width="3.5" height="14" /></>,
  star: <path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z" />,
};
const Icon = ({ k, s = 26 }) => <svg width={s} height={s} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">{P[k]}</svg>;

const LEFT = [["mic", "Voice patient"], ["face", "Moods & traits"], ["note", "Case notes"]];
const RIGHT = [["eye", "Examine the eye", "c1"], ["bolt", "Penlight check", "c2"], ["chart", "AI feedback", "c3"], ["star", "Earn ranks", "c4"]];
const DOTS = [[8, 14], [22, 78], [14, 46], [36, 10], [47, 90], [62, 8], [72, 86], [84, 20], [92, 60], [88, 82], [30, 92], [56, 52], [4, 70], [96, 38]];

const MiniEye = ({ x, d }) => (
  <g transform={`translate(${x} 146)`}><g className="vr2-eye" style={{ animationDelay: d }}>
    <path d="M-36 0Q0 -28 36 0Q0 28 -36 0Z" fill="#f4f8ff" />
    <g className="vr2-look" style={{ animationDelay: d }}><circle r="13" fill="#4f86d6" /><circle r="5.5" fill="#0e1d36" /><circle cx="4" cy="-4" r="2.4" fill="#fff" /></g>
    <path d="M-36 0Q0 -28 36 0" fill="none" stroke="#0e1d36" strokeWidth="2.5" />
  </g></g>
);

function Headset() {
  const VISOR = "M147 70H313Q365 70 365 122V168Q365 222 313 222H268Q230 190 192 222H147Q95 222 95 168V122Q95 70 147 70Z";
  return (
    <svg viewBox="0 0 460 300" className="vr2-hs" role="img" aria-label="Virtual reality headset showing the patient's eyes">
      <defs>
        <linearGradient id="v2body" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#ffffff" /><stop offset="1" stopColor="#c4d4ee" /></linearGradient>
        <linearGradient id="v2glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#1f3a69" /><stop offset="1" stopColor="#081428" /></linearGradient>
        <linearGradient id="v2shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#fff" stopOpacity="0" /><stop offset=".5" stopColor="#fff" stopOpacity=".38" /><stop offset="1" stopColor="#fff" stopOpacity="0" /></linearGradient>
        <linearGradient id="v2scan" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#9db9e6" stopOpacity="0" /><stop offset=".5" stopColor="#cfe4f6" /><stop offset="1" stopColor="#9db9e6" stopOpacity="0" /></linearGradient>
        <radialGradient id="v2floor"><stop offset="0" stopColor="#6aa0ee" stopOpacity=".55" /><stop offset="1" stopColor="#6aa0ee" stopOpacity="0" /></radialGradient>
        <clipPath id="v2clip"><path d={VISOR} /></clipPath>
      </defs>
      <ellipse cx="230" cy="262" rx="160" ry="18" fill="url(#v2floor)" />
      <g fill="none" stroke="#8fa8cf" strokeWidth="16" strokeLinecap="round"><path d="M96 120Q52 128 54 168Q56 200 98 206" /><path d="M364 120Q408 128 406 168Q404 200 362 206" /><path d="M150 74Q230 12 310 74" /></g>
      <path d={VISOR} fill="url(#v2body)" stroke="#9fb4d6" strokeWidth="2" />
      <path d="M152 84H308Q352 84 352 126V164Q352 206 308 206H270Q230 176 190 206H152Q108 206 108 164V126Q108 84 152 84Z" fill="url(#v2glass)" />
      <ellipse cx="169" cy="146" rx="52" ry="42" fill="rgba(255,255,255,.05)" stroke="rgba(160,200,255,.55)" /><ellipse cx="291" cy="146" rx="52" ry="42" fill="rgba(255,255,255,.05)" stroke="rgba(160,200,255,.55)" />
      <MiniEye x={169} d="0s" /><MiniEye x={291} d="0.15s" />
      <path className="vr2-dia" d="M230 132l8 14-8 14-8-14z" fill="none" stroke="#9db9e6" strokeWidth="1.6" />
      <g fill="none" stroke="#9db9e6" strokeWidth="2" strokeLinecap="round" opacity=".8"><path d="M118 104V96Q118 94 122 94H134" /><path d="M342 104V96Q342 94 338 94H326" /><path d="M118 188V196Q118 198 122 198H134" /><path d="M342 188V196Q342 198 338 198H326" /></g>
      <g clipPath="url(#v2clip)"><rect className="vr2-scan" x="95" y="62" width="270" height="3" fill="url(#v2scan)" /><rect className="vr2-shine" x="-70" y="60" width="70" height="170" fill="url(#v2shine)" /></g>
      <circle className="vr2-led" cx="230" cy="77" r="3" fill="#4fd1a1" />
    </svg>
  );
}

export default function VrInfo() {
  const ref = useRef(); const [on, setOn] = useState(false);
  useEffect(() => {
    const el = ref.current; if (!el || !("IntersectionObserver" in window)) return setOn(true);
    const o = new IntersectionObserver(([e]) => { if (e.isIntersecting) { setOn(true); o.disconnect(); } }, { threshold: 0.15 });
    o.observe(el); return () => o.disconnect();
  }, []);
  return (
    <section className={"vr2" + (on ? " in" : "")} ref={ref} aria-label="VR clinic preview">
      {DOTS.map(([x, y], i) => <i key={i} className="vr2-dot" style={{ left: x + "%", top: y + "%", animationDelay: i * 0.35 + "s" }} />)}
      <div className="vr2-grid">
        <div className="vr2-left">{LEFT.map(([k, l], i) => (
          <div key={k} className="vr2-b" style={{ animationDelay: 0.2 + i * 0.15 + "s" }}><div className="vr2-bub" style={{ animationDelay: i * 0.5 + "s" }}><Icon k={k} s={28} /><span>{l}</span></div></div>))}</div>
        <div className="vr2-center">
          <i className="vr2-ring" /><i className="vr2-ring r2" />
          <Headset />
          <a className="btn vr2-cta" href="#game">Enter the clinic</a>
        </div>
        <div className="vr2-right">{RIGHT.map(([k, l, c], i) => (
          <div key={k} className={"vr2-card " + c} style={{ animationDelay: 0.4 + i * 0.13 + "s" }}><span className="vr2-ic"><Icon k={k} s={22} /></span><b>{l}</b></div>))}</div>
      </div>
    </section>
  );
}
