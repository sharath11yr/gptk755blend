// Shared 3D parts kit (units: millimetres). Every product model is assembled from these.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';

export const PITCH = 2.54;
const geoCache = new Map();
const g = (key, make) => { let x = geoCache.get(key); if (!x) { x = make(); geoCache.set(key, x); } return x; };

/* ---------- textures ---------- */
export function canvasTex(w, h, draw, srgb = true) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); draw(x, w, h);
  const t = new THREE.CanvasTexture(c); t.anisotropy = 4; if (srgb) t.colorSpace = THREE.SRGBColorSpace; return t;
}
export function chipTex(lines, bg = '#17191d', fg = 'rgba(205,210,216,.8)') {
  return canvasTex(256, 256, (x, W, H) => { x.fillStyle = bg; x.fillRect(0, 0, W, H); x.fillStyle = fg; x.textAlign = 'center'; x.textBaseline = 'middle';
    const n = lines.length; lines.forEach((t, i) => { x.font = `600 ${i === 0 && n > 1 ? 38 : 32}px Arial`; x.fillText(t, W / 2, H / 2 + (i - (n - 1) / 2) * 46); });
    x.beginPath(); x.arc(30, 30, 11, 0, 7); x.fillStyle = 'rgba(255,255,255,.14)'; x.fill(); });
}

/* ---------- materials (created once, shared) ---------- */
let M;
export function mats() {
  if (M) return M;
  const std = (o) => new THREE.MeshStandardMaterial(o), phys = (o) => new THREE.MeshPhysicalMaterial(o);
  M = {
    gold: std({ color: '#e2b75a', metalness: 1, roughness: .22 }),
    tin: std({ color: '#cfd3d6', metalness: 1, roughness: .32 }),
    steel: std({ color: '#d6dadf', metalness: 1, roughness: .2 }),
    alu: std({ color: '#b9bfc7', metalness: 1, roughness: .42 }),
    copper: std({ color: '#c99a4b', metalness: 1, roughness: .3 }),
    blackPlastic: std({ color: '#141516', roughness: .55 }),
    darkPlastic: std({ color: '#25282d', roughness: .5 }),
    whitePlastic: std({ color: '#eef0f2', roughness: .45 }),
    bluePlastic: std({ color: '#2f6fd1', roughness: .4 }),
    yellowPlastic: std({ color: '#f2c230', roughness: .45 }),
    clearPlastic: phys({ color: '#e8f0f8', roughness: .08, transmission: .85, thickness: 1.5, transparent: true, opacity: .55 }),
    epoxy: phys({ color: '#1a1c20', roughness: .45, clearcoat: .3 }),
    rubber: std({ color: '#1c1d1f', roughness: .9 }),
    ceramic: std({ color: '#b8926a', roughness: .6 }),
    resistorBody: std({ color: '#1b1b1b', roughness: .5 }),
    mesh: std({ color: '#b9bec5', metalness: .9, roughness: .5 }),
    acrylic: phys({ color: '#d9ecff', roughness: .05, transmission: .7, thickness: 3, transparent: true, opacity: .6 }),
    glassLens: phys({ color: '#0b1220', roughness: .05, metalness: .2, clearcoat: 1 }),
    ledRed: phys({ color: '#ff3b30', emissive: '#ff2a1a', emissiveIntensity: 2, roughness: .15 }),
    ledBlue: phys({ color: '#3fa9ff', emissive: '#1e7bff', emissiveIntensity: .35, roughness: .15 }),
    ledGreen: phys({ color: '#3bd16f', emissive: '#19b34d', emissiveIntensity: 1.4, roughness: .15 }),
  };
  return M;
}
const cached = new Map();
export const colorMat = (hex, o = {}) => { const k = hex + JSON.stringify(o); if (!cached.has(k)) cached.set(k, new THREE.MeshStandardMaterial({ color: hex, roughness: .45, ...o })); return cached.get(k); };
export const texMat = (tex, o = {}) => new THREE.MeshPhysicalMaterial({ map: tex, roughness: .5, ...o });

/* ---------- primitives ---------- */
export function box(w, h, d, m, r = .15) {
  const rr = Math.min(r, w / 2 - .001, h / 2 - .001, d / 2 - .001);
  const geo = rr > .02 ? g(`rb${w},${h},${d},${rr}`, () => new RoundedBoxGeometry(w, h, d, 2, rr)) : g(`b${w},${h},${d}`, () => new THREE.BoxGeometry(w, h, d));
  return new THREE.Mesh(geo, m);
}
export function cyl(rt, rb, h, m, seg = 24) { return new THREE.Mesh(g(`c${rt},${rb},${h},${seg}`, () => new THREE.CylinderGeometry(rt, rb, h, seg)), m); }
export function put(o, x = 0, y = 0, z = 0, ry = 0) { o.position.set(x, y, z); if (ry) o.rotation.y = ry; return o; }
export function grp(...kids) { const G = new THREE.Group(); kids.forEach(k => k && G.add(k)); return G; }
export function topLabel(w, d, tex, y) { const p = new THREE.Mesh(new THREE.PlaneGeometry(w, d), texMat(tex)); p.rotation.x = -Math.PI / 2; p.position.y = y + .01; return p; }

/* ---------- printed circuit board with silkscreen ---------- */
// silk(ctx, toPx) draws in mm coordinates (origin at board centre, +x right, +z towards the viewer)
function _pcb({ w, d, t = 1.6, mask = '#10161f', silk, holes = [], pinHoles = [], corner = 1.2, pad = '#c9a24a', gloss = .5 }) {
  const S = Math.min(40, 2200 / Math.max(w, d)), W = Math.round(w * S), H = Math.round(d * S);
  const px = (x) => x * S + W / 2, pz = (z) => z * S + H / 2;
  const tex = canvasTex(W, H, (x) => {
    const m = new THREE.Color(mask), lt = m.clone().offsetHSL(0, 0, .05).getStyle(), dk = m.clone().offsetHSL(0, 0, -.03).getStyle();
    const gr = x.createLinearGradient(0, 0, W, H); gr.addColorStop(0, lt); gr.addColorStop(1, dk); x.fillStyle = gr; x.fillRect(0, 0, W, H);
    const rnd = ((a) => () => (a = (a * 16807) % 2147483647) / 2147483647)(Math.round(w * 97 + d));
    x.strokeStyle = m.clone().offsetHSL(0, 0, .09).getStyle(); x.globalAlpha = .55; x.lineWidth = .28 * S; x.lineCap = x.lineJoin = 'round';
    for (let i = 0; i < Math.round(w * d / 30); i++) { let a = (rnd() - .5) * w * .85, b = (rnd() - .5) * d * .8; x.beginPath(); x.moveTo(px(a), pz(b)); for (let k = 0; k < 3; k++) { if (k % 2) b += (rnd() - .5) * d * .35; else a += (rnd() - .5) * w * .3; x.lineTo(px(a), pz(b)); } x.stroke(); }
    x.globalAlpha = 1;
    for (let i = 0; i < Math.round(w * d / 22); i++) { const a = px((rnd() - .5) * w * .9), b = pz((rnd() - .5) * d * .85); x.fillStyle = pad; x.beginPath(); x.arc(a, b, .3 * S, 0, 7); x.fill(); x.fillStyle = '#120d05'; x.beginPath(); x.arc(a, b, .14 * S, 0, 7); x.fill(); }
    for (const [a, b, r = .85] of pinHoles) { x.fillStyle = pad; x.beginPath(); x.arc(px(a), pz(b), r * S, 0, 7); x.fill(); x.fillStyle = '#0a0a0a'; x.beginPath(); x.arc(px(a), pz(b), r * .52 * S, 0, 7); x.fill(); }
    for (const [a, b, r] of holes) { x.fillStyle = pad; x.beginPath(); x.arc(px(a), pz(b), r * 1.6 * S, 0, 7); x.fill(); }
    x.fillStyle = x.strokeStyle = '#eef2f7'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.lineWidth = .18 * S;
    silk && silk(x, { px, pz, S, font: (mm, wgt = 600) => (x.font = `${wgt} ${mm * S}px Arial`) });
  });
  tex.flipY = false;
  const sh = new THREE.Shape(), hw = w / 2, hd = d / 2, r = Math.min(corner, hw, hd);
  sh.moveTo(-hw + r, -hd); sh.lineTo(hw - r, -hd); sh.quadraticCurveTo(hw, -hd, hw, -hd + r); sh.lineTo(hw, hd - r); sh.quadraticCurveTo(hw, hd, hw - r, hd); sh.lineTo(-hw + r, hd); sh.quadraticCurveTo(-hw, hd, -hw, hd - r); sh.lineTo(-hw, -hd + r); sh.quadraticCurveTo(-hw, -hd, -hw + r, -hd);
  for (const [a, b, rr] of holes) { const p = new THREE.Path(); p.absarc(a, -b, rr, 0, Math.PI * 2, true); sh.holes.push(p); }
  const geo = new THREE.ExtrudeGeometry(sh, { depth: t, bevelEnabled: true, bevelThickness: .06, bevelSize: .06, bevelSegments: 1, curveSegments: 12 });
  geo.rotateX(-Math.PI / 2);
  const pos = geo.attributes.position, uv = new Float32Array(pos.count * 2);
  for (let i = 0; i < pos.count; i++) { uv[i * 2] = (pos.getX(i) + hw) / w; uv[i * 2 + 1] = (pos.getZ(i) + hd) / d; }
  geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
  const top = new THREE.MeshPhysicalMaterial({ map: tex, roughness: .5, clearcoat: gloss, clearcoatRoughness: .35 });
  const edge = new THREE.MeshStandardMaterial({ color: new THREE.Color(mask).lerp(new THREE.Color('#5b5a3c'), .5), roughness: .8 });
  const mesh = new THREE.Mesh(geo, [top, edge]); mesh.userData.top = t; return mesh;
}

/* ---------- connectors & parts ---------- */
function _maleHeader(n, { down = true, rows = 1, solder = true, boardT = 1.6 } = {}) {
  const K = mats(), G = new THREE.Group(), len = n * PITCH;
  const pinGeo = g('pin', () => new THREE.BoxGeometry(.64, 11.4, .64));
  for (let r = 0; r < rows; r++) {
    const z = (r - (rows - 1) / 2) * PITCH;
    G.add(put(box(len, 2.5, 2.5, K.blackPlastic, .2), 0, down ? -1.25 : boardT + 1.25, z));
    for (let i = 0; i < n; i++) {
      const x = (i - (n - 1) / 2) * PITCH, p = new THREE.Mesh(pinGeo, K.gold);
      p.position.set(x, down ? -3.0 : boardT + 3.6, z); G.add(p);
      if (solder) { const s = new THREE.Mesh(g('sold', () => new THREE.SphereGeometry(.85, 12, 6, 0, Math.PI * 2, 0, Math.PI / 2)), K.tin); s.scale.y = .5; s.position.set(x, down ? boardT : -.01, z); if (!down) s.rotation.x = Math.PI; G.add(s); }
    }
  }
  return G;
}
function _femaleHeader(n, boardT = 1.6) {
  const K = mats(), G = new THREE.Group(), len = n * PITCH;
  G.add(put(box(len, 8.5, 2.5, K.blackPlastic, .2), 0, boardT + 4.25, 0));
  for (let i = 0; i < n; i++) G.add(put(box(1, .2, 1, colorMat('#050505'), 0), (i - (n - 1) / 2) * PITCH, boardT + 8.52, 0));
  return G;
}
function _microUSB() { const K = mats(); return grp(put(box(7.6, 2.8, 5.8, K.steel, .6), 0, 1.4, 0), put(box(6.2, 1.6, .4, colorMat('#08090a', { roughness: .9 }), .4), 0, 1.4, -2.75), put(box(4.6, .5, .3, K.blackPlastic, .1), 0, 1.6, -2.95)); }
function _usbC() { const K = mats(); return grp(put(box(9, 3.2, 7.4, K.steel, 1.5), 0, 1.6, 0), put(box(8, 2.3, .4, colorMat('#08090a', { roughness: .9 }), 1.1), 0, 1.6, -3.55), put(box(6.4, .6, .3, K.blackPlastic, .1), 0, 1.6, -3.7)); }
function _usbB() { const K = mats(); return grp(put(box(12, 10.9, 16, K.steel, .6), 0, 5.45, 0), put(box(8.5, 7.5, .5, colorMat('#08090a', { roughness: .9 }), .8), 0, 5.6, -7.8), put(box(5.5, 3.5, 1, K.whitePlastic, .3), 0, 5.6, -7.6)); }
function _dcJack() { const K = mats(); return grp(put(box(9, 11, 14, K.blackPlastic, .5), 0, 5.5, 0), put(cyl(3.2, 3.2, .6, colorMat('#050505'), 24), 0, 6.5, -7).rotateX(Math.PI / 2)); }
function _tactSwitch(big = false) { const K = mats(), s = big ? 6 : 4.2; return grp(put(box(s, 1.6, s, K.steel, .2), 0, .8, 0), put(cyl(s * .26, s * .28, 1.3, K.blackPlastic, 20), 0, 2.2, 0), ...[[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([a, b]) => put(box(.9, .3, .6, K.tin, .05), a * (s / 2 + .3), .15, b * (s / 2 - .8)))); }
function _smd(w, d, body, h = .5) { const K = mats(); return grp(put(box(w * .7, h, d, body, .05), 0, h / 2, 0), put(box(w * .16, h * 1.02, d * 1.02, K.tin, .04), -w * .42, h / 2, 0), put(box(w * .16, h * 1.02, d * 1.02, K.tin, .04), w * .42, h / 2, 0)); }
function _qfn(s, lines, h = .9) { const K = mats(), G = grp(put(box(s, h, s, K.epoxy, .08), 0, h / 2, 0)); G.add(topLabel(s * .96, s * .96, chipTex(lines), h)); const n = Math.max(4, Math.round(s * 1.4)); for (let i = 0; i < n; i++) { const o = -s / 2 + .5 + i * (s - 1) / (n - 1); G.add(put(box(.28, .18, .5, K.tin, 0), o, .09, s / 2 + .1), put(box(.28, .18, .5, K.tin, 0), o, .09, -s / 2 - .1), put(box(.5, .18, .28, K.tin, 0), s / 2 + .1, .09, o), put(box(.5, .18, .28, K.tin, 0), -s / 2 - .1, .09, o)); } return G; }
function _qfp(s, lines) { const K = mats(), G = grp(put(box(s, 1.2, s, K.epoxy, .1), 0, .9, 0)); G.add(topLabel(s * .95, s * .95, chipTex(lines), 1.5)); const n = Math.round(s / .8); for (let i = 0; i < n; i++) { const o = -s / 2 + .6 + i * (s - 1.2) / (n - 1); for (const sg of [-1, 1]) { G.add(put(box(.22, .15, 1.2, K.tin, 0), o, .25, sg * (s / 2 + .5)), put(box(1.2, .15, .22, K.tin, 0), sg * (s / 2 + .5), .25, o)); } } return G; }
function _dip(pins, lines, socket = false) { const K = mats(), half = pins / 2, len = half * PITCH, G = new THREE.Group(); if (socket) G.add(put(box(len + 1, 3, 10.2, K.blackPlastic, .3), 0, 1.5, 0)); const y0 = socket ? 3 : .6; G.add(put(box(len, 3.4, 6.6, K.epoxy, .25), 0, y0 + 1.7, 0)); G.add(topLabel(len * .9, 6, chipTex(lines), y0 + 3.4)); for (let i = 0; i < half; i++) { const x = (i - (half - 1) / 2) * PITCH; for (const sg of [-1, 1]) G.add(put(box(.5, 2.4, .3, K.tin, 0), x, y0 + 1, sg * 3.55)); } return G; }
function _sot223(lines) { const K = mats(), G = grp(put(box(6.5, 1.6, 3.5, K.epoxy, .1), 0, .9, 0), put(box(3, .2, 2, K.tin, 0), 0, .1, -2.6)); G.add(topLabel(6.2, 3.2, chipTex(lines), 1.7)); for (let i = -1; i <= 1; i++) G.add(put(box(.7, .2, 1.6, K.tin, 0), i * 2.3, .1, 2.6)); return G; }
function _crystalHC49() { const K = mats(); return grp(put(box(11, 3.6, 4.6, K.steel, 1.6), 0, 1.8, 0)); }
function _elcap(r, h, sleeve = '#1f3f8a') { const K = mats(), G = grp(put(cyl(r, r, h, colorMat(sleeve, { roughness: .35 }), 28), 0, h / 2, 0), put(cyl(r * .92, r * .92, .3, K.alu, 28), 0, h + .05, 0)); G.add(put(box(r * .5, .02, r * 1.8, colorMat('#c8c8c8'), 0), 0, h + .21, 0)); G.add(put(new THREE.Mesh(g('stripe' + r + h, () => new THREE.CylinderGeometry(r * 1.002, r * 1.002, h * .96, 28, 1, true, 0, .9)), colorMat('#d9dde6')), 0, h / 2, 0)); return G; }
function _led5mm(color) { const m = new THREE.MeshPhysicalMaterial({ color, roughness: .1, clearcoat: 1, transmission: .2, thickness: 2, emissive: color, emissiveIntensity: .55 }); const K = mats(); const G = grp(put(cyl(2.5, 2.5, 5.2, m, 24), 0, 2.6, 0), put(new THREE.Mesh(g('dome', () => new THREE.SphereGeometry(2.5, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2)), m), 0, 5.2, 0), put(cyl(2.9, 2.9, .9, m, 24), 0, .45, 0)); G.add(put(box(.45, 14, .45, K.tin, 0), -1.27, -7, 0), put(box(.45, 12, .45, K.tin, 0), 1.27, -6, 0)); return G; }
function _screwTerminal(n, color = '#1f6fd1') { const K = mats(), G = new THREE.Group(), len = n * 5.08; G.add(put(box(len, 10, 7.6, colorMat(color, { roughness: .4 }), .4), 0, 5, 0)); for (let i = 0; i < n; i++) { const x = (i - (n - 1) / 2) * 5.08; G.add(put(cyl(1.6, 1.6, .6, K.steel, 20), x, 10.2, -1.2)); G.add(put(box(2.4, .25, .5, colorMat('#2a2a2a'), 0), x, 10.55, -1.2)); G.add(put(box(3.4, 3.4, .4, colorMat('#0a0a0a'), .4), x, 4.2, 3.82)); } return G; }
function _relayCube(label = 'SRD-05VDC-SL-C') { const t = canvasTex(256, 160, (x, W, H) => { x.fillStyle = '#2b6fd6'; x.fillRect(0, 0, W, H); x.fillStyle = 'rgba(255,255,255,.9)'; x.textAlign = 'center'; x.font = '700 24px Arial'; x.fillText('SONGLE', W / 2, 46); x.font = '600 17px Arial'; x.fillText(label, W / 2, 86); x.fillText('10A 250VAC  10A 30VDC', W / 2, 116); }); return grp(put(box(19, 15.5, 15.5, colorMat('#2b6fd6', { roughness: .35 }), .6), 0, 7.75, 0), topLabel(18, 14.5, t, 15.5)); }
function _heatsink(w, h, d, fins = 9) { const m = colorMat('#1d1f22', { metalness: .6, roughness: .45 }), G = grp(put(box(w, 2.5, d, m, .2), 0, 1.25, 0)); for (let i = 0; i < fins; i++) G.add(put(box(w, h, 1.1, m, .15), 0, h / 2, -d / 2 + .55 + i * (d - 1.1) / (fins - 1))); return G; }
function _wire(points, color, r = .55) { const curve = new THREE.CatmullRomCurve3(points.map(p => new THREE.Vector3(...p))); return new THREE.Mesh(new THREE.TubeGeometry(curve, 48, r, 8, false), colorMat(color, { roughness: .55 })); }
function _dupont(color, at, dir = [0, -1, 0]) { const K = mats(), G = grp(put(box(2.5, 14, 2.5, colorMat('#151515'), .3), 0, 0, 0), put(box(.6, 5, .6, K.tin, 0), 0, -9.5, 0)); G.position.set(...at); G.lookAt(G.position.clone().add(new THREE.Vector3(...dir))); G.rotateX(Math.PI / 2); return G; }
function _wheel(r = 33, w = 26) { const K = mats(), G = new THREE.Group(); const tire = new THREE.Mesh(g('tire' + r, () => new THREE.TorusGeometry(r - 6, 6.5, 14, 40)), K.rubber); tire.scale.z = w / 13; G.add(tire); const hub = cyl(r - 10, r - 10, w * .8, colorMat('#f2c230', { roughness: .4 }), 32); hub.rotation.x = Math.PI / 2; G.add(hub); for (let i = 0; i < 6; i++) { const s = box(4, (r - 12) * 2, w * .9, colorMat('#e0a920'), .5); s.rotation.z = i * Math.PI / 6; G.add(s); } return G; }
function _ttMotor() { const y = colorMat('#f2c230', { roughness: .4 }), K = mats(); const G = grp(put(box(64, 22, 19, y, 2), 0, 0, 0), put(cyl(11, 11, 26, K.alu, 28).rotateZ(Math.PI / 2), 44, 0, 0), put(cyl(2.7, 2.7, 9, colorMat('#f7f7f7'), 16).rotateX(Math.PI / 2), -14, 0, 14)); return G; }

/* ---------- small helpers for labels ---------- */
export const L = (text, x, y, z) => [text, [x, y, z]];
export function tag(o, part, label) { o.userData.part = part; if (label) o.userData.label = label; return o; }

/* ---- default part tags (used for tap-to-learn) ---- */
const _wrap = (fn, part, labelFn) => (...a) => { const o = fn(...a); if (!o.userData.part) tag(o, part, labelFn ? labelFn(...a) : undefined); return o; };
export const pcb = _wrap(_pcb, 'pcb');
export const maleHeader = _wrap(_maleHeader, 'header');
export const femaleHeader = _wrap(_femaleHeader, 'fheader');
export const microUSB = _wrap(_microUSB, 'microusb');
export const usbC = _wrap(_usbC, 'usbc');
export const usbB = _wrap(_usbB, 'usbb');
export const dcJack = _wrap(_dcJack, 'dcjack');
export const tactSwitch = _wrap(_tactSwitch, 'button');
export const qfn = _wrap(_qfn, 'ic', (s, lines) => lines[1] || lines[0]);
export const qfp = _wrap(_qfp, 'ic', (s, lines) => lines[1] || lines[0]);
export const dip = _wrap(_dip, 'ic', (p, lines) => lines[0]);
export const sot223 = _wrap(_sot223, 'ldo', (lines) => lines[0]);
export const crystalHC49 = _wrap(_crystalHC49, 'crystal');
export const elcap = _wrap(_elcap, 'elcap');
export const led5mm = _wrap(_led5mm, 'led5');
export const screwTerminal = _wrap(_screwTerminal, 'screw');
export const relayCube = _wrap(_relayCube, 'relay');
export const heatsink = _wrap(_heatsink, 'heatsink');
export const wire = _wrap(_wire, 'wire');
export const dupont = _wrap(_dupont, 'dupont');
export const wheel = _wrap(_wheel, 'wheel');
export const ttMotor = _wrap(_ttMotor, 'motor');
export const smd = (w, d, body, h) => { const o = _smd(w, d, body, h), M = mats(); return tag(o, body === M.ceramic ? 'cap' : body === M.resistorBody ? 'res' : (body.emissiveIntensity > 0 ? 'led' : 'smd')); };
