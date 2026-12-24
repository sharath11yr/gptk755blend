// Lesson 148: clocked circuits in Verilog. A greeting card that plays, two numbers that change places, a loop that makes copies.
import React from "react";
import { BIN, Ball, Box, Cam, DEC, HEX, Lbl, OCT, RED, Tile, mix, pop } from "./engine";
import { P, at, cam, cue, range } from "./helpers";
import { Lines, sm } from "./signed";
import { Bar } from "./pulses";
import { Cyl } from "./system";
import { Gate } from "./gates";
import { Rows } from "./floors";
const cl = (x: number) => Math.max(0, Math.min(1, x)), SOFT = "#9fb0c4", OFF = "#4d5f73";
const TUNE = ["E", "D#", "E", "D#", "E", "B", "D", "C", "A"], PER = [10, 11, 10, 11, 10, 15, 12, 13, 17];

// a card that opens and plays. steps = [it opens, the drop, memory, pitch, length]
const MelodyCard: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), o = (s.steps as string[]).map((z) => sm(p(z, 28))), t = Math.max(0, f - cue(T, (s.steps as string[])[0])), k = Math.floor(t / 14) % 12, note = k < 9 && t > 0 ? k : -1, A = -2.35 * o[0], S1 = mix(1, 0.62, o[1]), X = mix(1.2, -4.9, o[1]), B = [["memory", "64 notes", DEC], ["counter 1", "how high", BIN], ["counter 2", "how long", OCT]];
  return <><group scale={sh}><group position={[X, 1.5, 0]} scale={S1} rotation={[-0.25, 0.25 * o[0], 0]}><Box size={[3.9, 5.0, 0.08]} pos={[1.95, 0, 0]} color="#f3ead9" r={0.03} /><Box size={[1.5, 1.1, 0.12]} pos={[2.0, -1.5, 0.08]} color="#1f6a4e" r={0.03} /><mesh position={[1.75, -1.5, 0.15]} scale={[1, 1, 0.5]}><sphereGeometry args={[0.3, 24, 16]} /><meshStandardMaterial color="#0c0e11" roughness={0.35} /></mesh><Cyl pos={[2.0, 0.7, 0.1]} r={0.85} h={0.08} c="#d2a84a" rot={[Math.PI / 2, 0, 0]} metal={0.8} glow={note >= 0 ? 0.25 + 0.2 * Math.sin(f) : 0} /><Bar x={1.8} y={-0.55} w={0.05} h={0.9} c={RED} z={0.12} /><Bar x={2.2} y={-0.55} w={0.05} h={0.9} c={OCT} z={0.12} />
      <group rotation={[0, A, 0]}><Box size={[3.9, 5.0, 0.08]} pos={[1.95, 0, 0.1]} color="#b5342f" r={0.03} />{range(9).map((j) => <Ball key={j} pos={[1.95 + Math.cos(j * 0.7) * 1.1, Math.sin(j * 0.7) * 1.1, 0.18]} r={0.16} color={[DEC, BIN, HEX][j % 3]} glow={0.4} />)}</group></group>
    {t > 0 && range(7).map((j) => { const u = ((t + j * 13) % 91) / 91, n = Math.floor((t + j * 13) / 91) * 7 + j; return t + j * 13 < 91 && j > 0 && t < 13 * (7 - j) ? null : <group key={j} position={[X + 1.4 + Math.sin(u * 6 + j) * 0.7 + (j % 3) * 0.7, 2.2 + u * 2.6, 0.8]} scale={0.8 * (1 - u * 0.5)}><Ball pos={[0, 0, 0]} r={0.17} color={[DEC, BIN, OCT, HEX][n % 4]} glow={0.7} /><Box size={[0.06, 0.7, 0.06]} pos={[0.15, 0.35, 0]} color="#ffffff" r={0.01} /></group>; })}
    {o[1] > 0 && <group position={[3.1, 1.6, 0]} scale={o[1]}><Box size={[8.4, 5.3, 0.2]} pos={[0, 0.1, -0.5]} color="#0c1015" r={0.3} glow={0.03} /><Lbl t="inside of the black drop" pos={[0, 2.35, 0]} h={0.42} color={SOFT} />{B.map(([a, b, c], j) => { const on = o[j + 2] > 0; return <group key={a} position={[-2.65 + j * 2.65, 1.2, 0]}><Box size={[2.35, 1.4, 0.25]} pos={[0, 0, -0.1]} color={on ? "#1f3a55" : "#141c25"} r={0.08} glow={on ? 0.12 : 0.02} /><Lbl t={a} pos={[0, 0.28, 0.1]} h={0.4} color={on ? c : OFF} /><Lbl t={b} pos={[0, -0.3, 0.1]} h={0.36} color={on ? "#ffffff" : OFF} /></group>; })}
      {o[2] > 0 && TUNE.map((q, j) => <Tile key={j} t={q} pos={[-3.4 + j * 0.85, -0.35, 0]} w={0.72} on={j === note ? 1 : 0.15} color={j === note ? DEC : OFF} />)}{o[3] > 0 && <group position={[-3.8, -1.7, 0]}>{(() => { const per = note >= 0 ? PER[note] : 0, N = per ? Math.floor(104 / per) : 0; return per ? range(N).map((j) => <group key={j}><Bar x={(j + 0.5) * per * 0.073} y={j % 2 ? 0.55 : 0} w={per * 0.073 + 0.05} h={0.07} c={BIN} glow={0.8} z={0} /><Bar x={(j + 1) * per * 0.073} y={0.275} w={0.07} h={0.6} c={BIN} glow={0.8} z={0} /></group>) : <Bar x={3.8} y={0} w={7.6} h={0.07} c={OFF} z={0} />; })()}</group>}</group>}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// two numbers change places. steps = [= line 1, = line 2, <= look, <= write]
const SwapShow: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), q = s.steps as string[], o = q.map((z) => sm(p(z, 26))), on = q.map((z) => f >= cue(T, z)), V = s.v as number[], Ya = 2.1, Yb = -0.3, X = 0.9;
  const Row = ({ x, y, n, v, c }: { x: number; y: number; n: string; v: string; c: string }) => <group position={[x, y, 0]}><Box size={[1.7, 1.7, 0.2]} pos={[0, 0, -0.25]} color="#141c25" r={0.1} /><Tile t={v} pos={[0, 0, 0]} w={1.35} on={0.9} color={c} /><Lbl t={n} pos={[-1.35, 0, 0]} h={0.6} color={SOFT} mono /></group>;
  const Fly = ({ x, y0, y1, u, v, c, d }: { x: number; y0: number; y1: number; u: number; v: string; c: string; d: number }) => (u <= 0 || u >= 1 ? null : <Tile t={v} pos={[x + Math.sin(u * Math.PI) * d, mix(y0, y1, u), 0.5]} w={1.2} on={1} color={c} />);
  const a1 = o[0] >= 1 ? V[1] : V[0], b1 = V[1], sw = o[3] >= 1, L = 4.0;
  return <><group scale={sh}>{[[-L, "=   one after the other", DEC], [L, "<=   all together", BIN]].map(([x, t, c]) => <group key={t as string}><Box size={[7.2, 6.1, 0.15]} pos={[x as number, 1.65, -0.6]} color="#0d151d" r={0.14} glow={0.03} /><Lbl t={(t as string)} pos={[x as number, 4.2, 0]} h={0.5} color={c as string} /></group>)}
    <Row x={-L + X} y={Ya} n="a" v={`${a1}`} c={a1 === V[0] ? DEC : OCT} /><Row x={-L + X} y={Yb} n="b" v={`${b1}`} c={OCT} /><Fly x={-L + X} y0={Yb} y1={Ya} u={o[0]} v={`${V[1]}`} c={OCT} d={1.5} /><Fly x={-L + X} y0={Ya} y1={Yb} u={o[1]} v={`${V[1]}`} c={OCT} d={1.5} />
    <Lbl t="a = b;" pos={[-L - 2.4, 3.4, 0]} h={0.5} color={on[0] && !on[1] ? DEC : "#ffffff"} mono /><Lbl t="b = a;" pos={[-L + 0.9, 3.4, 0]} h={0.5} color={on[1] ? DEC : "#ffffff"} mono />{o[1] >= 1 && <Lbl t={`${V[0]} is lost!`} pos={[-L - 2.2, 0.9, 0]} h={0.48} color={RED} />}
    <Row x={L + X} y={Ya} n="a" v={`${sw ? V[1] : V[0]}`} c={sw ? OCT : DEC} /><Row x={L + X} y={Yb} n="b" v={`${sw ? V[0] : V[1]}`} c={sw ? DEC : OCT} /><Lbl t={"a <\u200a= b;"} pos={[L - 2.2, 3.4, 0]} h={0.5} color={on[2] ? BIN : "#ffffff"} mono /><Lbl t={"b <\u200a= a;"} pos={[L + 1.1, 3.4, 0]} h={0.5} color={on[2] ? BIN : "#ffffff"} mono />
    {o[2] > 0 && !on[3] && <><Tile t={`${V[1]}`} pos={[mix(L + X, L - 2.3, o[2]), mix(Yb, Ya, o[2]), 0.4]} w={1.0} on={1} color={OCT} /><Tile t={`${V[0]}`} pos={[mix(L + X, L - 2.3, o[2]), mix(Ya, Yb, o[2]), 0.4]} w={1.0} on={1} color={DEC} /></>}{on[3] && !sw && <><Tile t={`${V[1]}`} pos={[mix(L - 2.3, L + X, o[3]), Ya, 0.6]} w={1.15} on={1} color={OCT} /><Tile t={`${V[0]}`} pos={[mix(L - 2.3, L + X, o[3]), Yb, 0.6]} w={1.15} on={1} color={DEC} /></>}{on[2] && <Lbl t={on[3] ? "write" : "look first"} pos={[L - 2.3, 0.9, 0]} h={0.42} color={BIN} />}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// one worker walks eight times around, or eight gates stand side by side. steps = [the worker, the gates]
const LoopCopy: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), q = (s.steps as string[]).map((z) => cue(T, z)), t = f < q[0] ? -1 : (f - q[0]) / 24, i = t < 0 ? 0 : Math.floor(t) % 9, a = t < 0 ? 0 : (t % 1) * Math.PI * 2, o = p((s.steps as string[])[1], 20), A = "10110010", B = "01110110";
  return <><group scale={sh}><Lbl t="for (i = 0; i < 8; i = i + 1)" pos={[0, 4.6, 0]} h={0.6} color={OCT} mono /><Lbl t="C: 8 times around" pos={[-4.9, 3.8, 0]} h={0.42} color={DEC} /><mesh position={[-4.9, 1.6, 0]}><torusGeometry args={[1.45, 0.05, 10, 60]} /><meshStandardMaterial color="#5a6b7d" /></mesh><Ball pos={[-4.9 + Math.sin(a) * 1.45, 1.6 + Math.cos(a) * 1.45, 0.1]} r={0.24} color={DEC} glow={1} /><Lbl t={`i = ${Math.min(7, i)}`} pos={[-4.9, 1.6, 0]} h={0.7} color="#ffffff" />{range(8).map((k) => <Box key={k} size={[0.42, 0.42, 0.1]} pos={[-6.55 + k * 0.47, -0.55, 0]} color={k < i ? DEC : "#22303e"} r={0.04} glow={k < i ? 0.7 : 0.03} />)}
    <Lbl t="Verilog: 8 copies" pos={[3.2, 3.8, 0]} h={0.42} color={o > 0 ? BIN : OFF} />{range(8).map((k) => { const x = -0.4 + (k % 4) * 2.35, y = k < 4 ? 2.4 : 0.1, va = A[k] === "1" ? 1 : 0, vb = B[k] === "1" ? 1 : 0; return <group key={k} position={[x, y, 0]} scale={Math.max(0.001, pop(o))}><Gate k="xor" pos={[0.1, 0, 0]} s={0.62} v={[va, vb]} o={va ^ vb} L={0.5} t={false} /><Lbl t={`i = ${k}`} pos={[0.1, -0.85, 0]} h={0.34} color={SOFT} /></group>; })}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};
const K = cam(15.8, 1.6, 1.4);
export const SVK: Record<string, [React.FC<P>, Cam[]]> = { melodycard: [MelodyCard, K], swapshow: [SwapShow, K], loopcopy: [LoopCopy, K] };
void cl;
