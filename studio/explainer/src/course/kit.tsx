// Reusable 3D teaching sets, driven from the episode file: ep.sets[scene] = {type, ...}.
// Every time is a "beat.cue" string ("2.1" = first | in beat 2 of the scene; "2" = start of beat 2).
import React from "react";
import * as THREE from "three";
import { useBoards } from "./numbersystems";
import { BIN, Ball, Box, Cam, Clock, D3, DEC, Drum, GREY, HEX, Lbl, OCT, RED, Row, Tile, V3, WHITE, Wire, mix, pop } from "./engine";
import { P, at, cam, col, range } from "./helpers";
import { DOUBT } from "./doubts";
import { OPEN } from "./openers";
import { SIG } from "./signals";
import { PUL } from "./pulses";
import { SYS } from "./system";
import { LIM } from "./limits";
import { ARI } from "./arith";
import { MUL } from "./muldiv";
import { OCTA } from "./octal";
import { HEXA } from "./hexa";
import { COMP } from "./comp";
import { NINE } from "./nines";
import { SGN } from "./signed";
import { BCDS } from "./bcd";
import { XS3 } from "./excess";
import { GRAY } from "./gray";
import { ASC } from "./ascii";
import { EBC } from "./ebcdic";
import { CONV } from "./conv";
import { PAR } from "./parity";
import { HAM } from "./hamming";
import { BLOCK } from "./block";
import { GATE } from "./gates";
import { SHOW } from "./gateshow";
import { NET } from "./netlab";
import { BXN } from "./boxnet";
import { ANDG } from "./andgate";
import { ORG } from "./orgate";
import { NOTG } from "./notgate";
import { NN } from "./nandnor";
import { XORG } from "./xorgate";
import { XNG } from "./xnorgate";
import { UNI } from "./universal";
import { XNA } from "./xornand";
import { NAL } from "./norall";
import { XNOK } from "./xornor";
import { DIO } from "./diode";
import { CMO } from "./cmos";
import { CHI } from "./chipin";
import { THR } from "./thresh";
import { BLX } from "./boolx";
import { BLA } from "./boola";
import { LAW } from "./lawk";
import { DMO } from "./demorgan";
import { CNS } from "./consen";
import { BFN } from "./bfunc";
import { SMP } from "./simpl";
import { FCP } from "./fcomp";
import { MMX } from "./minmax";
import { SPK } from "./sopk";
import { PSK } from "./posk";
import { CAN } from "./canon";
import { TLV } from "./twolev";
import { KMP } from "./kmap";
import { KRL } from "./kroll";
import { DNT } from "./donut";
import { JKR } from "./joker";
import { FLR } from "./floors";
import { SIX } from "./six";
import { QMC } from "./quine";
import { VEM } from "./entrant";
import { CMB } from "./combi";
import { HAD } from "./halfadd";
import { FAD } from "./fulladd";
import { HSB } from "./halfsub";
import { FSB } from "./fullsub";
import { PAD } from "./paradd";
import { ASB } from "./addsub";
import { CLA } from "./lookahead";
import { SRA } from "./serialadd";
import { BCA } from "./bcdadd";
import { MXK } from "./muxkit";
import { MXB } from "./muxbig";
import { MXF } from "./muxfun";
import { MXG } from "./muxgate";
import { DMX } from "./demux";
import { DCD } from "./decoder";
import { DFN } from "./decfun";
import { ENC } from "./encoder";
import { PRI } from "./prienc";
import { KEY } from "./keymat";
import { SGK } from "./segkit";
import { CMP } from "./cmpkit";
import { PAK } from "./parkit";
import { CVK } from "./convkit";
import { GYK } from "./graykit";
import { XSK } from "./xskit";
import { ALK } from "./alukit";
import { HZK } from "./hazkit";
import { SQK } from "./seqkit";
import { BTK } from "./bitkit";
import { CPK } from "./cpukit";
import { LTK } from "./latkit";
import { CKK } from "./clkkit";
import { VSK } from "./vskit";
import { SRF } from "./srfkit";
import { DFF } from "./dffkit";
import { JKK } from "./jkkit";
import { RCK } from "./racekit";
import { MSK } from "./mskit";
import { TFK } from "./tfkit";
import { FCV } from "./ffconv";
import { SCV } from "./srconv";
import { JCV } from "./jkconv";
import { RGK } from "./regkit";
import { SHK } from "./shkit";
import { SSK } from "./sisokit";
import { SIPK } from "./sipokit";
import { PISK } from "./pisokit";
import { PIPK } from "./pipokit";
import { BDK } from "./bidirkit";
import { UNK } from "./unikit";
import { LFK } from "./lfsrkit";
import { CNK } from "./cntkit";
import { RPL } from "./ripkit";
import { SYC } from "./synckit";
import { MDN } from "./modnkit";
import { RNG } from "./ringkit";
import { JHN } from "./johnkit";
import { ANK } from "./anykit";
import { FSK } from "./fsmkit";
import { SQD } from "./seqdkit";
import { RDK } from "./redkit";
import { AMK } from "./asmkit";
import { AYK } from "./asykit";
import { SQM } from "./seqmulkit";
import { ADK } from "./adckit";
import { DAK } from "./dackit";
import { ICK } from "./icadkit";
import { MMK } from "./memkit";
import { RMK } from "./romkit";
import { CSK } from "./cachekit";
import { PLK } from "./pldkit";
import { FGK } from "./fpgakit";
import { POW } from "./powkit";
import { ZOK } from "./iczookit";
import { FMK } from "./famkit";
import { CPU } from "./cpu85kit";
import { HDK } from "./hdlkit";
import { VDT } from "./vdtkit";
import { CVG } from "./comkit";
import { SVK } from "./seqvkit";
import { LCD3 } from "./linekit";
import { BWK } from "./bandkit";
import { IMK } from "./impkit";
import { MDK } from "./modkit";
import { RVK } from "./revkit";
import { QZK } from "./quizkit";
import { GQK } from "./gqkit";
import { BRD } from "./boardkit";
import { CODE } from "./codes";
import { FLT } from "./floatkit";
import { OVF } from "./overflow";
type S = any;

// opening title of a lesson
const Title: React.FC<P> = ({ T, s }) => { const p = at(T), k = s.at || "0.1"; return <><Lbl t={s.top || "DIGITAL ELECTRONICS"} pos={[0, 2.35, 0]} h={0.62} weight={600} color="#8d9bad" o={p("0", 30)} />
    <D3 t={s.text} pos={[0, 0.75, 0]} size={s.size || 1.2} depth={0.15} color="#eef2f7" glow={0.12} /><Box size={[mix(0.01, 9.6, p(k, 26)), 0.045, 0.05]} pos={[0, -0.55, 0.1]} color={BIN} glow={0.9} r={0.01} /><Lbl t={s.sub || `Lesson ${s.n}`} pos={[0, -1.25, 0.2]} h={0.62} weight={500} color="#b9c4d2" o={p(k, 30)} /></>; };

export const LcdShow: React.FC<{ o: number; line: string[] }> = ({ o, line }) => { const { lcd, write } = useBoards(); write(line[0], line[1]); return o <= 0.01 ? null : <group position={[0, -2.0, 1.2]} rotation={[0.75, 0, 0]} scale={0.82 * o}><primitive object={lcd.root} /></group>; };
// digits with their weights, the products, and the sum. take[i] = when digit i is added
// the direction of a method: START on one side, an arrow that travels to the other side
export const Way: React.FC<{ x0: number; x1: number; y: number; o: number; u: number; msb?: boolean; quiet?: boolean }> = ({ x0, x1, y, o, u, msb, quiet }) => { if (o <= 0.01) return null; const d = Math.sign(x1 - x0), xe = x1 + d * 0.55, xs = x0 - d * 0.2, x = mix(xs + d * 0.5, xe, u); return <><Box size={[Math.abs(xe - xs), 0.05, 0.05]} pos={[(xs + xe) / 2, y, 0]} color="#3a4656" r={0.01} o={o} /><Box size={[Math.max(0.02, Math.abs(x - xs)), 0.1, 0.1]} pos={[(xs + x) / 2, y, 0.03]} color={DEC} glow={0.7} r={0.02} o={o} /><mesh position={[x + d * 0.12, y, 0.03]} rotation={[0, 0, -d * Math.PI / 2]} scale={o}><coneGeometry args={[0.22, 0.42, 24]} /><meshStandardMaterial color={DEC} emissive={DEC} emissiveIntensity={0.7} /></mesh>{!quiet && <Lbl t={msb ? "start: MSB" : "start"} pos={[xs - d * (msb ? 1.55 : 0.85), y, 0.1]} h={0.5} color={DEC} o={o} />}{msb && <Lbl t="end: LSB" pos={[xe + d * 1.35, y, 0.1]} h={0.5} color="#a9b6c6" o={o} />}</>; };
const Weights: React.FC<P> = ({ T, s }) => { const p = at(T), d: string[] = s.digits.split(""), pt = d.indexOf("."), n = d.length, ds = d.filter((c) => c !== "."); const L = pt < 0 ? n : pt; const w = s.w || Math.min(1.75, 11.2 / n), st = w * 1.24; const c = col(s.color || "bin"), sup = "⁰¹²³⁴⁵⁶⁷⁸⁹";
  const wt = (k: number) => { const e = L - 1 - k; if (e < 0 && s.base !== 2) return `1/${Math.pow(s.base, -e)}`; return e >= 0 ? String(Math.pow(s.base, e)) : String(Math.pow(s.base, e)).length > 6 ? `1/${Math.pow(s.base, -e)}` : String(Math.pow(s.base, e)); }; const pw = (k: number) => { const e = L - 1 - k; return s.base + (e < 0 ? "⁻" : "") + String(Math.abs(e)).split("").map((q) => sup[+q]).join(""); };
  const total = ds.length + (pt < 0 ? 0 : 0.45); let k = -1; const wy = p(s.weights, 12) * (1 - p(s.take?.find((q: any) => q), 12));
  return <>{pt < 0 && s.weights !== "0" && <Way x0={(ds.length - 0.5 - total / 2) * st} x1={(0.5 - total / 2) * st} y={s.powers ? 4.3 : 3.5} o={wy} u={p(s.weights, ds.length * (s.slow || 8) + 6)} />}{d.map((ch, i) => { if (ch === ".") return <Ball key={i} pos={[(L - total / 2 + 0.225) * st, 0.9 - w * 0.42, 0.2]} r={0.13} color={WHITE} glow={0.6} s={pop(p(s.show))} />; k++; const j = k, x = (j + 0.5 - total / 2 + (pt >= 0 && j >= L ? 0.45 : 0)) * st, on = p(s.take?.[j]), zero = ch === "0";
      return <group key={i}><Tile t={ch} w={w} color={c} on={zero ? 0 : 1} pos={[x, 0.9 + (on > 0 && on < 1 ? Math.sin(on * Math.PI) * 0.35 : 0), 0]} s={pop(p(s.show, 12, j * 4))} />
        <Lbl t={wt(j)} pos={[x, 2.62, 0.2]} h={Math.min(0.85, w * 0.62)} color={on > 0.5 && !zero ? DEC : "#9fb0c4"} o={p(s.weights, 12, (ds.length - 1 - j) * (s.slow || 8))} /><Lbl t={pw(j)} pos={[x, 3.55, 0.1]} h={Math.min(0.62, w * 0.5)} color="#8896a8" o={p(s.powers, 12, (ds.length - 1 - j) * 8)} />
        <Lbl t={s.products?.[j] ?? ""} pos={[x, -0.6, 0.3]} h={Math.min(0.62, w * 0.44)} color={zero ? "#8fa1bb" : DEC} o={s.products?.[j] ? on : 0} /></group>; })}
    {s.ends && [["MSB", 0], ["LSB", ds.length - 1]].map(([t, j]: any, i) => <Lbl key={t} t={t} pos={[(j + 0.5 - total / 2) * st, -0.6, 0.3]} h={0.62} color={BIN} o={p(s.ends[i])} />)}
    {s.lcd && <LcdShow o={1 - p(s.lcdOut, 16)} line={s.lcd} />}
    {s.sum && <Lbl t={s.sum} pos={[0, -1.4, 0.6]} h={s.sum.length > 24 ? 0.68 : 0.85} o={p(s.sumAt)} />}<D3 t={s.total || " "} pos={[0, -2.45, 0.8]} size={0.95} color={col(s.tcolor || "dec")} s={s.total ? pop(p(s.totalAt)) : 0} /></>; };

// balls packed two by two: leftovers become the bits
const Pack: React.FC<P> = ({ T, s }) => { const p = at(T), n: number = s.n, bits = n.toString(2), K = bits.length; const m = (range(K).map((k) => p(s.steps?.[k], 34)));
  // stage k groups balls into bundles of 2^(k+1); a leftover bundle of size 2^k slides down to its own place
  const pos = (i: number): { v: V3; left: number } => { let v: V3 = [((i % 9) - 4) * 1.3, 2.6 - Math.floor(i / 9) * 1.3, 0], left = -1;
    for (let k = 0; k < K; k++) { if (m[k] <= 0) break; const size = 1 << k, whole = Math.floor(n / (2 * size)) * 2 * size, bitOn = (n >> k) & 1; let to: V3; const colX = (K - 1 - k - (K - 1) / 2) * (12.5 / K);
      if (left >= 0) break;
      if (bitOn && i >= whole) { const j = i - whole; const cols = Math.ceil(Math.sqrt(size)); to = [colX + ((j % cols) - (cols - 1) / 2) * 0.62, -0.2 - Math.floor(j / cols) * 0.62, 0.7]; left = k; }
      else { const g = Math.floor(i / (2 * size)), j = i % (2 * size), G = Math.floor(n / (2 * size)); const cols = Math.min(4, 2 * size); const gw = Math.min(3.4, 13 / Math.max(1, G)); to = [(g - (G - 1) / 2) * gw + ((j % cols) - (cols - 1) / 2) * 0.68, 2.5 - Math.floor(j / cols) * 0.68, 0]; }
      v = v.map((x, q) => mix(x, to[q], m[k])) as V3; if (left < 0 && whole <= i) { /* bundle ended */ } }
    return { v, left }; };
  return <>{range(n).map((i) => { const { v, left } = pos(i); const sc = m[0] > 0 ? mix(1, 0.6, m[0]) : 1; return <Ball key={i} pos={v} r={0.5} color={left >= 0 && m[left] > 0.4 ? BIN : "#c9d2de"} glow={0} s={pop(p(s.show, 12, i * 3)) * sc} />; })}
    {range(K).map((k) => { const x = (K - 1 - k - (K - 1) / 2) * (12.5 / K), b = (n >> k) & 1; return <group key={k}><Box size={[12.5 / K - 0.3, 0.12, 2]} pos={[x, -2.95, 0.7]} color="#222b37" s={p(s.steps?.[0], 14)} /><Lbl t={["ones", "twos", "fours", "eights", "sixteens"][k]} pos={[x, 0.62, 0.4]} h={0.5} color="#9fb0c4" o={p(s.steps?.[k], 14)} />{!b && <Lbl t="none left" pos={[x, -0.4, 0.5]} h={0.42} color="#8896a8" o={p(s.steps?.[k], 14, 30)} />}<Tile t={String(b)} w={0.95} color={BIN} on={b} pos={[x, -2.28, 1.5]} s={pop(p(s.steps?.[k], 14, 30))} /></group>; })}</>; };

// repeated division (rows top to bottom), remainders, then read bottom to top
const Ladder: React.FC<P> = ({ T, s }) => { const p = at(T); const rows: [number, number, number][] = []; let q: number = s.n; while (q > 0) { rows.push([q, Math.floor(q / s.base), q % s.base]); q = Math.floor(q / s.base); } const N = rows.length, h = Math.min(1.12, 6.4 / N), hp = N < 4 ? 1.5 : h, top = 3.3, c = col(s.color || "bin"); const sym = (r: number) => r.toString(16).toUpperCase();
  const res = rows.map((r) => sym(r[2])).reverse().join(""), rd = p(s.read, 40), y = (i: number) => top - (i + 0.5) * hp; const X = -3.6;
  const big = s.steps?.[0] && s.steps[0] !== "0" ? p("0", 14, 4) * (1 - p(s.steps[0], 10)) : 0;
  return <>{big > 0.01 && <D3 t={s.intro || String(s.n)} pos={[0.4, 1.0, 0.2]} size={2.0} color={DEC} s={pop(big)} />}{rows.map(([a, b, r], i) => { const o = p(s.steps?.[i], 12); return <group key={i}><Lbl t={`${a} ÷ ${s.base}  =  ${b}`} pos={[X - 1.9, y(i), 0.1]} h={h * 0.74} o={o} color={WHITE} /><Lbl t="left over" pos={[X + 1.55, y(i), 0.1]} h={h * 0.42} color="#8896a8" o={o} /><Tile t={sym(r)} w={h * 0.72} color={c} on={r ? 1 : 0} pos={[X + 3.3, y(i), 0.2]} s={pop(p(s.steps?.[i], 12, 8))} />{r > 9 && <Lbl t={`(${r})`} pos={[X + 4.3, y(i), 0.2]} h={h * 0.5} color="#a9b6c6" o={o} />}</group>; })}
    {rd > 0 && <><Wire pts={[[X + 5.0, y(N - 1), 0.3], [X + 5.0, (y(0) + y(N - 1)) / 2, 0.3], [X + 5.0, y(0), 0.3]]} color={DEC} r={0.09} p={rd} glow={0.6} />{rd > 0.95 && <mesh position={[X + 5.0, y(0) + 0.2, 0.3]}><coneGeometry args={[0.26, 0.5, 20]} /><meshStandardMaterial color={DEC} emissive={DEC} emissiveIntensity={0.5} /></mesh>}{s.lsb && <Lbl t="LSB" pos={[X + 5.75, y(0), 0.3]} h={0.5} color={BIN} o={p(s.lsb)} />}<Lbl t="read upwards" pos={[X + 7.1, y(N - 1) + 0.1, 0.3]} h={0.55} color={DEC} o={rd * (s.lines ? 1 - p(s.lines[0].at) : 1)} /></>}
    <Row s={res} x={5.0} y={1.0} w={Math.min(1.25, 5.6 / (N * 1.14))} gap={0.1} color={c} dim0 pops={(i) => p(s.result, 12, i * 6)} />{s.lines?.map((l: any, i: number) => <Lbl key={"l" + i} t={l.t} pos={[5.0, -0.45 - i * 0.95, 0.2]} h={i === s.lines.length - 1 ? 0.9 : 0.6} color={col(l.color)} o={p(l.at)} />)}{s.note && <Lbl t={s.note} pos={[5.0, 2.35, 0.2]} h={0.6} color={DEC} o={p(s.result, 14, 10)} />}</>; };

// repeated multiplication for the part after the point; read top to bottom
const Frac: React.FC<P> = ({ T, s }) => { const p = at(T); const rows: [string, string, string][] = s.rows, N = rows.length, h = Math.min(1.15, 6 / N), y = (i: number) => 3.1 - (i + 0.5) * h, c = col(s.color || "bin");
  const hd = s.head, out = hd ? 1 - p(hd.out, 14) : 0;
  const big = !hd && s.steps[0] !== "0" ? p("0", 14, 4) * (1 - p(s.steps[0], 10)) : 0;
  return <>{big > 0.01 && <D3 t={s.intro || rows[0][0]} pos={[0, 1.0, 0.2]} size={2.0} color={DEC} s={pop(big)} />}{hd && out > 0 && <group><D3 t={hd.t} pos={[0, 2.2, 0]} size={1.5} color={DEC} s={pop(p(hd.at)) * out} />{hd.parts.map((q: any, i: number) => <group key={i}><Lbl t={q.a} pos={[i ? 3.4 : -3.4, 0.4, 0.2]} h={0.95} color={DEC} o={p(q.at) * out} /><Lbl t={q.b} pos={[i ? 3.4 : -3.4, -0.75, 0.2]} h={0.72} color={i ? OCT : BIN} o={p(q.at) * out} /></group>)}</group>}
    {rows.map(([a, b, d], i) => <group key={i}><Lbl t={`${a} × ${s.base}  =  ${b}`} pos={[-3.9, y(i), 0.1]} h={h * 0.7} o={p(s.steps[i])} /><Tile t={d} w={h * 0.72} color={c} on={d === "0" ? 0 : 1} pos={[0.6, y(i), 0.2]} s={pop(p(s.steps[i], 12, 14))} /></group>)}
    {p(s.read) > 0 && <><Wire pts={[[1.7, y(0), 0.3], [1.7, (y(0) + y(N - 1)) / 2, 0.3], [1.7, y(N - 1), 0.3]]} color={DEC} r={0.09} p={p(s.read, 40)} glow={0.6} />{p(s.read, 40) > 0.95 && <mesh rotation={[Math.PI, 0, 0]} position={[1.7, y(N - 1) - 0.2, 0.3]}><coneGeometry args={[0.26, 0.5, 20]} /><meshStandardMaterial color={DEC} emissive={DEC} emissiveIntensity={0.5} /></mesh>}<Lbl t="read downwards" pos={[3.7, y(0), 0.3]} h={0.55} color={DEC} o={p(s.read)} /></>}
    <D3 t={s.answer} pos={[4.9, 0.3, 0.3]} size={s.asize || 0.95} color={c} s={pop(p(s.result))} /></>; };

// subtract the biggest power each time: a balance of weights
const Subtract: React.FC<P> = ({ T, s }) => { const p = at(T); const W: number[] = s.weights, bits: string = s.bits, st = 13.6 / W.length; let left = s.n; const shown: number[] = [s.n]; W.forEach((w, i) => { if (bits[i] === "1") left -= w; shown.push(left); });
  let cur = 0; W.forEach((_, i) => { if (p(s.steps[i]) > 0.5) cur = i + 1; });
  return <><Lbl t="still to pay" pos={[0, 4.65, 0]} h={0.55} color="#8896a8" o={p(s.show)} /><D3 t={String(shown[cur])} pos={[0, 3.5, 0]} size={1.2} color={DEC} s={pop(p(s.show))} />
    {W.map((w, i) => { const x = (i - (W.length - 1) / 2) * st, u = p(s.steps[i], 18), use = bits[i] === "1"; return <group key={i}><group position={[x, 0.55 - (use ? u * 0.5 : 0), use ? u * 0.9 : 0]}><mesh castShadow rotation={[1.25, 0, 0]} scale={pop(p(s.coins, 12, i * 5))}><cylinderGeometry args={[Math.min(0.75, st * 0.43), Math.min(0.75, st * 0.43), 0.28, 40]} /><meshStandardMaterial color={use && u > 0.3 ? BIN : "#5d6a7a"} metalness={0.5} roughness={0.3} /></mesh></group><Lbl t={String(w)} pos={[x, 1.75, 0.3]} h={0.6} color={use && u > 0.5 ? DEC : "#9fb0c4"} o={p(s.coins, 12, i * 5)} /><Tile t={bits[i]} w={Math.min(1.05, st * 0.7)} color={BIN} on={use ? 1 : 0} pos={[x, -1.5, 0.6]} s={pop(p(s.steps[i], 12, 10))} /></group>; })}</>; };

// a real 8-way DIP switch block
const Dip: React.FC<P> = ({ T, s }) => { const p = at(T), bits: string = s.bits, n = bits.length, st = 1.5; const W = range(n).map((i) => Math.pow(2, n - 1 - i));
  return <group position={[0, 0.2, 0]}><group rotation={[0.15, 0, 0]}><Box size={[n * st + 0.8, 3.0, 0.9]} pos={[0, 0, -0.3]} color="#c8202a" r={0.12} rough={0.35} s={pop(p("0", 16))} /><Lbl t="ON" pos={[-(n * st) / 2 + 0.25, 1.18, 0.18]} h={0.42} o={p("0", 16, 8)} />
      {range(n).map((i) => { const x = (i - (n - 1) / 2) * st, on = bits[i] === "1" ? p(s.set, 10, i * 5) : 0; return <group key={i}><Box size={[0.72, 1.6, 0.2]} pos={[x, 0, 0.12]} color="#3a0a0d" r={0.05} o={1} s={p("0", 16)} /><Box size={[0.58, 0.72, 0.5]} pos={[x, mix(-0.4, 0.4, on), 0.36]} color="#f6f8fb" r={0.06} rough={0.4} s={p("0", 16)} /></group>; })}</group>
    {range(n).map((i) => { const x = (i - (n - 1) / 2) * st, b = bits[i] === "1"; return <group key={i}><Lbl t={String(W[i])} pos={[x, 2.45, 0.2]} h={0.62} color={b && p(s.add) > 0.5 ? DEC : "#9fb0c4"} o={p(s.weights, 12, i * 4)} /><Tile t={bits[i]} w={0.85} on={b ? 1 : 0} color={BIN} pos={[x, -2.3, 0.6]} s={pop(p(s.read, 12, i * 5))} /></group>; })}
    <D3 t={s.text} pos={[0, 3.75, 0]} size={0.8} color={DEC} s={pop(p(s.add))} /></group>; };

// 8 LEDs on a green board: a register you can see
const Leds: React.FC<P> = ({ T, s }) => { const p = at(T), sw = s.change ? p(s.change, 6) > 0.5 : false, bits: string = sw ? s.bits2 : s.bits, n = bits.length, st = 1.55;
  return <><Box size={[n * st + 1.2, 0.3, 3.0]} pos={[0, -1.2, 0]} color="#12301f" r={0.06} rough={0.5} s={pop(p("0", 16))} />{range(n).map((i) => { const x = (i - (n - 1) / 2) * st, on = bits[i] === "1" ? p(s.on, 10, i * 6) : 0; return <group key={i} scale={p("0", 16)}><mesh castShadow position={[x, -0.55, 0]}><cylinderGeometry args={[0.42, 0.42, 1.0, 28]} /><meshPhysicalMaterial color={on > 0.4 ? "#e0140a" : "#3a1416"} emissive="#ff0d00" emissiveIntensity={on * 0.55} transparent opacity={0.95} roughness={0.15} /></mesh><mesh position={[x, -0.05, 0]}><sphereGeometry args={[0.42, 28, 18]} /><meshPhysicalMaterial color={on > 0.4 ? "#e0140a" : "#3a1416"} emissive="#ff0d00" emissiveIntensity={on * 0.55} roughness={0.15} transparent opacity={0.96} /></mesh><Box size={[0.36, 0.14, 0.7]} pos={[x, -0.98, 1.05]} color="#1b1b1f" r={0.03} /></group>; })}
    {range(n).map((i) => <Tile key={i} t={bits[i]} w={0.95} on={bits[i] === "1" ? 1 : 0} color={BIN} pos={[(i - (n - 1) / 2) * st, 1.35, 0]} s={pop(p(s.on, 10, i * 6))} />)}
    {s.pins?.map((q: string, i: number) => <Lbl key={"p" + i} t={q} pos={[(i - (n - 1) / 2) * st, -1.95, 1.4]} h={0.46} color="#a9b6c6" o={p(s.pinsAt)} />)}{s.groups && [["left four", -2], ["right four", 2]].map(([t, x]: any, i) => <group key={t}><Box size={[4 * st - 0.35, 0.05, 0.05]} pos={[x * st, 2.15, 0.1]} color={HEX} glow={0.8} r={0.01} s={p(s.groups[i])} /></group>)}{s.text && <D3 t={sw ? s.text2 : s.text} pos={[0, 3.1, 0]} size={0.95} color={DEC} s={pop(p(s.textAt || "0"))} />}</>; };

// one screen pixel: three lights, one byte each
const Rgb: React.FC<P> = ({ T, s }) => { const p = at(T), h: string = s.hex, v = [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16)), base = ["#ff2a2a", "#22d95a", "#2f7bff"], nm = ["red", "green", "blue"]; const set = v.map((_, i) => p(s.levels[i], 24)), m = p(s.mix, 24);
  const hexOf = (n: number[]) => "#" + n.map((q) => Math.round(q).toString(16).padStart(2, "0")).join("");
  return <>{v.map((val, i) => { const x = -5.6 + i * 2.55, k = mix(1, val / 255, set[i]), c = new THREE.Color("#141a22").lerp(new THREE.Color(base[i]), 0.06 + 0.94 * k).getStyle(); return <group key={i}>
      <Box size={[2.15, 3.3, 0.35]} pos={[x, 0.9, 0]} color="#10151c" r={0.1} s={pop(p(s.lights[i]))} /><mesh position={[x, 0.9, 0.19]} scale={Math.max(0.0001, pop(p(s.lights[i])))}><planeGeometry args={[1.95, 3.1]} /><meshBasicMaterial color={c} toneMapped={false} /></mesh><Lbl t={nm[i]} pos={[x, 3.0, 0.2]} h={0.55} color="#a9b6c6" o={p(s.lights[i])} />
      <D3 t={String(val)} pos={[x, -1.45, 0.2]} size={0.62} color={DEC} s={pop(p(s.levels[i]))} /><D3 t={h.slice(i * 2, i * 2 + 2)} pos={[x, -2.45, 0.4]} size={0.62} color={HEX} s={pop(p(s.codes[i]))} /></group>; })}
    <Wire pts={[[1.2, 0.9, 0], [1.7, 0.9, 0], [2.2, 0.9, 0]]} color="#a9b6c6" r={0.05} p={m} /><Box size={[4.6, 4.2, 0.3]} pos={[5.2, 0.7, -0.05]} color="#0f141b" metal={0.6} r={0.16} s={pop(p(s.mix))} /><mesh position={[5.2, 0.7, 0.12]} scale={Math.max(0.0001, pop(p(s.mix)))}><planeGeometry args={[4.3, 3.9]} /><meshBasicMaterial color={hexOf(v)} toneMapped={false} /></mesh><Lbl t={s.name} pos={[5.2, -1.95, 0.3]} h={0.6} o={m} /></>; };

// an IPv4 address: four bytes
const Ip: React.FC<P> = ({ T, s }) => { const p = at(T), o: number[] = s.octets; return <>{o.map((v, k) => { const x = (k - 1.5) * 4.0, b = v.toString(2).padStart(8, "0"), hot = p(s.read[k]); return <group key={k}><D3 t={String(v)} pos={[x, 2.7, 0]} size={0.95} color={DEC} s={pop(p(s.show, 14, k * 8))} />{k < 3 && <Ball pos={[x + 2.0, 2.35, 0.1]} r={0.12} color={WHITE} glow={0.6} s={p(s.show, 14, k * 8)} />}
      {b.split("").map((c, i) => <Tile key={i} t={c} w={0.72} on={c === "1" ? 1 : 0} color={BIN} pos={[x + ((i % 4) - 1.5) * 0.84, i < 4 ? 0.75 : -0.25, 0]} s={pop(p(s.bits, 10, (k * 8 + i) * 1.5))} />)}<Lbl t={s.sums[k]} pos={[x, -1.35, 0.2]} h={0.5} color={DEC} o={hot} /><Box size={[3.5, 0.05, 0.05]} pos={[x, -0.95, 0.2]} color={DEC} glow={0.8} r={0.01} s={hot} /></group>; })}</>; };

// PWM: a number becomes on-time, and on-time becomes speed
const Pwm: React.FC<P> = ({ T, s }) => { const p = at(T); const duty = mix(s.a / 255, s.b / 255, p(s.change, 30)), x0 = -7.0, W = 8.6, per = W / 3, y0 = -0.4, H = 2.0, show = p(s.on), off = p(s.off); const val = Math.round(mix(s.a, s.b, p(s.change, 30)));
  const ch = T.at(...(String(s.change).split(".").map(Number) as [number, number])); const t1 = Math.min(T.f, ch), t2 = Math.max(0, T.f - ch); const ang = -(t1 * (s.a / 255) + t2 * (s.b / 255)) * 0.5; const scan = ((T.f % 90) / 90) * W;
  return <><D3 t={String(val)} pos={[x0 + W / 2, 3.7, 0]} size={0.95} color={DEC} s={pop(p("0"))} />
    {[0, 1, 2].map((k) => { const a = x0 + k * per; return <group key={k}><Box size={[duty * per * show + 0.01, H, 0.12]} pos={[a + (duty * per * show) / 2, y0 + H / 2, -0.05]} color={BIN} o={0.3} r={0.01} /><Box size={[duty * per * show + 0.01, 0.09, 0.2]} pos={[a + (duty * per * show) / 2, y0 + H, 0]} color={BIN} glow={0.8} r={0.01} /><Box size={[0.09, H, 0.2]} pos={[a, y0 + H / 2, 0]} color={BIN} glow={0.8} r={0.01} s={show} /><Box size={[0.09, H, 0.2]} pos={[a + duty * per, y0 + H / 2, 0]} color={BIN} glow={0.8} r={0.01} s={off} /><Box size={[(1 - duty) * per + 0.01, 0.09, 0.2]} pos={[a + duty * per + ((1 - duty) * per) / 2, y0, 0]} color="#8896a8" r={0.01} s={off} /></group>; })}
    <Lbl t="power on" pos={[x0 + (duty * per) / 2, y0 + H + 0.45, 0.1]} h={0.48} color={BIN} o={show} /><Lbl t="off" pos={[x0 + duty * per + ((1 - duty) * per) / 2, y0 - 0.45, 0.1]} h={0.48} color="#a9b6c6" o={off} /><Box size={[0.04, H + 0.5, 0.05]} pos={[x0 + scan, y0 + H / 2, 0.2]} color={WHITE} glow={0.9} r={0.01} s={show} />
    <Lbl t={`${Math.round(duty * 100)} % of the time`} pos={[x0 + W / 2, -1.75, 0.2]} h={0.66} color={DEC} o={p(s.avg)} />
    <group position={[5.2, 0.9, 0]}><mesh rotation={[Math.PI / 2, 0, 0]} position={[0, 0, -0.8]} castShadow><cylinderGeometry args={[1.0, 1.0, 1.4, 40]} /><meshStandardMaterial color="#aeb7c2" metalness={0.9} roughness={0.3} /></mesh><group rotation={[0, 0, ang]}>{[0, 1, 2].map((i) => <group key={i} rotation={[0, 0, (i * Math.PI * 2) / 3]}><Box size={[0.75, 2.0, 0.1]} pos={[0, 1.15, 0.1]} rot={[0, 0.45, 0]} color="#dfe5ec" r={0.05} rough={0.35} /></group>)}<mesh rotation={[Math.PI / 2, 0, 0]} position={[0, 0, 0.1]}><cylinderGeometry args={[0.36, 0.36, 0.4, 32]} /><meshStandardMaterial color="#39434f" metalness={0.8} roughness={0.3} /></mesh></group></group></>; };

// infrared remote: bits sent as gaps between blinks (NEC timing, LSB first)
const Remote: React.FC<P> = ({ T, s }) => { const p = at(T), n: number = s.n, bits = n.toString(2).padStart(8, "0"), tx = bits.split("").reverse(); const u = 0.47, x0 = -3.1; let x = x0; const seg = tx.map((c) => { const r = { a: x, g: c === "1" ? 3 : 1, c }; x += (1 + r.g) * u; return r; }); const run = p(s.blink, 150) * (x - x0); const y = -1.6; const firstS = seg.findIndex((q) => q.c === "0"), firstL = seg.findIndex((q) => q.c === "1");
  const lit = seg.some((q) => run > q.a - x0 && run < q.a - x0 + u) && run < x - x0 - 0.01;
  return <><group position={[-6.1, 0.4, 0]} rotation={[-0.25, 0.35, 0]}><Box size={[2.2, 5.6, 0.6]} color="#1a1f27" r={0.22} rough={0.45} s={pop(p("0", 16))} />{range(15).map((i) => { const hit = i === 0; return <Box key={i} size={[0.46, 0.4, 0.2]} pos={[((i % 3) - 1) * 0.64, 1.7 - Math.floor(i / 3) * 0.78, 0.34]} color={hit ? DEC : "#4b5665"} glow={hit ? 0.7 * p(s.press) : 0} r={0.08} s={p("0", 16)} />; })}<Ball pos={[0, 2.85, 0.05]} r={0.2} color={lit ? "#ff5a4a" : "#4a1c1c"} glow={lit ? 1.4 : 0} s={p("0", 16)} /></group>
    <D3 t={String(n)} pos={[2.4, 3.5, 0]} size={1.1} color={DEC} s={pop(p(s.press))} />{bits.split("").map((c, i) => <Tile key={i} t={c} w={0.95} on={c === "1" ? 1 : 0} color={BIN} pos={[2.4 + (i - 3.5) * 1.12, 1.7, 0]} s={pop(p(s.bits, 10, i * 5))} />)}<Lbl t={s.sum} pos={[2.4, 0.6, 0.1]} h={0.55} color="#a9b6c6" o={p(s.sumAt)} />
    {seg.map((q, i) => { const o = run > 0 && run >= q.a - x0 ? 1 : 0; return o ? <group key={i}><Box size={[u, 1.0, 0.25]} pos={[q.a + u / 2, y, 0]} color="#f0281a" glow={0.35} r={0.04} /><Lbl t={q.c} pos={[q.a + u + (q.g * u) / 2, y - 0.85, 0.1]} h={0.52} color={q.c === "1" ? BIN : "#a9b6c6"} o={p(s.short)} /></group> : null; })}{run >= x - x0 - 0.01 && <Box size={[u, 1.0, 0.25]} pos={[x + u / 2, y, 0]} color="#f0281a" glow={0.35} r={0.04} />}{run > 0 && <Box size={[run + 0.01, 0.05, 0.1]} pos={[x0 + run / 2, y - 0.5, 0]} color="#5d6a7a" r={0.01} />}
    <Lbl t="short gap = 0" pos={[0.0, -0.55, 0.1]} h={0.5} color="#a9b6c6" o={p(s.short)} /><Lbl t="long gap = 1" pos={[4.6, -0.55, 0.1]} h={0.5} color={BIN} o={p(s.long)} /></>; };

// bits cut into groups of `size` from the point outwards; every group is one octal (or hex) digit. up = start from the digits
const Groups: React.FC<P> = ({ T, s }) => { const p = at(T), size: number = s.size || 3, up = !!s.up, c = col(s.color || "oct"); const [I, F] = (s.bits as string).split("."); const zl = (size - (I.length % size)) % size, zr = F ? (size - (F.length % size)) % size : 0;
  const all = "0".repeat(zl) + I + (F || "") + "0".repeat(zr), n = all.length, G = n / size, GI = (zl + I.length) / size; const isPad = (i: number) => i < zl || i >= n - zr; const ptW = F ? 0.55 : 0, k0 = n * 1.14 + (G - 1) * 0.55 + ptW, w = Math.min(s.w || 1.3, 13.6 / k0), st = w * 1.14; const sp = up ? 1 : p(s.split, 22);
  const gap = sp * 0.55 * w, tot = n * st + (G - 1) * gap + ptW * w; const X = (i: number) => { const g = Math.floor(i / size); return (i + 0.5) * st + g * gap + (F && g >= GI ? ptW * w : 0) - tot / 2; }; const gx = (g: number) => (X(g * size) + X(g * size + size - 1)) / 2; const yb = up ? 0.55 : 1.7, yd = up ? 3.15 : -1.0; const num = (g: number) => parseInt(all.slice(g * size, g * size + size), 2); const px = F ? (X(GI * size - 1) + X(GI * size)) / 2 : 0;
  const lead = up ? all.search("1") : 0; const go = up ? 0 : p(s.split, 14) * (1 - p(s.pad || s.steps?.find((q: any) => q), 12)), yw = yb + w * 1.25;
  return <>{go > 0.01 && (F ? <><Way x0={px} x1={X(0)} y={yw} o={go} u={p(s.split, 40)} quiet /><Way x0={px} x1={X(n - 1)} y={yw} o={go} u={p(s.split, 40)} quiet /></> : <Way x0={X(n - 1)} x1={X(0)} y={yw} o={go} u={p(s.split, 40)} />)}{all.split("").map((b, i) => { const g = Math.floor(i / size), j = i % size, pad = !up && isPad(i), done = p(s.steps?.[g]), on = b === "1", gone = up && s.drop && i < lead ? 1 - p(s.drop, 12) : 1; const show = up ? p(s.steps?.[g], 12, 6 + j * 5) : pad ? p(s.pad, 12, i * 4) : p(s.show, 12, i * 2);
      return <group key={i}><Tile t={b} w={w} color={pad ? DEC : BIN} tc={pad ? DEC : undefined} on={on || pad ? 1 : 0} pos={[X(i), yb, 0]} s={pop(show) * gone} /><Lbl t={String(1 << (size - 1 - j))} pos={[X(i), yb + w * 1.02, 0.2]} h={Math.min(0.62, w * 0.62)} color={on && done > 0.5 ? DEC : "#9fb0c4"} o={p(s.weights, 12, (size - 1 - j) * 6) * gone} /></group>; })}
    {range(G).map((g) => { const o = p(up ? s.show : s.steps?.[g], 14, up ? g * 6 : 4), gw = size * st - 0.12, line = up ? p(s.steps?.[g]) : sp; return <group key={g}><Box size={[gw, 0.05, 0.05]} pos={[gx(g), yb - w * 0.82, 0.2]} color={c} glow={0.8} r={0.01} s={line} /><D3 t={num(g).toString(1 << size).toUpperCase()} pos={[gx(g), yd, 0.2]} size={Math.min(1.05, w * 1.0)} color={c} s={pop(o)} />{s.sums?.[g] && <Lbl t={s.sums[g]} pos={[gx(g), yb - w * 1.18, 0.2]} h={Math.min(0.5, w * 0.48)} color={DEC} o={p(s.steps?.[g])} />}{s.names?.[g] && <Lbl t={s.names[g]} pos={[gx(g), yd - 1.15, 0.2]} h={0.5} color="#a9b6c6" o={p(s.namesAt)} />}</group>; })}
    {F && <><Ball pos={[px, yb - w * 0.45, 0.2]} r={0.12} color={WHITE} glow={0.6} s={pop(up ? p(s.steps?.[GI]) : p(s.show))} /><Ball pos={[px, yd - 0.5, 0.3]} r={0.12} color={c} glow={0.6} s={pop(up ? p(s.show) : p(s.steps?.[GI]))} /></>}
    {s.answer && <D3 t={s.answer} pos={[0, -2.1, 0.6]} size={s.rsize || 0.9} color={col(s.rcolor || (up ? "bin" : "oct"))} s={pop(p(s.resultAt))} />}{s.lines?.map((l: any, i: number) => <Lbl key={"l" + i} t={l.t} pos={[0, l.y ?? -2.1 - i * 0.9, 0.5]} h={l.h || 0.66} color={col(l.color)} o={p(l.at)} />)}</>; };

// all patterns of three bits and the digit each one makes
const Codes: React.FC<P> = ({ T, s }) => { const p = at(T); return <>{range(8).map((k) => { const x = -5.7 + (k % 4) * 3.8, y = k < 4 ? 2.55 : -0.7, o = p(s.steps[k]), b = k.toString(2).padStart(3, "0"); return <group key={k}><Box size={[3.4, 2.9, 0.2]} pos={[x, y - 0.35, -0.3]} color="#161c25" r={0.1} metal={0.5} s={pop(o)} />{b.split("").map((c, j) => <Tile key={j} t={c} w={0.82} color={BIN} on={c === "1" ? 1 : 0} pos={[x + (j - 1) * 0.98, y + 0.35, 0]} s={pop(o)} />)}<D3 t={String(k)} pos={[x, y - 1.05, 0]} size={0.78} color={OCT} s={pop(p(s.steps[k], 12, 6))} /></group>; })}</>; };

// a code or terminal window. lines: {t, at, color?, until?}; out = second window with the results
const Panel: React.FC<{ p: any; x: number; y: number; w: number; h: number; title: string; lines: any[]; at: string; fs: number }> = ({ p, x, y, w, h, title, lines, at: k, fs }) => <group position={[x, y, 0]} scale={pop(p(k, 16))}><Box size={[w, h, 0.22]} color="#0e131a" metal={0.4} rough={0.5} r={0.1} /><Box size={[w - 0.06, 0.62, 0.06]} pos={[0, h / 2 - 0.36, 0.11]} color="#1d2530" r={0.03} />{["#e0605a", "#e0b050", "#58b368"].map((c, i) => <Ball key={c} pos={[-w / 2 + 0.36 + i * 0.32, h / 2 - 0.36, 0.17]} r={0.08} color={c} glow={0.2} />)}<Lbl t={title} pos={[0, h / 2 - 0.36, 0.2]} h={0.38} weight={500} color="#8896a8" />
  {lines.map((l, i) => <Lbl key={i} t={l.t} pos={[-w / 2 + 0.3, h / 2 - 1.2 - (l.row ?? i) * fs * 1.45, 0.2]} h={fs} color={col(l.color || "white")} o={p(l.at) * (l.until ? 1 - p(l.until) : 1)} mono left />)}</group>;
const Code: React.FC<P> = ({ T, s }) => { const p = at(T); const o = s.out; return <><Panel p={p} x={s.x ?? (o ? -3.1 : 0)} y={s.y ?? 1.0} w={s.w || (o ? 7.6 : 12)} h={s.h || 5.6} title={s.title || ""} lines={s.lines} at={s.show || "0"} fs={s.fs || 0.62} />{o && <Panel p={p} x={o.x ?? 4.5} y={o.y ?? 1.0} w={o.w || 5.6} h={o.h || 5.6} title={o.title} lines={o.lines} at={o.show} fs={o.fs || 0.62} />}</>; };

// Linux permission bits: terminal on top, three groups of r w x below. modes: [{n, at}]
const Perm: React.FC<P> = ({ T, s }) => { const p = at(T); const ms: any[] = s.modes; let m = 0; ms.forEach((q, i) => { if (i && p(q.at) > 0.5) m = i; }); const mode: string = ms[m].n, who = ["owner", "group", "others"], L = ["r", "w", "x"], words = ["read", "write", "run"];
  return <><Panel p={p} x={0} y={3.05} w={10.6} h={3.3} title="Terminal" lines={s.lines} at="0" fs={0.53} />{range(3).map((g) => { const d = +mode[g], x = (g - 1) * 4.7, hot = s.focus && p(s.focus) > 0.5 && g === 0; return <group key={g}><Lbl t={who[g]} pos={[x, 0.85, 0.2]} h={0.52} color="#a9b6c6" o={p(ms[0].at)} />{range(3).map((j) => { const on = (d >> (2 - j)) & 1, xx = x + (j - 1) * 1.22; return <group key={j}><Tile t={on ? "1" : "0"} w={1.02} color={BIN} on={on} pos={[xx, -0.35, 0]} s={pop(p(ms[0].at, 12, (g * 3 + j) * 3))} /><Lbl t={words[j]} pos={[xx, -1.32, 0.2]} h={0.42} color={hot && j === 2 ? (on ? BIN : RED) : "#8896a8"} o={p(s.wordsAt)} />{hot && j === 2 && <Box size={[1.24, 0.06, 0.06]} pos={[xx, -1.02, 0.2]} color={on ? BIN : RED} glow={0.9} r={0.01} />}</group>; })}<D3 t={mode[g]} pos={[x, -2.2, 0.5]} size={0.8} color={OCT} s={pop(p(s.digitsAt))} /></group>; })}</>; };

// aircraft transponder: four octal wheels, twelve bits, and a radar scope that shows the code
const Squawk: React.FC<P> = ({ T, s }) => { const p = at(T); const a = s.code as string, b = (s.code2 || a) as string, ch = p(s.change, 30), cur = ch > 0.6 ? b : a, em = ch > 0.6 && !!s.code2; const R = 2.9, cx = 4.9, cy = 1.0, th = -T.f * 0.035, sc = p("0", 18); const bx = 0.9 + T.f * 0.0006, by = 1.0 - T.f * 0.0003; const ba = Math.atan2(by, bx); const age = (((ba - th) % (Math.PI * 2)) + Math.PI * 2) % (Math.PI * 2); const blip = p(s.reply) * (0.55 + 0.45 * (1 - age / (Math.PI * 2)));
  const bits = cur.split("").map((d) => (+d).toString(2).padStart(3, "0")).join(""); const ring = (r: number, o: number) => <mesh key={r} position={[0, 0, 0.13]}><ringGeometry args={[r - 0.018, r + 0.018, 96]} /><meshBasicMaterial color="#2f8f6c" transparent opacity={o} toneMapped={false} /></mesh>;
  return <><group position={[-3.3, 2.75, 0]} scale={0.62 * pop(sc)}><Box size={[8.6, 3.9, 0.4]} pos={[0, 0, -1.4]} color="#1a2028" metal={0.7} r={0.14} />{range(4).map((i) => { const v = mix(+a[i], +b[i], ch) * p(s.dial, 40, i * 6); return <Drum key={i} v={v} symbols="01234567" color={em ? RED : OCT} pos={[(i - 1.5) * 1.75, 0, 0]} />; })}{[1, -1].map((q) => <Box key={q} size={[8.6, 1.15, 0.5]} pos={[0, q * 1.32, 1.3]} color="#2b333e" r={0.08} metal={0.8} rough={0.36} />)}{[1, -1].map((q) => <Box key={"s" + q} size={[0.75, 3.79, 0.5]} pos={[q * 3.92, 0, 1.3]} color="#2b333e" r={0.08} metal={0.8} rough={0.36} />)}<Lbl t="TRANSPONDER" pos={[0, 1.35, 1.6]} h={0.5} weight={600} color="#a9b6c6" /></group>
    {bits.split("").map((c, i) => { const x = -3.3 + (Math.floor(i / 3) - 1.5) * 1.86 + ((i % 3) - 1) * 0.56, on = c === "1", tx = p(s.reply, 8, 10 + i * 4); return <group key={i}><Tile t={c} w={0.48} color={BIN} on={on ? 1 : 0} pos={[x, 0.55, 0]} s={pop(p(s.bits, 10, i * 3))} /><Box size={[0.24, on ? 0.95 : 0.05, 0.16]} pos={[x, -1.55 + (on ? 0.475 : 0.025), 0.1]} color={on ? (em ? RED : BIN) : "#5d6a7a"} glow={on ? 0.45 : 0} r={0.02} s={tx} /></group>; })}{[-1, 1].map((q) => <Box key={q} size={[0.24, 0.95, 0.16]} pos={[-3.3 + q * 3.95, -1.075, 0.1]} color="#8896a8" r={0.02} s={p(s.reply, 8)} />)}<Lbl t="pulse = 1,  no pulse = 0" pos={[-3.3, -2.15, 0.2]} h={0.48} color="#a9b6c6" o={p(s.reply, 14, 50)} />
    <group position={[cx, cy, 0]} scale={sc}><mesh rotation={[Math.PI / 2, 0, 0]} position={[0, 0, -0.05]}><cylinderGeometry args={[R + 0.22, R + 0.22, 0.3, 96]} /><meshStandardMaterial color="#2a323d" metalness={0.8} roughness={0.35} /></mesh><mesh position={[0, 0, 0.115]}><circleGeometry args={[R, 96]} /><meshBasicMaterial color="#07140f" toneMapped={false} /></mesh>{[R / 3, (2 * R) / 3, R - 0.02].map((r) => ring(r, 0.55))}{[0, 1].map((q) => <mesh key={q} position={[0, 0, 0.13]} rotation={[0, 0, (q * Math.PI) / 2]}><planeGeometry args={[2 * R, 0.022]} /><meshBasicMaterial color="#2f8f6c" transparent opacity={0.4} toneMapped={false} /></mesh>)}
      {range(18).map((i) => <mesh key={i} position={[0, 0, 0.14]} rotation={[0, 0, th + i * 0.045]}><circleGeometry args={[R - 0.03, 4, 0, 0.046]} /><meshBasicMaterial color="#4fd6a8" transparent opacity={0.34 * (1 - i / 18)} toneMapped={false} depthWrite={false} /></mesh>)}
      <mesh position={[bx, by, 0.17]}><circleGeometry args={[0.1, 32]} /><meshBasicMaterial color={em ? "#ff5a4a" : "#d8ffef"} transparent opacity={blip} toneMapped={false} /></mesh><Lbl t={cur} pos={[bx + 0.62, by + 0.36, 0.2]} h={0.5} color={em ? "#ff5a4a" : "#d8ffef"} o={p(s.tagAt)} />{em && <Lbl t="EMERGENCY" pos={[0, -1.6, 0.2]} h={0.5} color="#ff5a4a" o={p(s.alarm)} />}</group></>; };

// n balls packed in eights, then in sixty fours: division by 8 that you can see
const Eights: React.FC<P> = ({ T, s }) => { const p = at(T), n: number = s.n, a = p(s.steps[0], 40), b = p(s.steps[1], 40); const n8 = Math.floor(n / 8), r1 = n % 8, n64 = Math.floor(n8 / 8), r8 = n8 % 8; const g = 0.56, R = 0.23;
  const pos = (i: number): V3 => { const v0: V3 = [((i % 20) - 9.5) * 0.68, 3.1 - Math.floor(i / 20) * 0.68, 0]; const q = Math.floor(i / 8), k = i % 8; const one: V3 = [6.0, 3.1 - k * g, 0]; const v1: V3 = i >= n8 * 8 ? one : [(q - (n8 - 1) / 2) * 0.86 - 1.2, 3.1 - k * g, 0]; const v2: V3 = i >= n8 * 8 ? one : q >= n64 * 8 ? [2.2 + (q - n64 * 8 - (r8 - 1) / 2) * 0.86, 3.1 - k * g, 0] : [-4.4 + ((q % 8) - 3.5) * g + Math.floor(q / 8) * 4.6, 3.1 - k * g, 0]; return [0, 1, 2].map((j) => mix(mix(v0[j], v1[j], a), v2[j], b)) as V3; };
  return <>{range(n).map((i) => { const c = i >= n8 * 8 ? (a > 0.5 ? DEC : "#c9d2de") : Math.floor(i / 8) >= n64 * 8 ? (b > 0.5 ? BIN : "#c9d2de") : b > 0.5 ? OCT : "#c9d2de"; return <mesh key={i} position={pos(i)} scale={pop(p(s.show, 10, (i % 20) * 1.2))}><sphereGeometry args={[R, 18, 14]} /><meshStandardMaterial color={c} roughness={0.3} metalness={0.3} /></mesh>; })}
    {[[-4.4, "sixty fours", n64, OCT, s.d?.[0]], [2.2, "eights", r8, BIN, s.d?.[1]], [6.0, "ones", r1, DEC, s.d?.[2]]].map(([x, t, v, c, k]: any) => <group key={t}><Lbl t={t} pos={[x, -1.55, 0.2]} h={0.52} color="#a9b6c6" o={p(k)} /><D3 t={String(v)} pos={[x, -2.55, 0.4]} size={0.95} color={c} s={pop(p(k))} /></group>)}</>; };

// seven-segment digit
const SEG: Record<string, string> = { "0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "abcdfg" };
const Seg7: React.FC<{ d: string; pos: V3; h?: number; color: string; on?: number }> = ({ d, pos, h = 1, color, on = 1 }) => { const w = h * 0.52, t = h * 0.1; const L: Record<string, [number, number, number, number]> = { a: [0, h / 2, w * 0.8, t], g: [0, 0, w * 0.8, t], d: [0, -h / 2, w * 0.8, t], f: [-w / 2, h / 4, t, h * 0.4], b: [w / 2, h / 4, t, h * 0.4], e: [-w / 2, -h / 4, t, h * 0.4], c: [w / 2, -h / 4, t, h * 0.4] };
  return <group position={pos}>{Object.entries(L).map(([k, [x, y, a, b]]) => { const lit = on > 0.5 && (SEG[d] || "").includes(k); return <mesh key={k} position={[x, y, 0]}><planeGeometry args={[a, b]} /><meshBasicMaterial color={lit ? color : "#17211d"} toneMapped={false} /></mesh>; })}</group>; };

// display panel of the Apollo guidance computer, with an octal number converted next to it
const Dsky: React.FC<P> = ({ T, s }) => { const p = at(T), o = p("0", 18), al = p(s.alarmAt), code: string = s.code, ds = code.replace(/^0+/, "").split(""), G = "#7dffa6"; const blink = al > 0.5 && (T.f % 24 < 15 || p(s.steps?.[0]) > 0) ? 1 : 0; const cx = s.steps ? -4.4 : 0;
  return <><group position={[cx, 1.0, 0]} scale={pop(o) * (s.steps ? 1 : 1.12)}><Box size={[6.0, 6.0, 0.4]} pos={[0, 0, -0.25]} color="#3a4048" metal={0.7} rough={0.42} r={0.12} /><Box size={[5.4, 1.1, 0.12]} pos={[0, 2.1, 0]} color="#14181d" r={0.05} />
      <Box size={[2.3, 0.72, 0.1]} pos={[-1.4, 2.1, 0.06]} color={blink ? "#f0b030" : "#3a3422"} glow={blink ? 0.6 : 0} r={0.04} /><Lbl t="PROG" pos={[-1.4, 2.1, 0.16]} h={0.42} color={blink ? "#1a1404" : "#80744f"} />
      <Box size={[2.3, 0.72, 0.1]} pos={[1.4, 2.1, 0.06]} color="#23282e" r={0.04} /><Lbl t="RESTART" pos={[1.4, 2.1, 0.16]} h={0.38} color="#6d7782" />
      <Box size={[5.4, 3.9, 0.12]} pos={[0, -0.7, 0]} color="#0a100d" r={0.05} />{[["VERB", "05", -1.4], ["NOUN", "09", 1.4]].map(([t, v, x]: any) => <group key={t}><Lbl t={t} pos={[x, 0.85, 0.1]} h={0.34} color={G} /><Seg7 d={v[0]} pos={[x - 0.32, 0.2, 0.09]} h={0.75} color={G} on={al} /><Seg7 d={v[1]} pos={[x + 0.32, 0.2, 0.09]} h={0.75} color={G} on={al} /></group>)}
      <mesh position={[0, -0.55, 0.09]}><planeGeometry args={[4.8, 0.03]} /><meshBasicMaterial color={G} transparent opacity={0.5} toneMapped={false} /></mesh>{code.split("").map((d, i) => <Seg7 key={i} d={d} pos={[(i - (code.length - 1) / 2) * 0.92, -1.55, 0.09]} h={1.2} color={G} on={al} />)}</group>
    {s.steps && ds.map((d, i) => { const x = 3.4 + (i - (ds.length - 1) / 2) * 1.75, e = ds.length - 1 - i, k = p(s.steps[i]); return <group key={i}><Lbl t={String(8 ** e)} pos={[x, 2.75, 0.2]} h={0.66} color={k > 0.5 && d !== "0" ? DEC : "#9fb0c4"} o={p(s.weights, 12, e * 6)} /><Tile t={d} w={1.35} color={OCT} on={d === "0" ? 0 : 1} pos={[x, 1.2, 0]} s={pop(p(s.weights, 12, 4))} /><Lbl t={`${d} × ${8 ** e}`} pos={[x, -0.15, 0.2]} h={0.5} color={DEC} o={k} /></group>; })}{s.total && <D3 t={s.total} pos={[3.4, -1.65, 0.3]} size={1.15} color={DEC} s={pop(p(s.totalAt))} />}</>; };

// long binary numbers in rows, cut into fours, each four becoming one hex digit. rows: ["1101...", ...]
const Wall: React.FC<P> = ({ T, s }) => { const p = at(T), rows: string[] = s.rows, n = rows[0].length, sp = p(s.split, 26), w = Math.min(1.15, 13.8 / (n * 1.12 + (n / 4 - 1) * 0.55)), st = w * 1.12, g = sp * 0.55 * w, tot = n * st + (n / 4 - 1) * g, RH = rows.length > 1 ? 3.3 : 0, X = (i: number) => (i + 0.5) * st + Math.floor(i / 4) * g - tot / 2; let k = -1;
  return <>{rows.map((r, q) => { const y = 1.9 - (q - (rows.length - 1) / 2) * RH + (rows.length > 1 ? 0.1 : 0); return <group key={q}>{r.split("").map((b, i) => <Tile key={i} t={b} w={w} color={BIN} on={b === "1" ? 1 : 0} pos={[X(i), y, 0]} s={pop(p(s.show, 10, (q * n + i) * 0.8))} />)}
      {range(n / 4).map((j) => { k++; const v = parseInt(r.slice(j * 4, j * 4 + 4), 2).toString(16).toUpperCase(), x = (X(j * 4) + X(j * 4 + 3)) / 2, c = s.steps ? p(s.steps[k]) : p(s.digitsAt, 12, k * 5); return <group key={j}><Box size={[4 * st - 0.1, 0.05, 0.05]} pos={[x, y - w * 0.8, 0.2]} color={HEX} glow={0.8} r={0.01} s={sp} /><D3 t={v} pos={[x, y - w * 0.8 - 0.75, 0.2]} size={Math.min(0.95, w * 1.25)} color={HEX} s={pop(c)} /></group>; })}</group>; })}
    {s.bytes && range(n / 8).map((j) => { const x = (X(j * 8) + X(j * 8 + 7)) / 2; return <group key={j}><Box size={[8 * st + g - 0.05, 0.05, 0.05]} pos={[x, 3.15, 0.2]} color={DEC} glow={0.8} r={0.01} s={p(s.bytes)} /><Lbl t={`byte ${j + 1}`} pos={[x, 3.6, 0.2]} h={0.52} color={DEC} o={p(s.bytes)} /></group>; })}{s.text && <D3 t={s.text} pos={[0, s.ty ?? -2.4, 0.5]} size={s.tsize || 0.9} color={col(s.tcolor || "hex")} s={pop(p(s.textAt))} />}{s.lines?.map((l: any, i: number) => <Lbl key={"l" + i} t={l.t} pos={[0, l.y ?? -1.2 - i * 0.95, 0.4]} h={l.h || 0.7} color={col(l.color)} o={p(l.at)} />)}</>; };

// the sixteen patterns of four bits
const Codes16: React.FC<P> = ({ T, s }) => { const p = at(T); return <>{range(16).map((k) => { const x = (k % 8 - 3.5) * 1.95, y = k < 8 ? 2.5 : -0.75, o = p(k < 10 ? s.first : s.steps[k - 10], 12, k < 10 ? k * 3 : 0), b = k.toString(2).padStart(4, "0"), L = k > 9; return <group key={k}><Box size={[1.82, 2.95, 0.2]} pos={[x, y - 0.35, -0.3]} color={L ? "#1d1b30" : "#161c25"} r={0.08} metal={0.5} s={pop(o)} />{b.split("").map((c, j) => <Tile key={j} t={c} w={0.37} color={BIN} on={c === "1" ? 1 : 0} pos={[x + (j - 1.5) * 0.42, y + 0.65, 0]} s={pop(o)} />)}<D3 t={k.toString(16).toUpperCase()} pos={[x, y - 0.45, 0]} size={0.8} color={L ? HEX : "#dfe6ee"} s={pop(o)} />{L && <Lbl t={String(k)} pos={[x, y - 1.35, 0]} h={0.46} color={DEC} o={o} />}</group>; })}</>; };

// RFID: the reader's field powers the card, the card answers with 32 bits
const rrect = (w: number, h: number, r: number, z: number): V3[] => { const P: V3[] = []; const c: [number, number, number][] = [[w / 2 - r, h / 2 - r, 0], [-w / 2 + r, h / 2 - r, 1], [-w / 2 + r, -h / 2 + r, 2], [w / 2 - r, -h / 2 + r, 3]]; c.forEach(([x, y, q]) => { for (let i = 0; i <= 4; i++) { const a = ((q + i / 4) * Math.PI) / 2; P.push([x + r * Math.cos(a), y + r * Math.sin(a), z]); } }); P.push(P[0]); return P; };
const Trace: React.FC<{ w: number; h: number; r?: number; z: number; color: string; o?: number; t?: number; glow?: number }> = ({ w, h, r = 0.25, z, color, o = 1, t = 0.028, glow = 0 }) => { const geo = React.useMemo(() => new THREE.TubeGeometry(new THREE.CatmullRomCurve3(rrect(w, h, r, z).map((v) => new THREE.Vector3(...v)), false, "catmullrom", 0.05), 160, t, 6), [w, h, r, z, t]); return o <= 0.01 ? null : <mesh geometry={geo}><meshStandardMaterial color={color} emissive={color} emissiveIntensity={glow} metalness={0.5} roughness={0.4} transparent={o < 1} opacity={o} /></mesh>; };
const Rfid: React.FC<P> = ({ T, s }) => { const p = at(T), tap = p(s.tap, 34), f = p(s.field), rx = p(s.reply), bytes: string[] = s.uid; const cz = mix(4.2, 1.55, tap), cx = mix(-1.6, 0.25, tap), cy = mix(2.6, 0.35, tap); const flick = rx > 0 && rx < 1 ? (T.f % 6 < 3 ? 1 : 0.35) : 1;
  return <><group position={[-4.4, 0.7, 0]} rotation={[-0.35, 0.5, 0.03]} scale={pop(p("0", 18))}>
      <Box size={[4.4, 6.0, 0.16]} color="#12509b" r={0.07} rough={0.5} metal={0.15} />{[0, 1, 2, 3].map((k) => <Trace key={k} w={3.9 - k * 0.26} h={3.7 - k * 0.26} z={0.1} color="#d8b25a" />).map((e, i) => <group key={i} position={[0, 0.9, 0]}>{e}</group>)}<Box size={[0.95, 0.95, 0.14]} pos={[0, -1.75, 0.14]} color="#15181d" r={0.03} rough={0.6} /><Lbl t="RC522" pos={[0, -1.75, 0.23]} h={0.26} color="#c9d2de" /><Box size={[0.7, 0.3, 0.16]} pos={[1.25, -1.75, 0.14]} color="#c3ccd6" metal={0.9} rough={0.25} r={0.05} />{range(8).map((i) => <group key={i}><Box size={[0.3, 0.3, 0.05]} pos={[(i - 3.5) * 0.48, -2.65, 0.09]} color="#d8b25a" metal={0.8} r={0.02} /><Box size={[0.1, 0.1, 0.7]} pos={[(i - 3.5) * 0.48, -2.65, 0.4]} color="#e2c675" metal={0.9} rough={0.3} r={0.02} /></group>)}
      {f > 0 && [0, 1, 2].map((k) => { const u = ((T.f / 45 + k / 3) % 1); return <group key={k} position={[0, 0.9, 0]}><Trace w={3.7 + u * 0.9} h={3.5 + u * 0.9} r={0.5} z={0.25 + u * 1.7} color={rx > 0 ? BIN : OCT} glow={0.9} o={f * (1 - u) * 0.75 * flick} t={0.035} /></group>; })}
      <group position={[cx, cy + 0.55, cz]} rotation={[0.05, -0.12, 0.06]} scale={p(s.card, 18)}><Box size={[4.0, 2.52, 0.09]} color="#e9edf2" r={0.045} rough={0.35} /><Box size={[4.0, 0.5, 0.012]} pos={[0, 0.72, 0.05]} color="#2a3442" r={0.005} /><Lbl t="ENTRY CARD" pos={[-0.75, 0.72, 0.07]} h={0.3} color="#eef2f7" /><Trace w={3.6} h={1.5} r={0.2} z={0.05} color="#b9c2cc" o={0.9} t={0.012} /><Trace w={3.45} h={1.35} r={0.2} z={0.05} color="#b9c2cc" o={0.9} t={0.012} /><Box size={[0.34, 0.34, 0.03]} pos={[1.2, -0.35, 0.05]} color={rx > 0 ? BIN : f > 0.5 && tap > 0.8 ? DEC : "#8a94a0"} glow={f > 0.5 && tap > 0.8 ? 0.8 : 0} r={0.01} /></group></group>
    {bytes.map((h, q) => { const y = 3.35 - q * 1.45, b = parseInt(h, 16).toString(2).padStart(8, "0"); return <group key={q}>{b.split("").map((c, i) => <Tile key={i} t={c} w={0.6} color={BIN} on={c === "1" ? 1 : 0} pos={[0.5 + i * 0.68 + (i > 3 ? 0.25 : 0), y, 0]} s={pop(p(s.reply, 8, (q * 8 + i) * 2.4))} />)}<D3 t={h} pos={[7.0, y, 0.1]} size={0.68} color={HEX} s={pop(p(s.hex, 12, q * 8))} /></group>; })}{s.note && <Lbl t={s.note} pos={[3.9, -2.15, 0.3]} h={0.6} color={col(s.ncolor || "grey")} o={p(s.noteAt)} />}</>; };

// digits with weights and products at a given place: used next to a real device
const Calc: React.FC<{ p: any; c: any; x: number; y?: number }> = ({ p, c, x: X, y = 1.6 }) => { const ds: string[] = c.digits.split(""), b: number = c.base || 16, st = Math.min(1.75, 7 / ds.length), w = st * 0.78; return <>{ds.map((d, i) => { const e = ds.length - 1 - i, x = X + (i - (ds.length - 1) / 2) * st, k = p(c.steps?.[i]); return <group key={i}><Lbl t={String(b ** e)} pos={[x, y + 1.5, 0.2]} h={0.6} color={k > 0.5 && d !== "0" ? DEC : "#9fb0c4"} o={p(c.weights, 12, e * 6)} /><Tile t={d} w={w} color={HEX} on={d === "0" ? 0 : 1} pos={[x, y, 0]} s={pop(p(c.show, 12, i * 5))} /><Lbl t={`${parseInt(d, 16)} × ${b ** e}`} pos={[x, y - 1.25, 0.2]} h={0.44} color={DEC} o={k} /></group>; })}{c.lines?.map((l: any, i: number) => <Lbl key={"l" + i} t={l.t} pos={[X, y - 2.25 - i * 0.92, 0.3]} h={l.h || 0.66} color={col(l.color)} o={p(l.at) * (l.until ? 1 - p(l.until) : 1)} />)}</>; };

// digital thermometer chip on a small board. states: [{digits, temp, at}]
const Thermo: React.FC<P> = ({ T, s }) => { const p = at(T), hot = p(s.warm, 40); const temp = mix(s.t1, s.t2, hot);
  return <><group position={[-4.3, 0.95, 0]} rotation={[-0.3, 0.42, 0.02]} scale={pop(p("0", 18))}><Box size={[4.0, 4.6, 0.18]} color="#7a1f2b" r={0.08} rough={0.5} metal={0.12} /><Trace w={3.7} h={4.3} r={0.25} z={0.1} color="#d9dde2" t={0.012} />
      <Box size={[1.15, 0.85, 0.26]} pos={[0, 0.75, 0.2]} color="#14171b" r={0.04} rough={0.55} />{[-1, 1].map((q) => range(3).map((i) => <Box key={q + "" + i} size={[0.24, 0.16, 0.08]} pos={[q * 0.68, 0.75 + (i - 1) * 0.28, 0.12]} color="#cfd6dd" metal={0.9} rough={0.25} r={0.02} />))}<Lbl t="TMP102" pos={[0, 0.75, 0.34]} h={0.24} color="#c9d2de" />
      {[[-1.35, 1.6], [1.35, 1.6], [-1.35, -0.3], [1.35, -0.3]].map(([x, y], i) => <group key={i}><Box size={[0.44, 0.22, 0.14]} pos={[x, y, 0.14]} color={i % 2 ? "#1c1f24" : "#b58d5e"} r={0.02} /></group>)}{["VCC", "GND", "SDA", "SCL"].map((t, i) => <group key={t}><mesh position={[(i - 1.5) * 0.9, -1.8, 0.1]}><ringGeometry args={[0.13, 0.25, 32]} /><meshStandardMaterial color="#e2c675" metalness={0.8} roughness={0.3} /></mesh><Lbl t={t} pos={[(i - 1.5) * 0.9, -1.35, 0.11]} h={0.26} color="#eef2f7" /></group>)}
      {hot > 0 && [0, 1, 2].map((k) => { const u = (T.f / 50 + k / 3) % 1; return <mesh key={k} position={[0, 0.75, 0.35 + u * 0.9]}><ringGeometry args={[0.55 + u * 0.8, 0.6 + u * 0.8, 48]} /><meshBasicMaterial color="#ff7a45" transparent opacity={hot * (1 - u) * 0.8} toneMapped={false} depthWrite={false} /></mesh>; })}</group>
    <Lbl t={`${temp.toFixed(1)} °C`} pos={[-4.3, 4.35, 0.2]} h={0.95} color={hot > 0.5 ? "#ff9a5c" : WHITE} o={p(s.tempAt)} />{hot > 0.5 && s.b ? <Calc p={p} c={s.b} x={3.4} /> : <Calc p={p} c={s.a} x={3.4} />}</>; };

// engine speed: gauge on the left, the bytes from the diagnostic plug on the right
const Tacho: React.FC<P> = ({ T, s }) => { const p = at(T), shown = mix(0, s.rpm, p(s.needle, 45)), rpm = shown + (p(s.needle, 45) >= 1 ? Math.sin(T.f / 5) * 9 : 0), R = 2.9, A0 = (225 * Math.PI) / 180, A1 = (-45 * Math.PI) / 180, ang = (v: number) => mix(A0, A1, v / 8000), cx = s.calc ? -4.4 : -3.9; const L: string[] = s.bytes;
  return <><group position={[cx, 1.0, 0]} rotation={[-0.08, 0.2, 0]} scale={pop(p("0", 18))}><mesh rotation={[Math.PI / 2, 0, 0]} position={[0, 0, -0.12]}><cylinderGeometry args={[R + 0.2, R + 0.3, 0.45, 96]} /><meshStandardMaterial color="#39424d" metalness={0.85} roughness={0.3} /></mesh><mesh position={[0, 0, 0.115]}><circleGeometry args={[R, 96]} /><meshStandardMaterial color="#0b0f15" roughness={0.6} /></mesh>
      {range(41).map((i) => { const a = ang(i * 200), big = i % 5 === 0, r = R - (big ? 0.34 : 0.24); return <mesh key={i} position={[Math.cos(a) * r, Math.sin(a) * r, 0.13]} rotation={[0, 0, a]}><planeGeometry args={[big ? 0.36 : 0.18, big ? 0.06 : 0.03]} /><meshBasicMaterial color={i >= 32 ? "#ff5a4a" : big ? "#eef2f7" : "#8896a8"} toneMapped={false} /></mesh>; })}{range(9).map((i) => { const a = ang(i * 1000), r = R - 0.88; return <Lbl key={i} t={String(i)} pos={[Math.cos(a) * r, Math.sin(a) * r, 0.15]} h={0.6} color={i > 6 ? "#ff7a6a" : "#eef2f7"} />; })}<Lbl t="× 1000 rpm" pos={[0, 0.85, 0.15]} h={0.32} color="#8896a8" />
      <group rotation={[0, 0, ang(rpm)]} position={[0, 0, 0.26]}><Box size={[2.35, 0.07, 0.05]} pos={[0.95, 0, 0]} color="#ff4a32" glow={0.7} r={0.02} /></group><mesh rotation={[Math.PI / 2, 0, 0]} position={[0, 0, 0.3]}><cylinderGeometry args={[0.26, 0.28, 0.2, 40]} /><meshStandardMaterial color="#2a323d" metalness={0.8} roughness={0.3} /></mesh><Box size={[1.75, 0.72, 0.04]} pos={[0, -1.75, 0.13]} color="#050709" r={0.02} /><Lbl t={String(Math.round(shown))} pos={[0, -1.75, 0.18]} h={0.62} color={DEC} o={p(s.needle)} /></group>
    {L.map((h, i) => { const x = (s.calc ? 3.4 : 3.7) + (i - (L.length - 1) / 2) * 1.75, hotB = i > 1 ? p(s.hot) : 0; return <group key={i}><Box size={[1.5, 1.1, 0.16]} pos={[x, s.calc ? 4.1 : 1.6, -0.1]} color={hotB > 0.5 ? "#2a2440" : "#161c25"} metal={0.5} r={0.07} s={pop(p(s.show, 12, i * 6))} /><Lbl t={h} pos={[x, s.calc ? 4.1 : 1.6, 0.05]} h={0.8} color={hotB > 0.5 ? HEX : "#c3ccd6"} o={p(s.show, 12, i * 6)} mono /></group>; })}{s.calc && <Calc p={p} c={s.calc} x={3.4} y={1.35} />}{s.note && <Lbl t={s.note} pos={[3.7, 0.2, 0.1]} h={0.55} color="#a9b6c6" o={p(s.noteAt)} />}</>; };

// octal <-> hex: open the digits into bits, slide the same bits into new groups, read again. from: "46.53", a/b = bits per digit
const Regroup: React.FC<P> = ({ T, s }) => { const p = at(T), a: number = s.a, b: number = s.b, [fi, ff] = (s.from as string).split("."); const open = (d: string) => d.split("").map((c) => parseInt(c, 16).toString(2).padStart(a, "0")).join(""); const I0 = open(fi), F0 = open(ff || ""), zl = (b - (I0.length % b)) % b, zr = (b - (F0.length % b)) % b, I = "0".repeat(zl) + I0, F = F0 + "0".repeat(zr), nI = I.length, n = nI + F.length, all = I + F; const m = p(s.move, 34), pt = F ? 0.6 : 0; const GA = Math.ceil(I0.length / a) + F0.length / a, GB = nI / b + F.length / b; const w = Math.min(1.15, 13.6 / (n * 1.12 + Math.max(GA, GB) * 0.5 + pt)), st = w * 1.12, g = 0.5 * w;
  const raw = (i: number, q: number) => { if (i < nI) { const j = nI - i; return -(j - 0.5) * st - Math.floor((j - 1) / q) * g - (F ? (pt * w) / 2 : 0); } const j = i - nI + 1; return (j - 0.5) * st + Math.floor((j - 1) / q) * g + (pt * w) / 2; };
  const cA = (raw(zl, a) + raw(n - 1 - zr, a)) / 2, cB = (raw(0, b) + raw(n - 1, b)) / 2; const X = (i: number) => mix(raw(i, a) - cA, raw(i, b) - cB, m); const px = mix(-cA, -cB, m); const y = 1.25, ca = col(s.ca), cb = col(s.cb); const top = (fi + (ff || "")).split("");
  const gA = (k: number) => zl + k * a, gB = (k: number) => k * b;
  return <>{all.split("").map((c, i) => { const pad = i < zl || i >= n - zr, k = Math.floor((i - zl) / a); return <Tile key={i} t={c} w={w} color={pad ? DEC : BIN} tc={pad ? DEC : undefined} on={c === "1" || pad ? 1 : 0} pos={[X(i), y, 0]} s={pop(pad ? p(s.pad ?? s.move, 12, 20) : p(s.open?.[k], 12, ((i - zl) % a) * 4))} />; })}
    {top.map((d, k) => { const x = (X(gA(k)) + X(gA(k) + a - 1)) / 2, o = p(s.show, 12, k * 5); return <group key={k}><D3 t={d} pos={[x, y + 1.75, 0]} size={0.95} color={ca} s={pop(o) * mix(1, 0.72, m)} /><Box size={[a * st - 0.12, 0.05, 0.05]} pos={[(raw(gA(k), a) + raw(gA(k) + a - 1, a)) / 2 - cA, y + w * 0.8, 0.2]} color={ca} glow={0.8} r={0.01} s={p(s.open?.[k]) * (1 - m)} /></group>; })}
    {range(GB).map((k) => { const x = (X(gB(k)) + X(gB(k) + b - 1)) / 2, v = parseInt(all.slice(gB(k), gB(k) + b), 2).toString(16).toUpperCase(); return <group key={k}><Box size={[b * st - 0.12, 0.05, 0.05]} pos={[x, y - w * 0.8, 0.2]} color={cb} glow={0.8} r={0.01} s={m > 0.95 ? 1 : 0} />{s.sums?.[k] && <Lbl t={s.sums[k]} pos={[x, y - w * 0.8 - 0.4, 0.2]} h={0.46} color={DEC} o={p(s.steps?.[k])} />}<D3 t={v} pos={[x, y - w * 0.8 - 1.35, 0.2]} size={0.98} color={cb} s={pop(p(s.steps?.[k], 12, 4))} /></group>; })}
    {F && <><Ball pos={[px, y - w * 0.45, 0.2]} r={0.11} color={WHITE} glow={0.6} s={pop(p(s.open?.[0]))} /><Ball pos={[px, y + 1.35, 0.1]} r={0.11} color={ca} glow={0.6} s={pop(p(s.show))} /><Ball pos={[px, y - w * 0.8 - 1.78, 0.25]} r={0.11} color={cb} glow={0.6} s={pop(p(s.steps?.[nI / b]))} /></>}
    {s.lines?.map((l: any, i: number) => <Lbl key={"l" + i} t={l.t} pos={[0, l.y ?? -2.35, 0.5]} h={l.h || 0.75} color={col(l.color)} o={p(l.at)} />)}</>; };

// the four number systems and every road between them
const Arrow: React.FC<{ a: V3; b: V3; color: string; o: number }> = ({ a, b, color, o }) => { if (o <= 0.01) return null; const d = new THREE.Vector3(b[0] - a[0], b[1] - a[1], b[2] - a[2]), L = d.length() * o, ang = Math.atan2(d.y, d.x); return <group position={a} rotation={[0, 0, ang]}><Box size={[Math.max(0.02, L - 0.3), 0.07, 0.07]} pos={[(L - 0.3) / 2, 0, 0]} color={color} glow={0.5} r={0.02} /><mesh position={[L - 0.18, 0, 0]} rotation={[0, 0, -Math.PI / 2]}><coneGeometry args={[0.17, 0.4, 20]} /><meshStandardMaterial color={color} emissive={color} emissiveIntensity={0.5} /></mesh></group>; };
const Map4: React.FC<P> = ({ T, s }) => { const p = at(T); const N: [string, string, string, V3][] = [["Binary", "base 2", BIN, [0, 2.9, 0]], ["Octal", "base 8", OCT, [-5.6, 1.4, 0]], ["Hexadecimal", "base 16", HEX, [5.6, 1.4, 0]], ["Decimal", "base 10", DEC, [0, -1.9, 0]]];
  return <>{N.map(([t, u, c, q], i) => <group key={t} position={q} scale={pop(p(s.nodes[i]))}><Box size={[3.7, 1.55, 0.3]} color="#19202a" r={0.09} metal={0.5} /><Box size={[3.7, 0.06, 0.32]} pos={[0, 0.76, 0]} color={c} glow={0.8} r={0.01} /><Lbl t={t} pos={[0, 0.16, 0.2]} h={0.66} color={c} /><Lbl t={u} pos={[0, -0.4, 0.2]} h={0.42} color="#a9b6c6" /></group>)}
    <Arrow a={[-1.95, 3.05, 0]} b={[-4.5, 2.35, 0]} color={BIN} o={p(s.three)} /><Arrow a={[-3.65, 1.75, 0]} b={[-1.95, 2.25, 0]} color={OCT} o={p(s.three)} /><Lbl t="groups of 3" pos={[-3.95, 3.35, 0.1]} h={0.5} o={p(s.three)} />
    <Arrow a={[1.95, 3.05, 0]} b={[4.5, 2.35, 0]} color={BIN} o={p(s.four)} /><Arrow a={[3.65, 1.75, 0]} b={[1.95, 2.25, 0]} color={HEX} o={p(s.four)} /><Lbl t="groups of 4" pos={[3.95, 3.35, 0.1]} h={0.5} o={p(s.four)} />
    {[[-4.9, 0.5, -2.0, -1.3], [0, 2.0, 0, -1.0], [4.9, 0.5, 2.0, -1.3]].map(([x, y, u, v], i) => <group key={i}><Arrow a={[x - 0.22, y, 0]} b={[u - 0.22, v, 0]} color={[OCT, BIN, HEX][i]} o={p(s.weightsAt)} /><Arrow a={[u + 0.22, v, 0]} b={[x + 0.22, y, 0]} color={DEC} o={p(s.divide)} /></group>)}<Lbl t="to decimal: weights, then add" pos={[-5.2, -1.75, 0.1]} h={0.48} o={p(s.weightsAt)} /><Lbl t="from decimal: divide" pos={[5.0, -1.75, 0.1]} h={0.48} color={DEC} o={p(s.divide)} /></>; };

// an airliner with its registry card. rows: [{k, v, color, at}]
const wing = (pts: number[][]) => { const s = new THREE.Shape(); pts.forEach(([x, y], i) => (i ? s.lineTo(x, y) : s.moveTo(x, y))); s.closePath(); return s; };
const WING = wing([[0.75, 0], [-0.35, 0], [-1.5, 3.3], [-1.1, 3.3]]), TAILW = wing([[0.4, 0], [-0.25, 0], [-0.85, 1.25], [-0.55, 1.25]]), FIN = wing([[0.55, 0], [-0.45, 0], [-0.95, 1.35], [-0.5, 1.35]]);
const BODY = [[0, 3.35], [0.16, 3.28], [0.32, 3.08], [0.44, 2.75], [0.5, 2.3], [0.5, -1.4], [0.44, -2.1], [0.3, -2.8], [0.14, -3.3], [0, -3.4]].reverse().map(([x, y]) => new THREE.Vector2(x, y));
const ex = (d: number) => ({ depth: d, bevelEnabled: true, bevelSize: 0.02, bevelThickness: 0.02, bevelSegments: 2 });
export const Airliner: React.FC<{ f: number }> = ({ f }) => <group rotation={[0.42 + Math.sin(f / 70) * 0.03, -0.55, 0.1 + Math.sin(f / 55) * 0.03]} position={[0, Math.sin(f / 40) * 0.08, 0]}>
  <mesh rotation={[0, 0, -Math.PI / 2]}><latheGeometry args={[BODY, 48]} /><meshStandardMaterial color="#e9eef4" roughness={0.32} metalness={0.25} side={THREE.DoubleSide} /></mesh>
  {[1, -1].map((q) => <group key={q}><mesh position={[0.35, -0.16, q * 0.35]} rotation={[q * Math.PI / 2, 0, 0]}><extrudeGeometry args={[WING, ex(0.07)]} /><meshStandardMaterial color="#c3ccd7" roughness={0.35} metalness={0.45} /></mesh><mesh position={[-2.6, 0.1, q * 0.15]} rotation={[q * Math.PI / 2, 0, 0]}><extrudeGeometry args={[TAILW, ex(0.05)]} /><meshStandardMaterial color="#c3ccd7" roughness={0.35} metalness={0.45} /></mesh>
    <mesh position={[0.45, -0.46, q * 1.35]} rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.2, 0.25, 0.95, 32]} /><meshStandardMaterial color="#2b6cb8" roughness={0.3} metalness={0.5} /></mesh><mesh position={[0.94, -0.46, q * 1.35]} rotation={[0, Math.PI / 2, 0]}><circleGeometry args={[0.2, 32]} /><meshStandardMaterial color="#10151c" /></mesh>
    {range(15).map((i) => <mesh key={i} position={[2.0 - i * 0.25, 0.12, q * 0.487]}><boxGeometry args={[0.1, 0.13, 0.03]} /><meshStandardMaterial color="#1b2733" roughness={0.2} metalness={0.6} /></mesh>)}</group>)}
  <mesh position={[-2.55, 0.32, -0.03]}><extrudeGeometry args={[FIN, ex(0.06)]} /><meshStandardMaterial color="#2b6cb8" roughness={0.35} metalness={0.4} /></mesh>
  <mesh position={[2.92, 0.2, 0]}><boxGeometry args={[0.26, 0.14, 0.5]} /><meshStandardMaterial color="#141c26" roughness={0.15} metalness={0.7} /></mesh></group>;
const Plane: React.FC<P> = ({ T, s }) => { const p = at(T); return <><group position={[-3.7, 1.35, 0]} scale={0.98 * pop(p("0", 20))}><Airliner f={T.f} /></group>
    <group position={[4.2, 1.1, 0]} scale={pop(p(s.show))}><Box size={[6.6, 6.2, 0.2]} pos={[0, -0.25, 0]} color="#161d26" r={0.08} metal={0.5} /><Box size={[6.6, 0.06, 0.22]} pos={[0, 2.85, 0]} color={OCT} glow={0.8} r={0.01} /><Lbl t={s.title} pos={[-2.9, 2.15, 0.15]} h={0.46} color="#a9b6c6" left />{(s.rows as any[]).map((r, i) => <group key={i} position={[0, 1.15 - i * 1.65, 0.15]}><Lbl t={r.k} pos={[-2.9, 0.2, 0]} h={0.42} color="#8896a8" o={p(r.at)} left /><Lbl t={r.v} pos={[-2.9, -0.45, 0]} h={0.88} color={col(r.color)} o={p(r.at)} mono left /></group>)}</group></>; };

// the easy way to decimal, without any weights: what you have × base, + next digit
const Chain: React.FC<P> = ({ T, s }) => { const p = at(T), ds: string[] = s.digits.split(""), n = ds.length, st = Math.min(5.2, 14 / n), X = (i: number) => (i - (n - 1) / 2) * st, c = col(s.color); let v = 0; const tot = ds.map((d) => (v = v * s.base + parseInt(d, 16)));
  const kc = ds.reduce((a, _, i) => (p(s.steps[i], 2) > 0.5 ? i : a), -1);
  return <><Way x0={X(0)} x1={X(n - 1)} y={4.15} o={p(s.way || s.show, 12, 14)} u={kc < 0 ? 0 : kc / (n - 1)} />{ds.map((d, i) => { const o = p(s.steps[i]), last = i === n - 1, val = parseInt(d, 16); return <group key={i}><Tile t={d} w={1.25} color={c} on={o > 0.3 ? 1 : 0} pos={[X(i), 3.0, 0]} s={pop(p(s.show, 12, i * 5))} />
      <Arrow a={[X(i), 2.05, 0]} b={[X(i), 0.75, 0]} color={c} o={o} /><Lbl t={i ? `+ ${val}` : `${val}`} pos={[X(i) + 0.75, 1.45, 0.1]} h={0.58} color={col(s.color)} o={i ? o : 0} />
      <D3 t={String(tot[i])} pos={[X(i), -0.05, 0]} size={last ? 1.25 : 1.0} color={last ? DEC : WHITE} s={pop(p(s.steps[i], 12, 8))} />
      {i > 0 && <><Arrow a={[X(i - 1) + 0.35 + String(tot[i - 1]).length * 0.36, -0.05, 0]} b={[X(i) - 0.4 - String(tot[i]).length * (last ? 0.5 : 0.36), -0.05, 0]} color={DEC} o={p(s.take[i - 1])} /><Lbl t={`× ${s.base}`} pos={[(X(i - 1) + X(i)) / 2 - 0.15, 0.5, 0.1]} h={0.58} color={DEC} o={p(s.take[i - 1])} /></>}</group>; })}
    {s.lines?.map((l: any, i: number) => <Lbl key={"l" + i} t={l.t} pos={[0, l.y ?? -1.8 - i * 0.9, 0.4]} h={l.h || 0.72} color={col(l.color)} o={p(l.at)} />)}</>; };

// the same "10" in four systems, with the real quantity under it
const Tens: React.FC<P> = ({ T, s }) => { const p = at(T); const it: [number, string, string, string][] = [[10, "decimal", DEC, ""], [2, "binary", BIN, "0b10"], [8, "octal", OCT, ""], [16, "hex", HEX, "0x10"]];
  return <>{it.map(([n, name, c, code], i) => { const x = (i - 1.5) * 4.0, o = p(s.steps[i], 26); return <group key={i} position={[x, 0, 0]}><D3 t="10" pos={[-0.2, 3.3, 0]} size={1.35} color={o > 0.3 ? c : WHITE} s={pop(p(s.show, 14, i * 4))} /><Lbl t={String(n)} pos={[n > 9 ? 1.3 : 1.05, 2.65, 0.3]} h={0.72} color={WHITE} o={p(s.base)} /><Lbl t={name} pos={[0, 1.85, 0.2]} h={0.55} color={c} o={o} />
      {range(n).map((j) => { const a = Math.max(0, Math.min(1, o * n - j)); return a <= 0 ? null : <Ball key={j} pos={[(j % 4 - 1.5) * 0.62, 1.0 - Math.floor(j / 4) * 0.62 + (1 - a) * 0.6, 0]} r={0.26 * a} color={c} />; })}<D3 t={String(n)} pos={[0, -1.95, 0.2]} size={0.9} color={WHITE} s={pop(o)} />{code && <Lbl t={code} pos={[0, 4.65, 0.2]} h={0.62} color={c} o={p(s.code)} mono />}</group>; })}</>; };

// double and add, with real balls. bits "110101", steps[i] = when bit i is used
const Doubling: React.FC<P> = ({ T, s }) => { const p = at(T), B: string[] = s.bits.split(""), R = s.rows || 5, g = 0.62, r = 0.26; let n = 0, k = -1; B.forEach((_, i) => { if (p(s.steps[i], 1) > 0) k = i; }); const before = k <= 0 ? 0 : parseInt(s.bits.slice(0, k), 2), bit = k < 0 ? 0 : +B[k]; n = k < 0 ? 0 : before * 2 + bit;
  const d = k < 0 ? 0 : k === 0 ? 1 : p(s.steps[k], 24), add = k < 0 ? 0 : k === 0 ? p(s.steps[0], 14) : p(s.steps[k], 14, 26); const W = (m: number) => Math.max(1, Math.ceil(m / R)); const wide = mix(W(before), W(n), d); const P = (j: number): V3 => [(Math.floor(j / R) - (wide - 1) / 2) * g + (s.x || -1.2), 0.75 - (j % R) * g, 0];
  const XB = (i: number) => (i - (B.length - 1) / 2) * 1.35 + (s.x || -1.2);
  return <><Way x0={XB(0)} x1={XB(B.length - 1)} y={2.2} o={p(s.way || s.show, 12, 14)} u={k < 0 ? 0 : k / (B.length - 1)} msb={s.ends !== false} />{k >= 0 && <mesh position={[XB(k), 4.5 + Math.sin(T.f / 7) * 0.05, 0.1]} rotation={[0, 0, Math.PI]}><coneGeometry args={[0.24, 0.42, 24]} /><meshStandardMaterial color={DEC} emissive={DEC} emissiveIntensity={0.6} /></mesh>}{B.map((b, i) => <Tile key={i} t={b} w={1.1} color={i === k ? DEC : BIN} tc={i === k ? DEC : undefined} on={i <= k ? 1 : 0} pos={[(i - (B.length - 1) / 2) * 1.35 + (s.x || -1.2), 3.35 + (i === k ? 0.12 : 0), 0]} s={pop(p(s.show, 12, i * 4))} />)}
    {range(before).map((j) => <Ball key={"a" + j} pos={P(j)} r={r} color={BIN} />)}{range(before).map((j) => { const a = P(j), b = P(before + j); return d <= 0.02 ? null : <Ball key={"b" + j} pos={[mix(a[0], b[0], d), mix(a[1], b[1], d), Math.sin(d * Math.PI) * 0.9]} r={r} color={d < 1 || add < 1 ? OCT : BIN} />; })}
    {bit === 1 && add > 0 && <Ball pos={[P(before * 2)[0], mix(P(before * 2)[1] + 1.6, P(before * 2)[1], add), 0.05]} r={r} color={DEC} glow={0.25} />}
    {k >= 0 && <><D3 t={String(d < 0.5 && k > 0 ? before : add < 0.5 ? before * 2 : n)} pos={[6.0, 0.1, 0.2]} size={1.7} color={k === B.length - 1 && add > 0.5 ? DEC : WHITE} />{k > 0 && <><Lbl t="double" pos={[5.2, -1.45, 0.1]} h={0.6} color={OCT} o={d} /><Lbl t={`+ ${bit}`} pos={[7.0, -1.45, 0.1]} h={0.6} color={DEC} o={add} /></>}</>}</>; };

// how many bits: every new bit doubles the tower, until it passes the line. bars [{n, at}], line = the number
const Towers: React.FC<P> = ({ T, s }) => { const p = at(T), H = 5.6, top = s.top || 1024, L = -2.0, bs: any[] = s.bars, st = s.st || 1.45, x0 = -((bs.length - 1) / 2) * st - 0.5; const yl = L + (s.line / top) * H;
  return <>{bs.map((b, i) => { const v = 2 ** b.n, o = p(b.at, 20), h = Math.max(0.03, (v / top) * H) * o, over = v > s.line; return o <= 0.01 ? null : <group key={i} position={[x0 + i * st, 0, 0]}><Box size={[st * 0.66, h, st * 0.66]} pos={[0, L + h / 2, 0]} color={over ? BIN : "#4d8fe0"} r={0.03} rough={0.35} metal={0.25} glow={0.12} /><Lbl t={String(v)} pos={[0, L + h + 0.38, 0.5]} h={v > 99 ? 0.56 : 0.48} o={o} color={over ? BIN : WHITE} /><Lbl t={`${b.n}`} pos={[0, L - 0.42, 0.6]} h={0.55} color="#a9b6c6" o={o} /></group>; })}
    <Lbl t="bits" pos={[x0 - st * 0.95, L - 0.42, 0.6]} h={0.5} color="#a9b6c6" /><Box size={[mix(0.01, bs.length * st + 0.8, p(s.lineAt, 24)), 0.05, 0.05]} pos={[-0.4, yl, 0.75]} color={DEC} glow={1} r={0.01} /><Lbl t={String(s.line)} pos={[x0 + bs.length * st + 0.55, yl, 0.75]} h={0.8} color={DEC} o={p(s.lineAt)} /></>; };

// n small cubes stacked in columns of 16: full columns = first hex digit, the rest = second
const Sixteens: React.FC<P> = ({ T, s }) => { const p = at(T), n: number = s.n, q = Math.floor(n / 16), r = n % 16, g = 0.31, c = 0.27, st = 0.56, f = p(s.fill, 70) * (n + 12); const X = (k: number) => (k - q / 2) * st - 1.6 + (k === q ? 0.45 : 0), Y0 = -1.75; const hx = (v: number) => v.toString(16).toUpperCase();
  return <><D3 t={String(n)} pos={[-7.0, 3.6, 0]} size={1.1} color={DEC} s={pop(p(s.show))} />{range(n).map((j) => { if (j > f) return null; const k = Math.floor(j / 16), i = j % 16, a = Math.min(1, (f - j) / 10); return <mesh key={j} position={[X(k), Y0 + i * g + (1 - a) * 1.4, 0]}><boxGeometry args={[c, c, c]} /><meshStandardMaterial color={k === q ? DEC : HEX} roughness={0.4} metalness={0.15} /></mesh>; })}
    <Box size={[q * st - 0.1, 0.05, 0.05]} pos={[(X(0) + X(q - 1)) / 2, Y0 - 0.38, 0.1]} color={HEX} glow={0.8} r={0.01} s={p(s.count)} /><Lbl t={`${q} full columns`} pos={[(X(0) + X(q - 1)) / 2, Y0 - 0.85, 0.1]} h={0.56} color={HEX} o={p(s.count)} /><Lbl t={`${r} left`} pos={[X(q) + 0.45, Y0 - 0.85, 0.1]} h={0.56} color={DEC} o={p(s.count)} /><Lbl t="16 high" pos={[X(0) - 1.25, Y0 + 7.5 * g, 0.1]} h={0.5} color="#a9b6c6" o={p(s.count)} />
    <Tile t={hx(q)} w={1.8} color={HEX} pos={[4.9, 1.2, 0]} s={pop(p(s.first))} /><Lbl t={`= ${q}`} pos={[4.9, -0.45, 0.1]} h={0.55} color={HEX} o={p(s.first)} /><Tile t={hx(r)} w={1.8} color={DEC} pos={[7.0, 1.2, 0]} s={pop(p(s.second))} /><Lbl t={`= ${r}`} pos={[7.0, -0.45, 0.1]} h={0.55} color={DEC} o={p(s.second)} /></>; };

// blocks of height 8, 4, 2, 1: pick the ones that build the number. make [{v, at}]
const Blocks: React.FC<P> = ({ T, s }) => { const p = at(T), V = [8, 4, 2, 1], u = 0.44, C4 = [HEX, OCT, BIN, DEC], L = -1.35, X = (i: number) => -6.3 + i * 1.75; const ms: any[] = s.make || []; let m = -1; ms.forEach((q, i) => { if (p(q.at, 1) > 0) m = i; }); const cur = m < 0 ? 0 : ms[m].v, go = m < 0 ? 0 : p(ms[m].at, 30), dim8 = p(s.three) * (1 - (m >= 0 && cur > 7 ? 1 : 0)); let h = 0;
  return <>{V.map((v, i) => { const use = (cur & v) !== 0, y0 = L + (v * u) / 2; const base = h; if (use) h += v; const ty = L + (base + v / 2) * u, k = use ? go : 0, o = pop(p(s.show, 14, i * 6)), faded = i === 0 && dim8 > 0.5; return <group key={i}><group position={[mix(X(i), 3.6, k), mix(y0, ty, k) + Math.sin(k * Math.PI) * 0.8, 0]} scale={o}><Box size={[1.15, v * u - 0.05, 1.0]} color={faded ? "#2b3442" : C4[i]} r={0.05} rough={0.38} metal={0.15} glow={faded ? 0 : 0.1} /><Lbl t={String(v)} pos={[0, 0, 0.56]} h={Math.min(0.75, v * u * 0.9)} color={faded ? "#6c7a8c" : "#0c1219"} /></group>{k > 0.05 && <Box size={[1.15, 0.03, 1.0]} pos={[X(i), L, 0]} color={C4[i]} glow={0.5} r={0.01} />}
      <Tile t={use ? "1" : "0"} w={1.0} color={C4[i]} on={use ? 1 : 0} pos={[X(i), L - 0.95, 0.2]} s={m >= 0 && !(i === 0 && cur < 8) ? pop(go) : 0} /></group>; })}
    {m >= 0 && <><Box size={[0.05, cur * u, 0.05]} pos={[4.65, L + (cur * u) / 2, 0]} color={WHITE} glow={0.5} r={0.01} s={go} /><D3 t={String(cur)} pos={[6.1, L + (cur * u) / 2 + 0.1, 0]} size={1.7} color={WHITE} s={pop(go)} /></>}</>; };

// a weighing balance: two ways to write a number, the same weight. left/right {t, sum, v, color}
const Balance: React.FC<P> = ({ T, s }) => { const p = at(T), a = p(s.leftAt, 26), b = p(s.rightAt, 26), tilt = (a - b) * 0.2 + Math.sin(T.f / 9) * 0.02 * Math.max(0, 1 - p(s.level, 60)) * (b > 0 ? 1 : 0), A = 4.3; const side = (q: number, o: any, k: number, sumAt: string) => { const x = q * A * Math.cos(tilt), y = 2.3 - q * A * Math.sin(tilt) * -1; return <group key={q} position={[x, y, 0]}>{[-1, 1].map((e) => <Wire key={e} pts={[[0, 0, 0], [e * 1.35, -2.1, 0]]} color="#8a97a8" r={0.025} />)}<mesh position={[0, -2.18, 0]}><cylinderGeometry args={[1.55, 1.35, 0.16, 48]} /><meshStandardMaterial color="#8d99a8" metalness={0.85} roughness={0.28} /></mesh><group position={[0, -1.35 + (1 - k) * 2.4, 0]} scale={k > 0 ? 1 : 0.0001}><Box size={[2.1, 1.35, 1.1]} color={col(o.color)} r={0.08} rough={0.4} metal={0.15} /><Lbl t={o.t} pos={[0, 0.12, 0.6]} h={0.72} color="#0c1219" /><Lbl t={o.sys} pos={[0, -0.4, 0.6]} h={0.36} color="#0c1219" /></group><Lbl t={o.sum ?? " "} pos={[0, -2.85, 0.4]} h={0.46} color="#c3ccd6" o={p(sumAt)} /><Lbl t={String(o.v)} pos={[0, -3.55, 0.4]} h={0.85} color={DEC} o={p(o.vAt)} /></group>; };
  return <><Box size={[0.24, 5.2, 0.24]} pos={[0, -0.25, -0.3]} color="#6f7d8e" metal={0.85} rough={0.3} r={0.05} /><mesh position={[0, -2.85, -0.3]}><cylinderGeometry args={[1.3, 1.6, 0.3, 48]} /><meshStandardMaterial color="#4a5666" metalness={0.8} roughness={0.35} /></mesh><group position={[0, 2.3, 0]} rotation={[0, 0, tilt]}><Box size={[A * 2 + 0.3, 0.2, 0.26]} color="#a5b1c0" metal={0.85} rough={0.25} r={0.05} /></group><Ball pos={[0, 2.3, 0.1]} r={0.26} color="#d9b45a" />{side(-1, s.left, a, s.leftAt)}{side(1, s.right, b, s.rightAt)}<Lbl t={s.equal || "="} pos={[0, 3.75, 0]} h={1.1} color={BIN} o={p(s.level)} /></>; };

// cards: recap, or steps of a method
const Cards: React.FC<P> = ({ T, s }) => { const p = at(T), it: any[] = s.items, n = it.length, w = Math.min(4.6, 16 / n - 0.35); return <>{it.map((c, i) => <group key={i} position={[(i - (n - 1) / 2) * (w + 0.35), 0, 0]} scale={pop(p(c.at, 18))}><Box size={[w, 5.2, 0.4]} pos={[0, 0.7, -0.3]} color="#19202a" r={0.06} metal={0.5} /><Box size={[w, 0.05, 0.44]} pos={[0, 3.2, -0.28]} color={col(c.color)} glow={0.6} /><D3 t={c.big} pos={[0, 1.6, 0.1]} size={c.size || 1.1} color={col(c.color)} />{(c.lines as string[]).map((l, j) => <Lbl key={j} t={l} pos={[0, 0.05 - j * 0.85, 0.1]} h={0.52} color={j ? "#a9b6c6" : WHITE} />)}</group>)}</>; };

// homework: big number(s), and boxes with a question mark
const Home: React.FC<P> = ({ T, s }) => { const p = at(T), it: any[] = s.items; return <>{it.map((x, i) => { const y = 2.5 - i * (it.length > 2 ? 1.9 : 2.5); return <group key={i}><D3 t={x.t} pos={[-3.0, y, 0]} size={0.95} color={col(x.color)} s={pop(p(x.at, 16))} /><Lbl t="=" pos={[2.0, y, 0.1]} h={1.0} o={p(x.at, 14, 8)} /><Tile t="?" w={1.3} color={col(x.to)} pos={[3.8, y, 0]} s={pop(p(x.at, 14, 14))} /><Lbl t={x.label} pos={[5.7, y, 0.1]} h={0.55} color={col(x.to)} o={p(x.at, 14, 14)} /></group>; })}</>; };
const End: React.FC<P> = ({ T }) => { const p = at(T); return <><D3 t="GetYr" pos={[0, 1.6, 0]} size={2.0} color="#e6eefb" glow={0.03} s={pop(p("0", 20))} /><Lbl t="Get Your Roots" pos={[0, -0.1, 0.3]} h={0.95} color={BIN} o={p("0", 40)} /></>; };

// plain big text lines, each landing on its word
const Big: React.FC<P> = ({ T, s }) => { const p = at(T); return <>{(s.items as any[]).map((x, i) => { const off = x.until ? p(x.until, 10) : 0; return x.flat ? <Lbl key={i} t={x.t} pos={[x.x || 0, x.y || 0, 0.3]} h={x.size || 0.8} color={col(x.color)} o={p(x.at) * (1 - off)} /> : <D3 key={i} t={x.t} pos={[x.x || 0, x.y || 0, 0]} size={x.size || 1.2} color={col(x.color)} s={pop(p(x.at)) * (1 - off)} />; })}</>; };

const C: Record<string, [React.FC<P>, Cam[]]> = { ...POW, ...BXN, ...GQK, ...BRD, ...QZK, ...RVK, ...MDK, ...IMK, ...BWK, ...LCD3, ...SVK, ...CVG, ...VDT, ...HDK, ...CPU, ...FMK, ...ZOK, ...FGK, ...PLK, ...CSK, ...RMK, ...MMK, ...ICK, ...DAK, ...ADK, ...SQM, ...AYK, ...AMK, ...RDK, ...SQD, ...FSK, ...ANK, ...JHN, ...RNG, ...MDN, ...SYC, ...RPL, ...CNK, ...LFK, ...UNK, ...BDK, ...PIPK, ...PISK, ...SIPK, ...SSK, ...SHK, ...RGK, ...JCV, ...SCV, ...FCV, ...TFK, ...MSK, ...RCK, ...JKK, ...DFF, ...SRF, ...VSK, ...CKK, ...LTK, ...CPK, ...BTK, ...SQK, ...HZK, ...ALK, ...XSK, ...GYK, ...CVK, ...PAK, ...CMP, ...SGK, ...KEY, ...PRI, ...ENC, ...DFN, ...DCD, ...DMX, ...MXG, ...MXF, ...MXB, ...MXK, ...BCA, ...SRA, ...CLA, ...ASB, ...PAD, ...FSB, ...HSB, ...FAD, ...HAD, ...CMB, ...VEM, ...QMC, ...SIX, ...FLR, ...JKR, ...DNT, ...KRL, ...KMP, ...TLV, ...CAN, ...PSK, ...SPK, ...MMX, ...FCP, ...SMP, ...BFN, ...CNS, ...DMO, ...LAW, ...BLX, ...BLA, ...THR, ...CHI, ...CMO, ...DIO, ...XNOK, ...NAL, ...XNA, ...UNI, ...XNG, ...XORG, ...NN, ...NOTG, ...ORG, ...NET, ...ANDG, ...SHOW, ...GATE, ...BLOCK, ...HAM, ...PAR, ...CONV, ...EBC, ...ASC, ...GRAY, ...XS3, ...BCDS, ...CODE, ...FLT, ...OVF, ...SGN, ...NINE, ...COMP, ...HEXA, ...OCTA, ...MUL, ...ARI, ...LIM, ...SYS, ...PUL, ...SIG, ...OPEN, ...DOUBT, title: [Title, [["0.0", -2.2, 1.3, 14.5, 0, 0.6, 0], ["0.1", 0, 1.3, 14.5, 0, 0.6, 0]]], weights: [Weights, cam(13.8, 1.2, 0.35)], pack: [Pack, cam(15.5, 1.4, 0.0)], ladder: [Ladder, cam(15, 1.0, 0.2, 0.4)], frac: [Frac, cam(15, 1.0, 0.3)], subtract: [Subtract, cam(16, 1.4, 0.9)], dip: [Dip, cam(16, 1.0, 0.6)], leds: [Leds, cam(16, 2.6, 0.6)], rgb: [Rgb, cam(15.5, 1.1, 0.4)], ip: [Ip, cam(15.8, 1.0, 0.7)], groups: [Groups, cam(14.4, 1.1, 0.35)], wall: [Wall, cam(14.8, 1.1, 0.55)], codes16: [Codes16, cam(15.0, 1.2, 0.55)], rfid: [Rfid, cam(15.4, 1.2, 0.75)], chain: [Chain, cam(14.6, 1.1, 0.75)], plane: [Plane, cam(15.4, 1.1, 0.8)], regroup: [Regroup, cam(14.4, 1.1, 0.45)], map: [Map4, cam(15.4, 1.1, 0.7)], thermo: [Thermo, cam(15.6, 1.2, 0.85)], tacho: [Tacho, cam(15.6, 1.2, 0.85)], eights: [Eights, cam(15.0, 1.0, 0.4)], dsky: [Dsky, cam(14.8, 1.1, 0.75)], codes: [Codes, cam(15.2, 1.2, 0.55)], code: [Code, cam(14.6, 1.3, 0.8)], perm: [Perm, cam(15.4, 1.4, 0.95)], squawk: [Squawk, cam(15.2, 1.2, 0.85)], pwm: [Pwm, cam(15.5, 1.2, 0.7)], remote: [Remote, cam(15.5, 1.1, 0.7)], tens: [Tens, cam(15.6, 1.4, 0.95)], doubling: [Doubling, cam(15.0, 1.1, 0.9)], towers: [Towers, cam(15.4, 1.6, 0.9)], sixteens: [Sixteens, cam(15.4, 1.2, 0.8)], blocks: [Blocks, cam(14.8, 1.5, 0.75)], balance: [Balance, cam(15.6, 1.3, 0.8)], cards: [Cards, cam(16.5, 1.4, 0.4)], home: [Home, cam(15.5, 1.0, 0.5)], end: [End, cam(15, 1.4, 0.5)], big: [Big, cam(15.5, 1.1, 0.5)] };
export const kitSet = (s: S) => { const [K, k] = C[s.type]; return { cam: (s.cam || k) as Cam[], floor: s.floor ?? -3.2, acc: col(s.acc || "bin"), C: ({ T }: { T: Clock }) => <K T={T} s={s} /> }; };
