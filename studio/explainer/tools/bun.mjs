import { bundle } from "@remotion/bundler"; import path from "path"; import { fileURLToPath } from "url";
const R = path.resolve(path.dirname(fileURLToPath(import.meta.url)), ".."); await bundle({ entryPoint: R + "/src/index.ts", outDir: process.argv[2] }); process.exit(0);
