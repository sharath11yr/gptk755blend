// Copied from the GetYr Electronics app (sharath-IXVII/plug-playhouse, src3d/) so the Shorts use the same product models.
// Product models. Each template returns { root, labels, explode(k) }.
import * as THREE from 'three';
import * as K from './kit.js';
const { box, put, grp, pcb, PITCH, tag } = K;

function asm(boardT = 1.6) {
  const root = new THREE.Group(), parts = [];
  const add = (obj, x = 0, z = 0, lift = 0, y = boardT + .06, ry = 0) => { put(obj, x, y, z, ry); obj.userData.base = y; obj.userData.lift = lift; root.add(obj); parts.push(obj); return obj; };
  const explode = (k) => { for (const p of parts) p.position.y = p.userData.base + p.userData.lift * k; };
  return { root, add, explode };
}
const pinNames = (arr, x0, z, S) => (c, t) => { t.font(.95); arr.forEach((n, i) => c.fillText(n, t.px(x0 + i * PITCH), t.pz(z))); };

/* =================== ESP32 family =================== */
function wroomModule({ len = 25.5, wid = 18, can = 17.6, text = ['ESPRESSIF', 'ESP-WROOM-32'], wrover = false } = {}) {
  const M = K.mats(), G = new THREE.Group();
  G.add(put(box(wid, .9, len, K.colorMat('#0e1a2b', { roughness: .5 }), .2), 0, .45, 0));
  const n = Math.round((len - 9) / 1.27);
  for (let i = 0; i < n; i++) for (const s of [-1, 1]) G.add(put(box(.9, .95, .8, M.gold, .05), s * (wid / 2 - .4), .45, -len / 2 + 7 + i * 1.27));
  // meander antenna
  const ant = new THREE.Group(); let x = -wid / 2 + 2.5; const zs = -len / 2 + 1.2, ze = -len / 2 + 5.2;
  while (x < wid / 2 - 2.5) { ant.add(put(box(.5, .06, 4.5, M.gold, 0), x, 0, (zs + ze) / 2)); ant.add(put(box(1.7, .06, .5, M.gold, 0), x + .6, 0, x % 2.4 < 1.2 ? zs : ze)); x += 1.2; }
  ant.position.y = .93; G.add(tag(ant, 'antenna'));
  const shieldTex = K.canvasTex(720, Math.round(720 * can / (wid - 2)), (c, W, H) => {
    c.fillStyle = '#c7ccd2'; c.fillRect(0, 0, W, H); for (let y = 0; y < H; y++) { c.fillStyle = `rgba(${Math.random() < .5 ? '255,255,255' : '60,70,80'},${Math.random() * .06})`; c.fillRect(0, y, W, 1); }
    c.fillStyle = 'rgba(55,60,68,.85)'; c.font = '700 64px Arial'; c.fillText(text[0], 60, 130); c.font = '600 48px Arial'; c.fillText(text[1], 60, 220);
    c.font = '500 30px Arial'; ['FCC ID: 2AC7Z-ESP32', 'CE  R 211-161007', 'VENDOR: ' + text[0]].forEach((t, i) => c.fillText(t, 60, 320 + i * 56));
    for (let i = 0; i < 9; i++) for (let j = 0; j < 9; j++) if (Math.random() < .5 || i % 8 === 0 || j % 8 === 0) c.fillRect(W - 280 + i * 22, H - 260 + j * 22, 20, 20);
  });
  const cz = len / 2 - can / 2 - .6;
  G.add(put(box(wid - 2.2, 2.4, can, M.steel, .35), 0, 2.1, cz));
  const lid = new THREE.Mesh(new THREE.PlaneGeometry(wid - 2.8, can - .6), new THREE.MeshStandardMaterial({ map: shieldTex, metalness: 1, roughness: .32 })); lid.rotation.x = -Math.PI / 2; lid.rotation.z = Math.PI / 2; lid.position.set(0, 3.31, cz); G.add(lid);
  return tag(G, 'module', text[1]);
}
const ESP_L = ['EN', 'VP', 'VN', 'D34', 'D35', 'D32', 'D33', 'D25', 'D26', 'D27', 'D14', 'D12', 'D13', 'GND', 'VIN'], ESP_R = ['D23', 'D22', 'TX0', 'RX0', 'D21', 'D19', 'D18', 'D5', 'TX2', 'RX2', 'D4', 'D2', 'D15', 'GND', '3V3'];
function espDevkit({ wrover = false } = {}) {
  const w = wrover ? 55 : 51.4, d = 28.3, A = asm(), M = K.mats(), x0 = -17.78;
  const ph = []; for (let i = 0; i < 15; i++) for (const s of [-1, 1]) ph.push([x0 + i * PITCH, s * 11.43]);
  A.root.add(pcb({ w, d, mask: '#10161f', pinHoles: ph, holes: [[-w / 2 + 2.5, -11.6, .8], [-w / 2 + 2.5, 11.6, .8], [w / 2 - 2.5, -11.6, .8], [w / 2 - 2.5, 11.6, .8]],
    silk: (c, t) => { pinNames(ESP_L, x0, -9.3)(c, t); pinNames(ESP_R, x0, 9.3)(c, t); c.save(); c.translate(t.px(-w / 2 + 2.2), t.pz(0)); c.rotate(-Math.PI / 2); t.font(1.4, 700); c.fillText(wrover ? 'ESP32-WROVER-E' : 'ESP32 DEVKIT V1', 0, 0); c.restore(); t.font(1); c.fillText('EN', t.px(-w / 2 + 4.6), t.pz(-6.5)); c.fillText('BOOT', t.px(-w / 2 + 4.8), t.pz(6.6)); } }));
  A.add(wroomModule(wrover ? { len: 31.4, can: 23, text: ['ESPRESSIF', 'ESP32-WROVER-E'] } : {}), w / 2 - (wrover ? 15.5 : 12.3), 0, 22, undefined, -Math.PI / 2); // antenna at the edge away from USB, as on the real board
  A.add(K.microUSB(), -w / 2 + 2.2, 0, 14, undefined, Math.PI / 2);
  A.add(K.tactSwitch(), -w / 2 + 5, -6.6, 11); A.add(K.tactSwitch(), -w / 2 + 5, 6.6, 11);
  A.add(K.qfn(5, wrover ? ['WCH', 'CH340C'] : ['SILABS', 'CP2102', '2041+']), -11.5, -1.5, 16);
  A.add(K.sot223(['AMS1117', '3.3']), -13.5, 6.6, 15, undefined, Math.PI / 2);
  [[-6.5, 4.5], [-6.5, 2.6], [-4.4, 4.5], [-15.8, -5.6], [-8.2, -5.6], [1.6, 5.4], [1.6, -5.4]].forEach(([x, z], i) => A.add(K.smd(2, 1.25, M.ceramic), x, z, 9 + i % 3));
  [[-4.4, 2.6], [-2.4, 4.5], [-2.4, 2.6], [-8.5, -3.6], [-15.8, -3.7], [3.6, 5.4]].forEach(([x, z], i) => A.add(K.smd(1.6, .8, M.resistorBody, .45), x, z, 8 + i % 3));
  A.add(K.smd(1.6, .8, M.ledRed, .6), -4, -6.2, 10); A.add(K.smd(1.6, .8, M.ledBlue, .6), -1.8, -6.2, 10);
  A.add(K.maleHeader(15), 0, -11.43, -9, 0); A.add(K.maleHeader(15), 0, 11.43, -9, 0);
  return { ...A, labels: [K.L(wrover ? 'ESP32-WROVER (8 MB PSRAM)' : 'ESP-WROOM-32', w / 2 - 12, 5, 0), K.L('Micro-USB', -w / 2 + 2, 4, 0), K.L('30 GPIO pins', 6, -6, 11.4), K.L(wrover ? 'CH340C USB chip' : 'CP2102 USB chip', -11.5, 3, -1.5)] };
}
function espS3() {
  const w = 63, d = 25.4, A = asm(), M = K.mats(), n = 22, x0 = -(n - 1) / 2 * PITCH, ph = [];
  for (let i = 0; i < n; i++) for (const s of [-1, 1]) ph.push([x0 + i * PITCH, s * 11.43]);
  const LN = ['3V3', '3V3', 'RST', '4', '5', '6', '7', '15', '16', '17', '18', '8', '3', '46', '9', '10', '11', '12', '13', '14', '5V', 'G'], RN = ['G', 'TX', 'RX', '1', '2', '42', '41', '40', '39', '38', '37', '36', '35', '0', '45', '48', '47', '21', '20', '19', 'G', 'G'];
  A.root.add(pcb({ w, d, mask: '#0b0c0e', pinHoles: ph, silk: (c, t) => { pinNames(LN, x0, -9.4)(c, t); pinNames(RN, x0, 9.4)(c, t); t.font(1.3, 700); c.fillText('ESP32-S3-DevKitC-1', t.px(-8), t.pz(4.8)); t.font(1); c.fillText('UART', t.px(-28), t.pz(-6.7)); c.fillText('USB', t.px(-28), t.pz(6.8)); } }));
  A.add(wroomModule({ len: 25.5, can: 17.6, text: ['ESPRESSIF', 'ESP32-S3-WROOM-1'] }), w / 2 - 12.5, 0, 22, undefined, Math.PI / 2);
  A.add(K.usbC(), -w / 2 + 3.2, -5, 14, undefined, Math.PI / 2); A.add(K.usbC(), -w / 2 + 3.2, 5, 14, undefined, Math.PI / 2);
  A.add(K.tactSwitch(), -16, -7.3, 11); A.add(K.tactSwitch(), -16, 7.3, 11);
  A.add(K.qfn(4, ['CP2102N']), -8, -3, 15); A.add(K.sot223(['SGM2212', '3.3']), -7, 4, 14, undefined, 0);
  const rgb = K.box(5, 1.6, 5, new THREE.MeshPhysicalMaterial({ color: '#f5f5f5', emissive: '#30ff9a', emissiveIntensity: .6, roughness: .2 }), .3); A.add(tag(rgb, 'rgb'), 2, -6, 10, 1.7);
  [[2, 5.5], [4, 5.5], [-3, -6], [-1, -6]].forEach(([x, z], i) => A.add(K.smd(2, 1.25, M.ceramic), x, z, 9));
  A.add(K.maleHeader(n), 0, -11.43, -9, 0); A.add(K.maleHeader(n), 0, 11.43, -9, 0);
  return { ...A, labels: [K.L('ESP32-S3 (AI, 8 MB PSRAM)', w / 2 - 12, 5, 0), K.L('2 × USB-C', -w / 2 + 3, 5, 0), K.L('44 pins', 10, -6, 11.4), K.L('RGB LED', 2, 4, -6)] };
}
function espC3() {
  const w = 22.5, d = 18, A = asm(1.2), M = K.mats(), ph = [];
  for (let i = 0; i < 8; i++) for (const s of [-1, 1]) ph.push([-8.9 + i * PITCH, s * 7.6]);
  A.root.add(pcb({ w, d, t: 1.2, mask: '#101318', pinHoles: ph, corner: 1, silk: (c, t) => { t.font(.75); ['5V', 'G', '3V3', '4', '3', '2', '1', '0'].forEach((n, i) => c.fillText(n, t.px(-8.9 + i * PITCH), t.pz(-5.9))); ['5', '6', '7', '8', '9', '10', '20', '21'].forEach((n, i) => c.fillText(n, t.px(-8.9 + i * PITCH), t.pz(5.9))); t.font(.9, 700); c.fillText('C3 SuperMini', t.px(2.5), t.pz(3.6)); } }));
  A.add(K.usbC(), -w / 2 + 3.2, 0, 10, 1.26, Math.PI / 2);
  A.add(K.qfn(5, ['ESP32-C3', 'FH4']), 1, -.8, 12);
  A.add(tag(K.box(3.2, 1.2, 1.6, K.colorMat('#f2f2f2', { roughness: .35 }), .2), 'chipant'), 8.6, -1, 9, 1.9);
  A.add(K.tactSwitch(), -1.5, 5, 9); A.add(K.tactSwitch(), 4.5, 5, 9);
  A.add(K.smd(1.6, .8, M.ledBlue, .6), 6, -5, 8); A.add(K.smd(1.6, .8, M.ceramic), 5, 1.8, 8);
  return { ...A, labels: [K.L('ESP32-C3 RISC-V', 1, 3, -1), K.L('USB-C', -w / 2 + 3, 4, 0), K.L('Ceramic antenna', 8.6, 3, -1)] };
}
function espCam() {
  const w = 40.5, d = 27, A = asm(1.2), M = K.mats();
  A.root.add(pcb({ w, d, t: 1.2, mask: '#141518', silk: (c, t) => { t.font(1.3, 700); c.fillText('ESP32-CAM', t.px(-11), t.pz(10.5)); t.font(.9); c.fillText('AI-Thinker', t.px(-11), t.pz(12)); } }));
  A.add(wroomModule({ len: 21, can: 14.5, wid: 17, text: ['AI-THINKER', 'ESP32-S'] }), 8, 0, 20, 1.26, Math.PI / 2);
  const camG = new THREE.Group(); camG.add(K.put(K.box(8.5, 5.5, 8.5, K.colorMat('#151618'), .4), 0, 2.75, 0)); camG.add(K.put(K.cyl(3.2, 3.6, 3, K.colorMat('#1b1c1f', { metalness: .4, roughness: .3 }), 32), 0, 7, 0)); camG.add(K.put(K.cyl(2.2, 2.2, .4, M.glassLens, 32), 0, 8.6, 0)); camG.add(K.put(K.box(7, .3, 16, K.colorMat('#c8862a', { roughness: .35 }), .2), 0, .4, 9));
  A.add(tag(camG, 'ov2640'), -9, -2, 26, 6);
  A.add(tag(K.box(15, 1.8, 14.5, M.steel, .3), 'sdslot'), -8, 5, 12);
  A.add(tag(K.smd(3, 1.5, K.colorMat('#fafafa', { emissive: '#fff8e0', emissiveIntensity: .8 }), 1.2), 'flash'), -17, 9, 10);
  A.add(K.maleHeader(8, { boardT: 1.2 }), 0, -11.4, -9, 0); A.add(K.maleHeader(8, { boardT: 1.2 }), 0, 11.4, -9, 0);
  return { ...A, labels: [K.L('OV2640 2 MP camera', -9, 12, -2), K.L('ESP32-S module', 8, 6, 0), K.L('microSD slot', -8, 4, 5)] };
}

/* =================== Other boards =================== */
function arduinoUno() {
  const w = 68.6, d = 53.3, A = asm(), M = K.mats();
  A.root.add(pcb({ w, d, mask: '#0b6c8a', corner: 2, holes: [[-19.1, -24.1, 1.6], [-20.3, 24.1, 1.6], [32.3, -18.9, 1.6], [32.3, 9.1, 1.6]],
    silk: (c, t) => { t.font(3.4, 800); c.fillText('UNO', t.px(10), t.pz(2)); t.font(1.6, 700); c.fillText('ARDUINO', t.px(10), t.pz(6.5)); t.font(1.1); c.fillText('DIGITAL (PWM~)', t.px(8), t.pz(-18.5)); c.fillText('POWER        ANALOG IN', t.px(4), t.pz(18.5)); c.strokeRect(t.px(-4), t.pz(-3.5), 30 * t.S, 14 * t.S); } }));
  A.add(K.usbB(), -w / 2 + 6, -12, 18, undefined, Math.PI / 2);
  A.add(K.dcJack(), -w / 2 + 7, 17, 16, undefined, Math.PI / 2);
  A.add(K.dip(28, ['ATMEGA328P-PU', 'ATMEL']), 14, 12.5, 20, undefined, 0);
  A.add(K.qfn(5, ['16U2']), -18, -6, 13);
  A.add(K.crystalHC49(), -6, 4.5, 12); A.add(K.tactSwitch(true), -27, -23, 11);
  A.add(K.elcap(3.2, 6), -20, 22, 13); A.add(K.elcap(3.2, 6), -12, 22, 13);
  A.add(K.sot223(['NCP1117', '5.0']), -24, 7, 12, undefined, Math.PI / 2);
  A.add(K.smd(1.6, .8, M.ledGreen, .6), -4, -14, 9); A.add(K.smd(1.6, .8, K.mats().ledRed, .6), -1, -14, 9);
  A.add(K.femaleHeader(10), -4.5, -24.6, 10, 0); A.add(K.femaleHeader(8), 21.5, -24.6, 10, 0);
  A.add(K.femaleHeader(8), -5, 24.6, 10, 0); A.add(K.femaleHeader(6), 20, 24.6, 10, 0);
  return { ...A, labels: [K.L('ATmega328P', 14, 8, 12.5), K.L('USB-B', -w / 2 + 6, 13, -12), K.L('DC barrel jack', -w / 2 + 7, 13, 17), K.L('Female headers', 21.5, 12, -24.6)] };
}
function pico() {
  const w = 51, d = 21, A = asm(1), ph = [], x0 = -(20 - 1) / 2 * PITCH;
  for (let i = 0; i < 20; i++) for (const s of [-1, 1]) ph.push([x0 + i * PITCH, s * 8.9, .8]);
  A.root.add(pcb({ w, d, t: 1, mask: '#0f6b3a', pad: '#d7b25a', pinHoles: ph, corner: .8, silk: (c, t) => { t.font(1.6, 700); c.fillText('Raspberry Pi Pico', t.px(6), t.pz(5.6)); t.font(.9); c.fillText('© 2020', t.px(6), t.pz(7.2)); c.fillText('BOOTSEL', t.px(-12), t.pz(-5.6)); } }));
  A.add(K.microUSB(), -w / 2 + 2.6, 0, 12, 1.05, Math.PI / 2);
  A.add(K.qfn(7, ['RP2-B2', 'RP2040']), 4, -.8, 14, 1.05);
  A.add(tag(K.box(5, 1.2, 6, K.colorMat('#1a1c20'), .1), 'flashchip'), 15, 0, 11, 1.05);
  A.add(K.tactSwitch(), -12, -3, 10, 1.05); A.add(tag(K.box(3.2, .8, 2.5, K.mats().steel, .2), 'crystal'), -5, 4, 9, 1.05);
  A.add(K.smd(1.6, .8, K.mats().ledGreen, .6), -16, 4.4, 8, 1.05);
  return { ...A, labels: [K.L('RP2040 dual-core', 4, 4, -1), K.L('Micro-USB', -w / 2 + 3, 4, 0), K.L('40 castellated pins', 12, 2, 8.9)] };
}

/* =================== Sensors =================== */
function hcsr04() {
  const w = 45, d = 20, A = asm(), M = K.mats();
  A.root.add(pcb({ w, d, mask: '#1d5aa8', corner: .6, silk: (c, t) => { t.font(1.4, 700); c.fillText('HC-SR04', t.px(0), t.pz(-7.6)); t.font(1.1); c.fillText('T', t.px(-13), t.pz(8.2)); c.fillText('R', t.px(13), t.pz(8.2)); ['Vcc', 'Trig', 'Echo', 'Gnd'].forEach((n, i) => c.fillText(n, t.px(-3.8 + i * PITCH), t.pz(5.2))); } }));
  for (const x of [-13, 13]) { const tr = new THREE.Group(); tr.add(K.put(K.cyl(8, 8, 12, M.alu, 40), 0, 6, 0)); tr.add(K.put(K.cyl(7.2, 7.2, .3, M.mesh, 40), 0, 12.1, 0)); const ring = new THREE.Mesh(new THREE.TorusGeometry(7.6, .45, 10, 40), M.alu); ring.rotation.x = Math.PI / 2; ring.position.y = 12.1; tr.add(ring); A.add(tag(tr, 'transducer', x < 0 ? 'T' : 'R'), x, 0, 16); }
  A.add(K.crystalHC49(), 0, -3.5, 10, undefined, 0);
  A.add(K.maleHeader(4, { down: false }), 0, 8.6, 8, 0);
  return { ...A, labels: [K.L('Ultrasonic transmitter', -13, 14, 0), K.L('Receiver', 13, 14, 0), K.L('4-pin header', 0, 9, 8.6)] };
}
function dht11() {
  const A = asm(), M = K.mats(), blue = K.colorMat('#2a8fd8', { roughness: .4 });
  A.root.add(pcb({ w: 28, d: 14, mask: '#1d5aa8', silk: (c, t) => { t.font(1, 700); ['+', 'OUT', '-'].forEach((n, i) => c.fillText(n, t.px(10.5), t.pz(-2.6 + i * 2.6))); } }));
  const cs = new THREE.Group(); cs.add(K.put(K.box(15.5, 6, 12, blue, .8), 0, 3, 0));
  for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) cs.add(K.put(K.box(2.2, .4, 2, K.colorMat('#0a2a4a'), .2), -4.5 + i * 3, 6.05, -3 + j * 3));
  A.add(tag(cs, 'dhtcase'), -3, 0, 14);
  A.add(K.smd(1.6, .8, M.resistorBody), 8, -4.6, 8);
  A.add(K.maleHeader(3, { down: false }), 12.5, 0, 8, 0, Math.PI / 2);
  return { ...A, labels: [K.L('Humidity sensor grille', -3, 9, 0), K.L('3 pins: + OUT -', 12.5, 5, 0)] };
}

/* =================== Modules =================== */
function l298n() {
  const A = asm(), M = K.mats();
  A.root.add(pcb({ w: 43, d: 43, mask: '#a3121c', corner: 1.5, holes: [[-18.5, -18.5, 1.5], [18.5, -18.5, 1.5], [-18.5, 18.5, 1.5], [18.5, 18.5, 1.5]], silk: (c, t) => { t.font(1.3, 700); c.fillText('L298N', t.px(0), t.pz(10)); t.font(1); c.fillText('OUT1  OUT2', t.px(-17), t.pz(-13)); c.fillText('OUT3  OUT4', t.px(17), t.pz(-13)); c.fillText('12V  GND  5V', t.px(-8), t.pz(17)); c.fillText('ENA IN1 IN2 IN3 IN4 ENB', t.px(10), t.pz(14.5)); } }));
  const hs = K.heatsink(23, 24, 16, 9); A.add(hs, 0, -6, 26);
  const chip = tag(K.box(20, 3, 5, M.epoxy, .2), 'ic', 'L298N'); A.add(chip, 0, 3.5, 18, 4);
  A.add(K.screwTerminal(2), -15, -16, 12, undefined, Math.PI); A.add(K.screwTerminal(2), 15, -16, 12, undefined, Math.PI); A.add(K.screwTerminal(3), -9, 16, 12, undefined, 0);
  A.add(K.elcap(4, 8), -15, 4, 14); A.add(K.elcap(4, 8), 15, 4, 14);
  A.add(K.sot223(['78M05']), 4, 11, 11); A.add(K.maleHeader(6, { down: false }), 10, 18.5, 8, 0);
  A.add(K.smd(1.6, .8, M.ledRed, .6), 15, 11, 8);
  return { ...A, labels: [K.L('L298N + heatsink', 0, 26, -6), K.L('Motor outputs', -15, 12, -16), K.L('Power in', -9, 12, 16)] };
}
function relay4() {
  const A = asm(), M = K.mats();
  A.root.add(pcb({ w: 76, d: 56, mask: '#1d5aa8', corner: 1.5, holes: [[-35, -25, 1.6], [35, -25, 1.6], [-35, 25, 1.6], [35, 25, 1.6]], silk: (c, t) => { t.font(1.4, 700); c.fillText('4 Relay Module', t.px(18), t.pz(23.5)); t.font(1); ['IN1', 'IN2', 'IN3', 'IN4'].forEach((n, i) => c.fillText(n, t.px(-34), t.pz(-6 + i * 2.6))); c.fillText('NO  COM  NC', t.px(-24), t.pz(-24)); } }));
  for (let i = 0; i < 4; i++) { const x = -26 + i * 17.5; A.add(K.relayCube(), x, -2, 22); A.add(K.screwTerminal(3), x, -21, 12, undefined, Math.PI); A.add(K.dip(4, ['PC817']), x, 13, 10); A.add(K.smd(1.6, .8, M.ledRed, .6), x + 5, 19, 8); }
  A.add(K.maleHeader(6, { down: false }), -34, 0, 8, 0, Math.PI / 2);
  return { ...A, labels: [K.L('4 × 10 A relays', 0, 18, -2), K.L('Screw terminals', -26, 12, -21), K.L('Opto-isolated inputs', 9, 6, 13)] };
}

/* =================== Components & tools =================== */
function ledKit() {
  const A = asm(0), case_ = new THREE.Group(), cols = ['#ff3b30', '#ff9f0a', '#ffd60a', '#30d158', '#0a84ff'];
  case_.add(K.put(K.box(90, 4, 60, K.colorMat('#d9e3ee', { roughness: .3 }), 2), 0, 2, 0));
  for (let i = 0; i < 6; i++) case_.add(K.put(K.box(1.2, 14, 58, K.colorMat('#cbd6e2', { roughness: .3 }), .3), -45 + i * 18, 9, 0));
  case_.add(K.put(K.box(90, 14, 1.2, K.colorMat('#cbd6e2', { roughness: .3 }), .3), 0, 9, -29.4)); case_.add(K.put(K.box(90, 14, 1.2, K.colorMat('#cbd6e2', { roughness: .3 }), .3), 0, 9, 29.4));
  A.root.add(tag(case_, 'box'));
  const rnd = ((a) => () => (a = (a * 16807) % 2147483647) / 2147483647)(7);
  cols.forEach((c, k) => { for (let i = 0; i < 5; i++) { const l = K.led5mm(c); l.rotation.set(Math.PI / 2 + (rnd() - .5) * .6, (rnd() - .5) * .8, (rnd() - .5) * .9); A.add(l, -36 + k * 18 + (rnd() - .5) * 5, -20 + i * 10 + (rnd() - .5) * 3, 6 + k % 2 * 2, 7.5 + rnd() * 1.5); } });
  const lid = K.box(92, 1.6, 62, K.mats().clearPlastic, 2); lid.rotation.x = -1.1; A.add(tag(lid, 'box'), 0, -46, 30, 26);
  return { ...A, labels: [K.L('5 colours × 20 LEDs', 0, 18, 0), K.L('Storage box', 40, 6, 28)] };
}
function jumpers() {
  const A = asm(0), cols = ['#e53935', '#fb8c00', '#fdd835', '#43a047', '#1e88e5', '#8e24aa', '#6d4c41', '#212121', '#eeeeee', '#00acc1'];
  cols.forEach((c, i) => { const z = (i - 4.5) * 3.2, sag = 8 + (i % 3) * 3; const w = K.wire([[-48, 12, z], [-28, sag + 18, z * 1.2], [0, 2 + i * .6, z * 1.6], [28, sag + 16, z * 1.2], [48, 12, z]], c, .75); A.root.add(w);
    A.root.add(K.dupont(c, [-48, 12, z], [-1, -.6, 0])); A.root.add(K.dupont(c, [48, 12, z], [1, -.6, 0])); });
  return { ...A, labels: [K.L('Dupont connectors', -48, 20, 0), K.L('20 cm silicone wires', 0, 18, 0)] };
}

/* =================== Projects =================== */
function robotCar({ obstacle = false } = {}) {
  const A = asm(0), M = K.mats();
  const ch = new THREE.Group(); ch.add(K.put(K.box(150, 3, 100, M.acrylic, 6), 0, 0, 0)); A.add(tag(ch, 'chassis'), 0, 0, 0, 36);
  for (const s of [-1, 1]) { A.add(K.ttMotor(), -30, s * 36, 6, 26, s > 0 ? 0 : Math.PI); const wl = K.wheel(); wl.rotation.y = Math.PI / 2; A.add(wl, -30, s * 64, 4, 30); }
  const cast = tag(K.cyl(8, 8, 10, M.steel, 24), 'caster'); A.add(cast, 58, 0, 4, 28);
  const uno = arduinoUno(); uno.root.scale.setScalar(.95); A.add(uno.root, -8, 0, 22, 38.5, Math.PI);
  const bat = new THREE.Group(); bat.add(K.put(K.box(58, 16, 32, K.colorMat('#151617'), 1.5), 0, 8, 0)); for (let i = 0; i < 2; i++) bat.add(K.put(K.cyl(9, 9, 52, K.colorMat('#3db7f2', { roughness: .4 }), 24).rotateZ(Math.PI / 2), 0, 12, -7 + i * 14)); A.add(tag(bat, 'battery'), 40, 0, 16, 38.5);
  if (obstacle) { const s = hcsr04(); s.root.rotation.z = Math.PI / 2; s.root.rotation.y = Math.PI / 2; A.add(s.root, 82, 0, 12, 45); A.add(tag(K.box(23, 12, 12, K.colorMat('#2f6fd1'), 1.5), 'mount'), 72, 0, 10, 40); }
  else { const ir = new THREE.Group(); ir.add(K.put(pcb({ w: 18, d: 70, mask: '#121417' }), 0, 0, 0)); for (let i = 0; i < 5; i++) { ir.add(K.put(K.box(5.5, 3.5, 5, K.colorMat('#101010'), .6), 0, -1.6, -24 + i * 12)); ir.add(K.put(K.cyl(1.6, 1.6, 2, K.colorMat('#2a2a6a'), 14), -1.5, -3.6, -24 + i * 12)); } A.add(tag(ir, 'irarray'), 80, 0, 10, -4); }
  [[-20, 20, '#e53935'], [-20, 25, '#212121'], [10, -18, '#fdd835'], [10, -23, '#43a047']].forEach(([x, z, c]) => A.root.add(K.wire([[x, 40, z], [x + 10, 55, z], [x + 25, 52, z * .6], [x + 35, 41, z * .4]], c, .7)));
  return { ...A, labels: [K.L('Arduino Uno brain', -8, 60, 0), K.L(obstacle ? 'Ultrasonic eyes' : '5-channel IR sensor', 80, obstacle ? 68 : 6, 0), K.L('Geared motors', -30, 40, 64), K.L('Battery pack', 40, 60, 0)] };
}
function smartHome() {
  const A = asm(0), M = K.mats();
  A.root.add(tag(K.put(K.box(170, 6, 120, K.colorMat('#f4f6f8', { roughness: .4 }), 4), 0, 3, 0), 'base'));
  for (const [x, z] of [[-70, -48], [70, -48], [-70, 48], [70, 48]]) A.root.add(K.put(K.cyl(3, 3, 10, M.steel, 16), x, 11, z));
  const esp = espDevkit(); A.add(esp.root, -45, -20, 30, 18);
  const rel = relay4(); rel.root.scale.setScalar(.95); A.add(rel.root, 35, 10, 24, 15);
  const ps = new THREE.Group(); ps.add(K.put(K.box(50, 22, 30, K.colorMat('#2d3036'), 2), 0, 11, 0)); ps.add(K.put(K.box(40, .2, 18, K.colorMat('#e8e8e8'), 0), 0, 22.15, 0)); A.add(tag(ps, 'psu'), -45, 32, 18, 6);
  [['#e53935', [-30, 26, -20], [20, 30, 10]], ['#212121', [-28, 26, -18], [20, 30, 14]], ['#fdd835', [-34, 26, -22], [18, 30, 6]]].forEach(([c, a, b]) => A.root.add(K.wire([a, [a[0] + 10, 50, a[2]], [b[0] - 10, 52, b[2]], b], c, .9)));
  const bulb = new THREE.Group(); bulb.add(K.put(new THREE.Mesh(new THREE.SphereGeometry(16, 32, 20), new THREE.MeshPhysicalMaterial({ color: '#fff4d6', emissive: '#ffd27a', emissiveIntensity: .9, roughness: .2, transmission: .3 })), 0, 30, 0)); bulb.add(K.put(K.cyl(8, 8, 16, M.alu, 24), 0, 10, 0)); A.add(tag(bulb, 'bulb'), 70, -40, 20, 6);
  return { ...A, labels: [K.L('ESP32 controller', -45, 34, -20), K.L('4-channel relays', 35, 40, 10), K.L('Controls real lights', 70, 52, -40), K.L('Power supply', -45, 34, 32)] };
}


/* =================== Sensor & display modules =================== */
function trimpot(label = 'Sensitivity') {
  const G = new THREE.Group(), blue = K.colorMat('#2a62c9', { roughness: .35 });
  G.add(K.put(K.box(9.5, 6.5, 9.5, blue, .6), 0, 3.25, 0));
  G.add(K.put(K.cyl(2.6, 2.6, .9, K.colorMat('#f4f4f2', { roughness: .4 }), 24), 0, 6.9, 0));
  G.add(K.put(K.box(3.6, .5, .7, K.colorMat('#8a8a8a'), 0), 0, 7.4, 0));
  return tag(G, 'pot', label);
}
function soic8(label) { const M = K.mats(), G = grp(K.put(box(4.9, 1.5, 3.9, M.epoxy, .1), 0, .75, 0)); G.add(K.topLabel(4.6, 3.6, K.chipTex([label]), 1.5)); for (let i = 0; i < 4; i++) for (const s of [-1, 1]) G.add(K.put(box(.4, .25, 1, M.tin, 0), -1.9 + i * 1.27, .15, s * 2.4)); return tag(G, 'ic', label); }
// a typical blue sensor board: comparator chip, sensitivity trimmer, power + signal LEDs, header pins
function sensorBoard({ w = 32, d = 14, mask = '#1d5aa8', title = 'SENSOR', pins = ['VCC', 'GND', 'DO'], pot = true, comparator = true, holes = true, down = false } = {}) {
  const A = asm(), M = K.mats();
  A.root.add(pcb({ w, d, mask, corner: .8, holes: holes ? [[-w / 2 + 3, 0, 1.5]] : [], silk: (c, t) => { t.font(1.1, 700); c.fillText(title, t.px(2), t.pz(-d / 2 + 1.6)); t.font(.85); pins.forEach((n, i) => c.fillText(n, t.px(w / 2 - 4.5), t.pz((i - (pins.length - 1) / 2) * PITCH))); t.font(.8); c.fillText('PWR', t.px(-2), t.pz(d / 2 - 1.3)); c.fillText('D0-LED', t.px(5), t.pz(d / 2 - 1.3)); } }));
  A.add(tag(K.maleHeader(pins.length, { down }), 'header'), w / 2 - 1.6, 0, 8, undefined, Math.PI / 2);
  if (comparator) A.add(soic8('LM393'), 4, -2.4, 12);
  if (pot) A.add(trimpot(), -6, 1, 14);
  A.add(K.smd(1.6, .8, M.ledRed, .6), -1, 5, 8); A.add(K.smd(1.6, .8, M.ledGreen, .6), 6, 5, 8);
  [[9, 1.5], [9, -1.5], [-1, -5.2], [2, 5.2]].forEach(([x, z]) => A.add(K.smd(1.6, .8, M.resistorBody, .45), x, z, 7));
  A.add(K.smd(2, 1.25, M.ceramic), 9.5, 4, 7);
  return A;
}
function irObstacle() {
  const A = sensorBoard({ title: 'IR OBSTACLE', pins: ['VCC', 'GND', 'OUT'] });
  const tx = K.led5mm('#d9e7ff'); tx.rotation.z = Math.PI / 2; A.add(tag(tx, 'irled'), -16, -2.6, 14, 4.2);
  const rx = K.led5mm('#151515'); rx.rotation.z = Math.PI / 2; A.add(tag(rx, 'irrx'), -16, 2.6, 14, 4.2);
  return { ...A, labels: [K.L('IR emitter', -18, 8, -2.6), K.L('IR receiver', -18, 8, 2.6), K.L('Range adjust', -6, 10, 1)] };
}
function flame() {
  const A = sensorBoard({ title: 'FLAME', pins: ['VCC', 'GND', 'DO', 'AO'] });
  const rx = K.led5mm('#101010'); rx.rotation.z = Math.PI / 2; A.add(tag(rx, 'flamerx'), -16, 0, 14, 4.2);
  return { ...A, labels: [K.L('IR flame detector', -18, 8, 0), K.L('Sensitivity knob', -6, 10, 1)] };
}
function soil() {
  const A = sensorBoard({ title: 'SOIL', pins: ['VCC', 'GND', 'DO', 'AO'] });
  const probe = new THREE.Group(), p = pcb({ w: 20, d: 60, mask: '#1d5aa8', pad: '#d8b45a', silk: (c, t) => { t.font(1.4, 700); c.fillText('YL-69', t.px(0), t.pz(-26)); } });
  probe.add(p); for (const s of [-1, 1]) probe.add(K.put(box(4.4, .1, 44, K.mats().gold, 0), s * 5, 1.62, 6));
  A.add(tag(probe, 'probe'), -42, 0, 10, 0, Math.PI / 2);
  A.root.add(K.wire([[-28, 4, 2], [-22, 10, 2], [-18, 8, -3], [14, 6, -3]], '#e53935', .6)); A.root.add(K.wire([[-28, 4, -2], [-22, 9, -2], [-18, 7, -6], [14, 6, -5]], '#212121', .6));
  return { ...A, labels: [K.L('Soil probe (fork)', -42, 6, 0), K.L('Comparator board', 4, 8, -2)] };
}
function rain() {
  const A = sensorBoard({ title: 'RAIN', pins: ['VCC', 'GND', 'DO', 'AO'] });
  const plate = pcb({ w: 54, d: 40, mask: '#1a1c22', pad: '#d8b45a', silk: (c, t) => { c.strokeStyle = '#d8b45a'; c.lineWidth = 1.1 * t.S; for (let i = 0; i < 9; i++) { const z = -16 + i * 4; c.beginPath(); c.moveTo(t.px(i % 2 ? -24 : -20), t.pz(z)); c.lineTo(t.px(i % 2 ? 20 : 24), t.pz(z)); c.stroke(); } c.beginPath(); c.moveTo(t.px(-24), t.pz(-18)); c.lineTo(t.px(-24), t.pz(18)); c.moveTo(t.px(24), t.pz(-18)); c.lineTo(t.px(24), t.pz(18)); c.stroke(); } });
  A.add(tag(plate, 'rainplate'), -56, 0, 10, 0);
  return { ...A, labels: [K.L('Rain detection plate', -56, 6, 0), K.L('Comparator board', 4, 8, -2)] };
}
function ldr() {
  const A = sensorBoard({ title: 'LDR', pins: ['VCC', 'GND', 'DO', 'AO'] });
  const L = new THREE.Group(), face = K.canvasTex(128, 128, (c, W, H) => { c.fillStyle = '#e8d6a6'; c.beginPath(); c.arc(64, 64, 62, 0, 7); c.fill(); c.strokeStyle = '#b5532c'; c.lineWidth = 7; c.beginPath(); let y = 24; c.moveTo(22, y); for (let i = 0; i < 6; i++) { c.lineTo(106, y); y += 8; c.lineTo(106, y); c.lineTo(22, y + 8); y += 8; } c.stroke(); });
  L.add(K.put(K.cyl(2.6, 2.6, 2, K.colorMat('#d8c79a', { roughness: .3 }), 24), 0, 1, 0)); const top = new THREE.Mesh(new THREE.CircleGeometry(2.5, 24), K.texMat(face)); top.rotation.x = -Math.PI / 2; top.position.y = 2.02; L.add(top);
  for (const s of [-1, 1]) L.add(K.put(box(.45, 3, .45, K.mats().tin, 0), s * 1.3, -1, 0));
  A.add(tag(L, 'ldr'), -12, -2, 14, 4);
  return { ...A, labels: [K.L('Light sensor (LDR)', -12, 9, -2), K.L('Threshold knob', -6, 10, 1)] };
}
function sound() {
  const A = sensorBoard({ title: 'SOUND', pins: ['VCC', 'GND', 'DO', 'AO'] });
  const mic = new THREE.Group(); mic.add(K.put(K.cyl(4.9, 4.9, 6.5, K.mats().alu, 32), 0, 3.25, 0)); mic.add(K.put(K.cyl(4.6, 4.6, .3, K.colorMat('#1a1a1a', { roughness: .95 }), 32), 0, 6.55, 0));
  mic.rotation.z = Math.PI / 2; A.add(tag(mic, 'mic'), -18, 0, 14, 5);
  return { ...A, labels: [K.L('Electret microphone', -20, 10, 0), K.L('Sensitivity knob', -6, 10, 1)] };
}
function mq2() {
  const A = sensorBoard({ title: 'MQ-2 GAS', pins: ['VCC', 'GND', 'DO', 'AO'], w: 32, d: 22 });
  const S = new THREE.Group(), M = K.mats();
  S.add(K.put(K.cyl(9.5, 9.5, 3, K.colorMat('#2a2620', { roughness: .7 }), 36), 0, 1.5, 0));
  S.add(K.put(K.cyl(9.2, 9.2, 9, M.mesh, 36), 0, 7.5, 0));
  const m2 = new THREE.MeshStandardMaterial({ color: '#c6ccd3', metalness: .9, roughness: .55, wireframe: true }); S.add(K.put(new THREE.Mesh(new THREE.CylinderGeometry(9.4, 9.4, 8.6, 36, 8, true), m2), 0, 7.5, 0));
  S.add(K.put(K.cyl(9.5, 9.5, .6, M.steel, 36), 0, 12.2, 0));
  A.add(tag(S, 'mqsensor'), -6, 0, 18, undefined);
  A.root.children.filter(o => o.userData.part === 'pot').forEach(o => { o.position.x = 8; o.position.z = 6; o.userData.base = o.position.y; });
  return { ...A, labels: [K.L('Gas sensing element', -6, 16, 0), K.L('Sensitivity knob', 8, 10, 6)] };
}
function pir() {
  const A = asm(), M = K.mats();
  A.root.add(pcb({ w: 32, d: 24, mask: '#1d6b3a', holes: [[-14, -10, 1], [14, -10, 1], [-14, 10, 1], [14, 10, 1]], silk: (c, t) => { t.font(1, 700); c.fillText('HC-SR501', t.px(0), t.pz(10.5)); } }));
  const dome = new THREE.Group(), lens = new THREE.MeshPhysicalMaterial({ color: '#f3f3ee', roughness: .55, transmission: .35, thickness: 2, clearcoat: .3 });
  dome.add(K.put(box(23, 4, 23, K.colorMat('#f0f0ec', { roughness: .5 }), 1), 0, 2, 0));
  const hemi = new THREE.Mesh(new THREE.SphereGeometry(11.5, 40, 22, 0, Math.PI * 2, 0, Math.PI / 2), lens); hemi.scale.y = .95; hemi.position.y = 4; dome.add(hemi);
  for (let i = 1; i < 6; i++) { const r = new THREE.Mesh(new THREE.TorusGeometry(11.5 * Math.sin(i * .26), .18, 6, 48), K.colorMat('#e3e3dc')); r.rotation.x = Math.PI / 2; r.position.y = 4 + 11.5 * Math.cos(i * .26) * .95; dome.add(r); }
  A.add(tag(dome, 'fresnel'), 0, 0, 22, 1.68);
  // underside parts (shown when exploded / rotated)
  const under = new THREE.Group(); under.add(trimpot('Sensitivity').translateX(-8)); under.add(trimpot('Time delay').translateX(8)); under.rotation.x = Math.PI; A.add(under, 0, 4, -10, -.06);
  A.add(soic8('BISS0001'), 0, -6, -6, -.06).rotation.x = Math.PI;
  A.add(tag(K.maleHeader(3, { down: true }), 'header'), 0, -10.8, -8, 0);
  A.add(tag(grp(K.maleHeader(3, { down: false, solder: false }), K.put(box(5, 2.6, 2.6, K.colorMat('#f2c230'), .3), -1.27, 6.8, 0)), 'jumper'), 11, 7, 8, 0, Math.PI / 2);
  return { ...A, labels: [K.L('Fresnel lens (dome)', 0, 18, 0), K.L('Sensitivity & time knobs', 0, -6, 4), K.L('BISS0001 chip', 0, -8, -6)] };
}
function mpu6050() {
  const A = asm(), M = K.mats(), names = ['VCC', 'GND', 'SCL', 'SDA', 'XDA', 'XCL', 'AD0', 'INT'];
  A.root.add(pcb({ w: 21, d: 16, mask: '#1d5aa8', holes: [[-8, 5.5, 1.5], [8, 5.5, 1.5]], silk: (c, t) => { t.font(.8, 700); names.forEach((n, i) => c.fillText(n, t.px(-8.9 + i * PITCH), t.pz(-4.8))); t.font(1, 700); c.fillText('GY-521', t.px(0), t.pz(6.5)); c.fillText('X →  Y ↑', t.px(5), t.pz(1.5)); } }));
  A.add(K.qfn(4, ['MPU-6050', 'InvenSense']), -1, -1, 14);
  A.add(K.sot223(['662K', '3.3']).scale.setScalar(.6) && K.box(3, 1.1, 1.6, M.epoxy, .1), -6, -1, 10);
  A.add(K.smd(1.6, .8, M.ledGreen, .6), 6, -2, 8); [[5, 1], [-6, 2], [-4, 2]].forEach(([x, z]) => A.add(K.smd(1.6, .8, M.resistorBody, .45), x, z, 7));
  A.add(tag(K.maleHeader(8, { down: false }), 'header'), 0, -6.6, 9, 0);
  A.root.children.filter(o => o.userData.part === 'ic').forEach(o => o.userData.label = 'MPU-6050');
  return { ...A, labels: [K.L('MPU-6050 (gyro + accel)', -1, 6, -1), K.L('I2C pins', 0, 8, -6.6)] };
}
function bmp280() {
  const A = asm(), M = K.mats(), names = ['VCC', 'GND', 'SCL', 'SDA', 'CSB', 'SDO'];
  A.root.add(pcb({ w: 15, d: 11.5, mask: '#5b2a86', corner: .8, holes: [[-5.5, 3.5, 1.2]], silk: (c, t) => { t.font(.7, 700); names.forEach((n, i) => c.fillText(n, t.px(-6.35 + i * PITCH), t.pz(-3.2))); t.font(.8, 700); c.fillText('BMP280', t.px(2.5), t.pz(3.8)); } }));
  const can = grp(K.put(box(2.5, .95, 2, M.steel, .15), 0, .48, 0), K.put(K.cyl(.22, .22, .1, K.colorMat('#111'), 12), -.6, .98, 0)); A.add(tag(can, 'ic', 'BMP280'), 1.5, 1, 10);
  [[-3, -1], [4.5, -1], [-3, 1.4]].forEach(([x, z]) => A.add(K.smd(1.2, .6, M.resistorBody, .4), x, z, 7));
  A.add(tag(K.maleHeader(6, { down: false }), 'header'), 0, -4.6, 8, 0);
  return { ...A, labels: [K.L('BMP280 pressure sensor', 1.5, 4, -1), K.L('I2C / SPI pins', 0, 6, -4.6)] };
}
function servo() {
  const A = asm(0), blue = new THREE.MeshPhysicalMaterial({ color: '#2f6fd8', roughness: .25, transmission: .25, thickness: 4 });
  const body = grp(K.put(box(23, 22.5, 12.2, blue, 1), 0, 11.25, 0), K.put(box(32.5, 2.5, 12.2, blue, .6), 0, 16, 0), K.put(K.cyl(6, 6, 4.5, blue, 32), 5.5, 24.75, 0), K.put(K.cyl(2.6, 2.6, 2.5, blue, 24), 0, 23.75, 0));
  const lab = K.canvasTex(256, 128, (c, W, H) => { c.fillStyle = '#e8eef8'; c.fillRect(0, 0, W, H); c.fillStyle = '#1b2a44'; c.textAlign = 'center'; c.font = '800 46px Arial'; c.fillText('SG90', W / 2, 58); c.font = '600 22px Arial'; c.fillText('9g Micro Servo', W / 2, 96); });
  const sticker = new THREE.Mesh(new THREE.PlaneGeometry(18, 9), K.texMat(lab)); sticker.position.set(0, 9, 6.12); body.add(sticker);
  A.add(tag(body, 'servobody'), 0, 0, 0, 0);
  const horn = grp(K.put(K.cyl(3.2, 3.2, 1.6, K.colorMat('#f6f6f4'), 24), 0, 0, 0), K.put(box(28, 1.4, 5, K.colorMat('#f6f6f4'), .7), 0, 0, 0)); for (let i = -5; i <= 5; i++) if (i) horn.add(K.put(K.cyl(.45, .45, 1.6, K.colorMat('#cfd4da'), 10), i * 2.4, 0, 0));
  A.add(tag(horn, 'horn'), 5.5, 0, 12, 27.9);
  ['#6d3f1f', '#d32f2f', '#f39c12'].forEach((c, i) => A.root.add(tag(K.wire([[-11.5, 6, -2 + i * 2], [-20, 5, -2 + i * 2], [-32, 2, -5 + i * 2], [-44, 0, -6 + i * 2]], c, .6), 'servowire')));
  return { ...A, labels: [K.L('SG90 servo motor', 0, 30, 0), K.L('Servo horn', 5.5, 42, 0), K.L('Brown GND · Red 5V · Orange signal', -32, 8, 0)] };
}
function screenTex(lines, bg, fg, w = 512, h = 256, font = 'Courier New') { return K.canvasTex(w, h, (c, W, H) => { c.fillStyle = bg; c.fillRect(0, 0, W, H); c.fillStyle = fg; c.shadowColor = fg; c.shadowBlur = 6; c.textAlign = 'left'; lines.forEach((t, i) => { c.font = `700 ${t[1]}px ${font}`; c.fillText(t[0], 24, 30 + t[1] + i * (t[1] + 18)); }); }); }
function oled() {
  const A = asm(), M = K.mats();
  A.root.add(pcb({ w: 27.3, d: 27.8, mask: '#1d5aa8', holes: [[-11.6, -11.9, 1], [11.6, -11.9, 1], [-11.6, 11.9, 1], [11.6, 11.9, 1]], silk: (c, t) => { t.font(.9, 700); ['GND', 'VCC', 'SCL', 'SDA'].forEach((n, i) => c.fillText(n, t.px(-3.8 + i * PITCH), t.pz(-10.4))); } }));
  const panel = grp(K.put(box(26.7, 1.3, 19.3, K.colorMat('#0a0a0c', { roughness: .15, metalness: .2 }), .3), 0, .65, 0));
  const scr = new THREE.Mesh(new THREE.PlaneGeometry(21.7, 10.9), new THREE.MeshBasicMaterial({ map: screenTex([['GetYr', 64], ['Temp 27.4 C', 34], ['Wi-Fi  ok', 34]], '#000', '#7fd9ff'), toneMapped: false })); scr.rotation.x = -Math.PI / 2; scr.position.set(0, 1.32, -1.2); panel.add(scr);
  A.add(tag(panel, 'oledpanel'), 0, 1.5, 14);
  A.add(tag(box(12, .2, 3, K.colorMat('#c8862a', { roughness: .35 }), 0), 'flex'), 0, 11.7, 6, 1.68);
  A.add(tag(K.maleHeader(4, { down: false }), 'header'), 0, -12.2, 8, 0);
  return { ...A, labels: [K.L('0.96″ OLED display', 0, 6, 1.5), K.L('I2C pins: GND VCC SCL SDA', 0, 8, -12)] };
}
function lcd1602() {
  const A = asm(), M = K.mats();
  A.root.add(pcb({ w: 80, d: 36, mask: '#2a7a3a', holes: [[-37.5, -15.5, 1.5], [37.5, -15.5, 1.5], [-37.5, 15.5, 1.5], [37.5, 15.5, 1.5]], silk: (c, t) => { t.font(1, 700); c.fillText('1602A', t.px(30), t.pz(15)); } }));
  const bezel = grp(K.put(box(71.3, 7, 26, K.colorMat('#141414', { metalness: .4, roughness: .4 }), .4), 0, 3.5, 0));
  const scr = new THREE.Mesh(new THREE.PlaneGeometry(64.5, 14.5), new THREE.MeshBasicMaterial({ map: screenTex([['Hello, GetYr!', 66], ['ESP32 ready  :)', 66]], '#2f6fe0', '#eaf4ff', 1024, 230), toneMapped: false })); scr.rotation.x = -Math.PI / 2; scr.position.y = 7.02; bezel.add(scr);
  A.add(tag(bezel, 'lcdpanel'), 0, 0, 18);
  A.add(tag(K.maleHeader(16, { down: true }), 'header'), -12, -15.6, -10, 0);
  // I2C backpack under the display
  const bp = grp(pcb({ w: 42, d: 19, mask: '#141518' })); bp.add(K.put(soic8('PCF8574').scale.set(2, 1, 2) && soic8('PCF8574'), 4, 1.7, 0)); bp.add(K.put(trimpot('Contrast'), -12, 1.7, 0)); bp.add(K.put(K.maleHeader(4, { down: false }), 19, 1.7, 0).rotateY(Math.PI / 2));
  bp.rotation.x = Math.PI; A.add(tag(bp, 'i2cbackpack'), 0, 0, -16, -6);
  return { ...A, labels: [K.L('16×2 character LCD', 0, 12, 0), K.L('I2C backpack (PCF8574)', 0, -10, 0)] };
}
function buzzer() {
  const A = sensorBoard({ title: 'BUZZER', pins: ['VCC', 'I/O', 'GND'], w: 26, d: 14, comparator: false, pot: false });
  const bz = new THREE.Group(); bz.add(K.put(K.cyl(6, 6, 9, K.colorMat('#151515', { roughness: .5 }), 36), 0, 4.5, 0)); bz.add(K.put(K.cyl(1, 1, .4, K.colorMat('#050505'), 16), 0, 9.1, 0));
  const sticker = new THREE.Mesh(new THREE.CircleGeometry(5.4, 32), K.texMat(K.canvasTex(128, 128, (c, W, H) => { c.fillStyle = '#e9e9e9'; c.beginPath(); c.arc(64, 64, 64, 0, 7); c.fill(); c.fillStyle = '#c62828'; c.font = '700 30px Arial'; c.textAlign = 'center'; c.fillText('+', 34, 56); c.fillStyle = '#333'; c.font = '600 18px Arial'; c.fillText('REMOVE', 64, 70); c.fillText('SEAL', 64, 90); }))); sticker.rotation.x = -Math.PI / 2; sticker.position.y = 9.32; bz.add(sticker);
  A.add(tag(bz, 'buzzer'), -5, 0, 16);
  A.add(soic8('S8050').scale.setScalar(.7) && tag(K.box(3, 1.2, 1.6, K.mats().epoxy, .1), 'transistor'), 5, -3, 9);
  return { ...A, labels: [K.L('Active buzzer', -5, 14, 0), K.L('Transistor driver', 5, 6, -3)] };
}

/* generic fallbacks for new admin products */
function genericBoard() { return espDevkit(); }
function genericSensor() { const A = sensorBoard({ title: 'SENSOR MODULE', pins: ['VCC', 'GND', 'DO', 'AO'] }); return { ...A, labels: [K.L('Comparator chip', 4, 8, -2), K.L('Sensitivity knob', -6, 10, 1)] }; }
function genericModule() { return relay4(); }

export const TEMPLATES = {
  'esp32-devkit': { name: 'ESP32 DevKit V1', build: () => espDevkit() },
  'esp32-wrover': { name: 'ESP32 WROVER', build: () => espDevkit({ wrover: true }) },
  'esp32-s3': { name: 'ESP32-S3 DevKitC', build: espS3 },
  'esp32-c3': { name: 'ESP32-C3 SuperMini', build: espC3 },
  'esp32-cam': { name: 'ESP32-CAM', build: espCam },
  'arduino-uno': { name: 'Arduino Uno', build: arduinoUno },
  'pico': { name: 'Raspberry Pi Pico', build: pico },
  'hc-sr04': { name: 'Ultrasonic sensor', build: hcsr04 },
  'dht11': { name: 'DHT11 sensor', build: dht11 },
  'l298n': { name: 'L298N motor driver', build: l298n },
  'relay4': { name: 'Relay module', build: relay4 },
  'led-kit': { name: 'LED kit', build: ledKit },
  'jumpers': { name: 'Jumper wires', build: jumpers },
  'robot-car': { name: 'Line follower robot', build: () => robotCar() },
  'robot-obstacle': { name: 'Obstacle robot', build: () => robotCar({ obstacle: true }) },
  'smart-home': { name: 'Smart home kit', build: smartHome },
  'pir': { name: 'PIR motion sensor', build: pir },
  'ir-obstacle': { name: 'IR obstacle sensor', build: irObstacle },
  'flame': { name: 'Flame sensor', build: flame },
  'soil': { name: 'Soil moisture sensor', build: soil },
  'rain': { name: 'Rain sensor', build: rain },
  'ldr': { name: 'Light sensor (LDR)', build: ldr },
  'sound': { name: 'Sound sensor', build: sound },
  'mq2': { name: 'MQ-2 gas sensor', build: mq2 },
  'mpu6050': { name: 'MPU6050 gyro', build: mpu6050 },
  'bmp280': { name: 'BMP280 pressure', build: bmp280 },
  'servo': { name: 'SG90 servo', build: servo },
  'oled': { name: '0.96" OLED display', build: oled },
  'lcd1602': { name: '16x2 LCD display', build: lcd1602 },
  'buzzer': { name: 'Buzzer module', build: buzzer },
  'generic-board': { name: 'Generic board', build: genericBoard },
  'generic-sensor': { name: 'Generic sensor', build: genericSensor },
  'generic-module': { name: 'Generic module', build: genericModule },
};

// GPS module (NEO-6M style) for the Shorts: blue board, tan ceramic patch antenna, 4-pin header.
function gpsNeo6m() {
  const A = sensorBoard({ w: 26, d: 22, mask: '#1d5aa8', title: 'GPS NEO-6M', pins: ['VCC', 'RX', 'TX', 'GND'], pot: false, comparator: false, holes: false, down: true });
  const tan = K.colorMat('#cfa877', { roughness: .85 }), silver = K.colorMat('#d9dde0', { metalness: .5, roughness: .35 });
  A.add(put(box(15, 3.6, 15, tan, .8), 0, 0, 0), -3, 0, 18, 1.66 + 1.8);
  A.add(put(box(10, .25, 10, silver, .1), 0, 0, 0), -3, 0, 22, 1.66 + 3.7);
  A.add(put(K.cyl(1.1, 1.1, .4, silver), 0, 0, 0), -3, 0, 22, 1.66 + 3.9);
  A.add(K.qfn(4, ['u-blox', 'NEO-6M']), 7.5, -6, 12);
  return A;
}
export { espDevkit, gpsNeo6m, lcd1602, ESP_R };
