// No lesson may talk over an empty stage. Renders each scene 1.5 s after it starts (and the end of an opening picture) and reports the empty ones.
// node course_openings.mjs <outdir> <props.json> [props.json ...]
import { bundle } from "@remotion/bundler"; import { renderStill, selectComposition, openBrowser } from "@remotion/renderer"; import fs from "fs"; import { execFileSync } from "child_process";
const [out, ...files] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true }); const gl = { gl: "swangle" };
const serveUrl = await bundle({ entryPoint: "src/index.ts" }), o = { chromiumOptions: gl, timeoutInMilliseconds: 180000 }, puppeteerInstance = await openBrowser("chrome", { chromiumOptions: gl, browserExecutable: process.env.BROWSER });
const jobs = [], made = [];
for (const p of files) { const inputProps = JSON.parse(fs.readFileSync(p)), ep = inputProps.ep, composition = await selectComposition({ serveUrl, id: "Course3D", inputProps, puppeteerInstance, ...o }); let at = 0, last = "", i = 0;
  for (const b of ep.beats) { if (b.scene !== last) { const k = b.cues?.length ? b.cues[0] : b.frames, st = ep.sets?.[b.scene] || {}; if (k > 50 && st.type !== "title" && st.type !== "end" && b.scene !== "title") { const add = (t, f) => jobs.push({ n: `${ep.id}_${String(i).padStart(2, "0")}_${b.scene}_${t}`, frame: at + f, inputProps, composition }); add("a", Math.min(45, k - 14)); if (st.pre) add("z", k - 16); } last = b.scene; } at += b.frames; i++; } }
await Promise.all([0, 1, 2, 3].map(async () => { while (jobs.length) { const { n, ...j } = jobs.shift(), output = `${out}/${n}.png`; try { if (!fs.existsSync(output)) await renderStill({ ...j, serveUrl, output, puppeteerInstance, scale: 0.25, ...o }); made.push(output); } catch (e) { console.log("FAIL", n, String(e).slice(0, 200)); } } }));
await puppeteerInstance.close({ silent: true });
const py = `import sys\nfrom PIL import Image\nbad=0\nfor f in sys.argv[1:]:\n    im=Image.open(f).convert("RGB"); w,h=im.size; d=im.crop((0,int(h*.12),w,int(h*.84))).tobytes(); n=len(d)//3\n    k=sum(1 for i in range(0,len(d),3) if max(d[i:i+3])>110 or max(d[i:i+3])-min(d[i:i+3])>45)/n*100\n    if k<0.15: bad+=1; print("EMPTY",f.split("/")[-1],round(k,2))\nprint(len(sys.argv)-1,"openings checked,",bad,"empty")`;
console.log(execFileSync("python3", ["-c", py, ...made.sort()]).toString().trim()); process.exit(0);
