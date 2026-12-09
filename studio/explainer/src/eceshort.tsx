// ECE Shorts: a composition made for 9:16 phones (1080x1920), not a crop of the long videos.
// One episode = hook -> explanation beats -> answer -> "Comment your answer!".
// Every beat has its own narration (voice_short.py times it) and tells the visual which step to show.
// Visuals are drawn here for a portrait panel (1000 x 900) with large strokes and text.
import React from "react";
import { AbsoluteFill, Audio, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SANS, fade, prog, rise } from "./theme";
import { THEMES } from "./lab";
import "@fontsource/jetbrains-mono/500.css";
import { Scene } from "./scene";

export const MONO = `"JetBrains Mono", monospace`;
// same look as the long courses: the light "ece" lab theme (src/lab.tsx THEMES.ece)
const E = THEMES.ece;
export const K = {
  bg: E.bg0, bg1: E.bg1, panel: "#ffffff", line: E.off, text: E.text, dim: E.dim, cyan: E.cyan,
  gold: E.amber, green: E.green, red: E.red, violet: "#6a3fd6", wire: E.wire, hi: E.amber, grid: E.grid, grid2: E.grid2,
};
const SUBJ: Record<string, string> = {
  analog: "#0077b6", digital: "#0a9b55", network: "#b5651d", comm: "#6a3fd6", micro: "#d96c00", memory: "#c2185b",
  c: "#2e7d32", vlsi: "#1565c0", signals: "#8d6e00", control: "#d84315", power: "#c62828", em: "#00897b",
};
const W = 1000, H = 900;   // visual panel size (SVG units)

// ------------------------------------------------------------------ small helpers
export const T: React.FC<{ x: number; y: number; s?: number; c?: string; a?: any; w?: number; f?: string; o?: number; children: any }> =
  ({ x, y, s = 40, c = K.text, a = "middle", w = 600, f = SANS, o = 1, children }) =>
  <text x={x} y={y} fontSize={s} fill={c} textAnchor={a} fontFamily={f} fontWeight={w} opacity={o} dominantBaseline="middle">{children}</text>;
const vis = (step: number, at?: number) => (at === undefined || step >= at);
const hl = (step: number, h?: number | number[]) => h !== undefined && (Array.isArray(h) ? h.includes(step) : h === step);

// ------------------------------------------------------------------ 1. schematic on a grid (cells of 100 units)
const P = (p: number[]) => [p[0] * 100, p[1] * 100];
const Elem: React.FC<{ e: any; on: boolean; glow: boolean }> = ({ e, on, glow }) => {
  const [ax, ay] = P(e.a), [bx, by] = P(e.b || e.a);
  const col = glow ? K.hi : (e.color || K.wire); const sw = glow ? 9 : 7;
  const len = Math.hypot(bx - ax, by - ay), ang = Math.atan2(by - ay, bx - ax) * 180 / Math.PI;
  const mx = (ax + bx) / 2, my = (ay + by) / 2; const body = 90;
  const lead = (len - body) / 2;
  const vert = Math.abs(ang) % 180 === 90; const ls = e.ls || 44; const lw = String(e.label || "").length * ls * 0.58;
  const left = vert && e.lx === undefined && mx + 78 + lw > W - 10;
  const lbl = e.label ? <g transform={`translate(${mx},${my})`}><T x={e.lx ?? (vert ? (left ? -78 : 78) : 0)} y={e.ly ?? (vert ? 0 : -62)} s={ls} c={glow ? K.hi : K.text} a={vert ? (left ? "end" : "start") : "middle"}>{e.label}</T></g> : null;
  const leads = <><line x1={0} y1={0} x2={lead} y2={0} stroke={col} strokeWidth={sw} /><line x1={lead + body} y1={0} x2={len} y2={0} stroke={col} strokeWidth={sw} /></>;
  let sym: any = null;
  const g = (inner: any) => <g transform={`translate(${ax},${ay}) rotate(${ang})`}>{leads}<g transform={`translate(${lead},0)`}>{inner}</g></g>;
  switch (e.t) {
    case "W": return <line x1={ax} y1={ay} x2={bx} y2={by} stroke={col} strokeWidth={sw} strokeLinecap="round" />;
    case "R": sym = g(<polyline points="0,0 7,-22 22,22 37,-22 52,22 67,-22 82,22 90,0" fill="none" stroke={col} strokeWidth={sw - 1} strokeLinejoin="round" />); break;
    case "C": sym = g(<><line x1={0} y1={0} x2={36} y2={0} stroke={col} strokeWidth={sw} /><line x1={54} y1={0} x2={90} y2={0} stroke={col} strokeWidth={sw} /><line x1={36} y1={-34} x2={36} y2={34} stroke={col} strokeWidth={sw + 2} /><line x1={54} y1={-34} x2={54} y2={34} stroke={col} strokeWidth={sw + 2} /></>); break;
    case "L": sym = g(<path d="M0,0 a11,14 0 0,1 22,0 a11,14 0 0,1 23,0 a11,14 0 0,1 22,0 a11,14 0 0,1 23,0" fill="none" stroke={col} strokeWidth={sw - 1} />); break;
    case "D": case "LED": case "Z": sym = g(<><line x1={0} y1={0} x2={25} y2={0} stroke={col} strokeWidth={sw} /><polygon points="25,-28 25,28 62,0" fill={e.t === "LED" && on ? K.red : "none"} stroke={col} strokeWidth={sw - 2} /><line x1={62} y1={-28} x2={62} y2={28} stroke={col} strokeWidth={sw} />{e.t === "Z" && <polyline points="52,-36 62,-28 62,28 72,36" fill="none" stroke={col} strokeWidth={sw - 2} />}<line x1={62} y1={0} x2={90} y2={0} stroke={col} strokeWidth={sw} /></>); break;
    case "V": case "AC": case "I": sym = g(<><circle cx={45} cy={0} r={40} fill={K.panel} stroke={col} strokeWidth={sw - 2} />{e.t === "V" && <><T x={22} y={0} s={36} c={col}>+</T><T x={68} y={0} s={36} c={col}>−</T></>}{e.t === "AC" && <path d="M18,0 q13,-26 27,0 t27,0" fill="none" stroke={col} strokeWidth={5} />}{e.t === "I" && <><line x1={20} y1={0} x2={68} y2={0} stroke={col} strokeWidth={5} /><polygon points="70,0 54,-12 54,12" fill={col} /></>}</>); break;
    case "SW": sym = g(<><circle cx={8} cy={0} r={8} fill={col} /><circle cx={82} cy={0} r={8} fill={col} /><line x1={8} y1={0} x2={e.closed ? 82 : 76} y2={e.closed ? 0 : -40} stroke={col} strokeWidth={sw} /></>); break;
    case "FUSE": sym = g(<><rect x={0} y={-20} width={90} height={40} rx={10} fill="none" stroke={col} strokeWidth={5} />{!e.blown ? <path d="M0,0 q22,-14 45,0 t45,0" fill="none" stroke={col} strokeWidth={5} /> : <><path d="M0,0 q12,-14 24,-6" fill="none" stroke={K.red} strokeWidth={7} /><path d="M66,6 q12,8 24,-6" fill="none" stroke={K.red} strokeWidth={7} /><polygon points="45,-34 38,-8 50,-12 42,16 58,-16 46,-12 54,-34" fill={K.red} /></>}</>); break;
    case "LAMP": sym = g(<><circle cx={45} cy={0} r={38} fill={on ? "rgba(217,108,0,0.35)" : K.panel} stroke={col} strokeWidth={5} /><line x1={18} y1={-27} x2={72} y2={27} stroke={col} strokeWidth={5} /><line x1={18} y1={27} x2={72} y2={-27} stroke={col} strokeWidth={5} /></>); break;
    case "M": sym = g(<><circle cx={45} cy={0} r={40} fill={K.panel} stroke={col} strokeWidth={5} /><T x={45} y={2} s={40} c={col}>M</T></>); break;
    case "GND": return <g stroke={col} strokeWidth={6}><line x1={ax} y1={ay} x2={ax} y2={ay + 22} /><line x1={ax - 34} y1={ay + 22} x2={ax + 34} y2={ay + 22} /><line x1={ax - 22} y1={ay + 36} x2={ax + 22} y2={ay + 36} /><line x1={ax - 10} y1={ay + 50} x2={ax + 10} y2={ay + 50} /></g>;
    case "N": return <g><circle cx={ax} cy={ay} r={11} fill={col} />{e.label && <T x={ax + (e.lx ?? 0)} y={ay + (e.ly ?? -40)} s={e.ls || 38} c={glow ? K.hi : K.cyan}>{e.label}</T>}</g>;
    case "TXT": return <T x={ax} y={ay} s={e.ls || 40} c={glow ? K.hi : (e.color || K.cyan)} w={700}>{e.label}</T>;
    case "OP": return <g transform={`translate(${ax},${ay})`}><polygon points="0,-90 0,90 160,0" fill={K.panel} stroke={col} strokeWidth={6} /><T x={22} y={-48} s={40} c={col}>−</T><T x={22} y={48} s={40} c={col}>+</T></g>;
    case "NPN": return <g transform={`translate(${ax},${ay})`} stroke={col} strokeWidth={6} fill="none"><circle cx={0} cy={0} r={62} /><line x1={-100} y1={0} x2={-22} y2={0} /><line x1={-22} y1={-38} x2={-22} y2={38} /><line x1={-22} y1={-16} x2={30} y2={-58} /><line x1={30} y1={-58} x2={30} y2={-100} /><line x1={-22} y1={16} x2={30} y2={58} /><line x1={30} y1={58} x2={30} y2={100} /><polygon points="30,58 8,54 18,38" fill={col} /></g>;
    case "NMOS": return <g transform={`translate(${ax},${ay})`} stroke={col} strokeWidth={6} fill="none"><line x1={-100} y1={0} x2={-30} y2={0} /><line x1={-30} y1={-40} x2={-30} y2={40} /><line x1={-14} y1={-46} x2={-14} y2={46} /><line x1={-14} y1={-34} x2={30} y2={-34} /><line x1={30} y1={-34} x2={30} y2={-100} /><line x1={-14} y1={34} x2={30} y2={34} /><line x1={30} y1={34} x2={30} y2={100} /></g>;
  }
  return <g>{sym}{lbl}</g>;
};
const along = (pts: number[][], d: number) => {
  const seg = pts.slice(1).map((p, i) => Math.hypot(p[0] - pts[i][0], p[1] - pts[i][1]));
  let k = 0; while (k < seg.length - 1 && d > seg[k]) { d -= seg[k]; k++; }
  const q = Math.min(1, d / (seg[k] || 1)); return [pts[k][0] + (pts[k + 1][0] - pts[k][0]) * q, pts[k][1] + (pts[k + 1][1] - pts[k][1]) * q];
};
const Circuit: React.FC<any> = ({ step, f, els = [], flow = [] }) => <g>
  {els.filter((e: any) => vis(step, e.at)).map((e: any, i: number) => <Elem key={i} e={{ ...e, closed: e.closed_at !== undefined ? step >= e.closed_at : e.closed, blown: e.blown_at !== undefined ? step >= e.blown_at : e.blown }} on={e.on_at !== undefined ? step >= e.on_at : !!e.on} glow={hl(step, e.hl)} />)}
  {flow.filter((fl: any) => vis(step, fl.at) && (fl.until === undefined || step < fl.until)).map((fl: any, j: number) => {
    const pts = fl.path.map(P); const seg = pts.slice(1).map((p: number[], i: number) => Math.hypot(p[0] - pts[i][0], p[1] - pts[i][1]));
    const len = seg.reduce((a: number, b: number) => a + b, 0); const n = Math.floor(len / 70); const off = (f * (fl.speed || 4)) % len;
    return <g key={j}>{Array.from({ length: n }, (_, i) => { const [x, y] = along(pts, (i * 70 + off) % len); return <circle key={i} cx={x} cy={y} r={10} fill={fl.color || K.gold} />; })}</g>;
  })}
</g>;

// ------------------------------------------------------------------ 2. logic gates
const GateShape: React.FC<{ t: string; x: number; y: number; out: number | null; s?: number }> = ({ t, x, y, out, s = 1 }) => {
  const col = out === null ? K.wire : out ? K.green : K.red; const bub = ["NOT", "NAND", "NOR", "XNOR"].includes(t);
  const base = t.replace(/^N(?=AND|OR)/, "").replace("XNOR", "XOR");
  let d = "";
  if (t === "NOT" || t === "BUF") d = "M0,-40 L0,40 L70,0 Z";
  else if (base === "AND") d = "M0,-45 L40,-45 A45,45 0 0,1 40,45 L0,45 Z";
  else d = "M0,-45 Q30,-45 85,0 Q30,45 0,45 Q20,0 0,-45 Z";
  const tip = t === "NOT" || t === "BUF" ? 70 : 85;
  return <g transform={`translate(${x},${y}) scale(${s})`}>
    {base === "XOR" && <path d="M-14,-45 Q6,0 -14,45" fill="none" stroke={col} strokeWidth={6} />}
    <path d={d} fill={K.panel} stroke={col} strokeWidth={6} />
    {bub && <circle cx={tip + 10} cy={0} r={10} fill={K.panel} stroke={col} strokeWidth={5} />}
  </g>;
};
const gateEval = (t: string, v: number[]) => {
  const a = v.reduce((p, q) => p & q, 1), o = v.reduce((p, q) => p | q, 0), x = v.reduce((p, q) => p ^ q, 0);
  return ({ BUF: v[0], NOT: 1 - v[0], AND: a, NAND: 1 - a, OR: o, NOR: 1 - o, XOR: x, XNOR: 1 - x } as any)[t];
};
const Chain: React.FC<any> = ({ step, f, gate = "NOT", n = 10, input = 1, run_at = 1 }) => {
  const per = Math.min(4, n), rows = Math.ceil(n / per); const gx = (W - 120) / per; const gy = Math.min(260, 640 / rows); const y0 = 200 + (640 - gy * (rows - 1)) / 2 - 120;
  const active = step >= run_at ? Math.floor(f / Math.max(3, 60 / n)) : -1;
  const vals: number[] = []; let v = input; for (let i = 0; i < n; i++) { v = gate === "NOT" ? 1 - v : v; vals.push(v); }
  return <g>
    <T x={60} y={70} s={44} c={input ? K.green : K.red} w={800}>IN = {input}</T>
    {Array.from({ length: n }, (_, i) => { const r = Math.floor(i / per), c = r % 2 ? per - 1 - (i % per) : i % per;
      const x = 90 + c * gx, y = y0 + r * gy; const lit = active >= i;
      return <g key={i}><g transform={r % 2 ? `translate(${2 * x + 80},0) scale(-1,1)` : ""}><line x1={x - 30} y1={y} x2={x} y2={y} stroke={K.wire} strokeWidth={5} /><GateShape t={gate} x={x} y={y} out={lit ? vals[i] : null} s={1.25} /><line x1={x + (gate === 'NOT' ? 112 : 88)} y1={y} x2={x + gx - 30} y2={y} stroke={lit ? (vals[i] ? K.green : K.red) : K.wire} strokeWidth={5} /></g>
        <T x={x + 45} y={y + 80} s={28} c={K.dim}>{i + 1}</T>
        {lit && <T x={x + 45} y={y - 80} s={44} c={vals[i] ? K.green : K.red} w={800}>{vals[i]}</T>}</g>; })}
    {active >= n - 1 && <T x={W / 2} y={H - 60} s={60} c={K.hi} w={800}>OUT = {vals[n - 1]}</T>}
  </g>;
};
const Logic: React.FC<any> = ({ step, inputs = [], gates = [], show_at = 1 }) => {
  // inputs: [{n:"A",v:1}], gates: [{id,t,ins:[..]}] in topological order; columns by depth
  const val: Record<string, number> = {}; const depth: Record<string, number> = {};
  inputs.forEach((i: any) => { val[i.n] = i.v; depth[i.n] = 0; });
  gates.forEach((g: any) => { val[g.id] = gateEval(g.t, g.ins.map((k: string) => val[k])); depth[g.id] = 1 + Math.max(...g.ins.map((k: string) => depth[k])); });
  const maxD = Math.max(1, ...gates.map((g: any) => depth[g.id])); const colX = (d: number) => 90 + d * ((W - 220) / maxD);
  const pos: Record<string, number[]> = {};
  inputs.forEach((i: any, k: number) => { pos[i.n] = [colX(0), 140 + k * (620 / Math.max(1, inputs.length - 1 || 1))]; });
  for (let d = 1; d <= maxD; d++) { const gs = gates.filter((g: any) => depth[g.id] === d);
    gs.forEach((g: any, k: number) => { const ys = g.ins.map((q: string) => pos[q][1]); pos[g.id] = [colX(d) - 60, gs.length === 1 ? ys.reduce((a: number, b: number) => a + b, 0) / ys.length : 160 + k * (600 / Math.max(1, gs.length - 1))]; }); }
  const lit = step >= show_at;
  return <g>
    {gates.map((g: any) => g.ins.map((q: string, j: number) => { const [x0, y0] = pos[q]; const [x1, y1] = pos[g.id]; const ty = y1 + (g.ins.length === 1 ? 0 : (j ? 25 : -25)); const out0 = q in depth && depth[q] > 0 ? x0 + 100 : x0 + 40;
      const c = lit ? (val[q] ? K.green : K.red) : K.wire; const mx = (out0 + x1) / 2;
      return <polyline key={g.id + j} points={`${out0},${y0} ${mx},${y0} ${mx},${ty} ${x1},${ty}`} fill="none" stroke={c} strokeWidth={6} />; }))}
    {inputs.map((i: any) => <g key={i.n}><T x={pos[i.n][0] - 20} y={pos[i.n][1]} s={44} a="end" w={800}>{i.n}</T><circle cx={pos[i.n][0] + 10} cy={pos[i.n][1]} r={12} fill={lit ? (i.v ? K.green : K.red) : K.wire} />{lit && <T x={pos[i.n][0] - 20} y={pos[i.n][1] + 46} s={32} a="end" c={i.v ? K.green : K.red}>{i.v}</T>}</g>)}
    {gates.map((g: any) => <g key={g.id}><GateShape t={g.t} x={pos[g.id][0]} y={pos[g.id][1]} out={lit ? val[g.id] : null} /><T x={pos[g.id][0] + 40} y={pos[g.id][1] + 72} s={26} c={K.dim}>{g.t}</T></g>)}
    {(() => { const last = gates[gates.length - 1]; if (!last) return null; const [x, y] = pos[last.id];
      return <g><line x1={x + 100} y1={y} x2={W - 70} y2={y} stroke={lit ? (val[last.id] ? K.green : K.red) : K.wire} strokeWidth={6} /><T x={W - 40} y={y - 50} s={44} w={800} c={K.hi}>{step >= show_at + 1 ? `Y=${val[last.id]}` : "Y=?"}</T></g>; })()}
  </g>;
};

// ------------------------------------------------------------------ 3. multiplexer
const Mux: React.FC<any> = ({ step, f, n = 2, labels, sel = 1, sel_at = 1, out = "Output" }) => {
  const bits = Math.round(Math.log2(n)); const top = 140, bot = 760, x0 = 380, x1 = 600;
  const ys = Array.from({ length: n }, (_, i) => top + 60 + i * ((bot - top - 120) / Math.max(1, n - 1)));
  const on = step >= sel_at; const oy = (top + bot) / 2;
  return <g>
    <polygon points={`${x0},${top} ${x1},${top + 110} ${x1},${bot - 110} ${x0},${bot}`} fill={K.panel} stroke={K.cyan} strokeWidth={7} />
    <T x={(x0 + x1) / 2} y={oy} s={46} w={800} c={K.cyan}>{n}:1</T><T x={(x0 + x1) / 2} y={oy + 52} s={30} c={K.dim}>MUX</T>
    {ys.map((y, i) => { const s = on && i === sel; return <g key={i}><line x1={150} y1={y} x2={x0} y2={y} stroke={s ? K.green : K.wire} strokeWidth={s ? 9 : 5} opacity={on && !s ? 0.35 : 1} />
      <T x={140} y={y} s={n > 4 ? 30 : 40} a="end" c={s ? K.green : K.text} w={700}>{(labels && labels[i]) || `I${i}`}</T>
      <T x={x0 + 26} y={y} s={26} c={K.dim} a="start">{i}</T>
      {s && <circle cx={150 + ((f * 6) % (x0 - 150))} cy={y} r={11} fill={K.gold} />}</g>; })}
    {on && <polyline points={`${x0 + 4},${ys[sel]} ${x1 - 4},${oy}`} fill="none" stroke={K.green} strokeWidth={8} strokeDasharray="14 10" />}
    <line x1={x1} y1={oy} x2={860} y2={oy} stroke={on ? K.green : K.wire} strokeWidth={8} /><T x={930} y={oy - 50} s={34} w={700} c={on ? K.green : K.text}>{out}</T>
    {on && <circle cx={x1 + ((f * 6) % 260)} cy={oy} r={11} fill={K.gold} />}
    {Array.from({ length: bits }, (_, b) => { const x = (x0 + x1) / 2 - (bits - 1) * 45 + b * 90; const bit = (sel >> (bits - 1 - b)) & 1;
      return <g key={b}><line x1={x} y1={bot - 40} x2={x} y2={bot + 70} stroke={on ? K.gold : K.wire} strokeWidth={6} /><T x={x} y={bot + 105} s={36} c={on ? K.gold : K.dim} w={800}>{on ? `S${bits - 1 - b}=${bit}` : `S${bits - 1 - b}`}</T></g>; })}
  </g>;
};

// ------------------------------------------------------------------ 4. block diagram (vertical, phone friendly)
const Blocks: React.FC<any> = ({ step, f, items = [], dir = "down" }) => {
  const n = items.length; const across = dir === "across"; const bh = Math.min(230, (H - 60 - (n - 1) * 50) / n);
  return <g>{items.map((b: any, i: number) => {
    const shown = vis(step, b.at ?? Math.min(i, 1)); if (!shown) return null; const glow = hl(step, b.hl);
    const x = across ? 30 + i * ((W - 60) / n) : 90, y = across ? H / 2 - 110 : 30 + i * (bh + 50); const w = across ? (W - 60) / n - 40 : W - 180, h = across ? 220 : bh;
    const col = b.color || K.cyan;
    return <g key={i}>
      <rect x={x} y={y} width={w} height={h} rx={26} fill={glow ? "rgba(217,108,0,0.10)" : K.panel} stroke={glow ? K.hi : col} strokeWidth={glow ? 8 : 5} />
      <T x={x + w / 2} y={y + h / 2 - (b.sub ? 22 : 0)} s={across ? 34 : Math.min(54, h * 0.3)} w={800} c={glow ? K.hi : K.text}>{b.label}</T>
      {b.sub && <T x={x + w / 2} y={y + h / 2 + 34} s={across ? 26 : 34} c={K.dim} w={500}>{b.sub}</T>}
      {i < n - 1 && vis(step, items[i + 1].at ?? Math.min(i + 1, 1)) && (across
        ? <g><line x1={x + w} y1={H / 2} x2={x + w + 40} y2={H / 2} stroke={K.gold} strokeWidth={6} /><polygon points={`${x + w + 40},${H / 2} ${x + w + 24},${H / 2 - 10} ${x + w + 24},${H / 2 + 10}`} fill={K.gold} /></g>
        : <g><line x1={W / 2} y1={y + h} x2={W / 2} y2={y + h + 50} stroke={K.gold} strokeWidth={6} /><polygon points={`${W / 2},${y + h + 50} ${W / 2 - 13},${y + h + 30} ${W / 2 + 13},${y + h + 30}`} fill={K.gold} />
            <circle cx={W / 2} cy={y + h + ((f * 2) % 50)} r={8} fill={K.hi} /></g>)}
    </g>; })}</g>;
};

// ------------------------------------------------------------------ 5. waveforms / plots
const fn = (c: any, x: number) => {
  const A = c.amp ?? 1, fr = c.freq ?? 1, ph = (c.phase ?? 0) * Math.PI / 180, off = c.offset ?? 0;
  const s = Math.sin(2 * Math.PI * fr * x + ph);
  switch (c.fn) {
    case "sin": return off + A * s;
    case "square": return off + A * (s >= 0 ? 1 : -1);
    case "pulse": return off + A * (((x * fr) % 1) < (c.duty ?? 0.5) ? 1 : 0);
    case "tri": { const p = ((x * fr + 0.25) % 1 + 1) % 1; return off + A * (p < 0.5 ? 4 * p - 1 : 3 - 4 * p); }
    case "saw": return off + A * (2 * (((x * fr) % 1 + 1) % 1) - 1);
    case "half": return off + A * Math.max(0, s);
    case "full": return off + A * Math.abs(s);
    case "clip": return off + Math.max(c.lo ?? -1e9, Math.min(c.hi ?? 1e9, A * s));
    case "charge": return off + A * (1 - Math.exp(-x / (c.tau ?? 1)));
    case "discharge": return off + A * Math.exp(-x / (c.tau ?? 1));
    case "damped": return off + A * (1 - Math.exp(-(c.zeta ?? 0.3) * (c.wn ?? 6) * x) * Math.cos((c.wn ?? 6) * Math.sqrt(Math.max(0, 1 - (c.zeta ?? 0.3) ** 2)) * x));
    case "lpf": return A / Math.sqrt(1 + (Math.pow(10, x) / (c.fc ?? 1)) ** (2 * (c.order ?? 1)));
    case "hpf": { const r = Math.pow(10, x) / (c.fc ?? 1); return A * r ** (c.order ?? 1) / Math.sqrt(1 + r ** (2 * (c.order ?? 1))); }
    case "bpf": { const r = Math.pow(10, x) / (c.f0 ?? 1), q = c.q ?? 2; return A / Math.sqrt(1 + q * q * (r - 1 / r) ** 2); }
    case "am": return A * (1 + (c.m ?? 0.5) * Math.sin(2 * Math.PI * (c.fm ?? 1) * x)) * Math.sin(2 * Math.PI * fr * x);
    case "fm": return A * Math.sin(2 * Math.PI * fr * x + (c.beta ?? 5) * Math.sin(2 * Math.PI * (c.fm ?? 1) * x));
    case "sinc": { const u = Math.PI * (x - (c.at ?? 0)) * fr; return A * (Math.abs(u) < 1e-6 ? 1 : Math.sin(u) / u); }
    case "line": return (c.m ?? 1) * x + (c.c ?? 0);
    case "exp": return A * Math.exp((c.k ?? 1) * x);
    case "pts": { const p = c.pts as number[][]; for (let i = 1; i < p.length; i++) if (x <= p[i][0]) { const q = (x - p[i - 1][0]) / ((p[i][0] - p[i - 1][0]) || 1); return p[i - 1][1] + q * (p[i][1] - p[i - 1][1]); } return p[p.length - 1][1]; }
  }
  return 0;
};
const Plot: React.FC<any> = ({ step, f, curves = [], x = [0, 1], y = [-1.2, 1.2], xl = "", yl = "", marks = [], hlines = [], logx = false, ticks = [] }) => {
  const L0 = 110, R0 = W - 40, T0 = 70, B0 = H - 110;
  const sx = (v: number) => L0 + (v - x[0]) / (x[1] - x[0]) * (R0 - L0), sy = (v: number) => B0 - (v - y[0]) / (y[1] - y[0]) * (B0 - T0);
  return <g>
    <rect x={L0} y={T0} width={R0 - L0} height={B0 - T0} fill="rgba(0,119,182,0.03)" stroke={K.line} strokeWidth={2} />
    {y[0] < 0 && y[1] > 0 && <line x1={L0} y1={sy(0)} x2={R0} y2={sy(0)} stroke={K.line} strokeWidth={3} />}
    <T x={(L0 + R0) / 2} y={H - 40} s={34} c={K.dim}>{xl}</T>
    <g transform={`translate(40,${(T0 + B0) / 2}) rotate(-90)`}><T x={0} y={0} s={34} c={K.dim}>{yl}</T></g>
    {ticks.map((t: any, i: number) => <T key={i} x={sx(t[0])} y={B0 + 34} s={28} c={K.dim}>{t[1]}</T>)}
    {hlines.filter((h: any) => vis(step, h.at)).map((h: any, i: number) => <g key={i}><line x1={L0} y1={sy(h.y)} x2={R0} y2={sy(h.y)} stroke={h.color || K.gold} strokeWidth={4} strokeDasharray="14 10" /><T x={R0 - 10} y={sy(h.y) - 28} a="end" s={32} c={h.color || K.gold}>{h.label}</T></g>)}
    {curves.filter((c: any) => vis(step, c.at)).map((c: any, i: number) => {
      const N = 400; const shown = c.at !== undefined && step === c.at ? prog(f, 0, 40) : 1; const pts: string[] = [];
      for (let k = 0; k <= N * shown; k++) { const xv = x[0] + (x[1] - x[0]) * k / N; const yv = Math.max(y[0], Math.min(y[1], fn(c, xv))); pts.push(`${sx(xv).toFixed(1)},${sy(yv).toFixed(1)}`); }
      return <g key={i}><polyline points={pts.join(" ")} fill="none" stroke={c.color || [K.cyan, K.gold, K.green, K.violet][i % 4]} strokeWidth={c.w || 7} strokeLinejoin="round" strokeDasharray={c.dash ? "16 12" : undefined} />
        {c.label && <T x={sx(c.lx ?? x[1] - (x[1] - x[0]) * 0.18)} y={sy(c.ly ?? fn(c, c.lx ?? x[1] - (x[1] - x[0]) * 0.18)) - 40} s={32} c={c.color || [K.cyan, K.gold, K.green, K.violet][i % 4]} w={700}>{c.label}</T>}</g>; })}
    {marks.filter((m: any) => vis(step, m.at)).map((m: any, i: number) => <g key={i}><line x1={sx(m.x)} y1={T0} x2={sx(m.x)} y2={B0} stroke={m.color || K.hi} strokeWidth={4} strokeDasharray="10 8" /><T x={sx(m.x)} y={T0 - 32} s={34} c={m.color || K.hi} w={800}>{m.label}</T>{m.y !== undefined && <circle cx={sx(m.x)} cy={sy(m.y)} r={14} fill={m.color || K.hi} />}</g>)}
  </g>;
};

// ------------------------------------------------------------------ 6. table (truth / state / comparison)
const Table: React.FC<any> = ({ step, head = [], rows = [], row_at = [], hl_row, hl_at }) => {
  const n = rows.length + 1; const rh = Math.min(110, (H - 40) / n); const cw = (W - 60) / head.length; const y0 = (H - rh * n) / 2;
  const s = Math.min(46, rh * 0.45, cw * (head.length > 4 ? 0.3 : 0.24));
  return <g>{[head, ...rows].map((r: any[], i: number) => { if (i > 0 && !vis(step, row_at[i - 1])) return null; const glow = i > 0 && hl_row === i - 1 && step >= (hl_at ?? 0);
    return <g key={i}><rect x={30} y={y0 + i * rh} width={W - 60} height={rh - 8} rx={14} fill={i === 0 ? "rgba(0,119,182,0.12)" : glow ? "rgba(217,108,0,0.14)" : K.panel} stroke={glow ? K.hi : K.line} strokeWidth={glow ? 5 : 2} />
      {r.map((c: any, j: number) => <T key={j} x={30 + cw * (j + 0.5)} y={y0 + i * rh + (rh - 8) / 2} s={Math.min(s, (cw - 16) / (0.62 * Math.max(1, String(c).length)))} c={i === 0 ? K.cyan : glow ? K.hi : K.text} f={i === 0 ? SANS : MONO} w={i === 0 ? 800 : 500}>{String(c)}</T>)}</g>; })}</g>;
};

// ------------------------------------------------------------------ 7. counter / flip-flops with clock
const Counter: React.FC<any> = ({ step, f, states = [], bits = 3, run_at = 1, label = "Q", skip = 0 }) => {
  // states: list of integers after each clock (states[0] = start)
  const per = 14; const k = step >= run_at ? Math.min(states.length - 1, Math.floor(f / per)) : 0; const cur = states[k] ?? 0;
  const bw = Math.min(200, (W - 120) / bits);
  return <g>
    {Array.from({ length: bits }, (_, b) => { const bit = (cur >> (bits - 1 - b)) & 1; const x = (W - bw * bits) / 2 + b * bw;
      return <g key={b}><rect x={x + 10} y={120} width={bw - 20} height={230} rx={20} fill={bit ? "rgba(10,155,85,0.14)" : K.panel} stroke={bit ? K.green : K.line} strokeWidth={6} />
        <T x={x + bw / 2} y={235} s={110} f={MONO} c={bit ? K.green : K.dim} w={700}>{bit}</T><T x={x + bw / 2} y={385} s={32} c={K.dim}>{label}{bits - 1 - b}</T></g>; })}
    <polyline points={Array.from({ length: states.length - 1 }, (_, i) => { const x0 = 80 + i * ((W - 160) / Math.max(1, states.length - 1)), w = (W - 160) / Math.max(1, states.length - 1);
      return `${x0},${640} ${x0 + w * 0.1},640 ${x0 + w * 0.1},540 ${x0 + w * 0.55},540 ${x0 + w * 0.55},640 ${x0 + w},640`; }).join(" ")} fill="none" stroke={K.cyan} strokeWidth={5} />
    <circle cx={80 + k * ((W - 160) / Math.max(1, states.length - 1))} cy={590} r={14} fill={K.gold} />
    <T x={80} y={500} s={30} c={K.dim} a="start">CLK</T>
    <T x={W / 2} y={740} s={52} w={800} c={K.hi}>after {k + (step >= run_at ? skip : 0)} clock{k + skip === 1 ? "" : "s"}: {cur.toString(2).padStart(bits, "0")}</T>
    <T x={W / 2} y={820} s={36} c={K.dim}>(decimal {cur})</T>
  </g>;
};

// ------------------------------------------------------------------ 8. C code with output
const Code: React.FC<any> = ({ step, lines = [], hl: hls = {}, out = "", out_at = 99 }) => {
  const maxLen = Math.max(10, ...lines.map((l: string) => l.length)); const s = Math.min(50, 1560 / maxLen); const lh = Math.min(s * 1.55, 600 / Math.max(1, lines.length));
  const cur = hls[String(step)];
  return <g>
    <rect x={20} y={20} width={W - 40} height={lines.length * lh + 60} rx={22} fill="#f3f7fb" stroke={K.line} strokeWidth={3} />
    {lines.map((l: string, i: number) => <g key={i}>{cur !== undefined && (Array.isArray(cur) ? cur.includes(i) : cur === i) && <rect x={30} y={50 + i * lh - lh / 2 + 4} width={W - 60} height={lh - 4} fill="rgba(217,108,0,0.14)" />}
      <text x={50} y={50 + i * lh + 4} fontSize={s} fill={K.text} fontFamily={MONO} dominantBaseline="middle" xmlSpace="preserve">{l}</text></g>)}
    {step >= out_at && <g><rect x={20} y={lines.length * lh + 110} width={W - 40} height={140} rx={20} fill="#0d1b2a" stroke={K.green} strokeWidth={4} /><T x={50} y={lines.length * lh + 150} a="start" s={28} c="#9fb6c9">OUTPUT</T>
      <text x={50} y={lines.length * lh + 205} fontSize={48} fill="#46f29a" fontFamily={MONO} dominantBaseline="middle" xmlSpace="preserve">{out}</text></g>}
  </g>;
};


// ------------------------------------------------------------------ 8b. C code on top, RAM (stack frame) below
const CMem: React.FC<any> = ({ step, f, lines = [], hl: hls = {}, out = "", out_at = 99, mem = {} }) => {
  const maxLen = Math.max(10, ...lines.map((l: string) => l.length)); const lh = Math.min(52, 400 / Math.max(1, lines.length)); const s = Math.min(42, 1540 / maxLen, lh * 0.8);
  const cur = hls[String(step)]; const cells: any[] = mem[String(Math.min(step, out_at))] || [];
  const n = cells.length; const per = n <= 4 ? Math.max(1, n) : n <= 8 ? 4 : 5; const cw = 940 / per; const rows = Math.ceil(n / per); const ch = Math.min(150, 300 / Math.max(1, rows));
  return <g>
    <rect x={20} y={0} width={W - 40} height={lines.length * lh + 30} rx={18} fill="#f3f7fb" stroke={K.line} strokeWidth={3} />
    {lines.map((l: string, i: number) => { const on = cur !== undefined && (Array.isArray(cur) ? cur.includes(i) : cur === i);
      return <g key={i}>{on && <rect x={28} y={15 + i * lh} width={W - 56} height={lh} rx={6} fill="rgba(217,108,0,0.18)" />}
        <text x={44} y={15 + i * lh + lh / 2 + 2} fontSize={s} fill={on ? K.hi : K.text} fontWeight={on ? 700 : 500} fontFamily={MONO} dominantBaseline="middle" xmlSpace="preserve">{l}</text></g>; })}
    {step >= out_at && <g><rect x={20} y={lines.length * lh + 42} width={W - 40} height={62} rx={14} fill="#0d1b2a" /><text x={44} y={lines.length * lh + 75} fontSize={36} fill="#46f29a" fontFamily={MONO} dominantBaseline="middle" xmlSpace="preserve">{"> " + out}</text></g>}
    <rect x={20} y={540} width={W - 40} height={350} rx={20} fill="#eef6ff" stroke={K.cyan} strokeWidth={4} />
    <rect x={40} y={522} width={420} height={40} rx={12} fill={K.cyan} /><T x={250} y={543} s={26} c="#fff" w={800}>RAM · stack frame of main()</T>
    {n === 0 && <T x={W / 2} y={715} s={34} c={K.dim}>empty: no variables yet</T>}
    {cells.map((c: any, k: number) => { const x = 30 + (k % per) * cw, y = 580 + Math.floor(k / per) * (ch + 8); const pop = c.ch ? 1 + 0.08 * Math.max(0, 1 - f / 12) : 1;
      const vs = Math.min(ch * 0.36, (cw - 30) / (0.62 * Math.max(2, String(c.v).length)));
      return <g key={k} transform={`translate(${x + cw / 2},${y + ch / 2}) scale(${pop}) translate(${-(x + cw / 2)},${-(y + ch / 2)})`}>
        <rect x={x + 8} y={y} width={cw - 16} height={ch} rx={14} fill="#fff" stroke={c.ch ? K.hi : K.cyan} strokeWidth={c.ch ? 7 : 4} />
        <T x={x + cw / 2} y={y + ch * 0.2} s={Math.min(28, ch * 0.2)} c={K.violet} w={800} f={MONO}>{c.n}</T>
        <T x={x + cw / 2} y={y + ch * 0.53} s={vs} c={c.ch ? K.hi : K.text} w={800} f={MONO}>{String(c.v)}</T>
        <T x={x + cw / 2} y={y + ch * 0.84} s={Math.min(22, ch * 0.16)} c={K.dim} f={MONO}>{c.a}</T></g>; })}
  </g>;
};

// ------------------------------------------------------------------ 9. equations step by step
const effLen = (t: string) => t.length + (t.match(/[⊕√∑∫]/g) || []).length * 1.6;
const wrapTxt = (t: string, max: number): string[] => { if (effLen(t) <= max) return [t]; const out: string[] = []; let cur = "";
  for (const w of t.split(" ")) { if (cur && effLen(cur + " " + w) > max) { out.push(cur); cur = w; } else cur = cur ? cur + " " + w : w; } if (cur) out.push(cur); return out; };
const Steps: React.FC<any> = ({ step, f, lines: raw = [] }) => {
  const lines: any[] = []; raw.forEach((l: any) => wrapTxt(String(l.t), l.box ? 30 : 34).forEach((t, k, arr) => lines.push({ ...l, t, box: l.box && arr.length === 1, s: undefined, _w: arr.length > 1 })));
  const shown = lines.filter((l: any) => vis(step, l.at)); const lh = Math.min(150, (H - 40) / Math.max(1, lines.length));
  return <g>{shown.map((l: any, i: number) => { const last = l.at === step;
    const avail = l.box ? 800 : 920;
    const s = Math.min(64, avail / (0.62 * effLen(l.t)));
    return <g key={i} opacity={last ? fade(f, 0, 10) : 1}><T x={W / 2} y={60 + i * lh + lh / 2} s={s} f={MONO} c={l.c ? (K as any)[l.c] || l.c : (l.box ? K.hi : K.text)} w={l.box ? 800 : 500}>{l.t}</T>
      {l.box && <rect x={60} y={60 + i * lh + 10} width={W - 120} height={lh - 20} rx={18} fill="none" stroke={K.hi} strokeWidth={5} />}</g>; })}</g>;
};

// ------------------------------------------------------------------ 10. QAM constellation / OFDM subcarriers
const Qam: React.FC<any> = ({ step, f, m = 16, pick = -1, pick_at = 1, mode = "qam", n = 8 }) => {
  if (mode === "ofdm") {
    const L0 = 80, R0 = W - 40, B0 = 760; const sp = (R0 - L0) / (n + 1);
    return <g><line x1={L0} y1={B0} x2={R0} y2={B0} stroke={K.line} strokeWidth={4} /><T x={W / 2} y={B0 + 70} s={34} c={K.dim}>frequency →</T>
      {Array.from({ length: n }, (_, k) => { const c = L0 + sp * (k + 1); const pts: string[] = []; const show = step >= (k < 1 ? 0 : 1);
        for (let i = -60; i <= 60; i++) { const u = i / 20; if (c + u * sp < L0 || c + u * sp > R0) continue; const v = Math.abs(u) < 1e-6 ? 1 : Math.sin(Math.PI * u) / (Math.PI * u); pts.push(`${c + u * sp},${B0 - 560 * v}`); }
        return show ? <polyline key={k} points={pts.join(" ")} fill="none" stroke={[K.cyan, K.gold, K.green, K.violet, K.red][k % 5]} strokeWidth={5} opacity={0.9} /> : null; })}
      {step >= 2 && Array.from({ length: n }, (_, k) => <line key={k} x1={L0 + sp * (k + 1)} y1={B0 - 600} x2={L0 + sp * (k + 1)} y2={B0} stroke={K.hi} strokeWidth={2} strokeDasharray="6 8" />)}
    </g>;
  }
  const side = Math.round(Math.sqrt(m)), bitsN = Math.round(Math.log2(m)); const cx = W / 2, cy = H / 2 - 20, span = 330; const g = (2 * span) / (side - 1 || 1);
  const gray = (v: number) => v ^ (v >> 1);
  return <g><line x1={cx - span - 60} y1={cy} x2={cx + span + 60} y2={cy} stroke={K.line} strokeWidth={4} /><line x1={cx} y1={cy - span - 60} x2={cx} y2={cy + span + 60} stroke={K.line} strokeWidth={4} />
    <T x={cx + span + 40} y={cy - 30} s={30} c={K.dim}>I</T><T x={cx + 30} y={cy - span - 50} s={30} c={K.dim}>Q</T>
    {Array.from({ length: m }, (_, k) => { const i = k % side, q = Math.floor(k / side); const x = cx - span + i * g, y = cy + span - q * g; const sel = step >= pick_at && k === pick;
      const pop = spring({ frame: f - k * (m > 64 ? 0.1 : 1.5), fps: 30, config: { damping: 14 } });
      const code = ((gray(q) << (bitsN / 2)) | gray(i)).toString(2).padStart(bitsN, "0");
      return <g key={k}><circle cx={x} cy={y} r={(sel ? Math.max(14, Math.min(26, g * 0.9)) : Math.min(m > 16 ? 11 : 17, g * 0.32)) * (step === 0 && m <= 256 ? pop : 1)} fill={sel ? K.hi : K.cyan} />{(m <= 16 || sel) && <T x={x} y={y + (m > 16 ? 34 : 40)} s={m > 16 ? 22 : 26} f={MONO} c={sel ? K.hi : K.dim}>{code}</T>}</g>; })}
    <T x={W / 2} y={H - 30} s={40} w={800} c={K.gold}>{m}-QAM = {bitsN} bits per symbol</T></g>;
};

// ------------------------------------------------------------------ 11. memory cells
const Mem: React.FC<any> = ({ step, f, cell = "dram" }) => {
  if (cell === "dram") {
    const leak = step >= 2 ? 1 - ((f % 90) / 90) * 0.7 : 1;
    return <g><Elem e={{ t: "W", a: [1, 1.5], b: [9, 1.5] }} on={false} glow={false} /><T x={880} y={110} s={30} c={K.dim}>word line</T>
      <Elem e={{ t: "W", a: [2, 1], b: [2, 8.2] }} on={false} glow={false} /><T x={200} y={860} s={30} c={K.dim}>bit line</T>
      <Elem e={{ t: "NMOS", a: [5, 3.5] }} on={false} glow={false} /><Elem e={{ t: "W", a: [4, 3.5], b: [4, 1.5] }} on={false} glow={false} />
      <Elem e={{ t: "W", a: [2, 2.5], b: [5.3, 2.5] }} on={false} glow={false} />
      <Elem e={{ t: "C", a: [5.3, 4.5], b: [5.3, 6.5] }} on={false} glow={step >= 1} /><Elem e={{ t: "GND", a: [5.3, 6.5] }} on={false} glow={false} />
      <rect x={640} y={470} width={70} height={160} fill="none" stroke={K.line} strokeWidth={3} /><rect x={640} y={470 + 160 * (1 - leak)} width={70} height={160 * leak} fill={K.cyan} opacity={0.7} />
      <T x={800} y={420} s={34} c={K.cyan} w={700}>charge = 1 bit</T>
      {step >= 2 && <T x={800} y={700} s={34} c={K.red} w={700}>leaks: refresh</T>}
      {step >= 2 && <T x={800} y={750} s={34} c={K.red} w={700}>every 64 ms</T>}
      <T x={W / 2} y={30} s={42} w={800} c={K.gold}>DRAM: 1 transistor + 1 capacitor</T></g>;
  }
  return <g><T x={W / 2} y={30} s={42} w={800} c={K.gold}>SRAM: 6 transistors, a latch</T>
    {[0, 1].map((k) => { const x = 330 + k * 340; const q = k === 0 ? 1 : 0; return <g key={k} transform={`translate(${x},450) ${k ? "scale(-1,1)" : ""}`}><GateShape t="NOT" x={-35} y={-90} out={q} /><GateShape t="NOT" x={35} y={90} out={1 - q} /></g>; })}
    <polyline points="405,360 600,360 600,540 670,540" fill="none" stroke={K.green} strokeWidth={6} /><polyline points="595,540 400,540" fill="none" stroke={K.red} strokeWidth={6} />
    <T x={260} y={300} s={40} c={K.green} w={800}>Q=1</T><T x={760} y={300} s={40} c={K.red} w={800}>Q̅=0</T>
    <rect x={120} y={640} width={150} height={90} rx={14} fill={K.panel} stroke={K.cyan} strokeWidth={4} /><T x={195} y={685} s={30} c={K.cyan}>access</T>
    <rect x={730} y={640} width={150} height={90} rx={14} fill={K.panel} stroke={K.cyan} strokeWidth={4} /><T x={805} y={685} s={30} c={K.cyan}>access</T>
    {step >= 1 && <T x={W / 2} y={820} s={40} c={K.green} w={700}>holds forever while powered: no refresh</T>}</g>;
};

// ------------------------------------------------------------------ 12. bars
const Bars: React.FC<any> = ({ step, f, items = [], unit = "", log = false }) => {
  const max = Math.max(...items.map((i: any) => log ? Math.log10(i.v) + 1 : i.v)); const bh = Math.min(120, (H - 80) / items.length - 30);
  return <g>{items.map((it: any, i: number) => { if (!vis(step, it.at)) return null; const v = log ? Math.log10(it.v) + 1 : it.v; const txt = String(it.txt ?? `${it.v} ${unit}`); const wmax = Math.max(60, W - 300 - txt.length * 19); const w = Math.min(wmax, (W - 380) * (v / max)) * prog(f, 0, 25);
    const y = 60 + i * (bh + 30); return <g key={i}><T x={250} y={y + bh / 2} a="end" s={36} w={700}>{it.label}</T>
      <rect x={270} y={y} width={Math.max(4, w)} height={bh} rx={12} fill={it.color || [K.cyan, K.gold, K.green, K.violet, K.red][i % 5]} />
      <T x={280 + w} y={y + bh / 2} a="start" s={32} c={K.text}>{it.txt ?? `${it.v} ${unit}`}</T></g>; })}</g>;
};

const VIS: Record<string, React.FC<any>> = { circuit: Circuit, chain: Chain, logic: Logic, mux: Mux, blocks: Blocks, plot: Plot, table: Table, counter: Counter, code: Code, cmem: CMem, steps: Steps, qam: Qam, mem: Mem, bars: Bars, scene: (p: any) => <Scene {...p} sub={(v: any, x: number, y: number, w: number, h: number, step: number, f: number) => { const C = VIS[v?.kind]; return C ? <svg x={x} y={y} width={w} height={h} viewBox={`0 0 ${W} ${H}`} style={{ overflow: "visible" }}><C {...v} step={step} f={f} /></svg> : null; }} /> };

// ------------------------------------------------------------------ layout
export const FPS = 30;
export const beatFrames = (b: any) => b.frames || Math.round((String(b.say || "").split(" ").length / 2.5 + 1) * FPS);
export const shortTotal = (ep: any) => (ep.beats || []).reduce((a: number, b: any) => a + beatFrames(b), 0) || 60;

const Visual: React.FC<{ v: any; step: number; f: number }> = ({ v, step, f }) => {
  const Comp = VIS[v?.kind]; if (!Comp) return null;
  return <svg viewBox={`0 0 ${W} ${H}`} width="100%" height="100%" style={{ overflow: "visible" }}><Comp {...v} step={step} f={f} /></svg>;
};

const Beat: React.FC<{ ep: any; b: any; i: number; d: number }> = ({ ep, b, i, d }) => {
  const f = useCurrentFrame(); const col = SUBJ[ep.subject] || K.cyan;
  const role = b.role || "explain"; const isHook = role === "hook", isAns = role === "answer", isCta = role === "cta";
  const panelY = isHook ? 820 : 300, panelH = isHook ? 700 : 900;
  const big = b.show || "";
  const thinkLeft = b.think ? Math.max(0, Math.ceil((d - f) / FPS)) : 0;
  return <AbsoluteFill>
    {/* visual panel */}
    {(!isCta || ep.visual) && <div style={{ position: "absolute", left: 40, top: panelY, width: 1000, height: panelH, borderRadius: 40, background: K.panel, border: `3px solid ${K.line}`, boxShadow: "0 10px 40px rgba(13,27,42,0.10)", padding: isHook ? 30 : 20, boxSizing: "border-box", opacity: isCta ? 0.12 : 1 }}>
      <div style={{ width: "100%", height: "100%" }}><Visual v={{ ...ep.visual, ...(b.visual || {}) }} step={b.step ?? i} f={f} /></div></div>}
    {/* hook: huge question at top */}
    {isHook && <div style={{ position: "absolute", left: 60, right: 60, top: 230, height: 560, display: "flex", alignItems: "center", justifyContent: "center", textAlign: "center" }}>
      <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: big.length > 70 ? 70 : 84, lineHeight: 1.15, color: K.text, opacity: fade(f, 0, 8), transform: `scale(${interpolate(f, [0, 14], [1.12, 1], { extrapolateRight: "clamp" })})` }}>{big}</div></div>}
    {/* explanation text under the panel */}
    {!isHook && !isCta && !b.think && big && <div style={{ position: "absolute", left: 60, right: 60, top: 1235, minHeight: 260, display: "flex", alignItems: "flex-start", justifyContent: "center", textAlign: "center" }}>
      <div style={{ fontFamily: isAns ? SANS : SANS, fontWeight: 800, fontSize: isAns ? (big.length > 40 ? 54 : big.length > 24 ? 66 : 84) : (big.length > 60 ? 54 : 64), lineHeight: 1.2, color: isAns ? K.green : K.text, opacity: fade(f, 2, 8), transform: `translateY(${rise(f, 2, 30)}px)`,
        ...(isAns ? { background: "rgba(10,155,85,0.10)", border: `5px solid ${K.green}`, borderRadius: 30, padding: "20px 40px" } : {}) }}>{isAns && <div style={{ fontSize: 36, letterSpacing: 6, color: K.green, marginBottom: 8 }}>ANSWER</div>}{big}</div></div>}
    {b.think && <div style={{ position: "absolute", top: 1235, width: "100%", textAlign: "center", fontFamily: SANS, fontWeight: 800 }}>
      <div style={{ fontSize: 60, color: K.text }}>{big}</div><div style={{ fontSize: 46, color: K.gold, marginTop: 14 }}>Pause and think!</div><div style={{ fontSize: 130, color: K.hi, marginTop: 0 }}>{thinkLeft || ""}</div></div>}
    {isCta && <div style={{ position: "absolute", left: 60, right: 60, top: 520, textAlign: "center", fontFamily: SANS }}>
      <div style={{ fontSize: 96, fontWeight: 800, color: K.hi, transform: `scale(${1 + 0.04 * Math.sin(f / 5)})` }}>Comment your answer!</div>
      <div style={{ fontSize: 50, fontWeight: 600, color: K.text, marginTop: 40, lineHeight: 1.3 }}>{big}</div>
      <svg width="200" height="200" viewBox="0 0 100 100" style={{ marginTop: 60, transform: `translateY(${10 * Math.sin(f / 4)}px)` }}><path d="M50 10 V80 M20 55 L50 85 L80 55" stroke={K.hi} strokeWidth={10} fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg></div>}
  </AbsoluteFill>;
};

export const EceShort: React.FC<{ ep: any }> = ({ ep }) => {
  const f = useCurrentFrame(); const { durationInFrames } = useVideoConfig(); const col = SUBJ[ep.subject] || K.cyan;
  let at = 0;
  return <AbsoluteFill style={{ background: `linear-gradient(${K.grid} 2px, transparent 2px) 0 0 / 60px 60px, linear-gradient(90deg, ${K.grid} 2px, transparent 2px) 0 0 / 60px 60px, linear-gradient(180deg, ${K.bg} 0%, ${K.bg1} 100%)`, color: K.text }}>
    {/* header: subject + level */}
    <div style={{ position: "absolute", top: 110, left: 60, right: 60, display: "flex", justifyContent: "space-between", alignItems: "center", fontFamily: SANS, fontWeight: 800 }}>
      <div style={{ fontSize: 40, color: "#ffffff", background: col, padding: "10px 26px", borderRadius: 18, letterSpacing: 2 }}>{(ep.subject_name || ep.subject || "ECE").toUpperCase()}</div>
      {ep.level ? <div style={{ fontSize: 36, color: col, border: `3px solid ${col}`, padding: "8px 22px", borderRadius: 18 }}>{ep.level}</div> : null}
    </div>
    <div style={{ position: "absolute", top: 200, left: 60, right: 60, fontFamily: SANS, fontWeight: 700, fontSize: 44, color: K.dim, whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }}>{ep.topic}</div>
    {(ep.beats || []).map((b: any, i: number) => { const d = beatFrames(b); const from = at; at += d;
      return <Sequence key={i} from={from} durationInFrames={d}><Beat ep={ep} b={b} i={i} d={d} />{b.audio && <Audio src={staticFile(`audio/${b.audio}`)} />}</Sequence>; })}
    {/* progress bar */}
    <div style={{ position: "absolute", left: 60, right: 60, top: 1560, height: 10, borderRadius: 5, background: K.line }}><div style={{ width: `${100 * f / durationInFrames}%`, height: "100%", borderRadius: 5, background: col }} /></div>
    <div style={{ position: "absolute", top: 1590, width: "100%", textAlign: "center", fontFamily: SANS, fontWeight: 700, fontSize: 34, color: K.dim, letterSpacing: 6 }}>{ep.tag || "GETYR ECE"}</div>
  </AbsoluteFill>;
};
