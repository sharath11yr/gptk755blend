// Thumbnail of the STM32 course: node tools/stm_thumb.mjs <est json> <out.jpg> <scene> [at] [scale] [y]
import { bundle } from "@remotion/bundler"; import { renderStill, selectComposition } from "@remotion/renderer"; import fs from "fs";
const [props, out, scene, at = "0.93", scale = "0.94", y = "13"] = process.argv.slice(2), ep = JSON.parse(fs.readFileSync(props)).ep, k = ep.beats.findLastIndex((b) => b.scene === scene);
const frame = ep.beats.slice(0, k).reduce((s, b) => s + b.frames, 0) + Math.round(ep.beats[k].frames * +at), inputProps = { ep, t: { lines: [process.env.NAME || "STM32", "FULL COURSE"], n: 1, scale: +scale, y: +y } }, o = { chromiumOptions: { gl: process.env.GL || "swangle" }, timeoutInMilliseconds: 180000, browserExecutable: process.env.BROWSER };
const serveUrl = process.env.SERVE || await bundle({ entryPoint: "src/index.ts" }), composition = await selectComposition({ serveUrl, id: "CourseThumb", inputProps, ...o });
await renderStill({ composition, serveUrl, frame, inputProps, output: out, imageFormat: "jpeg", jpegQuality: 95, ...o }); process.exit(0);
