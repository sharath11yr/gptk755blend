// Lesson 112: serial in, serial out. The running screen of the Apple-1, the test chain inside a chip, sound in a tube of mercury.
import React from "react";
import { BIN, Ball, Box, Cam, DEC, HEX, Lbl, OCT, RED, Tile, WHITE, mix, pop } from "./engine";
import { P, at, cam, cue, range } from "./helpers";
import { Lines, sm } from "./signed";
import { Bar } from "./pulses";
import { Cyl } from "./system";
import { Rows } from "./floors";
const cl = (x: number) => Math.max(0, Math.min(1, x)), SOFT = "#9fb0c4", OFF = "#2a3543";

// letters run in a circle; one place is read, and the light of that letter goes to the screen. text = rows of the screen, sp = frames per letter
const AppleScreen: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), rows = s.text as string[], w = rows[0].length, all = rows.join(""), n = all.length, sp = s.sp || 5, b = Math.max(0, f - cue(T, s.go || "+0.4")) / sp, i = Math.floor(b), u = sm(cl((b % 1) * 1.4)), RX = 3.0, RY = 1.55, CX = -3.9, CY = 2.0;
  const pos = (a: number): [number, number] => [CX + RX * Math.cos(a), CY + RY * Math.sin(a)];
  return <><group scale={sh}>{range(n).map((k) => { const a = -((k - (b < n * 50 ? i + u : 0)) / n) * Math.PI * 2, [x, y] = pos(a), rd = (((k - i) % n) + n) % n === 0, c = all[k]; return <group key={k}><Box size={[0.52, 0.52, 0.16]} pos={[x, y, -0.05]} color={rd ? "#e0a93a" : "#22394f"} r={0.06} glow={rd ? 0.8 : 0.1} /><Lbl t={c === " " ? "" : c} pos={[x, y, 0.08]} h={0.4} color={rd ? "#1c2530" : BIN} mono /></group>; })}<Lbl t="memory: everything runs" pos={[CX, CY, 0]} h={0.36} color={SOFT} />
    <Bar x={CX + RX + 0.75} y={CY} w={0.8} h={0.12} c={DEC} glow={0.8} z={0} /><Box size={[6.3, 4.4, 0.5]} pos={[4.3, 2.2, -0.45]} color="#3a3027" r={0.25} /><Box size={[5.6, 3.7, 0.1]} pos={[4.3, 2.2, -0.18]} color="#07120c" r={0.15} />{rows.map((r, y) => r.split("").map((c, x) => { const k = y * w + x, age = (((i - k) % n) + n) % n, seen = i >= k; return c !== " " && seen ? <Lbl key={k} t={c} pos={[4.3 + (x - (w - 1) / 2) * (5.0 / w), 3.35 - y * (3.0 / Math.max(3, rows.length)), 0]} h={0.62} color="#5dffb0" o={age === 0 ? 1 : 0.62} mono /> : null; }))}<Box size={[1.6, 0.5, 0.5]} pos={[4.3, -0.25, -0.45]} color="#3a3027" r={0.08} /><Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// twelve flip-flops of a chip. steps = [everybody has another job, test: one long chain, pattern walks in, broken one: only zeros come out]. bad = place of the broken one or -1
const ScanChain: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), o = range(3).map((k) => p(s.steps[k], 24)), pat = s.pat as string, bad = s.bad ?? -1, N = 12, XY = (k: number): [number, number] => { const r = Math.floor(k / 4), c = k % 4; return [-2.9 + (r % 2 ? 3 - c : c) * 1.93, 3.9 - r * 1.55]; }, per = s.per || 11, b = o[2] > 0 ? (f - cue(T, s.steps[2])) / per : -1, st = Math.floor(b) + 1, inBit = (k: number) => +pat[k % pat.length];
  const val = (cell: number) => { const j = st - 1 - cell; if (b < 0) return -1; if (j < 0) return -1; return bad >= 0 && cell >= bad ? 0 : inBit(j); };
  const outs = Math.max(0, st - N);
  return <><group scale={sh}><Box size={[9.4, 5.5, 0.3]} pos={[0, 2.2, -0.5]} color="#141c26" r={0.15} />{range(9).map((k) => <group key={k}>{[1, -1].map((d) => <Box key={d} size={[0.3, 0.34, 0.15]} pos={[-4.0 + k, 2.2 + d * 2.9, -0.4]} color="#8d98a5" r={0.03} metal={0.5} />)}</group>)}
    {range(N - 1).map((k) => { const [x0, y0] = XY(k), [x1, y1] = XY(k + 1), g = o[1] * N > k; return g ? <Bar key={k} x={(x0 + x1) / 2} y={(y0 + y1) / 2} w={Math.abs(x1 - x0) + 0.12} h={Math.abs(y1 - y0) + 0.12} c={DEC} glow={0.55} z={-0.25} /> : null; })}{o[0] > 0 && o[1] < 0.3 && range(N).map((k) => { const [x, y] = XY(k), v = Math.sin(k * 7.3 + f * 0.11) > 0; return <Bar key={k} x={x + 0.7} y={y + (k % 2 ? 0.45 : -0.45)} w={0.9} h={0.05} c={v ? OCT : OFF} glow={v ? 0.8 : 0.1} z={-0.3} />; })}
    {o[1] > 0 && <><Bar x={-5.35} y={3.9} w={4.0} h={0.12} c={DEC} glow={0.55} z={-0.25} /><Lbl t="in" pos={[-6.4, 4.62, 0]} h={0.42} color={DEC} /><Bar x={5.35} y={0.8} w={4.0} h={0.12} c={bad >= 0 && outs > 0 ? RED : DEC} glow={0.55} z={-0.25} /><Lbl t="out" pos={[6.4, 1.52, 0]} h={0.42} color={DEC} /></>}
    {range(N).map((k) => { const [x, y] = XY(k), v = val(k), br = k === bad && o[2] > 0 && st > k + 1; return <group key={k}><Box size={[1.05, 1.0, 0.3]} pos={[x, y, -0.05]} color={br ? "#6a2a30" : "#22394f"} r={0.08} glow={br ? 0.5 : 0.1} />{v < 0 ? <Lbl t="D" pos={[x, y, 0.15]} h={0.36} color={SOFT} /> : <Tile t={String(v)} w={0.66} on={v || 0.16} color={DEC} pos={[x, y, 0.2]} />}</group>; })}{o[2] > 0 && range(4).map((j) => { const k = st + j; return <Tile key={j} t={String(inBit(k))} w={0.5} on={inBit(k) || 0.16} color={HEX} pos={[-5.3 - (j - cl((b % 1) * 1.6)) * 0.62, 3.9, 0.1]} />; })}{range(Math.min(4, outs)).map((j) => { const v = bad >= 0 ? 0 : inBit(outs - 1 - j); return <Tile key={j} t={String(v)} w={0.5} on={v || 0.16} color={bad >= 0 ? RED : BIN} pos={[5.3 + j * 0.62, 0.8, 0.1]} />; })}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// a tube with mercury: a loudspeaker on the left, a microphone on the right, the bits are sound and go back over the wire
const Mercury: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), bits = s.pat as string, n = bits.length, per = s.per || 150, loop = p(s.back, 20), t = (f - 10) / per, L = 9.6;
  return <><group scale={sh}><Cyl pos={[0, 2.2, 0]} r={0.75} h={L} c="#8fa3b5" metal={0.7} rot={[0, 0, Math.PI / 2]} /><Box size={[0.9, 2.1, 1.6]} pos={[-5.3, 2.2, 0]} color="#2f6f8f" r={0.12} glow={0.15} /><Box size={[0.9, 2.1, 1.6]} pos={[5.3, 2.2, 0]} color="#3d3566" r={0.12} glow={0.15} /><Lbl t="electric → sound" pos={[-5.3, 3.7, 0.3]} h={0.34} color={OCT} /><Lbl t="sound → electric" pos={[5.3, 3.7, 0.3]} h={0.34} color={HEX} /><Lbl t="tube full of mercury" pos={[0, 3.45, 0.3]} h={0.38} color={SOFT} />
    {range(n * 2).map((k) => { const q = t - k / n * 0.96, u = q % 1; if (q < 0 || k >= n) return null; const x = mix(-L / 2 + 0.3, L / 2 - 0.3, u), one = bits[k] === "1"; return one ? <group key={k}>{[-0.14, 0, 0.14].map((d) => <Cyl key={d} pos={[x + d, 2.2, 0]} r={0.8} h={0.07} c={DEC} glow={0.9} rot={[0, 0, Math.PI / 2]} />)}</group> : null; })}
    {loop > 0 && <group><Bar x={6.1} y={1.0} w={0.1} h={2.4} c={DEC} glow={0.6} z={-0.2} /><Bar x={5.9} y={2.2} w={0.5} h={0.1} c={DEC} glow={0.6} z={-0.2} /><Bar x={0} y={-0.2} w={12.3} h={0.1} c={DEC} glow={0.6} z={-0.2} /><Bar x={-6.1} y={1.0} w={0.1} h={2.4} c={DEC} glow={0.6} z={-0.2} /><Bar x={-5.9} y={2.2} w={0.5} h={0.1} c={DEC} glow={0.6} z={-0.2} /><Lbl t="and back again" pos={[0, 0.3, 0]} h={0.42} color={DEC} /></group>}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};
const K = cam(15.8, 1.6, 1.4);
export const SSK: Record<string, [React.FC<P>, Cam[]]> = { applescreen: [AppleScreen, K], scanchain: [ScanChain, K], mercury: [Mercury, K] };
void Ball; void WHITE;
