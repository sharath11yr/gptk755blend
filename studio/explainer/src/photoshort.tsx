// Photo Shorts: real (openly licensed) product photos on a dark stage, with the animation on top:
// wires to the real pins, glowing data with visible 0/1 values, labels, and a slow camera move per step.
import React from "react";
import { AbsoluteFill, Audio, Img, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Card } from "./storyshort";
import { SANS } from "./theme";

const TXT = "#eef6ee", DIM = "#9fb3a8", GOLD = "#f5c542";
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const sm = (x: number) => x * x * (3 - 2 * x);
const ease = (f: number, a: number, b: number) => sm(interpolate(f, [a, b], [0, 1], clamp));
export const photoTotal = (ep: any) => ep.beats.reduce((s: number, b: any) => s + (b.frames || 90), 0);

// photo placement on the 1080 x 1920 stage, and pin positions in each photo's pixels
const ESP = { src: "photos/cut_esp32.png", x: 110, y: 420, w: 860, pw: 1639,
  pins: { GND: [777, 1050], RX2: [988, 880], TX2: [1038, 842], D5: [1088, 800], D18: [1138, 760], D19: [1188, 722], D21: [1240, 680], D4: [938, 928], D2: [885, 965], D15: [832, 1012] } as Record<string, number[]> };
const GPS = { src: "photos/cut_gps.png", x: 300, y: 1110, w: 620, pw: 1634,
  pins: { TX: [268, 312], RX: [210, 378], GND: [152, 440], FIX: [322, 252], VBAT: [380, 190], EN: [438, 128], "3.3V": [495, 62], VIN: [95, 505] } as Record<string, number[]> };
const at = (P: typeof ESP, pin: string) => { const s = P.w / P.pw; const [px, py] = P.pins[pin]; return [P.x + px * s, P.y + py * s]; };

// camera per step: [scale, focusX, focusY]
const CAM: Record<number, number[]> = { 0: [1, 540, 960], 1: [1.3, 600, 1250], 2: [1.0, 540, 980], 3: [1.05, 560, 1000], 4: [1.25, 560, 1040], 5: [1.0, 540, 960], 6: [1, 540, 960] };

const bez = (a: number[], b: number[], bend = 0) => {
  const mx = (a[0] + b[0]) / 2 + bend, my = (a[1] + b[1]) / 2;
  return { d: `M ${a[0]} ${a[1]} Q ${mx} ${my} ${b[0]} ${b[1]}`, pt: (t: number) => [(1 - t) ** 2 * a[0] + 2 * (1 - t) * t * mx + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * my + t * t * b[1]] };
};
const Wire: React.FC<{ d: string; col: string; w?: number; op?: number }> = ({ d, col, w = 9, op = 1 }) =>
  <g opacity={op}><path d={d} fill="none" stroke="#000" strokeOpacity={0.6} strokeWidth={w + 6} strokeLinecap="round" /><path d={d} fill="none" stroke={col} strokeWidth={w} strokeLinecap="round" /></g>;
const Dot: React.FC<{ p: number[]; col: string }> = ({ p, col }) => <circle cx={p[0]} cy={p[1]} r={11} fill={col} filter="url(#glow)" />;
// a bit you can read: a rounded chip with its value
const Bit: React.FC<{ p: number[]; v: string; kind?: "start" | "stop" | "data"; s?: number }> = ({ p, v, kind = "data", s = 52 }) => {
  const col = kind === "data" ? (v === "1" ? "#bdf26b" : "#6f8178") : GOLD;
  return <g transform={`translate(${p[0]},${p[1]})`}>
    <rect x={-s / 2} y={-s / 2} width={s} height={s} rx={12} fill={kind === "data" ? (v === "1" ? "#22401a" : "#1b2421") : "#3d3110"} stroke={col} strokeWidth={4} filter={v === "1" || kind !== "data" ? "url(#glow)" : undefined} />
    <text x={0} y={s * 0.2} textAnchor="middle" fill={col} fontSize={s * 0.62} fontWeight={900} fontFamily="monospace">{v}</text></g>;
};
const Tag: React.FC<{ p: number[]; text: string; col?: string; dx?: number; dy?: number; anchor?: "start" | "middle" | "end" }> = ({ p, text, col = TXT, dx = 0, dy = -34, anchor = "middle" }) =>
  <g><rect x={p[0] + dx - (anchor === "middle" ? text.length * 11 + 14 : anchor === "end" ? text.length * 22 + 28 : 0)} y={p[1] + dy - 24} width={text.length * 22 + 28} height={44} rx={10} fill="rgba(8,14,13,0.85)" stroke={col} strokeWidth={2} />
    <text x={p[0] + dx + (anchor === "start" ? 14 : anchor === "end" ? -14 : 0)} y={p[1] + dy + 9} textAnchor={anchor} fill={col} fontSize={28} fontWeight={800} fontFamily={SANS}>{text}</text></g>;

const Uart: React.FC<{ step: number; local: number; f: number; acc: string }> = ({ step, local, f, acc }) => {
  const byte = "01000001";
  const eTX = at(ESP, "TX2"), eRX = at(ESP, "RX2"), eG = at(ESP, "GND"), gTX = at(GPS, "TX"), gRX = at(GPS, "RX"), gG = at(GPS, "GND");
  const tx = bez(eTX, gRX, 160), rx = bez(gTX, eRX, 60), gnd = bez(eG, gG, -60);
  const out: React.ReactNode[] = [];
  if (step === 1) {
    out.push(<Tag key="t" p={[600, 1010]} text="'A' = 65 = 1 byte" col={acc} />);
    byte.split("").forEach((c, i) => out.push(<g key={i} opacity={ease(local, i * 5, i * 5 + 10)}><Bit p={[330 + i * 66, 1090]} v={c} /></g>));
  }
  if (step === 2) {
    const src = ["D15", "D2", "D4", "RX2", "TX2", "D5", "D18", "D19"];
    const dst = ["VIN", "GND", "RX", "TX", "FIX", "VBAT", "EN", "3.3V"];
    const t = ease(local, 20, 90);
    src.forEach((s, i) => { const w = bez(at(ESP, s), at(GPS, dst[i]), 120);
      out.push(<g key={i}><Wire d={w.d} col={["#e74c3c", "#f39c12", "#f1c40f", "#2ecc71", "#1abc9c", "#3498db", "#9b59b6", "#ecf0f1"][i]} w={5} /><Bit p={w.pt(t)} v={byte[i]} s={40} /></g>); });
    out.push(<Tag key="t" p={[540, 1560]} text="8 wires · all 8 bits at once" col={acc} />);
  }
  if (step === 3) {
    out.push(<Wire key="w" d={tx.d} col={acc} />);
    byte.split("").forEach((c, i) => { const t = local / 140 - i * 0.1; if (t > 0 && t < 1) out.push(<Bit key={i} p={tx.pt(t)} v={c} s={44} />); });
    out.push(<Tag key="t" p={[540, 1560]} text="1 wire · bits one after another" col={acc} />);
  }
  if (step >= 4) {
    out.push(<Wire key="g" d={gnd.d} col="#3a3a3a" w={10} />, <Wire key="r" d={rx.d} col="#2ecc71" />, <Wire key="x" d={tx.d} col="#f1c40f" />);
    [0, 1, 2, 3].forEach((i) => out.push(<Dot key={"a" + i} p={tx.pt(((f / 70) + i / 4) % 1)} col="#ffe066" />));
    [0, 1].forEach((i) => out.push(<Dot key={"b" + i} p={rx.pt(((f / 90) + i / 2) % 1)} col="#7dffb0" />));
    out.push(<Tag key="1" p={eTX} text="TX2" col="#f1c40f" dx={40} dy={0} anchor="start" />, <Tag key="2" p={eRX} text="RX2" col="#2ecc71" dx={-40} dy={10} anchor="end" />,
      <Tag key="3" p={eG} text="GND" col={DIM} dx={-40} dy={10} anchor="end" />, <Tag key="4" p={gRX} text="RX" col="#f1c40f" dx={-40} dy={0} anchor="end" />,
      <Tag key="5" p={gTX} text="TX" col="#2ecc71" dx={-40} dy={-10} anchor="end" />, <Tag key="6" p={gG} text="GND" col={DIM} dx={-40} dy={10} anchor="end" />);
  }
  if (step >= 5) {
    const cells = ["0", ...byte.split(""), "1"]; const y = 300;
    out.push(<rect key="bg" x={50} y={y - 120} width={980} height={200} rx={24} fill="rgba(6,12,11,0.88)" stroke="rgba(190,255,120,0.35)" strokeWidth={3} />);
    cells.forEach((c, i) => out.push(<g key={"c" + i} opacity={ease(local, 6 + i * 4, 12 + i * 4)}><Bit p={[105 + i * 97, y]} v={c} kind={i === 0 ? "start" : i === 9 ? "stop" : "data"} s={70} /></g>));
    out.push(<text key="l1" x={105} y={y - 70} textAnchor="middle" fill={GOLD} fontSize={26} fontWeight={900} fontFamily={SANS}>START</text>,
      <text key="l2" x={105 + 4.5 * 97} y={y - 70} textAnchor="middle" fill={acc} fontSize={26} fontWeight={900} fontFamily={SANS}>8 DATA BITS  ('A' = 01000001)</text>,
      <text key="l3" x={105 + 9 * 97} y={y - 70} textAnchor="middle" fill={GOLD} fontSize={26} fontWeight={900} fontFamily={SANS}>STOP</text>,
      <text key="l4" x={540} y={y + 66} textAnchor="middle" fill={DIM} fontSize={24} fontWeight={700} fontFamily={SANS}>start is always 0 · stop is always 1 · 9600 bits per second</text>);
  }
  return <>{out}</>;
};

const VIS: Record<string, any> = { uart: { C: Uart, photos: [ESP, GPS] } };

export const PhotoShort: React.FC<{ ep: any }> = ({ ep }) => {
  const f = useCurrentFrame(); const acc = ep.accent || "#bdf26b"; const V = VIS[ep.visual];
  let t0 = 0, cur = 0, start = 0;
  ep.beats.forEach((b: any, i: number) => { if (f >= t0) { cur = i; start = t0; } t0 += b.frames || 90; });
  const b = ep.beats[cur]; const step = b.step ?? cur; const prev = cur > 0 ? (ep.beats[cur - 1].step ?? cur - 1) : step; const local = f - start;
  const A = CAM[prev] || CAM[0], B = CAM[step] || CAM[0], k = ease(local, 0, 45);
  const [sc, fx, fy] = A.map((v, i) => v + (B[i] - v) * k);
  const zoom = sc * (1 + 0.015 * Math.sin(f / 80));
  const tf = `translate(${540 - fx * zoom}px, ${960 - fy * zoom}px) scale(${zoom})`;
  const steps = ep.beats.filter((x: any) => x.card && !x.card.noCount).length;
  let n = 0; const ks = ep.beats.map((x: any) => (x.card && !x.card.noCount ? ++n : n));
  let t2 = 0;
  return <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, #18302a 0%, #0b1110 65%)" }}>
    <AbsoluteFill style={{ transform: tf, transformOrigin: "0 0" }}>
      {V.photos.map((P: any, i: number) => <Img key={i} src={staticFile(P.src)} style={{ position: "absolute", left: P.x, top: P.y, width: P.w, filter: "drop-shadow(0 30px 40px rgba(0,0,0,0.7))" }} />)}
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, overflow: "visible" }}>
        <defs><filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b" /><feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge></filter></defs>
        <V.C step={step} local={local} f={f} acc={acc} />
      </svg>
    </AbsoluteFill>
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(11,17,16,0.92) 0%, rgba(11,17,16,0) 18%, rgba(11,17,16,0) 76%, rgba(11,17,16,0.9) 100%)" }} />
    <div style={{ position: "absolute", top: 80, left: 0, right: 0, textAlign: "center", color: TXT, fontFamily: SANS, fontSize: 30, fontWeight: 800, letterSpacing: 4 }}>
      <span style={{ color: acc }}>●</span> {ep.brand || "GETYR ECE"} <span style={{ color: DIM, fontWeight: 600 }}>· {ep.tag || "HOW IT WORKS"}</span></div>
    {ep.beats.map((x: any, i: number) => {
      const from = t2; t2 += x.frames || 90;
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
  return <div style={{ position: "absolute", top: 160, left: 60, right: 60, textAlign: "center", color: TXT, fontSize: 64, fontWeight: 900, fontFamily: SANS, lineHeight: 1.15,
    opacity: a, transform: `translateY(${(1 - a) * 30}px)`, textShadow: "0 6px 30px rgba(0,0,0,0.9)" }}
    dangerouslySetInnerHTML={{ __html: html.replace(/\*(.+?)\*/g, `<span style="color:${acc}">$1</span>`) }} />;
};
