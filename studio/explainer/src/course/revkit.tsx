// Lesson 154: the revision. One letter travels through the whole course, a curve of forgetting, and a wall of 154 lamps.
import React from "react";
import { BIN, Ball, Box, Cam, DEC, HEX, Lbl, OCT, RED, Tile, mix, pop } from "./engine";
import { P, at, cam, cue, range } from "./helpers";
import { Lines, sm } from "./signed";
import { Bar } from "./pulses";
import { Rows } from "./floors";
import { Ribbon } from "./bandkit";
const cl = (x: number) => Math.max(0, Math.min(1, x)), SOFT = "#9fb0c4", OFF = "#4d5f73";
const CC: Record<string, string> = { dec: DEC, bin: BIN, oct: OCT, hex: HEX, red: RED, soft: SOFT, white: "#ffffff" };

// its = [{ at, t, sub, c }]: twelve stations, first row to the right, second row back to the left; ltr = the letter
const Journey: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), I = s.its as { at: string; t: string; sub: string; c: string }[], n = I.length, m = n / 2, dx = 2.25, C = I.map((z) => cue(T, z.at)), XY = (k: number): [number, number] => (k < m ? [-5.3 + k * dx, 3.1] : [-5.3 + (n - 1 - k) * dx, 0.15]), last = C.filter((c) => f >= c).length - 1, end = s.last ? cue(T, s.last as string) : 1e9;
  const tgt = f >= end ? [-7.3, 0.15] : last < 0 ? [-7.3, 3.1] : XY(last), frm = f >= end ? XY(n - 1) : last <= 0 ? [-7.3, 3.1] : XY(last - 1), u = sm(cl((f - (f >= end ? end : last < 0 ? 0 : C[last])) / 16)), turn = last === m && f < end, bx = mix(frm[0], tgt[0], u) + (turn ? Math.sin(Math.PI * u) * 1.6 : 0), by = mix(frm[1], tgt[1], u);
  const Phone = ({ y, on, c }: { y: number; on: boolean; c: string }) => <group position={[-7.5, y, 0]}><Box size={[0.95, 1.9, 0.2]} pos={[0, 0, 0]} color="#1a222b" r={0.1} /><Box size={[0.8, 1.6, 0.05]} pos={[0, 0, 0.11]} color={on ? "#22496e" : "#141c24"} r={0.05} />{on && <Lbl t={s.ltr as string} pos={[0, 0.05, 0.18]} h={0.8} color={c} />}</group>;
  return <><group scale={sh}><Phone y={3.1} on c={DEC} /><Phone y={0.15} on={f >= end} c={BIN} /><Bar x={0.0} y={3.1} w={13.6} h={0.05} c="#33475b" z={-0.4} /><Bar x={0.0} y={0.15} w={13.6} h={0.05} c="#33475b" z={-0.4} /><Bar x={7.1} y={1.62} w={0.05} h={3.0} c="#33475b" z={-0.4} /><Lbl t={")))"} pos={[6.95, 1.62, 0.1]} h={0.6} color={last >= m ? RED : OFF} rot={[0, 0, -Math.PI / 2]} />
    {I.map((z, k) => { const [x, y] = XY(k), o = sm(p(z.at, 18)), on = f >= C[k]; return <group key={k} position={[x, y, 0]}><Box size={[1.95, 1.5, 0.4]} pos={[0, 0, -0.1]} color={on ? "#1c3550" : "#121a22"} r={0.1} glow={k === last && f < end ? 0.5 : 0} /><Bar x={0} y={0.72} w={1.8} h={0.07} c={on ? CC[z.c] : "#2b3a49"} glow={on ? 0.8 : 0} z={0.12} />{on && <><Lbl t={z.t} pos={[0, 0.2, 0.2]} h={Math.min(0.5, 3.4 / Math.max(5, z.t.length))} color={CC[z.c]} o={o} /><Lbl t={z.sub} pos={[0, -0.38, 0.2]} h={Math.min(0.32, 3.7 / Math.max(8, z.sub.length))} color="#ffffff" o={o} /></>}</group>; })}
    <Ball pos={[bx, by + (f >= C[0] ? 1.0 : 0), 0.5]} r={0.17} color={DEC} glow={1.5} /><Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// how much is left after a month. steps = [without, with repeats]
const Forget: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), q = (s.steps as string[]).map((z) => cue(T, z)), X0 = -5.6, W = 11.4, y0 = -0.4, H = 4.2, X = (d: number) => X0 + (d / 30) * W, D = s.days as number[];
  return <><group scale={sh}><Bar x={X0 + W / 2} y={y0} w={W} h={0.05} c="#8fa2b6" /><Bar x={X0} y={y0 + H / 2} w={0.05} h={H} c="#8fa2b6" /><Lbl t="what you still know" pos={[X0 - 0.5, y0 + H / 2, 0]} h={0.38} color={SOFT} rot={[0, 0, Math.PI / 2]} />{[0, 7, 14, 21, 30].map((d) => <Lbl key={d} t={d ? `day ${d}` : "today"} pos={[X(d), y0 - 0.42, 0]} h={0.34} color={SOFT} />)}
    <Ribbon fx="mem:0:1" x={X0} y={y0} w={W} a={H} c={RED} u={(f - q[0]) / 80} />{f >= q[0] + 40 && <Lbl t="read once" pos={[X(26), y0 + 0.4, 0.1]} h={0.44} color={RED} />}
    {f >= q[1] && <><Ribbon fx={`mem:${[0, ...D].join(",")}:1`} x={X0} y={y0} w={W} a={H} c={BIN} u={(f - q[1]) / 110} z={0.05} />{D.map((d, k) => { const o = cl((f - q[1] - (d / 30) * 110) / 12); return o <= 0 ? null : <group key={k}><Ball pos={[X(d), y0 + H, 0.15]} r={0.16 * o} color={DEC} glow={1.2} /><Lbl t={`day ${d}`} pos={[X(d) + (k === 0 ? -0.15 : 0), y0 + H + 0.45, 0.1]} h={0.34} color={DEC} o={o} /></group>; })}{f >= q[1] + 100 && <Lbl t="repeated 4 times" pos={[X(24), y0 + H * 0.6, 0.1]} h={0.44} color={BIN} />}</>}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// 154 lamps go on, one for every lesson. at0 = first cue, big = cue of the number
const LampWall: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), q = cue(T, s.first as string), N = 154, cols = 22, lit = Math.floor(N * cl((f - q) / 200) ** 1.4), K = [DEC, BIN, OCT, HEX], dx = 0.6, o = p(s.big as string, 20);
  return <><group scale={sh}>{range(N).map((k) => { const c = k % cols, r = Math.floor(k / cols), on = k < lit, w = 1 + (on ? 0.06 * Math.sin(f / 9 + k) : 0); return <group key={k} position={[(c - (cols - 1) / 2) * dx, 4.0 - r * dx, 0]} scale={w}><Box size={[0.46, 0.46, 0.2]} pos={[0, 0, 0]} color={on ? K[Math.floor(k / 11) % 4] : "#17212b"} r={0.08} glow={on ? 0.75 : 0} /></group>; })}{o > 0 && <><Tile t="154" pos={[-1.7, -0.95, 0.2]} w={1.5} on={0.9 * o} color={BIN} /><Lbl t="of 154" pos={[1.2, -0.95, 0.2]} h={0.8} color="#ffffff" o={o} /></>}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};
const K0 = cam(15.8, 1.6, 1.4);
export const RVK: Record<string, [React.FC<P>, Cam[]]> = { journey: [Journey, K0], forget: [Forget, K0], lampwall: [LampWall, K0] };
