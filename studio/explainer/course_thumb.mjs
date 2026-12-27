// Thumbnail of a lesson: node course_thumb.mjs <ep> <out.jpg> [props.json]   (picture: "thumb" in episodes/course/publish.json: scene, beat inside the scene, at 0..1)
import { bundle } from "@remotion/bundler"; import { renderStill, selectComposition } from "@remotion/renderer"; import fs from "fs";
const [name, out, props = "props.json"] = process.argv.slice(2); const ep = JSON.parse(fs.readFileSync(props)).ep, L = JSON.parse(fs.readFileSync(`episodes/course/${name.startsWith("gq") ? "publish_gate" : name.startsWith("an_") ? "publish_analog" : "publish"}.json`)).find((x) => x.ep === name);
const h = L.thumb, idx = ep.beats.map((b, i) => [b, i]).filter(([b]) => b.scene === h.scene).map(([, i]) => i), k = idx[h.beat === undefined ? idx.length - 1 : h.beat]; if (k === undefined) throw new Error(`no scene ${h.scene}`);
const frame = ep.beats.slice(0, k).reduce((s, b) => s + b.frames, 0) + Math.round(ep.beats[k].frames * (h.at ?? 0.93));
const inputProps = { ep, t: { ...h, n: L.n, word: name.startsWith("gq") ? "Question" : "Lesson" } }, o = { chromiumOptions: { gl: process.env.GL || "swangle" }, timeoutInMilliseconds: 180000, browserExecutable: process.env.BROWSER };
const serveUrl = (process.env.SERVE || await bundle({ entryPoint: "src/index.ts" })), composition = await selectComposition({ serveUrl, id: "CourseThumb", inputProps, ...o });
await renderStill({ composition, serveUrl, frame, inputProps, output: out, imageFormat: "jpeg", jpegQuality: 92, ...o }); console.log("thumbnail", out); process.exit(0);
