// Circuits out of boxes (multiplexer, decoder, adder, flip-flop) and gates, drawn like the figure in the exam. The values of all wires come ready from the script (gqlib.py, class Net).
import React, { useMemo } from "react";
import * as THREE from "three";
import { BIN, Ball, Box, Cam, DEC, Lbl, RED, Tile, pop } from "./engine";
import { P, at, cam, col, cue } from "./helpers";
import { Lines } from "./signed";
import { Bar } from "./pulses";
import { Gate, stateAt } from "./gates";
const SOFT = "#9fb0c4", OFF = "#4a5665", W = "#ffffff", cl = (x: number) => Math.max(0, Math.min(1, x));
// the slanted body of a multiplexer in the exam figures
const Trap: React.FC<{ w: number; h: number; d: number; c: string; g: number; z?: number }> = ({ w, h, d, c, g, z = -0.4 }) => { const G = useMemo(() => { const q = new THREE.Shape(); q.moveTo(-w / 2, h / 2); q.lineTo(w / 2, h / 2 - d); q.lineTo(w / 2, -h / 2 + d); q.lineTo(-w / 2, -h / 2); q.closePath(); return new THREE.ExtrudeGeometry(q, { depth: 0.34, bevelEnabled: true, bevelSize: 0.03, bevelThickness: 0.03, bevelSegments: 2 }); }, [w, h, d]); return <mesh geometry={G} position={[0, 0, z]}><meshStandardMaterial color={c} roughness={0.5} emissive={c} emissiveIntensity={g} /></mesh>; };
// bx: [{ n, x, y, w, h, t, tx, ty, th, c, at, mux, pins: [{ x, y, t, s, clk, inv }] }], wr: [{ net, pts, at, off, dots }], tl: [{ net, x, y, t, lx, ly, w, c, at }], gs: [{ k, x, y, s, L, in: [nets], out, c, at }]
// st: [{ at, v: { net: value }, tick, hot: [nets], hl: [boxes] }], dep: { net: steps the signal needs }
const BoxNet: React.FC<P> = ({ T, s }) => {
  const p = at(T), f = T.f, st = (s.st || []) as any[], S0 = stateAt(T, st.length ? st : [{ at: "+0.0", v: {} }]), i = st.length ? S0.i : -1, cur = i < 0 ? { v: {} } : st[i], prv = i <= 0 ? { v: {} } : st[i - 1], t0 = i < 0 ? 0 : f - cue(T, cur.at), dep = s.dep || {}, sh = p("+0.0", 16), O = (e: any) => (e.at ? p(e.at, 16) : sh) * (e.off ? 1 - p(e.off, 12) : 1);
  const V = (n: string): string => { const a = t0 > (dep[n] || 0) * (s.dl || 9) ? cur.v[n] : prv.v[n]; return a == null ? "" : String(a); }, on = (v: string) => v !== "" && /[1-9A-F]/.test(v), hot = new Set<string>(cur.hot || []), tick = cur.tick ? cl(1 - t0 / 22) : 0;
  return <>
    {(s.wr || []).map((w: any, k: number) => { const o = O(w), v = V(w.net), y = on(v), h = hot.has(w.net) && t0 > (dep[w.net] || 0) * (s.dl || 9); return o <= 0.01 ? null : <group key={"w" + k}>{w.pts.slice(1).map((b: number[], j: number) => { const a = w.pts[j]; return <React.Fragment key={j}>{h && <Bar x={(a[0] + b[0]) / 2} y={(a[1] + b[1]) / 2} w={Math.abs(a[0] - b[0]) + 0.26} h={Math.abs(a[1] - b[1]) + 0.26} c={DEC} glow={0.35} z={0.02} o={o * 0.55} />}<Bar x={(a[0] + b[0]) / 2} y={(a[1] + b[1]) / 2} w={Math.abs(a[0] - b[0]) + 0.09} h={Math.abs(a[1] - b[1]) + 0.09} c={y ? BIN : OFF} glow={y ? 1 : 0.1} z={y ? 0.1 : 0.06} o={o} /></React.Fragment>; })}{(w.dots || []).map((d: number[], j: number) => <Ball key={"d" + j} pos={[d[0], d[1], 0.12]} r={0.1} color={y ? BIN : "#7f92a8"} glow={y ? 0.8 : 0} />)}</group>; })}
    {(s.bx || []).map((b: any) => { const o = O(b), q = (cur.hl || []).includes(b.n), ck = b.pins.some((e: any) => e.clk); return o <= 0.01 ? null : <group key={b.n} position={[b.x, b.y, 0]} scale={pop(o)}>
      {q && !b.mux && <Box size={[b.w + 0.2, b.h + 0.2, 0.3]} pos={[0, 0, -0.32]} color={DEC} r={0.14} glow={0.5} />}
      {b.mux ? <Trap w={b.w} h={b.h} d={b.mux} c={b.c ? col(b.c) : "#1b3047"} g={0.1} /> : <Box size={[b.w, b.h, 0.4]} pos={[0, 0, -0.25]} color={b.c ? col(b.c) : "#1b3047"} r={0.12} glow={0.1 + (ck ? 0.9 * tick : 0)} />}
      {b.t && String(b.t).split("\n").map((t: string, j: number, a: string[]) => <Lbl key={j} t={t} pos={[b.tx || 0, (b.ty || 0) + ((a.length - 1) / 2 - j) * (b.th || 0.45) * 1.25, 0.1]} h={b.th || 0.45} color={W} />)}
      {b.pins.map((e: any, j: number) => { const X = e.x - b.x, Y = e.y - b.y, dx = e.s === "l" ? 0.36 : e.s === "r" ? -0.36 : 0, dy = e.s === "b" ? 0.3 : e.s === "t" ? -0.3 : 0; return <group key={j}>{e.clk ? <Lbl t={e.s === "b" ? "△" : "▷"} pos={e.s === "b" ? [X, Y + 0.24, 0.1] : [X + 0.24, Y, 0.1]} h={0.55} color={tick > 0 ? W : SOFT} /> : e.t ? <Lbl t={e.t} pos={[X + dx + (e.t.length > 1 ? Math.sign(dx) * 0.09 * (e.t.length - 1) : 0), Y + dy, 0.1]} h={e.h || 0.46} color={SOFT} /> : null}{e.inv && <Ball pos={[X + (e.s === "l" ? -0.12 : e.s === "r" ? 0.12 : 0), Y, 0.1]} r={0.12} color={RED} glow={0.3} />}</group>; })}
    </group>; })}
    {(s.gs || []).map((g: any, k: number) => { const o = O(g), v = V(g.out); return o <= 0.01 ? null : <Gate key={"g" + k} k={g.k} pos={[g.x, g.y, 0]} s={(g.s || 0.7) * pop(o)} L={g.L ?? 0.3} v={g.in.map((n: string) => +(V(n) || 0))} o={+(v || 0)} c={col(g.c || "bin")} t={g.t} />; })}
    {(s.tl || []).map((e: any, k: number) => { const o = O(e), v = V(e.net), C = col(e.c || "bin"), L = v.length; return o <= 0.01 ? null : <group key={"t" + k}>{!e.bare && <Tile t={v === "" ? "?" : v} w={e.w || (L > 1 ? 0.5 + 0.3 * L : 0.8)} on={on(v) ? 1 : 0.2} color={C} tc={on(v) && e.c ? C : undefined} pos={[e.x, e.y, 0]} s={pop(o)} />}{e.t && <Lbl t={e.t} pos={[e.x + (e.lx ?? -0.85), e.y + (e.ly || 0), 0]} h={e.h || 0.6} color={C} o={o} />}</group>; })}
    {(s.labs || []).map((l: any, k: number) => <Lbl key={"l" + k} t={l.t} pos={[l.x, l.y, 0.25]} h={l.h || 0.45} color={col(l.c || "dec")} o={O(l)} />)}<Lines T={T} s={s} x={0} y={-1.6} /></>;
};
export const BXN: Record<string, [React.FC<P>, Cam[]]> = { boxnet: [BoxNet, cam(15.8, 1.4, 1.2)] };
