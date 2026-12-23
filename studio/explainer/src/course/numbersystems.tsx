// Episode 1 sets. Each set: cam = camera keys ("beat.cue"), C = what is on stage. T.p(beat, cue) goes 0 -> 1 on the spoken word.
import React, { useMemo } from "react";
import * as THREE from "three";
// @ts-ignore
import { espDevkit, lcd1602 } from "../lib3d/models.js";
import { BIN, Ball, Box, Cam, Clock, D3, DEC, GREY, HEX, Lbl, Meter, OCT, RED, Row, Tile, V3, WHITE, Wire, along, mix, pop, sm } from "./engine";

type Set = { cam: Cam[]; C: React.FC<{ T: Clock }>; floor?: number; acc: string };
const range = (n: number) => Array.from({ length: n }, (_, i) => i);
const Tag: React.FC<{ base: string; pos: V3; color: string; o?: number; h?: number }> = ({ base, pos, color, o = 1, h = 0.5 }) => <Lbl t={base} pos={pos} color={color} o={o} h={h} />;
const Weights: React.FC<{ x: number; y: number; w: number; o: (i: number) => number; color?: string; vals?: string[]; z?: number; h?: number }> = ({ x, y, w, o, color = WHITE, vals = ["4", "2", "1"], z = 0.3, h = 0.62 }) =>
  <>{vals.map((v, i) => <Lbl key={i} t={v} pos={[x + (i - (vals.length - 1) / 2) * w, y, z]} h={h} color={color} o={o(i)} />)}</>;

/* ---------- real hardware ---------- */
const MM = 0.1;
export const useBoards = () => useMemo(() => {
  const esp = espDevkit(), lcd = lcd1602(); let panel: any; lcd.root.traverse((o: any) => { if (!panel && o.material?.map && o.geometry?.type === "PlaneGeometry" && o.geometry.parameters.width > 60) panel = o; });
  const c = document.createElement("canvas"); c.width = 1024; c.height = 230; const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  if (panel) panel.material = new THREE.MeshBasicMaterial({ map: tex, toneMapped: false });
  const write = (a: string, b: string) => { const g = c.getContext("2d")!; g.fillStyle = "#2466dd"; g.fillRect(0, 0, 1024, 230); g.fillStyle = "#1f5bc8"; for (let r = 0; r < 2; r++) for (let i = 0; i < 16; i++) g.fillRect(20 + i * 62, 14 + r * 104, 56, 96);
    g.fillStyle = "#f3f9ff"; g.font = "700 88px 'JetBrains Mono', 'DejaVu Sans Mono', monospace"; g.textAlign = "center"; g.textBaseline = "middle"; [a, b].forEach((s, r) => s.split("").forEach((ch, i) => g.fillText(ch, 48 + i * 62, 64 + r * 104))); tex.needsUpdate = true; };
  for (const m of [esp, lcd]) { m.root.scale.setScalar(MM); m.root.traverse((o: any) => { o.castShadow = o.receiveShadow = true; }); }
  return { esp, lcd, write };
}, []);
// LM35 in a TO-92 case, flat face to the viewer. Legs left to right: +VS, OUT, GND
const LM35: React.FC<{ pos: V3; k?: number }> = ({ pos, k = 1 }) => {
  const g = useMemo(() => { const s = new THREE.Shape(); s.moveTo(-0.24, 0); s.lineTo(0.24, 0); s.absarc(0, -0.02, 0.24, 0, -Math.PI, true); const x = new THREE.ExtrudeGeometry(s, { depth: 0.46, bevelEnabled: true, bevelSize: 0.012, bevelThickness: 0.012, bevelSegments: 2, curveSegments: 20 }); x.rotateX(-Math.PI / 2); return x; }, []);
  return <group position={pos} scale={k}>
    <mesh geometry={g} castShadow rotation={[0, Math.PI, 0]} position={[0, 0.5, 0]}><meshPhysicalMaterial color="#1a1c21" roughness={0.45} clearcoat={0.3} /></mesh>
    <Lbl t="LM35" pos={[0, 0.74, 0.262]} h={0.15} color="#d4dbe4" />
    {[-1, 0, 1].map((i) => <mesh key={i} position={[i * 0.127, 0.25, 0.1]} castShadow><boxGeometry args={[0.045, 0.52, 0.045]} /><meshStandardMaterial color="#d5d9dd" metalness={1} roughness={0.25} /></mesh>)}
  </group>;
};
const Chip: React.FC<{ pos: V3; s?: number }> = ({ pos, s = 1 }) => <group position={pos} scale={s}>
  <Box size={[4, 0.5, 4]} color="#1b1e25" r={0.08} rough={0.45} />
  <mesh position={[-1.6, 0.255, -1.6]} rotation={[-Math.PI / 2, 0, 0]}><circleGeometry args={[0.13, 24]} /><meshStandardMaterial color="#4a505c" /></mesh>
  <Lbl t="PROCESSOR" pos={[0, 0.262, 0]} rot={[-Math.PI / 2, 0, 0]} h={0.55} color="#c5cedb" />
  {range(4).map((q) => <group key={q} rotation={[0, (q * Math.PI) / 2, 0]}>{range(12).map((i) => <Box key={i} size={[0.13, 0.07, 0.5]} pos={[-1.65 + i * 0.3, -0.17, 2.2]} color="#dfe3e8" metal={1} rough={0.25} r={0.01} />)}</group>)}
</group>;

/* 0 ---- hook */
const Hook: Set = {
  acc: OCT, floor: 0,
  cam: [["0.0", 0, 7.4, 8.4, 0, 0.3, 0.6], ["0.1", 0, 6.0, 9.4, 0, 0.2, 1.5], ["0.2", 0.6, 4.4, 4.0, 1.1, 0.3, -1.6], ["1.0", 0, 5.2, 9.2, 0, 2.0, -1.5]],
  C: ({ T }) => { const { esp, lcd, write } = useBoards(); write("Temp: 25 C", "Sensor OK");
    const up = T.p(1, 0, 40);
    return <>
      <group position={[0, 0.35, -1.7]}><primitive object={esp.root} /></group>
      <group position={[0, 0.35, 2.4]}><primitive object={lcd.root} /></group>
      <Lbl t="no 2 inside" pos={[-0.6, 2.0, -1.6]} h={0.42} color={RED} o={T.p(0, 2, 20) * (1 - up)} rot={[-0.5, 0, 0]} />
      <Lbl t="no 5 inside" pos={[2.4, 2.0, -1.6]} h={0.42} color={RED} o={T.p(0, 2, 40) * (1 - up)} rot={[-0.5, 0, 0]} />
      <Row s="100110110" y={2.9} z={-1.6} w={0.78} gap={0.1} pops={(i) => Math.max(0, Math.min(1, (T.f - T.at(1, 1) - i * 9) / 12))} dim0 />
      <D3 t="0x136" pos={[-2.1, 4.5, -1.6]} size={0.85} color={HEX} s={pop(T.p(2, 1))} />
      <D3 t="466" pos={[2.3, 4.5, -1.6]} size={0.85} color={OCT} s={pop(T.p(2, 2))} />
    </>; },
};
const Title: Set = {
  acc: BIN, cam: [["0.0", -2.2, 1.3, 14.5, 0, 0.6, 0], ["0.1", 0, 1.3, 14.5, 0, 0.6, 0]],
  C: ({ T }) => <><Lbl t="DIGITAL ELECTRONICS" pos={[0, 2.35, 0]} h={0.62} weight={600} color="#8d9bad" o={T.p(0, 0, 30)} />
    <D3 t="Number Systems" pos={[0, 0.75, 0]} size={1.35} depth={0.16} color="#eef2f7" glow={0.12} s={T.p(0, 0, 30) > 0.2 ? 1 : 0} />
    <Box size={[mix(0.01, 9.6, T.p(0, 1, 26)), 0.045, 0.05]} pos={[0, -0.55, 0.1]} color={BIN} glow={0.9} r={0.01} />
    <Lbl t="Lesson 1" pos={[0, -1.25, 0.2]} h={0.62} weight={500} color="#b9c4d2" o={T.p(0, 1, 30)} /></>,
};
/* 1 ---- twelve balls */
const Quantity: Set = {
  acc: DEC, cam: [["0.0", 0, 4.2, 13, 0, -0.9, 0], ["1.1", 0, 2.4, 14.5, 0, 0.3, 0], ["2.1", 0, 2.6, 17, 0, 0.0, 0]],
  C: ({ T }) => { const a = T.p(2, 1, 24);
    const W: [string, string, string, number, number][] = [["12", "decimal", DEC, 1, 1], ["1100", "binary", BIN, 2, 1], ["14", "octal", OCT, 2, 2], ["C", "hexadecimal", HEX, 2, 3]]; const xs = [-6, -1.7, 2.6, 6.1];
    return <>
      <Box size={[9.6, 0.3, 4.4]} pos={[0, -2.85, 0.4]} color="#222b37" metal={0.5} r={0.06} />
      {range(12).map((i) => { const p = Math.max(0, Math.min(1, (T.f - T.at(0, 1) - i * 5) / 16)); return <Ball key={i} r={0.55} color="#c9d2de" glow={0} s={p > 0 ? 1 : 0} pos={[(i % 6 - 2.5) * 1.42, -2.15 + (1 - p) * (1 - p) * 6 + Math.abs(Math.sin(p * 9)) * (1 - p) * 0.8, i < 6 ? -0.5 : 1.2]} />; })}
      {W.map(([t, n, c, b, q], i) => { const p = T.p(b, q); const x = i === 0 ? mix(0, xs[0], a) : xs[i]; return <group key={i}><D3 t={t} pos={[x, 2.1, 0]} size={i === 0 ? mix(2, 1.45, a) >= 1.99 ? 2 : 1.45 : 1.45} color={c} s={pop(p)} /><Tag base={n} pos={[x, 0.75, 0.2]} color={c} o={i === 0 ? a : p} h={0.58} /></group>; })}
    </>; },
};
/* 2 ---- decimal */
const Hand: React.FC<{ x: number; m: number; p: (i: number) => number }> = ({ x, m, p }) => { const L = [1.7, 2.35, 2.6, 2.3, 1.35];
  return <group position={[x, -2.4, 0]}><Box size={[4.0, 0.1, 1.0]} pos={[0, -0.05, 0]} color="#2a3441" metal={0.5} r={0.03} />{range(5).map((i) => { const u = p(i), h = L[m > 0 ? 4 - i : i] * u; const X = (i - 2) * 0.76; return u <= 0.01 ? null : <group key={i}><mesh castShadow position={[X, h / 2, 0]}><capsuleGeometry args={[0.24, Math.max(0.02, h - 0.4), 10, 24]} /><meshPhysicalMaterial color="#d3dae3" roughness={0.3} metalness={0.3} clearcoat={0.4} /></mesh><Lbl t={String(m > 0 ? 6 + i : 1 + i)} pos={[X, -0.42, 0.55]} h={0.4} weight={600} color={DEC} o={u} /></group>; })}</group>; };
const Decimal: Set = {
  acc: DEC, cam: [["0.0", 0, 1.2, 15.5, 0, 0.2, 0], ["1.0", 0, 0.8, 15.5, 0, 0.1, 0], ["2.0", 2.6, 1.5, 11.5, 0, 0, 0], ["3.0", 0, 1.0, 12.5, 0, -0.1, 0]],
  C: ({ T }) => { const hands = T.p(1, 2, 20), meter = T.b >= 2;
    if (meter) { const total = 6 + T.p(2, 1, 16) + T.p(2, 2, 16) + T.p(2, 3, 16) + T.p(3, 1, 34); return <>
      <Meter total={total} symbols="0123456789" n={3} color={DEC} pos={[0, 0.3, 0]} />
      <Lbl t="1 full round" pos={[-1.7, 3.05, 1.2]} h={0.56} color={DEC} o={T.p(3, 2)} /><Lbl t="0 extra" pos={[2.0, 3.05, 1.2]} h={0.56} color={WHITE} o={T.p(3, 2, 40)} />
    </>; }
    return <>
      {range(10).map((i) => { const p = Math.max(0, Math.min(1, (T.f - T.at(0, 1) - i * 13) / 14)); return <Tile key={i} t={String(i)} w={1.15} color={DEC} s={pop(p)} pos={[(i - 4.5) * 1.42, mix(0.8, 2.9, hands), 0]} />; })}
      <D3 t="10 symbols" pos={[0, -1.4, 0]} size={0.95} color={DEC} s={pop(T.p(0, 2)) * (1 - hands)} />
      {hands > 0 && <group position={[0, (1 - hands) * -4, 1]}><Hand x={-2.2} m={-1} p={(i) => T.p(1, 2, 24 + i * 8)} /><Hand x={2.2} m={1} p={(i) => T.p(1, 2, 60 + i * 8)} /></group>}
    </>; },
};
/* 3 ---- place value */
const Cubes: React.FC<{ n: V3; pos: V3; c?: number; color: string; s?: number }> = ({ n, pos, c = 0.2, color, s = 1 }) => {
  const ref = React.useRef<THREE.InstancedMesh>(null); const N = n[0] * n[1] * n[2];
  React.useLayoutEffect(() => { const m = new THREE.Matrix4(); let k = 0; for (let x = 0; x < n[0]; x++) for (let y = 0; y < n[1]; y++) for (let z = 0; z < n[2]; z++) ref.current!.setMatrixAt(k++, m.makeTranslation((x - (n[0] - 1) / 2) * c, (y + 0.5) * c, (z - (n[2] - 1) / 2) * c)); ref.current!.instanceMatrix.needsUpdate = true; }, [N, c]);
  return <group position={pos} scale={Math.max(s, 0.0001)}><instancedMesh ref={ref} args={[undefined as any, undefined as any, N]} castShadow receiveShadow frustumCulled={false}><boxGeometry args={[c * 0.9, c * 0.9, c * 0.9]} /><meshStandardMaterial color={color} roughness={0.35} emissive={color} emissiveIntensity={0.08} /></instancedMesh></group>; };
const PointRow: React.FC<{ T: Clock }> = ({ T }) => { const X = [-5.6, -3.0, -0.4, 2.8, 5.4], d = "34526", w = ["100", "10", "1", "1/10", "1/100"], q = ["10²", "10¹", "10⁰", "10⁻¹", "10⁻²"]; return <>{X.map((x, i) => <group key={i}><Tile t={d[i]} w={1.9} color={i > 2 ? OCT : DEC} pos={[x, 0.3, 0]} s={pop(T.p(5, 1, 12 + i * 3))} /><Lbl t={w[i]} pos={[x, 2.2, 0.2]} h={0.8} color={i > 2 ? OCT : "#a9b6c6"} o={i > 2 ? T.p(5, 2, 14 + (i - 3) * 40) : T.p(5, 1, 24)} /><Lbl t={q[i]} pos={[x, 3.3, 0.2]} h={0.66} color="#8896a8" o={i > 2 ? T.p(5, 3, 14 + (i - 3) * 30) : T.p(5, 1, 24)} /></group>)}<Ball pos={[1.2, -0.6, 0.2]} r={0.17} color={WHITE} glow={0.6} s={pop(T.p(5, 1, 20))} /></>; };
const Place: Set = {
  acc: DEC, cam: [["0.0", 0, 1.4, 14, 0, 0.8, 0], ["1.1", 2.4, 2.2, 14.5, 2.2, 0.2, 0], ["1.2", 0.6, 2.2, 14.5, 0.5, 0.2, 0], ["1.3", -1.2, 2.6, 15.5, -0.8, 0.3, 0], ["2.0", 0, 2.0, 16, 0, 0.4, 0], ["3.1", 1.6, 1.7, 15.5, 1.4, 0.0, 0], ["4.0", 0, 2.0, 17.5, 0, 0.1, 0], ["5.0", 0, 1.0, 15, 0, 0.6, 0]],
  C: ({ T }) => { if (T.b === 5) return <PointRow T={T} />; const X = [-4.6, 0, 4.6], c3 = ["#e58a5a", DEC, "#d8dee7"], S = 0.21;
    return <>
      {"345".split("").map((d, i) => <D3 key={i} t={d} pos={[mix((i - 1) * 1.5, X[i], T.p(1, 0, 30)), 2.6, 0]} size={1.7} color={c3[i]} s={pop(T.p(0, 1))} />)}
      {range(5).map((i) => <Cubes key={i} n={[1, 1, 1]} c={S * 1.6} color={c3[2]} pos={[X[2] - 1.2 + i * 0.6, -3, 0.6]} s={pop(T.p(1, 1, 10 + i * 6))} />)}
      {range(4).map((i) => <Cubes key={i} n={[1, 10, 1]} c={S} color={c3[1]} pos={[X[1] - 0.75 + i * 0.5, -3, 0.4]} s={pop(T.p(1, 2, 10 + i * 6))} />)}
      {range(3).map((i) => <Cubes key={i} n={[10, 10, 1]} c={S} color={c3[0]} pos={[X[0] - 0.5 + i * 0.55, -3, 0.9 - i * 0.65]} s={pop(T.p(1, 3, 10 + i * 8))} />)}
      {[["hundreds", 1, 3], ["tens", 1, 2], ["units", 1, 1]].map(([t, b, q]: any, i) => <Lbl key={i} t={t} pos={[X[i], 1.25, 0.2]} h={0.62} color={c3[i]} o={T.p(b, q) * (1 - T.p(2, 1))} />)}
      {["100", "10", "1"].map((t, i) => <Lbl key={i} t={`× ${t}`} pos={[X[i], 1.3, 0.2]} h={0.8} color={WHITE} o={T.p(2, 1, 20 + (2 - i) * 14)} />)}
      {["10²", "10¹", "10⁰"].map((t, i) => <Lbl key={i} t={t} pos={[X[i] + 1.75, 3.55, 0.2]} h={0.85} color="#9fb0c4" o={T.p(2, 2, 16 + (2 - i) * 24)} />)}
      <Lbl t="10⁰ = 1" pos={[X[2], 0.2, 0.6]} h={0.95} color="#9fb0c4" o={T.p(3, 2) * (1 - T.p(4, 0))} />
      <Lbl t="base 10" pos={[0, 4.75, 0]} h={0.95} color={DEC} o={T.p(4, 1)} />
    </>; },
};
/* 4 ---- transistors, levels and noise */
const noise = (n: number) => Math.sin(n * 1.7) * 0.5 + Math.sin(n * 3.1 + 1) * 0.3 + Math.sin(n * 5.3 + 2) * 0.2;
const Trace: React.FC<{ y: (age: number) => number; x0: number; x1: number; color: string }> = ({ y, x0, x1, color }) => { const n = 150;
  return <>{range(n).map((i) => { const a = y(n - i), b = y(n - i - 1), dx = (x1 - x0) / n, L = Math.hypot(dx, b - a); return <mesh key={i} position={[x0 + (i + 0.5) * dx, (a + b) / 2, 0.55]} rotation={[0, 0, Math.atan2(b - a, dx)]}><boxGeometry args={[L + 0.03, 0.09, 0.09]} /><meshBasicMaterial color={color} toneMapped={false} /></mesh>; })}</>; };
const Switch: Set = {
  acc: BIN, cam: [["0.0", 0, 5.5, 10, 0, -1.6, 0], ["0.2", 0, 1.4, 13, 0, -0.2, 0], ["2.0", 0, 1.0, 15, 0, 0.3, 0], ["2.1", -1.5, 1.2, 14.5, -0.3, 0.4, 0], ["4.0", 0, 0.8, 15, 0, 0.4, 0], ["5.0", 0, 0.8, 14, 0, 0.2, 0]],
  C: ({ T }) => {
    if (T.b < 2) { const sw = T.p(0, 2, 20), on = T.p(1, 1, 10) * (1 - T.p(1, 2, 10)), col = on > 0.5 ? BIN : GREY;
      const k = 1 - T.p(0, 2, 24); const pts: V3[] = [[-5.4, -0.8, 0], [-1.6, -0.8, 0]], pts2: V3[] = [[1.5, -0.8, 0], [5.2, -0.8, 0]];
      return <>{k > 0.01 && <group position={[0, -2.2, 0]} rotation={[0, 0.5, 0]} scale={k}><Chip pos={[0, 0, 0]} s={1.2} />
          {T.p(0, 1) > 0 && range(60).map((i) => { const a = (i * 137.5 * Math.PI) / 180, r = 0.28 * Math.sqrt(i); return <Box key={i} size={[0.12, 0.12, 0.12]} r={0.02} pos={[Math.cos(a) * r, 0.42 + T.p(0, 1, 40) * (0.6 + 0.25 * Math.sin(T.f / 12 + i)), Math.sin(a) * r]} color={(i * 7 + Math.floor(T.f / 14)) % 3 ? BIN : GREY} glow={0.6} />; })}</group>}
        {sw > 0 && <group scale={sw}>
          <Wire pts={pts} color={BIN} r={0.09} glow={0.5} /><Wire pts={pts2} color={col} r={0.09} glow={on * 0.8} />
          <Ball pos={[-1.5, -0.8, 0]} r={0.26} color="#d9dee6" /><Ball pos={[1.5, -0.8, 0]} r={0.26} color="#d9dee6" />
          <group position={[-1.5, -0.8, 0]} rotation={[0, 0, mix(0.42, 0, on)]}><Box size={[3.0, 0.2, 0.3]} pos={[1.5, 0, 0]} color="#e3e8ef" metal={0.7} rough={0.3} r={0.09} /></group>
          {on > 0.5 && range(7).map((i) => { const u = ((T.f / 60 + i / 7) % 1); return <Ball key={i} pos={[mix(-5.4, 5.0, u), -0.8, 0.12]} r={0.15} color="#fff6b0" glow={1.4} />; })}
          <group position={[5.7, 0.1, 0]}><mesh><sphereGeometry args={[0.85, 32, 24]} /><meshPhysicalMaterial color={on > 0.5 ? "#fff0a0" : "#8ea0b8"} emissive="#ffd84a" emissiveIntensity={on * 1.6} transparent opacity={mix(0.45, 0.95, on)} roughness={0.05} /></mesh>
            <mesh position={[0, -0.95, 0]}><cylinderGeometry args={[0.4, 0.36, 0.6, 24]} /><meshStandardMaterial color="#cfd5dc" metalness={1} roughness={0.3} /></mesh>{on > 0.01 && <pointLight position={[0, 0, 1.4]} intensity={on * 40} color="#ffd84a" distance={10} />}</group>
          <D3 t="1" pos={[0, 2.7, 0]} size={1.5} color={BIN} s={pop(T.p(1, 1)) * (1 - T.p(1, 2, 8))} /><D3 t="0" pos={[0, 2.7, 0]} size={1.5} color="#9db0cc" s={pop(T.p(1, 2))} />
          <Lbl t={T.p(1, 2) > 0.5 ? "OFF: no current" : "ON: current flows"} pos={[0, 1.4, 0.2]} h={0.66} o={T.p(1, 1)} />
        </group>}</>; }
    const two = T.p(4, 0, 24), H = 5.0, y0 = -2.1; // panel spans 0 V to 3.3 V
    const nz = T.b === 3 ? T.p(3, 1, 20) : T.b === 4 ? T.p(4, 3, 20) : T.b >= 5 ? 0.6 : 0;
    const centre = T.b < 4 ? 0.55 : 0.88, amp = 0.075; // 0.55 = middle of level 5 of ten
    const val = (age: number) => { const t = T.f - age * 0.6; const start = T.b === 3 ? T.at(3, 1) : T.b === 4 ? T.at(4, 3) : -1e9; const k = t < start ? 0 : nz; const up = T.b === 3 ? 0.085 * sm(Math.max(0, Math.min(1, (t - T.at(3, 2) + 8) / 16))) : 0; return y0 + H * (centre + up + k * amp * noise(t / 4)); };
    const wrong = T.b === 3 && T.p(3, 2) > 0.3, shown = T.b < 4 ? (wrong ? "6" : "5") : "1";
    if (T.b === 5) return <>
      <Tile t="0" w={2.3} color={BIN} pos={[-2.0, 0.7, 0]} s={pop(T.p(5, 1, 14))} rot={[0, 0.25, 0]} /><Tile t="1" w={2.3} color={BIN} pos={[2.0, 0.7, 0]} s={pop(T.p(5, 1, 26))} rot={[0, -0.25, 0]} />
      <Lbl t="1 bit = one 0 or one 1" pos={[0, -1.6, 0.6]} h={0.85} color={BIN} o={T.p(5, 2)} /></>;
    return <>
      <Box size={[9.6, H + 0.5, 0.2]} pos={[-1.2, y0 + H / 2, -0.25]} color="#151b24" r={0.1} />
      {range(10).map((i) => { const p = Math.max(0, Math.min(1, (T.f - T.at(2, 1) - i * 5) / 10)) * (1 - two); return <group key={i}><Box size={[9.2, H / 10 - 0.06, 0.16]} pos={[-1.2, y0 + (i + 0.5) * H / 10, 0]} color={i === 5 ? DEC : i === 6 && wrong ? RED : i % 2 ? "#2b3644" : "#232d39"} o={p} glow={i === 5 ? 0.25 : 0.05} r={0.03} /><Lbl t={String(i)} pos={[-6.35, y0 + (i + 0.5) * H / 10, 0.2]} h={0.52} o={p} color={i === 5 ? DEC : WHITE} /></group>; })}
      <Box size={[9.2, H * 0.25, 0.16]} pos={[-1.2, y0 + H * 0.125, 0]} color="#465466" o={T.p(4, 1)} /><Lbl t="0" pos={[-6.5, y0 + H * 0.125, 0.2]} h={1.1} o={T.p(4, 1)} />
      <Box size={[9.2, H * 0.25, 0.16]} pos={[-1.2, y0 + H * 0.875, 0]} color={BIN} glow={0.15} o={T.p(4, 2)} /><Lbl t="1" pos={[-6.5, y0 + H * 0.875, 0.2]} h={1.1} o={T.p(4, 2)} color={BIN} />
      <Lbl t="empty gap" pos={[-1.2, y0 + H * 0.5, 0.2]} h={0.6} o={T.p(4, 2, 40) * 0.8} color="#8896a8" />
      <Lbl t="3.3 V" pos={[4.35, y0 + H, 0.2]} h={0.5} color="#9fb0c4" /><Lbl t="0 V" pos={[4.2, y0, 0.2]} h={0.5} color="#9fb0c4" />
      {(T.b === 2 ? T.p(2, 1) > 0.9 : T.b === 3 || T.p(4, 2) > 0.5) && <Trace y={val} x0={-5.7} x1={3.3} color={wrong ? "#ff9a9a" : "#ffffff"} />}
      <Lbl t="chip reads" pos={[6.2, 2.4, 0.2]} h={0.56} color="#a9b6c6" o={T.b === 4 ? T.p(4, 2) : T.p(2, 1, 60)} />
      <D3 t={shown} pos={[6.2, 0.9, 0]} size={1.8} color={wrong && shown !== "5" ? RED : T.b === 4 ? BIN : DEC} s={T.b === 4 ? pop(T.p(4, 2)) : pop(T.p(2, 1, 60))} />
    </>; },
};
/* 5 ---- binary */
const Bulb: React.FC<{ pos: V3; on: number; s: number }> = ({ pos, on, s }) => s <= 0.001 ? null : <group position={pos} scale={s}><mesh castShadow><sphereGeometry args={[0.72, 32, 24]} /><meshPhysicalMaterial color={on > 0.5 ? "#e6ffb0" : "#7d90ab"} emissive={BIN} emissiveIntensity={on * 1.2} roughness={0.08} clearcoat={1} /></mesh><mesh position={[0, -0.78, 0]}><cylinderGeometry args={[0.36, 0.32, 0.5, 24]} /><meshStandardMaterial color="#cfd5dc" metalness={1} roughness={0.3} /></mesh></group>;
const Binary: Set = {
  acc: BIN, cam: [["0.0", 2.4, 1.5, 11.5, 0, 0.1, 0], ["1.0", 0, 1.1, 13, 0, 0.3, 0], ["2.0", 0, 1.2, 15, 0, 0.4, 0], ["4.0", 0, 1.2, 15.5, 0, 0.6, 0]],
  C: ({ T }) => {
    if (T.b < 2) { const v = T.p(0, 2, 22) + T.p(1, 1, 26) + T.p(1, 3, 22) + T.p(1, 4, 34); const means = T.p(1, 4) > 0.5 ? "= 4" : T.p(1, 3) > 0.5 ? "= 3" : T.p(1, 2) > 0 ? "= 2" : "";
      return <><Meter total={v} symbols="01" n={3} color={BIN} pos={[-1.0, 0.3, 0]} />{means && <D3 t={means} pos={[3.9, 0.3, 0.8]} size={1.2} color={DEC} s={pop(means === "= 2" ? T.p(1, 2) : 1)} />}</>; }
    if (T.b >= 4) return <><Lbl t="MSB" pos={[-5.08, -0.35, 0.3]} h={0.75} color={BIN} o={T.p(5, 1)} /><Lbl t="LSB" pos={[5.08, -0.35, 0.3]} h={0.75} color={BIN} o={T.p(5, 2)} /><Row s="11111111" w={1.25} gap={0.2} y={1.0} pops={(i) => Math.max(0, Math.min(1, (T.f - T.at(4, 1) - i * 5) / 12))} />
      <Weights vals={["128", "64", "32", "16", "8", "4", "2", "1"]} x={0} w={1.45} y={2.35} o={(i) => T.p(4, 1, 40 + i * 4)} h={0.55} color="#9fb0c4" /><D3 t="255" pos={[0, -1.3, 0.4]} size={1.5} color={DEC} s={pop(T.p(4, 2))} /></>;
    const X = [-4.2, -1.4, 1.4, 4.2], W = ["8", "4", "2", "1"], order = [4, 3, 2, 1], bits = "1101", q = [2, 3, 0, 4];
    return <>{X.map((x, i) => { const shown = T.p(2, order[i]), on = T.b === 3 && bits[i] === "1" ? T.p(3, q[i]) : 0; return <group key={i}>
        <Bulb pos={[x, 1.0, 0]} on={on} s={pop(shown)} /><Lbl t={W[i]} pos={[x, 2.9, 0.2]} h={1.15} color={on > 0.5 ? DEC : "#9fb0c4"} o={shown} />
        <Lbl t={["2³", "2²", "2¹", "2⁰"][i]} pos={[x, 4.0, 0]} h={0.6} color="#8896a8" o={shown} /><Tile t={bits[i]} w={1.05} pos={[x, -0.95, 0.5]} color={BIN} on={bits[i] === "1" ? 1 : 0} s={pop(T.p(3, 1, 12 + i * 8))} /></group>; })}
      <D3 t="8 + 4 + 1" pos={[-1.2, -2.35, 1.4]} size={0.7} color={WHITE} s={pop(T.p(3, 4, 20))} /><D3 t="= 13" pos={[2.7, -2.35, 1.4]} size={0.8} color={DEC} s={pop(T.p(3, 5))} /></>; },
};
/* 6 ---- octal */
const Frame3: React.FC<{ x: number; y: number; w: number; h: number; color: string; o: number }> = ({ x, y, w, h, color, o }) => o <= 0.01 ? null : <>{[[0, h / 2, w, 0.08], [0, -h / 2, w, 0.08], [-w / 2, 0, 0.08, h], [w / 2, 0, 0.08, h]].map((a, i) => <Box key={i} size={[a[2] + 0.04, a[3] + 0.04, 0.12]} pos={[x + a[0], y + a[1], 0.35]} color={color} glow={0.6} o={o} r={0.03} />)}</>;
const Octal: Set = {
  acc: OCT, cam: [["0.0", 0, 1.0, 14.5, 0, 0.3, 0], ["1.1", 0, 1.4, 15.5, 0, 0.3, 0], ["2.0", 0, 0.8, 16, 0, 0.5, 0], ["3.0", 0, 1.0, 14.5, 0, 0.4, 0], ["4.0", 0, 1.0, 15.5, 0, 0.5, 0], ["5.0", 0, 1.0, 14, 0, 0.4, 0], ["6.0", 0, 1.0, 16, 0, 0.5, 0], ["7.0", 0, 1.0, 15, 0, 0.5, 0]],
  C: ({ T }) => { const g = T.b === 0 ? 0 : T.b === 1 ? T.p(1, 1, 26) : 1; const off = (i: number) => (Math.floor(i / 3) - 1) * 0.75 * g;
    if (T.b < 2) return <><Row s="110111101" w={1.15} gap={0.14} y={0.9} dx={off} dim0 pops={(i) => Math.max(0, Math.min(1, (T.f - T.at(0, 1) - i * 7) / 12))} />
      <Lbl t="1 1 0 1 0 1 1 1 1 ?" pos={[0, -1.1, 0.3]} h={0.95} color={RED} o={T.p(0, 2) * (1 - T.p(1, 0))} />
      {[0, 1, 2].map((k) => <Frame3 key={k} x={(k - 1) * (3 * 1.29 + 0.75)} y={0.9} w={4.2} h={1.75} color={OCT} o={T.p(1, 1, 30 + k * 10)} />)}
      <Lbl t="groups of 3" pos={[0, -1.1, 0.3]} h={0.95} color={OCT} o={T.p(1, 1, 50)} /></>;
    if (T.b === 2) return <>{range(8).map((i) => { const x = (i % 4 - 1.5) * 3.9, y = i < 4 ? 2.3 : -0.9; const p = Math.max(0, Math.min(1, (T.f - T.at(2, 1) - i * 9) / 12)); return <group key={i}><Row s={i.toString(2).padStart(3, "0")} w={0.86} gap={0.08} x={x} y={y} dim0 pops={() => p} /><D3 t={String(i)} pos={[x, y - 1.25, 0.3]} size={0.95} color={OCT} s={pop(T.p(2, 2, 14 + i * 3))} /></group>; })}</>;
    if (T.b === 3) { const R = 2.55; return <><group position={[0, 0.75, 0]}>
        <mesh rotation={[Math.PI / 2, Math.PI / 8, 0]} castShadow><cylinderGeometry args={[1.95, 1.95, 0.35, 8]} /><meshStandardMaterial color="#1c242f" metalness={0.6} roughness={0.35} flatShading /></mesh>
        {range(8).map((i) => { const a = Math.PI / 2 - (i * Math.PI) / 4, p = T.p(3, 1, 14 + i * 6), ap = 1.95 * Math.cos(Math.PI / 8), side = 2 * 1.95 * Math.sin(Math.PI / 8); return <group key={i}><Box size={[side * p + 0.01, 0.07, 0.4]} pos={[Math.cos(a) * ap, Math.sin(a) * ap, 0]} rot={[0, 0, a + Math.PI / 2]} color={OCT} glow={0.8} r={0.01} /><Tile t={String(i)} w={0.92} color={OCT} pos={[Math.cos(a) * (R + 0.12), Math.sin(a) * (R + 0.02), 0.1]} s={pop(p)} /></group>; })}
        <Lbl t="8 sides" pos={[0, 0.3, 0.2]} h={0.55} weight={600} o={T.p(3, 1)} /><Lbl t="8 symbols" pos={[0, -0.35, 0.2]} h={0.55} weight={600} color={OCT} o={T.p(3, 1, 50)} /></group>
        {["8", "9"].map((t, i) => <group key={t}><Tile t={t} w={1.5} on={0} pos={[i ? 6.0 : -6.0, 0.9, 0]} s={pop(T.p(3, 2))} /><Box size={[2.1, 0.07, 0.07]} rot={[0, 0, 0.88]} pos={[i ? 6.0 : -6.0, 0.9, 0.35]} color={RED} glow={0.8} r={0.01} s={T.p(3, 2, 24)} /></group>)}</>; }
    if (T.b === 4) { const GX = 4.75, res: any = [["6", 2, 3], ["7", 4, 5], ["5", 6, 7]]; const sums = ["4 + 2", "4 + 2 + 1", "4 + 1"]; return <>
      <Row s="110111101" w={1.15} gap={0.14} y={1.5} dx={(i) => (Math.floor(i / 3) - 1) * 0.88} dim0 />
      {res.map((r: any, k: number) => <group key={k}><Frame3 x={(k - 1) * GX} y={1.5} w={4.2} h={1.75} color={OCT} o={Math.max(0.25, T.p(4, r[1]))} /><Weights x={(k - 1) * GX} w={1.29} y={2.95} o={(i) => T.p(4, 1, 12 + i * 16)} color={"#9fb0c4"} />
        <Lbl t={sums[k]} pos={[(k - 1) * GX, 0.15, 0.3]} h={0.72} o={T.p(4, r[1] )} /><D3 t={["6", "7", "5"][k]} pos={[mix((k - 1) * GX, (k - 1) * 1.35, T.p(4, 8, 24)), -1.45, 0.5]} size={1.5} color={OCT} s={pop(T.p(4, [3, 5, 7][k] === 3 ? 3 : [3, 5, 7][k]))} /></group>)}</>; }
    if (T.b === 5) return <>{["2", "6"].map((d, k) => { const x = k ? 2.7 : -2.7; return <group key={k}><D3 t={d} pos={[x, 2.5, 0]} size={1.7} color={OCT} s={pop(T.p(5, 1, 14 + k * 8))} /><Wire pts={[[x, 1.4, 0], [x, 0.9, 0], [x, 0.45, 0]]} color={OCT} r={0.07} p={T.p(5, 2 + k)} glow={0.6} /><Row s={k ? "110" : "010"} x={x} y={-0.65} w={1.45} gap={0.12} dim0 pops={(i) => T.p(5, 2 + k, 14 + i * 10)} /></group>; })}</>;
    if (T.b === 6) { const bad = T.p(6, 3, 14) , ok = T.p(6, 1); const w = 1.2, st = w + 0.14;
      return <group>
        <group position={[mix(0, -4.0, bad), 0, 0]} scale={mix(1, 0.86, bad)}><Row s="10110" w={w} gap={0.14} y={1.4} dim0 dx={(i) => (i < 2 ? -0.35 : 0.35) * ok} pops={(i) => T.p(6, 0, 14 + i * 4)} /><Tile t="0" w={w} color={WHITE} pos={[-3 * st - 0.35, 1.4, 0]} s={pop(T.p(6, 2))} on={1} />
          <Frame3 x={st + 0.35} y={1.4} w={3 * st + 0.15} h={1.85} color={OCT} o={ok} /><Frame3 x={-2 * st - 0.35} y={1.4} w={3 * st + 0.15} h={1.85} color={OCT} o={T.p(6, 2)} />
          <D3 t="2" pos={[-2 * st - 0.35, -0.8, 0.3]} size={1.4} color={OCT} s={pop(T.p(6, 2, 30))} /><D3 t="6" pos={[st + 0.35, -0.8, 0.3]} size={1.4} color={OCT} s={pop(T.p(6, 2, 30))} /><Lbl t="correct" pos={[-0.6, -2.1, 0.6]} h={0.8} color={BIN} o={T.p(6, 2, 50)} /></group>
        {bad > 0 && <group position={[4.7, 0, 0]} scale={0.86 * bad}><Row s="10110" w={w} gap={0.14} y={1.4} dim0 dx={(i) => (i < 3 ? -0.35 : 0.35)} /><Frame3 x={-st - 0.35} y={1.4} w={3 * st + 0.15} h={1.85} color={RED} o={bad} /><Frame3 x={1.5 * st + 0.35} y={1.4} w={2 * st + 0.15} h={1.85} color={RED} o={bad} />
          <D3 t="5" pos={[-st - 0.35, -0.8, 0.3]} size={1.4} color={RED} s={bad} /><D3 t="2" pos={[1.5 * st + 0.35, -0.8, 0.3]} size={1.4} color={RED} s={bad} /><Lbl t="wrong" pos={[0, -2.1, 0.6]} h={0.8} color={RED} o={bad} /></group>}
      </group>; }
    const names = ["owner", "group", "others"], pat = ["111", "101", "101"]; return <>{"755".split("").map((d, k) => { const x = (k - 1) * 4.6, q = k === 0 ? 2 : 3; return <group key={k}>
      <Lbl t={names[k]} pos={[x, 4.0, 0]} h={0.62} color="#a9b6c6" o={T.p(7, 1)} /><D3 t={d} pos={[x, 2.6, 0]} size={1.5} color={OCT} s={pop(T.p(7, 1, 14 + k * 6))} /><Row s={pat[k]} x={x} y={0.45} w={1.2} gap={0.1} dim0 pops={(i) => T.p(7, q, 12 + i * 8)} />
      <Weights vals={["read", "write", "run"]} x={x} w={1.3} y={-0.75} h={0.44} o={(i) => T.p(7, q, 20 + i * 8) * (pat[k][i] === "1" ? 1 : 0.35)} color={BIN} /></group>; })}</>; },
};
/* 7 ---- hex */
const Hex: Set = {
  acc: HEX, cam: [["0.0", 0, 1.0, 15, 0, 0.4, 0], ["1.0", 0, 0.8, 16.5, 0, 0.5, 0], ["2.0", 0, 1.0, 15, 0, 0.5, 0], ["3.0", 0, 1.0, 18, -0.5, 0.5, 0]],
  C: ({ T }) => { const st = 1.34, byte = "11010110";
    if (T.b === 0) { const a = T.p(0, 2, 20) * (1 - T.p(0, 3, 16)), b = T.p(0, 3, 24); const dx = (i: number) => a * (i < 3 ? -0.5 : i < 6 ? 0 : 0.5) + b * (i < 4 ? -0.4 : 0.4); const X = (c: number) => (c - 3.5) * st;
      return <><Row s={byte} w={1.2} gap={0.14} y={1.0} dim0 dx={dx} pops={(i) => T.p(0, 1, 12 + i * 5)} /><Frame3 x={X(1) - 0.5 * a} y={1} w={3 * st + 0.1} h={1.85} color={OCT} o={a} /><Frame3 x={X(4)} y={1} w={3 * st + 0.1} h={1.85} color={OCT} o={a} /><Frame3 x={X(6.5) + 0.5 * a} y={1} w={2 * st + 0.1} h={1.85} color={RED} o={a} />
        <Lbl t="only 2 bits" pos={[X(6.5) + 0.5, -0.5, 0.3]} h={0.7} color={RED} o={a} />{[1.5, 5.5].map((c, k) => <Frame3 key={k} x={X(c) + (k ? 0.4 : -0.4)} y={1} w={4 * st + 0.1} h={1.85} color={HEX} o={b} />)}<Lbl t="4 + 4" pos={[0, -0.8, 0.3]} h={1.1} color={HEX} o={b} /></>; }
    if (T.b === 1) return <>{range(16).map((i) => { const x = (i % 8 - 3.5) * 1.95, y = i < 8 ? 2.9 : 0.1, L = i > 9, p = L ? T.p(1, i - 8 ) : i < 10 ? Math.max(0, Math.min(1, (T.f - T.at(1, 1) - i * 6) / 12)) : 0; return <group key={i}><Tile t={i.toString(16).toUpperCase()} w={1.4} color={L ? HEX : DEC} pos={[x, y, 0]} s={pop(p)} /><Lbl t={String(i)} pos={[x, y - 1.2, 0.3]} h={0.55} color={L ? WHITE : "#8896a8"} o={p} /></group>; })}</>;
    if (T.b === 2) { const X = 3.35; return <>{["1101", "0110"].map((s, k) => { const x = k ? X : -X, open = k ? T.p(2, 5) : T.p(2, 1); return <group key={k}><Row s={s} x={x} y={1.6} w={1.25} gap={0.12} dim0 pops={(i) => T.p(2, k ? 1 : 1, 12 + (i + k * 4) * 3)} /><Frame3 x={x} y={1.6} w={5.65} h={1.85} color={HEX} o={Math.max(0.25, open)} />
        <Weights vals={["8", "4", "2", "1"]} x={x} w={1.37} y={3.1} o={() => k ? T.p(2, 5) : T.p(2, 2)} color="#9fb0c4" /><Lbl t={k ? "4 + 2 = 6" : "8 + 4 + 1 = 13"} pos={[x, 0.2, 0.3]} h={0.72} o={k ? T.p(2, 5, 24) : T.p(2, 3, 24)} />
        <D3 t={k ? "6" : "D"} pos={[mix(x, k ? 0.75 : -0.75, T.p(2, 7, 24)), -1.4, 0.5]} size={1.6} color={HEX} s={pop(k ? T.p(2, 6) : T.p(2, 4))} /></group>; })}</>; }
    const bits = "00111111111101000100000000000100", hx = "3FF44004"; // ESP32 GPIO_OUT_REG address
    return <>{bits.split("").map((c, i) => <Tile key={i} t={c} w={0.42} color={BIN} on={+c} pos={[(i - 15.5) * 0.475 + (Math.floor(i / 4) - 3.5) * 0.1, 2.6, 0]} s={pop(T.p(3, 1, 10 + i))} />)}
      {hx.split("").map((c, i) => <Tile key={i} t={c} w={1.35} color={HEX} pos={[(i - 3.5) * 2.0, 0.5, 0]} s={pop(T.p(3, 1, 40 + i * 5))} />)}<D3 t="0x" pos={[-8.6, 0.5, 0.2]} size={0.95} color="#8ea0bd" s={pop(T.p(3, 2))} />
      <Lbl t="an ESP32 register address (GPIO output)" pos={[0, -1.0, 0.3]} h={0.62} color="#a9b6c6" o={T.p(3, 1, 80)} /></>; },
};
/* 8 ---- real circuit: LM35 -> ESP32 (D34) -> LCD over I2C */
const Device: Set = {
  acc: BIN, floor: 0,
  cam: [["0.0", 0, 7.2, 11.5, 0.3, 0.5, -0.3], ["0.1", -4.6, 3.0, 4.4, -4.6, 0.8, -2.2], ["1.0", -2.6, 3.8, 6.6, -2.8, 1.2, -2.2], ["2.0", 0, 4.4, 7.2, -0.2, 1.5, -1.6], ["3.0", 0.3, 4.2, 7.0, 0.3, 1.8, -1.6], ["4.0", 0.4, 4.4, 7.8, 0.4, 2.1, -1.6], ["5.0", 2.2, 5.6, 10.2, 1.9, 1.1, 0.2], ["6.0", 0, 6.4, 14.5, 0, 1.6, -0.6]],
  C: ({ T }) => { const { esp, lcd, write } = useBoards(); const got = T.p(5, 2) > 0.5 || T.b > 5; write(got ? "Temp: 25 C" : "Temp: -- C", got ? "Sensor OK" : "Reading...");
    const E: V3 = [0, 0.75, -1.4], S: V3 = [-5.0, 0.5, -2.4], top = (n: number, side: number): V3 => [E[0] + (-17.78 + n * 2.54) * MM, E[1] + 0.2, E[2] + side * 1.143];
    const a34 = top(3, -1), vin = top(14, -1), gnd = top(13, -1), sda = top(4, 1), scl = top(1, 1);
    const wOut: V3[] = [[S[0], S[1] + 0.12, S[2] + 0.35], [S[0] + 0.8, 0.25, S[2] + 0.1], [-2.6, 1.7, -3.0], a34];
    const L: V3 = [3.6, 0.55, 2.3], bus = (p: V3, k: number): V3[] => [p, [p[0] + 0.3, 1.45, p[2] + 0.5], [-0.2 + k * 0.2, 0.75, 1.7 + k * 0.22], [L[0] - 2.75, 0.35, 2.2 + k * 0.25]];
    const flow = T.b >= 1 && T.b < 3; const V = ({ t, p, b, c, col, s = 0.62 }: any) => <D3 t={t} pos={p} size={s} color={col} rot={[-0.32, 0, 0]} s={pop(T.p(b, c))} />;
    const all = T.b === 6;
    return <>
      <Box size={[3.0, 0.42, 2.2]} pos={[S[0], 0.21, S[2]]} color="#eef1f5" r={0.08} rough={0.6} />
      {range(10).map((i) => range(6).map((j) => <mesh key={i + "_" + j} rotation={[-Math.PI / 2, 0, 0]} position={[S[0] - 1.14 + i * 0.254, 0.424, S[2] - 0.64 + j * 0.254]}><planeGeometry args={[0.09, 0.09]} /><meshBasicMaterial color="#39424f" /></mesh>))}
      <LM35 pos={[S[0], 0.42, S[2]]} k={1.9} />
      <group position={E}><primitive object={esp.root} /></group><group position={L} scale={0.72}><primitive object={lcd.root} /></group>
      <Wire pts={wOut} color="#ffd23f" r={0.055} glow={0.35} /><Wire pts={[[S[0] - 0.24, S[1] + 0.12, S[2] + 0.35], [S[0] - 0.4, 0.8, S[2] - 1.2], [-1.2, 1.7, -4.2], vin]} color="#ff4d4d" r={0.055} /><Wire pts={[[S[0] + 0.24, S[1] + 0.12, S[2] + 0.35], [S[0] + 0.6, 0.7, S[2] - 0.9], [-1.0, 1.5, -3.7], gnd]} color="#2a2f38" r={0.055} />
      <Wire pts={bus(sda, 1)} color="#4aa3ff" r={0.05} /><Wire pts={bus(scl, 2)} color="#ff9f43" r={0.05} />
      {flow && range(6).map((i) => <Ball key={i} pos={along(wOut, ((T.f / 70 + i / 6) % 1))} r={0.1} color="#fff3a8" glow={1.5} />)}
      {T.b >= 5 && T.p(5, 1) > 0.5 && range(5).map((i) => <Ball key={i} pos={along(bus(sda, 1), ((T.f / 60 + i / 5) % 1))} r={0.09} color="#d5ecff" glow={1.5} />)}
      {!all && <>{T.b < 1 && <Lbl t="LM35" pos={[S[0], 2.75, S[2] - 0.2]} h={0.5} color={WHITE} o={T.p(0, 1) * (1 - T.p(0, 2))} rot={[-0.3, 0, 0]} />}
      {T.b < 2 && <V t="25 °C" p={[S[0], 2.8, S[2] - 0.2]} b={0} c={2} col={DEC} s={0.5} />}{T.b < 3 && <V t="0.25 V" p={[-2.4, 2.6, -2.6]} b={1} c={1} col={DEC} s={0.5} />}
      <Lbl t="12-bit ADC" pos={[0.9, 2.1, -1.2]} h={0.42} color="#a9b6c6" o={T.p(2, 1) * (1 - T.p(3, 0))} rot={[-0.35, 0, 0]} />{T.b < 5 && <V t="310" p={[0.9, 2.95, -1.7]} b={2} c={2} col={DEC} s={0.8} />}
      {T.b >= 3 && T.b < 5 && <group rotation={[0, 0, 0]}>{"000100110110".split("").map((c, i) => <Tile key={i} t={c} w={0.5} color={BIN} on={+c} rot={[-0.3, 0, 0]} pos={[(i - 5.5) * 0.56 + (Math.floor(i / 4) - 1) * 0.16 * T.p(4, 0), 1.95, -0.9]} s={pop(i < 3 ? T.p(3, 1, 10) : T.p(3, 1, 14 + (i - 3) * 9))} />)}</group>}
      {T.b === 4 && <><V t="0x136" p={[-2.3, 4.05, -2.0]} b={4} c={1} col={HEX} s={0.62} /><V t="466" p={[3.6, 4.05, -2.0]} b={4} c={2} col={OCT} s={0.62} /></>}
      {T.b === 5 && <Lbl t="310 × 3.3 ÷ 4095 × 100 = 25 °C" pos={[1.9, 3.7, -2.0]} h={0.56} color={DEC} o={T.p(5, 1)} rot={[-0.35, 0, 0]} />}</>}
      {all && [["binary", "the machine", BIN, 1, [-5.4, 4.3, -2.2]], ["octal, hex", "the engineer", HEX, 2, [0, 4.3, -2.2]], ["decimal", "the user", DEC, 3, [5.4, 4.3, -2.2]]].map(([a, b, c, q, p]: any, i) => <group key={i} position={p}><D3 t={a} size={0.62} color={c} s={pop(T.p(6, q))} /><Lbl t={`for ${b}`} pos={[0, -0.75, 0.1]} h={0.55} o={T.p(6, q, 24)} /></group>)}
    </>; },
};
/* 9 ---- questions */
const Q: React.FC<{ T: Clock; b: number; q: string; children?: any }> = ({ T, b, q, children }) => <><Box size={[0.07, 1.0, 0.07]} pos={[-7.0, 3.3, 0]} color={DEC} glow={0.8} r={0.01} s={T.p(b, 0, 16)} /><Lbl t={`Question ${b + 1}`} pos={[-5.75, 3.3, 0]} h={0.5} weight={500} color="#8896a8" o={T.p(b, 0, 16)} /><Lbl t={q} pos={[1.0, 3.3, 0]} h={q.length > 38 ? 0.68 : 0.82} o={T.p(b, 1)} />{children}</>;
const No: React.FC<{ p: number; t?: string; pos?: V3; color?: string }> = ({ p, t = "NO", pos = [0.9, 1.8, 0.4], color = RED }) => <D3 t={t} pos={pos} size={0.95} color={color} s={pop(p)} />;
const Faq: Set = {
  acc: DEC, cam: [["0.0", 0, 0.9, 15.5, 0, 0.7, 0]],
  C: ({ T }) => { const b = T.b;
    if (b === 0) return <Q T={T} b={0} q="Does the computer turn binary into hex inside?"><No p={T.p(0, 2)} />
      <group position={[-3.8, -0.8, 0]}><Row s="11010110" w={0.78} gap={0.08} dim0 pops={() => T.p(0, 1)} /><Lbl t="inside the chip" pos={[0, -1.0, 0.2]} h={0.55} color={BIN} o={T.p(0, 1)} /></group>
      <group position={[4.4, -0.7, 0]}><Box size={[3.8, 2.3, 0.2]} color="#0f1a2b" r={0.12} s={pop(T.p(0, 2, 20))} /><D3 t="D6" pos={[0, 0, 0.2]} size={1.1} color={HEX} s={pop(T.p(0, 2, 26))} /><Lbl t="on your screen" pos={[0, -1.55, 0.2]} h={0.55} color={HEX} o={T.p(0, 2, 30)} /></group></Q>;
    if (b === 1) return <Q T={T} b={1} q="Is hex more accurate than binary?"><No p={T.p(1, 2)} /><Row s="11010110" x={-3.8} y={-0.7} w={0.78} gap={0.08} dim0 pops={() => T.p(1, 1)} /><D3 t="=" pos={[1.1, -0.7, 0]} size={1.1} s={pop(T.p(1, 2))} /><D3 t="D6" pos={[3.0, -0.7, 0]} size={1.3} color={HEX} s={pop(T.p(1, 1))} /><D3 t="=" pos={[4.9, -0.7, 0]} size={1.1} s={pop(T.p(1, 2, 24))} /><D3 t="214" pos={[6.9, -0.7, 0]} size={1.0} color={DEC} s={pop(T.p(1, 2, 24))} /></Q>;
    if (b === 2) return <Q T={T} b={2} q="Is 10 always ten?">{[["10", "decimal", "10", DEC, 2], ["2", "binary", "2", BIN, 3], ["8", "octal", "8", OCT, 4], ["16", "hex", "16", HEX, 5]].map(([sub, n, v, c, q]: any, i) => { const x = (i - 1.5) * 3.9; return <group key={i}><D3 t="10" pos={[x - 0.25, 1.1, 0]} size={1.35} color={c} s={pop(T.p(2, 1, 12 + i * 4))} /><Lbl t={sub} pos={[x + (sub.length > 1 ? 1.2 : 0.95), 0.45, 0.3]} h={0.72} o={T.p(2, q)} /><Lbl t="=" pos={[x, -0.35, 0.3]} h={0.8} o={T.p(2, q)} /><D3 t={v} pos={[x, -1.6, 0.3]} size={1.2} s={pop(T.p(2, q))} /></group>; })}</Q>;
    if (b === 3) return <Q T={T} b={3} q="Can I write 129 in octal?"><No p={T.p(3, 2)} pos={[4.8, 0.3, 0.4]} />{"129".split("").map((d, i) => <Tile key={i} t={d} w={2.0} color={d === "9" && T.p(3, 2) > 0.5 ? RED : OCT} pos={[(i - 1) * 2.4 - 1.6, 0.3, 0]} s={pop(T.p(3, 1, 12 + i * 5))} />)}<Lbl t="octal digits: 0 to 7" pos={[0, -1.8, 0.4]} h={0.75} color={OCT} o={T.p(3, 2, 30)} /></Q>;
    return <Q T={T} b={4} q="Why not base 3?">{range(3).map((i) => <Box key={i} size={[5, 0.95, 0.4]} pos={[-3.4, -1.7 + i * 1.3, 0]} color={["#465466", DEC, BIN][i]} glow={0.12} s={pop(T.p(4, 1, 14 + i * 6))} />)}{range(3).map((i) => <Lbl key={i} t={["level 0", "level 1", "level 2"][i]} pos={[-3.4, -1.7 + i * 1.3, 0.3]} h={0.55} color="#0d1a2c" o={T.p(4, 1, 20 + i * 6)} />)}<D3 t="1958" pos={[3.9, 0.5, 0]} size={1.4} color={DEC} s={pop(T.p(4, 2))} /><Lbl t="Setun, Moscow: a real base-3 computer" pos={[3.9, -0.9, 0.2]} h={0.44} o={T.p(4, 2, 30)} /></Q>; },
};
/* 10 --- recap */
const Recap: Set = {
  acc: BIN, cam: [["0.0", 0, 1.6, 16.5, 0, 0.5, 0], ["1.0", 0, 1.0, 14, 0, 0.5, 0], ["2.0", 0, 1.4, 15, 0, 0.5, 0]],
  C: ({ T }) => {
    if (T.b === 0) return <>{[["310", "decimal", "base 10", DEC, "0 to 9"], ["100110110", "binary", "base 2", BIN, "0 and 1"], ["466", "octal", "base 8", OCT, "3 bits per digit"], ["136", "hexadecimal", "base 16", HEX, "4 bits per digit"]].map(([v, n, b, c, d], i) => { const x = (i - 1.5) * 4.25, p = pop(T.p(0, i + 1, 18)); return <group key={i} position={[x, 0, 0]} scale={p}><Box size={[3.9, 6.0, 0.4]} pos={[0, 0.4, -0.3]} color="#19202a" r={0.06} metal={0.5} /><Box size={[3.9, 0.05, 0.44]} pos={[0, 3.3, -0.28]} color={c} glow={0.6} />
      <Lbl t={n} pos={[0, 2.6, 0.1]} h={0.62} color={c} /><D3 t={v} pos={[0, 1.15, 0.1]} size={v.length > 5 ? 0.52 : 1.15} color={c} /><Lbl t={b} pos={[0, -0.55, 0.1]} h={0.68} /><Lbl t={d} pos={[0, -1.55, 0.1]} h={0.5} color="#a9b6c6" /></group>; })}</>;
    if (T.b === 1) return <><Row s="101101" w={1.8} gap={0.2} y={2.1} dim0 pops={(i) => T.p(1, 1, 12 + i * 8)} />{[["octal", OCT], ["hex", HEX], ["decimal", DEC]].map(([n, c], i) => <group key={i} position={[(i - 1) * 4.2, -0.9, 0]}><Tile t="?" w={1.6} color={c} pos={[0, 0, 0]} s={pop(T.p(1, 1, 60 + i * 14))} /><Lbl t={n} pos={[0, 1.35, 0.3]} h={0.55} color={c} o={T.p(1, 1, 60 + i * 14)} /></group>)}</>;
    return <><D3 t="GetYr" pos={[0, 1.6, 0]} size={2.0} color="#e6eefb" glow={0.03} s={pop(T.p(2, 0, 20))} /><Lbl t="Get Your Roots" pos={[0, -0.1, 0.3]} h={0.95} color={BIN} o={T.p(2, 0, 40)} /></>; },
};
export const SETS: Record<string, Set> = { hook: Hook, title: Title, quantity: Quantity, decimal: Decimal, place: Place, switch: Switch, binary: Binary, octal: Octal, hex: Hex, device: Device, faq: Faq, recap: Recap };
