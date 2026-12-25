// A course Short: 1080x1920, made for the phone (never cut from the long lesson). One example, one stage.
// The question stands on top from the first frame; at ep.ansAt its "?" becomes the answer.
// ep.blocks = what is on the stage (x -4..4, y -3.4..4.2). Every time is "beat.cue", like in the lessons.
import React, { useEffect, useMemo, useState } from "react";
import { AbsoluteFill, Audio, Sequence, continueRender, delayRender, interpolate, staticFile, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import * as THREE from "three";
import "@fontsource/jetbrains-mono/500.css";
import { SANS } from "../theme";
import { BG, BIN, Ball, Box, D3, DEC, Lbl, Meter, OCT, RED, Rig, Studio, Tile, V3, WHITE, makeClock, mix, pop } from "./engine";
import { P, at, col, range } from "./helpers";
import { LcdShow, kitSet } from "./kit";
import { Rib } from "./signals";
const wide = (s: string) => [...s].reduce((a, c) => a + (/[A-Z=+−→]/.test(c) ? 0.7 : /[0-9]/.test(c) ? 0.61 : /[ .,:;'|!()ilj]/.test(c) ? 0.31 : 0.55), 0); // about how wide a text is, in letters heights
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
type B = React.FC<{ T: any; b: any; p: ReturnType<typeof at> }>;
const last = (v: any[], p: any) => { let k = -1; v.forEach((q, i) => { if (p(q[1], 1) > 0) k = i; }); return k; };

const Arrow: React.FC<{ a: number[]; b: number[]; u: number; c: string; w?: number }> = ({ a, b, u, c, w = 0.1 }) => { if (u <= 0.01) return null; const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy), th = Math.atan2(dy, dx), l = Math.max(0.05, (L - 0.3) * u);
  return <group position={[a[0], a[1], 0.05]} rotation={[0, 0, th]}><Box size={[l, w, w]} pos={[l / 2, 0, 0]} color={c} glow={0.6} r={0.02} /><mesh position={[l + 0.14, 0, 0]} rotation={[0, 0, -Math.PI / 2]}><coneGeometry args={[w * 2.1, 0.36, 24]} /><meshStandardMaterial color={c} emissive={c} emissiveIntensity={0.6} /></mesh></group>; };
export const Mark: React.FC<{ ok: boolean; x: number; y: number; s: number; k?: number }> = ({ ok, x, y, s, k = 1 }) => s <= 0.001 ? null : <group position={[x, y, 0.15]} scale={pop(s) * k}>{ok ? <><Box size={[0.42, 0.13, 0.12]} pos={[-0.24, -0.1, 0]} rot={[0, 0, -0.8]} color={BIN} glow={0.6} /><Box size={[0.85, 0.13, 0.12]} pos={[0.16, 0.06, 0]} rot={[0, 0, 0.9]} color={BIN} glow={0.6} /></> : [1, -1].map((q) => <Box key={q} size={[0.85, 0.14, 0.12]} rot={[0, 0, q * 0.785]} color={RED} glow={0.6} />)}</group>;

export const K: Record<string, B> = {
  // digits on tiles. lit = cue per tile, ptr = cue per tile for the pointer, way "r" or "l" + wayAt = the direction, over = [text, cue] above each tile, under = the same below, group = tiles per group + groupAt
  tiles: ({ T, b, p }) => { const d: string[] = Array.isArray(b.t) ? b.t : b.t.split(""), n = d.length, w = b.w || Math.min(1.25, 7.9 / (n * 1.13)), g = b.group ? p(b.groupAt, 20) : 0, c = col(b.c || "bin"), G = b.group || n; const gi = (i: number) => (b.left ? Math.floor(i / G) : -Math.floor((n - 1 - i) / G)), mid = (gi(0) + gi(n - 1)) / 2;
    const X = (i: number) => (b.x || 0) + (i - (n - 1) / 2) * w * 1.13 + (gi(i) - mid) * g * w * 0.42; let k = -1; (b.ptr || []).forEach((q: string, i: number) => { if (q && p(q, 1) > 0) k = i; }); const goneP = p(b.ptrOff, 10), y = b.y || 0, a = b.way === "l" ? n - 1 : 0, z = n - 1 - a;
    return <>{d.map((t, i) => { const on = b.lit ? p(b.lit[i], 8) : 1; return <Tile key={i} t={t} w={w} color={c} on={b.dim && t === "0" ? 0 : on} tc={i === k && goneP < 0.5 ? DEC : b.colors?.[i] ? col(b.colors[i]) : undefined} pos={[X(i), y + (i === k ? 0.1 * (1 - goneP) : 0), 0]} s={pop(p(b.at, 12, i * (b.gap ?? 3))) * (1 - p(b.off, 8))} />; })}
      {k >= 0 && goneP < 1 && <mesh position={[X(k), y + w * (b.over ? 1.75 : 0.98) + Math.sin(T.f / 7) * 0.05, 0.1]} rotation={[0, 0, Math.PI]} scale={1 - goneP}><coneGeometry args={[0.2, 0.36, 24]} /><meshStandardMaterial color={DEC} emissive={DEC} emissiveIntensity={0.6} /></mesh>}
      {b.over && b.over.map((o: any, i: number) => o && <Lbl key={"o" + i} t={o[0]} pos={[X(i), y + w * 1.05, 0.1]} h={w * 0.62} color={o[2] ? col(o[2]) : "#a9b6c6"} o={p(o[1], 12, (b.od || 0) * (n - 1 - i)) * (1 - p(b.off, 8))} />)}{b.under && b.under.map((o: any, i: number) => o && <Lbl key={"u" + i} t={o[0]} pos={[X(i), y - w * 1.02, 0.1]} h={w * 0.6} color={o[2] ? col(o[2]) : DEC} o={p(o[1]) * (1 - p(b.off, 8))} />)}
      {b.group && g > 0 && p(b.off, 8) < 1 && range(Math.ceil(n / G)).map((q) => { const I = range(n).filter((i) => gi(i) === (b.left ? q : -q)); const x0 = X(I[0]), x1 = X(I[I.length - 1]); return <Box key={"g" + q} size={[x1 - x0 + w, 0.07, 0.07]} pos={[(x0 + x1) / 2, y - w * 0.76, 0]} color={OCT} glow={0.6} r={0.02} o={g * (1 - p(b.off, 8))} />; })}
      {b.way && p(b.off, 8) < 1 && <><Arrow a={[X(a) + (a ? 0.3 : -0.3), y - w * 0.95 + (b.wayY || 0)]} b={[X(z) + (a ? -0.3 : 0.3), y - w * 0.95 + (b.wayY || 0)]} u={k >= 0 ? Math.max(0.12, Math.abs(k - a) / Math.max(1, n - 1)) * p(b.wayAt || b.at, 14) : p(b.wayAt || b.at, 40)} c={DEC} w={0.08} /><Lbl t="start" pos={[X(a), y - w * 1.4 + (b.wayY || 0), 0.1]} h={0.5} color={DEC} o={p(b.wayAt || b.at)} /></>}</>; },
  // one big number that changes: v = [[text, cue, colour], ...]
  num: ({ b, p }) => { const k = last(b.v, p); if (k < 0) return null; const [t, c, q] = b.v[k]; const e = p(c, 12); return !t ? null : <D3 t={t} pos={[b.x || 0, b.y || 0, 0.1]} size={Math.min(b.size || 1.9, 7.3 / (0.8 * String(t).length))} color={q ? col(q) : WHITE} s={(k ? 0.75 + 0.25 * pop(e) : pop(e)) * (1 - p(b.off, 8))} />; },
  // flat text that may change: t + at, or v
  txt: ({ b, p }) => { const v = b.v || [[b.t, b.at, b.c]], k = last(v, p); if (k < 0) return null; const [t, c, q] = v[k]; return !t ? null : <Lbl t={t} pos={[b.x || 0, b.y || 0, 0.15]} h={b.h || 0.72} color={q ? col(q) : col(b.c || "white")} mono={b.mono} left={b.left} o={p(c, 10) * (1 - p(b.off, 8))} />; },
  // balls to count: v = [[count, cue, colour], ...]; new balls fly in
  balls: ({ b, p }) => { const C = b.cols || 10, r = b.r || 0.3, g = r * 2.25; let seen = 0; const out: any[] = []; const k = last(b.v, p), gone = 1 - p(b.off, 12); if (k < 0 || gone <= 0.01) return null; const N = b.v[k][0], cc = Math.min(C, b.v[b.v.length - 1][0]);
    b.v.slice(0, k + 1).forEach(([n, c, q, wait]: any, i: number) => { for (let j = seen; j < n; j++) { const u = p(c, 14, (wait || 0) + Math.min(24, (j - seen) * (24 / Math.max(1, n - seen)))), hot = q && b.v[k][1] === c; if (j < N || i < k) out.push(<Ball key={j} pos={[(b.x || 0) + ((b.pair ? j >> 1 : j % C) - (cc - 1) / 2) * g, (b.y || 0) - (b.pair ? j % 2 : Math.floor(j / C)) * g + (1 - u) * 1.2, 0]} r={r} s={(u > 0 ? pop(u) : 0) * gone * (j < N ? 1 : 0)} color={col(hot ? q : b.c || "bin")} />); } seen = Math.max(seen, n); }); return <>{out}</>; },
  // lines of working: items = [{t, at, r (tile on the right), rat, c, x}]
  rows: ({ b, p }) => { const G = b.gap || 1.25; return <>{b.items.map((r: any, i: number) => { const y = (b.y || 0) - i * G; return <group key={i}><Lbl t={r.t} pos={[(b.x ?? (r.r ? -1.1 : 0)), y, 0.1]} h={b.h || 0.82} color={r.c ? col(r.c) : WHITE} o={p(r.at)} />{r.r && <Tile t={r.r} w={b.w || 0.92} pos={[b.rx ?? 2.7, y, 0]} color={col(b.c || "bin")} tc={r.rc ? col(r.rc) : undefined} s={pop(p(r.rat || r.at, 12, r.rat ? 0 : 8))} />}</group>; })}</>; },
  arrow: ({ b, p }) => <Arrow a={b.a} b={b.b} u={p(b.at, b.len || 24) * (p(b.off, 6) > 0 ? 0 : 1)} c={col(b.c || "dec")} w={b.w} />,
  mark: ({ b, p }) => <Mark ok={!!b.ok} x={b.x || 0} y={b.y || 0} s={p(b.at, 14) * (1 - p(b.off, 8))} k={b.big} />,
  plate: ({ b, p }) => <Box size={[b.w, b.h, 0.12]} pos={[b.x || 0, b.y || 0, b.z ?? -0.25]} color={col(b.c || "#182231")} r={0.16} metal={0.3} s={pop(p(b.at, 16))} o={1 - p(b.off, 10)} />,
  // a strip that grows piece by piece: parts = [[length, cue, colour, text], ...], u = size of one
  strip: ({ b, p }) => { const gone = 1 - p(b.off, 12); if (gone <= 0.01) return null; const L = b.parts.reduce((s: number, q: any) => s + q[0], 0) * b.u; let x = (b.x || 0) - L / 2; return <>{b.parts.map(([n, c, q, t]: any, i: number) => { const o = p(c, 18) * gone, w = n * b.u, x0 = x; x += w; return o <= 0 ? null : <group key={i}><Box size={[Math.max(0.05, w * o - 0.04), b.h || 1, 0.7]} pos={[x0 + (w * o) / 2, b.y || 0, 0]} color={col(q)} r={0.05} metal={0.15} /><Lbl t={t} pos={[x0 + w / 2, (b.y || 0) + (w < 0.8 ? (b.h || 1) * (i % 2 ? -0.95 : 0.95) : 0), 0.42]} h={0.62} color={w < 0.8 ? col(q) : "#0b1017"} o={o} /></group>; })}</>; },
  // a voltage cut into k levels; the signal sits on level v and shakes after the cue `noise`
  levels: ({ T, b, p }) => { const W = b.w || 6.4, H = b.h || 4.6, h = H / b.n, y0 = (b.y || 0) - H / 2, x = b.x || 0, o = p(b.at, 16) * (1 - p(b.off, 10)), nz = p(b.noise, 20), A = nz * (b.amp || 0.42), v = y0 + (b.v + (b.real ?? 0.5)) * h; if (o <= 0.01) return null; const pts = range(140).map((i) => { const u = i / 139, t = u * 40 - T.f * 0.5; return [x - W / 2 + u * W, v + A * (Math.sin(t * 1.7) * 0.5 + Math.sin(t * 3.1 + 1) * 0.32 + Math.sin(t * 0.63) * 0.35)] as [number, number]; }); const hit = b.hitAt ? p(b.hitAt) : 0;
    return <group scale={[1, o, 1]}>{range(b.n).map((i) => <group key={i}><Box size={[W, h - 0.05, 0.2]} pos={[x, y0 + (i + 0.5) * h, -0.12]} color={i === b.v ? "#1d5a49" : i === b.hit && hit > 0 ? "#7a2730" : i % 2 ? "#16202e" : "#1b2738"} r={0.02} /><Lbl t={b.names ? b.names[i] : String(i)} pos={[x - W / 2 - 0.42, y0 + (i + 0.5) * h, 0.1]} h={Math.min(0.75, h * 0.95)} color={i === b.v ? BIN : i === b.hit && hit > 0 ? RED : "#a9b6c6"} /></group>)}<Rib pts={pts} w={0.09} color={b.hit != null && hit > 0 ? RED : "#fff"} z={0.15} /></group>; },
  // one light: v = brightness 0..1
  lamp: ({ b, p }) => { const o = p(b.at, 14) * (1 - p(b.off, 8)), v = mix(0, b.v, p(b.on || b.at, 20)); return o <= 0.01 ? null : <><mesh position={[b.x || 0, b.y || 0, 0]} scale={pop(o)}><sphereGeometry args={[b.r || 0.9, 48, 32]} /><meshStandardMaterial color={new THREE.Color(b.c).multiplyScalar(0.12 + 0.88 * v)} emissive={b.c} emissiveIntensity={v * 0.45} roughness={0.35} /></mesh></>; },
  // counting wheels: v = [[number, cue], ...]
  meter: ({ b, p }) => { let n = b.from || 0; b.v.forEach(([q, c]: any) => { n = mix(n, q, p(c, b.len || 16)); }); const o = p(b.at, 14) * (1 - p(b.off, 8)); return o <= 0.01 ? null : <group position={[b.x || 0, b.y || 0, 0]} scale={(b.s || 1) * pop(o)}><Meter total={n} symbols={b.symbols} n={b.n} color={col(b.c || "dec")} /></group>; },
  lcd: ({ b, p }) => <group position={[b.x || 0, (b.y || 0) + 1.6 * (b.s || 0.6), 0]} scale={b.s || 0.6}><LcdShow o={p(b.at, 16) * (1 - p(b.off, 8))} line={p(b.at2, 1) > 0 ? b.line2 : b.line} /></group>,
  // any picture of the lessons, made to fit
  set: ({ T, b, p }) => { const S = useMemo(() => kitSet(b.set), []); const o = p(b.at, 16) * (1 - p(b.off, 10)); return o <= 0.01 ? null : <group position={[b.x || 0, b.y || 0, b.z || 0]} scale={(b.s || 0.55) * pop(o)} rotation={b.rot}><S.C T={T} /></group>; },
};

// spoken words in short pieces, on the frame they are said. words = [[position in the text, frame], ...]
export const pieces = (b: any): [string, number][] => { const t: string = b.say.replace(/\|/g, ""), W: [number, number][] = b.words || []; const out: [string, number][] = []; let from = 0; const tm = (k: number) => { let f = 0; for (const [q, x] of W) { if (q > k + 1) break; f = x; } return f; };
  while (from < t.length) { const L = t.length - from; let to = t.length; if (L > 31) { const w = t.slice(from, from + 32); let m = Math.max(...[". ", "? ", ", ", ": "].map((q) => w.lastIndexOf(q))) + 1; if (m < 11) { const goal = L < 56 ? L / 2 : 30; m = 0; for (let q = 1; q < w.length; q++) if (w[q] === " " && Math.abs(q - goal) < Math.abs(m - goal)) m = q; } to = from + (m || 31); } const q = t.slice(from, to).trim(); if (q) out.push([q, tm(from)]); from = to + 1; } return out; };

export const tallTotal = (ep: any) => ep.beats.reduce((s: number, b: any) => s + (b.frames || 90), 0);
export const TallShort: React.FC<{ ep: any }> = ({ ep }) => { const f = useCurrentFrame(), N = tallTotal(ep);
  const [ready, setReady] = useState(false); const [h] = useState(() => delayRender("fonts"));
  useEffect(() => { Promise.all([...[500, 600, 700].map((w) => `${w} 96px Inter`), '500 96px "JetBrains Mono"'].map((x) => document.fonts.load(x))).then(() => { setReady(true); continueRender(h); }); }, [h]);
  const T = makeClock(ep.beats, f, true), p = at(T), acc = col(ep.acc || "bin"), a = p(ep.ansAt, 12), starts: number[] = []; let s0 = 0; for (const b of ep.beats) { starts.push(s0); s0 += b.frames; }
  const cur = pieces(ep.beats[T.b]).filter(([, k]) => T.bf >= k - 2).pop() || pieces(ep.beats[T.b])[0]; const ask = a > 0.3 ? ep.ans : ep.ask, big = Math.min(132, 960 / Math.max(wide(ep.ans), wide(ep.ask)));
  return <AbsoluteFill style={{ background: BG, fontFamily: SANS }}>
    {ready && <ThreeCanvas width={1080} height={1920} shadows={{ type: THREE.PCFSoftShadowMap } as any} camera={{ fov: 52, near: 0.1, far: 120 }} gl={{ antialias: true, toneMapping: THREE.NeutralToneMapping, toneMappingExposure: 1.15 } as any}>
      <Studio floor={-4.6} acc={acc} /><Rig keys={(ep.cam || [["0.0", 0, 0.7, 15.4, 0, 0, 0]]) as any} T={T} />{ep.blocks.map((b: any, i: number) => { const C = K[b.k]; if (!C) throw new Error("no block " + b.k); return <C key={i} T={T} b={b} p={p} />; })}</ThreeCanvas>}
    <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 450, background: `linear-gradient(180deg, ${BG} 82%, transparent)` }} />
    <div style={{ position: "absolute", left: 50, right: 50, top: 168, textAlign: "center" }}>
      <div style={{ color: "#c9d4e4", fontSize: Math.min(54, 960 / (ep.small.length * 0.53)), fontWeight: 600, marginBottom: 16 }}>{ep.small}</div>
      <div style={{ color: a > 0.3 ? "#4fd6a8" : "#fff", fontSize: big, fontWeight: 700, letterSpacing: -2, lineHeight: 1.1, whiteSpace: "nowrap", transform: `scale(${a > 0 && a < 1 ? 1 + 0.14 * Math.sin(a * Math.PI) : 1})` }}>{ask}</div></div>
    <div style={{ position: "absolute", left: 70, right: 70, top: 1440, display: "flex", justifyContent: "center" }}><div style={{ background: "rgba(13,18,26,.86)", borderRadius: 16, padding: "18px 34px", color: "#f4f7fb", fontSize: 52, fontWeight: 600, textAlign: "center" }}>{cur?.[0]}</div></div>
    <div style={{ position: "absolute", left: 0, right: 0, top: 96, textAlign: "center", color: "#8d9bad", fontSize: 30, fontWeight: 700, letterSpacing: 5 }}>GETYR</div>
    <div style={{ position: "absolute", left: 0, top: 0, height: 8, width: `${(100 * f) / N}%`, background: acc }} />
    <AbsoluteFill style={{ background: BG, opacity: interpolate(f, [N - 8, N - 1], [0, 1], clamp) }} />
    {ep.beats.map((b: any, i: number) => b.audio && <Sequence key={i} from={starts[i]} durationInFrames={b.frames}><Audio src={staticFile(`audio/${b.audio}`)} /></Sequence>)}
  </AbsoluteFill>; };
