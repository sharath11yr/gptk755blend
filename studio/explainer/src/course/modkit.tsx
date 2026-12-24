// Lesson 153: modulation. Antennas that would be taller than every mountain, a hand that turns and draws a wave, and points on a map.
import React from "react";
import { BIN, Ball, Box, Cam, DEC, HEX, Lbl, OCT, RED, mix, pop } from "./engine";
import { P, at, cam, cue, range } from "./helpers";
import { Lines, sm } from "./signed";
import { Bar } from "./pulses";
import { Cyl } from "./system";
import { Rows } from "./floors";
import { Ribbon } from "./bandkit";
const cl = (x: number) => Math.max(0, Math.min(1, x)), SOFT = "#9fb0c4", OFF = "#4d5f73";
const CC: Record<string, string> = { dec: DEC, bin: BIN, oct: OCT, hex: HEX, red: RED, soft: SOFT, white: "#ffffff" };
const rnd = (k: number) => { const x = Math.sin(k * 91.7 + 47.3) * 43758.5453; return x - Math.floor(x); };

// steps = [the mountain, the antenna for a voice, the phone with its small one]
const AntennaTall: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), o = (s.steps as string[]).map((z) => sm(p(z, 34))), y0 = -0.9, H = 5.0, mt = (8.85 / 25) * H;
  return <><group scale={sh}><Box size={[15, 0.1, 1.2]} pos={[0, y0, -0.2]} color="#33414f" r={0.03} />
    {o[0] > 0 && <group position={[-4.2, y0, -0.3]} scale={[1, o[0], 1]}><Cyl pos={[0, mt / 2, 0]} r={2.3} r2={0.06} h={mt} c="#56646a" /><Cyl pos={[-1.5, mt * 0.27, -0.3]} r={1.5} r2={0.05} h={mt * 0.54} c="#4a575d" /><Cyl pos={[1.5, mt * 0.32, -0.3]} r={1.5} r2={0.05} h={mt * 0.64} c="#4d5b61" /><Cyl pos={[0, mt * 0.835, 0]} r={0.8} r2={0.07} h={mt * 0.34} c="#eef4f9" /></group>}
    {o[0] > 0.5 && <><Lbl t="Mount Everest" pos={[-4.2, y0 + mt + 0.75, 0.2]} h={0.42} color="#ffffff" o={o[0]} /><Lbl t="8.8 km" pos={[-4.2, y0 + mt + 0.32, 0.2]} h={0.38} color={SOFT} o={o[0]} /></>}
    {o[1] > 0 && <><Box size={[0.16, H * o[1], 0.16]} pos={[0.6, y0 + (H * o[1]) / 2, 0]} color={RED} r={0.03} glow={0.5} />{range(9).map((k) => (k / 9 < o[1] ? <group key={k}><Bar x={0.6} y={y0 + 0.3 + (k * H) / 9} w={0.62 - k * 0.05} h={0.05} c="#c8d3dd" z={0.02} /></group> : null))}<Lbl t="your voice, as it is" pos={[3.1, y0 + H * o[1] - 0.25, 0.2]} h={0.42} color={RED} o={o[1]} /><Lbl t="25 km" pos={[3.1, y0 + H * o[1] - 0.9, 0.2]} h={0.7} color="#ffffff" o={o[1]} />{range(3).map((k) => { const u = (f / 50 + k / 3) % 1; return <Bar key={k} x={0.6} y={y0 + H * o[1] + 0.1 + u * 0.5} w={0.3 + u * 1.5} h={0.04} c={RED} />; })}</>}
    {o[2] > 0 && <group position={[5.6, y0 + 1.25, 0.2]} scale={o[2]}><Box size={[1.3, 2.3, 0.22]} pos={[0, 0, 0]} color="#1a222b" r={0.14} /><Box size={[1.12, 1.95, 0.05]} pos={[0, 0, 0.12]} color="#22496e" r={0.08} /><Bar x={0} y={0.72} w={0.5} h={0.07} c={BIN} glow={1.2} z={0.17} /><Lbl t="3 cm" pos={[0, 0.2, 0.18]} h={0.5} color={BIN} /><Lbl t="2.4 GHz" pos={[0, -0.5, 0.18]} h={0.3} color="#cfe3f5" /></group>}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// a hand turns, and the height of its tip draws a wave. its = [{ at, deg, t, c }] , vs = periods
const PhaseClock: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), I = s.its as { at: string; deg: number; t: string; c: string }[], N = I.length, dy = 5.6 / N, R = Math.min(1.15, dy * 0.42), per = (s.per as number) || 2;
  return <><group scale={sh}>{I.map((z, k) => { const c0 = cue(T, z.at), o = p(z.at, 16), u = cl((f - c0 - 20) / 120), y = 4.35 - (k + 0.5) * dy, a = ((z.deg / 360) + u * per) * Math.PI * 2, x0 = -4.6, xw = -2.2, W = 9.4; return o <= 0 ? null : <group key={k}>{range(40).map((j) => { const q = (j / 40) * Math.PI * 2; return <Ball key={j} pos={[x0 + Math.cos(q) * R, y + Math.sin(q) * R, 0]} r={0.03} color="#7c8b9b" />; })}{range(12).map((j) => <Ball key={`h${j}`} pos={[x0 + Math.cos(a) * R * ((j + 1) / 12), y + Math.sin(a) * R * ((j + 1) / 12), 0.1]} r={0.055} color={CC[z.c]} glow={0.8} />)}<Ball pos={[x0 + Math.cos(a) * R, y + Math.sin(a) * R, 0.12]} r={0.13} color="#ffffff" glow={0.8} /><Ball pos={[x0 + Math.cos((z.deg / 180) * Math.PI) * R, y + Math.sin((z.deg / 180) * Math.PI) * R, 0.05]} r={0.1} color={CC[z.c]} glow={1} /><Lbl t={z.t} pos={[-6.8, y, 0]} h={0.5} color={CC[z.c]} o={o} /><Bar x={xw + W / 2} y={y} w={W} h={0.02} c="#5a6b7d" z={-0.2} /><Ribbon fx={`sin:${per}:1:${z.deg / 360}`} x={xw} y={y} w={W} a={R} c={CC[z.c]} u={Math.max(0.004, u)} /><Ball pos={[xw + W * u, y + Math.sin(a) * R, 0.12]} r={0.11} color="#ffffff" glow={0.8} /></group>; })}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// a map of points: angle = start, distance = height. its = [{ at, n (points in a row; 1 = BPSK, 2, 4, 8, 16), t, sub }], cloud = [cue, size], pick = [[cue, col, row]]
const G = (n: number) => { const b = Math.log2(n); return range(n).map((k) => (k ^ (k >> 1)).toString(2).padStart(b, "0")); };
const Constel: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), I = s.its as { at: string; n: number; t: string; sub?: string }[], i = I.reduce((q, z, k) => (f >= cue(T, z.at) ? k : q), 0), z = I[i], o = sm(p(z.at, 20)), R = 2.45, n = z.n, X0 = -3.2, Y0 = 1.55, g = G(Math.max(2, n)), pos = (c: number, r: number): [number, number] => (n === 1 ? [c ? R * 0.75 : -R * 0.75, 0] : [(((c + 0.5) / n) * 2 - 1) * R, (1 - ((r + 0.5) / n) * 2) * R]), cld = s.cloud as { at: string; q: number } | undefined, cu = cld ? cl((f - cue(T, cld.at)) / 60) : 0, pk = ((s.pick || []) as { at: string; x: number; y: number }[]).filter((q) => f >= cue(T, q.at) && cue(T, q.at) >= cue(T, z.at)).pop(), pts: [number, number, string][] = n === 1 ? [[...pos(0, 0), "0"], [...pos(1, 0), "1"]] : range(n * n).map((k) => { const c = k % n, r = Math.floor(k / n); return [...pos(c, r), n === 2 ? `${c}${r ? 0 : 1}` : n === 4 ? g[c] + g[3 - r] : ""] as [number, number, string]; });
  const pp = pk ? (n === 1 ? pos(pk.x, 0) : pos(pk.x, pk.y)) : null, mxl = Math.max(...pts.map((q) => Math.hypot(q[0], q[1]))), len = pp ? Math.hypot(pp[0], pp[1]) / mxl : 0, ang = pp ? Math.atan2(pp[1], pp[0]) / (Math.PI * 2) : 0;
  return <><group scale={sh}><group position={[X0, Y0, 0]}><Box size={[2 * R + 0.5, 2 * R + 0.5, 0.15]} pos={[0, 0, -0.4]} color="#0d151d" r={0.08} /><Bar x={0} y={0} w={2 * R + 0.3} h={0.03} c="#5a6b7d" z={-0.25} /><Bar x={0} y={0} w={0.03} h={2 * R + 0.3} c="#5a6b7d" z={-0.25} />{pts.map(([x, y, t], k) => <group key={`${i}-${k}`} position={[x, y, 0]} scale={cl(o * 1.4 - (k / pts.length) * 0.4) || 0.001}><Ball pos={[0, 0, 0]} r={n > 8 ? 0.055 : n > 4 ? 0.09 : 0.17} color={BIN} glow={0.8} />{t && <Lbl t={t} pos={[0, n > 2 ? -0.38 : -0.48, 0.1]} h={n > 2 ? 0.36 : 0.5} color="#ffffff" />}</group>)}
      {cld && cu > 0 && range(260).map((k) => { if (k / 260 > cu) return null; const q = pts[k % pts.length], a = rnd(k) * 6.283, d = Math.sqrt(-2 * Math.log(Math.max(1e-4, rnd(k + 999)))) * cld.q; return <Ball key={k} pos={[q[0] + Math.cos(a) * d, q[1] + Math.sin(a) * d, 0.1]} r={0.035} color={RED} glow={0.9} />; })}
      {pp && <><Ball pos={[pp[0], pp[1], 0.05]} r={0.28} color={DEC} glow={1} />{range(16).map((j) => <Ball key={j} pos={[(pp[0] * j) / 16, (pp[1] * j) / 16, 0.02]} r={0.045} color={DEC} glow={0.7} />)}</>}</group>
    <Lbl t={z.t} pos={[4.0, 3.75, 0]} h={0.62} color={BIN} o={o} />{z.sub && <Lbl t={z.sub} pos={[4.0, 2.95, 0]} h={0.46} color="#ffffff" o={o} />}
    {pp && <><Lbl t={`height ${Math.round(len * 100)} %`} pos={[2.5, 1.95, 0]} h={0.42} color={DEC} /><Lbl t={`start ${Math.round(((ang * 360) + 360) % 360)}°`} pos={[5.6, 1.95, 0]} h={0.42} color={HEX} /><Bar x={4.0} y={0.2} w={6.4} h={0.02} c="#5a6b7d" z={-0.1} /><Ribbon key={`${pk!.x}-${pk!.y}`} fx={`sin:3:${len.toFixed(3)}:${ang.toFixed(4)}`} x={0.8} y={0.2} w={6.4} a={1.15} c={DEC} u={cl((f - cue(T, pk!.at)) / 30)} /></>}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// a card without a battery and the machine that feeds it. steps = [the field, the card wakes up, it answers]
const TapCard: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), q = (s.steps as string[]).map((z) => cue(T, z)), o = (s.steps as string[]).map((z) => sm(p(z, 26))), ans = f >= q[2] && Math.floor(f / 6) % 2 === 0;
  const Coil = ({ c, w, h, g }: { c: string; w: number; h: number; g: number }) => <>{range(3).map((k) => { const a = w - k * 0.22, b = h - k * 0.22; return <group key={k}>{[[0, b / 2, a, 0.05], [0, -b / 2, a, 0.05], [a / 2, 0, 0.05, b], [-a / 2, 0, 0.05, b]].map(([x, y, ww, hh], j) => <Bar key={j} x={x} y={y} w={ww} h={hh} c={c} glow={g} z={0.12} />)}</group>; })}</>;
  return <><group scale={sh}><group position={[-5.0, 2.6, 0]}><Box size={[3.2, 2.7, 0.5]} pos={[0, 0, -0.25]} color="#26313c" r={0.15} /><Coil c={DEC} w={2.5} h={1.9} g={f >= q[0] ? 0.6 + 0.4 * Math.sin(f / 2) : 0} /><Lbl t="reader" pos={[0, 0, 0.2]} h={0.42} color="#ffffff" /></group>
    {f >= q[0] && range(4).map((k) => { const u = (f / 40 + k / 4) % 1; return <Lbl key={k} t=")" pos={[-3.1 + u * 2.4, 2.6, 0]} h={1.6 + u} color={ans ? RED : DEC} o={0.9 - u * 0.6} />; })}
    <group position={[1.2, 2.6, 0]}><Box size={[3.4, 2.2, 0.12]} pos={[0, 0, 0]} color="#2f6fb0" r={0.14} /><Coil c="#e6b15c" w={3.0} h={1.8} g={o[1] * 0.6} /><Box size={[0.5, 0.45, 0.1]} pos={[0, -0.1, 0.1]} color="#10161d" r={0.04} glow={0} /><Lbl t="no battery" pos={[0, 0.42, 0.2]} h={0.32} color="#ffffff" />{o[2] > 0 && <><Bar x={0.62} y={-0.1} w={0.7} h={0.07} c={ans ? RED : OFF} z={0.2} glow={ans ? 1 : 0} /></>}</group>
    {o[1] > 0 && <Lbl t={o[2] > 0.3 ? (ans ? "switch closed" : "switch open") : "the chip wakes up"} pos={[5.2, 2.6, 0]} h={0.42} color={o[2] > 0.3 ? (ans ? RED : SOFT) : BIN} o={o[1]} />}
    <Lbl t="field" pos={[-6.7, -0.2, 0]} h={0.42} color={DEC} /><Bar x={0.7} y={-0.2} w={12.6} h={0.02} c="#5a6b7d" z={-0.2} /><Ribbon fx={f >= q[2] ? "am:70:9:0.14:1" : "sin:70:0.88"} x={-5.6} y={-0.2} w={12.6} a={0.85} c={DEC} u={f < q[2] ? cl((f - q[0]) / 60) : 1} n={1800} th={0.03} /><Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};
const K = cam(15.8, 1.6, 1.4);
export const MDK: Record<string, [React.FC<P>, Cam[]]> = { antennatall: [AntennaTall, K], phaseclock: [PhaseClock, K], constel: [Constel, K], tapcard: [TapCard, K] };
