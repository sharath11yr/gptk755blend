// Story Shorts (9:16): question -> problem -> simple idea -> how it works in a real device -> question.
// Dark "product render" look: drawn devices with gradients/shadows, glowing data, one caption card per step.
// ep = { brand, tag, accent, visual, beats:[{say, frames, audio, hook?, card?:{title,text,icon}, step}] }
import React from "react";
import { AbsoluteFill, Audio, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SANS } from "./theme";

const BG = "#0b1110", BG2 = "#132320", CARD = "rgba(16,30,27,0.92)", LINE = "rgba(190,255,120,0.35)";
const TXT = "#eef6ee", DIM = "#9fb3a8";
const W = 1080;

export const storyTotal = (ep: any) => ep.beats.reduce((s: number, b: any) => s + (b.frames || 90), 0);

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = (f: number, a: number, b: number) => interpolate(f, [a, b], [0, 1], clamp);

// ---------------------------------------------------------------- shared drawn parts
const Defs: React.FC<{ acc: string }> = ({ acc }) => (
  <defs>
    <linearGradient id="pcb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#1d3b6e" /><stop offset="1" stopColor="#0f2447" /></linearGradient>
    <linearGradient id="pcb2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#2c6b3b" /><stop offset="1" stopColor="#163d22" /></linearGradient>
    <linearGradient id="chip" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#2a2f33" /><stop offset="1" stopColor="#0d1012" /></linearGradient>
    <linearGradient id="metal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#dfe6ea" /><stop offset="1" stopColor="#8d989f" /></linearGradient>
    <linearGradient id="phone" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#2b3236" /><stop offset="1" stopColor="#111518" /></linearGradient>
    <linearGradient id="screen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#14202a" /><stop offset="1" stopColor="#0a1218" /></linearGradient>
    <radialGradient id="floor" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor={acc} stopOpacity="0.18" /><stop offset="1" stopColor={acc} stopOpacity="0" /></radialGradient>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7" result="b" /><feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge></filter>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="18" stdDeviation="18" floodColor="#000" floodOpacity="0.6" /></filter>
  </defs>
);

const Chip: React.FC<{ x: number; y: number; w: number; h: number; label?: string; pins?: number }> = ({ x, y, w, h, label, pins = 6 }) => (
  <g>
    {Array.from({ length: pins }).map((_, i) => {
      const px = x + 12 + (i * (w - 24)) / Math.max(1, pins - 1);
      return <g key={i}><rect x={px - 4} y={y - 10} width={8} height={12} fill="url(#metal)" /><rect x={px - 4} y={y + h - 2} width={8} height={12} fill="url(#metal)" /></g>;
    })}
    <rect x={x} y={y} width={w} height={h} rx={6} fill="url(#chip)" stroke="#3b4248" strokeWidth={2} />
    <circle cx={x + 14} cy={y + 14} r={4} fill="#3b4248" />
    {label && <text x={x + w / 2} y={y + h / 2 + 8} fill="#b9c4ca" fontSize={22} fontFamily={SANS} fontWeight={700} textAnchor="middle">{label}</text>}
  </g>
);

// A dev board (ESP32-like): blue PCB, metal-can module, header pins, labelled pins on the right edge.
const Board: React.FC<any> =
  ({ x, y, w, h, name, fill = "url(#pcb)", pins, hl = [], acc, left }: any) => (
  <g filter="url(#shadow)">
    <rect x={x} y={y} width={w} height={h} rx={18} fill={fill} stroke="#5a7ea8" strokeOpacity={0.35} strokeWidth={2} />
    {[0, 1, 2, 3].map((i) => <circle key={i} cx={x + (i % 2 ? w - 20 : 20)} cy={y + (i > 1 ? h - 20 : 20)} r={8} fill="#0a1424" stroke="url(#metal)" strokeWidth={3} />)}
    <text x={x + 30} y={y + 50} fill="#cfe0f5" fontSize={26} fontFamily={SANS} fontWeight={800} letterSpacing={2}>{name}</text>
    {pins.map((p, i) => {
      const py = y + 90 + i * ((h - 130) / Math.max(1, pins.length - 1));
      const on = hl.includes(p);
      const px = left ? x + 12 : x + w - 34;
      return <g key={p}><rect x={px} y={py - 11} width={22} height={22} rx={3} fill="#111" stroke={on ? acc : "url(#metal)"} strokeWidth={on ? 4 : 3} />
        <text x={left ? x + 44 : x + w - 44} y={py + 8} fill={on ? acc : "#a9bfd6"} fontSize={22} fontFamily={SANS} fontWeight={700} textAnchor={left ? "start" : "end"}>{p}</text></g>;
    })}
  </g>
);

// glowing particles moving along a straight segment
const Flow: React.FC<{ x1: number; y1: number; x2: number; y2: number; f: number; col: string; n?: number; speed?: number; bits?: string }> =
  ({ x1, y1, x2, y2, f, col, n = 4, speed = 0.012, bits }) => (
  <g filter="url(#glow)">
    {Array.from({ length: n }).map((_, i) => {
      const t = ((f * speed + i / n) % 1);
      const x = x1 + (x2 - x1) * t, y = y1 + (y2 - y1) * t;
      return bits ? <text key={i} x={x} y={y + 10} fill={col} fontSize={30} fontFamily="monospace" fontWeight={800} textAnchor="middle">{bits[i % bits.length]}</text>
        : <circle key={i} cx={x} cy={y} r={9} fill={col} />;
    })}
  </g>
);

const Wire: React.FC<{ d: string; col: string; on?: boolean; w?: number }> = ({ d, col, on = true, w = 10 }) => (
  <g><path d={d} fill="none" stroke="#05080a" strokeWidth={w + 6} strokeLinecap="round" />
    <path d={d} fill="none" stroke={col} strokeOpacity={on ? 1 : 0.35} strokeWidth={w} strokeLinecap="round" /></g>
);

// ---------------------------------------------------------------- ECE: how two chips talk (UART)
const Uart: React.FC<{ step: number; f: number; acc: string }> = ({ step, f, acc }) => {
  const byte = "01000001";
  const ax = 70, bx = 640, by = 330;
  if (step <= 1) {   // the data: a reading becomes one byte
    const a = ease(f, 0, 25);
    return <g opacity={a}>
      <Board x={ax} y={by} w={380} h={520} name="ESP32" pins={["3V3", "TX", "RX", "GND"]} acc={acc} />
      <Board x={bx} y={by + 80} w={370} h={360} name="SENSOR" fill="url(#pcb2)" pins={["VCC", "TX", "RX", "GND"]} acc={acc} left />
      <Chip x={ax + 70} y={by + 150} w={200} h={200} label="CPU" pins={7} />
      <Chip x={bx + 90} y={by + 210} w={150} h={110} label="TEMP" pins={5} />
      {step === 1 && <g>
        <rect x={140} y={1010} width={800} height={130} rx={24} fill="rgba(0,0,0,0.45)" stroke={LINE} strokeWidth={3} />
        {byte.split("").map((c, i) => <text key={i} x={200 + i * 98} y={1095} fill={c === "1" ? acc : "#6d8077"} fontSize={78} fontFamily="monospace" fontWeight={800} textAnchor="middle"
          opacity={ease(f, i * 4, i * 4 + 10)}>{c}</text>)}
        <text x={540} y={1200} fill={DIM} fontSize={34} fontFamily={SANS} fontWeight={600} textAnchor="middle">65  =  01000001  =  8 bits  =  1 byte</text>
      </g>}
    </g>;
  }
  if (step === 2 || step === 3) {   // parallel (8 wires) vs serial (1 wire)
    const par = step === 2;
    return <g>
      <Chip x={90} y={420} w={230} h={520} label="CHIP A" pins={8} />
      <Chip x={760} y={420} w={230} h={520} label="CHIP B" pins={8} />
      {par ? byte.split("").map((c, i) => {
        const y = 470 + i * 60;
        return <g key={i}><Wire d={`M 320 ${y} L 760 ${y}`} col={["#e74c3c", "#f39c12", "#f1c40f", "#2ecc71", "#1abc9c", "#3498db", "#9b59b6", "#ecf0f1"][i]} w={7} />
          <text x={320 + 440 * Math.min(1, ease(f, 10, 60))} y={y - 10} fill={acc} fontSize={34} fontFamily="monospace" fontWeight={800} textAnchor="middle" filter="url(#glow)">{c}</text></g>;
      }) : <g>
        {byte.split("").map((_, i) => <line key={i} x1={320} y1={470 + i * 60} x2={420} y2={680} stroke="#3a4a44" strokeWidth={4} />)}
        <Wire d="M 420 680 L 760 680" col={acc} w={12} />
        <Flow x1={430} y1={650} x2={750} y2={650} f={f} col={acc} n={8} speed={0.006} bits={byte} />
      </g>}
      <text x={540} y={1060} fill={TXT} fontSize={44} fontFamily={SANS} fontWeight={800} textAnchor="middle">{par ? "8 wires · all bits at once" : "1 wire · bits one after another"}</text>
      <text x={540} y={1120} fill={DIM} fontSize={32} fontFamily={SANS} fontWeight={600} textAnchor="middle">{par ? "fast, but bulky and messy" : "fewer wires → small, cheap, reliable"}</text>
    </g>;
  }
  // step 4+: the real wiring, then the frame
  const txrx = step >= 4;
  return <g>
    <Board x={ax} y={by} w={380} h={520} name="ESP32" pins={["3V3", "TX", "RX", "GND"]} hl={txrx ? ["TX", "RX", "GND"] : []} acc={acc} />
    <Board x={bx} y={by + 80} w={370} h={360} name="SENSOR" fill="url(#pcb2)" pins={["VCC", "TX", "RX", "GND"]} hl={["TX", "RX", "GND"]} acc={acc} left />
    <Chip x={ax + 70} y={by + 150} w={200} h={200} label="CPU" pins={7} />
    {/* cross-over wiring: board pins are on each right edge; sensor pins drawn on its left via wires */}
    <Wire d={`M ${ax + 368} 550 C 560 550, 560 653, ${bx + 12} 653`} col="#f1c40f" />
    <Wire d={`M ${ax + 368} 680 C 560 680, 560 577, ${bx + 12} 577`} col="#2ecc71" />
    <Wire d={`M ${ax + 368} 810 C 560 810, 560 730, ${bx + 12} 730`} col="#3a3a3a" w={12} />
    <Flow x1={ax + 380} y1={550} x2={bx + 12} y2={653} f={f} col="#f1c40f" n={5} />
    <Flow x1={bx + 12} y1={577} x2={ax + 380} y2={680} f={f + 40} col="#2ecc71" n={3} />
    <text x={548} y={510} fill="#f1c40f" fontSize={28} fontFamily={SANS} fontWeight={800} textAnchor="middle">TX → RX</text>
    <text x={548} y={760} fill="#2ecc71" fontSize={28} fontFamily={SANS} fontWeight={800} textAnchor="middle">RX ← TX</text>
    <text x={548} y={860} fill={DIM} fontSize={26} fontFamily={SANS} fontWeight={700} textAnchor="middle">GND shared</text>
    {step >= 5 && (() => {
      const cells = ["S", ...byte.split(""), "P"]; const a = ease(f, 0, 20);
      return <g opacity={a}>
        <rect x={60} y={980} width={960} height={190} rx={24} fill="rgba(0,0,0,0.5)" stroke={LINE} strokeWidth={3} />
        {cells.map((c, i) => {
          const edge = i === 0 || i === cells.length - 1; const x = 105 + i * 87;
          return <g key={i} opacity={ease(f, 8 + i * 4, 14 + i * 4)}>
            <rect x={x - 38} y={1010} width={76} height={90} rx={12} fill={edge ? "rgba(241,196,15,0.18)" : "rgba(190,255,120,0.10)"} stroke={edge ? "#f1c40f" : acc} strokeWidth={3} />
            <text x={x} y={1072} fill={edge ? "#f1c40f" : TXT} fontSize={44} fontFamily="monospace" fontWeight={800} textAnchor="middle">{c}</text></g>;
        })}
        <text x={540} y={1145} fill={DIM} fontSize={30} fontFamily={SANS} fontWeight={700} textAnchor="middle">start · 8 data bits · stop   @ 9600 baud</text>
      </g>;
    })()}
  </g>;
};

// ---------------------------------------------------------------- Cyber: active attack (message modification)
const Phone: React.FC<{ x: number; y: number; name: string; col: string; msg?: string; bad?: boolean; acc: string }> = ({ x, y, name, col, msg, bad, acc }) => (
  <g filter="url(#shadow)">
    <rect x={x} y={y} width={250} height={470} rx={40} fill="url(#phone)" stroke="#4a545a" strokeWidth={4} />
    <rect x={x + 16} y={y + 40} width={218} height={390} rx={22} fill="url(#screen)" />
    <rect x={x + 95} y={y + 16} width={60} height={10} rx={5} fill="#0a0d0f" />
    <circle cx={x + 125} cy={y + 110} r={42} fill={col} opacity={0.9} />
    <text x={x + 125} y={y + 124} fill="#0b1110" fontSize={40} fontFamily={SANS} fontWeight={900} textAnchor="middle">{name[0]}</text>
    <text x={x + 125} y={y + 200} fill={TXT} fontSize={32} fontFamily={SANS} fontWeight={800} textAnchor="middle">{name}</text>
    {msg && <g><rect x={x + 30} y={y + 250} width={190} height={84} rx={18} fill={bad ? "rgba(231,76,60,0.25)" : "rgba(190,255,120,0.14)"} stroke={bad ? "#e74c3c" : acc} strokeWidth={3} />
      <text x={x + 125} y={y + 302} fill={bad ? "#ff8a80" : TXT} fontSize={28} fontFamily={SANS} fontWeight={800} textAnchor="middle">{msg}</text></g>}
  </g>
);

const Packet: React.FC<{ x: number; y: number; text: string; bad?: boolean; acc: string; lock?: boolean }> = ({ x, y, text, bad, acc, lock }) => (
  <g transform={`translate(${x},${y})`} filter="url(#glow)">
    <rect x={-110} y={-48} width={220} height={96} rx={16} fill={bad ? "#3a1512" : "#16301f"} stroke={bad ? "#e74c3c" : acc} strokeWidth={4} />
    <polyline points="-110,-48 0,8 110,-48" fill="none" stroke={bad ? "#e74c3c" : acc} strokeWidth={3} opacity={0.6} />
    <text x={0} y={36} fill={bad ? "#ff8a80" : TXT} fontSize={28} fontFamily={SANS} fontWeight={800} textAnchor="middle">{text}</text>
    {lock && <g transform="translate(92,-62)"><rect x={-20} y={-6} width={40} height={32} rx={6} fill="#f1c40f" /><path d="M -12 -6 v -10 a 12 12 0 0 1 24 0 v 10" fill="none" stroke="#f1c40f" strokeWidth={5} /></g>}
  </g>
);

const Attack: React.FC<{ step: number; f: number; acc: string }> = ({ step, f, acc }) => {
  const ay = 430, aX = 30, bX = 780;
  const path = (t: number) => ({ x: aX + 250 + (bX - aX - 250) * t, y: ay + 235 - Math.sin(Math.PI * t) * 180 });
  const t = interpolate(f, [15, 150], [0, 1], clamp);
  const ok = "Pay ₹500", bad = "Pay ₹50,000";
  const net = <g opacity={0.5}>{[0, 1, 2, 3, 4].map((i) => <circle key={i} cx={300 + i * 120} cy={ay + 235 - Math.sin(Math.PI * (0.1 + i * 0.2)) * 180} r={10} fill="#355046" />)}
    <path d={`M ${aX + 250} ${ay + 235} Q 540 ${ay - 125} ${bX} ${ay + 235}`} fill="none" stroke="#355046" strokeWidth={4} strokeDasharray="10 14" /></g>;
  if (step === 0) {
    return <g><Phone x={aX} y={ay} name="Alice" col="#7fd1ff" msg={ok} acc={acc} /><Phone x={bX} y={ay} name="Bob" col="#ffd27f" msg={bad} bad acc={acc} />
      <text x={540} y={ay + 250} fill="#ff8a80" fontSize={110} fontFamily={SANS} fontWeight={900} textAnchor="middle" opacity={ease(f, 20, 40)}>?</text></g>;
  }
  if (step === 1) {   // normal delivery
    const p = path(t);
    return <g>{net}<Phone x={aX} y={ay} name="Alice" col="#7fd1ff" msg={ok} acc={acc} /><Phone x={bX} y={ay} name="Bob" col="#ffd27f" msg={t > 0.98 ? ok : undefined} acc={acc} />
      {t < 0.97 && <Packet x={p.x} y={p.y} text={ok} acc={acc} />}</g>;
  }
  const mid = path(0.5);
  const eveX = 410, eveY = 1080;
  if (step === 2) {   // passive: Eve copies, Bob still gets the real message
    const p = path(t);
    return <g>{net}<Phone x={aX} y={ay} name="Alice" col="#7fd1ff" msg={ok} acc={acc} /><Phone x={bX} y={ay} name="Bob" col="#ffd27f" msg={t > 0.98 ? ok : undefined} acc={acc} />
      {t < 0.97 && <Packet x={p.x} y={p.y} text={ok} acc={acc} />}
      <g filter="url(#shadow)"><rect x={eveX} y={eveY} width={260} height={170} rx={20} fill="url(#phone)" stroke="#4a545a" strokeWidth={4} />
        <text x={eveX + 130} y={eveY + 60} fill="#b39ddb" fontSize={32} fontFamily={SANS} fontWeight={800} textAnchor="middle">Eve (listens)</text>
        {t > 0.5 && <text x={eveX + 130} y={eveY + 120} fill="#b39ddb" fontSize={30} fontFamily={SANS} fontWeight={700} textAnchor="middle">copy: {ok}</text>}</g>
      <line x1={mid.x} y1={mid.y + 50} x2={eveX + 130} y2={eveY} stroke="#b39ddb" strokeWidth={4} strokeDasharray="8 10" opacity={t > 0.45 ? 1 : 0.3} /></g>;
  }
  // step 3+: Mallory in the middle catches and edits
  const caught = t > 0.5; const edit = ease(f, 75, 100); const go = interpolate(f, [100, 170], [0.5, 1], clamp);
  const p = step >= 4 ? path(1) : caught ? (edit < 1 ? mid : path(go)) : path(t);
  const txt = step >= 4 || edit > 0.5 ? bad : ok;
  const defense = step >= 5;
  return <g>{net}<Phone x={aX} y={ay} name="Alice" col="#7fd1ff" msg={ok} acc={acc} />
    <Phone x={bX} y={ay} name="Bob" col="#ffd27f" msg={step >= 4 || (go > 0.98 && edit >= 1) ? (defense ? "REJECTED" : bad) : undefined} bad acc={acc} />
    <g filter="url(#shadow)"><rect x={eveX - 20} y={eveY - 60} width={300} height={200} rx={20} fill="#1d0f10" stroke="#e74c3c" strokeWidth={4} />
      <text x={eveX + 130} y={eveY + 5} fill="#ff8a80" fontSize={34} fontFamily={SANS} fontWeight={900} textAnchor="middle">Mallory</text>
      <text x={eveX + 130} y={eveY + 55} fill="#ff8a80" fontSize={26} fontFamily={SANS} fontWeight={700} textAnchor="middle">in the middle</text>
      {caught && edit < 1 && step === 3 && <text x={eveX + 130} y={eveY + 105} fill="#ffd27f" fontSize={28} fontFamily={SANS} fontWeight={800} textAnchor="middle">editing…</text>}</g>
    <line x1={mid.x} y1={mid.y + 50} x2={eveX + 130} y2={eveY - 60} stroke="#e74c3c" strokeWidth={5} opacity={caught ? 1 : 0.3} />
    {step === 3 && go < 0.97 && <Packet x={p.x} y={p.y} text={txt} bad={txt === bad} acc={acc} />}
    {defense && <g opacity={ease(f, 10, 30)}>
      <rect x={90} y={1245} width={900} height={120} rx={22} fill="rgba(0,0,0,0.5)" stroke="#f1c40f" strokeWidth={3} />
      <text x={540} y={1293} fill="#f1c40f" fontSize={32} fontFamily={SANS} fontWeight={800} textAnchor="middle">fingerprint (hash) signed by Alice</text>
      <text x={540} y={1341} fill={TXT} fontSize={30} fontFamily={SANS} fontWeight={700} textAnchor="middle">message changed → fingerprint doesn't match → rejected</text></g>}
  </g>;
};

const VIS: Record<string, React.FC<{ step: number; f: number; acc: string }>> = { uart: Uart, attack: Attack };

// ---------------------------------------------------------------- frame
export const Card: React.FC<{ c: any; i: number; n: number; acc: string }> = ({ c, i, n, acc }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const s = spring({ frame: f, fps, config: { damping: 16 } });
  return <div style={{ position: "absolute", left: 50, right: 50, bottom: 170, transform: `translateY(${(1 - s) * 60}px)`, opacity: s,
    background: CARD, border: `2px solid ${LINE}`, borderRadius: 30, padding: "30px 36px", display: "flex", gap: 28, alignItems: "center" }}>
    <div style={{ width: 92, height: 92, borderRadius: 46, border: `3px solid ${acc}`, display: "flex", alignItems: "center", justifyContent: "center",
      color: acc, fontSize: 46, fontFamily: SANS, fontWeight: 900, flexShrink: 0 }}>{c.icon || "•"}</div>
    <div style={{ flex: 1 }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline" }}>
        <div style={{ color: TXT, fontSize: 46, fontWeight: 800, fontFamily: SANS }}>{c.title}</div>
        {!c.noCount && <div style={{ color: DIM, fontSize: 28, fontFamily: SANS }}>{i}/{n}</div>}</div>
      <div style={{ color: DIM, fontSize: 34, fontFamily: SANS, marginTop: 8, lineHeight: 1.3 }}>{c.text}</div>
    </div>
  </div>;
};

const BeatView: React.FC<{ ep: any; b: any; idx: number; n: number }> = ({ ep, b, idx, n }) => {
  const f = useCurrentFrame(); const acc = ep.accent || "#bdf26b"; const V = VIS[ep.visual];
  return <AbsoluteFill>
    {b.audio && <Audio src={staticFile(`audio/${b.audio}`)} />}
    <svg width={W} height={1920} viewBox={`0 0 ${W} 1920`} style={{ position: "absolute", inset: 0 }}>
      <Defs acc={acc} />
      <ellipse cx={540} cy={1000} rx={520} ry={160} fill="url(#floor)" />
      <g transform="translate(0,170)">{V && <V step={b.step ?? idx} f={f} acc={acc} />}</g>
    </svg>
    {b.hook && <div style={{ position: "absolute", top: 190, left: 60, right: 60, textAlign: "center", color: TXT, fontSize: 64, fontWeight: 900, fontFamily: SANS, lineHeight: 1.15,
      opacity: ease(f, 0, 12), transform: `translateY(${(1 - ease(f, 0, 12)) * 30}px)` }}
      dangerouslySetInnerHTML={{ __html: b.hook.replace(/\*(.+?)\*/g, `<span style="color:${acc}">$1</span>`) }} />}
    {b.card && <Card c={b.card} i={b.card.k ?? idx} n={b.card.n ?? n} acc={acc} />}
  </AbsoluteFill>;
};

export const StoryShort: React.FC<{ ep: any }> = ({ ep }) => {
  const acc = ep.accent || "#bdf26b"; let at = 0;
  const steps = ep.beats.filter((b: any) => b.card && !b.card.noCount).length;
  let k = 0;
  return <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 45%, ${BG2} 0%, ${BG} 70%)` }}>
    <div style={{ position: "absolute", top: 80, left: 0, right: 0, textAlign: "center", color: TXT, fontFamily: SANS, fontSize: 30, fontWeight: 800, letterSpacing: 4 }}>
      <span style={{ color: acc }}>●</span> {ep.brand || "GETYR ECE"} <span style={{ color: DIM, fontWeight: 600 }}>· {ep.tag || "HOW IT WORKS"}</span></div>
    {ep.beats.map((b: any, i: number) => {
      const from = at; at += b.frames || 90;
      if (b.card && !b.card.noCount) { k += 1; b = { ...b, card: { ...b.card, k, n: steps } }; }
      return <Sequence key={i} from={from} durationInFrames={b.frames || 90}><BeatView ep={ep} b={b} idx={i} n={steps} /></Sequence>;
    })}
  </AbsoluteFill>;
};
