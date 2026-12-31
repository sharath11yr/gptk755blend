// A long 3D lesson: 1920x1080 (or 1080x1920 when ep.portrait). Beats are grouped by scene; each scene is a 3D set.
import React, { useEffect, useMemo, useState } from "react";
import { AbsoluteFill, Audio, Sequence, continueRender, delayRender, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import * as THREE from "three";
import "@fontsource/jetbrains-mono/500.css";
import { SANS } from "../theme";
import { BG, Rig, Studio, makeClock } from "./engine";
import { SETS } from "./numbersystems";
import { kitSet } from "./kit";

export const courseTotal = (ep: any) => ep.beats.reduce((s: number, b: any) => s + (b.frames || 90), 0);
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export const Course3D: React.FC<{ ep: any }> = ({ ep }) => {
  const f = useCurrentFrame(); const { width, height } = useVideoConfig();
  const [ready, setReady] = useState(false); const [h] = useState(() => delayRender("fonts"));
  useEffect(() => { Promise.all([...[500, 600, 700].map((w) => `${w} 96px Inter`), '500 96px "JetBrains Mono"'].map((f) => document.fonts.load(f))).then(() => { setReady(true); continueRender(h); }); }, [h]);
  const scenes: { id: string; title: string; beats: any[]; from: number; dur: number }[] = []; let at = 0; const starts: number[] = [];
  for (const b of ep.beats) { starts.push(at); let s = scenes[scenes.length - 1]; if (!s || s.id !== b.scene) { s = { id: b.scene, title: ep.chapters?.[b.scene] || "", beats: [], from: at, dur: 0 }; scenes.push(s); } s.beats.push(b); s.dur += b.frames; at += b.frames; }
  const si = Math.max(0, scenes.findIndex((s) => f < s.from + s.dur)), sc = scenes[si], sf = f - sc.from;
  const Set = useMemo(() => (ep.sets?.[sc.id] ? kitSet(ep.sets[sc.id]) : SETS[sc.id]), [sc.id]);
  const Pre = useMemo(() => (ep.sets?.[sc.id]?.pre ? kitSet(ep.sets[sc.id].pre) : null), [sc.id]);
  const eb = useMemo(() => (ep.early || []).filter((e: string) => e.startsWith(sc.id + ".")).map((e: string) => +e.split(".")[1]), [sc.id]);  // "scene.2": the first cue of beat 2 of this scene comes at once
  const T = makeClock(sc.beats, sf, !!ep.early?.includes(sc.id), eb), beat = sc.beats[T.b];
  // an opening picture stays until the first cue of the scene
  const k0 = sc.beats.findIndex((b) => b.cues?.length), po = Pre && k0 >= 0 ? 1 - interpolate(sf, [T.at(k0, 1) - 12, T.at(k0, 1) - 1], [0, 1], clamp) : 0;
  const cut = Math.max(interpolate(sf, [0, 9], [si === 0 ? 0 : 1, 0], clamp), interpolate(sf, [sc.dur - 9, sc.dur - 1], [0, 1], clamp));
  const cp = interpolate(T.bf, [8, 20], [0, 1], clamp), S = width / 1920, plate = ep.sets?.[sc.id]?.type === "fpga" ? { background: "rgba(11,15,22,.8)", borderRadius: 8, boxShadow: "0 0 0 12px rgba(11,15,22,.8)" } : {};
  return <AbsoluteFill style={{ background: BG, fontFamily: SANS }}>
    {ready && <ThreeCanvas key={sc.id} width={width} height={height} shadows={{ type: THREE.PCFSoftShadowMap } as any} camera={{ fov: 38, near: 0.1, far: 120 }} gl={{ antialias: true, toneMapping: THREE.NeutralToneMapping, toneMappingExposure: 1.15 } as any}>
      <Studio floor={Set.floor} acc={Set.acc} /><Rig keys={Set.cam} T={T} />{Pre && po > 0 && <group scale={Math.max(0.0001, po * po * (3 - 2 * po))}><Pre.C T={T} /></group>}{(!Pre || po < 0.35) && <Set.C T={T} />}
    </ThreeCanvas>}
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, transparent 60%, rgba(3,5,8,.5) 100%)" }} />
    <AbsoluteFill style={{ background: BG, opacity: cut }} />
    {sc.title && !ep.bare && <div style={{ position: "absolute", left: 64 * S, top: 46 * S, display: "flex", alignItems: "center", gap: 16, color: "#dfe9f8", fontSize: 28, fontWeight: 500, ...plate }}>
      <span style={{ width: 8, height: 34, borderRadius: 4, background: Set.acc }} />{sc.title}</div>}
    {!ep.bare && <div style={{ position: "absolute", right: 64 * S, top: 50 * S, color: "#a9bbd6", fontSize: 26, fontWeight: 700, letterSpacing: 3, ...plate }}>GETYR ECE</div>}
    {beat.cap && !ep.bare && <div style={{ position: "absolute", left: 0, right: 0, bottom: 58, display: "flex", justifyContent: "center", opacity: cp * (1 - cut), transform: `translateY(${(1 - cp) * 16}px)` }}>
      <div style={{ background: "rgba(16,21,29,.92)", color: "#eef2f7", borderRadius: 8, padding: "16px 34px", fontSize: 36, fontWeight: 500, border: "1px solid rgba(255,255,255,.10)", borderLeft: `4px solid ${Set.acc}`, maxWidth: "84%", textAlign: "center" }}>{beat.cap}</div></div>}
    <div style={{ position: "absolute", left: 0, bottom: 0, height: ep.bare ? 0 : 4, width: `${(100 * f) / Math.max(1, at)}%`, background: Set.acc }} />
    {ep.beats.map((b: any, i: number) => b.audio && !ep.bare && <Sequence key={i} from={starts[i]} durationInFrames={b.frames}><Audio src={staticFile(`audio/${b.audio}`)} /></Sequence>)}
  </AbsoluteFill>;
};

// The thumbnail of a lesson: one frame of the lesson itself, with the topic in one big line above it.
export const CourseThumb: React.FC<{ ep: any; t: any }> = ({ ep, t }) => { const n = t.lines.join(" ").length; return <AbsoluteFill style={{ background: BG, fontFamily: SANS }}>
  <AbsoluteFill style={{ WebkitMaskImage: "linear-gradient(90deg, transparent 0%, #000 13%, #000 87%, transparent 100%)", transform: `translate(${t.x ?? 0}%, ${t.y ?? 13}%) scale(${t.scale ?? 0.94})` }}><Course3D ep={{ ...ep, bare: true }} /></AbsoluteFill>
  <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 250, background: `linear-gradient(180deg, ${BG} 0%, ${BG} 72%, transparent 100%)` }} />
  <div style={{ position: "absolute", left: 0, right: 0, top: 34, textAlign: "center", whiteSpace: "nowrap", fontWeight: 700, letterSpacing: -2, lineHeight: 1.1, fontSize: t.size ?? Math.min(130, 1130 / (n * 0.635)) }}><span style={{ color: "#fff" }}>{t.lines[0]} </span><span style={{ color: "#ffb547" }}>{t.lines[1]}</span></div>
  <div style={{ position: "absolute", left: 40, bottom: 30, background: "#ffb547", color: "#0b0f16", borderRadius: 10, padding: "8px 22px", fontSize: 34, fontWeight: 700 }}>Lesson {t.n}</div>
</AbsoluteFill>; };
