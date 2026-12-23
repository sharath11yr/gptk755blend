import React from "react";
import { AbsoluteFill, Audio, Composition, Freeze, Sequence, staticFile, useCurrentFrame, interpolate } from "remotion";
import { Frame } from "./Frame";
import { Title, Ship, MapScene, Counter, Bars, Facts, Clock, Timeline, Quote, Outro, Depth, Valve, Silicon, Mosfet, Circuit, Binary } from "./scenes";
import { C, SERIF, SANS, fade } from "./theme";
import { LabFrame, LAB_SCENES, setTheme, ThumbLab } from "./lab";
import { DOMAIN_SCENES } from "./domains";
import { STORY_SCENES } from "./story";
import { VISUAL_SCENES } from "./visuals";
import { ANALOG_SCENES } from "./analog";
import { SolveScene } from "./solve";
import { StickScene } from "./stick";
import { SagaScene } from "./saga";
const SOLVE_SCENES: Record<string, any> = { solve: SolveScene, stick: StickScene, saga: SagaScene };
import { ChannelIntro, ChannelOutro } from "./brand";
import { FlowIntro, FlowOutro } from "./flow";
import { FlowIntro2, FlowOutro2 } from "./flow2";
import sample from "../episodes/titanic.json";
import { EceShort, shortTotal } from "./eceshort";
import { StoryShort, storyTotal } from "./storyshort";
import { Course3D, CourseThumb, courseTotal } from "./course/Course3D";
import { TallShort, tallTotal } from "./course/tall";
import { Story3D, story3dTotal } from "./story3d";
import { PhotoShort, photoTotal } from "./photoshort";
const ECE_SAMPLE = { subject: "digital", topic: "sample", beats: [{ role: "hook", show: "ECE Short", frames: 60 }], visual: { kind: "chain", n: 10 } };

const FPS = 30;
const SCENES: Record<string, React.FC<any>> = { title: Title, ship: Ship, map: MapScene, counter: Counter, bars: Bars,
  facts: Facts, clock: Clock, timeline: Timeline, quote: Quote, outro: Outro, depth: Depth, valve: Valve, silicon: Silicon, mosfet: Mosfet, circuit: Circuit, binary: Binary };
const framesOf = (s: any) => s.frames || Math.round((s.narration.split(" ").length / 2.4 + 1.2) * FPS);

const shortScenes = (ep: any) => (ep.short_scenes || []).map((s: any, i: number) => ({ ...s, idx: `sh${i}` }));
const Film: React.FC<{ ep: any; pick?: number[]; hook?: string; short?: boolean }> = ({ ep, pick, hook, short }) => {
  if (short && !ep.short_scenes) { pick = ep.short; hook = ep.short_hook; }  // never a sample's leftovers
  const scenes = short && ep.short_scenes ? shortScenes(ep)
    : (pick ? pick.map((i) => ({ ...ep.scenes[i], idx: i })) : ep.scenes.map((s: any, i: number) => ({ ...s, idx: i })));
  if (short && ep.short_scenes) hook = undefined;  // a written Short opens on its own hook scene
  let at = hook ? 75 : 0;
  const lab = ep.style === "lab"; if (lab) setTheme(ep.theme);
  const all = scenes.reduce((a: number, s: any) => a + framesOf(s), 0) || 1;
  return (
    <AbsoluteFill style={{ background: C.bg0 }}>
      {hook && <Sequence durationInFrames={75}><Hook text={hook} tag={ep.tag} /></Sequence>}
      {scenes.map((s: any) => {
        const d = framesOf(s); const from = at; at += d; const Comp = LAB_SCENES[s.type] || DOMAIN_SCENES[s.type] || STORY_SCENES[s.type] || VISUAL_SCENES[s.type] || ANALOG_SCENES[s.type] || SOLVE_SCENES[s.type] || SCENES[s.type];
        const vis = s.type === "cover" && s.visual ? (LAB_SCENES[s.visual.type] || DOMAIN_SCENES[s.visual.type] || STORY_SCENES[s.visual.type] || VISUAL_SCENES[s.visual.type]) : undefined;
        // opening and ending play over the lesson's main animation (never a static card)
        const bgScene = lab && !ep.plain_titles && (s.type === "lab-title" || s.type === "lab-outro") ? mainVisual(ep) : null;
        const Bg = bgScene ? (LAB_SCENES[bgScene.type] || DOMAIN_SCENES[bgScene.type] || STORY_SCENES[bgScene.type] || VISUAL_SCENES[bgScene.type]) : undefined;
        return (
          <Sequence key={s.idx} from={from} durationInFrames={d}>
            {lab ? <LabFrame caption={s.narration} dur={d} scene={s} ep={ep} progress={(from + d) / all}>{Bg && <AbsoluteFill style={{ opacity: 0.75 }}><Bg {...bgScene} dur={d} /></AbsoluteFill>}{ep.story && short && s.type !== "stick" && s.type !== "saga" && s.type !== "cover" ? <><AbsoluteFill style={{ transform: "translateY(-20%)" }}><Comp {...s} dur={d} Visual={vis} /></AbsoluteFill><StickScene pose="point" say={s.volt_say || "Watch closely!"} name="Volt" dur={d} bubbleY={1060} /></> : <Comp {...s} dur={d} Visual={vis} />}</LabFrame>
                 : <Frame caption={s.narration} dur={d}><Comp {...s} dur={d} /></Frame>}
            {s.audio && <Audio src={staticFile(`audio/${s.audio_key || "s" + s.idx}.mp3`)} />}
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};

const Hook: React.FC<{ text: string; tag?: string }> = ({ text, tag = "GETYR STUDIO" }) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ background: C.bg0, alignItems: "center", justifyContent: "center", textAlign: "center", padding: "0 8%" }}>
    <div style={{ fontFamily: SERIF, fontSize: 92, color: C.text, opacity: fade(f, 0, 12), transform: `scale(${interpolate(f, [0, 75], [1.1, 1])})` }}>{text}</div>
    <div style={{ fontFamily: SANS, fontSize: 34, letterSpacing: 8, color: C.gold, marginTop: 40, opacity: fade(f, 20) }}>{tag}</div>
  </AbsoluteFill>;
};

const total = (ep: any, pick?: number[], hook?: boolean, short?: boolean) =>
  short && ep.short_scenes ? ep.short_scenes.reduce((a: number, s: any) => a + framesOf(s), 0)
  : (pick ? pick.map((i) => ep.scenes[i]) : ep.scenes).reduce((a: number, s: any) => a + framesOf(s), hook ? 75 : 0);

const MAIN = ["rectifier", "image", "code", "network", "story", "screen", "installer", "chart", "diagram", "array", "terminal", "capacitor", "wave", "phone", "flow"];
const mainVisual = (ep: any) => {
  const pool = (ep.scenes || []).filter((x: any) => MAIN.includes(x.type));
  return pool.sort((a: any, b: any) => MAIN.indexOf(a.type) - MAIN.indexOf(b.type))[0] || null;
};
// the most visual scene of the lesson becomes the thumbnail background
const VISUAL = ["rectifier", "image", "code", "network", "story", "screen", "installer", "chart", "diagram", "array", "terminal", "capacitor", "wave", "phone", "flow", "formula"];
const Thumb: React.FC<{ ep: any }> = ({ ep }) => {
  setTheme(ep.theme);
  const pick = (ep.scenes || []).map((s: any, i: number) => [VISUAL.indexOf(s.type), i]).filter(([r]: number[]) => r >= 0)
    .sort((a: number[], b: number[]) => a[0] - b[0] || a[1] - b[1])[0];
  const scene = pick ? { ...ep.scenes[pick[1]], frames: 300 } : null;
  const Scene = scene ? (LAB_SCENES[scene.type] || DOMAIN_SCENES[scene.type] || STORY_SCENES[scene.type] || VISUAL_SCENES[scene.type]) : undefined;
  return <Sequence from={-200}><ThumbLab ep={ep} Scene={Scene} scene={scene} /></Sequence>;
};

export const Root: React.FC = () => (
  <>
    <Composition id="ChannelIntro" component={ChannelIntro as any} fps={30} width={1920} height={1080} durationInFrames={150} defaultProps={{ name: "GETYR", tagline: "Learn how things really work", theme: "ece" }} />
    <Composition id="FlowIntro2" component={FlowIntro2} fps={30} width={1920} height={1080} durationInFrames={180} />
    <Composition id="FlowOutro2" component={FlowOutro2} fps={30} width={1920} height={1080} durationInFrames={240} />
    <Composition id="FlowIntro" component={FlowIntro} fps={30} width={1920} height={1080} durationInFrames={180} />
    <Composition id="FlowOutro" component={FlowOutro} fps={30} width={1920} height={1080} durationInFrames={240} />
    <Composition id="ChannelOutro" component={ChannelOutro as any} fps={30} width={1920} height={1080} durationInFrames={450} defaultProps={{ name: "GETYR", theme: "ece" }} />
    <Composition id="Thumbnail" component={Thumb as any} fps={FPS} width={1280} height={720} durationInFrames={1} defaultProps={{ ep: sample }} />
    <Composition id="Explainer" component={Film as any} fps={FPS} width={1920} height={1080} durationInFrames={total(sample)}
      defaultProps={{ ep: sample }} calculateMetadata={({ props }: any) => ({ durationInFrames: total(props.ep) })} />
    <Composition id="Short" component={Film as any} fps={FPS} width={1080} height={1920} durationInFrames={total(sample, sample.short, true)}
      defaultProps={{ ep: sample, short: true }}
      calculateMetadata={({ props }: any) => ({ durationInFrames: total(props.ep, props.ep.short, !props.ep.short_scenes, true) })} />
    <Composition id="EceShort" component={EceShort as any} fps={30} width={1080} height={1920} durationInFrames={60}
      defaultProps={{ ep: ECE_SAMPLE }} calculateMetadata={({ props }: any) => ({ durationInFrames: shortTotal(props.ep) })} />
    <Composition id="Course3D" component={Course3D as any} fps={30} width={1920} height={1080} durationInFrames={60}
      defaultProps={{ ep: { beats: [{ scene: "title", say: "", cues: [], frames: 60 }] } }} calculateMetadata={({ props }: any) => ({ durationInFrames: courseTotal(props.ep) })} />
    <Composition id="CourseThumb" component={CourseThumb as any} fps={30} width={1280} height={720} durationInFrames={1} defaultProps={{ ep: { beats: [{ scene: "title", say: "", cues: [], frames: 60 }] }, t: { lines: ["TITLE"], n: 1 } }} calculateMetadata={({ props }: any) => ({ durationInFrames: courseTotal(props.ep) })} />
    <Composition id="TallShort" component={TallShort as any} fps={30} width={1080} height={1920} durationInFrames={60}
      defaultProps={{ ep: { small: "", ask: "?", ans: "", blocks: [], beats: [{ scene: "s", say: "", cues: [], frames: 60 }] } }} calculateMetadata={({ props }: any) => ({ durationInFrames: tallTotal(props.ep) })} />
    <Composition id="PhotoShort" component={PhotoShort as any} fps={30} width={1080} height={1920} durationInFrames={60}
      defaultProps={{ ep: { visual: "uart", beats: [{ step: 0, frames: 60 }] } }} calculateMetadata={({ props }: any) => ({ durationInFrames: photoTotal(props.ep) })} />
    <Composition id="Story3D" component={Story3D as any} fps={30} width={1080} height={1920} durationInFrames={60}
      defaultProps={{ ep: { visual: "uart", beats: [{ step: 0, frames: 60 }] } }} calculateMetadata={({ props }: any) => ({ durationInFrames: story3dTotal(props.ep) })} />
    <Composition id="StoryShort" component={StoryShort as any} fps={30} width={1080} height={1920} durationInFrames={60}
      defaultProps={{ ep: { visual: "uart", beats: [{ step: 0, frames: 60 }] } }} calculateMetadata={({ props }: any) => ({ durationInFrames: storyTotal(props.ep) })} />
  </>
);
