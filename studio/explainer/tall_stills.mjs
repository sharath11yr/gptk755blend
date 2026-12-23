// Look at Shorts before rendering: node tall_stills.mjs <props.json: {shorts:[{id, ep}]}> <outdir> [id part,...|all] [per beat fractions]
import { bundle } from "@remotion/bundler"; import { renderStill, selectComposition, openBrowser } from "@remotion/renderer"; import fs from "fs";
const [file, out, only = "all", fr = "0.95"] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true }); const o = { chromiumOptions: { gl: "swangle" }, timeoutInMilliseconds: 180000 };
const [serveUrl, puppeteerInstance] = await Promise.all([bundle({ entryPoint: "src/index.ts" }), openBrowser("chrome", { chromiumOptions: { gl: "swangle" }, browserExecutable: process.env.BROWSER })]);
const jobs = []; for (const s of JSON.parse(fs.readFileSync(file)).shorts) { if (only !== "all" && !only.split(",").some((x) => s.id.includes(x))) continue; const inputProps = { ep: s.ep }; let at = 0; const c = await selectComposition({ serveUrl, id: "TallShort", inputProps, puppeteerInstance, ...o });
  s.ep.beats.forEach((b, i) => { for (const x of fr.split(",")) jobs.push([`${s.id}_${i}_${x}`, c, inputProps, at + Math.min(b.frames - 9, Math.round(b.frames * +x))]); at += b.frames; }); }
await Promise.all([0, 1, 2, 3].map(async () => { while (jobs.length) { const [n, composition, inputProps, frame] = jobs.shift(); try { await renderStill({ composition, serveUrl, frame, inputProps, output: `${out}/${n}.jpg`, imageFormat: "jpeg", puppeteerInstance, scale: 0.36, ...o }); } catch (e) { console.log("FAIL", n, String(e).slice(0, 300)); } } }));
await puppeteerInstance.close({ silent: true }); process.exit(0);
