// Story Shorts in real 3D (React Three Fiber via @remotion/three): lit models, soft shadows, a camera that
// flies between shots, glowing data moving along wires. Same JSON as StoryShort (beats with step/card/hook/say).
import React, { useMemo } from "react";
import { AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig, interpolate } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { Card } from "./storyshort";
import { SANS } from "./theme";

const TXT = "#eef6ee", DIM = "#9fb3a8";
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const sm = (x: number) => x * x * (3 - 2 * x);
const ease = (f: number, a: number, b: number) => sm(interpolate(f, [a, b], [0, 1], clamp));
export const story3dTotal = (ep: any) => ep.beats.reduce((s: number, b: any) => s + (b.frames || 90), 0);

// text drawn on a canvas, used as a texture (chip markings, phone screens)
const useTextTex = (lines: string[], fg = "#cfd8dc", bg = "rgba(0,0,0,0)", w = 512, h = 256, size = 72) => useMemo(() => {
  const c = document.createElement("canvas"); c.width = w; c.height = h; const g = c.getContext("2d")!;
  g.fillStyle = bg; g.fillRect(0, 0, w, h); g.fillStyle = fg; g.textAlign = "center"; g.textBaseline = "middle";
  g.font = `800 ${size}px Inter, Arial, sans-serif`;
  lines.forEach((l, i) => g.fillText(l, w / 2, h / 2 + (i - (lines.length - 1) / 2) * size * 1.15));
  const t = new THREE.CanvasTexture(c); t.anisotropy = 8; return t;
}, [lines.join("|"), fg, bg, w, h, size]);

const Label: React.FC<{ text: string[]; pos: [number, number, number]; w: number; h: number; rot?: [number, number, number]; fg?: string; bg?: string; size?: number }> =
  ({ text, pos, w, h, rot = [-Math.PI / 2, 0, 0], fg, bg, size }) => {
  const tex = useTextTex(text, fg, bg, 512, Math.round(512 * h / w), size);
  return <mesh position={pos} rotation={rot}><planeGeometry args={[w, h]} /><meshBasicMaterial map={tex} transparent toneMapped={false} /></mesh>;
};

// camera rig: per-step keyframes, eased fly-through between them
const Rig: React.FC<{ keys: Record<number, number[]>; step: number; prev: number; local: number; f: number; zoom?: number }> = ({ keys, step, prev, local, f, zoom = 1 }) => {
  const { camera } = useThree();
  const a = keys[prev] || keys[0], b = keys[step] || keys[0];
  const t = ease(local, 0, 40);
  const v0 = a.map((x, i) => x + (b[i] - x) * t);
  const v = [0, 1, 2].map((i) => v0[i + 3] + (v0[i] - v0[i + 3]) * zoom).concat(v0.slice(3));
  const drift = Math.sin(f / 90) * 0.25;
  camera.position.set(v[0] + drift, v[1], v[2]);
  camera.lookAt(v[3], v[4], v[5]);
  return null;
};

const Lights: React.FC<{ acc: string }> = ({ acc }) => <>
  <ambientLight intensity={0.6} />
  <directionalLight position={[4, 9, 6]} intensity={2.2} castShadow shadow-mapSize-width={2048} shadow-mapSize-height={2048}
    shadow-camera-left={-10} shadow-camera-right={10} shadow-camera-top={10} shadow-camera-bottom={-10} />
  <pointLight position={[-6, 4, -3]} intensity={30} color={acc} distance={20} />
  <pointLight position={[6, 3, 4]} intensity={18} color="#7fd1ff" distance={18} />
  <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.01, 0]} receiveShadow><planeGeometry args={[60, 60]} /><meshStandardMaterial color="#0c1412" roughness={0.85} metalness={0.1} /></mesh>
  <gridHelper args={[60, 60, "#1b2b27", "#14201d"]} position={[0, 0, 0]} />
</>;

// ---- parts
const Pcb: React.FC<{ pos: [number, number, number]; size: [number, number]; color: string; name: string }> = ({ pos, size, color, name }) => (
  <group position={pos}>
    <mesh castShadow receiveShadow position={[0, 0.06, 0]}><boxGeometry args={[size[0], 0.12, size[1]]} /><meshStandardMaterial color={color} roughness={0.45} metalness={0.2} /></mesh>
    {[[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([sx, sz], i) => <mesh key={i} position={[sx * (size[0] / 2 - 0.22), 0.125, sz * (size[1] / 2 - 0.22)]} rotation={[-Math.PI / 2, 0, 0]}>
      <ringGeometry args={[0.07, 0.13, 24]} /><meshStandardMaterial color="#d9c27a" metalness={1} roughness={0.25} /></mesh>)}
    <Label text={[name]} pos={[0, 0.125, -size[1] / 2 + 0.35]} w={size[0] * 0.7} h={0.4} fg="#e8f0ff" size={110} />
  </group>
);
const ChipM: React.FC<{ pos: [number, number, number]; size: [number, number, number]; label: string; pins?: number }> = ({ pos, size, label, pins = 6 }) => (
  <group position={pos}>
    <mesh castShadow position={[0, size[1] / 2, 0]}><boxGeometry args={size} /><meshStandardMaterial color="#15191c" roughness={0.35} metalness={0.3} /></mesh>
    {Array.from({ length: pins }).map((_, i) => {
      const x = -size[0] / 2 + 0.12 + (i * (size[0] - 0.24)) / Math.max(1, pins - 1);
      return <group key={i}>{[-1, 1].map((s) => <mesh key={s} position={[x, 0.04, s * (size[2] / 2 + 0.06)]}><boxGeometry args={[0.07, 0.05, 0.14]} /><meshStandardMaterial color="#cfd6da" metalness={1} roughness={0.2} /></mesh>)}</group>;
    })}
    <Label text={[label]} pos={[0, size[1] + 0.005, 0]} w={size[0] * 0.8} h={size[0] * 0.4} fg="#8e9aa1" size={120} />
  </group>
);
const Pin: React.FC<{ pos: [number, number, number]; on?: boolean; acc: string; name: string; side?: number }> = ({ pos, on, acc, name, side = 1 }) => (
  <group position={pos}>
    <mesh castShadow position={[0, 0.18, 0]}><boxGeometry args={[0.18, 0.36, 0.18]} /><meshStandardMaterial color="#111" /></mesh>
    <mesh position={[0, 0.5, 0]}><boxGeometry args={[0.06, 0.3, 0.06]} /><meshStandardMaterial color="#e4c04a" metalness={1} roughness={0.2} emissive={on ? acc : "#000"} emissiveIntensity={on ? 1.5 : 0} /></mesh>
    <Label text={[name]} pos={[-side * 0.45, 0.13, 0]} w={0.6} h={0.28} fg={on ? acc : "#a9bfd6"} size={150} />
  </group>
);
const Wire3: React.FC<{ pts: number[][]; color: string; r?: number; op?: number }> = ({ pts, color, r = 0.06, op = 1 }) => {
  const geo = useMemo(() => new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(...p))), 64, r, 12, false), [JSON.stringify(pts), r]);
  return <mesh geometry={geo} castShadow><meshStandardMaterial color={color} roughness={0.4} transparent opacity={op} /></mesh>;
};
const curveAt = (pts: number[][], t: number) => new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(...p))).getPoint(Math.min(1, Math.max(0, t)));
const Orb: React.FC<{ p: THREE.Vector3; color: string; s?: number }> = ({ p, color, s = 0.11 }) => (
  <mesh position={p}><sphereGeometry args={[s, 20, 20]} /><meshStandardMaterial color={color} emissive={color} emissiveIntensity={3} toneMapped={false} /></mesh>
);
const BitCube: React.FC<{ pos: [number, number, number]; on: boolean; color: string; s?: number; op?: number }> = ({ pos, on, color, s = 0.32, op = 1 }) => (
  <mesh position={pos} castShadow><boxGeometry args={[s, s, s]} /><meshStandardMaterial color={on ? color : "#2a3833"} emissive={on ? color : "#000"} emissiveIntensity={on ? 2 : 0} transparent opacity={op} toneMapped={false} /></mesh>
);

// ---------------------------------------------------------------- ECE: UART in 3D
// Realistic ESP32 DevKit: black PCB, silver WROOM shield + PCB antenna, micro-USB, EN/BOOT, 2 x 19 header pins.
const PIN_N = 19, PIN_P = 0.254 * 1.0;
const Esp32: React.FC<{ pos: [number, number, number]; hl: number[]; acc: string; names: Record<number, string> }> = ({ pos, hl, acc, names }) => {
  const W = 2.6, L = 5.4;
  return <group position={pos}>
    <mesh castShadow receiveShadow position={[0, 0.06, 0]}><boxGeometry args={[W, 0.12, L]} /><meshStandardMaterial color="#141516" roughness={0.5} /></mesh>
    {/* WROOM module: antenna strip + silver shield */}
    <mesh castShadow position={[0, 0.16, -L / 2 + 0.55]}><boxGeometry args={[1.8, 0.08, 0.9]} /><meshStandardMaterial color="#1d3b2a" roughness={0.6} /></mesh>
    <Wire3 pts={[[-0.7, 0.21, -L / 2 + 0.3], [-0.45, 0.21, -L / 2 + 0.75], [-0.2, 0.21, -L / 2 + 0.3], [0.05, 0.21, -L / 2 + 0.75], [0.3, 0.21, -L / 2 + 0.3], [0.55, 0.21, -L / 2 + 0.75]]} color="#d6b45a" r={0.025} />
    <mesh castShadow position={[0, 0.25, -L / 2 + 1.95]}><boxGeometry args={[1.8, 0.26, 1.9]} /><meshStandardMaterial color="#c9ced2" metalness={1} roughness={0.22} /></mesh>
    <Label text={["ESP-WROOM-32"]} pos={[0, 0.385, -L / 2 + 1.95]} w={1.6} h={0.4} fg="#5d6368" size={50} />
    {/* small chips, regulator, LEDs, buttons, USB */}
    <ChipM pos={[0.25, 0.12, 0.9]} size={[0.6, 0.12, 0.6]} label="CP2102" pins={4} />
    <mesh castShadow position={[-0.55, 0.2, 1.6]}><boxGeometry args={[0.35, 0.16, 0.5]} /><meshStandardMaterial color="#1a1a1a" /></mesh>
    {[[-0.8, -1], [0.8, 1]].map(([x], i) => <group key={i} position={[x, 0.12, L / 2 - 0.6]}>
      <mesh castShadow position={[0, 0.08, 0]}><boxGeometry args={[0.42, 0.16, 0.42]} /><meshStandardMaterial color="#d9d9d9" metalness={0.8} roughness={0.3} /></mesh>
      <mesh position={[0, 0.2, 0]}><cylinderGeometry args={[0.12, 0.12, 0.08, 20]} /><meshStandardMaterial color="#222" /></mesh>
      <Label text={[i ? "BOOT" : "EN"]} pos={[0, 0.005, -0.4]} w={0.6} h={0.2} fg="#cfd8dc" size={120} /></group>)}
    <mesh castShadow position={[0, 0.25, L / 2 - 0.1]}><boxGeometry args={[0.75, 0.3, 0.6]} /><meshStandardMaterial color="#cfd6da" metalness={1} roughness={0.2} /></mesh>
    <mesh position={[-0.3, 0.15, 0.2]}><boxGeometry args={[0.12, 0.06, 0.08]} /><meshStandardMaterial color="#ff3b3b" emissive="#ff3b3b" emissiveIntensity={2} toneMapped={false} /></mesh>
    {/* two header rows */}
    {[-1, 1].map((side) => <group key={side}>
      <mesh castShadow position={[side * (W / 2 - 0.16), 0.2, 0.1]}><boxGeometry args={[0.22, 0.2, PIN_N * PIN_P]} /><meshStandardMaterial color="#0c0c0c" /></mesh>
      {Array.from({ length: PIN_N }).map((_, i) => {
        const z = 0.1 - (PIN_N - 1) * PIN_P / 2 + i * PIN_P; const on = side > 0 && hl.includes(i);
        return <mesh key={i} position={[side * (W / 2 - 0.16), 0.42, z]}><boxGeometry args={[0.05, 0.28, 0.05]} />
          <meshStandardMaterial color="#e4c04a" metalness={1} roughness={0.2} emissive={on ? acc : "#000"} emissiveIntensity={on ? 2 : 0} toneMapped={false} /></mesh>;
      })}
    </group>)}
    {Object.entries(names).map(([i, n]) => <Label key={i} text={[n]} pos={[W / 2 - 0.62, 0.125, 0.1 - (PIN_N - 1) * PIN_P / 2 + Number(i) * PIN_P]} w={0.62} h={0.22} fg={hl.includes(Number(i)) ? acc : "#cfd8dc"} size={150} />)}
  </group>;
};
export const espPin = (pos: number[], i: number): [number, number, number] => [pos[0] + 2.6 / 2 - 0.16, 0.5, pos[2] + 0.1 - (PIN_N - 1) * PIN_P / 2 + i * PIN_P];

// NEO-6M style GPS module: blue PCB, tan ceramic patch antenna, 4 pins on the left edge.
const Gps: React.FC<{ pos: [number, number, number]; hl: boolean; acc: string }> = ({ pos, hl, acc }) => (
  <group position={pos}>
    <mesh castShadow receiveShadow position={[0, 0.06, 0]}><boxGeometry args={[2.3, 0.12, 2.6]} /><meshStandardMaterial color="#1b4f9c" roughness={0.45} /></mesh>
    <mesh castShadow position={[0.25, 0.24, 0]}><boxGeometry args={[1.5, 0.26, 1.5]} /><meshStandardMaterial color="#c9a36a" roughness={0.7} /></mesh>
    <mesh position={[0.25, 0.38, 0]}><boxGeometry args={[0.9, 0.03, 0.9]} /><meshStandardMaterial color="#d8dde0" metalness={1} roughness={0.25} /></mesh>
    <mesh position={[0.25, 0.4, 0]}><cylinderGeometry args={[0.09, 0.09, 0.04, 20]} /><meshStandardMaterial color="#b0b6ba" metalness={1} /></mesh>
    <Label text={["GPS · NEO-6M"]} pos={[0.25, 0.125, 1.08]} w={1.9} h={0.32} fg="#e8f0ff" size={56} />
    {["VCC", "RX", "TX", "GND"].map((n, i) => { const z = -0.57 + i * 0.38; const on = hl && i > 0;
      return <group key={n}><mesh castShadow position={[-0.95, 0.2, z]}><boxGeometry args={[0.2, 0.2, 0.22]} /><meshStandardMaterial color="#0c0c0c" /></mesh>
        <mesh position={[-0.95, 0.42, z]}><boxGeometry args={[0.05, 0.28, 0.05]} /><meshStandardMaterial color="#e4c04a" metalness={1} roughness={0.2} emissive={on ? acc : "#000"} emissiveIntensity={on ? 2 : 0} toneMapped={false} /></mesh>
        <Label text={[n]} pos={[-0.55, 0.125, z]} w={0.5} h={0.22} fg={on ? acc : "#cfd8dc"} size={150} /></group>; })}
  </group>
);
const gpsPin = (pos: number[], i: number): [number, number, number] => [pos[0] - 0.95, 0.5, pos[2] - 0.57 + i * 0.38];

const UART_CAM: Record<number, number[]> = {
  0: [0, 5.2, 7.2, 0, 0, 0], 1: [2.6, 4.2, 4.6, 2.4, 0.6, 0], 2: [0, 6, 6.5, 0, 0.3, 0], 3: [-0.3, 4.6, 5.8, 0, 0.4, 0],
  4: [0.4, 4.6, 4.8, 0, 0.3, 0.2], 5: [0, 4.8, 6.6, 0, 1, 0], 6: [0, 8, 9, 0, 0, 0],
};
const Uart3: React.FC<{ step: number; local: number; f: number; acc: string }> = ({ step, local, f, acc }) => {
  const byte = "01000001";
  const E = [-2.0, 0, 0], G = [2.6, 0, 0];
  const iTX = 8, iRX = 9, iGND = 14;   // pins on the ESP32 right header
  const wires = step >= 4;
  const up = (p: number[], h: number) => [p[0], p[1] + h, p[2]];
  const eTX = espPin(E, iTX), eRX = espPin(E, iRX), eG = espPin(E, iGND), gRX = gpsPin(G, 1), gTX = gpsPin(G, 2), gG = gpsPin(G, 3);
  const mid = (a: number[], b: number[], h: number) => [(a[0] + b[0]) / 2, h, (a[2] + b[2]) / 2];
  const tx = [eTX, up(eTX, 0.4), mid(eTX, gRX, 1.7), up(gRX, 0.4), gRX];       // ESP TX -> GPS RX
  const rx = [gTX, up(gTX, 0.4), mid(gTX, eRX, 1.35), up(eRX, 0.4), eRX];       // GPS TX -> ESP RX
  const gnd = [eG, up(eG, 0.3), mid(eG, gG, 0.9), up(gG, 0.3), gG];
  return <group>
    <Esp32 pos={E as any} hl={wires ? [iTX, iRX, iGND] : []} acc={acc} names={{ [iTX]: "TX", [iRX]: "RX", [iGND]: "GND" }} />
    <Gps pos={G as any} hl={wires} acc={acc} />
    {step === 1 && byte.split("").map((c, i) => <BitCube key={i} pos={[G[0] - 1.4 + i * 0.4, 1.8 + Math.sin(f / 12 + i) * 0.04, 0]} on={c === "1"} color={acc} op={ease(local, i * 4, i * 4 + 12)} />)}
    {step === 2 && byte.split("").map((c, i) => {
      const a = espPin(E, 4 + i), z = a[2]; const p = [a, [0.3, 1.0, z], [G[0] - 0.95, 0.5, z]];
      const t = ease(local, 15, 75);
      const q = curveAt(p, t);
      return <group key={i}><Wire3 pts={p} color={["#e74c3c", "#f39c12", "#f1c40f", "#2ecc71", "#1abc9c", "#3498db", "#9b59b6", "#ecf0f1"][i]} r={0.03} />
        <BitCube pos={[q.x, q.y + 0.25, q.z]} on={c === "1"} color={acc} s={0.2} /></group>;
    })}
    {step === 3 && <group>
      <Wire3 pts={tx} color={acc} r={0.06} />
      {byte.split("").map((c, i) => { const t = (local / 120) - i * 0.12; if (t <= 0 || t >= 1) return null; const q = curveAt(tx, t);
        return <BitCube key={i} pos={[q.x, q.y + 0.28, q.z]} on={c === "1"} color={acc} s={0.24} />; })}
    </group>}
    {wires && <group>
      <Wire3 pts={tx} color="#f1c40f" r={0.055} /><Wire3 pts={rx} color="#2ecc71" r={0.055} /><Wire3 pts={gnd} color="#2b2b2b" r={0.06} />
      {[0, 1, 2, 3].map((i) => <Orb key={"a" + i} p={curveAt(tx, ((f / 70) + i / 4) % 1)} color="#ffe066" s={0.09} />)}
      {[0, 1].map((i) => <Orb key={"b" + i} p={curveAt(rx, ((f / 90) + i / 2) % 1)} color="#7dffb0" s={0.09} />)}
    </group>}
    {step >= 5 && <group>
      <Label text={["START = 0"]} pos={[-2.05, 3.0, -0.4]} w={1.4} h={0.32} rot={[0, 0, 0]} fg="#f1c40f" size={80} />
      <Label text={["8 DATA BITS"]} pos={[0.25, 3.0, -0.4]} w={3.2} h={0.32} rot={[0, 0, 0]} fg={acc} size={60} />
      <Label text={["STOP = 1"]} pos={[2.1, 3.0, -0.4]} w={1.4} h={0.32} rot={[0, 0, 0]} fg="#f1c40f" size={80} />
    </group>}
    {step >= 5 && ["S", ...byte.split(""), "P"].map((c, i) => {
      const edge = i === 0 || i === 9;
      return <BitCube key={i} pos={[-2.25 + i * 0.5, 2.5 + Math.sin(f / 15 + i) * 0.03, -0.4]} on={edge || c === "1"} color={edge ? "#f1c40f" : acc} s={0.36} op={ease(local, 8 + i * 4, 16 + i * 4)} />;
    })}
  </group>;
};

// ---------------------------------------------------------------- Cyber: active attack in 3D
const ATK_CAM: Record<number, number[]> = {
  0: [0, 3.2, 10, 0, 1.6, 0], 1: [0, 4.2, 9, 0, 1.6, 0], 2: [1.5, 4.5, 9.5, 0, 1.2, 1], 3: [-1, 5, 8.5, 0, 1.2, 1.2],
  4: [3.5, 3.4, 7, 2.5, 1.6, 0], 5: [0, 4.5, 9.5, 0, 1.4, 0.6], 6: [0, 5, 10.5, 0, 1.4, 0],
};
const Phone3: React.FC<{ pos: [number, number, number]; name: string; color: string; msg?: string; bad?: boolean; rej?: boolean; acc: string }> = ({ pos, name, color, msg, bad, rej, acc }) => {
  const scr = useTextTex([name, "", msg || ""], "#eef6ee", "#0f1a22", 512, 1024, 80);
  const tint = rej ? "#ff5252" : bad ? "#ff8a80" : acc;
  return <group position={pos}>
    <mesh castShadow position={[0, 1.55, 0]}><boxGeometry args={[1.5, 3.0, 0.16]} /><meshStandardMaterial color="#20262a" metalness={0.6} roughness={0.3} /></mesh>
    <mesh position={[0, 1.55, 0.085]}><planeGeometry args={[1.36, 2.8]} /><meshBasicMaterial map={scr} toneMapped={false} /></mesh>
    <mesh position={[0, 2.45, 0.09]}><circleGeometry args={[0.22, 32]} /><meshBasicMaterial color={color} toneMapped={false} /></mesh>
    {msg && <mesh position={[0, 1.05, 0.09]}><planeGeometry args={[1.2, 0.5]} /><meshBasicMaterial color={tint} transparent opacity={0.22} toneMapped={false} /></mesh>}
    <pointLight position={[0, 1.6, 0.8]} intensity={3} color={tint} distance={3} />
  </group>;
};
const Envelope: React.FC<{ p: THREE.Vector3; bad?: boolean; lock?: boolean; acc: string; text: string }> = ({ p, bad, lock, acc, text }) => {
  const tex = useTextTex([text], bad ? "#ffb3ab" : "#eaffd6", bad ? "#3a1512" : "#16301f", 512, 256, 90);
  const col = bad ? "#ff5252" : acc;
  return <group position={p}>
    <mesh castShadow><boxGeometry args={[1.3, 0.7, 0.08]} /><meshStandardMaterial color={bad ? "#3a1512" : "#16301f"} emissive={col} emissiveIntensity={0.6} /></mesh>
    <mesh position={[0, 0, 0.05]}><planeGeometry args={[1.2, 0.6]} /><meshBasicMaterial map={tex} toneMapped={false} /></mesh>
    <pointLight intensity={4} color={col} distance={3} />
    {lock && <group position={[0.7, 0.45, 0.05]}><mesh><boxGeometry args={[0.3, 0.24, 0.12]} /><meshStandardMaterial color="#f1c40f" metalness={0.8} roughness={0.3} emissive="#f1c40f" emissiveIntensity={0.6} /></mesh>
      <mesh position={[0, 0.18, 0]}><torusGeometry args={[0.1, 0.03, 12, 24, Math.PI]} /><meshStandardMaterial color="#f1c40f" metalness={0.8} /></mesh></group>}
  </group>;
};
const Dev: React.FC<{ red: boolean; name: string }> = ({ red, name }) => {
  const tex = useTextTex([name, red ? "in the middle" : "only listens"], red ? "#ff8a80" : "#c5b3ff", red ? "#200e10" : "#16122a", 512, 256, 64);
  return <group position={[0, 0, 2.6]}>
    <mesh castShadow position={[0, 0.5, 0]}><boxGeometry args={[2.0, 1.0, 1.3]} /><meshStandardMaterial color={red ? "#2a1214" : "#1b1830"} metalness={0.5} roughness={0.4} /></mesh>
    <mesh position={[0, 0.5, 0.66]}><planeGeometry args={[1.8, 0.9]} /><meshBasicMaterial map={tex} toneMapped={false} /></mesh>
    <pointLight position={[0, 1.4, 0.6]} intensity={8} color={red ? "#ff5252" : "#b39ddb"} distance={5} />
  </group>;
};
const Atk3: React.FC<{ step: number; local: number; f: number; acc: string }> = ({ step, local, f, acc }) => {
  const A = -2.7, B = 2.7, ok = "Pay ₹500", bad = "Pay ₹50,000";
  const arc = [[A + 0.9, 2.6, 0], [-1.3, 3.6, 0], [0, 4.0, 0], [1.3, 3.6, 0], [B - 0.9, 2.6, 0]];
  const viaM = [[A + 0.9, 2.6, 0], [-1.1, 2.6, 1.6], [0, 1.4, 2.6], [1.1, 2.6, 1.6], [B - 0.9, 2.6, 0]];
  const t = ease(local, 15, 150);
  const nodes = <group>{[0.1, 0.3, 0.5, 0.7, 0.9].map((u, i) => { const p = curveAt(arc, u); return <mesh key={i} position={p}><sphereGeometry args={[0.12, 16, 16]} /><meshStandardMaterial color="#2f4a42" emissive="#2f4a42" emissiveIntensity={0.6} /></mesh>; })}
    <Wire3 pts={arc} color="#2a4039" r={0.025} /></group>;
  let pkt: React.ReactNode = null; let bobMsg: string | undefined; let bobBad = false; let rej = false; let dev: React.ReactNode = null; let beam: React.ReactNode = null;
  if (step === 0) { bobMsg = bad; bobBad = true; }
  else if (step === 1) { if (t < 0.97) pkt = <Envelope p={curveAt(arc, t)} acc={acc} text={ok} />; else bobMsg = ok; }
  else if (step === 2) {
    if (t < 0.97) pkt = <Envelope p={curveAt(arc, t)} acc={acc} text={ok} />; else bobMsg = ok;
    dev = <Dev red={false} name="Eve" />;
    beam = <Wire3 pts={[[0, 4.0, 0], [0, 2.4, 1.6], [0, 1.0, 2.6]]} color="#b39ddb" r={0.02} op={t > 0.45 ? 0.9 : 0.25} />;
  } else {
    dev = <Dev red name="Mallory" />;
    const tt = ease(local, 15, 170); const edited = tt > 0.5;
    if (step === 3) { if (tt < 0.97) pkt = <Envelope p={curveAt(viaM, tt)} acc={acc} bad={edited} text={edited ? bad : ok} />; else { bobMsg = bad; bobBad = true; } }
    else if (step === 4) { bobMsg = bad; bobBad = true; }
    else { pkt = <Envelope p={new THREE.Vector3(1.4, 3.2 + Math.sin(f / 20) * 0.08, 0.6)} acc={acc} bad text={bad} lock />; bobMsg = "REJECTED"; bobBad = true; rej = true; }
  }
  return <group>
    {nodes}
    <Phone3 pos={[A, 0, 0]} name="Alice" color="#7fd1ff" msg={ok} acc={acc} />
    <Phone3 pos={[B, 0, 0]} name="Bob" color="#ffd27f" msg={bobMsg} bad={bobBad} rej={rej} acc={acc} />
    {dev}{beam}{pkt}
  </group>;
};

const SCENES: Record<string, { C: React.FC<any>; cam: Record<number, number[]> }> = { uart: { C: Uart3, cam: UART_CAM }, attack: { C: Atk3, cam: ATK_CAM } };

export const Story3D: React.FC<{ ep: any }> = ({ ep }) => {
  const f = useCurrentFrame(); const { width, height } = useVideoConfig();
  const acc = ep.accent || "#bdf26b"; const S = SCENES[ep.visual];
  let at = 0, cur = 0, start = 0;
  ep.beats.forEach((b: any, i: number) => { if (f >= at) { cur = i; start = at; } at += b.frames || 90; });
  const b = ep.beats[cur]; const step = b.step ?? cur; const prevStep = cur > 0 ? (ep.beats[cur - 1].step ?? cur - 1) : step;
  const local = f - start;
  const steps = ep.beats.filter((x: any) => x.card && !x.card.noCount).length;
  let k = 0; const ks = ep.beats.map((x: any) => (x.card && !x.card.noCount ? ++k : k));
  let at2 = 0;
  return <AbsoluteFill style={{ background: "#0b1110" }}>
    <ThreeCanvas width={width} height={height} shadows gl={{ antialias: true }} camera={{ fov: 50, position: [0, 6, 9] }}
      onCreated={({ gl }: any) => { gl.toneMapping = THREE.ACESFilmicToneMapping; gl.outputColorSpace = THREE.SRGBColorSpace; }}>
      <color attach="background" args={["#0b1110"]} />
      <fog attach="fog" args={["#0b1110", 22, 48]} />
      <Rig keys={S.cam} step={step} prev={prevStep} local={local} f={f} zoom={ep.zoom ?? 1.55} />
      <Lights acc={acc} />
      <S.C step={step} local={local} f={f} acc={acc} />
    </ThreeCanvas>
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(11,17,16,0.9) 0%, rgba(11,17,16,0) 22%, rgba(11,17,16,0) 70%, rgba(11,17,16,0.85) 100%)" }} />
    <div style={{ position: "absolute", top: 80, left: 0, right: 0, textAlign: "center", color: TXT, fontFamily: SANS, fontSize: 30, fontWeight: 800, letterSpacing: 4 }}>
      <span style={{ color: acc }}>●</span> {ep.brand || "GETYR ECE"} <span style={{ color: DIM, fontWeight: 600 }}>· {ep.tag || "HOW IT WORKS"}</span></div>
    {ep.beats.map((x: any, i: number) => {
      const from = at2; at2 += x.frames || 90;
      return <Sequence key={i} from={from} durationInFrames={x.frames || 90}>
        {x.audio && <Audio src={staticFile(`audio/${x.audio}`)} />}
        {x.hook && <Hook html={x.hook} acc={acc} />}
        {x.card && <Card c={x.card} i={ks[i]} n={steps} acc={acc} />}
      </Sequence>;
    })}
  </AbsoluteFill>;
};

const Hook: React.FC<{ html: string; acc: string }> = ({ html, acc }) => {
  const f = useCurrentFrame(); const a = ease(f, 0, 14);
  return <div style={{ position: "absolute", top: 190, left: 60, right: 60, textAlign: "center", color: TXT, fontSize: 66, fontWeight: 900, fontFamily: SANS, lineHeight: 1.15,
    opacity: a, transform: `translateY(${(1 - a) * 30}px)`, textShadow: "0 6px 30px rgba(0,0,0,0.8)" }}
    dangerouslySetInnerHTML={{ __html: html.replace(/\*(.+?)\*/g, `<span style="color:${acc}">$1</span>`) }} />;
};
