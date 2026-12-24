// Lesson 93: BCD and Excess-3 converter. Caesar's letter, an adder with a fixed three, one adder for both directions, the year 19100, black is 16 on a TV.
import React from "react";
import { BIN, Box, Cam, DEC, HEX, Lbl, OCT, RED, Tile, WHITE, Wire, mix, pop } from "./engine";
import { P, at, cam, cue, range } from "./helpers";
import { Lines, sm } from "./signed";
import { Bar } from "./pulses";
import { Cyl } from "./system";
import { Rows } from "./floors";
const SOFT = "#9fb0c4", GR = "#5a6a7c", OFF = "#2a3543", INK = "#3a2912", cl = (x: number) => Math.max(0, Math.min(1, x));
const last = (p: any, st: any[]) => st.reduce((a: number, q: any, k: number) => (p(q.at, 6) > 0 ? k : a), -1);
const Head: React.FC<{ x: number; y: number; an: number; c: string; r?: number }> = ({ x, y, an, c, r = 0.14 }) => <mesh position={[x, y, 0.05]} rotation={[0, 0, an - Math.PI / 2]}><coneGeometry args={[r, r * 2.3, 14]} /><meshStandardMaterial color={c} emissive={c} emissiveIntensity={0.4} /></mesh>;
const b4 = (v: number) => [...v.toString(2).padStart(4, "0")];

// a secret letter: every letter goes three places back. go = first letter, D = frames for each letter
const Caesar: React.FC<P> = ({ T, s }) => {
  const p = at(T), sh = pop(p("+0.0", 16)), M = [...(s.msg as string)], D = s.D || 40, el = p(s.go, 4) > 0 ? T.f - cue(T, s.go) : -1, L = M.map((_, i) => i).filter((i) => M[i] !== " "), n = el < 0 ? -1 : Math.min(L.length - 1, Math.floor(el / D)), u = n < 0 ? 0 : cl((el - n * D) / (D * 0.6)), X = (i: number) => (i - (M.length - 1) / 2) * 1.75, code = (ch: string) => ch.charCodeAt(0) - 65, AX = (k: number) => -7.4 + k * 0.592, fin = el >= L.length * D;
  const hot = n >= 0 && !fin ? code(M[L[n]]) : -1, st = p(s.strip ?? s.go, 14);
  return <><group scale={sh}><Box size={[M.length * 1.75 + 1.0, 1.9, 0.18]} pos={[0, 3.45, -0.25]} color="#d8bf8a" r={0.08} /><Cyl pos={[(M.length * 1.75) / 2 + 0.2, 2.65, 0]} r={0.36} h={0.16} rot={[Math.PI / 2, 0, 0]} c="#a5242c" />
    {M.map((ch, i) => { if (ch === " ") return null; const k = L.indexOf(i), done = n > k || (n === k && u >= 1), now = k === n && !fin; return <group key={i}><Lbl t={ch} pos={[X(i), 3.5, 0]} h={1.05} color={now ? "#b0321f" : INK} />{el >= 0 && k <= n && <><Wire pts={[[X(i), 2.4, 0], [X(i), 2.2, 0], [X(i), 1.95, 0]]} color={BIN} r={0.035} glow={0.4} /><Head x={X(i)} y={1.88} an={-Math.PI / 2} c={BIN} /></>}<Tile t={done ? String.fromCharCode(65 + ((code(ch) + 23) % 26)) : "?"} w={1.15} on={done ? 1 : 0.12} color={BIN} tc={done ? BIN : undefined} pos={[X(i), 1.05, 0]} /></group>; })}
    {st > 0 && <group>{range(26).map((k) => { const a = k === hot, b = hot >= 0 && u >= 1 && k === (hot + 23) % 26; return <group key={k}><Box size={[0.54, 0.7, 0.12]} pos={[AX(k), -0.95, 0]} color={a ? "#7a2a22" : b ? "#1f6b52" : "#1a2634"} r={0.06} glow={a || b ? 0.4 : 0.04} /><Lbl t={String.fromCharCode(65 + k)} pos={[AX(k), -0.95, 0.12]} h={0.36} color={a || b ? WHITE : SOFT} /></group>; })}
      {hot >= 3 && range(3).map((j) => { const q = cl(u * 3 - j), x0 = AX(hot - j), x1 = AX(hot - j - 1); return q <= 0 ? null : <group key={j}><Wire pts={[[x0, -0.5, 0.1], [mix(x0, x1, 0.5), -0.15, 0.1], [x1, -0.5, 0.1]]} color={DEC} r={0.03} glow={0.6} /></group>; })}{hot >= 0 && hot < 3 && <Lbl t="around the end" pos={[AX(3), -0.2, 0]} h={0.34} color={DEC} />}</group>}
    <Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// the adder with a fixed B = 0011: what is really left in every column? steps(4) from the right, vs = the live number
const FixedThree: React.FC<P> = ({ T, s }) => {
  const p = at(T), sh = pop(p("+0.0", 16)), st = s.vs as any[], v = st[Math.max(0, last(p, st))].v as number, bit = (n: number, k: number) => (n >> k) & 1, X = (k: number) => 4.9 - k * 3.4, c = [0], O: number[] = [];
  range(4).forEach((k) => { const n = bit(v, k) + bit(3, k) + c[k]; O.push(n % 2); c.push(+(n > 1)); });
  const IN = ["D", "C", "B", "A"], OU = ["Z", "Y", "X", "W"], big = ["flip D", "C, D the same?", "carry: flip B", "carry: write 1"], sub = ["Z = D'", "Y = C XNOR D", "X = B XOR carry", "W = A OR carry"], cy = ["carry: D", "carry: C OR D", "carry: B AND", ""];
  return <><group scale={sh}>{range(4).map((k) => { const x = X(k), o = p(s.steps[k], 16), a = bit(v, k); return <group key={k}>
    <Lbl t={IN[k]} pos={[x - 1.15, 4.0, 0]} h={0.44} color={BIN} /><Tile t={String(a)} w={0.86} on={a} color={BIN} pos={[x - 0.5, 4.0, 0]} /><Tile t={String(bit(3, k))} w={0.86} on={bit(3, k)} color={OCT} pos={[x + 0.5, 4.0, 0]} /><Bar x={x - 0.5} y={3.27} w={0.08} h={0.5} c={a ? BIN : OFF} glow={a ? 0.9 : 0.1} /><Bar x={x + 0.5} y={3.27} w={0.08} h={0.5} c={bit(3, k) ? OCT : OFF} glow={bit(3, k) ? 0.9 : 0.1} />
    <Box size={[2.75, 1.5, 0.3]} pos={[x, 2.25, 0]} color={o > 0 ? "#1d5a48" : "#1f4058"} r={0.14} glow={o > 0 && o < 1 ? 0.5 : 0.06} />{o > 0.3 ? <><Lbl t={big[k]} pos={[x, 2.52, 0.2]} h={0.36} color={WHITE} /><Lbl t={sub[k]} pos={[x, 1.95, 0.2]} h={0.32} color={BIN} /></> : <Lbl t="full adder" pos={[x, 2.25, 0.2]} h={0.34} color={WHITE} />}
    {k < 3 && <><Bar x={x - 1.7} y={2.25} w={0.62} h={0.11} c={c[k + 1] ? DEC : OFF} glow={c[k + 1] ? 1 : 0.1} />{o > 0.3 && <Lbl t={cy[k] + (k === 2 ? " (C OR D)" : "")} pos={[x - 1.7, 1.15, 0.1]} h={0.31} color={DEC} />}</>}
    <Bar x={x} y={0.95} w={0.08} h={0.9} c={O[k] ? BIN : OFF} glow={O[k] ? 0.9 : 0.1} /><Tile t={String(O[k])} w={0.86} on={O[k]} color={BIN} tc={O[k] ? BIN : undefined} pos={[x, 0.1, 0]} /><Lbl t={OU[k]} pos={[x + 0.75, 0.1, 0]} h={0.44} color={BIN} /></group>; })}
    <Lbl t={`${v} + 3 = ${v + 3}`} pos={[0, -1.1, 0]} h={0.6} color={WHITE} /><Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// one adder, two directions: st = [dict(at, A, M)]   M = 0: + 3, M = 1: + 13 (that is - 3)
const BSwitch: React.FC<P> = ({ T, s }) => {
  const p = at(T), sh = pop(p("+0.0", 16)), st = s.st as any[], i = Math.max(0, last(p, st)), q = st[i], B = q.M ? 13 : 3, R = (q.A + B) & 15, t = i ? p(q.at, 24) : 1, out = t > 0.75, mc = q.M ? RED : BIN;
  const Row: React.FC<{ v: number; x: number; y: number; c: string; off?: boolean }> = ({ v, x, y, c, off }) => <>{b4(v).map((b, k) => <Tile key={k} t={off ? "?" : b} w={0.8} on={!off && b === "1" ? 1 : 0.14} color={c} pos={[x + k * 0.86, y, 0]} />)}</>;
  return <><group scale={sh}><Lbl t={q.M ? "Excess-3" : "BCD"} pos={[-5.6, 4.2, 0]} h={0.44} color={q.M ? HEX : OCT} /><Row v={q.A} x={-6.9} y={3.35} c={q.M ? HEX : OCT} /><Bar x={-2.75} y={3.35} w={1.7} h={0.12} c={GR} />
    <Row v={B} x={-6.9} y={0.95} c={mc} /><Bar x={-2.75} y={0.95} w={1.7} h={0.12} c={GR} /><Lbl t={q.M ? "+ 13  (that is − 3)" : "+ 3"} pos={[-5.6, 0.1, 0]} h={0.42} color={mc} />
    <Box size={[2.7, 3.6, 0.5]} pos={[-0.5, 2.15, 0]} color="#1f4058" r={0.2} glow={t < 1 ? 0.35 : 0.06} /><Lbl t="4-bit" pos={[-0.5, 2.5, 0.35]} h={0.46} color={WHITE} /><Lbl t="adder" pos={[-0.5, 1.85, 0.35]} h={0.46} color={WHITE} />
    <Bar x={1.55} y={2.15} w={1.3} h={0.12} c={GR} /><Row v={R} x={2.8} y={2.15} c={q.M ? OCT : HEX} off={!out} /><Lbl t={q.M ? "BCD" : "Excess-3"} pos={[4.1, 3.05, 0]} h={0.44} color={q.M ? OCT : HEX} />{out && <Lbl t={`digit ${q.M ? R : q.A}`} pos={[4.1, 1.2, 0]} h={0.5} color={DEC} />}
    <Box size={[1.7, 0.75, 0.3]} pos={[-5.6, -1.05, 0]} color="#26323f" r={0.3} /><Cyl pos={[-5.6 + (q.M ? 0.45 : -0.45) * (i && st[i - 1].M !== q.M ? sm(t) * 2 - 1 : 1), -1.05, 0.25]} r={0.3} h={0.25} rot={[Math.PI / 2, 0, 0]} c={mc} glow={0.4} /><Lbl t={`M = ${q.M}`} pos={[-3.7, -1.05, 0]} h={0.46} color={mc} /><Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// does the printed formula work? rows with four codes. steps = [should, xor, printed]
const TestTab: React.FC<P> = ({ T, s }) => {
  const p = at(T), sh = pop(p("+0.0", 16)), CD = [4, 5, 6, 7], Y = (i: number) => 2.55 - i * 1.0, H = [["code", -5.6, HEX], ["digit", -2.9, DEC], ["B1 must be", -0.3, WHITE], ["X1 XOR X0", 2.9, BIN], ["misprint", 6.1, RED]] as [string, number, string][], o = [1, 1, p(s.steps[0], 16), p(s.steps[1], 16), p(s.steps[2], 16)];
  return <><group scale={sh}>{H.map(([t, x, c], k) => (o[k] > 0 ? <Lbl key={k} t={t} pos={[x, 3.6, 0]} h={0.42} color={c} o={o[k]} /> : null))}{CD.map((v, i) => { const d = v - 3, x1 = (v >> 1) & 1, x0 = v & 1, m = (d >> 1) & 1, a = x1 ^ x0, w = x0; return <group key={i}>{b4(v).map((b, k) => <Tile key={k} t={b} w={0.72} on={b === "1" ? 1 : 0.14} color={k > 1 ? HEX : GR} pos={[-6.75 + k * 0.78, Y(i), 0]} />)}<Lbl t={String(d)} pos={[-2.9, Y(i), 0]} h={0.55} color={DEC} />{o[2] > 0 && <Tile t={String(m)} w={0.76} on={m || 0.14} color={DEC} pos={[-0.3, Y(i), 0]} s={o[2]} />}{o[3] > 0 && <><Tile t={String(a)} w={0.76} on={a || 0.14} color={BIN} pos={[2.9, Y(i), 0]} s={o[3]} /></>}{o[4] > 0 && <><Tile t={String(w)} w={0.76} on={w || 0.14} color={w === m ? GR : RED} pos={[5.9, Y(i), 0]} s={o[4]} />{w !== m && <Lbl t="wrong" pos={[7.15, Y(i), 0]} h={0.36} color={RED} />}</>}</group>; })}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// the clock page on 1 January 2000. steps = [new year, memory, glue, right way]
const Year19100: React.FC<P> = ({ T, s }) => {
  const p = at(T), sh = pop(p("+0.0", 16)), ny = p(s.steps[0], 10) > 0.5, m = p(s.steps[1], 16), g = p(s.steps[2], 16), r = p(s.steps[3], 16), sec = Math.floor(T.f / 30) % 60;
  return <><group scale={sh}><Box size={[11.4, 3.3, 0.2]} pos={[0, 2.9, -0.1]} color="#e9eef4" r={0.12} /><Box size={[11.4, 0.6, 0.24]} pos={[0, 4.28, -0.08]} color="#33506e" r={0.1} />{range(3).map((k) => <Cyl key={k} pos={[-5.3 + k * 0.42, 4.28, 0.1]} r={0.12} h={0.06} rot={[Math.PI / 2, 0, 0]} c={["#e8584f", "#e8b13f", "#4fb56a"][k]} />)}<Lbl t="THE OFFICIAL TIME" pos={[0, 4.28, 0.12]} h={0.32} color={WHITE} />
    <Lbl t={ny ? "January 1," : "December 31,"} pos={[-2.2, 3.15, 0.1]} h={0.72} color="#1c2a3a" /><Lbl t={ny ? "19100" : "1999"} pos={[2.75, 3.15, 0.1]} h={0.95} color={ny ? "#c8281e" : "#1c2a3a"} /><Lbl t={ny ? `00:00:${String(sec).padStart(2, "0")}` : `23:59:${String(50 + (sec % 10)).padStart(2, "0")}`} pos={[0, 1.95, 0.1]} h={0.5} color="#4a6078" />
    {m > 0 && <group scale={pop(m)} position={[-5.4, -0.35, 0]}><Box size={[3.3, 1.7, 0.25]} pos={[0, 0, 0]} color="#1c2c3e" r={0.14} /><Lbl t="in the memory" pos={[0, 0.5, 0.2]} h={0.32} color={SOFT} /><Lbl t="100" pos={[0, -0.2, 0.2]} h={0.75} color={DEC} /></group>}
    {g > 0 && <group><Lbl t="19" pos={[mix(-1.6, -0.9, sm(g)), 0.35, 0]} h={0.7} color={RED} o={g} /><Lbl t="100" pos={[mix(1.4, 0.22, sm(g)), 0.35, 0]} h={0.7} color={DEC} o={g} /><Lbl t="glued: 19100" pos={[4.3, 0.35, 0]} h={0.46} color={RED} o={g} /></group>}
    {r > 0 && <><Lbl t="1900 + 100" pos={[-0.3, -0.95, 0]} h={0.7} color={BIN} o={r} /><Lbl t="added: 2000" pos={[4.3, -0.95, 0]} h={0.46} color={BIN} o={r} /></>}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// black is 0 on a computer and 16 on a TV. steps = [the two scales, picture without converter, picture with converter]
const TvBlack: React.FC<P> = ({ T, s }) => {
  const p = at(T), sh = pop(p("+0.0", 16)), sc = p(s.steps[0], 18), w = p(s.steps[1], 18), ok = p(s.steps[2], 18), mode = ok > 0.5 ? 2 : w > 0.5 ? 1 : 0, f = T.f;
  const Pic: React.FC<{ x: number; y: number; k: number; g: boolean }> = ({ x, y, k, g }) => { const bl = g ? "#3a4048" : "#020304", wh = g ? "#c3c8ce" : "#ffffff"; return <group position={[x, y, 0]} scale={k}><mesh position={[0, 0, 0.02]}><planeGeometry args={[5.0, 2.8]} /><meshBasicMaterial color={bl} /></mesh><mesh position={[1.35, 0.6, 0.04]}><circleGeometry args={[0.45, 40]} /><meshBasicMaterial color={wh} /></mesh>{range(9).map((i) => <mesh key={i} position={[-2.2 + ((i * 1.37) % 4.3), 0.1 + ((i * 0.53) % 1.15), 0.04]}><circleGeometry args={[0.035 + 0.012 * Math.sin(f / 9 + i), 12]} /><meshBasicMaterial color={wh} /></mesh>)}{[-1.5, -0.5, 0.3].map((q, i) => <group key={i}><mesh position={[q, -0.95 + i * 0.12, 0.05]}><planeGeometry args={[0.8, 0.9 + i * 0.24]} /><meshBasicMaterial color={g ? "#565d66" : "#232a33"} /></mesh><mesh position={[q, -0.8, 0.06]}><planeGeometry args={[0.18, 0.18]} /><meshBasicMaterial color={g ? "#bda878" : "#ffc94d"} /></mesh></group>)}</group>; };
  const Scale: React.FC<{ x: number; a: number; b: number; c: string }> = ({ x, a, b, c }) => { const W = 5.4, X = (v: number) => x - W / 2 + (v / 255) * W; return <group>{range(32).map((k) => { const v = k * 8 + 4, inn = v >= a && v <= b, z = Math.round(cl((v - a) / (b - a)) * 255); return <Box key={k} size={[W / 32 + 0.005, 0.42, 0.1]} pos={[X(v), -0.75, 0]} color={inn ? `rgb(${z},${z},${z})` : "#1a2634"} r={0.01} />; })}<Lbl t={String(a)} pos={[X(a), -0.25, 0]} h={0.38} color={c} /><Lbl t={String(b)} pos={[X(b), -0.25, 0]} h={0.38} color={c} /><Lbl t="black" pos={[X(a) + 0.1, -1.25, 0]} h={0.3} color={SOFT} /><Lbl t="white" pos={[X(b) - 0.1, -1.25, 0]} h={0.3} color={SOFT} /></group>; };
  return <><group scale={sh}><Box size={[4.7, 2.75, 0.16]} pos={[-4.7, 2.75, -0.12]} color="#2b3746" r={0.12} /><Pic x={-4.7} y={2.75} k={0.87} g={false} /><Box size={[5.3, 0.2, 1.0]} pos={[-4.7, 1.22, 0.3]} color="#39485a" r={0.08} /><Lbl t="computer" pos={[-4.7, 4.5, 0]} h={0.4} color={OCT} />
    <Box size={[6.0, 3.4, 0.16]} pos={[4.3, 2.75, -0.12]} color="#10161e" r={0.1} /><Pic x={4.3} y={2.75} k={1.14} g={mode === 1} /><Lbl t="TV" pos={[4.3, 4.72, 0]} h={0.4} color={DEC} />
    <Wire pts={[[-2.3, 1.6, 0], [-0.9, 1.35, 0], [0.2, 1.6, 0], [1.25, 1.9, 0]]} color="#6b7c90" r={0.06} glow={0.1} />{mode === 2 && <group scale={pop(ok)} position={[-0.55, 1.5, 0]}><Box size={[1.75, 0.95, 0.35]} pos={[0, 0, 0.1]} color="#1d5a48" r={0.12} glow={0.4} /><Lbl t="converter" pos={[0, 0, 0.35]} h={0.29} color={WHITE} /></group>}{mode === 1 && <Lbl t="no converter" pos={[-0.5, 2.25, 0]} h={0.36} color={RED} o={w} />}{mode === 1 && <Lbl t="black looks gray!" pos={[4.3, 0.62, 0]} h={0.42} color={RED} o={w} />}
    {sc > 0 && <group scale={pop(sc)}><Scale x={-4.7} a={0} b={255} c={OCT} /><Scale x={4.3} a={16} b={235} c={DEC} /></group>}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

export const XSK: Record<string, [React.FC<P>, Cam[]]> = { caesar: [Caesar, cam(15.8, 1.6, 1.4)], fixedthree: [FixedThree, cam(15.8, 1.6, 1.4)], bswitch: [BSwitch, cam(15.8, 1.6, 1.4)], testtab: [TestTab, cam(15.8, 1.6, 1.4)], year19100: [Year19100, cam(15.8, 1.6, 1.4)], tvblack: [TvBlack, cam(15.8, 1.6, 1.4)] };
