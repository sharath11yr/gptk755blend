// GetYr 3D course engine: one studio (lights, floor, camera), real extruded digits, and a clock (`T`) that
// fires every animation on the exact spoken word. In the script a "|" before a word makes a cue.
import React, { useMemo } from "react";
import { interpolate } from "remotion";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { FontLoader } from "three/examples/jsm/loaders/FontLoader.js";
import { TextGeometry } from "three/examples/jsm/geometries/TextGeometry.js";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { RoomEnvironment } from "three/examples/jsm/environments/RoomEnvironment.js";
import fontJson from "./inter600.typeface.json"; // Inter SemiBold, same family as the labels

export type V3 = [number, number, number];
// one colour per number system, in every episode
export const DEC = "#f2b24a", BIN = "#4fd6a8", OCT = "#58a6ff", HEX = "#a98bfa", RED = "#f2606a", WHITE = "#eef2f7", GREY = "#5b6675", BG = "#0b0f15";
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
export const sm = (x: number) => x * x * (3 - 2 * x);
export const mix = (a: number, b: number, t: number) => a + (b - a) * t;

export type Clock = { end: number; b: number; bf: number; f: number; p: (beat: number, cue?: number, len?: number) => number; at: (beat: number, cue?: number) => number };
// early: the first cue of the scene happens at once, so the stage is never empty. eb: the same for the first cue of these beats
export const makeClock = (beats: any[], f: number, early = false, eb: number[] = []): Clock => {
  const k0 = early ? beats.findIndex((b) => b.cues?.length) : -1;
  const starts: number[] = []; let s = 0; for (const b of beats) { starts.push(s); s += b.frames; }
  let b = 0; while (b < beats.length - 1 && f >= starts[b + 1]) b++;
  const at = (k: number, c = 0) => k >= beats.length ? 1e9 : k === k0 && c === 1 ? Math.min(6, starts[k] + beats[k].cues[0]) : c === 1 && beats[k].cues?.length && eb.includes(k) ? starts[k] + Math.min(6, beats[k].cues[0]) : starts[k] + (c === 0 ? 0 : (beats[k].cues?.[c - 1] ?? 1e9));
  return { end: s, b, bf: f - starts[b], f, at, p: (k, c = 0, len = 14) => sm(interpolate(f, [at(k, c), at(k, c) + len], [0, 1], clamp)) };
};
export const pop = (p: number) => p <= 0 ? 0.0001 : p >= 1 ? 1 : 1 + 2.4 * Math.pow(p - 1, 3) + 1.4 * Math.pow(p - 1, 2);

const font = new FontLoader().parse(fontJson as any);
const geos = new Map<string, THREE.BufferGeometry>();
const digitGeo = (t: string, size: number, depth: number) => {
  const k = `${t}|${size}|${depth}`; let g = geos.get(k);
  if (!g) { // laid out letter by letter with a little tracking, so bevels never touch
    const parts: THREE.BufferGeometry[] = []; let x = 0; const D: any = (font as any).data;
    for (const ch of t) { if (ch !== " ") { const q = new TextGeometry(ch, { font, size, depth, curveSegments: 10, bevelEnabled: true, bevelThickness: size * 0.012, bevelSize: size * 0.006, bevelSegments: 2 } as any); q.translate(x, 0, 0); parts.push(q); }
      x += ((D.glyphs[ch] || D.glyphs["?"]).ha * size) / D.resolution + size * 0.012; }
    g = mergeGeometries(parts)!;
    g.computeBoundingBox(); const b = g.boundingBox!; g.translate(-(b.max.x + b.min.x) / 2, -size / 2, -depth / 2); geos.set(k, g); }
  return g;
};
export const D3: React.FC<{ t: string; pos?: V3; size?: number; color?: string; glow?: number; s?: number; depth?: number; rot?: V3 }> = ({ t, pos = [0, 0, 0], size = 1, color = WHITE, glow = 0.35, s = 1, depth, rot }) =>
  s <= 0.001 || !t.trim() ? null : <mesh geometry={digitGeo(t, size, depth ?? size * 0.12)} position={pos} rotation={rot} scale={s} castShadow>
    <meshStandardMaterial color={color} emissive={color} emissiveIntensity={glow} roughness={0.38} metalness={0.2} /></mesh>;

const SUP = "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁱⁿᶠᵉˣˀ", SUPN = "0123456789+−infex?", SUB = "₀₁₂₃₄₅₆₇₈₉", SUBN = "0123456789";
const texs = new Map<string, { t: THREE.Texture; r: number }>();
const textTex = (text: string, color: string, weight: number, mono = false) => {
  const k = `${text}|${color}|${weight}|${mono}`; let e = texs.get(k); if (e) return e;
  const c = document.createElement("canvas"), g = c.getContext("2d", { willReadFrequently: true })!, F = mono ? `500 96px "JetBrains Mono", monospace` : `${weight} 96px Inter, Arial, sans-serif`;
  // small raised and lowered signs come from different fonts, so they are drawn as normal letters: smaller, higher or lower
  const runs: [string, number][] = []; if (!mono && /[⁰¹²³⁴-⁹⁺⁻ⁱⁿᶠᵉˣˀ₀-₉⅛]/.test(text)) for (const ch of text.replace(/⅛/g, "¹⁄₈")) { const a = SUP.indexOf(ch), b = SUB.indexOf(ch), m = a >= 0 ? 1 : b >= 0 ? -1 : 0, q = m > 0 ? SUPN[a] : m < 0 ? SUBN[b] : ch, l = runs[runs.length - 1]; if (l && l[1] === m) l[0] += q; else runs.push([q, m]); }
  const FS = F.replace("96px", "60px"), rw = (r: [string, number]) => { g.font = r[1] ? FS : F; return g.measureText(r[0]).width + (r[1] ? 3 : 0); };
  g.font = F; const w = Math.ceil(runs.length ? runs.reduce((a, r) => a + rw(r), 0) : g.measureText(text).width) + 32; c.width = w; c.height = 136;
  g.font = F; g.fillStyle = color; g.textBaseline = "middle";
  if (runs.length) { g.textAlign = "left"; let x = 16; for (const r of runs) { const d = rw(r); g.fillText(r[0], x, 70 - r[1] * (r[1] > 0 ? 30 : 24)); x += d; } }
  else { g.textAlign = "center"; g.fillText(text, w / 2, 70); }
  const t = new THREE.CanvasTexture(c); t.anisotropy = 8; t.colorSpace = THREE.SRGBColorSpace; e = { t, r: w / 136 }; texs.set(k, e); return e;
};
// flat sharp text; h = line height in scene units
export const Lbl: React.FC<{ t: string; pos: V3; h?: number; color?: string; o?: number; rot?: V3; weight?: number; s?: number; mono?: boolean; left?: boolean }> = ({ t, pos, h = 0.55, color = WHITE, o = 1, rot, weight = 700, s = 1, mono, left }) => {
  if (o <= 0.01 || s <= 0.001) return null; const e = textTex(t, color, weight, mono); if (left) pos = [pos[0] + (h * e.r) / 2, pos[1], pos[2]];
  return <mesh position={pos} rotation={rot} scale={s} renderOrder={5}><planeGeometry args={[h * e.r, h]} /><meshBasicMaterial map={e.t} transparent opacity={o} toneMapped={false} depthWrite={false} fog={false} /></mesh>;
};

const rgeo = (w: number, h: number, d: number, r: number) => { const k = `rb${w}|${h}|${d}|${r}`; let g = geos.get(k); if (!g) { g = new RoundedBoxGeometry(w, h, d, 3, r); geos.set(k, g); } return g; };
export const Box: React.FC<{ pos?: V3; size: V3; color?: string; r?: number; rough?: number; metal?: number; glow?: number; o?: number; rot?: V3; s?: number }> =
  ({ pos = [0, 0, 0], size, color = "#2a3b55", r = 0.08, rough = 0.4, metal = 0.1, glow = 0, o = 1, rot, s = 1 }) => o <= 0.01 || s <= 0.001 ? null :
    <mesh geometry={rgeo(size[0], size[1], size[2], Math.min(r, size[0] / 2.01, size[1] / 2.01, size[2] / 2.01))} position={pos} rotation={rot} scale={s} castShadow={o > 0.6} receiveShadow>
      <meshStandardMaterial color={color} emissive={color} emissiveIntensity={glow} roughness={rough} metalness={metal} transparent={o < 1} opacity={o} /></mesh>;

// a cube carrying a digit. on = lit
export const Tile: React.FC<{ t: string; pos: V3; w?: number; color?: string; on?: number; s?: number; rot?: V3; tc?: string }> = ({ t, pos, w = 1.1, color = BIN, on = 1, s = 1, rot, tc }) => {
  if (s <= 0.001) return null; const lit = on > 0.5;
  return <group position={pos} scale={s} rotation={rot}>
    <Box size={[w, w * 1.22, w * 0.2]} color="#1a212b" r={w * 0.055} rough={0.34} metal={0.55} />
    <Box size={[w * 0.985, w * 1.205, w * 0.02]} pos={[0, 0, w * 0.105]} color="#202935" r={w * 0.05} rough={0.5} metal={0.3} />
    <Box size={[w * 0.5, w * 0.028, w * 0.03]} pos={[0, -w * 0.47, w * 0.118]} color={lit ? color : "#3a4553"} glow={lit ? 0.9 : 0} r={0.01} />
    <D3 t={t} pos={[0, w * 0.045, w * 0.135]} size={w * 0.5} depth={w * 0.03} color={lit ? tc || "#f5f8fc" : "#6c7a8c"} glow={lit ? 0.4 : 0.08} />
  </group>;
};
export const Row: React.FC<{ s: string; y?: number; z?: number; x?: number; w?: number; gap?: number; color?: string; pops?: (i: number) => number; dim0?: boolean; dx?: (i: number) => number }> =
  ({ s, y = 0, z = 0, x = 0, w = 1.1, gap = 0.16, color = BIN, pops = () => 1, dim0 = false, dx = () => 0 }) => <>
    {s.split("").map((c, i) => <Tile key={i} t={c} w={w} color={color} on={dim0 && c === "0" ? 0 : 1} s={pop(pops(i))} pos={[x + (i - (s.length - 1) / 2) * (w + gap) + dx(i), y, z]} />)}</>;

export const Ball: React.FC<{ pos: V3; r?: number; color?: string; glow?: number; s?: number }> = ({ pos, r = 0.4, color = DEC, glow = 0.1, s = 1 }) => s <= 0.001 ? null :
  <mesh position={pos} scale={s} castShadow><sphereGeometry args={[r, 32, 24]} /><meshPhysicalMaterial color={color} emissive={color} emissiveIntensity={glow} roughness={0.26} metalness={0.35} clearcoat={0.4} /></mesh>;

export const Wire: React.FC<{ pts: V3[]; color: string; r?: number; p?: number; glow?: number }> = ({ pts, color, r = 0.05, p = 1, glow = 0.15 }) => {
  const key = JSON.stringify(pts);
  const geo = useMemo(() => new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map((v) => new THREE.Vector3(...v))), 80, r, 10), [key, r]);
  geo.setDrawRange(0, Math.floor(80 * p) * 60); if (p <= 0.01) return null;
  return <mesh geometry={geo} castShadow><meshStandardMaterial color={color} emissive={color} emissiveIntensity={glow} roughness={0.4} /></mesh>;
};
export const along = (pts: V3[], u: number): V3 => { const v = new THREE.CatmullRomCurve3(pts.map((x) => new THREE.Vector3(...x))).getPoint(Math.max(0, Math.min(1, u))); return [v.x, v.y, v.z]; };

// an N-sided wheel with the symbols of a number system painted around it (the "meter")
export const Drum: React.FC<{ v: number; symbols: string; pos: V3; color: string; r?: number; w?: number }> = ({ v, symbols, pos, color, r = 1.45, w = 1.35 }) => {
  const n = symbols.length < 8 ? 10 : symbols.length, a = (Math.PI * 2) / n, ap = r * Math.cos(a / 2), side = 2 * r * Math.sin(a / 2);
  return <group position={pos}><group rotation={[v * a, 0, 0]}>
    <mesh rotation={[a / 2, 0, Math.PI / 2]} castShadow receiveShadow><cylinderGeometry args={[r, r, w, n]} /><meshStandardMaterial color="#171c24" roughness={0.4} metalness={0.35} flatShading /></mesh>
    {Array.from({ length: n }, (_, k) => { const t = -k * a; return <group key={k} rotation={[t, 0, 0]}><Lbl t={symbols[k % symbols.length]} pos={[0, 0, ap + 0.012]} h={side * 1.02} color="#f2f5f9" weight={600} /></group>; })}
  </group>
    {[-1, 1].map((q) => <mesh key={q} position={[q * (w / 2 + 0.03), 0, 0]} rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[r * 1.02, r * 1.02, 0.045, 48]} /><meshStandardMaterial color={color} emissive={color} emissiveIntensity={0.15} roughness={0.35} metalness={0.4} /></mesh>)}
  </group>;
};
// wheels[0] is the units wheel; a wheel only moves while the one to its right rolls over from its last symbol
export const Meter: React.FC<{ total: number; symbols: string; n: number; color: string; pos?: V3 }> = ({ total, symbols, n, color, pos = [0, 0, 0] }) => {
  const base = symbols.length; const vals: number[] = []; let t = total;
  for (let i = 0; i < n; i++) { vals.push(t); const fl = Math.floor(t + 1e-6), fr = Math.max(0, t - fl); t = Math.floor(fl / base) + (fl % base === base - 1 ? fr : 0); }
  const W = 1.5;
  return <group position={pos}>
    {vals.map((v, i) => <Drum key={i} v={v} symbols={symbols} color={color} pos={[((n - 1) / 2 - i) * W, 0, 0]} />)}
    <Box size={[n * W + 0.7, 0.34, 0.5]} pos={[0, 0.86, 1.3]} color="#39434f" r={0.05} metal={0.85} rough={0.32} /><Box size={[n * W + 0.7, 0.34, 0.5]} pos={[0, -0.86, 1.3]} color="#39434f" r={0.05} metal={0.85} rough={0.32} />
    {[-1, 1].map((q) => <Box key={q} size={[0.3, 3.2, 3.0]} pos={[q * (n * W / 2 + 0.24), 0, 0]} color="#39434f" r={0.05} metal={0.85} rough={0.32} />)}
  </group>;
};

export type Cam = [string, number, number, number, number, number, number]; // "beat.cue", position, target
export const Rig: React.FC<{ keys: Cam[]; T: Clock }> = ({ keys, T }) => {
  const { camera } = useThree();
  const ks = keys.map((k) => { const [b, c] = k[0].split(".").map(Number); return { t: T.at(b, c || 0), v: k.slice(1) as number[] }; }).filter((k, i) => i === 0 || k.t < 1e8);
  let v = ks[0].v.slice();
  for (const k of ks.slice(1)) { const u = sm(interpolate(T.f, [k.t - 6, k.t + 44], [0, 1], clamp)); v = v.map((x, i) => mix(x, k.v[i], u)); }
  const push = 1 - Math.min(T.f, 3000) * 0.00001;
  camera.position.set(v[3] + (v[0] - v[3]) * push + Math.sin(T.f / 80) * 0.35, v[1] + Math.sin(T.f / 110) * 0.12, v[4 + 1] + (v[2] - v[5]) * push);
  camera.lookAt(v[3], v[4], v[5]); return null;
};

export const Studio: React.FC<{ floor?: number; acc?: string }> = ({ floor = -3, acc = OCT }) => {
  const { gl, scene } = useThree();
  useMemo(() => { const p = new THREE.PMREMGenerator(gl); scene.environment = p.fromScene(new RoomEnvironment(), 0.04).texture; (scene as any).environmentIntensity = 0.5;
    scene.background = new THREE.Color(BG); scene.fog = new THREE.Fog(BG, 17, 40); }, [gl, scene]);
  return <>
    <hemisphereLight args={["#dfe8f5", "#10151d", 0.55]} />
    <directionalLight position={[5, 11, 9]} intensity={1.75} castShadow shadow-mapSize-width={2048} shadow-mapSize-height={2048} shadow-bias={-0.0004} shadow-normalBias={0.03}
      shadow-camera-left={-14} shadow-camera-right={14} shadow-camera-top={12} shadow-camera-bottom={-12} shadow-camera-far={40} />
    <pointLight position={[-9, 4, -4]} intensity={14} color={acc} distance={26} />
    <pointLight position={[9, 5, -5]} intensity={12} color="#cfdcf0" distance={26} />
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, floor, 0]} receiveShadow><planeGeometry args={[140, 140]} /><meshStandardMaterial color="#10161f" roughness={0.45} metalness={0.4} /></mesh>
  </>;
};
