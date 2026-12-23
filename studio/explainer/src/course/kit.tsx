// Reusable 3D teaching sets, driven from the episode file: ep.sets[scene] = {type, ...}.
// Every time is a "beat.cue" string ("2.1" = first | in beat 2 of the scene; "2" = start of beat 2).
import React from "react";
import { BIN, Ball, Box, Cam, Clock, D3, DEC, GREY, HEX, Lbl, OCT, RED, Row, Tile, V3, WHITE, Wire, mix, pop } from "./engine";
const range = (n: number) => Array.from({ length: n }, (_, i) => i);
const COL: Record<string, string> = { dec: DEC, bin: BIN, oct: OCT, hex: HEX, red: RED, white: WHITE, soft: "#9fb0c4", grey: "#a9b6c6" };
const col = (c?: string) => (c && COL[c]) || c || WHITE;
const at = (T: Clock) => (r?: string, len = 14, delay = 0) => { if (r == null) return 0; const [b, c] = String(r).split(".").map(Number); const t = T.at(b, c || 0) + delay; const x = Math.max(0, Math.min(1, (T.f - t) / len)); return x * x * (3 - 2 * x); };
type S = any; type P = { T: Clock; s: S };
const cam = (z = 15.5, y = 1.1, ty = 0.4, x = 0): Cam[] => [["0.0", x, y, z, x, ty, 0]];

// opening title of a lesson
const Title: React.FC<P> = ({ T, s }) => { const p = at(T), k = s.at || "0.1"; return <><Lbl t="DIGITAL ELECTRONICS" pos={[0, 2.35, 0]} h={0.62} weight={600} color="#8d9bad" o={p("0", 30)} />
    <D3 t={s.text} pos={[0, 0.75, 0]} size={s.size || 1.2} depth={0.15} color="#eef2f7" glow={0.12} /><Box size={[mix(0.01, 9.6, p(k, 26)), 0.045, 0.05]} pos={[0, -0.55, 0.1]} color={BIN} glow={0.9} r={0.01} /><Lbl t={`Lesson ${s.n}`} pos={[0, -1.25, 0.2]} h={0.62} weight={500} color="#b9c4d2" o={p(k, 30)} /></>; };

// digits with their weights, the products, and the sum. take[i] = when digit i is added
const Weights: React.FC<P> = ({ T, s }) => { const p = at(T), d: string[] = s.digits.split(""), pt = d.indexOf("."), n = d.length, ds = d.filter((c) => c !== "."); const L = pt < 0 ? n : pt; const w = s.w || Math.min(1.5, 13.5 / n), st = w * 1.24; const c = col(s.color || "bin"), sup = "⁰¹²³⁴⁵⁶⁷⁸⁹";
  const wt = (k: number) => { const e = L - 1 - k; return e >= 0 ? String(Math.pow(s.base, e)) : String(Math.pow(s.base, e)).length > 6 ? `1/${Math.pow(s.base, -e)}` : String(Math.pow(s.base, e)); }; const pw = (k: number) => { const e = L - 1 - k; return s.base + (e < 0 ? "⁻" : "") + String(Math.abs(e)).split("").map((q) => sup[+q]).join(""); };
  const total = ds.length + (pt < 0 ? 0 : 0.45); let k = -1;
  return <>{d.map((ch, i) => { if (ch === ".") return <Ball key={i} pos={[(L - total / 2 - 0.27) * st + 0.02, 0.35, 0.3]} r={0.17} color={WHITE} glow={0.6} s={pop(p(s.show))} />; k++; const j = k, x = (j + 0.5 - total / 2 + (pt >= 0 && j >= L ? 0.45 : 0)) * st, on = p(s.take?.[j]), zero = ch === "0";
      return <group key={i}><Tile t={ch} w={w} color={c} on={zero ? 0 : 1} pos={[x, 0.9 + (on > 0 && on < 1 ? Math.sin(on * Math.PI) * 0.35 : 0), 0]} s={pop(p(s.show, 12, j * 4))} />
        <Lbl t={wt(j)} pos={[x, 2.45, 0.2]} h={Math.min(0.85, w * 0.62)} color={on > 0.5 && !zero ? DEC : "#9fb0c4"} o={p(s.weights, 12, (ds.length - 1 - j) * (s.slow || 8))} /><Lbl t={pw(j)} pos={[x, 3.4, 0.1]} h={Math.min(0.62, w * 0.5)} color="#8896a8" o={p(s.powers, 12, (ds.length - 1 - j) * 8)} />
        <Lbl t={s.products?.[j] ?? ""} pos={[x, -0.55, 0.3]} h={Math.min(0.62, w * 0.44)} color={zero ? "#8fa1bb" : DEC} o={s.products?.[j] ? on : 0} /></group>; })}
    {s.sum && <Lbl t={s.sum} pos={[0, -1.45, 0.6]} h={s.sum.length > 24 ? 0.68 : 0.85} o={p(s.sumAt)} />}<D3 t={s.total || " "} pos={[0, -2.65, 1.0]} size={0.95} color={col(s.tcolor || "dec")} s={s.total ? pop(p(s.totalAt)) : 0} /></>; };

// balls packed two by two: leftovers become the bits
const Pack: React.FC<P> = ({ T, s }) => { const p = at(T), n: number = s.n, bits = n.toString(2), K = bits.length; const m = (range(K).map((k) => p(s.steps?.[k], 34)));
  // stage k groups balls into bundles of 2^(k+1); a leftover bundle of size 2^k slides down to its own place
  const pos = (i: number): { v: V3; left: number } => { let v: V3 = [((i % 9) - 4) * 1.3, 2.6 - Math.floor(i / 9) * 1.3, 0], left = -1;
    for (let k = 0; k < K; k++) { if (m[k] <= 0) break; const size = 1 << k, whole = Math.floor(n / (2 * size)) * 2 * size, bitOn = (n >> k) & 1; let to: V3; const colX = (K - 1 - k - (K - 1) / 2) * (12.5 / K);
      if (left >= 0) break;
      if (bitOn && i >= whole) { const j = i - whole; const cols = Math.ceil(Math.sqrt(size)); to = [colX + ((j % cols) - (cols - 1) / 2) * 0.62, -1.05 - Math.floor(j / cols) * 0.62, 0.7]; left = k; }
      else { const g = Math.floor(i / (2 * size)), j = i % (2 * size), G = Math.floor(n / (2 * size)); const cols = Math.min(4, 2 * size); const gw = Math.min(3.4, 13 / Math.max(1, G)); to = [(g - (G - 1) / 2) * gw + ((j % cols) - (cols - 1) / 2) * 0.68, 2.5 - Math.floor(j / cols) * 0.68, 0]; }
      v = v.map((x, q) => mix(x, to[q], m[k])) as V3; if (left < 0 && whole <= i) { /* bundle ended */ } }
    return { v, left }; };
  return <>{range(n).map((i) => { const { v, left } = pos(i); const sc = m[0] > 0 ? mix(1, 0.6, m[0]) : 1; return <Ball key={i} pos={v} r={0.5} color={left >= 0 && m[left] > 0.4 ? BIN : "#c9d2de"} glow={0} s={pop(p(s.show, 12, i * 3)) * sc} />; })}
    {range(K).map((k) => { const x = (K - 1 - k - (K - 1) / 2) * (12.5 / K), b = (n >> k) & 1; return <group key={k}><Box size={[12.5 / K - 0.3, 0.12, 2]} pos={[x, -2.95, 0.7]} color="#222b37" s={p(s.steps?.[0], 14)} /><Lbl t={["ones", "twos", "fours", "eights", "sixteens"][k]} pos={[x, -0.25, 0.4]} h={0.5} color="#9fb0c4" o={p(s.steps?.[k], 14)} />{!b && <Lbl t="none left" pos={[x, -1.3, 0.5]} h={0.42} color="#8896a8" o={p(s.steps?.[k], 14, 30)} />}<Tile t={String(b)} w={0.95} color={BIN} on={b} pos={[x, -2.75, 1.9]} s={pop(p(s.steps?.[k], 14, 30))} /></group>; })}</>; };

// repeated division (rows top to bottom), remainders, then read bottom to top
const Ladder: React.FC<P> = ({ T, s }) => { const p = at(T); const rows: [number, number, number][] = []; let q: number = s.n; while (q > 0) { rows.push([q, Math.floor(q / s.base), q % s.base]); q = Math.floor(q / s.base); } const N = rows.length, h = Math.min(1.12, 6.4 / N), top = 3.3, c = col(s.color || "bin"); const sym = (r: number) => r.toString(16).toUpperCase();
  const res = rows.map((r) => sym(r[2])).reverse().join(""), rd = p(s.read, 40), y = (i: number) => top - (i + 0.5) * h; const X = -2.7;
  return <>{rows.map(([a, b, r], i) => { const o = p(s.steps?.[i], 12); return <group key={i}><Lbl t={`${a} ÷ ${s.base}  =  ${b}`} pos={[X - 1.9, y(i), 0.1]} h={h * 0.74} o={o} color={WHITE} /><Lbl t="left over" pos={[X + 1.55, y(i), 0.1]} h={h * 0.42} color="#8896a8" o={o} /><Tile t={sym(r)} w={h * 0.72} color={c} on={r ? 1 : 0} pos={[X + 3.3, y(i), 0.2]} s={pop(p(s.steps?.[i], 12, 8))} />{r > 9 && <Lbl t={`(${r})`} pos={[X + 4.3, y(i), 0.2]} h={h * 0.5} color="#a9b6c6" o={o} />}</group>; })}
    {rd > 0 && <><Wire pts={[[X + 5.0, y(N - 1), 0.3], [X + 5.0, (y(0) + y(N - 1)) / 2, 0.3], [X + 5.0, y(0), 0.3]]} color={DEC} r={0.09} p={rd} glow={0.6} />{rd > 0.95 && <mesh position={[X + 5.0, y(0) + 0.2, 0.3]}><coneGeometry args={[0.26, 0.5, 20]} /><meshStandardMaterial color={DEC} emissive={DEC} emissiveIntensity={0.5} /></mesh>}<Lbl t="read upwards" pos={[X + 6.9, y(N - 1) + 0.1, 0.3]} h={0.55} color={DEC} o={rd} /></>}
    <Row s={res} x={4.95} y={1.3} w={Math.min(1.25, 6.2 / (N * 1.14))} gap={0.1} color={c} dim0 pops={(i) => p(s.result, 12, i * 6)} />{s.note && <Lbl t={s.note} pos={[4.95, 2.7, 0.2]} h={0.6} color={DEC} o={p(s.result, 14, 10)} />}</>; };

// repeated multiplication for the part after the point; read top to bottom
const Frac: React.FC<P> = ({ T, s }) => { const p = at(T); const rows: [string, string, string][] = s.rows, N = rows.length, h = Math.min(1.15, 6 / N), y = (i: number) => 3.1 - (i + 0.5) * h, c = col(s.color || "bin");
  return <>{rows.map(([a, b, d], i) => <group key={i}><Lbl t={`${a} × ${s.base}  =  ${b}`} pos={[-3.9, y(i), 0.1]} h={h * 0.7} o={p(s.steps[i])} /><Tile t={d} w={h * 0.72} color={c} on={d === "0" ? 0 : 1} pos={[0.6, y(i), 0.2]} s={pop(p(s.steps[i], 12, 14))} /></group>)}
    {p(s.read) > 0 && <><Wire pts={[[1.7, y(0), 0.3], [1.7, (y(0) + y(N - 1)) / 2, 0.3], [1.7, y(N - 1), 0.3]]} color={DEC} r={0.09} p={p(s.read, 40)} glow={0.6} />{p(s.read, 40) > 0.95 && <mesh rotation={[Math.PI, 0, 0]} position={[1.7, y(N - 1) - 0.2, 0.3]}><coneGeometry args={[0.26, 0.5, 20]} /><meshStandardMaterial color={DEC} emissive={DEC} emissiveIntensity={0.5} /></mesh>}<Lbl t="read downwards" pos={[3.7, y(0), 0.3]} h={0.55} color={DEC} o={p(s.read)} /></>}
    <D3 t={s.answer} pos={[4.9, 0.3, 0.3]} size={s.asize || 0.95} color={c} s={pop(p(s.result))} /></>; };

// subtract the biggest power each time: a balance of weights
const Subtract: React.FC<P> = ({ T, s }) => { const p = at(T); const W: number[] = s.weights, bits: string = s.bits, st = 13.6 / W.length; let left = s.n; const shown: number[] = [s.n]; W.forEach((w, i) => { if (bits[i] === "1") left -= w; shown.push(left); });
  let cur = 0; W.forEach((_, i) => { if (p(s.steps[i]) > 0.5) cur = i + 1; });
  return <><Lbl t="still to pay" pos={[0, 4.35, 0]} h={0.55} color="#8896a8" o={p(s.show)} /><D3 t={String(shown[cur])} pos={[0, 3.2, 0]} size={1.25} color={DEC} s={pop(p(s.show))} />
    {W.map((w, i) => { const x = (i - (W.length - 1) / 2) * st, u = p(s.steps[i], 18), use = bits[i] === "1"; return <group key={i}><group position={[x, 0.55 - (use ? u * 0.5 : 0), use ? u * 0.9 : 0]}><mesh castShadow scale={pop(p(s.coins, 12, i * 5))}><cylinderGeometry args={[Math.min(0.75, st * 0.43), Math.min(0.75, st * 0.43), 0.28, 40]} /><meshStandardMaterial color={use && u > 0.3 ? BIN : "#5d6a7a"} metalness={0.5} roughness={0.3} /></mesh></group><Lbl t={String(w)} pos={[x, 1.45, 0.3]} h={0.6} color={use && u > 0.5 ? DEC : "#9fb0c4"} o={p(s.coins, 12, i * 5)} /><Tile t={bits[i]} w={Math.min(1.05, st * 0.7)} color={BIN} on={use ? 1 : 0} pos={[x, -1.5, 0.6]} s={pop(p(s.steps[i], 12, 10))} /></group>; })}</>; };

// a real 8-way DIP switch block
const Dip: React.FC<P> = ({ T, s }) => { const p = at(T), bits: string = s.bits, n = bits.length, st = 1.5; const W = range(n).map((i) => Math.pow(2, n - 1 - i));
  return <group position={[0, 0.2, 0]}><group rotation={[0.15, 0, 0]}><Box size={[n * st + 0.8, 3.0, 0.9]} pos={[0, 0, -0.3]} color="#c8202a" r={0.12} rough={0.35} s={pop(p("0", 16))} /><Lbl t="ON" pos={[-(n * st) / 2 + 0.25, 1.18, 0.18]} h={0.42} o={p("0", 16, 8)} />
      {range(n).map((i) => { const x = (i - (n - 1) / 2) * st, on = bits[i] === "1" ? p(s.set, 10, i * 5) : 0; return <group key={i}><Box size={[0.72, 1.6, 0.2]} pos={[x, 0, 0.12]} color="#3a0a0d" r={0.05} o={1} s={p("0", 16)} /><Box size={[0.58, 0.72, 0.5]} pos={[x, mix(-0.4, 0.4, on), 0.36]} color="#f6f8fb" r={0.06} rough={0.4} s={p("0", 16)} /></group>; })}</group>
    {range(n).map((i) => { const x = (i - (n - 1) / 2) * st, b = bits[i] === "1"; return <group key={i}><Lbl t={String(W[i])} pos={[x, 2.45, 0.2]} h={0.62} color={b && p(s.add) > 0.5 ? DEC : "#9fb0c4"} o={p(s.weights, 12, i * 4)} /><Tile t={bits[i]} w={0.85} on={b ? 1 : 0} color={BIN} pos={[x, -2.3, 0.6]} s={pop(p(s.read, 12, i * 5))} /></group>; })}
    <D3 t={s.text} pos={[0, 3.75, 0]} size={0.8} color={DEC} s={pop(p(s.add))} /></group>; };

// 8 LEDs on a green board: a register you can see
const Leds: React.FC<P> = ({ T, s }) => { const p = at(T), bits: string = s.bits, n = bits.length, st = 1.55;
  return <><Box size={[n * st + 1.2, 0.3, 3.0]} pos={[0, -1.2, 0]} color="#17603a" r={0.1} rough={0.5} s={pop(p("0", 16))} />{range(n).map((i) => { const x = (i - (n - 1) / 2) * st, on = bits[i] === "1" ? p(s.on, 10, i * 6) : 0; return <group key={i} scale={p("0", 16)}><mesh castShadow position={[x, -0.55, 0]}><cylinderGeometry args={[0.42, 0.42, 1.0, 28]} /><meshPhysicalMaterial color="#ff5040" emissive="#ff2a1a" emissiveIntensity={on * 1.7} transparent opacity={0.92} roughness={0.12} /></mesh><mesh position={[x, -0.05, 0]}><sphereGeometry args={[0.42, 28, 18]} /><meshPhysicalMaterial color="#ff5040" emissive="#ff2a1a" emissiveIntensity={on * 1.7} roughness={0.12} transparent opacity={0.95} /></mesh><Box size={[0.36, 0.14, 0.7]} pos={[x, -0.98, 1.05]} color="#1b1b1f" r={0.03} /></group>; })}
    {range(n).map((i) => <Tile key={i} t={bits[i]} w={0.95} on={bits[i] === "1" ? 1 : 0} color={BIN} pos={[(i - (n - 1) / 2) * st, 1.35, 0]} s={pop(p(s.on, 10, i * 6))} />)}
    {s.text && <D3 t={s.text} pos={[0, 3.1, 0]} size={0.95} color={DEC} s={pop(p(s.textAt || "0"))} />}</>; };

// a question a student is shy to ask
const Ask: React.FC<P> = ({ T, s }) => { const p = at(T); const q: any[] = s.items, k = Math.min(T.b, q.length - 1), it = q[k]; const L: string[] = it.lines || [];
  return <><Box size={[0.07, 1.0, 0.07]} pos={[-7.0, 3.2, 0]} color={DEC} glow={0.8} r={0.01} s={p(`${k}`, 16)} /><Lbl t={`Question ${k + 1}`} pos={[-5.75, 3.2, 0]} h={0.5} weight={500} color="#8896a8" o={p(`${k}`, 16)} /><Lbl t={it.q} pos={[1.0, 3.2, 0]} h={it.q.length > 36 ? 0.66 : 0.82} o={p(`${k}.1`)} />
    <D3 t={it.a} pos={[0, 1.35, 0.4]} size={it.asize || 0.95} color={col(it.color || "red")} s={pop(p(`${k}.2`))} />{L.map((l, i) => <Lbl key={i} t={l} pos={[0, -0.3 - i * 1.15, 0.4]} h={l.length > 40 ? 0.62 : 0.78} color={i ? "#a9b6c6" : WHITE} o={p(it.at?.[i] || `${k}.2`, 14, 20 + i * 14)} />)}</>; };

// cards: recap, or steps of a method
const Cards: React.FC<P> = ({ T, s }) => { const p = at(T), it: any[] = s.items, n = it.length, w = Math.min(4.6, 16 / n - 0.35); return <>{it.map((c, i) => <group key={i} position={[(i - (n - 1) / 2) * (w + 0.35), 0, 0]} scale={pop(p(c.at, 18))}><Box size={[w, 5.2, 0.4]} pos={[0, 0.7, -0.3]} color="#19202a" r={0.06} metal={0.5} /><Box size={[w, 0.05, 0.44]} pos={[0, 3.2, -0.28]} color={col(c.color)} glow={0.6} /><D3 t={c.big} pos={[0, 1.6, 0.1]} size={c.size || 1.1} color={col(c.color)} />{(c.lines as string[]).map((l, j) => <Lbl key={j} t={l} pos={[0, 0.05 - j * 0.85, 0.1]} h={0.52} color={j ? "#a9b6c6" : WHITE} />)}</group>)}</>; };

// homework: big number(s), and boxes with a question mark
const Home: React.FC<P> = ({ T, s }) => { const p = at(T), it: any[] = s.items; return <>{it.map((x, i) => { const y = 2.5 - i * (it.length > 2 ? 1.9 : 2.5); return <group key={i}><D3 t={x.t} pos={[-3.0, y, 0]} size={0.95} color={col(x.color)} s={pop(p(x.at, 16))} /><Lbl t="=" pos={[2.0, y, 0.1]} h={1.0} o={p(x.at, 14, 8)} /><Tile t="?" w={1.3} color={col(x.to)} pos={[3.8, y, 0]} s={pop(p(x.at, 14, 14))} /><Lbl t={x.label} pos={[5.7, y, 0.1]} h={0.55} color={col(x.to)} o={p(x.at, 14, 14)} /></group>; })}</>; };
const End: React.FC<P> = ({ T }) => { const p = at(T); return <><D3 t="GetYr" pos={[0, 1.6, 0]} size={2.0} color="#e6eefb" glow={0.03} s={pop(p("0", 20))} /><Lbl t="Get Your Roots" pos={[0, -0.1, 0.3]} h={0.95} color={BIN} o={p("0", 40)} /></>; };

// plain big text lines, each landing on its word
const Big: React.FC<P> = ({ T, s }) => { const p = at(T); return <>{(s.items as any[]).map((x, i) => { const off = x.until ? p(x.until, 10) : 0; return x.flat ? <Lbl key={i} t={x.t} pos={[x.x || 0, x.y || 0, 0.3]} h={x.size || 0.8} color={col(x.color)} o={p(x.at) * (1 - off)} /> : <D3 key={i} t={x.t} pos={[x.x || 0, x.y || 0, 0]} size={x.size || 1.2} color={col(x.color)} s={pop(p(x.at)) * (1 - off)} />; })}</>; };

const C: Record<string, [React.FC<P>, Cam[]]> = { title: [Title, [["0.0", -2.2, 1.3, 14.5, 0, 0.6, 0], ["0.1", 0, 1.3, 14.5, 0, 0.6, 0]]], weights: [Weights, cam(15.5, 1.2, 0.35)], pack: [Pack, cam(15.5, 1.4, 0.0)], ladder: [Ladder, cam(15, 1.0, 0.2, 0.4)], frac: [Frac, cam(15, 1.0, 0.3)], subtract: [Subtract, cam(16, 1.4, 0.9)], dip: [Dip, cam(16, 1.0, 0.6)], leds: [Leds, cam(16, 2.6, 0.6)], ask: [Ask, cam(15.5, 0.9, 0.7)], cards: [Cards, cam(16.5, 1.4, 0.4)], home: [Home, cam(15.5, 1.0, 0.5)], end: [End, cam(15, 1.4, 0.5)], big: [Big, cam(15.5, 1.1, 0.5)] };
export const kitSet = (s: S) => { const [K, k] = C[s.type]; return { cam: (s.cam || k) as Cam[], floor: s.floor ?? -3.2, acc: col(s.acc || "bin"), C: ({ T }: { T: Clock }) => <K T={T} s={s} /> }; };
