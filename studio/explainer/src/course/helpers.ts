// small shared helpers for the teaching sets
import { BIN, Cam, Clock, DEC, HEX, OCT, RED, WHITE } from "./engine";
export const range = (n: number) => Array.from({ length: n }, (_, i) => i);
const COL: Record<string, string> = { dec: DEC, bin: BIN, oct: OCT, hex: HEX, red: RED, white: WHITE, soft: "#9fb0c4", grey: "#a9b6c6" };
export const col = (c?: string) => (c && COL[c]) || c || WHITE;
// "1.2" = beat 1, second cue. "+2.5" = 2.5 seconds after the scene starts
export const cue = (T: Clock, r: string) => { if (r[0] === "+") return +r.slice(1) * 30; const [b, c] = String(r).split(".").map(Number); return T.at(b, c || 0); };
export const at = (T: Clock) => (r?: string, len = 14, delay = 0) => { if (r == null || r === "") return 0; const x = Math.max(0, Math.min(1, (T.f - cue(T, r) - delay) / len)); return x * x * (3 - 2 * x); };
// frames since a cue (0 before it)
export const since = (T: Clock, r?: string) => (r == null || r === "" ? 0 : Math.max(0, T.f - cue(T, r)));
export type P = { T: Clock; s: any };
export const cam = (z = 15.5, y = 1.1, ty = 0.4, x = 0): Cam[] => [["0.0", x, y, z, x, ty, 0]];
