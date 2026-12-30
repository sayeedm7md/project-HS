import * as THREE from 'three';
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js';
const D = JSON.parse(document.getElementById('data').textContent), $ = i => document.getElementById(i);
// columns: t n e d qw qx qy qz speed airspeed thrust uy uz ur phase leg pitch watts wh windN windE
const C = Object.fromEntries(D.cols.map((c, i) => [c, i])), NC = D.cols.length;
for (const r of D.runs) { const b = atob(r.b64), a = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) a[i] = b.charCodeAt(i); r.x = new Float32Array(a.buffer); r.n = r.x.length / NC; r.end = r.x[(r.n - 1) * NC]; }
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

// ---------------------------------------------------------------- scene, metres. three x = east, y = up, z = south
const stage = $('stage'), scene = new THREE.Scene(); scene.background = new THREE.Color('#cfdfe9'); scene.fog = new THREE.Fog('#cfdfe9', 300, 2600);
const cam = new THREE.PerspectiveCamera(42, 2, 0.05, 6000), gl = new THREE.WebGLRenderer({antialias: true, logarithmicDepthBuffer: true}); gl.setPixelRatio(Math.min(devicePixelRatio, 2)); stage.append(gl.domElement);
const ctl = new OrbitControls(cam, gl.domElement); ctl.maxPolarAngle = Math.PI * 0.62; ctl.minDistance = 1; ctl.maxDistance = 2500; ctl.enableDamping = false;
scene.add(new THREE.HemisphereLight('#f3f8fb', '#8a9079', 2.1)); const sun = new THREE.DirectionalLight('#fff6e6', 2.4); sun.position.set(60, 120, 40); scene.add(sun);
const lam = (c, o = {}) => new THREE.MeshStandardMaterial({color: c, roughness: .75, metalness: .05, ...o});
const add = (g, m, p = scene) => { const o = new THREE.Mesh(g, m); p.add(o); return o; };
const gr = add(new THREE.PlaneGeometry(8000, 8000), lam('#b9c2a7')); gr.rotation.x = -Math.PI / 2; gr.position.y = -0.36;
const strip = add(new THREE.PlaneGeometry(6, 1010), lam('#a9b295')); strip.rotation.x = -Math.PI / 2; strip.position.set(0, -.34, -500);
const text = (s, size = 5) => { const c = document.createElement('canvas'), k = c.getContext('2d'); c.width = 512; c.height = 128; k.font = '600 64px system-ui,Arial'; k.fillStyle = '#17212b'; k.textAlign = 'center'; k.fillText(s, 256, 84); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; const o = new THREE.Sprite(new THREE.SpriteMaterial({map: t, depthTest: false})); o.scale.set(size * 4, size, 1); return o; };
for (let k = 0; k <= 10; k++) { const m = add(new THREE.BoxGeometry(22, .04, .5), lam('#7f8a70')); m.position.set(0, -.32, -100 * k); if (k % 2 == 0 && k) { const t = text(100 * k + ' m', 4); t.position.set(17, 2.5, -100 * k); scene.add(t); } }
const pad = add(new THREE.CylinderGeometry(1.6, 1.6, .06, 48), lam('#e6e2d6')); pad.position.y = -.31;
// relay point: ring at 60 m with the 3 m limit, and a thin pole to the ground
const ring = add(new THREE.TorusGeometry(3, .025, 8, 96), new THREE.MeshBasicMaterial({color: '#1c5fa8'})); ring.rotation.x = Math.PI / 2; ring.position.set(0, 60, -1000);
const pole = add(new THREE.CylinderGeometry(.03, .03, 60, 6), new THREE.MeshBasicMaterial({color: '#1c5fa8', transparent: true, opacity: .45})); pole.position.set(0, 30, -1000);
const rl = text('Relay point, 3 m limit', 2.2); rl.position.set(0, 66, -1000); scene.add(rl);

// ---------------------------------------------------------------- aircraft in body axes: x nose, y right, z belly. station s from the nose
const craft = new THREE.Group(); craft.matrixAutoUpdate = false; scene.add(craft);
const shellM = lam('#e9ecec', {side: THREE.DoubleSide}), wingM = lam('#dfe4e6', {side: THREE.DoubleSide}), dark = lam('#38434d'), orange = lam('#d9682a'), blue = lam('#2f6fae'), green = lam('#4b8a57');
let vanes = [], ailerons = [], rotors = [], outer = [], cg = .55;
function build(a) {
  craft.clear(); vanes = []; ailerons = []; rotors = []; outer = []; cg = a.xcg; const X = s => cg - s;
  const cyl = (r, s0, s1, m, y = 0, z = 0, r2 = r, open = false) => { const o = add(new THREE.CylinderGeometry(r, r2, s1 - s0, 48, 1, open), m, craft); o.rotation.z = -Math.PI / 2; o.position.set(X((s0 + s1) / 2), y, z); return o; };
  const box = (L, W, H, s, y, z, m) => { const o = add(new THREE.BoxGeometry(L, W, H), m, craft); o.position.set(X(s), y, z); return o; };
  // body of revolution, rounded nose, slim tail into the duct
  const pr = []; for (let i = 0; i <= 14; i++) { const q = i / 14; pr.push(new THREE.Vector2(a.body / 2 * Math.sqrt(1 - (1 - q) ** 2), .12 * q)); }
  pr.push(new THREE.Vector2(a.body / 2, a.xin - .11), new THREE.Vector2(.0275, a.xin + .03), new THREE.Vector2(.0275, a.xin + .05));
  const bodyM = add(new THREE.LatheGeometry(pr, 56), shellM, craft); bodyM.rotation.z = Math.PI / 2; bodyM.position.x = cg; outer.push(bodyM);
  // parts inside: battery, controller, electronics, relay
  box(a.batL, a.sec[0], a.sec[1], a.xbat, 0, 0, blue); for (const y of a.ducts) box(.075, .042, .030, a.xesc, a.ducts.length > 1 ? Math.sign(y) * .012 : 0, 0, orange); box(.062, .04, .024, .085, 0, 0, green); box(.08, .045, .032, a.xpay, 0, 0, lam('#caa433'));
  // wing: tapered, 4 degrees setting angle, separate ailerons on the outer 60 percent
  const half = a.span / 2, le = a.xqc, cr = a.cr, tp = a.taper;
  const sec = (y, f0, f1, side) => { const c = cr * (1 - (1 - tp) * y / half), out = [], N = 14; const th = f => 5 * .0985 * (.2969 * Math.sqrt(f) - .126 * f - .3516 * f * f + .2843 * f ** 3 - .1036 * f ** 4);
    for (let i = 0; i <= N; i++) { const f = f0 + (f1 - f0) * (1 - Math.cos(Math.PI * i / N)) / 2; out.push([f, -th(f)]); } for (let i = N; i >= 0; i--) { const f = f0 + (f1 - f0) * (1 - Math.cos(Math.PI * i / N)) / 2; out.push([f, th(f)]); }
    return out.map(([f, z]) => { const dx = -(f - .25) * c, dz = z * c, i = 4 * Math.PI / 180; return [dx * Math.cos(i) - dz * Math.sin(i), side * y, dz * Math.cos(i) + dx * Math.sin(i) * -1]; }); };
  const loft = (y0, y1, f0, f1, side, m, pivot = 0) => { const A = sec(y0, f0, f1, side), B = sec(y1, f0, f1, side), v = [], ix = [], n = A.length; for (const p of [...A, ...B]) v.push(p[0] - pivot, p[1], p[2]); for (let i = 0; i < n; i++) { const j = (i + 1) % n; ix.push(i, j, n + i, j, n + j, n + i); } for (let i = 1; i < n - 1; i++) ix.push(0, i, i + 1, n, n + i + 1, n + i); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setIndex(ix); g.computeVertexNormals(); return add(g, m, craft); };
  for (const s of [-1, 1]) {
    loft(.03, .4 * half, 0, 1, s, wingM).position.x = X(le); loft(.4 * half, half, 0, .745, s, wingM).position.x = X(le);
    const pv = -.5 * cr * .72, al = loft(.4 * half + .004, half - .004, .76, 1, s, lam('#b8c2c8', {side: THREE.DoubleSide}), pv); al.position.set(X(le) + pv, 0, 0); al.userData.side = s; ailerons.push(al);
  }
  // duct with 8 vanes, 4 fins, rotor
  for (const y0 of a.ducts) {
    const ri = a.D / 2, ro = a.OD / 2, s0 = a.xin, s1 = 1.0, p = [[ri, s1], [ri, s0 + .02], [ri + .3 * (ro - ri), s0 + .004], [(ri + ro) / 2, s0], [ro - .2 * (ro - ri), s0 + .006], [ro, s0 + .025], [ri + .002, s1], [ri, s1]].map(q => new THREE.Vector2(q[0], q[1]));
    const d = add(new THREE.LatheGeometry(p, 72), lam('#e3e7e8', {side: THREE.DoubleSide}), craft); d.rotation.z = Math.PI / 2; d.position.set(cg, y0, 0); outer.push(d);
    cyl(a.hub / 2, a.xin + .02, .955, dark, y0, 0, a.vs > .1 ? .03 : .012);
    const R = new THREE.Group(); R.position.set(X(a.xfan), y0, 0); craft.add(R); rotors.push(R); for (let i = 0; i < a.blades; i++) { const h = new THREE.Group(); h.rotation.x = i * 2 * Math.PI / a.blades; const b = add(new THREE.BoxGeometry(.012, .97 * ri - a.hub / 2, a.blades > 4 ? .017 : .035), dark, h); b.position.y = (.97 * ri + a.hub / 2) / 2; b.rotation.y = .6; R.add(h); }
    for (let i = 0; i < 8; i++) { const h = new THREE.Group(); h.position.set(X(.965), y0, 0); h.rotation.x = i * Math.PI / 4; craft.add(h); const v = add(new THREE.BoxGeometry(a.vc, a.vs, .003), orange, h); v.position.y = (a.vs > .1 ? .035 : .012) + a.vs / 2; vanes.push({m: v, ang: i * Math.PI / 4}); }
    for (let i = 0; i < 4; i++) { const h = new THREE.Group(); h.position.set(X(.955), y0, 0); h.rotation.x = Math.PI / 4 + i * Math.PI / 2; craft.add(h); const f = add(new THREE.BoxGeometry(.085, .09, .004), wingM, h); f.position.y = ro + .045; const leg = add(new THREE.CylinderGeometry(.004, .004, .16, 8), dark, h); leg.rotation.z = Math.PI / 2; leg.position.set(-.06, ro + .088, 0); }
    if (y0) { box(.05, Math.abs(y0), .012, .93, y0 / 2, 0, wingM); }
  }
  showShell();
}
function showShell() { const h = $('shell').checked; for (const o of outer) { o.material.transparent = h; o.material.opacity = h ? .16 : 1; o.material.depthWrite = !h; } }
$('shell').onchange = () => { showShell(); draw(); };

// ---------------------------------------------------------------- run selection, path line, wind arrow
let run, T = 0, playing = false, mode = 'chase', path, lastT = 0, spin = 0; const target = new THREE.Vector3(), W = (n, e, d) => new THREE.Vector3(e, -d, -n);
const wind = new THREE.ArrowHelper(new THREE.Vector3(1, 0, 0), new THREE.Vector3(), 1, '#1c5fa8', .22, .12); scene.add(wind);
D.runs.forEach((r, i) => $('run').add(new Option(r.name, i)));
function at(t) { const x = run.x; let i = Math.min(Math.max(Math.floor(t / run.dt), 0), run.n - 2); const a = Math.min(Math.max((t - x[i * NC]) / Math.max(x[(i + 1) * NC] - x[i * NC], 1e-6), 0), 1); const o = {}; for (const c in C) o[c] = x[i * NC + C[c]] * (1 - a) + x[(i + 1) * NC + C[c]] * a; o.phase = x[i * NC + C.phase]; o.leg = x[i * NC + C.leg];
  const q = k => new THREE.Quaternion(x[k * NC + C.qx], x[k * NC + C.qy], x[k * NC + C.qz], x[k * NC + C.qw]); o.q = q(i).slerp(q(i + 1), a); return o; }
const label = o => o.phase == 0 ? 'Vertical climb' : o.phase == 2 ? 'Hover at the relay point' : o.phase == 3 ? 'Vertical landing' : o.phase == 4 ? 'Landed' : (o.leg ? 'Return, ' : 'Outbound, ') + (o.pitch > 60 ? 'on fan thrust' : o.pitch > 15 ? 'in transition' : 'in cruise');
function choose(i) { run = D.runs[i]; build(D.craft[run.entry]); $('note').textContent = run.note; $('time').max = run.end; if (path) { scene.remove(path); path.geometry.dispose(); }
  const pts = []; for (let k = 0; k < run.n; k += 3) pts.push(W(run.x[k * NC + 1], run.x[k * NC + 2], run.x[k * NC + 3])); path = new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineBasicMaterial({color: '#c2511a'})); path.frustumCulled = false; scene.add(path);
  const ph = $('phases'); ph.replaceChildren(); let last = null; for (let k = 0; k < run.n; k++) { const p = run.x[k * NC + C.phase], l = run.x[k * NC + C.leg], id = p + '/' + (p == 1 ? l : ''); if (id != last && p < 4) { last = id; const e = document.createElement('span'); e.textContent = p == 0 ? 'Climb' : p == 1 ? (l ? 'Return' : 'Outbound') : p == 2 ? 'Hover' : 'Landing'; e.dataset.t = run.x[k * NC]; ph.append(e); } }
  const ss = [...ph.children]; ss.forEach((e, j) => { const a = +e.dataset.t, b = j + 1 < ss.length ? +ss[j + 1].dataset.t : run.end; e.style.left = 100 * a / run.end + '%'; e.style.width = 100 * (b - a) / run.end + '%'; });
  charts(); T = 0; setCam(mode); draw(); }
function setCam(m) { mode = m; document.querySelectorAll('[data-cam]').forEach(b => b.setAttribute('aria-pressed', b.dataset.cam == m)); const o = at(T), p = W(o.n, o.e, o.d); const big = D.craft[run.entry].span / 1.6;
  if (m == 'route') { ctl.target.set(0, 40, -500); cam.position.set(900, 330, -420); } else { ctl.target.copy(p); cam.position.copy(p).add(m == 'chase' ? new THREE.Vector3(1.5 * big, .7, 2.1 * big) : new THREE.Vector3(4, .3, 0)); } target.copy(p); ctl.update(); }
document.querySelectorAll('[data-cam]').forEach(b => b.onclick = () => { setCam(b.dataset.cam); draw(); });

// ---------------------------------------------------------------- charts sharing one time cursor
const CH = [['Height above the pad', 'm', k => -run.x[k * NC + 3], [60], 'working height 60'], ['Airspeed', 'm/s', k => run.x[k * NC + C.airspeed]], ['Fan thrust', 'N', k => run.x[k * NC + C.thrust]], ['Largest vane use', '%', k => 100 * Math.max(Math.abs(run.x[k * NC + C.uy]), Math.abs(run.x[k * NC + C.uz])), [70], 'steady limit 70']]; let cursors = [];
const S = (n, a, p) => { const e = document.createElementNS('http://www.w3.org/2000/svg', n); for (const k in a) e.setAttribute(k, a[k]); p && p.append(e); return e; };
function charts() { const box = $('charts'); box.replaceChildren(); cursors = []; for (const [n, u, f, ref, rn] of CH) { const fig = document.createElement('figure'), cap = document.createElement('figcaption'); cap.textContent = `${n}, ${u}`; fig.append(cap); box.append(fig); const w = 520, h = 170, l = 40, b = 22, tp = 14; let mx = ref ? ref[0] * 1.1 : 0; for (let k = 0; k < run.n; k++) mx = Math.max(mx, f(k)); const st = [5, 10, 20, 25, 50, 100].find(s => mx / s <= 4.5) || 100; const top = Math.ceil(mx / st) * st;
  const sv = S('svg', {viewBox: `0 0 ${w} ${h}`, role: 'img', 'aria-label': `${n} over the mission`}, fig), X = t => l + (w - l - 6) * t / run.end, Y = v => h - b - (h - b - tp) * v / top;
  for (let v = 0; v <= top; v += st) { S('line', {x1: l, x2: w - 6, y1: Y(v), y2: Y(v), stroke: '#d5dce1'}, sv); S('text', {x: l - 7, y: Y(v) + 4, 'text-anchor': 'end', 'font-size': 12, fill: '#4a5763'}, sv).textContent = v; }
  for (let t = 0; t <= run.end; t += 60) S('text', {x: X(t), y: h - 5, 'text-anchor': 'middle', 'font-size': 12, fill: '#4a5763'}, sv).textContent = t + (t ? '' : ' s');
  if (ref) { S('line', {x1: l, x2: w - 6, y1: Y(ref[0]), y2: Y(ref[0]), stroke: '#4a5763', 'stroke-width': 1.5, 'stroke-dasharray': '6 4'}, sv); S('text', {x: (l + w) / 2, y: Y(ref[0]) + 15, 'text-anchor': 'middle', 'font-size': 12, fill: '#4a5763'}, sv).textContent = rn; }
  let d = ''; for (let k = 0; k < run.n; k += 2) d += (k ? 'L' : 'M') + X(run.x[k * NC]).toFixed(1) + ' ' + Y(Math.max(f(k), 0)).toFixed(1); S('path', {d, fill: 'none', stroke: '#257de0', 'stroke-width': 2, 'stroke-linejoin': 'round'}, sv);
  const cu = S('line', {y1: tp, y2: h - b, stroke: '#17212b', 'stroke-width': 1.5}, sv), dot = S('circle', {r: 4.5, fill: '#257de0', stroke: '#fff', 'stroke-width': 2}, sv); cursors.push({cu, dot, X, Y, f});
  const go = e => { const r = sv.getBoundingClientRect(); T = Math.min(Math.max(((e.clientX - r.left) / r.width * w - l) / (w - l - 6), 0), 1) * run.end; draw(); }; sv.onpointerdown = e => { go(e); sv.setPointerCapture(e.pointerId); }; sv.onpointermove = e => { if (e.buttons) go(e); }; } }

// ---------------------------------------------------------------- draw one moment
const Rm = new THREE.Matrix4(), Am = new THREE.Matrix4().set(0, 1, 0, 0, 0, 0, -1, 0, -1, 0, 0, 0, 0, 0, 0, 1), Pm = new THREE.Matrix4(); const max = 25 * Math.PI / 180;
function draw() { const o = at(T), p = W(o.n, o.e, o.d); Rm.makeRotationFromQuaternion(o.q); Pm.makeTranslation(p.x, p.y, p.z); craft.matrix.copy(Pm).multiply(Am).multiply(Rm); craft.matrixWorldNeedsUpdate = true;
  for (const v of vanes) { const c = Math.cos(v.ang), s = Math.sin(v.ang); v.m.rotation.y = max * Math.min(Math.max(o.uz * c - o.uy * s + o.ur * .6, -1), 1); } for (const a of ailerons) a.rotation.y = a.userData.side * o.ur * .35;
  for (const r of rotors) r.rotation.x = spin;
  const ws = Math.hypot(o.windN, o.windE); wind.visible = ws > .3 && mode != 'route'; if (wind.visible) { wind.setDirection(W(o.windN, o.windE, 0).normalize()); wind.setLength(.25 + ws * .12, .16, .09); wind.position.copy(p).add(new THREE.Vector3(0, 1.05, 0)); }
  if (mode != 'route') { const d = p.clone().sub(target); cam.position.add(d); ctl.target.add(d); } target.copy(p);
  $('now').innerHTML = `${label(o)}<span>${ws > .3 ? 'Wind ' + ws.toFixed(1) + ' m/s, blue arrow shows where it blows' : 'Still air'}</span>`; $('time').value = T; $('clock').textContent = `${T.toFixed(0)} of ${run.end.toFixed(0)} s`;
  const v = [['Height', -o.d, 1, 'm'], ['Airspeed', o.airspeed, 1, 'm/s'], ['Nose angle', o.pitch, 0, 'deg'], ['Thrust', o.thrust, 0, 'N'], ['Electrical power', o.watts, 0, 'W'], ['Energy used', o.wh, 0, 'Wh'], ['Distance to relay', Math.hypot(1000 - o.n, o.e), 0, 'm']]; $('vals').innerHTML = v.map(q => `<div>${q[0]}<b>${q[1].toFixed(q[2]).replace(/^-0(\.0+)?$/, '0$1')} ${q[3]}</b></div>`).join('');
  const k = Math.min(Math.round(T / run.dt), run.n - 1); for (const c of cursors) { const x = c.X(T); c.cu.setAttribute('x1', x); c.cu.setAttribute('x2', x); c.dot.setAttribute('cx', x); c.dot.setAttribute('cy', c.Y(Math.max(c.f(k), 0))); }
  gl.render(scene, cam); }
function frame(ts) { if (!playing) return; const dt = Math.min((ts - lastT) / 1000, .1); lastT = ts; T += dt * +$('speed').value; spin += dt * 23; if (T >= run.end) { T = run.end; stop(); } draw(); requestAnimationFrame(frame); }
function stop() { playing = false; $('play').textContent = 'Play'; }
$('play').onclick = () => { if (playing) return stop(); if (T >= run.end) T = 0; playing = true; $('play').textContent = 'Pause'; lastT = performance.now(); requestAnimationFrame(frame); };
$('time').oninput = e => { T = +e.target.value; draw(); }; $('run').onchange = e => { stop(); choose(+e.target.value); }; ctl.addEventListener('change', () => { if (!playing) gl.render(scene, cam); });
const fit = () => { const w = stage.clientWidth, h = stage.clientHeight; gl.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); if (run) draw(); }; new ResizeObserver(fit).observe(stage);
$('table').innerHTML = '<thead><tr>' + D.table.head.map(h => `<th scope="col">${h}</th>`).join('') + '</tr></thead><tbody>' + D.table.rows.map(r => '<tr>' + r.map((c, i) => i ? `<td${String(c).endsWith('*') ? ' class="bad"' : ''}>${c}</td>` : `<th scope="row" style="text-align:left;font-weight:450">${c}</th>`).join('') + '</tr>').join('') + '</tbody>'; $('foot').textContent = D.table.foot;
if (reduce) $('speed').value = '1'; choose(0); fit(); window.__seek = (t, m) => { T = t; if (m) setCam(m); draw(); };
