// Thumbnail of the VLSI course: close-up of a wafer, one chip lifted out of it (own drawing, not a real chip)
import * as THREE from "three"; import { RoomEnvironment } from "three/examples/jsm/environments/RoomEnvironment.js";
let sd = 7; const R = () => (sd = (sd * 16807) % 2147483647) / 2147483647, W = 1600, H = 900;
const r = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); r.setSize(W, H); r.setPixelRatio(1); r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.15; r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; document.body.appendChild(r.domElement);
const s = new THREE.Scene(); s.background = new THREE.Color("#0b0e15"); s.environment = new THREE.PMREMGenerator(r).fromScene(new RoomEnvironment(), 0.03).texture; s.environmentIntensity = 0.55;
function die(N, hero) { const c = document.createElement("canvas"); c.width = c.height = N; const g = c.getContext("2d"), u = N / 100, f = (k, x, y, w, h) => { g.fillStyle = k; g.fillRect(x * u, y * u, w * u, h * u); };
  f("#151b2c", 0, 0, 100, 100); for (let i = 0; i < 24; i++) for (const [x, y] of [[4 + i * 3.9, 1.3], [4 + i * 3.9, 96.3], [1.3, 4 + i * 3.9], [96.3, 4 + i * 3.9]]) f("#f2c35a", x, y, 2.4, 2.4);
  const mem = (x, y, w, h, a, b) => { f(a, x, y, w, h); for (let i = x + 0.5; i < x + w - 0.5; i += 1.3) for (let j = y + 0.5; j < y + h - 0.5; j += 2.1) f(b, i, j, 0.95, 1.6); };
  const logic = (x, y, w, h, P) => { f(P[0], x, y, w, h); for (let j = y + 0.3; j < y + h - 0.5; j += 0.95) for (let i = x + 0.3; i < x + w - 1;) { const q = 0.3 + R() * 1.5; f(P[1 + Math.floor(R() * (P.length - 1))], i, j, Math.min(q, x + w - 0.3 - i), 0.68); i += q + 0.12; } };
  const B = ["#0d3a66", "#2f8fe0", "#49b4ff", "#1c64b4", "#8ad4ff"], O = ["#5b2c0c", "#f08a2c", "#ffb547", "#c25c18", "#ffd58a"], M = ["#3b1a5c", "#9a5cf0", "#c08aff", "#6a35b8"], T = ["#0c4a42", "#22c7a0", "#5cf0c8", "#128a70"];
  logic(6, 6, 27, 27, B); logic(35, 6, 27, 27, B); logic(6, 35, 27, 20, B); logic(35, 35, 27, 20, B); mem(64, 6, 30, 23, "#14532d", "#4ade80"); mem(64, 31, 30, 24, "#14532d", "#37c56c"); logic(6, 58, 40, 36, O); logic(48, 58, 22, 17, M); logic(48, 77, 22, 17, T); mem(72, 58, 22, 17, "#5c1a2e", "#ff6b81"); logic(72, 77, 22, 17, M);
  g.globalAlpha = 0.55; for (let i = 0; i < 40; i++) { f("#ffd58a", 5 + R() * 90, 5, 0.16, 90); f("#dbeafe", 5, 5 + R() * 90, 90, 0.16); } g.globalAlpha = 1;
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; return t; }
const small = die(512), big = die(2048, 1);
const wafer = new THREE.Group(); s.add(wafer);
const base = new THREE.Mesh(new THREE.CylinderGeometry(15, 15, 0.16, 200), new THREE.MeshPhysicalMaterial({ color: "#9fb0c8", metalness: 1, roughness: 0.38 })); base.receiveShadow = true; wafer.add(base);
const hx = 0, hz = 0, P = 2.06, geo = new THREE.BoxGeometry(1.94, 0.03, 1.94);
for (let i = -7; i <= 7; i++) for (let j = -7; j <= 7; j++) { const x = i * P, z = j * P; if (Math.hypot(Math.abs(x) + 1, Math.abs(z) + 1) > 14.5 || (i === hx && j === hz)) continue;
  const hue = (0.52 + 0.055 * (i * 0.9 + j * 1.3) + 2) % 1, col = new THREE.Color().setHSL(hue, 0.75, 0.62);
  const top = new THREE.MeshPhysicalMaterial({ map: small, color: col, metalness: 0.55, roughness: 0.42, emissive: col, emissiveMap: small, emissiveIntensity: 0.28, iridescence: 1, iridescenceIOR: 1.8, clearcoat: 0.3, clearcoatRoughness: 0.4 }), side = new THREE.MeshStandardMaterial({ color: "#39465c" });
  const m = new THREE.Mesh(geo, [side, side, top, side, side, side]); m.position.set(x, 0.095, z); m.receiveShadow = true; wafer.add(m); }
const hole = new THREE.Mesh(new THREE.PlaneGeometry(1.94, 1.94), new THREE.MeshBasicMaterial({ color: "#0a0f1a" })); hole.rotation.x = -Math.PI / 2; hole.position.set(0, 0.1, 0); wafer.add(hole);
const H0 = new THREE.Group(), sd2 = new THREE.MeshStandardMaterial({ color: "#aab6c8", metalness: 0.9, roughness: 0.25 }), tp = new THREE.MeshPhysicalMaterial({ map: big, metalness: 0.1, roughness: 0.6, emissive: "#ffffff", emissiveMap: big, emissiveIntensity: 0.5 });
const hero = new THREE.Mesh(new THREE.BoxGeometry(3.5, 0.2, 3.5), [sd2, sd2, tp, sd2, sd2, sd2]); hero.castShadow = true; H0.add(hero); H0.position.set(0.15, 2.15, -0.25); H0.rotation.set(0.38, 0.42, 0.0); s.add(H0);
const gl = new THREE.PointLight("#ffb547", 16, 9); gl.position.set(0, 0.9, 0); s.add(gl);
const k = new THREE.DirectionalLight("#ffffff", 1.7); k.position.set(-6, 12, 5); k.castShadow = true; k.shadow.mapSize.set(2048, 2048); k.shadow.radius = 8; Object.assign(k.shadow.camera, { left: -8, right: 8, top: 8, bottom: -8 }); s.add(k);
const p1 = new THREE.PointLight("#5ab8ff", 60, 40); p1.position.set(9, 5, -7); s.add(p1); const p2 = new THREE.PointLight("#c07aff", 60, 40); p2.position.set(-10, 5, -5); s.add(p2);
s.fog = new THREE.Fog("#0b0e15", 13, 27); wafer.rotation.y = 0.28;
const cam = new THREE.PerspectiveCamera(34, W / H, 0.1, 100); cam.position.set(0, 8.6, 10.4); cam.lookAt(0, 0.75, 0.25); r.render(s, cam); window.ok = 1;
