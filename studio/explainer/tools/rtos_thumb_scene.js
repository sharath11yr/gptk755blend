// Thumbnail of the RTOS course: three tasks, one CPU, and the time line that the scheduler makes
import { THREE, s, mat, box, text, board, glow, point, shoot, blk, tin, cap, legs, wire } from "./thumb_kit.js";
board(26, 17, "#0b3b2c", "#14614a"); const T = [["TASK 1", "#ff6b81", -2.25], ["TASK 2", "#ffb547", 0], ["TASK 3", "#5ab8ff", 2.25]];
box(3.5, 0.5, 3.5, -0.7, 0.33, 0, blk); text("CPU", -0.7, 0.59, 0, 2.9, 1.5, "#f4f7fb"); for (let i = 0; i < 14; i++) { const o = (i - 6.5) * 0.235; for (const e of [-1, 1]) { box(0.36, 0.07, 0.12, -0.7 + e * 1.92, 0.06, o, tin); box(0.12, 0.07, 0.36, -0.7 + o, 0.06, e * 1.92, tin); } }
T.forEach(([n, c, z], i) => { box(3.1, 0.44, 1.5, -6.2, 0.3, z, blk); legs(-6.2, z, 3.1, 1.5, 7); text(n, -6.2, 0.53, z, 2.9, 1.1, c); const e = (i - 1) * 0.9; for (const o of [-0.13, 0.13]) { const d = Math.abs(z - e), g = (i - 1) * o; wire(i === 1 ? [[-4.65, o], [-2.8, o]] : [[-4.65, z + o], [-4.45 + g, z + o], [-4.45 + g + d, e + o], [-2.8, e + o]], c, 0.055, 2, o); } });
// time line: who runs when
box(5.5, 0.3, 5.9, 4.75, 0.15, 0, mat("#0d1420", 0.2, 0.5), 0.3); for (const [n, c, z] of T) box(5.1, 0.03, 0.1, 4.75, 0.31, z * 0.8 + 0.62, glow("#33435c"));
const D = ["#e0304c", "#e88a10", "#1f7fe6"], run = [[0, 0.0, 1.0], [1, 1.0, 0.9], [2, 1.9, 0.8], [0, 2.7, 1.1], [1, 3.8, 0.6], [2, 4.4, 0.7]]; for (const [k, a, w] of run) { const z = T[k][2] * 0.8; box(w - 0.06, 0.42, 1.15, 2.2 + a + w / 2, 0.5, z, mat(D[k], 0, 0.6), 0.3); text("" + (k + 1), 2.2 + a + w / 2, 0.72, z, 0.8, 0.8, "#ffffff"); }
box(0.08, 0.1, 5.3, 5.0, 0.95, 0.1, glow("#ffffff"));
for (const o of [-0.13, 0.13]) wire([[1.35, o], [2.0, o]], "#5cf0c8", 0.055, 1, o);
point("#ff6b81", 8, 6, -4, 1.8, -2); point("#5ab8ff", 8, 6, -4, 1.8, 2); shoot([-0.15, 14.2, 9.4], [-0.15, 0, 2.0]);
