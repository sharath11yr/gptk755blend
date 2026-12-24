// Lessons 149 and 150: how bits travel on a cable. Waves of all line codes, two clocks that drift apart, a level that sinks, a remote control and its invisible flashes.
import React from "react";
import { BIN, Ball, Box, Cam, DEC, HEX, Lbl, OCT, RED, Tile, mix, pop } from "./engine";
import { P, at, cam, cue, range } from "./helpers";
import { Lines, sm } from "./signed";
import { Bar } from "./pulses";
import { Rows } from "./floors";
const cl = (x: number) => Math.max(0, Math.min(1, x)), SOFT = "#9fb0c4", OFF = "#4d5f73";
const CC: Record<string, string> = { dec: DEC, bin: BIN, oct: OCT, hex: HEX, red: RED, soft: SOFT, white: "#ffffff" };

// two halves for every bit: +1, 0, -1. "raw:+0-..." gives the levels directly, one sign for a bit
export const levels = (kind: string, b: string): number[] => {
  const o: number[] = []; let l = -1, m = -1, d = -1;
  if (kind.startsWith("raw:")) { for (const c of kind.slice(4)) { const v = c === "+" ? 1 : c === "-" ? -1 : 0; o.push(v, v); } return o; }
  for (const c of b) { const one = c === "1";
    if (kind === "unrz") o.push(one ? 1 : 0, one ? 1 : 0);
    else if (kind === "urz") o.push(one ? 1 : 0, 0);
    else if (kind === "pnrz") o.push(one ? 1 : -1, one ? 1 : -1);
    else if (kind === "nrzi") { if (one) l = -l; o.push(l, l); }
    else if (kind === "usb") { if (!one) d = -d; o.push(-d, -d); }
    else if (kind === "prz") o.push(one ? 1 : -1, 0);
    else if (kind === "manch") o.push(one ? -1 : 1, one ? 1 : -1);
    else if (kind === "manchT") o.push(one ? 1 : -1, one ? -1 : 1);
    else if (kind === "dman") { if (!one) l = -l; o.push(l, -l); l = -l; }
    else if (kind === "clk") o.push(-1, 1);
    else if (kind === "ami") { if (one) { m = -m; o.push(m, m); } else o.push(0, 0); }
    else if (kind === "amirz") { if (one) { m = -m; o.push(m, 0); } else o.push(0, 0); }
    else if (kind === "pseudo") { if (!one) { m = -m; o.push(m, m); } else o.push(0, 0); } }
  return o;
};

// its = [{ at, kind, n, c, till?, fast? }], raw = the bits, hi = [{ at, a, b }] a piece that is marked, mid: marks in the middle of each bit
const LineWave: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), b = s.raw as string, I = (s.its as { at: string; kind: string; n: string; c: string; flip?: number }[]), n = b.length, X0 = -4.9, W = 12.0 / n, R = I.length, dy = R > 1 ? Math.min(2.6, 5.0 / R) : 2.6, A = R === 1 ? 1.25 : Math.min(0.85, dy * 0.33), top = 3.0 - (R === 1 ? 1.6 : A * 0.9), hi = (s.hi || []) as { at: string; a: number; b: number; r?: number }[], tg = (s.tags || []) as { at: string; r: number; k: number; t: string; c?: string; q?: number }[], h = hi.reduce((q, z, k) => (f >= cue(T, z.at) ? k : q), -1), Yr = (k: number) => top - k * dy;
  return <><group scale={sh}>{b.split("").map((q0, k) => { const see = !s.show || f >= cue(T, s.show as string) + k * 5, q = see ? q0 : "?"; return <Tile key={k} t={q} pos={[X0 + (k + 0.5) * W, 4.2, 0]} w={Math.min(0.85, W * 0.8)} on={q === "1" ? 0.9 : q === "?" ? 0.35 : 0.15} color={q === "1" ? DEC : q === "?" ? RED : OFF} />; })}{range(n + 1).map((k) => <Bar key={k} x={X0 + k * W} y={(3.6 + Yr(R - 1) - A - 0.2) / 2} w={0.025} h={3.6 - Yr(R - 1) + A + 0.2} c="#34465a" glow={0} z={-0.3} />)}
    {h >= 0 && <Box size={[(hi[h].b - hi[h].a) * W, hi[h].r === undefined ? 3.6 - Yr(R - 1) + A + 0.3 : dy * 0.95, 0.05]} pos={[X0 + ((hi[h].a + hi[h].b) / 2) * W, hi[h].r === undefined ? (3.6 + Yr(R - 1) - A - 0.3) / 2 : Yr(hi[h].r!), -0.35]} color="#2b4f72" r={0.06} glow={0.3} />}
    {I.map((z, r) => { const v = levels(z.kind, b).map((q) => (z.flip ? -q : q)), y = Yr(r), u = cl((f - cue(T, z.at)) / Math.max(40, n * 7)) * v.length, c = CC[z.c]; return <group key={r}><Lbl t={z.n} pos={[-6.5, y, 0]} h={Math.min(0.5, 3.2 / z.n.length * 1.6)} color={u > 0 ? c : OFF} /><Bar x={X0 + (n * W) / 2} y={y} w={n * W} h={0.025} c="#5a6b7d" glow={0} z={-0.2} />{v.map((q, k) => { const w = cl(u - k); if (w <= 0) return null; const x = X0 + (k * W) / 2, pv = k ? v[k - 1] : q; return <group key={k}><Bar x={x + (W * w) / 4} y={y + q * A} w={(W / 2) * w + 0.08} h={0.1} c={c} glow={0.85} z={0} />{pv !== q && <Bar x={x} y={y + ((q + pv) / 2) * A} w={0.09} h={Math.abs(q - pv) * A} c={c} glow={0.85} z={0} />}</group>; })}</group>; })}{tg.map((z, k) => { const v = levels(I[z.r].kind, b)[z.k * 2] * (I[z.r].flip ? -1 : 1), o = p(z.at, 14); return o <= 0 ? null : <Lbl key={k} t={z.t} pos={[X0 + (z.k + 0.5) * W, Yr(z.r) + (z.q ? v * A * 0.5 : v * A + (v < 0 ? -0.36 : 0.36)), 0.1]} h={0.48} color={CC[z.c || "red"]} o={o} />; })}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// a long flat wave and two clocks. steps = [the sender counts, the receiver counts, the answer], a, b = counted numbers
const ClockDrift: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), q = (s.steps as string[]).map((z) => cue(T, z)), N = s.len as number, k0 = (s.xs as number) || 1.1, X0 = -6.2, W = 12.4 / N, a = Math.min(N, Math.max(0, (f - q[0]) / 9)), bN = Math.floor(N / k0 + 0.001), b = Math.min(bN, Math.max(0, (f - q[1]) / 9)), o = p((s.steps as string[])[2], 16);
  return <><group scale={sh}><Bar x={X0 - 0.4} y={3.9} w={0.8} h={0.1} c={OCT} glow={0.8} z={0} /><Bar x={X0} y={3.3} w={0.1} h={1.3} c={OCT} glow={0.8} z={0} /><Bar x={X0 + 6.2} y={2.7} w={12.4} h={0.1} c={OCT} glow={0.8} z={0} /><Bar x={X0 + 12.4} y={3.3} w={0.1} h={1.3} c={OCT} glow={0.8} z={0} /><Bar x={X0 + 12.8} y={3.9} w={0.8} h={0.1} c={OCT} glow={0.8} z={0} /><Lbl t="the cable" pos={[0, 4.3, 0]} h={0.5} color={OCT} />
    {[[1.3, a, W, DEC, "sender's clock"], [-0.35, b, W * k0, BIN, "receiver's clock"]].map(([y, n, w, c, t], r) => <group key={r}><Lbl t={t as string} pos={[X0 + 1.4, (y as number) + 0.75, 0]} h={0.36} color={c as string} />{range(Math.ceil(n as number)).map((k) => { const x = X0 + (k + 0.5) * (w as number); return <group key={k}><Bar x={X0 + k * (w as number)} y={y as number} w={0.05} h={0.75} c={c as string} glow={0.6} z={0} /><Lbl t={`${k + 1}`} pos={[x, y as number, 0]} h={Math.min(0.42, (w as number) * 0.7)} color={c as string} /></group>; })}</group>)}
    {o > 0 && <><Lbl t={`${N} zeros sent`} pos={[-3.2, -1.35, 0]} h={0.5} color={DEC} o={o} /><Lbl t={`${bN} zeros heard!`} pos={[3.4, -1.35, 0]} h={0.5} color={RED} o={o} /></>}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// what comes out behind a coupling that only lets changes pass. raw = bits, kinds = two codes, steps = [first, second]
const DroopView: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), b = s.raw as string, K0 = s.kinds as string[], N = s.nms as string[], q = (s.steps as string[]).map((z) => cue(T, z)), M = 12, X0 = -5.6, W = 12.6 / b.length, tau = 0.013;
  return <><group scale={sh}>{b.split("").map((c, k) => <Tile key={k} t={c} pos={[X0 + (k + 0.5) * W, 4.35, 0]} w={Math.min(0.72, W * 0.8)} on={c === "1" ? 0.9 : 0.15} color={c === "1" ? DEC : OFF} />)}{K0.map((kd, r) => { const v = levels(kd, b), y = r ? -0.1 : 2.55, A = 0.75, u = cl((f - q[r]) / 110) * v.length * M; let av = 0; const pts: number[] = []; v.forEach((z) => range(M).forEach(() => { pts.push(z - av); av += (z - av) * tau; })); const shift = 0; return <group key={r}><Lbl t={N[r]} pos={[-6.75, y + 0.9, 0]} h={0.36} color={r ? BIN : RED} /><Bar x={X0 + (b.length * W) / 2} y={y + shift} w={b.length * W} h={0.03} c={SOFT} glow={0} z={-0.2} />{v.map((z, k) => <Bar key={k} x={X0 + ((k + 0.5) * W) / 2} y={y + z * A} w={W / 2} h={0.03} c="#54677c" glow={0} z={-0.15} />)}{pts.map((z, k) => (k > 0 && k < u && Math.abs(z - pts[k - 1]) > 0.4 ? <Bar key={`j${k}`} x={X0 + (k * W) / 2 / M} y={y + ((z + pts[k - 1]) / 2) * A} w={0.07} h={Math.abs(z - pts[k - 1]) * A} c={r ? BIN : RED} glow={0.7} z={0} /> : null))}{pts.map((z, k) => (k < u ? <Box key={k} size={[(W / 2 / M) * 1.5, 0.11, 0.1]} pos={[X0 + (k * W) / 2 / M, y + z * A, 0]} color={r ? BIN : RED} r={0.01} glow={0.85} /> : null))}</group>; })}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// a remote control and a TV; the flashes seen by a phone camera. steps = [press, the phone, the bits]
const RemoteCode: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), o = (s.steps as string[]).map((z) => sm(p(z, 24))), b = s.raw as string, v = levels("manch", b), t = Math.max(0, f - cue(T, (s.steps as string[])[0])), i = Math.floor(t / 3) % (v.length + 16), lit = t > 0 && i < v.length && v[i] > 0, vol = Math.min(9, Math.floor(t / 3 / (v.length + 16)) + 2), sc = mix(1, 0.62, o[2]), Y = mix(1.3, 2.9, o[2]);
  return <><group scale={sh}><group position={[0, Y, 0]} scale={sc}><group position={[-5.2, 0, 0]} rotation={[0, 0, -Math.PI / 2 + 0.12]}><Box size={[1.5, 4.0, 0.5]} pos={[0, 0, 0]} color="#1b2026" r={0.2} />{range(12).map((k) => <Box key={k} size={[0.3, 0.22, 0.12]} pos={[-0.4 + (k % 3) * 0.4, 0.7 - Math.floor(k / 3) * 0.45, 0.3]} color={k === 2 ? (t > 0 && t < 40 ? DEC : "#e0a030") : "#4a5866"} r={0.05} glow={k === 2 && t > 0 && t < 40 ? 1 : 0.05} />)}<Ball pos={[0, 2.05, 0]} r={0.2} color={lit ? (o[1] > 0.5 ? "#d58bff" : "#3a2a48") : "#2a2030"} glow={lit && o[1] > 0.5 ? 1.8 : 0} /></group>
      {lit && range(5).map((k) => <Ball key={k} pos={[-2.6 + (((t * 0.12 + k * 0.9) % 4.4)), 0.2 + Math.sin(k) * 0.05, 0]} r={0.09} color="#d58bff" glow={o[1] > 0.5 ? 1.2 : 0.15} />)}
      {o[1] > 0 && <group position={[-0.6, -1.9, 0.6]} scale={o[1]}><Box size={[2.7, 1.6, 0.15]} pos={[0, 0, 0]} color="#0d1116" r={0.12} /><Box size={[2.3, 1.35, 0.05]} pos={[0, 0, 0.09]} color="#1c2c3e" r={0.03} glow={0.15} /><Ball pos={[-0.4, 0.05, 0.18]} r={0.28} color={lit ? "#e3b0ff" : "#38283f"} glow={lit ? 1.8 : 0} /><Lbl t="phone camera" pos={[0, -1.1, 0.1]} h={0.36} color={SOFT} /></group>}
      <group position={[4.9, 0.4, 0]}><Box size={[4.6, 3.0, 0.25]} pos={[0, 0, 0]} color="#0c0f13" r={0.08} /><Box size={[4.2, 2.6, 0.05]} pos={[0, 0, 0.14]} color="#245a86" r={0.03} glow={0.3} /><Box size={[1.4, 0.5, 0.2]} pos={[0, -1.75, 0]} color="#20262d" r={0.05} /><Lbl t="volume" pos={[-1.2, -0.8, 0.25]} h={0.34} color="#ffffff" />{range(9).map((k) => <Box key={k} size={[0.16, 0.35, 0.05]} pos={[-0.3 + k * 0.24, -0.8, 0.22]} color={k < vol && t > 0 ? BIN : "#4a5a6c"} r={0.02} glow={k < vol && t > 0 ? 0.8 : 0} />)}</group></group>
    {o[2] > 0 && <group position={[0, -0.35, 0]}>{b.split("").map((c, k) => { const x = -6.2 + k * 0.95, on = Math.floor(i / 2) === k && t > 0; return <group key={k}><Tile t={c} pos={[x, 0.85, 0]} w={0.72} on={c === "1" ? 0.9 : 0.15} color={on ? RED : k < 3 ? OCT : k < 8 ? HEX : DEC} />{[0, 1].map((e) => <group key={e}><Bar x={x - 0.2375 + e * 0.475} y={v[k * 2 + e] > 0 ? 0.05 : -0.6} w={0.5} h={0.08} c="#d58bff" glow={v[k * 2 + e] > 0 ? 1 : 0.2} z={0} /></group>)}<Bar x={x} y={-0.275} w={0.07} h={0.65} c="#d58bff" glow={0.6} z={0} />{k > 0 && v[k * 2] !== v[k * 2 - 1] && <Bar x={x - 0.475} y={-0.275} w={0.07} h={0.65} c="#d58bff" glow={0.6} z={0} />}</group>; })}<Lbl t="start" pos={[-5.25, -1.05, 0]} h={0.36} color={OCT} /><Lbl t="device: TV" pos={[-1.45, -1.05, 0]} h={0.36} color={HEX} /><Lbl t="command 16: louder" pos={[3.8, -1.05, 0]} h={0.36} color={DEC} /></group>}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};
// a photo of the night side: black = zeros. It is mixed with a fixed pattern, sent, and mixed again. steps = [the wave is flat, the pattern, on the earth]
const PRN = "1111111101001000000011101100000010011010"; // the pattern of the standard, first 40 bits
const BlackPhoto: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), o = (s.steps as string[]).map((z) => sm(p(z, 26))), W = 23, H = 15, d = 0.182, pic = (i: number) => { const x = i % W, y = Math.floor(i / W), r = Math.hypot(x - 11, y - 7), q = Math.hypot(x - 13.2, y - 5.9); return r < 6.7 && q > 6.7 ? 1 : 0; }, key = (i: number) => (PRN[(i * 7 + Math.floor(i / 40) * 3) % 40] === "1" ? 1 : 0), C = ["#0a0d12", "#e7d9b8"];
  const Pic = ({ X, fn, t, c, k }: { X: number; fn: (i: number) => number; t: string; c: string; k: number }) => (k <= 0 ? null : <group position={[X, 2.5, 0]} scale={k}><Box size={[W * d + 0.2, H * d + 0.2, 0.15]} pos={[0, 0, -0.2]} color="#33414f" r={0.05} />{range(W * H).map((i) => <mesh key={i} position={[((i % W) - (W - 1) / 2) * d, ((H - 1) / 2 - Math.floor(i / W)) * d, 0]}><planeGeometry args={[d * 0.93, d * 0.93]} /><meshBasicMaterial color={C[fn(i)]} toneMapped={false} fog={false} /></mesh>)}<Lbl t={t} pos={[0, 1.8, 0]} h={0.42} color={c} /></group>);
  const row = range(24), bits = row.map((k) => pic(4 * W + 0 + (k % W)) * 0), sc = row.map((k) => (PRN[k] === "1" ? 1 : 0)), u = o[1] > 0.5 ? 1 : 0, lv = u ? sc : bits, w = 0.55, X0 = -6.6;
  return <><group scale={sh}><Pic X={mix(0, -5.2, Math.max(o[1], 0))} fn={pic} t="the photo" c={DEC} k={1} /><Pic X={0} fn={(i) => pic(i) ^ key(i)} t="what flies through space" c={RED} k={o[1]} /><Pic X={5.2} fn={pic} t="on the earth" c={BIN} k={o[2]} />{o[1] > 0 && <Lbl t="⊕" pos={[-2.6, 2.5, 0.2]} h={0.8} color="#ffffff" o={o[1]} />}{o[2] > 0 && <Lbl t="⊕" pos={[2.6, 2.5, 0.2]} h={0.8} color="#ffffff" o={o[2]} />}
    {o[0] > 0 && <><Bar x={0} y={-0.7} w={13.2} h={0.025} c="#5a6b7d" z={-0.2} />{lv.map((b, k) => { const x = X0 + (k + 0.5) * w, y = b ? -0.05 : -1.25, pv = k ? lv[k - 1] : b; return k > ((f - cue(T, (s.steps as string[])[u ? 1 : 0])) / 2) ? null : <group key={k}><Bar x={x} y={y} w={w + 0.08} h={0.1} c={u ? BIN : RED} glow={0.8} z={0} />{pv !== b && <Bar x={x - w / 2} y={-0.65} w={0.09} h={1.2} c={BIN} glow={0.8} z={0} />}</group>; })}</>}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// data mixed with a key by XOR, and mixed again. a1, k1 = bits, steps = [key, sent, key again, back]
const XorStream: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), a = s.msg as string, k = s.code as string, o = s.steps as string[], n = a.length, W = Math.min(1.0, 11.6 / n), X = (i: number) => -3.6 + i * W, x1 = a.split("").map((c, i) => (c === k[i] ? "0" : "1")).join(""), R: [string, string, string, string | null, number][] = [["data", a, "dec", null, 4.1], ["pattern", k, "hex", o[0], 3.05], ["on the cable", x1, "red", o[1], 1.85], ["pattern", k, "hex", o[2], 0.65], ["data again", a, "bin", o[3], -0.55]];
  return <><group scale={sh}>{R.map(([t, b, c, q, y], r) => { const c0 = q ? cue(T, q) : cue(T, "+0.0"); return <group key={r}><Lbl t={t} pos={[-5.7, y, 0]} h={0.46} color={f >= c0 ? CC[c] : OFF} />{b.split("").map((z, i) => (f >= c0 + i * 4 ? <Tile key={i} t={z} pos={[X(i), y, 0]} w={W * 0.85} on={z === "1" ? 0.9 : 0.15} color={z === "1" ? CC[c] : OFF} /> : null))}{(r === 2 || r === 4) && f >= c0 && <Bar x={X(n / 2 - 0.5)} y={y + 0.6} w={n * W} h={0.05} c={SOFT} z={0} />}{(r === 1 || r === 3) && f >= c0 && <Lbl t="⊕" pos={[X(n - 1) + W, y, 0]} h={0.5} color="#ffffff" />}</group>; })}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};
const K = cam(15.8, 1.6, 1.4);
export const LCD3: Record<string, [React.FC<P>, Cam[]]> = { linewave: [LineWave, K], clockdrift: [ClockDrift, K], droopview: [DroopView, K], remotecode: [RemoteCode, K], blackphoto: [BlackPhoto, K], xorstream: [XorStream, K] };
