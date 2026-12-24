// Lessons 151 to 153: real waves. A telephone wire with two worlds in it, a map of frequencies, turns against lanes, waves of every kind drawn as one smooth line.
import React, { useMemo } from "react";
import * as THREE from "three";
import { BIN, Ball, Box, Cam, DEC, HEX, Lbl, OCT, RED, Tile, mix, pop } from "./engine";
import { P, at, cam, cue, range } from "./helpers";
import { Lines, sm } from "./signed";
import { Bar } from "./pulses";
import { Rows } from "./floors";
const cl = (x: number) => Math.max(0, Math.min(1, x)), SOFT = "#9fb0c4", OFF = "#4d5f73", TAU = Math.PI * 2;
const CC: Record<string, string> = { dec: DEC, bin: BIN, oct: OCT, hex: HEX, red: RED, soft: SOFT, white: "#ffffff" };
const rnd = (k: number) => { const x = Math.sin(k * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

// the value of a wave at the place t = 0..1. Terms with "+" between them:
// sin:f:a:phase | noise:a | spike:t0:a | nrz:bits:a | uni:bits:a | ask:bits:f:a | fsk:bits:f0:f1:a | psk:bits:f:a | qpsk:bits:f:a | am:fc:fm:depth:a | fm:fc:fm:swing:a | pm:… | pam/pwm/ppm:n:fm:a | rc:bits:tau:a
export const wv = (fx: string, t: number): number => fx.split("+").reduce((sum, q) => {
  const [k, ...z] = q.split(":"), n = (i: number, d: number) => (z[i] === undefined || z[i] === "" ? d : Number(z[i])), B = z[0] || "", L = B.length, i = Math.min(L - 1, Math.floor(t * L)), b = B[i] === "1", s = (f: number, ph = 0) => Math.sin(TAU * (f * t + ph));
  switch (k) {
    case "sin": return sum + n(1, 1) * s(n(0, 1), n(2, 0));
    case "noise": { const u = t * 260, a = Math.floor(u), w = u - a; return sum + n(0, 0.2) * 2 * (mix(rnd(a), rnd(a + 1), w) - 0.5); }
    case "spike": { const d = (t - n(0, 0.5)) * 90; return sum + n(1, 1) * Math.exp(-d * d) * Math.cos(d * 2.4); }
    case "nrz": return sum + n(1, 1) * (b ? 1 : -1);
    case "uni": return sum + n(1, 1) * (b ? 1 : 0);
    case "ask": return sum + n(2, 1) * (b ? s(n(1, 16)) : 0);
    case "fsk": return sum + n(3, 1) * s(b ? n(2, 24) : n(1, 8));
    case "psk": return sum + n(2, 1) * s(n(1, 16), b ? 0 : 0.5);
    case "soft": { const w = n(1, 0.3); let y = 0; for (let j = 0; j < L; j++) { const d = (B[j] === "1" ? 1 : 0) - (j && B[j - 1] === "1" ? 1 : 0); if (d) y += d / (1 + Math.exp(-(((t - j / L) / w) * 9 - 4.5))); } return sum + n(2, 1) * y; }
    case "mem": { const dd = B.split(",").map(Number), day = t * 30; let k = 0; dd.forEach((q, j) => { if (day >= q) k = j; }); return sum + n(1, 1) * Math.exp(-(day - dd[k]) / (1.6 * 2.7 ** k)); }
    case "det": return sum + n(2, 1) * (b ? 1 : -1) * s(n(1, 16)) ** 2;
    case "qpsk": { const m = L / 2, j = Math.min(m - 1, Math.floor(t * m)), ph: Record<string, number> = { "11": 0.125, "01": 0.375, "00": 0.625, "10": 0.875 }; return sum + n(2, 1) * s(n(1, 16), ph[B.slice(j * 2, j * 2 + 2)] || 0); }
    case "am": return sum + (n(3, 1) * (1 + n(2, 0.6) * s(n(1, 2))) * s(n(0, 24))) / (1 + n(2, 0.6));
    case "fm": return sum + n(3, 1) * Math.sin(TAU * n(0, 24) * t - n(2, 6) * Math.cos(TAU * n(1, 2) * t));
    case "pm": return sum + n(3, 1) * Math.sin(TAU * n(0, 24) * t + n(2, 3) * Math.sin(TAU * n(1, 2) * t));
    case "pam": case "pwm": case "ppm": { const N = n(0, 16), j = Math.floor(t * N), u = t * N - j, m = Math.sin(TAU * n(1, 1) * ((j + 0.2) / N)), a = n(2, 1); if (k === "pam") return sum + (u < 0.4 ? a * (0.55 + 0.45 * m) : 0); if (k === "pwm") return sum + (u < 0.45 + 0.36 * m ? a : 0); const c = 0.4 + 0.32 * m; return sum + (u > c && u < c + 0.16 ? a : 0); }
    case "rc": { const tau = n(1, 0.05); let y = 0; for (let j = 0; j <= i; j++) { const e = Math.min(t, (j + 1) / L) - j / L, g = B[j] === "1" ? 1 : 0; y = g + (y - g) * Math.exp(-e / tau); } return sum + n(2, 1) * y; }
    default: return sum;
  } }, 0);
// one smooth line. u = how much of it is drawn
export const Ribbon: React.FC<{ fx: string; x: number; y: number; w: number; a: number; c: string; u?: number; th?: number; n?: number; z?: number; sh?: number }> = ({ fx, x, y, w, a, c, u = 1, th = 0.045, n = 900, z = 0, sh = 0 }) => {
  const g = useMemo(() => { const P0 = range(n + 1).map((i) => [x + (w * i) / n, y + a * wv(fx, Math.min(0.99999, i / n + sh))]), v: number[] = [], ix: number[] = []; P0.forEach(([px, py], i) => { const q = P0[Math.max(0, i - 1)], r = P0[Math.min(n, i + 1)], dx = r[0] - q[0], dy = r[1] - q[1], l = Math.hypot(dx, dy) || 1, nx = (-dy / l) * th, ny = (dx / l) * th; v.push(px + nx, py + ny, z, px - nx, py - ny, z); if (i < n) ix.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); }); const G = new THREE.BufferGeometry(); G.setAttribute("position", new THREE.Float32BufferAttribute(v, 3)); G.setIndex(ix); return G; }, [fx, x, y, w, a, n, th, z, sh]);
  if (u <= 0) return null; g.setDrawRange(0, Math.floor(cl(u) * n) * 6);
  return <mesh geometry={g} renderOrder={4}><meshBasicMaterial color={c} side={THREE.DoubleSide} toneMapped={false} fog={false} /></mesh>;
};

// up to five waves under each other. its = [{ at, n, fx, c, a?, dur? }], raw + cells = bits above, says = [{ at, r, t }]
const WaveBox: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), I = s.its as { at: string; n: string; fx: string; c: string; a?: number; dur?: number; base?: number }[], R = I.length, b = s.raw as string | undefined, top = b ? 3.45 : 4.2, H = top + 1.35, dy = H / R, A = Math.min(1.35, dy * 0.4), X0 = -4.7, W = 12.0, g = (s.per as number) || (b ? b.length : 0), hi = (s.hi || []) as { at: string; a: number; b: number }[], h = hi.reduce((q, z, k) => (f >= cue(T, z.at) ? k : q), -1);
  return <><group scale={sh}>{b && b.split("").map((q0, k) => [s.show && f < cue(T, s.show as string) + k * 3 ? "?" : q0, k] as [string, number]).map(([q, k]) => <Tile key={k} t={q} pos={[X0 + ((k + 0.5) * W) / b.length, 4.2, 0]} w={Math.min(0.85, (W / b.length) * 0.8)} on={q === "1" ? 0.9 : 0.15} color={q === "1" ? DEC : OFF} />)}{g > 0 && range(g + 1).map((k) => <Bar key={k} x={X0 + (k * W) / g} y={(top - 1.35) / 2 + 0.05} w={0.025} h={H} c="#34465a" glow={0} z={-0.3} />)}{h >= 0 && <Box size={[(hi[h].b - hi[h].a) * W, H, 0.05]} pos={[X0 + ((hi[h].a + hi[h].b) / 2) * W, (top - 1.35) / 2 + 0.05, -0.4]} color="#2b4f72" r={0.06} glow={0.3} />}
    {I.map((z, r) => { const y = top - (r + 0.5) * dy + (z.base || 0) * A, u = (f - cue(T, z.at)) / (z.dur || 70); return <group key={r}><Lbl t={z.n} pos={[-6.4, top - (r + 0.5) * dy, 0]} h={Math.min(0.46, 5.4 / Math.max(8, z.n.length))} color={u > 0 ? CC[z.c] : OFF} /><Bar x={X0 + W / 2} y={y} w={W} h={0.022} c="#5a6b7d" glow={0} z={-0.2} /><Ribbon fx={z.fx} x={X0} y={y} w={W} a={A * (z.a || 1)} c={CC[z.c]} u={u} n={1500} /></group>; })}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// a map of frequencies. its = [{ at, a, b, h, t, c, sub? }], mx = right end, tk = [[place, text]]
const BandMap: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), I = s.its as { at: string; a: number; b: number; h: number; t: string; c: string; sub?: string; rep?: number; rb?: number; lb?: number }[], mx = s.mx as number, tk = s.tk as [number, string][], X = (q: number) => -7.0 + (q / mx) * 14.0, y0 = -0.45;
  return <><group scale={sh}><Box size={[14.4, 0.1, 0.5]} pos={[0.1, y0, 0]} color="#8fa2b6" r={0.02} /><Lbl t="frequency →" pos={[6.0, y0 - 1.05, 0]} h={0.38} color={SOFT} />{tk.map(([q, t], k) => <group key={k}><Bar x={X(q)} y={y0 - 0.15} w={0.05} h={0.25} c={SOFT} z={0} /><Lbl t={t} pos={[X(q), y0 - 0.5, 0.1]} h={0.36} color={SOFT} /></group>)}
    {I.map((z0, k) => { const z = { ...z0, h: z0.h * 1.32 }, o = sm(p(z.at, 22)), N = z.rep || 1, w0 = (X(z.b) - X(z.a)) / N; return o <= 0 ? null : <group key={k}>{range(N).map((j) => { const oo = cl(o * (1 + N * 0.05) - j * 0.05), wob = 1 + 0.03 * Math.sin(f / 9 + j * 1.9 + k); return oo <= 0 ? null : <Box key={j} size={[Math.max(0.05, w0 * 0.92), z.h * oo * wob, 0.6]} pos={[X(z.a) + (j + 0.5) * w0, y0 + 0.06 + (z.h * oo * wob) / 2, 0]} color={z.rb ? `hsl(${Math.round((j / N) * 285)}, 88%, 60%)` : CC[z.c]} r={Math.min(0.08, w0 * 0.3)} glow={z.rb ? 0.55 : 0.3} />; })}<Lbl t={z.t} pos={[(X(z.a) + X(z.b)) / 2, y0 + z.h + (z.sub ? 0.75 : 0.4) + (z.lb || 0), 0.4]} h={0.48} color={CC[z.c]} o={o} />{z.sub && <Lbl t={z.sub} pos={[(X(z.a) + X(z.b)) / 2, y0 + z.h + 0.32, 0.4]} h={0.34} color="#ffffff" o={o} />}</group>; })}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// one cable for three people: turns (time) against lanes (frequency). steps = [turns, lanes]
const TfPlane: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), q = (s.steps as string[]).map((z) => cue(T, z)), N = (s.nms as string[]) || ["Anna", "Ben", "Cara"], C = [DEC, BIN, HEX], w = 5.6, h = 3.6;
  return <><group scale={sh}>{[0, 1].map((e) => { const x = e ? 4.0 : -4.0, u = f < q[e] ? 0 : cl((f - q[e]) / 90), on = f >= q[e]; return <group key={e} position={[x, 1.6, 0]}><Box size={[w + 0.3, h + 0.3, 0.2]} pos={[0, 0, -0.4]} color="#0d151d" r={0.08} /><Lbl t={e ? "lanes: all at the same time" : "turns: one after the other"} pos={[0, 2.5, 0]} h={0.44} color={on ? (e ? BIN : DEC) : OFF} /><Lbl t="time →" pos={[1.9, -2.2, 0]} h={0.36} color={SOFT} /><Lbl t="frequency" pos={[-w / 2 - 0.45, 0, 0]} h={0.34} color={SOFT} rot={[0, 0, Math.PI / 2]} />
      {!e ? range(9).map((k) => { const v = cl(u * 9 - k); return v <= 0 ? null : <Box key={k} size={[(w / 9) * 0.92 * v, h, 0.3]} pos={[-w / 2 + ((k + 0.5 * v) * w) / 9, 0, -0.1]} color={C[k % 3]} r={0.04} glow={0.25} />; }) : range(3).map((k) => (u <= 0 ? null : <Box key={k} size={[Math.max(0.05, w * u), h / 3 - 0.18, 0.3]} pos={[-w / 2 + (w * u) / 2, h / 3 - (k * h) / 3, -0.1]} color={C[k]} r={0.04} glow={0.25} />))}
      {on && (e ? range(3).map((k) => <Lbl key={k} t={N[k]} pos={[0, h / 3 - (k * h) / 3, 0.2]} h={0.5} color="#10161d" o={cl(u * 2 - 0.6)} />) : range(3).map((k) => <Lbl key={k} t={N[k]} pos={[-w / 2 + ((k + 0.5) * w) / 9, 0, 0.2]} h={0.36} color="#10161d" rot={[0, 0, Math.PI / 2]} o={cl(u * 9 - k)} />))}</group>; })}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// an old telephone wire, and the small box that separates two worlds. steps = [the voice, the internet, the box]
const SplitBox: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), o = (s.steps as string[]).map((z) => sm(p(z, 26))), t = f / 90;
  const Dots = ({ x0, x1, y, y1, c, n, v, on }: { x0: number; x1: number; y: number; y1: number; c: string; n: number; v: number; on: boolean }) => (on ? <>{range(n).map((k) => { const u = (t * v + k / n) % 1; return <Ball key={k} pos={[mix(x0, x1, u), mix(y, y1, u) + (n > 8 ? Math.sin(u * 60) * 0.08 : Math.sin(u * 9) * 0.16), 0.15]} r={n > 8 ? 0.07 : 0.14} color={c} glow={1} />; })}</> : null);
  return <><group scale={sh}><Box size={[0.35, 5.2, 0.35]} pos={[-7.2, 1.3, -0.4]} color="#5a4028" r={0.05} /><Box size={[1.8, 0.2, 0.25]} pos={[-7.2, 3.5, -0.4]} color="#6d4f33" r={0.03} /><Bar x={-4.25} y={1.7} w={5.7} h={0.13} c="#b87333" glow={0.15} z={-0.05} /><Lbl t="two copper wires, 50 years old" pos={[-4.0, 2.4, 0]} h={0.38} color={SOFT} />
    <Dots x0={-7} x1={-1.4} y={1.7} y1={1.7} c={DEC} n={4} v={0.35} on={o[0] > 0.2} /><Dots x0={-7} x1={-1.4} y={1.7} y1={1.7} c={BIN} n={16} v={0.8} on={o[1] > 0.2} />
    <group position={[-0.6, 1.7, 0]} scale={Math.max(0.001, o[2])}><Box size={[1.6, 1.8, 0.7]} pos={[0, 0, 0]} color="#e8ebef" r={0.15} /><Lbl t="box" pos={[0, 0.35, 0.4]} h={0.42} color="#20262d" /><Bar x={-0.2} y={-0.3} w={0.7} h={0.08} c={DEC} z={0.38} /><Bar x={0.2} y={-0.55} w={0.7} h={0.08} c={BIN} z={0.38} /></group>
    {[[3.4, DEC, 0], [0.2, BIN, 1]].map(([y, c, k]) => { const a = o[k as number]; return a <= 0 ? null : <group key={k as number}><Bar x={1.6} y={(1.7 + (y as number)) / 2 + 0} w={0.1} h={0.05} c={c as string} />{range(20).map((j) => <Bar key={j} x={0.25 + j * 0.185} y={mix(1.7, y as number, sm(j / 19))} w={0.18} h={0.09} c="#7c8b9b" z={-0.05} />)}<Dots x0={0.3} x1={3.8} y={1.7} y1={y as number} c={c as string} n={k ? 12 : 3} v={k ? 0.9 : 0.45} on={a > 0.5} /></group>; })}
    {o[0] > 0 && <group position={[5.1, 3.3, 0]} scale={o[0]}><Box size={[2.3, 0.7, 0.9]} pos={[0, -0.3, 0]} color="#b5342f" r={0.15} /><Box size={[2.6, 0.32, 0.45]} pos={[0, 0.35, 0]} color="#c8433c" r={0.14} /><Box size={[0.6, 0.5, 0.45]} pos={[-1.0, 0.15, 0]} color="#c8433c" r={0.1} /><Box size={[0.6, 0.5, 0.45]} pos={[1.0, 0.15, 0]} color="#c8433c" r={0.1} /><Lbl t="your voice: low" pos={[0, -1.0, 0.3]} h={0.4} color={DEC} /></group>}
    {o[1] > 0 && <group position={[5.1, 0.2, 0]} scale={o[1]}><Box size={[2.6, 0.55, 1.0]} pos={[0, 0, 0]} color="#1b232c" r={0.1} />{[-0.9, 0.9].map((x) => <Box key={x} size={[0.1, 1.0, 0.1]} pos={[x, 0.65, -0.2]} color="#2a343f" r={0.03} />)}{range(5).map((k) => <Ball key={k} pos={[-0.8 + k * 0.4, 0, 0.52]} r={0.06} color={BIN} glow={Math.sin(f / (3 + k)) > 0 ? 1.2 : 0.1} />)}<Lbl t="internet: high" pos={[0, -0.75, 0.3]} h={0.4} color={BIN} /></group>}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};
const K = cam(15.8, 1.6, 1.4);
export const BWK: Record<string, [React.FC<P>, Cam[]]> = { wavebox: [WaveBox, K], bandmap: [BandMap, K], tfplane: [TfPlane, K], splitbox: [SplitBox, K] };
void RED; void Ball;
