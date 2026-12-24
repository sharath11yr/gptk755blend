// Lesson 127: the sequence detector. A game pad with a secret code, and the pattern that slides under the bits until its beginning fits.
import React from "react";
import { BIN, Ball, Box, Cam, DEC, HEX, Lbl, OCT, RED, mix, pop } from "./engine";
import { P, at, cam, cue, range } from "./helpers";
import { Lines, sm } from "./signed";
import { Bar } from "./pulses";
import { Cyl } from "./system";
import { Rows } from "./floors";
const cl = (x: number) => Math.max(0, Math.min(1, x)), SOFT = "#9fb0c4", OFF = "#3a4b5e";
// longest beginning of the pattern that is at the end of the word
const fit = (pat: string[], w: string[]) => { for (let k = Math.min(pat.length, w.length); k > 0; k--) if (range(k).every((i) => pat[i] === w[w.length - k + i])) return k; return 0; };

// a game pad. keys = presses ("UUDDLRLRBA"), go + per or st; shows how much of the code fits. msg = text at the end
const CODE = "UUDDLRLRBA".split(""), SG: Record<string, string> = { U: "▲", D: "▼", L: "◀", R: "▶", B: "B", A: "A" };
const CheatPad: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), ks = (s.pat as string).split(""), times: number[] = []; if (s.st) (s.st as { at: string }[]).forEach((z) => { const g = cue(T, z.at); if (f >= g) times.push(g); }); else { const g = cue(T, s.go), per = s.per || 18; range(Math.min(ks.length, f < g ? 0 : Math.floor((f - g) / per) + 1)).forEach((k) => times.push(g + k * per)); } const k = Math.min(times.length, ks.length), w = k ? f - times[k - 1] : 99, n = fit(CODE, ks.slice(0, k)), pn = fit(CODE, ks.slice(0, Math.max(0, k - 1))), cur = k && w < 12 ? ks[k - 1] : "", won = n === 10, lives = won ? Math.min(30, 3 + Math.floor(w / 1.4)) : 3, lost = k > 0 && n <= pn && w < 26;
  const B = (c: string, x: number, y: number, rd = false) => { const h = cur === c; return <group key={c} position={[x, y, h ? 0.12 : 0.25]}>{rd ? <Cyl pos={[0, 0, 0]} r={0.62} h={0.3} c={h ? "#ff7a5a" : "#b8322a"} rot={[Math.PI / 2, 0, 0]} glow={h ? 1 : 0.15} /> : <Box size={[0.95, 0.95, 0.3]} pos={[0, 0, 0]} color={h ? "#ffb84d" : "#23282f"} r={0.1} glow={h ? 0.9 : 0.05} />}<Lbl t={SG[c]} pos={[0, 0, 0.2]} h={0.45} color="#ffffff" /></group>; };
  return <><group scale={sh}><Box size={[11.4, 4.0, 0.5]} pos={[0, 0.55, -0.3]} color="#c9ced6" r={0.35} /><Box size={[10.8, 3.4, 0.1]} pos={[0, 0.55, 0]} color="#5a626d" r={0.2} />{B("U", -3.4, 1.55)}{B("D", -3.4, -0.35)}{B("L", -4.4, 0.6)}{B("R", -2.4, 0.6)}<Box size={[0.95, 0.95, 0.2]} pos={[-3.4, 0.6, 0.2]} color="#23282f" r={0.05} />{B("B", 2.6, 0.35, true)}{B("A", 4.3, 0.85, true)}{[-0.6, 0.6].map((x) => <Box key={x} size={[0.9, 0.26, 0.2]} pos={[x, 0.3, 0.12]} color="#23282f" r={0.1} />)}
    {CODE.map((c, i) => { const h = i < n; return <group key={i}><Box size={[0.92, 0.92, 0.2]} pos={[-5.2 + i * 1.05, 3.75, 0]} color={h ? "#8a5a10" : "#1b2735"} r={0.08} glow={h ? 0.45 : 0.08} /><Lbl t={SG[c]} pos={[-5.2 + i * 1.05, 3.75, 0.15]} h={0.45} color={h ? "#ffffff" : SOFT} /></group>; })}<Lbl t={`${n} fit`} pos={[6.6, 3.75, 0]} h={0.5} color={won ? BIN : lost ? RED : DEC} /><Lbl t={`lives: ${lives}`} pos={[6.75, 0.55, 0]} h={0.48} color={won ? BIN : SOFT} /><Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};

// raw = the last bits, pat = the pattern. from "go" it slides to the right, one place each "per" frames, until its beginning fits
const SlidePat: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, sh = pop(p("+0.0", 16)), its = s.its as { at: string; raw: string; say?: string; full?: number }[], per = s.per || 30, pt = (s.pat as string).split(""), i = its.reduce((a, z, k) => (f >= cue(T, z.at) ? k : a), 0), it = its[i], g = cue(T, it.at), raw = it.raw.split(""), n = raw.length, need = n - fit(pt, it.full ? raw.slice(1) : raw), st = f < g ? 0 : Math.min(need, Math.max(0, Math.floor((f - g - 20) / per) + 1)), t1 = g + 20 + (st - 1) * per, u = st > 0 ? sm(cl((f - t1) / 14)) : 1, off = st > 0 ? mix(st - 1, st, u) : 0, W = 1.35, x0 = -((Math.max(n + pt.length - 1, 6) - 1) * W) / 2 + 0.6, X = (q: number) => x0 + q * W, done = st >= need && u >= 1, k = n - need;
  return <><group scale={sh}><Lbl t="came in" pos={[x0 - 1.9, 3.1, 0]} h={0.42} color={OCT} />{raw.map((b, q) => { const last = q === n - 1; return <group key={q}><Box size={[1.2, 1.2, 0.25]} pos={[X(q), 3.1, -0.1]} color={last ? "#26456b" : "#1b2735"} r={0.1} glow={last ? 0.35 : 0.1} /><Lbl t={b} pos={[X(q), 3.1, 0.1]} h={0.75} color={OCT} mono /></group>; })}<Lbl t="pattern" pos={[x0 - 1.9, 1.3, 0]} h={0.42} color={DEC} />{pt.map((b, q) => { const pq = q + off, r = Math.round(pq), over = r < n, eq = over && raw[r] === b, sh2 = u >= 1; return <group key={q}><Box size={[1.2, 1.2, 0.25]} pos={[X(pq), 1.3, -0.1]} color={over && sh2 ? (eq ? "#1f5a49" : "#6a2420") : "#3a3118"} r={0.1} glow={over && sh2 ? 0.35 : 0.08} /><Lbl t={b} pos={[X(pq), 1.3, 0.1]} h={0.75} color={over && sh2 ? "#ffffff" : DEC} mono />{over && sh2 && <Lbl t={eq ? "✓" : "✗"} pos={[X(pq), 2.2, 0.1]} h={0.4} color={eq ? BIN : RED} />}</group>; })}<Lbl t={done ? (k ? `${k} still fit → state ${pt.slice(0, k).join("")}` : "nothing fits → start") : "does the beginning fit?"} pos={[0, -0.4, 0]} h={0.6} color={done ? BIN : SOFT} />{it.say && <Lbl t={it.say} pos={[0, 4.45, 0]} h={0.42} color={HEX} />}<Rows T={T} s={s} /></group><Lines T={T} s={s} x={0} y={-2.1} /></>;
};
const K = cam(15.8, 1.6, 1.4);
export const SQD: Record<string, [React.FC<P>, Cam[]]> = { cheatpad: [CheatPad, K], slidepat: [SlidePat, K] };
