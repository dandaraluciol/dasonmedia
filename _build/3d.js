// 3D em tempo real da abertura e da seção de necessidade. Gerar com: python3 _build/build.py (usa three + esbuild)
import { WebGLRenderer, Scene, PerspectiveCamera, Group, Mesh, InstancedMesh, Matrix4, Vector3, Quaternion, Color, Shape, ExtrudeGeometry, ShapeGeometry, PlaneGeometry, SphereGeometry, CylinderGeometry, TubeGeometry, CatmullRomCurve3, MeshMatcapMaterial, MeshBasicMaterial, CanvasTexture, TextureLoader, SRGBColorSpace, NoToneMapping, MathUtils } from "three";
import { toCreasedNormals } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
const V = (x, y, z) => new Vector3(x, y, z), R = MathUtils.degToRad, clamp = MathUtils.clamp;
const B = (x, y, z) => V(x, z, -y); // eixo Z para cima -> eixo Y para cima
const damp = (a, b, k, dt) => a + (b - a) * (1 - Math.exp(-k * dt));
const Z = 1.16; // sobra da tela ao redor do objeto, para nada ser cortado ao girar
const RM = matchMedia("(prefers-reduced-motion: reduce)").matches, FINE = matchMedia("(hover:hover) and (pointer:fine)").matches;

function rr(w, h, r) { const s = new Shape(), x = w / 2, y = h / 2; s.moveTo(-x + r, -y); s.lineTo(x - r, -y); s.absarc(x - r, -y + r, r, -Math.PI / 2, 0); s.lineTo(x, y - r); s.absarc(x - r, y - r, r, 0, Math.PI / 2); s.lineTo(-x + r, y); s.absarc(-x + r, y - r, r, Math.PI / 2, Math.PI); s.lineTo(-x, -y + r); s.absarc(-x + r, -y + r, r, Math.PI, Math.PI * 1.5); return s; }
class World {
  constructor(host, tex) {
    this.host = host; this.tex = tex;
    const r = this.r = new WebGLRenderer({ antialias: true, alpha: true, powerPreference: "high-performance", failIfMajorPerformanceCaveat: !window.DASON_FORCE3D });
    const gl = r.getContext(), di = gl.getExtension("WEBGL_debug_renderer_info"), nm = di ? gl.getParameter(di.UNMASKED_RENDERER_WEBGL) : "";
    if (!window.DASON_FORCE3D && /swiftshader|llvmpipe|softpipe|basic render/i.test(nm)) { r.dispose(); throw new Error("sem placa gráfica"); }
    r.outputColorSpace = SRGBColorSpace; r.toneMapping = NoToneMapping; r.domElement.className = "gl"; r.domElement.setAttribute("aria-hidden", "true");
    this.s = new Scene(); this.cam = new PerspectiveCamera(25, 1, 1, 40); this.max = clamp(devicePixelRatio || 1, 2, 3); this.dpr = this.max;
    // metal e plástico por "matcap": reflexo de estúdio pintado uma vez, custo mínimo por quadro
    const cap = f => { const c = document.createElement("canvas"); c.width = c.height = 256; const x = c.getContext("2d"); f(x, (x0, y0, x1, y1, st) => { const g = x.createLinearGradient(x0, y0, x1, y1); st.forEach(q => g.addColorStop(q[0], q[1])); x.fillStyle = g; x.fillRect(0, 0, 256, 256); }); const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; return new MeshMatcapMaterial({ matcap: t }); };
    const metal = (hi, mid, lo) => cap((x, g) => { g(0, 0, 0, 256, [[0, hi], [.2, hi], [.42, mid], [.62, lo], [.82, mid], [1, lo]]); x.globalCompositeOperation = "lighter"; g(0, 0, 256, 0, [[0, "rgba(255,255,255,.55)"], [.16, "rgba(255,255,255,.05)"], [.8, "rgba(255,255,255,0)"], [1, "rgba(255,255,255,.4)"]]); });
    const matte = (a, b) => cap((x, g) => g(0, 0, 90, 256, [[0, a], [.5, b], [1, b]]));
    const flat = c => new MeshBasicMaterial({ color: new Color(c, c, c) });
    this.M = { alu: metal("#f6f6f8", "#8d8d93", "#3b3b40"), body: metal("#a9a9af", "#7b7b81", "#3a3a3f"), dk: matte("#2c2c30", "#0b0b0c"), key: matte("#3a3a3f", "#111113"), tp: metal("#8f8f95", "#77777d", "#55555a"), pl: matte("#4a4a50", "#232327"), ball: flat(1), line: flat(.86) };
    const sc = document.createElement("canvas"); sc.width = sc.height = 128; const sx = sc.getContext("2d"); sx.filter = "blur(11px)"; sx.fillStyle = "#000"; sx.fillRect(26, 26, 76, 76); this.sh = new MeshBasicMaterial({ map: new CanvasTexture(sc), transparent: true, depthWrite: false, opacity: .5 });
    this.pivot = new Group(); this.s.add(this.pivot); this.yaw = 0; this.pit = 0; this.ty = 0; this.tp = 0; this.slow = 0; this.cnt = 0; this.on = false; this.q = new Quaternion(); this.q2 = new Quaternion(); this.right = V(1, 0, 0); this.up = V(0, 1, 0);
  }
  view(pos, at, lens, W, H) { this.pos = pos; this.at = at; this.asp = W / H; this.cam.aspect = this.asp; this.cam.fov = MathUtils.radToDeg(2 * Math.atan(18 / lens / this.asp * Z)); this.cam.position.copy(pos); this.cam.lookAt(at); this.cam.updateProjectionMatrix(); this.cam.updateMatrixWorld(); this.right.set(1, 0, 0).applyQuaternion(this.cam.quaternion); }
  size() { const w = this.host.clientWidth; if (!w || !this.asp) return; const k = w + "|" + this.dpr + "|" + this.asp; if (k === this.key) return; this.key = k; const c = this.r.domElement, bw = Math.round(w * Z * this.dpr), bh = Math.round(bw / this.asp); this.r.setPixelRatio(1); this.r.setSize(bw, bh, false); c.style.width = bw / this.dpr + "px"; c.style.height = bh / this.dpr + "px"; c.style.left = (w - bw / this.dpr) / 2 + "px"; c.style.top = (w / this.asp - bh / this.dpr) / 2 + "px"; }
  tilt(dt, k) { this.yaw = damp(this.yaw, this.ty, k, dt); this.pit = damp(this.pit, this.tp, k, dt); this.q.setFromAxisAngle(this.right, this.pit); this.q2.setFromAxisAngle(this.up, this.yaw); this.pivot.quaternion.copy(this.q).multiply(this.q2); }
  // só reduz a definição se houver lentidão real e prolongada (abaixo de 22 quadros por segundo) e nunca abaixo da tela do aparelho
  perf(dt) { if (dt > .25) return; this.cnt++; if (this.cnt > 20) this.slow = this.slow * .95 + dt * .05; if (this.cnt > 150 && this.slow > .045) { const m = Math.max(1.5, Math.min(devicePixelRatio || 1, 2)); if (this.dpr > m) this.dpr = Math.max(m, this.dpr * .85); this.cnt = 0; this.slow = 0; } }
  shadow(p, w, h, x, y, z) { const m = new Mesh(new PlaneGeometry(w * 1.7, h * 1.7), this.sh); m.position.set(x, y, z); m.renderOrder = 1; p.add(m); }
  mesh(g, m, p, l) { const o = new Mesh(g, m); if (l) o.position.copy(l); p.add(o); return o; }
  plate(w, h, r, d, m, p, x, y, z, bev) { const g = new ExtrudeGeometry(rr(w - bev * 2, h - bev * 2, Math.max(.001, r - bev)), { depth: d - bev * 2, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 4, curveSegments: 14 }); g.translate(0, 0, -(d - bev * 2) / 2); return this.mesh(toCreasedNormals(g, .7), m, p, V(x, y, z)); }
  screen(n, w, h, r, p, x, y, z, em) { const g = new ShapeGeometry(rr(w, h, r), 14), a = g.attributes.position, u = g.attributes.uv; for (let i = 0; i < a.count; i++) u.setXY(i, a.getX(i) / w + .5, a.getY(i) / h + .5); const m = new MeshBasicMaterial({ map: this.tex[n], color: new Color(em, em, em) }); m.onBeforeCompile = q => { q.fragmentShader = q.fragmentShader.replace("#include <map_fragment>", "diffuseColor *= texture2D(map, vMapUv, -.75);"); }; return this.mesh(g, m, p, V(x, y, z)); }
  device(n, w, h, r, d, p, em, phone, x = 0, y = 0) {
    this.plate(w + .05, h + .05, r + .025, d, this.M.alu, p, x, y, 0, .013); this.plate(w + .018, h + .018, r + .009, .012, this.M.dk, p, x, y, d / 2 + .001, .003); this.screen(n, w, h, r, p, x, y, d / 2 + .0095, em);
    if (phone) this.plate(w * .27, .052, .026, .004, this.M.dk, p, x, y + h / 2 - .075, d / 2 + .012, .001);
  }
  ball(p, v, r) { return this.mesh(new SphereGeometry(r, 28, 18), this.M.ball, p, v); }
  tube(p, pts, r) { const c = new CatmullRomCurve3(pts); this.mesh(new TubeGeometry(c, 60, r, 10), this.M.line, p); return c; }
  grp(p, v, rx = 0, rz = 0) { const g = new Group(); g.rotation.order = "YXZ"; g.position.copy(v || V(0, 0, 0)); g.rotation.set(R(rx), R(rz), 0); p.add(g); return g; }
}
// ---------- abertura
const L = [["shop", .74, 1.604, .105, .845, .142, 1], ["chat", .80, 1.735, .11, .42, .415, 1], ["crm", 2.62, 1.515, .07, .486, .702, .93], ["dash", 3, 1.734, .08, .672, .585, .9]];
function hero(w) {
  w.view(B(-3, -9.4, 2.1), B(.2, .35, .26), innerWidth < 821 ? 92 : 80, 1, 1); const root = w.grp(w.pivot, 0, 0, -17), G = [], fw = [0, 0, 0, 0];
  L.forEach((a, i) => { const g = w.grp(root); w.device(a[0], a[1], a[2], a[3], i < 2 ? .075 : .055, g, a[6], i < 2, -(a[4] - .5) * a[1], -(a[5] - .5) * a[2]); w.ball(g, V(0, 0, (i < 2 ? .0375 : .0275) + .03), .036); if (i < 3) w.shadow(g, a[1], a[2], -(a[4] - .5) * a[1] + .06, -(a[5] - .5) * a[2] - .1, -.3); G.push(g); });
  const rod = w.mesh(new CylinderGeometry(.0085, .0085, 1, 12), w.M.line, root), head = w.ball(root, V(0, 0, 0), .085), pulse = w.ball(root, V(0, 0, 0), .026), a = V(0, 0, 0), z = V(0, 0, 0), d = V(0, 0, 0), t = V(0, 0, 0);
  let e = .42;
  return (dt, now, S) => {
    e = damp(e, .42 + S.p * (innerWidth < 821 ? .14 : .42), 9, dt); const sx = .34 + .4 * e, sy = .2 + .26 * e, sz = -(.55 + .95 * e);
    G.forEach((g, i) => { fw[i] = damp(fw[i], S.layer === i ? 1 : 0, 6, dt); const k = i - 1.5; g.position.set(sx * k, sy * k, sz * k + fw[i] * .13); });
    a.copy(G[0].position).add(V(-sx * .62, -sy * .62, -sz * .62 + .12)); z.copy(G[3].position); head.position.copy(a);
    d.copy(z).sub(a); rod.scale.y = d.length(); rod.position.copy(a).addScaledVector(d, .5); rod.quaternion.setFromUnitVectors(w.up, t.copy(d).normalize()); pulse.position.copy(a).addScaledVector(d, RM ? 0 : (now * .22) % 1);
    root.updateWorldMatrix(true, true); t.set(0, 0, .07).applyMatrix4(G[S.layer].matrixWorld).project(w.cam); S.hx = t.x * .5 * Z + .5; S.hy = .5 - t.y * .5 * Z;
  };
}
// ---------- necessidades
function laptop(w, p) {
  const W = 3, D = 2.02, M = w.M; w.mesh(new RoundedBoxGeometry(W, .085, D, 5, .036), M.body, p, V(0, .0425, 0)); w.mesh(new RoundedBoxGeometry(2.62, .006, .98, 2, .003), M.dk, p, V(0, .086, -.3)); w.mesh(new RoundedBoxGeometry(1.05, .004, .62, 2, .002), M.tp, p, V(0, .087, .62));
  const K = [], u = 2.54 / 14; for (let r = 0; r < 5; r++) for (let k = 0; k < (r < 4 ? 14 : 9); k++) { const sp = r === 4 && k === 4, x = r < 4 || k < 4 ? -1.27 + u * (k + .5) : sp ? 0 : 1.27 - u * (9 - k - .5); K.push([x, -(.69 - r * .187), sp ? .95 / (u * .86) : 1]); }
  const im = new InstancedMesh(new RoundedBoxGeometry(u * .86, .016, .158, 2, .007), M.key, K.length), m = new Matrix4(); K.forEach((k, i) => { m.makeScale(k[2], 1, 1).setPosition(k[0], .094, k[1]); im.setMatrixAt(i, m); }); p.add(im);
  const h = w.grp(p, B(0, .99, .075), -14), s = w.grp(h, V(0, .98, 0)); w.device("site", 2.94, 1.8375, .075, .045, s, .97);
}
const N = [
  { v: [[-2.3, -8.6, 3.2], [-.05, .05, .8], 71], t: ["site", "shop"], f(w, r) { laptop(w, w.grp(r, B(.1, .2, 0))); const p = w.grp(r, B(-1.32, -1.22, .84), -9, -13); w.device("shop", .7, 1.518, .1, .07, p, 1, 1); return [[p, .07]]; } },
  { v: [[-1.9, -9.2, 2.9], [.05, 0, .98], 78], t: ["chat", "crm", "agenda"], f(w, r) {
    const p = w.grp(r, B(-1.18, -.75, 1), 0, 8), c = w.grp(r, B(.62, .75, 1.18), 0, -6), a = w.grp(r, B(1.22, -.72, .52), 0, -14); w.device("chat", .92, 1.994, .128, .08, p, 1, 1); w.device("crm", 2.85, 1.648, .075, .05, c, .93); w.device("agenda", .98, 1.085, .07, .045, a, 1);
    const c1 = w.tube(r, [B(-.72, -.86, .86), B(-.2, -.45, .62), B(.72, -.8, .36)], .0085), c2 = w.tube(r, [B(-.72, -.86, .86), B(-.35, .2, 1.3), B(.38, .7, 1.47)], .0085); [[-.72, -.86, .86], [.72, -.82, .36], [.38, .69, 1.47]].forEach(q => w.ball(r, B(...q), .036)); return [0, c1, c2]; } },
  { v: [[-2.1, -7.9, 5.2], [0, .16, .46], 65], t: ["dash", "mod0", "mod1", "mod2", "mod3", "mod4"], f(w, r) {
    const M = w.M; w.mesh(new RoundedBoxGeometry(4.3, .07, 3.3, 4, .03), M.pl, r, V(0, -.035, 0)); w.device("dash", 2.95, 1.705, .075, .05, w.grp(r, B(0, 1.02, 1.12), -5), .97); w.mesh(new RoundedBoxGeometry(.5, .03, .36, 3, .014), M.alu, r, B(0, 1.12, .015)); w.mesh(new RoundedBoxGeometry(.26, .5, .05, 3, .02), M.alu, r, B(0, 1.14, .2));
    const C = [0]; [[-1.62, -.18], [-.86, -.92], [0, -.36], [.86, -.92], [1.62, -.18]].forEach(([x, y], k) => { w.mesh(new RoundedBoxGeometry(.66, .13, .66, 5, .05), M.body, r, B(x, y, .065)); w.screen("mod" + k, .585, .585, .05, r, x, .1315, -y, 1).rotation.x = -Math.PI / 2; const y0 = y + .33; C.push(w.tube(r, [B(x, y0, .055), B(x * .86, y0 + .17, .03), B(x * .35, .5, .03), B(x * .16, .95, .03)], .012)); w.ball(r, B(x, y0 + .015, .055), .028); }); return C; } }
];
function needs(w) {
  const built = [], pulses = []; for (let i = 0; i < 5; i++) { const b = w.ball(w.pivot, V(0, 0, 0), .024); b.visible = false; pulses.push(b); } let cur = -1, C = [];
  w.show = i => {
    const n = N[i]; w.view(B(...n.v[0]), B(...n.v[1]), n.v[2], 980, 843); const at = B(...n.v[1]); w.pivot.position.copy(at);
    if (!built[i]) { const o = w.grp(w.pivot, at.clone().negate()), r = w.grp(o, 0, 0, -6); built[i] = { o, r, c: n.f(w, r) }; }
    built.forEach((b, k) => b && (b.o.visible = k === i)); C = built[i].c.filter(c => c && c.getPoint); pulses.forEach((b, k) => { b.visible = !RM && k < C.length; built[i].r.add(b); }); cur = i; w.cnt = 0; w.slow = 0; w.yaw = RM ? 0 : -.62; w.pit = RM ? 0 : .12;
  };
  return (dt, now) => { C.forEach((c, k) => c.getPoint((now * .3 + k * .23) % 1, pulses[k].position)); };
}
// ---------- laço único: posição do cursor relativa ao objeto, amortecida pelo tempo real
function start(o) {
  const base = o.base + "t/", ld = new TextureLoader(), tex = {}, need = o.kind === "h" ? L.map(a => a[0]) : [], prom = {}, get = (w, n) => prom[n] || (prom[n] = new Promise((ok, no) => { const go = k => ld.load(base + n + ".webp", t => { t.colorSpace = SRGBColorSpace; t.anisotropy = Math.min(8, w.r.capabilities.getMaxAnisotropy()); tex[n] = t; w.r.initTexture(t); ok(); }, undefined, () => k ? setTimeout(() => go(k - 1), 700) : (prom[n] = 0, no())); go(2); }));
  const w = new World(o.host, tex), st = { p: 0, layer: 0, hx: .5, hy: .5 }; let step, vis = false, raf = 0, last = 0, mx = 0, my = 0, seen = false, tk = 0, dead = false;
  const api = { state: st, world: w, vis(v) { vis = v; go(); }, dirty() { go(); }, async show(i) { // a troca só acontece com a nova cena pronta e desenhada; se algo falhar, a imagem fixa continua visível
      const k = ++tk; try { await Promise.all(N[i].t.map(n => get(w, n))); } catch (e) { if (k === tk) off(); return; }
      if (k !== tk || dead) return; const c = w.r.domElement; if (o.host.classList.contains("gl-on")) { c.style.opacity = 0; await new Promise(f => setTimeout(f, 150)); if (k !== tk || dead) return; }
      w.show(i); paint(); c.style.opacity = 1; go(); } };
  addEventListener("pointermove", e => { const b = o.host.getBoundingClientRect(); if (e.pointerType === "touch" && (e.clientY < b.top || e.clientY > b.bottom)) return; mx = clamp((e.clientX - b.left - b.width / 2) / (innerWidth * .5), -1, 1); my = clamp((e.clientY - b.top - b.height / 2) / (innerHeight * .5), -1, 1); seen = true; if (e.pointerType === "touch") api.t = performance.now(); go(); }, { passive: true });
  document.documentElement.addEventListener("pointerleave", () => { mx = my = 0; });
  w.r.domElement.addEventListener("webglcontextlost", e => { e.preventDefault(); dead = true; off(); });
  w.r.domElement.addEventListener("webglcontextrestored", () => { dead = false; w.key = 0; if (step) { paint(); go(); } });
  function off() { o.host.classList.remove("gl-on"); }
  function paint() { w.size(); if (!w.key) return; w.tilt(.016, 7.5); step(.016, performance.now() / 1000, st); w.r.render(w.s, w.cam); if (o.after) o.after(st); o.host.classList.add("gl-on"); }
  function frame(now) {
    raf = 0; if (!vis || dead || !w.asp || document.hidden) { last = 0; return; } const dt = last ? Math.min((now - last) / 1000, .1) : .016; if (last) w.perf((now - last) / 1000); last = now; now /= 1000;
    let x = mx, y = my; if (!FINE && !(api.t && performance.now() - api.t < 1200)) { const b = o.host.getBoundingClientRect(); x = Math.sin(now * .55) * .75; y = clamp((b.top + b.height / 2 - innerHeight / 2) / innerHeight, -1, 1) * -.9 + Math.sin(now * .8) * .3; }
    if (RM) x = y = 0; else if (FINE) { x += Math.sin(now * .5) * .035; y += Math.sin(now * .72) * .05; }
    w.ty = x * R(o.kind === "h" ? (x < 0 ? 13 : 17) : 17); w.tp = y * R(o.kind === "h" ? (y < 0 ? 11 : 6.5) : 11); w.size(); w.tilt(dt, 11); step(dt, now, st); w.r.render(w.s, w.cam); if (o.after) o.after(st); if (!o.host.classList.contains("gl-on")) o.host.classList.add("gl-on"); if (!RM) go();
  }
  function go() { if (!raf && vis && step && !dead) raf = requestAnimationFrame(frame); }
  document.addEventListener("visibilitychange", go); if (window.ResizeObserver) new ResizeObserver(() => { w.key = 0; if (step && !dead && o.host.classList.contains("gl-on")) paint(); go(); }).observe(o.host);
  o.host.appendChild(w.r.domElement);
  if (o.kind === "h") Promise.all(need.map(n => get(w, n))).then(() => { step = hero(w); vis = o.vis(); paint(); go(); }).catch(() => { });
  else { step = needs(w); api.show(o.first).catch(() => { }); }
  return api;
}
window.DASON3D = { start };
