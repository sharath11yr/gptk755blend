// A real program window (picture from public/) as a tilted 3D screen: zoom to a place, frames and a mouse pointer at pixel positions (1920 x 1080).
// zx, zy = middle of the view in pixels, zs = zoom (1 = everything), vis = how many pixels from the top are shown (default 1080). marks: [[at, till, x, y, w, h, colour, text]], mouse: [[at, x, y, click]]
import React from "react";
import * as THREE from "three";
import { useThree } from "@react-three/fiber";
import { continueRender, delayRender, staticFile } from "remotion";
import { Box, Lbl } from "./engine";
import { col, cue } from "./helpers";
const cache = new Map<string, THREE.Texture>(), cl = (x: number) => Math.max(0, Math.min(1, x)), sm = (x: number) => { const u = cl(x); return u * u * (3 - 2 * u); };
const useTex = (src: string) => {
  const gl = useThree((s) => s.gl), inv = useThree((s) => s.invalidate), [t, set] = React.useState<THREE.Texture | null>(cache.get(src) || null), [h] = React.useState(() => delayRender(`picture ${src}`));
  React.useEffect(() => { if (cache.has(src)) { set(cache.get(src)!); return; }
    new THREE.TextureLoader().load(staticFile(src), (x) => { x.colorSpace = THREE.SRGBColorSpace; x.anisotropy = 8; x.generateMipmaps = true; x.minFilter = THREE.LinearMipmapLinearFilter; cache.set(src, x); set(x); }, undefined, () => { throw new Error(`picture ${src} is missing`); }); }, [src]);
  // the frame is only taken after the picture is on the graphics card and everything was drawn once more
  React.useEffect(() => { if (!t) return; gl.initTexture(t); inv(); let n = 0; const go = () => { inv(); if (++n > 3) { gl.getContext().finish(); continueRender(h); } else requestAnimationFrame(go); }; requestAnimationFrame(go); }, [t]);
  return t;
};
export const Shot: React.FC<{ T: any; q: any; a: number }> = ({ T, q, a }) => {
  const t = useTex(q.src), W = q.w || 15.6, PH = q.vis || 1080, H = (W * PH) / 1920, z = Math.max(1, q.zs ?? 1), vw = 1920 / z, vh = PH / z;
  const cx = Math.max(vw / 2, Math.min(1920 - vw / 2, q.zx ?? 960)), cy = Math.max(vh / 2, Math.min(PH - vh / 2, q.zy ?? 540));
  const geo = React.useMemo(() => new THREE.PlaneGeometry(W, H), [W, H]); const u0 = (cx - vw / 2) / 1920, u1 = (cx + vw / 2) / 1920, v1 = 1 - (cy - vh / 2) / 1080, v0 = 1 - (cy + vh / 2) / 1080;
  const uv = geo.attributes.uv as THREE.BufferAttribute; uv.setXY(0, u0, v1); uv.setXY(1, u1, v1); uv.setXY(2, u0, v0); uv.setXY(3, u1, v0); uv.needsUpdate = true;
  const X = (x: number) => ((x - cx) / vw) * W, Y = (y: number) => (-(y - cy) / vh) * H, S = W / vw;
  let mo: number[] | null = null, press = 0; const M = q.mouse || [];
  M.forEach((m: any[], i: number) => { const t0 = cue(T, m[0]), u = sm((T.f - t0) / 18); if (T.f < t0) return; mo = i && mo ? [mo[0] + (m[1] - mo[0]) * u, mo[1] + (m[2] - mo[1]) * u] : [m[1], m[2]]; if (m[3]) press = Math.max(0, 1 - Math.abs(T.f - t0 - 26) / 9); });
  return <>
    <Box size={[W + 0.24, H + 0.24, 0.16]} pos={[0, 0, -0.1]} color="#2a3644" r={0.07} metal={0.4} o={q.o * a} />
    {t && <mesh geometry={geo}><meshBasicMaterial map={t} toneMapped={false} fog={false} transparent opacity={q.o * a} /></mesh>}
    {(q.marks || []).map((m: any[], i: number) => { const t0 = cue(T, m[0]), t1 = m[1] ? cue(T, m[1]) : 1e9; if (T.f < t0 || T.f >= t1) return null; const p = sm((T.f - t0) / 12), c = col(m[6] || "dec");
      const x0 = Math.max(-W / 2, X(m[2])), x1 = Math.min(W / 2, X(m[2] + m[4])), y0 = Math.min(H / 2, Y(m[3])), y1 = Math.max(-H / 2, Y(m[3] + m[5])), w = x1 - x0, h = y0 - y1; if (w <= 0.05 || h <= 0.05) return null; const k = 1 + (1 - p) * 0.35 + 0.012 * Math.sin(T.f / 8), b = 0.075;
      return <group key={i} position={[(x0 + x1) / 2, (y0 + y1) / 2, 0.08]} scale={[k, k, 1]}>{[[0, h / 2, w + b, b], [0, -h / 2, w + b, b], [-w / 2, 0, b, h], [w / 2, 0, b, h]].map((r, j) => <Box key={j} size={[r[2], r[3], 0.05]} pos={[r[0], r[1], 0]} color={c} glow={1} r={0.015} o={p} />)}
        {m[7] && (() => { const lw = String(m[7]).length * 0.205 + 0.5, r = m[8] === "r", lx = r ? w / 2 + lw / 2 + 0.2 : Math.max(-W / 2 + lw / 2 + 0.1, Math.min(W / 2 - lw / 2 - 0.1, (x0 + x1) / 2)) - (x0 + x1) / 2; return <group position={[lx, r ? 0 : (m[8] ? -1 : 1) * (h / 2 + 0.4), 0.06]}><Box size={[lw, 0.58, 0.06]} color="#0c1520" r={0.08} o={p} /><Lbl t={String(m[7])} pos={[0, 0, 0.16]} h={0.42} color={c} o={p} weight={600} /></group>; })()}</group>; })}
    {mo && <group position={[X(mo[0]), Y(mo[1]), 0.16]} scale={Math.min(1.9, S * 80) * (1 - 0.18 * press)}>{press > 0.02 && <mesh position={[0, 0, -0.02]}><ringGeometry args={[0.24, 0.32, 32]} /><meshBasicMaterial color="#ffb347" transparent opacity={press} toneMapped={false} /></mesh>}
      <mesh><shapeGeometry args={[arrow]} /><meshBasicMaterial color="#ffffff" toneMapped={false} /></mesh><mesh position={[-0.02, 0.03, -0.01]} scale={1.18}><shapeGeometry args={[arrow]} /><meshBasicMaterial color="#10151c" toneMapped={false} /></mesh></group>}</>;
};
const arrow = (() => { const s = new THREE.Shape(); ([[0, 0], [0, -0.5], [0.115, -0.39], [0.19, -0.56], [0.265, -0.525], [0.19, -0.36], [0.35, -0.36]] as number[][]).forEach(([x, y], i) => (i ? s.lineTo(x, y) : s.moveTo(x, y))); s.closePath(); return s; })();
