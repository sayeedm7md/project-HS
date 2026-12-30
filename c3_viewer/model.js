// The aircraft as named parts; sizes that differ between C3 and C4 are in design.js. Units mm. x = -station (nose tip at 0, duct exit at -1000), y = right wing, z = belly.
// Sizes marked "prompt" come from docs/3d_builds_prompt_v1.1.md; anything else is a drawing choice.
import * as THREE from 'three';
import {mergeGeometries, toCreasedNormals} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';

import {G} from './design.js';

const D2R = Math.PI / 180, V3 = (x, y, z) => new THREE.Vector3(x, y, z);
export const VANE_ANGLES = [...Array(8)].map((_, i) => (22.5 + 45 * i) * D2R), FIN_ANGLES = [45, 135, 225, 315].map(a => a * D2R);
export const SPARZ = G.sparZ;      // the spar sits in the middle of the wing section, a little above the body centre line; at 0 it would break the lower skin near its ends
const dB = G.batt - 284, lead = y => 557.5 - .25 * chordAt(y);      // battery shift from C3; station of the wing's front edge
export const LIMIT = 25 * D2R;
// Log sign convention: +uy pushes the tail right, +uz pushes the tail toward the belly, +ur rolls right.
// A vane turned by +angle sends air toward its +normal, so the force on the aircraft is the other way: hence the minus.
export const vaneAngle = (a, uy, uz, ur) => -LIMIT * Math.min(Math.max(uz * Math.cos(a) - uy * Math.sin(a) + .6 * ur, -1), 1);

export const bodyR = s => s < 120 ? 41 * Math.sqrt(Math.max(1 - (1 - s / 120) ** 2, 0)) : s <= 760 ? 41 : s < 870 ? 41 - 13.5 * (1 - Math.cos(Math.PI * (s - 760) / 110)) / 2 : 27.5;
export const chordAt = y => G.cr * (1 - (1 - G.tp) * Math.abs(y) / 800);
export const ductOut = s => s < 884 ? 64 + 4 * Math.sqrt(Math.max(1 - ((884 - s) / 14) ** 2, 0)) : 68 - 6 * ((s - 884) / 116) ** 1.5;
export const ductIn = s => s < 890 ? 64 - 4 * Math.sqrt(Math.max(1 - ((890 - s) / 20) ** 2, 0)) : 60;
export const vaneChord = r => r < 22 ? 15 + 21 * (r - 13) / 9 : 36;

const mat = (color, o = {}) => new THREE.MeshStandardMaterial({color, roughness: .5, metalness: 0, side: THREE.DoubleSide, ...o});
export const M = {
  shell: mat('#f0ede4', {roughness: .38}), grey: mat('#8d969b', {roughness: .45}), orange: mat('#e2622a'), carbon: mat('#24282c', {roughness: .35, metalness: .2}), dark: mat('#15181b', {roughness: .7}),
  steel: mat('#9ba3a8', {roughness: .3, metalness: .85}), blue: mat('#2468b4'), green: mat('#2f8a55'), yellow: mat('#e0ae26'), copper: mat('#b56a3a', {roughness: .35, metalness: .8}), rubber: mat('#1c1c1c', {roughness: .95}),
  red: mat('#c8262b', {roughness: .2}), lampG: mat('#1f9e4b', {roughness: .2}), fan: mat('#2b3035', {roughness: .3, metalness: .1}), wire: mat('#b3201f'), wireB: mat('#1b1b1d'), line: mat('#6b7073')};

// ---------------------------------------------------------------- geometry helpers
const lathe = (pts, p0 = 0, len = 2 * Math.PI, seg = 72) => { const g = new THREE.LatheGeometry(pts.map(([s, r]) => new THREE.Vector2(Math.max(r, 1e-4), s)), Math.max(Math.round(seg * len / (2 * Math.PI)), 2), p0, len); g.rotateZ(Math.PI / 2); return g; };
const span = (a, b, n) => [...Array(n + 1)].map((_, i) => a + (b - a) * i / n);
function shell(s0, s1, r, wall, p0 = 0, len = 2 * Math.PI, n = 24) {      // a skin with real thickness: outside, inside, 2 ends, and 2 side edges if it is an arc
  const S = span(s0, s1, n), g = [lathe(S.map(s => [s, r(s)]), p0, len), lathe([...S].reverse().map(s => [s, Math.max(r(s) - wall, 0)]), p0, len), lathe([[s0, Math.max(r(s0) - wall, 0)], [s0, r(s0)]], p0, len), lathe([[s1, r(s1)], [s1, r(s1) - wall]], p0, len)];
  if (len < 6.28) for (const p of [p0, p0 + len]) { const v = [], ix = []; S.forEach((s, i) => { for (const q of [r(s), r(s) - wall]) v.push(-s, q * Math.sin(p), q * Math.cos(p)); if (i) { const k = 2 * i; ix.push(k - 2, k - 1, k, k - 1, k + 1, k); } }); const e = new THREE.BufferGeometry(); e.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); e.setIndex(ix); e.computeVertexNormals(); e.setAttribute('uv', new THREE.Float32BufferAttribute(new Array(v.length / 3 * 2).fill(0), 2)); g.push(e); }
  return mergeGeometries(g.map(clean)); }
const clean = g => { const h = g.index ? g.toNonIndexed() : g.clone(); for (const k of Object.keys(h.attributes)) if (k != 'position' && k != 'normal') h.deleteAttribute(k); return h; };
function loft(secs, crease = 40) {                                            // closed solid through rings of points, outward faces checked by signed volume
  const n = secs[0].length, v = secs.flat(2), ix = [];
  for (let k = 0; k < secs.length - 1; k++) for (let i = 0; i < n; i++) { const j = (i + 1) % n, a = k * n; ix.push(a + i, a + j, a + n + i, a + j, a + n + j, a + n + i); }
  const e = (secs.length - 1) * n; for (let i = 1; i < n - 1; i++) { ix.push(0, i + 1, i); ix.push(e, e + i, e + i + 1); }
  let vol = 0; for (let i = 0; i < ix.length; i += 3) { const [a, b, c] = [0, 1, 2].map(k => V3(...v.slice(ix[i + k] * 3, ix[i + k] * 3 + 3))); vol += a.dot(b.cross(c)); }
  if (vol < 0) for (let i = 0; i < ix.length; i += 3) [ix[i], ix[i + 1]] = [ix[i + 1], ix[i]];
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setIndex(ix); return clean(toCreasedNormals(g, crease * D2R)); }
const thick = f => 5 * (.2969 * Math.sqrt(f) - .126 * f - .3516 * f * f + .2843 * f ** 3 - .1036 * f ** 4);     // NACA 4-digit half thickness, closed trailing edge
const cosSp = (a, b, n) => span(0, 1, n).map(q => a + (b - a) * (1 - Math.cos(Math.PI * q)) / 2);
const ringOf = (up, lo) => [...up, ...lo.reverse().slice(1, -1)];
// symmetric section for vanes, fins, struts: chord along x, thickness along z, at radius y
const symSec = (y, x0, c, t, n = 12, f0 = 0, f1 = 1) => { const F = cosSp(f0, f1, n), h = f => Math.max(t * thick(f), .15); return ringOf(F.map(f => [x0 - f * c, y, h(f)]), F.map(f => [x0 - f * c, y, -h(f)])); };
const tube = (a, b, r, r2 = r, seg = 16) => { const p = V3(...a), q = V3(...b), d = q.clone().sub(p), g = new THREE.CylinderGeometry(r2, r, d.length(), seg); g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(V3(0, 1, 0), d.normalize())); g.translate(...p.add(q).multiplyScalar(.5).toArray()); return clean(g); };
const wire = (pts, r) => clean(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p => V3(...p))), 60, r, 10));
const box = (s, y, z, L, W, H, rad = 1.2) => { const g = rad ? new RoundedBoxGeometry(L, W, H, 3, rad) : new THREE.BoxGeometry(L, W, H); g.translate(-s, y, z); return clean(g); };
const at = (s, p, r) => [-s, r * Math.sin(p), r * Math.cos(p)];               // angle p from the belly toward the right wing
const screw = (s, p, r, big = 1.5) => mergeGeometries([tube(at(s, p, r - 1), at(s, p, r + .5), big, big * .85, 14)]);
const band = (s, r, w = .7) => lathe([[s - w / 2, r + .06], [s + w / 2, r + .06]]);
const patch = (s0, s1, p, half, dr, r = bodyR) => lathe(span(s0, s1, 8).map(s => [s, r(s) + dr]), p - half, 2 * half);
const spin = (g, a) => { const h = g.clone(); h.rotateX(a); return h; };       // copies a part drawn along +y to angle a (y toward z)

// wing section: MH 45 points are not in the repo, so this is a 9.85% thick section with a light reflex camber line
function wingSec(y, side, f0 = 0, f1 = 1, scale = 1, grow = 0, n = 20) { const c = chordAt(y) + grow, i = 4 * D2R, F = cosSp(f0, f1, n), cam = f => .12 * f * (1 - f) * (1 - 1.25 * f);
  const P = (f, s) => { const dx = -(f - .25) * c, dz = -(cam(f) + s * .0985 * thick(f) * scale) * c - s * .12; return [-557.5 + dx * Math.cos(i) + dz * Math.sin(i), side * y, -dx * Math.sin(i) + dz * Math.cos(i)]; };
  return ringOf(F.map(f => P(f, 1)), F.map(f => P(f, -1))); }

// ---------------------------------------------------------------- the aircraft
export function buildModel() {
  const root = new THREE.Group(), parts = {}, movers = [], vanes = [], ailerons = []; let cur;
  const part = (id, name, info, ex, cut = false) => { cur = new THREE.Group(); cur.name = name; cur.userData = {id, ...info, cut}; root.add(cur); parts[id] = cur; if (ex) movers.push({o: cur, base: V3(0, 0, 0), ex: V3(...ex)}); return cur; };
  const add = (g, m, p = cur) => { const o = new THREE.Mesh(Array.isArray(g) ? mergeGeometries(g) : g, m); o.castShadow = o.receiveShadow = true; p.add(o); return o; };
  const grille = (s0, s1, p, half) => { const g = [patch(s0, s0 + 3, p, half, .9), patch(s1 - 3, s1, p, half, .9), ...[-1, 1].map(k => patch(s0, s1, p + k * half * .91, half * .09, .9))]; for (let s = s0 + 6; s < s1 - 4; s += 4.5) g.push(patch(s, s + 1.5, p, half * .82, 1.7)); add(g, M.carbon); add([[s0 + 1.6, -1], [s0 + 1.6, 1], [s1 - 1.6, -1], [s1 - 1.6, 1]].map(([s, k]) => screw(s, p + k * half * .9, bodyR(s) + .9, 1)), M.steel); };

  part('nose', 'Nose cap', {group: 'shell', size: '82 dia x 120', src: 'design', text: 'Pulls off for the flight electronics. Smooth and closed: this aircraft carries no camera.'}, [230, 0, 0], true);
  add(shell(.2, 119.7, bodyR, 2, 0, 2 * Math.PI, 48), M.shell); add([0, 1, 2, 3, 4, 5].map(k => screw(114, k * Math.PI / 3 + .5, bodyR(114))), M.steel);

  part('fc', 'Flight controller, GNSS and radio', {mass: 150, st: 80 - (G.fwd ?? 0), size: '65 x 32 x 22', src: 'assumed', text: 'Sits in the nose, far from the motor wires, with a clear view of the sky in hover.'}, [95, 0, 0]);
  add([box(80, 0, 9.4, 65, 32, 3)], M.carbon); add(box(84, 0, 1, 46, 30, 13), M.green); add(tube([-62, 0, -5], [-62, 0, -11], 9, 9, 32), M.shell); add([-8, 0, 8].map(y => box(107, y, 2, 8, 6, 5, .6)), M.dark); add([box(92, 0, -7, 22, 20, 4, .8)], M.steel); if (G.fwd) for (const o of cur.children) o.position.x = G.fwd;

  part('front', 'Front shell', {group: 'shell', size: '82 dia, station 120 to 500', src: 'design', text: 'Round tube around the battery. The opening in the back is long enough to lift the pack out.'}, [0, 0, 0], true);
  const hh = 48 * D2R; add([shell(120, 126, bodyR, 2, 0, 2 * Math.PI, 2), shell(126, 478, bodyR, 2, Math.PI + hh, 2 * Math.PI - 2 * hh, 6), shell(478, 499.7, bodyR, 2, 0, 2 * Math.PI, 2)], M.shell); add([band(120, 41), band(499.8, 41)], M.line);
  add([0, 1, 2, 3, 4, 5].map(k => screw(492, k * Math.PI / 3 + .5, 41)), M.steel);

  part('hatch', 'Battery hatch', {group: 'shell', size: '351 long, 96 deg wide', src: 'drawn', text: 'Flush cover with 8 screws, like the access panels in the photos.'}, [0, 0, -215], true);
  add(shell(126.6, 477.4, bodyR, 2, Math.PI - hh + .012, 2 * hh - .024, 6), M.shell); add([133, 245, 358, 471].flatMap(s => [-1, 1].map(k => screw(s, Math.PI + k * (hh - .12), 41))), M.steel);

  part('batt', 'Battery, 12 cells', {mass: 1542, st: G.batt, size: '330 x 52 x 47', src: 'seller', text: `The heaviest part. ${G.fwd ? 'It sits as far forward as it can, to balance the aircraft without tail fins. Slide it 22 back to lift it through the hatch.' : 'It slides 3 forward or 20 back to set the balance.'} ${G.fwd ? '' : G.open ? 'It lifts straight out through the hatch.' : 'To take it out, slide it 20 back and lift it through the hatch.'} Size is from a similar listed pack.`}, [0, 0, -125]);
  add(box(G.batt, 0, 0, 326, 51.6, 46.6, 4), M.blue); add([box(121.5 + dB, 0, 0, 5, 48, 43, 1.5), box(446.5 + dB, 0, 0, 5, 48, 43, 1.5)], M.dark); add(box(300 + dB, 0, -23.2, 130, 34, .6, 0), M.shell);

  part('rails', 'Battery rails and strap', {size: '2 rails, 363 long', src: 'drawn', text: 'The pack slides on these and the strap holds it.'}, [0, 0, -48]);
  add([-19, 19].map(y => box(298 + dB, y, 26.4, 363, 7, 3, .8)), M.carbon); add([box(G.batt, 0, -24.6, 20, 55, 1.4, .3), box(G.batt, 27, 0, 20, 1.4, 50, .3), box(G.batt, -27, 0, 20, 1.4, 50, .3)], M.orange);

  part('spar', 'Wing spar', {size: `${2 * G.sparR} dia, ${2 * G.sparEnd} long`, src: 'design', text: 'One carbon tube through the body. Both wing halves slide onto it. A tapered strip carries on to the tips.'}, [0, 0, 0]);
  add(tube([-569, -G.sparEnd, SPARZ], [-569, G.sparEnd, SPARZ], G.sparR, G.sparR, 32), M.carbon); add([-1, 1].map(k => tube([-569, k * G.sparEnd, SPARZ], [-566, k * 788, G.open ? -.4 : -1.5], 3, 1.6)), M.carbon); add([-1, 1].map(k => box(569, k * 31, SPARZ, 22, 7, 18, 1.5)), M.steel);

  for (const side of [1, -1]) { const R = side > 0, n = R ? 'Right' : 'Left'; const p = part(R ? 'wingR' : 'wingL', `${n} wing`, {group: 'wing', size: `half of 1600 span, chord ${G.cr} to ${+(G.cr * G.tp).toFixed(1)}`, src: 'design', text: 'Pulls off for transport. The root swells gently into the round body, which adds about 11 to the chord at the join.'}, [0, side * 190, 0], true);
    const Y = [39, 44, 50, 57, 65, 74, 84]; add([loft([...Y.map(y => { const e = (1 - (y - 39) / 45) ** 2; return wingSec(y, side, 0, 1, 1 + .85 * e, 16 * e); }), wingSec(320, side)]), loft([320.3, 480, 640, 793.7].map(y => wingSec(y, side, 0, .742))), loft([[794, 1], [797, .9], [799, .62], [800, .15]].map(([y, k]) => wingSec(y, side, 0, 1, k)))], M.shell);
    const hinge = y => { const q = wingSec(y, side, .75, 1); return V3(...q[0]).add(V3(...q[q.length - 1])).multiplyScalar(.5); }, a = hinge(323), b = hinge(792), piv = new THREE.Group(); piv.position.copy(a); p.add(piv);
    const mv = g => { g.translate(-a.x, -a.y, -a.z); return g; }; add(mv(loft([323, 792].map(y => wingSec(y, side, .754, .93)))), M.grey, piv); add(mv(loft([323, 792].map(y => wingSec(y, side, .931, 1)))), M.orange, piv);
    ailerons.push({o: piv, axis: b.sub(a).multiplyScalar(side).normalize(), side});
    // servo cover, horn and pushrod under the wing (belly side)
    const c = new THREE.SphereGeometry(1, 28, 16); c.scale(24, 17, 9); c.translate(4 - G.servo, side * 450, 5.5); add(clean(c), M.shell); const h = hinge(462), hx = h.x - 6; add(tube([-10 - G.servo, side * 462, 9], [hx, side * 462, h.z + 11], .9), M.steel); add(mv(loft([symSec(0, 6, 12, 1.6, 6), symSec(9, 3, 6, 1.4, 6)].map(q => q.map(([x, r, t]) => [hx + x - 3, side * 462 + t, h.z + 3 + r])))), M.dark, piv);
    const lamp = new THREE.SphereGeometry(1, 20, 14); lamp.scale(9, 3, 3.2); lamp.translate(-lead(800) - 9, side * 796.9, -1.6); add(clean(lamp), R ? M.lampG : M.red);
    part(R ? 'antR' : 'antL', `${n} relay antenna`, {size: '2 dia, 130 long', src: 'drawn', text: 'Points along the body: upright while hovering at the relay point, and edge-on to the air in cruise. Length must be set by the radio frequency.'}, [70, side * 190, 0]);
    add([tube([-lead(250) - 4, side * 250, -3.5], [130 - lead(250), side * 250, -3.5], 1, .7), tube([-lead(250) - 4, side * 250, -3.5], [14 - lead(250), side * 250, -3.5], 3, 1.6)], M.carbon);
    part(R ? 'aservoR' : 'aservoL', `${n} aileron servo`, {mass: 20, st: G.servo, size: '23 x 24 x 10', src: 'assumed', text: `Lies flat in the wing. It is thicker than the wing here, so a small cover closes over it. Drawn ${630 - G.servo} ahead of the simulated 630 to clear the aileron hinge.`}, [0, side * 190, 60]); add(box(G.servo, side * 450, 5.4, 23, 24, 10, 1), M.dark); }

  part('rear', 'Rear shell', {group: 'shell', size: G.open ? '82 dia, station 500 to 765' : '82 dia, narrowing to 55 at station 870', src: 'design', text: G.open ? 'Holds the wing and relay, and ends in an open ring. The speed controller and motor sit behind it in the open air.' : 'Holds the wing, relay and speed controller. Cooling air enters and leaves through the grilles.'}, [-45, 0, 0], true);
  const dh = 36 * D2R; add([shell(500, 580, bodyR, 2, 0, 2 * Math.PI, 2), shell(580, 690, bodyR, 2, dh, 2 * Math.PI - 2 * dh, 2), ...G.open ? [shell(690, G.open, bodyR, 2, 0, 2 * Math.PI, 2)] : [shell(690, 751, bodyR, 2, 0, 2 * Math.PI, 2), shell(775, 815, bodyR, 2, 0, 2 * Math.PI, 14), shell(835, 888.8, bodyR, 2, 0, 2 * Math.PI, 16), ...[[751, 775, .3 * .82], [815, 835, .34 * .82]].flatMap(([a, b, h]) => [1, 3].map(k => shell(a, b, bodyR, 2, k * Math.PI / 2 + h, Math.PI - 2 * h, 10)))]], M.shell); if (G.open) add(lathe([[761, 27], [761, 39], [763, 39], [763, 27], [761, 27]]), M.carbon); else add([band(742, 41)], M.line);
  if (!G.open) for (const k of [-1, 1]) { grille(748, 778, k * Math.PI / 2, .3); grille(812, 838, k * Math.PI / 2, .34); } add([0, 1, 2, 3, 4, 5].map(k => screw(508, k * Math.PI / 3 + .5, 41)), M.steel);

  part('door', 'Relay door', {group: 'shell', size: '108 long, 72 deg wide', src: 'drawn', text: 'Opens the relay bay from the belly.'}, [-45, 0, 185], true);
  add(shell(580.3, 689.7, bodyR, 2, -dh + .007, 2 * dh - .014, 2), M.shell); add([587, 683].flatMap(s => [-1, 1].map(k => screw(s, k * (dh - .13), 41))), M.steel);

  part('relay', 'Relay radio', {mass: 100, st: 635, size: '100 x 45 x 32', src: 'assumed', text: 'The payload, and the reason the aircraft flies. It passes a radio signal on while hovering.'}, [-45, 0, 105]);
  add(box(635, 0, 1, 98, 44, 24, 2), M.yellow); add([...Array(9)].map((_, i) => box(600 + i * 8.6, 0, -13, 2, 40, 5, 0)), M.dark); add([-12, 12].map(y => tube([-585.6, y, 2], [-593, y, 2], 3.2)), M.copper);

  part('esc', 'Speed controller', {mass: 310, st: 800, size: '75 x 42 x 30', src: 'mass seller, size assumed', text: G.open ? `Drives the motor. It sits on a small tray ${G.arms ? 'between the arms' : 'in the open truss'},`+ ' so the air drawn into the fan flows over its cooling fins. It needs protection from rain and dust.' : 'Drives the motor. Placed between the 2 pairs of cooling grilles.'}, [-45, 0, -115]);
  add(box(800, 0, 3, 73, 41, 21, 2), M.orange); add([...Array(11)].map((_, i) => box(800, -18.5 + 3.7 * i, -11, 66, 1.3, 7, 0)), M.steel); if (G.open) add([box(803, 0, 14.6, 78, 36, 1.6, .4), box(767, 0, 14.6, 9, 66, 1.6, .4)], M.carbon);

  part('wires', 'Power wires', {size: '5 dia pair', src: 'drawn', text: `Run from the battery past the spar and relay to the speed controller, ${G.open ? (G.arms ? 'then beside an arm, ' : 'then ') + 'over the duct lip to a stator and the motor' : 'then to the motor'}. Drawn for the pack in its middle position: the first 40 must be flexible, with spare length for the slide. The mass table counts 120 g for all wiring.`}, [-20, 45, 0]);
  const wy = G.fwd ? 31.6 : 32; for (const [z, m] of [[12.5, M.wire], [-14.6, M.wireB]]) add(wire([[-449 - dB, 12, z * .5], [-471 - dB, 13, z * .5], [-492 - dB, 25, z], [-520 - dB, wy, z], [-640, wy, z], [-722, 31, z], [-750, 20, z * .6], [-764, 12, z * .5]], 2.4), m);
  for (const k of [-1, 0, 1]) { const q = (52 + 3.1 * k) * D2R, P = (s, r) => [-s, r * Math.cos(q), r * Math.sin(q)];      // C4: along the truss, over the duct lip and in beside a stator, because the front of the hub turns
    add(wire(G.open ? [[-836, k * 9, 3], [-846, 14 + k * 5, 12], P(860, 52), P(868, 67), P(878, 71), P(900, 70.2), P(938, 68.4), P(947, 66), P(949, 60.8)] : [[-836, k * 9, 3], [-858, k * 8, 2], [-888, k * 7, 0]], 1.7), [M.wire, M.wireB, M.blue][k + 1]); }

  if (G.arms) { part('struts', 'Bent arms, 4', {mass: G.arms, st: 800, group: 'truss', size: '8 thick, up to 20 deep, 200 long', src: 'sized in c5_study.py', text: 'Leave the body, spread outward, then run straight along the duct lip. Each is a carbon skin 1 thick around foam. They carry the duct, motor and legs. The mass includes the body ring and the controller tray.'}, [-95, 0, 0]);
    // station, inner edge, outer edge: the same table as ARM in flight_sim/c5_study.py
    const arm = new THREE.CatmullRomCurve3([[705, 38, 40.5], [735, 38, 48.5], [765, 38, 56.5], [790, 43.5, 63.2], [812, 49, 69], [840, 55.5, 69.5], [862, 60.5, 69.5], [884, 63.5, 69.3], [905, 64, 67.8]].map(q => V3(...q)), false, 'centripetal').getPoints(56);
    const cut = ({x: s, y: a, z: b}) => [...Array(28)].map((_, i) => { const q = i * Math.PI / 14, c = Math.cos(q), n = Math.sin(q), h = Math.min(4, (b - a) * .7), p = v => Math.sign(v) * Math.abs(v) ** .62; return [-s, (a + b) / 2 + p(c) * (b - a) / 2, p(n) * h]; });
    add(FIN_ANGLES.map(a => spin(loft(arm.map(cut), 50), a)), M.carbon); } else if (G.open) { part('struts', 'Tube truss, 8 tubes', {mass: 56, st: 820, group: 'truss', size: '5 outside, 3 inside, 119 long', src: 'sized in c4_study.py', text: 'Carries the duct, motor and legs in place of the closed tail. The tubes meet in V pairs so each one is only pushed or pulled. Printed sockets hold the ends. The mass includes the ring and the controller tray.'}, [-95, 0, 0]);
    const T = [], J = []; for (const f of FIN_ANGLES) for (const d of [-45, 45]) { const g = f + d * D2R, a = V3(-765, 36 * Math.cos(g), 36 * Math.sin(g)), b = V3(-871, 64.4 * Math.cos(f + d * .0012), 64.4 * Math.sin(f + d * .0012)), u = b.clone().sub(a).normalize(); T.push(tube(a.toArray(), b.toArray(), 2.5)); J.push(tube(a.toArray(), a.clone().addScaledVector(u, 12).toArray(), 3.9, 3.4), tube(b.clone().addScaledVector(u, -12).toArray(), b.toArray(), 3.4, 3.9)); }
    add(T, M.carbon); add(J, M.shell); } else {
  part('struts', 'Inlet struts, 4', {group: 'tail', size: '3 thick', src: 'thickness assumed, shape drawn', text: 'Swept back from the body to the duct lip, as in the photos. This leaves the fan mouth open. They start at station 802 instead of the planned 875, so their drag and strength still need checking.'}, [-95, 0, 0]);
  add(FIN_ANGLES.map(a => spin(loft([[30, 802, 40], [36, 813, 34], [50, 842, 28], [64.5, 868, 21]].map(([r, s, c]) => symSec(r, -s, c, 3))), a)), M.shell); }

  part('fan', 'Fan rotor, 11 blades', {group: 'motor', size: '118 dia, hub 55', src: 'diameter seller, shape drawn', text: 'Turns in the duct with 1 gap all round. Blade count and shape need the real part.'}, [-135, 0, 0]);
  const hub = lathe([[890, 20], [890, 26.8], [891, 27.5], [941.4, 27.5], [941.4, 20], [890, 20]]); add(hub, M.fan); add(G.open ? lathe([[861, 0], [862, 5], [868, 12.5], [874, 18], [881, 24], [889.9, 27.2]]) : lathe([[889.9, 0], [889.9, 20]]), G.open ? M.fan : M.steel);
  const bl = loft([[26, 47, 22], [38, 38, 21], [49, 31, 19.5], [59, 26, 17]].map(([r, tw, c]) => { const q = (90 - tw) * D2R; return symSec(r, .4 * c, c, 2.2 - .02 * r, 8).map(([x, y, z]) => [x * Math.cos(q) - z * Math.sin(q) - 930, y, x * Math.sin(q) + z * Math.cos(q)]).map(([x, y, z]) => [x, Math.sqrt(y * y - z * z), z]); }));   // bent round the duct, so the tip gap is even
  add([...Array(11)].map((_, i) => spin(bl, i * 2 * Math.PI / 11)), M.fan);
  const disc = add(lathe([[930, 28], [930, 59]]), new THREE.MeshBasicMaterial({color: '#3a4046', transparent: true, opacity: .28, side: THREE.DoubleSide, depthWrite: false})); disc.castShadow = false; disc.visible = false; disc.userData.skip = true;

  part('motor', 'Motor', {mass: 710, st: 930, size: 'to be confirmed', src: 'mass seller, sellers disagree: 550 or 710', text: 'Inside the fan hub, held by the 4 stators. The mass includes the fan.'}, [-215, 0, 0]);
  add(tube([-894, 0, 0], [-938, 0, 0], 13.5, 13.5, 40), M.carbon); add([...Array(12)].map((_, i) => spin(box(916, 15.3, 0, 34, 5, 5, 1.5), i * Math.PI / 6)), M.copper); add(tube([-890, 0, 0], [-943, 0, 0], 3, 3, 20), M.steel);

  part('stator', 'Stators and tail cone', {group: 'tail', size: '4 struts, 3 thick', src: 'assumed', text: 'Carry the motor and straighten the air ahead of the vanes.'}, [-385, 0, 0]);
  const cone = s => s < 955 ? 27.5 - 15.5 * (1 - Math.cos(Math.PI * (s - 943) / 12)) / 2 : 12; add(lathe([[942.4, 0], [942.4, 27.4], ...span(943, 955, 10).map(s => [s, cone(s)]), [986, 12], [992, 9.5], [995, 5], [996, 0]]), M.shell);
  add(FIN_ANGLES.map(a => spin(loft([symSec(14, -943, 11, 3), symSec(60.6, -943, 11, 3)]), a)), M.shell);

  part('duct', 'Duct', {mass: G.tail, st: 940, group: 'tail', size: '120 inside, 136 outside, 130 long', src: 'inside seller, outside assumed', text: 'Rounded lip at the mouth and a thin edge at the exit. The mass covers the duct, ' + (G.foot ? 'stators and vanes.' : 'struts, vanes, fins and legs.')}, [-245, 0, 0], true);
  const S1 = span(870, 1000, 60); add([lathe(S1.map(s => [s, ductOut(s)]), 0, 2 * Math.PI, 180), lathe([...S1].reverse().map(s => [s, ductIn(s)]), 0, 2 * Math.PI, 180), lathe([[1000, 62], [1000, 60]])], M.shell);

  part('vanes', 'Steering vanes, 8', {group: 'tail', size: 'chord 15 to 36, radius 13 to 58', src: 'design', text: 'Turn up to 25 deg each way in the fan jet to steer the aircraft in hover. The narrow roots stop neighbours from touching.'}, [-470, 0, 0]);
  for (const a of VANE_ANGLES) { const h = new THREE.Group(), t = new THREE.Group(); h.position.x = -965; h.rotation.x = a; h.add(t); cur.add(h); const S = (r, f0, f1) => symSec(r, .25 * vaneChord(r), vaneChord(r), 3, 12, f0, f1);
    add(loft([13, 22, 58].map(r => S(r, 0, .84))), M.grey, t); add(loft([13, 22, 58].map(r => S(r, .845, 1))), M.orange, t); add(tube([0, 11, 0], [0, 68, 0], 1.25), M.steel, t); vanes.push({o: t, a}); }

  const vs = part('vservo', 'Vane servos, 8', {mass: 120, st: 965, size: '23 x 12 x 24', src: 'assumed', text: 'One per vane, on its shaft line, outside the duct.'}, [-470, 0, 0]), cv = part('covers', 'Servo covers, 8', {group: 'tail', size: 'stand out about 32', src: 'drawn', text: 'The photos show flat covers, because that duct wall is thick enough to hide a servo. Ours is 8 thick, so the covers stand out in a teardrop shape.'}, [-470, 0, 0]);
  VANE_ANGLES.forEach(a => { const h = new THREE.Group(); h.rotation.x = a; vs.add(h); add([box(965, 80.5, 0, 23, 23, 12, 1), tube([-965, 66, 0], [-965, 70, 0], 3)], M.dark, h); movers.push({o: h, base: V3(0, 0, 0), ex: V3(0, 45 * Math.cos(a), 45 * Math.sin(a))});
    const k = new THREE.Group(); k.rotation.x = a; cv.add(k); add(loft([[62, 1], [84, .96], [92, .86], [95.5, .6], [96.5, .25]].map(([r, q]) => { const c = 66 * q; return symSec(r, -968 + .36 * c, c, 21 * q, 14); })), M.shell, k); movers.push({o: k, base: V3(0, 0, 0), ex: V3(0, 100 * Math.cos(a), 100 * Math.sin(a))}); });

  const fi = G.foot ? null : part('fins', 'Tail fins, 4', {group: 'tail', size: 'reach 158 from the centre', src: 'assumed', text: 'Keep the nose straight in cruise and carry the legs.'}, [-245, 0, 0]);
  const lg = part('legs', 'Landing legs, 4', {group: 'tail', size: 'end 60 below the duct', src: 'assumed', text: 'Slim legs on the fin tips with rubber feet. The wide braced legs in the photos were rejected because they cost too much energy.'}, [-245, 0, 0]);
  if (G.foot) Object.assign(lg.userData, {mass: G.legs, st: 1000, group: 'legs', size: `feet on a ${2 * G.foot} circle, 60 below the duct`, src: 'sized in c5_study.py', text: 'Glass fibre rods in teardrop sleeves, 10 thick at the top and 5.5 at the foot, leaning out 50 deg. They are fixed to the duct where the arms end. In a hard landing on 1 leg the foot rises about 50, which leaves about 6 under the duct.'});
  for (const a of FIN_ANGLES) { const h = new THREE.Group(), l = new THREE.Group(); h.rotation.x = l.rotation.x = a; lg.add(l); if (fi) { fi.add(h); add(loft([symSec(62.6, -895, 100, 5), symSec(154, -925, 70, 4), symSec(158, -927, 67, 2.6)]), M.shell, h); }
    if (G.foot) { const top = V3(-915, 72, 0), end = V3(-1056, G.foot, 0), u = end.clone().sub(top).normalize(), P = t => top.clone().addScaledVector(u, t), len = end.distanceTo(top);
      // teardrop sleeve: long side along the flow, so each section is cut square to the aircraft axis
      add(loft([0, .5, 1].map(q => { const p = P(4 + q * (len - 14)), d = 10 - 4.5 * q; return symSec(p.y, p.x + d * .9, d * (3 - q), d * 1.12, 14); })), M.carbon, l); add(tube(P(len - 16).toArray(), end.toArray(), 2.75), M.carbon, l);
      add(loft([[64.5, 1], [69, .95], [74, .8], [80, .62], [86, .52]].map(([r, k]) => symSec(r, -915 - (r - 72) * .839 + 26 * k, 74 * k, 22 * k, 14))), M.shell, l);
      add([tube([-1050.5, G.foot - 1, 0], [-1055, G.foot, 0], 4, 10, 28), tube([-1055, G.foot, 0], [-1060, G.foot, 0], 11, 11, 28)], M.rubber, l); } else {
    add([tube([-932, 156, 0], [-1052, 156, 0], 2.5, 2.5, 20), tube([-925, 156, 0], [-932, 156, 0], .8, 2.5, 20)], M.carbon, l); const f = new THREE.SphereGeometry(1, 24, 16); f.scale(7, 8, 8); f.translate(-1053, 156, 0); add(clean(f), M.rubber, l); }
    const y = Math.cos(a), z = Math.sin(a); if (fi) movers.push({o: h, base: V3(0, 0, 0), ex: V3(0, 70 * y, 70 * z)}); movers.push({o: l, base: V3(0, 0, 0), ex: V3(-60, 105 * y, 105 * z)}); }

  // parts that can be cut need their own materials, because the cutting plane belongs to a material
  for (const p of Object.values(parts)) if (p.userData.cut) p.traverse(o => { if (o.isMesh) o.material = o.material.clone(); });
  const setControls = (uy, uz, ur) => { for (const v of vanes) v.o.rotation.y = vaneAngle(v.a, uy, uz, ur); for (const q of ailerons) q.o.quaternion.setFromAxisAngle(q.axis, -q.side * LIMIT * Math.min(Math.max(ur, -1), 1)); };
  const explode = k => { for (const m of movers) m.o.position.copy(m.base).addScaledVector(m.ex, k); };
  return {root, parts, setControls, explode, disc, blades: parts.fan};
}
