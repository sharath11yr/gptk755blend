// Scene engine for ECE Shorts: drawn devices, symbols and moving waveforms that SHOW the idea.
// Panel is 1000 x 900 units. Every item may have: at (first step shown), until (last step), hl (steps to glow).
import React from "react";
import { spring } from "remotion";
import { K, MONO, T } from "./eceshort";
import { SANS } from "./theme";

const vis = (step: number, it: any) => (it.at === undefined || step >= it.at) && (it.until === undefined || step <= it.until);
const glowing = (step: number, it: any) => it.hl !== undefined && (Array.isArray(it.hl) ? it.hl.includes(step) : it.hl === step);
const colr = (c?: string) => (c ? ((K as any)[c] || c) : undefined);

// ---------------------------------------------------------------- waveforms
const rnd = (k: number) => { const x = Math.sin(k * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
export const wave = (w: any, u: number, ph: number): number => {
  const c = w.cyc ?? 3, t = u * c + ph + (w.ph0 ?? 0);
  let v = 0;
  switch (w.wave || "sin") {
    case "sin": v = Math.sin(2 * Math.PI * t); break;
    case "square": v = Math.sin(2 * Math.PI * t) >= 0 ? 1 : -1; break;
    case "tri": v = 1 - 4 * Math.abs(((t + 0.25) % 1 + 1) % 1 - 0.5); break;
    case "saw": v = 2 * (((t % 1) + 1) % 1) - 1; break;
    case "voice": v = 0.55 * Math.sin(2 * Math.PI * t) + 0.3 * Math.sin(2 * Math.PI * 2.7 * t + 1) + 0.15 * Math.sin(2 * Math.PI * 5.3 * t); break;
    case "am": { const m = w.m ?? 0.6, fm = w.fm ?? (c / 8); v = (1 + m * Math.sin(2 * Math.PI * (u * fm + ph / 8))) / (1 + m) * Math.sin(2 * Math.PI * t); break; }
    case "fm": { const fm = w.fm ?? (c / 8), b = w.beta ?? 4; v = Math.sin(2 * Math.PI * t + b * Math.sin(2 * Math.PI * (u * fm + ph / 8))); break; }
    case "bits": { const bits: string = w.bits || "1011001"; const k = Math.floor(((u + ph / c) % 1 + 1) % 1 * bits.length); v = bits[k] === "1" ? 1 : -1; break; }
    case "noise": v = rnd(Math.floor((u + ph * 0.05) * 400)) * 2 - 1; break;
    case "flat": v = 0; break;
    case "pulse": v = ((t % 1) + 1) % 1 < (w.duty ?? 0.1) ? 1 : 0; break;
  }
  if (w.env) v *= Math.exp(w.env * u);
  if (w.rect === "half") v = Math.max(0, v);
  if (w.rect === "full") v = Math.abs(v);
  if (w.clip !== undefined) v = Math.max(-w.clip, Math.min(w.clip, v));
  if (w.noise) v += w.noise * (rnd(Math.floor(u * 300 + ph * 30)) * 2 - 1);
  return v + (w.dc ?? 0);
};

// travelling waveform along a straight path; amplitude may change along the way (gain / loss)
const Sig: React.FC<{ it: any; f: number; step: number }> = ({ it, f, step }) => {
  const [x1, y1] = it.from, [x2, y2] = it.to; const L = Math.hypot(x2 - x1, y2 - y1); const ang = Math.atan2(y2 - y1, x2 - x1) * 180 / Math.PI;
  const a1 = it.amp ?? 40, a2 = it.amp2 ?? a1; const ph = it.still ? 0 : -f * (it.speed ?? 0.04);
  const reveal = it.grow === false ? 1 : Math.min(1, Math.max(0, (f - (it.delay ?? 0)) / (it.dur ?? 18)));
  const N = 220; const pts: string[] = [];
  for (let k = 0; k <= N * reveal; k++) { const u = k / N; const a = a1 + (a2 - a1) * u; const d = it.decay ? Math.exp(-it.decay * u) : 1; pts.push(`${(u * L).toFixed(1)},${(-a * d * wave(it, u, ph)).toFixed(1)}`); }
  const col = glowing(step, it) ? K.hi : colr(it.color) || K.cyan;
  return <g transform={`translate(${x1},${y1}) rotate(${ang})`}>
    {it.axis !== false && <line x1={0} y1={0} x2={L} y2={0} stroke={K.line} strokeWidth={2} strokeDasharray="6 8" />}
    <polyline points={pts.join(" ")} fill="none" stroke={col} strokeWidth={it.w ?? 6} strokeLinejoin="round" strokeLinecap="round" />
    {it.arrow && reveal >= 1 && <polygon points={`${L + 4},0 ${L - 22},-14 ${L - 22},14`} fill={col} />}
    {it.label && <T x={L / 2} y={-(Math.max(a1, a2) + 34)} s={it.ls ?? 32} c={col} w={700}>{it.label}</T>}
  </g>;
};

// radio waves leaving an antenna: arcs moving outward
const Radio: React.FC<{ it: any; f: number }> = ({ it, f }) => {
  const [x, y] = it.from; const dir = it.dir ?? 0; const R = it.r ?? 500; const n = it.n ?? 5; const col = colr(it.color) || K.violet;
  return <g transform={`translate(${x},${y}) rotate(${dir})`}>{Array.from({ length: n }, (_, k) => {
    const r = ((f * (it.speed ?? 3) + k * R / n) % R) + 20; const o = 1 - r / R;
    return <path key={k} d={`M ${r * Math.cos(-0.5)} ${r * Math.sin(-0.5)} A ${r} ${r} 0 0 1 ${r * Math.cos(0.5)} ${r * Math.sin(0.5)}`} fill="none" stroke={col} strokeWidth={6} opacity={Math.max(0, o) * (it.fade === false ? 0.9 : 1)} />; })}</g>;
};

// packets / dots moving along a path
const Flow: React.FC<{ it: any; f: number }> = ({ it, f }) => {
  const pts: number[][] = it.path; const segs = pts.slice(1).map((p, i) => Math.hypot(p[0] - pts[i][0], p[1] - pts[i][1])); const tot = segs.reduce((a, b) => a + b, 0);
  const at = (d: number) => { d = ((d % tot) + tot) % tot; for (let i = 0; i < segs.length; i++) { if (d <= segs[i]) { const r = d / segs[i]; return [pts[i][0] + (pts[i + 1][0] - pts[i][0]) * r, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * r]; } d -= segs[i]; } return pts[pts.length - 1]; };
  const n = it.n ?? 6; const labels: string[] | undefined = it.labels; const col = colr(it.color) || K.gold;
  return <g>{it.line !== false && <polyline points={pts.map((p) => p.join(",")).join(" ")} fill="none" stroke={K.line} strokeWidth={4} strokeDasharray="8 10" />}
    {Array.from({ length: n }, (_, k) => { const [px, py] = at(f * (it.speed ?? 6) + k * tot / n); const lab = labels ? labels[k % labels.length] : undefined;
      return lab ? <g key={k}><rect x={px - Math.max(34, lab.length * 10 + 14)} y={py - 26} width={2 * Math.max(34, lab.length * 10 + 14)} height={52} rx={10} fill={col} /><T x={px} y={py + 2} s={30} c="#fff" w={800} f={MONO}>{lab}</T></g>
        : <circle key={k} cx={px} cy={py} r={it.r ?? 12} fill={col} />; })}</g>;
};

// oscilloscope screen showing a waveform
const Scope: React.FC<{ it: any; f: number; step: number }> = ({ it, f, step }) => {
  const { x, y } = it; const w = it.w ?? 300, h = it.h ?? 180; const ph = it.still ? 0 : -f * (it.speed ?? 0.03);
  const N = 200; const pts: string[] = []; const a = (h / 2 - 14) * (it.scale ?? 1);
  for (let k = 0; k <= N; k++) { const u = k / N; pts.push(`${(x + 10 + u * (w - 20)).toFixed(1)},${(y + h / 2 - a * wave(it, u, ph)).toFixed(1)}`); }
  const samples = it.samples ? Array.from({ length: it.samples + 1 }, (_, k) => k / it.samples) : [];
  const col = glowing(step, it) ? K.hi : colr(it.color) || "#46f29a";
  return <g>
    {it.bg !== false && <g><rect x={x} y={y} width={w} height={h} rx={16} fill="#0d1b2a" stroke={glowing(step, it) ? K.hi : "#22384f"} strokeWidth={glowing(step, it) ? 6 : 3} />
    {[1, 2, 3].map((k) => <line key={k} x1={x + w * k / 4} y1={y + 6} x2={x + w * k / 4} y2={y + h - 6} stroke="#1c3349" strokeWidth={2} />)}
    <line x1={x + 6} y1={y + h / 2} x2={x + w - 6} y2={y + h / 2} stroke="#1c3349" strokeWidth={2} /></g>}
    {it.samples ? samples.map((u, k) => { const vy = y + h / 2 - a * wave(it, u, 0); const vx = x + 10 + u * (w - 20); return <g key={k}><line x1={vx} y1={y + h / 2} x2={vx} y2={vy} stroke={K.gold} strokeWidth={3} /><circle cx={vx} cy={vy} r={8} fill={K.gold} /></g>; }) : null}
    {it.trace !== false && <polyline points={pts.join(" ")} fill="none" stroke={col} strokeWidth={5} opacity={it.samples ? 0.45 : 1} />}
    {it.title && <T x={x + w / 2} y={y - 26} s={it.ts ?? 30} c={K.dim} w={700}>{it.title}</T>}
  </g>;
};

// ---------------------------------------------------------------- drawn devices & symbols (centred at 0,0, ~ 160 units)
const S = (p: { c: string; g: boolean }) => ({ stroke: p.g ? K.hi : p.c, strokeWidth: p.g ? 8 : 6, fill: "none" as const, strokeLinejoin: "round" as const, strokeLinecap: "round" as const });
const ICON: Record<string, (c: string, g: boolean, it: any, f: number) => React.ReactNode> = {
  mic: (c, g) => <g><rect x={-28} y={-80} width={56} height={95} rx={28} fill="#e8eef6" {...S({ c, g })} /><path d="M -48 -10 Q -48 45 0 45 Q 48 45 48 -10" {...S({ c, g })} /><line x1={0} y1={45} x2={0} y2={75} {...S({ c, g })} /><line x1={-30} y1={75} x2={30} y2={75} {...S({ c, g })} /></g>,
  speaker: (c, g, it, f) => <g><polygon points="-50,-25 -20,-25 15,-60 15,60 -20,25 -50,25" fill="#e8eef6" {...S({ c, g })} />{[30, 55].map((r, k) => <path key={k} d={`M ${15 + r * 0.7} ${-r} Q ${15 + r * 1.3} 0 ${15 + r * 0.7} ${r}`} {...S({ c, g })} opacity={it.on ? 0.5 + 0.5 * Math.sin(f / 3 + k) : 0.25} />)}</g>,
  ear: (c, g) => <g><path d="M 30 50 Q 0 75 -15 45 Q -25 25 -5 10 Q 20 -10 10 -35 Q -5 -70 -35 -55 Q -60 -40 -50 -10" {...S({ c, g })} /><path d="M -20 -20 Q -15 -40 5 -30" {...S({ c, g })} /></g>,
  person: (c, g) => <g><circle cx={0} cy={-55} r={30} fill="#ffe0c2" {...S({ c, g })} /><path d="M -50 70 Q -50 0 0 0 Q 50 0 50 70 Z" fill="#cfe3f7" {...S({ c, g })} /></g>,
  tower: (c, g) => <g><polyline points="-45,80 0,-70 45,80" {...S({ c, g })} /><line x1={-30} y1={40} x2={30} y2={40} {...S({ c, g })} /><line x1={-17} y1={0} x2={17} y2={0} {...S({ c, g })} /><line x1={-30} y1={40} x2={17} y2={0} {...S({ c, g })} /><line x1={30} y1={40} x2={-17} y2={0} {...S({ c, g })} /><circle cx={0} cy={-78} r={10} fill={g ? K.hi : c} /></g>,
  antenna: (c, g, it) => { const h = it.len ?? 120; return <g><line x1={0} y1={60} x2={0} y2={60 - h} {...S({ c, g })} /><line x1={-35} y1={60} x2={35} y2={60} {...S({ c, g })} /><circle cx={0} cy={60 - h} r={9} fill={g ? K.hi : c} /></g>; },
  dipole: (c, g, it) => { const h = it.len ?? 160; return <g><line x1={0} y1={-12} x2={0} y2={-12 - h / 2} {...S({ c, g })} /><line x1={0} y1={12} x2={0} y2={12 + h / 2} {...S({ c, g })} /><line x1={0} y1={-12} x2={-50} y2={-12} {...S({ c, g })} /><line x1={0} y1={12} x2={-50} y2={12} {...S({ c, g })} /></g>; },
  phone: (c, g) => <g><rect x={-42} y={-78} width={84} height={156} rx={16} fill="#e8eef6" {...S({ c, g })} /><rect x={-30} y={-60} width={60} height={104} rx={4} fill="#cfe3f7" /><circle cx={0} cy={60} r={7} fill={c} /></g>,
  laptop: (c, g) => <g><rect x={-70} y={-60} width={140} height={90} rx={8} fill="#cfe3f7" {...S({ c, g })} /><path d="M -90 40 L 90 40 L 75 55 L -75 55 Z" fill="#e8eef6" {...S({ c, g })} /></g>,
  router: (c, g) => <g><rect x={-70} y={0} width={140} height={45} rx={10} fill="#e8eef6" {...S({ c, g })} /><line x1={-45} y1={0} x2={-60} y2={-60} {...S({ c, g })} /><line x1={45} y1={0} x2={60} y2={-60} {...S({ c, g })} />{[-35, -10, 15, 40].map((x) => <circle key={x} cx={x} cy={22} r={5} fill={K.green} />)}</g>,
  radioset: (c, g) => <g><rect x={-80} y={-45} width={160} height={95} rx={14} fill="#e8eef6" {...S({ c, g })} /><circle cx={-35} cy={5} r={26} {...S({ c, g })} /><rect x={15} y={-20} width={50} height={22} rx={4} {...S({ c, g })} /><line x1={50} y1={-45} x2={80} y2={-100} {...S({ c, g })} /></g>,
  satellite: (c, g) => <g><rect x={-22} y={-22} width={44} height={44} rx={6} fill="#e8eef6" {...S({ c, g })} /><rect x={-95} y={-15} width={60} height={30} fill="#cfe3f7" {...S({ c, g })} /><rect x={35} y={-15} width={60} height={30} fill="#cfe3f7" {...S({ c, g })} /><path d="M -15 30 Q 0 50 15 30" {...S({ c, g })} /></g>,
  earth: (c, g) => <g><path d="M -520 60 Q 0 -40 520 60" fill="#d9f0e1" stroke={g ? K.hi : K.green} strokeWidth={6} /></g>,
  house: (c, g) => <g><polygon points="-70,0 0,-60 70,0" fill="#ffe8cc" {...S({ c, g })} /><rect x={-55} y={0} width={110} height={70} fill="#e8eef6" {...S({ c, g })} /><rect x={-15} y={25} width={30} height={45} {...S({ c, g })} /></g>,
  car: (c, g) => <g><path d="M -90 20 L -90 -5 L -55 -10 L -30 -40 L 35 -40 L 60 -10 L 90 -5 L 90 20 Z" fill="#cfe3f7" {...S({ c, g })} /><circle cx={-50} cy={25} r={18} fill="#fff" {...S({ c, g })} /><circle cx={50} cy={25} r={18} fill="#fff" {...S({ c, g })} /></g>,
  train: (c, g) => <g><rect x={-110} y={-45} width={220} height={80} rx={18} fill="#cfe3f7" {...S({ c, g })} />{[-75, -25, 25].map((x) => <rect key={x} x={x} y={-30} width={36} height={28} rx={4} {...S({ c, g })} />)}<circle cx={-70} cy={42} r={12} {...S({ c, g })} /><circle cx={70} cy={42} r={12} {...S({ c, g })} /></g>,
  chip: (c, g, it) => <g><rect x={-60} y={-50} width={120} height={100} rx={10} fill="#2b3b4f" stroke={g ? K.hi : c} strokeWidth={g ? 8 : 4} />{[-35, -12, 12, 35].map((x) => <g key={x}><line x1={x} y1={-50} x2={x} y2={-68} stroke={K.wire} strokeWidth={5} /><line x1={x} y1={50} x2={x} y2={68} stroke={K.wire} strokeWidth={5} /></g>)}<T x={0} y={0} s={it.cs ?? 30} c="#fff" w={800}>{it.text ?? ""}</T></g>,
  amp: (c, g, it) => <g><polygon points="-60,-65 -60,65 65,0" fill="#e8eef6" {...S({ c, g })} />{it.text && <T x={-18} y={2} s={28} c={g ? K.hi : c} w={800}>{it.text}</T>}</g>,
  mixer: (c, g) => <g><circle r={45} fill="#e8eef6" {...S({ c, g })} /><line x1={-32} y1={-32} x2={32} y2={32} {...S({ c, g })} /><line x1={32} y1={-32} x2={-32} y2={32} {...S({ c, g })} /></g>,
  adder: (c, g) => <g><circle r={40} fill="#e8eef6" {...S({ c, g })} /><line x1={-22} y1={0} x2={22} y2={0} {...S({ c, g })} /><line x1={0} y1={-22} x2={0} y2={22} {...S({ c, g })} /></g>,
  osc: (c, g, it, f) => <g><circle r={45} fill="#e8eef6" {...S({ c, g })} /><path d={`M -28 0 Q -14 ${-30 * Math.cos(f / 4)} 0 0 Q 14 ${30 * Math.cos(f / 4)} 28 0`} {...S({ c, g })} /></g>,
  block: (c, g, it) => { const w = it.bw ?? 170, h = it.bh ?? 110; return <g><rect x={-w / 2} y={-h / 2} width={w} height={h} rx={16} fill="#e8eef6" {...S({ c, g })} /><T x={0} y={2} s={it.cs ?? 32} c={g ? K.hi : K.text} w={800}>{it.text ?? ""}</T></g>; },
  filter: (c, g, it) => <g><rect x={-80} y={-55} width={160} height={110} rx={14} fill="#e8eef6" {...S({ c, g })} /><path d={it.band ? "M -60 35 L -30 35 Q -20 -30 0 -30 Q 20 -30 30 35 L 60 35" : "M -60 -25 L 0 -25 Q 25 -25 35 35 L 60 35"} {...S({ c, g })} /></g>,
  adc: (c, g, it) => <g><rect x={-80} y={-55} width={160} height={110} rx={14} fill="#e8eef6" {...S({ c, g })} /><polyline points="-55,35 -35,35 -35,15 -15,15 -15,-5 5,-5 5,-25 25,-25 25,-40 50,-40" {...S({ c, g })} /><T x={0} y={80} s={28} c={K.dim} w={700}>{it.text ?? "ADC"}</T></g>,
  clock: (c, g, it, f) => <g><circle r={50} fill="#fff" {...S({ c, g })} /><line x1={0} y1={0} x2={0} y2={-35} {...S({ c, g })} /><line x1={0} y1={0} x2={30 * Math.sin(f / 10)} y2={-30 * Math.cos(f / 10)} {...S({ c, g })} /></g>,
  cable: (c, g, it) => { const L = it.len ?? 600; return <g><rect x={0} y={-22} width={L} height={44} rx={22} fill="#e8eef6" {...S({ c, g })} /><line x1={0} y1={0} x2={L} y2={0} stroke={K.gold} strokeWidth={6} /></g>; },
  fibre: (c, g, it) => { const L = it.len ?? 700; return <g><rect x={0} y={-60} width={L} height={120} rx={20} fill="#e3f2fd" {...S({ c, g })} /><rect x={0} y={-30} width={L} height={60} fill="#bbdefb" /></g>; },
  cloud: (c, g) => <g><path d="M -70 30 Q -100 30 -95 0 Q -95 -30 -60 -30 Q -50 -65 -10 -60 Q 25 -80 50 -45 Q 95 -50 95 -5 Q 100 30 65 30 Z" fill="#f2f4f8" {...S({ c, g })} /></g>,
  bolt: (c, g) => <polygon points="10,-60 -30,10 0,10 -10,60 30,-10 0,-10" fill={K.gold} stroke={g ? K.hi : K.gold} strokeWidth={4} />,
  bulb: (c, g, it) => <g><circle cx={0} cy={-15} r={45} fill={it.on ? "#fff3b0" : "#fff"} {...S({ c: it.on ? K.gold : c, g })} />{it.on && <circle cx={0} cy={-15} r={75} fill={K.gold} opacity={0.18} />}<rect x={-20} y={30} width={40} height={30} {...S({ c, g })} /></g>,
  battery: (c, g, it) => { const lv = it.level ?? 1; return <g><rect x={-45} y={-80} width={90} height={160} rx={12} fill="#fff" {...S({ c, g })} /><rect x={-18} y={-95} width={36} height={15} fill={c} /><rect x={-35} y={70 - 140 * lv} width={70} height={140 * lv} rx={6} fill={lv > 0.3 ? K.green : K.red} /></g>; },
  wifi: (c, g) => <g>{[25, 55, 85].map((r) => <path key={r} d={`M ${-r * 0.8} ${-r * 0.6} Q 0 ${-r * 1.2} ${r * 0.8} ${-r * 0.6}`} {...S({ c, g })} />)}<circle cx={0} cy={0} r={10} fill={c} /></g>,
  eye: (c, g) => <g><path d="M -70 0 Q 0 -55 70 0 Q 0 55 -70 0 Z" fill="#fff" {...S({ c, g })} /><circle r={22} fill={c} /></g>,
  wheel: (c, g, it, f) => <g transform={`rotate(${(it.spin ?? 0) * f})`}><circle r={70} fill="#fff" {...S({ c, g })} />{[0, 60, 120].map((a) => <line key={a} x1={-70 * Math.cos(a * Math.PI / 180)} y1={-70 * Math.sin(a * Math.PI / 180)} x2={70 * Math.cos(a * Math.PI / 180)} y2={70 * Math.sin(a * Math.PI / 180)} {...S({ c, g })} />)}<circle cx={0} cy={-70} r={12} fill={K.red} /></g>,

  res: (c, g, it) => { const L = it.len ?? 160; return <g><polyline points={`${-L / 2},0 ${-L / 4},0 ${-L / 4 + 10},-22 ${-L / 4 + 25},22 ${-L / 4 + 40},-22 ${-L / 4 + 55},22 ${-L / 4 + 70},-22 ${L / 4},0 ${L / 2},0`} {...S({ c, g })} />{it.hot && <rect x={-L / 4} y={-30} width={L / 2} height={60} rx={20} fill={K.red} opacity={0.25} />}</g>; },
  cap: (c, g, it) => { const q = it.q ?? 0; return <g><line x1={-90} y1={0} x2={-14} y2={0} {...S({ c, g })} /><line x1={14} y1={0} x2={90} y2={0} {...S({ c, g })} /><line x1={-14} y1={-55} x2={-14} y2={55} {...S({ c, g })} /><line x1={14} y1={-55} x2={14} y2={55} {...S({ c, g })} />
    {Array.from({ length: Math.round(q * 5) }, (_, k) => <g key={k}><T x={-30} y={-44 + k * 22} s={22} c={K.red} w={800}>+</T><T x={30} y={-44 + k * 22} s={22} c={K.cyan} w={800}>−</T></g>)}</g>; },
  npn: (c, g) => <g><circle r={70} fill="#fff" {...S({ c, g })} /><line x1={-20} y1={-40} x2={-20} y2={40} {...S({ c, g })} /><line x1={-70} y1={0} x2={-20} y2={0} {...S({ c, g })} /><line x1={-20} y1={-15} x2={35} y2={-60} {...S({ c, g })} /><line x1={-20} y1={15} x2={35} y2={60} {...S({ c, g })} /><polygon points="35,60 12,56 26,40" fill={g ? K.hi : c} /><T x={-60} y={-22} s={24} c={K.dim}>B</T><T x={50} y={-62} s={24} c={K.dim}>C</T><T x={50} y={62} s={24} c={K.dim}>E</T></g>,
  nmos: (c, g) => <g><line x1={-70} y1={0} x2={-30} y2={0} {...S({ c, g })} /><line x1={-30} y1={-45} x2={-30} y2={45} {...S({ c, g })} /><line x1={-15} y1={-45} x2={-15} y2={45} {...S({ c, g })} /><polyline points="-15,-30 30,-30 30,-70" {...S({ c, g })} /><polyline points="-15,30 30,30 30,70" {...S({ c, g })} /><T x={-60} y={-22} s={24} c={K.dim}>G</T><T x={52} y={-62} s={24} c={K.dim}>D</T><T x={52} y={62} s={24} c={K.dim}>S</T></g>,
  charge: (c, g, it) => <g><circle r={it.r ?? 50} fill={it.neg ? "#d7ecff" : "#ffe0e0"} stroke={it.neg ? K.cyan : K.red} strokeWidth={6} /><T x={0} y={3} s={(it.r ?? 50) * 1.1} c={it.neg ? K.cyan : K.red} w={800}>{it.neg ? "−" : "+"}</T></g>,
  magnet: (c, g) => <g><rect x={-90} y={-30} width={90} height={60} fill="#e53935" /><rect x={0} y={-30} width={90} height={60} fill="#1e88e5" /><T x={-45} y={2} s={36} c="#fff" w={800}>N</T><T x={45} y={2} s={36} c="#fff" w={800}>S</T></g>,
  motor: (c, g, it, f) => <g><circle r={75} fill="#e8eef6" {...S({ c, g })} /><g transform={`rotate(${(it.spin ?? 6) * f})`}><line x1={-55} y1={0} x2={55} y2={0} stroke={K.red} strokeWidth={10} /><line x1={0} y1={-55} x2={0} y2={55} stroke={K.cyan} strokeWidth={10} /></g><circle r={14} fill={c} /><T x={0} y={4} s={0} c={c}> </T></g>,
  fan: (c, g, it, f) => <g><g transform={`rotate(${(it.spin ?? 12) * f})`}>{[0, 120, 240].map((a) => <ellipse key={a} cx={0} cy={-45} rx={20} ry={45} fill="#cfe3f7" {...S({ c, g })} transform={`rotate(${a})`} />)}</g><circle r={14} fill={c} /><line x1={0} y1={14} x2={0} y2={120} {...S({ c, g })} /></g>,
  meter: (c, g, it, f) => <g><rect x={-80} y={-90} width={160} height={180} rx={16} fill="#fff" {...S({ c, g })} /><rect x={-60} y={-60} width={120} height={46} rx={6} fill="#0d1b2a" /><T x={0} y={-36} s={30} c="#46f29a" f={MONO} w={700}>{it.text ?? "kWh"}</T><g transform={`translate(0,40) rotate(${(it.spin ?? 8) * f})`}><circle r={28} fill="#eee" {...S({ c, g })} /><line x1={0} y1={0} x2={26} y2={0} stroke={K.red} strokeWidth={6} /></g></g>,
  seg7: (c, g, it) => { const on: string = it.segs ?? ""; const sg = (k: string, x: number, y: number, w: number, h: number) => <rect key={k} x={x} y={y} width={w} height={h} rx={8} fill={on.includes(k) ? K.red : "#eeeeee"} />;
    return <g><rect x={-80} y={-130} width={160} height={260} rx={14} fill="#1b1b1b" />{sg("a", -45, -115, 90, 18)}{sg("b", 45, -105, 18, 95)}{sg("c", 45, 10, 18, 95)}{sg("d", -45, 105, 90, 18)}{sg("e", -63, 10, 18, 95)}{sg("f", -63, -105, 18, 95)}{sg("g", -45, -9, 90, 18)}</g>; },
  traffic: (c, g, it) => { const l = it.light ?? "r"; return <g><rect x={-45} y={-125} width={90} height={250} rx={20} fill="#263238" />{[["r", -80, "#e53935"], ["y", 0, "#fbc02d"], ["g", 80, "#43a047"]].map(([k, y, col]: any) => <circle key={k} cx={0} cy={y} r={32} fill={l === k ? col : "#455a64"} />)}</g>; },
  wafer: (c, g, it) => { const n = it.n ?? 8, bad: number[] = it.bad ?? []; const cs = 300 / n; return <g><circle r={170} fill="#cfd8dc" {...S({ c, g })} />{Array.from({ length: n * n }, (_, k) => { const i = k % n, j = Math.floor(k / n); const x = -150 + i * cs, y = -150 + j * cs; if (Math.hypot(x + cs / 2, y + cs / 2) > 160) return null;
      return <rect key={k} x={x + 2} y={y + 2} width={cs - 4} height={cs - 4} fill={bad.includes(k) ? K.red : "#90caf9"} />; })}</g>; },
  plug: (c, g) => <g><rect x={-40} y={-50} width={80} height={80} rx={14} fill="#fff" {...S({ c, g })} /><line x1={-15} y1={30} x2={-15} y2={60} {...S({ c, g })} /><line x1={15} y1={30} x2={15} y2={60} {...S({ c, g })} /></g>,
  glass: (c, g, it) => { const real = it.real ?? 0.7; return <g><path d="M -60 -100 L 60 -100 L 45 100 L -45 100 Z" fill="#fff" {...S({ c, g })} /><path d={`M ${-45 - 15 * (1 - real)} ${100 - 200 * real} L ${45 + 15 * (1 - real)} ${100 - 200 * real} L 45 100 L -45 100 Z`} fill="#ffb300" /><rect x={-60} y={-100} width={120} height={200 * (1 - real)} fill="#fffde7" opacity={0.9} /></g>; },
  heat: (c, g, it, f) => <g>{[-30, 0, 30].map((x, k) => <path key={k} d={`M ${x} 40 Q ${x - 15} 15 ${x} -10 Q ${x + 15} -35 ${x} -60`} stroke={K.red} strokeWidth={6} fill="none" opacity={0.4 + 0.4 * Math.sin(f / 4 + k)} />)}</g>,
  dish: (c, g) => <g><path d="M -70 -60 Q 30 0 -70 60" fill="#e8eef6" {...S({ c, g })} /><line x1={-40} y1={0} x2={30} y2={0} {...S({ c, g })} /><line x1={-50} y1={50} x2={-50} y2={110} {...S({ c, g })} /></g>,
  plane: (c, g) => <g><path d="M -90 0 L 70 -8 Q 95 0 70 8 Z" fill="#cfe3f7" {...S({ c, g })} /><path d="M -10 -4 L -40 -60 L -20 -60 L 20 -4" fill="#cfe3f7" {...S({ c, g })} /><path d="M -10 4 L -40 60 L -20 60 L 20 4" fill="#cfe3f7" {...S({ c, g })} /></g>,
  drone: (c, g, it, f) => <g><rect x={-40} y={-15} width={80} height={30} rx={10} fill="#cfe3f7" {...S({ c, g })} />{[-80, 80].map((x) => <g key={x}><line x1={x * 0.5} y1={0} x2={x} y2={-20} {...S({ c, g })} /><ellipse cx={x} cy={-25} rx={40 * Math.abs(Math.cos(f / 2))} ry={6} fill={c} /></g>)}</g>,
  bit: (c, g, it) => <g><rect x={-38} y={-45} width={76} height={90} rx={12} fill={it.v === "1" || it.v === 1 ? "rgba(10,155,85,0.15)" : "#f3f5f8"} stroke={g ? K.hi : it.v === "1" || it.v === 1 ? K.green : K.line} strokeWidth={g ? 7 : 5} /><T x={0} y={3} s={50} c={it.v === "1" || it.v === 1 ? K.green : K.dim} f={MONO} w={800}>{String(it.v)}</T>{it.w !== undefined && <T x={0} y={-68} s={24} c={K.dim}>{String(it.w)}</T>}</g>,
  gate: (c, g, it) => { const t = it.gt ?? "AND"; const body = t === "OR" || t === "XOR" || t === "NOR" ? <path d="M -55 -45 Q -25 0 -55 45 Q 30 45 60 0 Q 30 -45 -55 -45 Z" fill="#e8eef6" {...S({ c, g })} /> : t === "NOT" ? <polygon points="-50,-40 -50,40 40,0" fill="#e8eef6" {...S({ c, g })} /> : <path d="M -55 -45 L 10 -45 Q 60 -45 60 0 Q 60 45 10 45 L -55 45 Z" fill="#e8eef6" {...S({ c, g })} />;
    return <g>{body}{t === "XOR" && <path d="M -70 -45 Q -40 0 -70 45" {...S({ c, g })} />}{(t === "NAND" || t === "NOR" || t === "NOT") && <circle cx={t === "NOT" ? 52 : 72} cy={0} r={11} fill="#fff" {...S({ c, g })} />}<T x={0} y={72} s={24} c={K.dim} w={700}>{t}</T></g>; },
  stack: (c, g, it) => { const items: string[] = it.items ?? []; return <g><polyline points="-90,-200 -90,200 90,200 90,-200" {...S({ c, g })} />{items.map((t, k) => <g key={k}><rect x={-80} y={190 - (k + 1) * 64} width={160} height={58} rx={10} fill="#cfe3f7" stroke={K.cyan} strokeWidth={3} /><T x={0} y={190 - (k + 1) * 64 + 30} s={30} c={K.text} f={MONO}>{t}</T></g>)}</g>; },
  gauge: (c, g, it) => { const v = Math.max(0, Math.min(1, it.value ?? 0.5)); const a = Math.PI * (1 - v); return <g><path d="M -80 0 A 80 80 0 0 1 80 0" {...S({ c, g })} /><line x1={0} y1={0} x2={70 * Math.cos(a)} y2={-70 * Math.sin(a)} stroke={K.red} strokeWidth={7} strokeLinecap="round" /><circle r={9} fill={c} /></g>; },
  ff: (c, g, it) => { const ins: string[][] = it.ins ?? []; const ys = ins.length === 1 ? [-60] : ins.length === 2 ? [-110, -10] : ins.map((_, k) => -120 + k * 70);
    const one = (v: any) => String(v) === "1"; const bitc = (v: any) => one(v) ? K.green : v === "?" ? K.hi : K.dim;
    const pin = (y: number, v: any, nm: string, k: number) => <g key={k}><line x1={-250} y1={y} x2={-140} y2={y} stroke={bitc(v)} strokeWidth={7} />
      <rect x={-330} y={y - 38} width={76} height={76} rx={12} fill={one(v) ? "rgba(10,155,85,0.15)" : "#f3f5f8"} stroke={bitc(v)} strokeWidth={5} /><T x={-292} y={y + 3} s={50} c={bitc(v)} f={MONO} w={800}>{String(v)}</T>
      <T x={-105} y={y + 2} s={40} c={K.text} w={800}>{nm}</T></g>;
    const q = it.q; const qc = q === "?" ? K.hi : one(q) ? K.gold : K.dim;
    return <g><rect x={-140} y={-170} width={280} height={340} rx={18} fill="#fff" {...S({ c, g })} />
      <T x={0} y={30} s={46} c={K.violet} w={800}>{it.t ?? ""}</T><T x={0} y={80} s={24} c={K.dim} w={700}>flip-flop</T>
      {ins.map(([nm, v], k) => pin(ys[k], v, nm, k))}
      <line x1={-250} y1={110} x2={-140} y2={110} stroke={it.edge ? K.hi : K.wire} strokeWidth={7} /><polyline points="-140,88 -112,110 -140,132" {...S({ c, g })} />
      <polyline points={`-340,130 -310,130 -310,80 -270,80 -270,130 -255,130`} fill="none" stroke={it.edge ? K.hi : K.dim} strokeWidth={5} />
      {it.edge && <polygon points="-310,95 -322,115 -298,115" fill={K.hi} />}
      <T x={-300} y={170} s={24} c={K.dim} w={700}>CLK</T>
      <line x1={140} y1={-60} x2={230} y2={-60} stroke={qc} strokeWidth={7} /><T x={105} y={-58} s={40} c={K.text} w={800}>Q</T>
      <circle cx={290} cy={-60} r={56} fill={one(q) ? "#fff3b0" : "#f3f5f8"} stroke={qc} strokeWidth={6} />{one(q) && <circle cx={290} cy={-60} r={84} fill={K.gold} opacity={0.2} />}
      <T x={290} y={-56} s={58} c={qc} f={MONO} w={800}>{String(q ?? "")}</T></g>; },
  dec: (c, g, it) => { const n = it.n ?? 3; const bits: string = it.bits ?? ""; const outs = 2 ** n; const sp = Math.min(70, 720 / outs); const H = outs * sp + 40; const lit = it.lit ?? -1;
    const iy = (k: number) => -((n - 1) * 90) / 2 + k * 90;
    return <g><rect x={-110} y={-H / 2} width={220} height={H} rx={18} fill="#fff" {...S({ c, g })} /><T x={0} y={4} s={34} c={K.violet} w={800}>{`${n}→${outs}`}</T>
      {Array.from({ length: n }, (_, k) => { const v = bits[k] ?? "0"; const on = v === "1"; const col = on ? K.green : K.dim; const y = iy(k);
        return <g key={k}><line x1={-230} y1={y} x2={-110} y2={y} stroke={col} strokeWidth={6} /><rect x={-310} y={y - 36} width={72} height={72} rx={12} fill={on ? "rgba(10,155,85,0.15)" : "#f3f5f8"} stroke={col} strokeWidth={5} /><T x={-274} y={y + 3} s={46} c={col} f={MONO} w={800}>{v}</T></g>; })}
      {Array.from({ length: outs }, (_, k) => { const y = -H / 2 + 20 + sp * (k + 0.5); const on = k === lit; const r = Math.min(20, sp * 0.36);
        return <g key={k}><line x1={110} y1={y} x2={200} y2={y} stroke={on ? K.gold : K.line} strokeWidth={on ? 6 : 4} /><circle cx={200 + r + 4} cy={y} r={r} fill={on ? "#ffd54a" : "#eceff1"} stroke={on ? K.gold : K.line} strokeWidth={4} />
          {on && <circle cx={200 + r + 4} cy={y} r={r * 2.2} fill={K.gold} opacity={0.25} />}<T x={250 + 2 * r} y={y + 2} s={Math.min(30, sp * 0.62)} c={on ? K.hi : K.dim} w={on ? 800 : 600} a="start">{`Y${k}`}</T></g>; })}</g>; },
};

const Icon: React.FC<{ it: any; f: number; step: number }> = ({ it, f, step }) => {
  const g = glowing(step, it); const c = colr(it.color) || K.wire; const draw = ICON[it.o];
  const age = it.at !== undefined && step === it.at ? f : 99; const pop = it.pop === false ? 1 : spring({ frame: age, fps: 30, config: { damping: 13 } });
  const bob = it.bob ? Math.sin(f / 6) * it.bob : 0; const mx = it.move ? it.move[0] * Math.min(1, f / (it.mdur ?? 60)) : 0; const my = it.move ? it.move[1] * Math.min(1, f / (it.mdur ?? 60)) : 0;
  return <g transform={`translate(${it.x + mx},${it.y + bob + my}) scale(${(it.s ?? 1) * pop}) ${it.flip ? "scale(-1,1)" : ""}`}>{draw ? draw(c, g, it, f) : null}
    {it.label && <T x={0} y={(it.ly ?? 115)} s={it.ls ?? 32} c={g ? K.hi : K.dim} w={700}>{it.label}</T>}</g>;
};

// ---------------------------------------------------------------- the scene
export const Scene: React.FC<any> = ({ step, f, items = [], sub }) => <g>{items.map((it: any, i: number) => {
  if (!vis(step, it)) return null; const lf = it.at !== undefined && step === it.at ? f : f + 200;
  switch (it.o) {
    case "sig": return <Sig key={i} it={it} f={lf} step={step} />;
    case "radio": return <Radio key={i} it={it} f={f} />;
    case "flow": return <Flow key={i} it={it} f={f} />;
    case "scope": return <Scope key={i} it={it} f={f} step={step} />;
    case "line": return <polyline key={i} points={it.pts.map((p: number[]) => p.join(",")).join(" ")} fill="none" stroke={glowing(step, it) ? K.hi : colr(it.color) || K.wire} strokeWidth={it.w ?? 6} strokeDasharray={it.dash ? "12 10" : undefined} strokeLinejoin="round" />;
    case "arrow": { const [x1, y1] = it.from, [x2, y2] = it.to; const a = Math.atan2(y2 - y1, x2 - x1); const c = colr(it.color) || K.dim;
      return <g key={i}><line x1={x1} y1={y1} x2={x2 - 20 * Math.cos(a)} y2={y2 - 20 * Math.sin(a)} stroke={c} strokeWidth={it.w ?? 6} /><polygon points={`${x2},${y2} ${x2 - 30 * Math.cos(a) + 15 * Math.sin(a)},${y2 - 30 * Math.sin(a) - 15 * Math.cos(a)} ${x2 - 30 * Math.cos(a) - 15 * Math.sin(a)},${y2 - 30 * Math.sin(a) + 15 * Math.cos(a)}`} fill={c} />
        {it.label && <T x={(x1 + x2) / 2} y={(y1 + y2) / 2 - 30} s={it.ls ?? 30} c={c} w={700}>{it.label}</T>}</g>; }
    case "txt": return <T key={i} x={it.x} y={it.y} s={it.s ?? 40} c={glowing(step, it) ? K.hi : colr(it.color) || K.text} w={it.w ?? 800} f={it.mono ? MONO : SANS} a={it.a ?? "middle"}>{it.t}</T>;
    case "big": { const p = spring({ frame: lf, fps: 30, config: { damping: 12 } }); return <g key={i} transform={`translate(${it.x ?? 500},${it.y ?? 450}) scale(${p})`}><rect x={-(it.bw ?? 420) / 2} y={-55} width={it.bw ?? 420} height={110} rx={24} fill="#fff7ec" stroke={K.hi} strokeWidth={6} /><T x={0} y={3} s={it.s ?? 58} c={K.hi} w={800}>{it.t}</T></g>; }
    case "box": return <rect key={i} x={it.x} y={it.y} width={it.w} height={it.h} rx={it.r ?? 20} fill={colr(it.fill) || "none"} stroke={glowing(step, it) ? K.hi : colr(it.color) || K.line} strokeWidth={it.sw ?? 4} strokeDasharray={it.dash ? "12 10" : undefined} opacity={it.op ?? 1} />;
    case "noise": return <g key={i}>{Array.from({ length: it.n ?? 30 }, (_, k) => { const x = it.x + rnd(k * 3.1 + Math.floor(f / 3)) * it.w, y = it.y + rnd(k * 7.7 + Math.floor(f / 3)) * it.h; return <circle key={k} cx={x} cy={y} r={5} fill={colr(it.color) || K.red} opacity={0.6} />; })}</g>;
    case "vis": return <g key={i}>{sub && sub(it.v, it.x ?? 0, it.y ?? 0, it.w ?? 1000, it.h ?? 900, it.step !== undefined ? it.step : step - (it.at ?? 0), lf)}</g>;
    default: return <Icon key={i} it={it} f={lf} step={step} />;
  }
})}</g>;
