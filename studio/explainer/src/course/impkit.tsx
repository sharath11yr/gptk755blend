// Lesson 152: what a cable does to a signal. The Atlantic cable of 1858, a chain of decibels, a twisted pair, and a telephone that buzzes in a loudspeaker.
import React from "react";
import { BIN, Ball, Box, Cam, DEC, HEX, Lbl, OCT, RED, mix, pop } from "./engine";
import { P, at, cam, cue, range } from "./helpers";
import { Lines, sm } from "./signed";
import { Bar } from "./pulses";
import { Rows } from "./floors";
import { Ribbon } from "./bandkit";
const cl = (x: number) => Math.max(0, Math.min(1, x)), SOFT = "#9fb0c4", OFF = "#4d5f73";
const CC: Record<string, string> = { dec: DEC, bin: BIN, oct: OCT, hex: HEX, red: RED, soft: SOFT, white: "#ffffff" };

// two coasts, the sea, one wire. steps = [the cable, sharp pulses go in, a smeared wave comes out, the clock]
const SeaCable: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), o = (s.steps as string[]).map((z) => sm(p(z, 30))), q = (s.steps as string[]).map((z) => cue(T, z)), dep = (u: number) => 0.55 - 1.75 * Math.sin(Math.PI * cl(u)) ** 0.7, n = 60, hrs = Math.round(16 * cl((f - q[3]) / 110)), run = ((f - q[1]) % 200) / 200;
  return <><group scale={sh}><Box size={[2.6, 2.6, 1.2]} pos={[-6.7, -0.1, -0.4]} color="#3f5a34" r={0.12} /><Box size={[2.6, 2.6, 1.2]} pos={[6.7, -0.1, -0.4]} color="#3f5a34" r={0.12} /><Lbl t="America" pos={[-6.7, 0.5, 0.4]} h={0.42} color="#ffffff" /><Lbl t="Ireland" pos={[6.7, 0.5, 0.4]} h={0.42} color="#ffffff" />
    <Box size={[10.8, 2.3, 0.3]} pos={[0, -0.25, -0.75]} color="#123a5c" r={0.05} />{range(18).map((k) => <Bar key={k} x={-5.1 + k * 0.6} y={0.9 + 0.06 * Math.sin(f / 14 + k)} w={0.46} h={0.06} c="#7fc4f0" z={-0.5} />)}
    {o[0] > 0 && range(n).map((k) => { const u = (k + 0.5) / n; return u > o[0] ? null : <Ball key={k} pos={[mix(5.5, -5.5, u), dep(u), 0]} r={0.1} color="#c98a4b" glow={0.15} />; })}{o[0] > 0.6 && <Lbl t="3,200 km" pos={[0, -0.05, 0.2]} h={0.42} color="#c9dcef" />}
    {f >= q[1] && <Ball pos={[mix(5.5, -5.5, run), dep(run), 0.15]} r={0.2} color={DEC} glow={1.4} />}
    {o[1] > 0 && <><Lbl t="sent" pos={[5.0, 4.35, 0]} h={0.4} color={DEC} /><Ribbon fx="uni:1010011010:1" x={2.6} y={2.3} w={4.8} a={1.4} c={DEC} u={o[1]} /></>}
    {o[2] > 0 && <><Lbl t="arrives" pos={[-5.0, 4.35, 0]} h={0.4} color={RED} /><Ribbon fx="soft:1010011010:0.36:1.3" x={-7.4} y={2.3} w={4.8} a={1.4} c={RED} u={o[2]} /></>}
    {o[3] > 0 && <group position={[0, 2.9, 0]} scale={o[3]}><Box size={[3.6, 1.9, 0.25]} pos={[0, 0, -0.1]} color="#1c2733" r={0.12} /><Lbl t={`${hrs} hours`} pos={[0, 0.38, 0.1]} h={0.62} color="#ffffff" mono /><Lbl t="for 98 words" pos={[0, -0.45, 0.1]} h={0.42} color={SOFT} /></group>}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// power goes through a chain. p0 = first power, its = [{ at, t, db, pw, k (cable | amp) }], mx = tallest power, fin = [cue, text]
const DbChain: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), I = s.its as { at: string; t: string; db: number; pw: number; k: string; w: string }[], mx = s.mx as number, N = I.length, D = 13.4 / (N + 0.6), X = (k: number) => -6.4 + k * D, y0 = -0.35, hh = (v: number) => 0.06 + (v / mx) * 3.3, fn = s.fin as { at: string; t: string } | undefined, sg = (v: number) => (v < 0 ? `−${-v}` : `+${v}`);
  let sum = 0;
  return <><group scale={sh}><Box size={[14.6, 0.08, 0.5]} pos={[0, y0, 0]} color="#8fa2b6" r={0.02} /><Box size={[0.9, hh(s.p0 as number), 0.6]} pos={[X(0), y0 + hh(s.p0 as number) / 2, 0]} color={DEC} r={0.06} glow={0.4} /><Lbl t={s.w0 as string} pos={[X(0), y0 + hh(s.p0 as number) + 0.35, 0.2]} h={0.44} color={DEC} /><Lbl t="dB so far: 0" pos={[X(0), y0 - 0.6, 0.2]} h={0.32} color={SOFT} />
    {I.map((z, k) => { const c0 = cue(T, z.at), o = sm(p(z.at, 24)), up = z.db > 0, x = X(k) + D / 2, prev = k ? I[k - 1].pw : (s.p0 as number); sum += z.db; const tot = sum, h = mix(hh(prev), hh(z.pw), sm(cl((f - c0 - 14) / 26))); return o <= 0 ? null : <group key={k}><group position={[x, 1.1, 0]} scale={o}>{z.k === "amp" ? <><Bar x={-0.42} y={0} w={0.1} h={1.3} c={BIN} />{range(12).map((j) => <Bar key={j} x={-0.36 + j * 0.075} y={0} w={0.08} h={1.24 * (1 - j / 12)} c="#1f5a44" glow={0.2} z={-0.02} />)}</> : <><Box size={[1.25, 0.4, 0.4]} pos={[0, 0, 0]} color="#31404f" r={0.18} />{[-0.35, 0, 0.35].map((j) => <Bar key={j} x={j} y={0} w={0.05} h={0.42} c={RED} z={0.22} />)}</>}<Lbl t={z.t} pos={[0, 0.95, 0.1]} h={0.36} color="#ffffff" /><Lbl t={`${sg(z.db)} dB`} pos={[0, -0.92, 0.1]} h={0.46} color={up ? BIN : RED} /></group><Box size={[0.9, h, 0.6]} pos={[X(k + 1), y0 + h / 2, 0]} color={up ? BIN : RED} r={Math.min(0.06, h / 3)} glow={0.4} /><Lbl t={z.w} pos={[X(k + 1), y0 + h + 0.35, 0.2]} h={0.44} color={up ? BIN : RED} o={o} /><Lbl t={`${tot < 0 ? "−" : tot > 0 ? "+" : ""}${Math.abs(tot)}`} pos={[X(k + 1), y0 - 0.6, 0.2]} h={0.44} color="#ffffff" o={o} /></group>; })}
    {fn && p(fn.at, 16) > 0 && <Lbl t={fn.t} pos={[0, 4.35, 0.2]} h={0.56} color="#ffffff" o={p(fn.at, 16)} />}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// a disturber above two wires: first straight, then twisted. steps = [straight, noise in both, twisted, sums to zero]
const TwistPair: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), q = (s.steps as string[]).map((z) => cue(T, z)), o = (s.steps as string[]).map((z) => sm(p(z, 26))), tw = sm(cl((f - q[2]) / 50)), n = 110, nT = 4, W = 9.6, X0 = -5.8, off = (u: number) => mix(1, Math.cos(u * nT * 2 * Math.PI), tw), y0 = 0.6;
  return <><group scale={sh}><Bar x={X0 + W / 2} y={3.6} w={W} h={0.22} c={RED} glow={0.5 + 0.4 * Math.sin(f / 5)} /><Lbl t="the neighbor: loud" pos={[X0 + W / 2, 4.15, 0]} h={0.42} color={RED} />
    {f >= q[1] && range(8).map((k) => { const u = ((f / 45 + k * 0.37) % 1), x = X0 + ((k + 0.5) * W) / 8, up = off((k + 0.5) / 8) > 0; return <Ball key={k} pos={[x, mix(3.4, y0 + 0.65, u), 0.1]} r={0.09} color={RED} glow={1 - u} />; void up; })}
    {range(n).map((k) => { const u = (k + 0.5) / n, x = X0 + u * W, a = off(u) * 0.55, z = Math.sin(u * nT * 2 * Math.PI) * 0.3 * tw; return <group key={k}><Ball pos={[x, y0 + a, z]} r={0.1} color={DEC} glow={0.3} /><Ball pos={[x, y0 - a, -z]} r={0.1} color="#dfe7ee" glow={0.2} /></group>; })}
    {[["wire 1", DEC, 1], ["wire 2", "#dfe7ee", -1]].map(([t, c, g]) => <Lbl key={t as string} t={t as string} pos={[-6.9, y0 + 0.55 * (g as number), 0]} h={0.36} color={c as string} />)}
    {o[1] > 0 && <group position={[6.0, y0, 0]} scale={o[1]}><Box size={[2.7, 3.2, 0.2]} pos={[0, 0.15, -0.3]} color="#16202b" r={0.1} /><Lbl t="noise caught" pos={[0, 1.4, 0]} h={0.36} color={SOFT} /><Lbl t={`+${Math.round(mix(9, 5, tw))}`} pos={[-0.55, 0.65, 0]} h={0.56} color={DEC} /><Lbl t={`+${Math.round(mix(1, 5, tw))}`} pos={[0.55, 0.65, 0]} h={0.56} color="#dfe7ee" /><Lbl t="difference" pos={[0, -0.15, 0]} h={0.36} color={SOFT} /><Lbl t={`${Math.round(mix(8, 0, tw))}`} pos={[0, -0.8, 0]} h={0.8} color={tw > 0.9 ? BIN : RED} /></group>}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// a telephone lies beside a loudspeaker. steps = [bursts, the loudspeaker hears them, the number]
const GsmBuzz: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), q = (s.steps as string[]).map((z) => cue(T, z)), o = (s.steps as string[]).map((z) => sm(p(z, 26))), on = f >= q[0], bz = on && Math.floor(f / 5) % 4 === 0, shake = f >= q[1] && bz ? 0.07 : 0;
  return <><group scale={sh}><group position={[-5.4, 2.5, 0]} rotation={[0, 0.25, 0.08]}><Box size={[1.5, 2.9, 0.25]} pos={[0, 0, 0]} color="#1a222b" r={0.15} /><Box size={[1.3, 2.5, 0.05]} pos={[0, 0, 0.14]} color="#22496e" r={0.08} /><Lbl t="2G" pos={[0, 0.4, 0.2]} h={0.6} color="#ffffff" /><Lbl t="calling …" pos={[0, -0.5, 0.2]} h={0.3} color="#cfe3f5" /></group>
    {bz && range(4).map((k) => <Lbl key={k} t=")" pos={[-4.0 + k * 0.75, 2.5, 0]} h={1.1 + k * 0.35} color={RED} o={1 - k * 0.2} />)}
    <group position={[0.4 + shake, 2.5, 0]}><Box size={[2.1, 3.2, 1.2]} pos={[0, 0, -0.3]} color="#3a2c20" r={0.12} /><Box size={[1.5, 1.5, 0.1]} pos={[0, -0.55, 0.33]} color="#14181c" r={0.7} /><Ball pos={[0, -0.55, 0.35 + shake * 2]} r={0.32} color="#59636e" /><Ball pos={[0, 0.95, 0.3]} r={0.24} color="#59636e" /></group>
    {f >= q[1] && <Lbl t="tick-tick-tick" pos={[4.6, 2.5 + shake, 0]} h={0.6} color={DEC} o={o[1]} />}
    {on && <><Lbl t="radio" pos={[-6.7, -0.15, 0]} h={0.4} color={RED} />{range(5).map((k) => <group key={k}>{range(8).map((j) => <Box key={j} size={[0.26, j === 2 ? 0.9 : 0.12, 0.2]} pos={[-5.6 + k * 2.45 + j * 0.3, j === 2 ? 0.05 : -0.34, 0]} color={j === 2 ? RED : "#3a4d61"} r={0.03} glow={j === 2 ? 0.7 : 0} />)}</group>)}</>}{o[2] > 0 && <><Bar x={-3.78} y={0.75} w={2.4} h={0.05} c="#ffffff" /><Lbl t="4.615 ms" pos={[-3.78, 1.0, 0.1]} h={0.34} color="#ffffff" o={o[2]} /><Lbl t="1 ÷ 0.004615 s = 217 a second" pos={[4.85, 0.95, 0.3]} h={0.42} color={BIN} o={o[2]} /></>}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};
const K = cam(15.8, 1.6, 1.4);
export const IMK: Record<string, [React.FC<P>, Cam[]]> = { seacable: [SeaCable, K], dbchain: [DbChain, K], twistpair: [TwistPair, K], gsmbuzz: [GsmBuzz, K] };
void CC; void OFF;
