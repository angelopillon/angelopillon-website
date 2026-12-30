/* The stage: the four bars of the mark, solid metal standing in black liquid.
   Black is the track as it arrived, gold is the track once it is finished.
   One full-screen triangle and one shader (stage.frag.glsl): every ray is solved exactly, no meshes, no library.
   It draws only while it is on screen, and it lowers its own resolution on machines that cannot keep up. */
import FRAG from "./stage.frag.glsl";

const BASE = [2.8, 1.9, 1.25, 0.75];           // half heights of the bars, one unit is ten units of the logo
const MARK_H = 5.6;                            // height of the whole mark, reflection included
const MAX_PIXELS = 3.3e6;
const mixf = (a, b, k) => a + (b - a) * k;

/* no graphics card behind it: the processor would draw every pixel and the whole page would stutter */
export function drawnByHand(gl) {
  const x = gl.getExtension("WEBGL_debug_renderer_info"), n = String(gl.getParameter(x ? x.UNMASKED_RENDERER_WEBGL : gl.RENDERER) || "");
  return /swiftshader|llvmpipe|softpipe|software|basic render/i.test(n);
}

export function createStage(canvas, box, opts = {}) {
  const reduced = !!opts.reduced;
  // a computer that would draw this without a graphics card keeps the still picture instead (see flat.js)
  const gl = canvas.getContext("webgl", { antialias: false, alpha: false, powerPreference: "high-performance", preserveDrawingBuffer: false, failIfMajorPerformanceCaveat: location.hash !== "#debug" });
  if (!gl || (location.hash !== "#debug" && drawnByHand(gl))) return null;
  const hp = gl.getShaderPrecisionFormat(gl.FRAGMENT_SHADER, gl.HIGH_FLOAT);
  if (!hp || hp.precision < 23) return null;

  const sh = (type, src) => { const o = gl.createShader(type); gl.shaderSource(o, src); gl.compileShader(o); return o; };
  const prog = gl.createProgram();
  const vs = sh(gl.VERTEX_SHADER, "attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}"), fs = sh(gl.FRAGMENT_SHADER, FRAG);
  gl.attachShader(prog, vs); gl.attachShader(prog, fs); gl.linkProgram(prog);

  let U = null, ready = false, lost = false;
  const setup = () => {
    if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) { if (window.console) console.warn(gl.getShaderInfoLog(fs)); return false; }
    gl.useProgram(prog);
    const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    const a = gl.getAttribLocation(prog, "a"); gl.enableVertexAttribArray(a); gl.vertexAttribPointer(a, 2, gl.FLOAT, false, 0, 0);
    U = {}; ["R", "V", "T", "H", "G", "E", "L", "W"].forEach((n) => { U[n] = gl.getUniformLocation(prog, n); });
    ready = true; return true;
  };

  /* ---------- state ---------- */
  const gold = [1, 1, 1, 1], goldTo = [1, 1, 1, 1], goldV = [0, 0, 0, 0], delay = [0, 0, 0, 0];
  const en = [0, 0, 0, 0], enTo = [0, 0, 0, 0];
  const rings = []; for (let i = 0; i < 6; i++) rings.push({ x: 0, t: 99, a: 0 });
  const W = new Float32Array(24);
  let light = 1, lightTo = 1, az = 0, azTo = 0, glow = 0.02, glowTo = 0.02, flash = 0;
  let playing = false, dirty = true, visible = true, raf = 0, last = 0, t = 2, idleRing = 3.2, slow = 0, seen = 0, scale = 1, onFirst = opts.onFirst;

  /* ---------- the entrance, one shot: close on the metal while the light finds it and the gold climbs, back until the whole mark is there with the name, then to its seat in the page ---------- */
  const rise = [1, 1, 1, 1], POUR = [0.7, 0.94, 1.78, 1.94], UP = [-9, -9, 1.5, 1.68], BACK = [1.22, 1.9], NAME = 2.65, LEAVE = 4.05, MOVE = 1.45;
  let ent = null;
  const at = (a, len, x) => Math.max(0, Math.min(1, (x - a) / len)), soft = (x) => x * x * (3 - 2 * x), quint = (x) => (x < 0.5 ? 16 * x ** 5 : 1 - (-2 * x + 2) ** 5 / 2), cubic = (x) => (x < 0.5 ? 4 * x ** 3 : 1 - (-2 * x + 2) ** 3 / 2);
  const cue = (n) => { if (!ent.said[n]) { ent.said[n] = 1; ent.cue(n); } };
  const entrance = (dt) => {
    const e = ent, q = (e.t += dt * e.rate); let g = 0; if (q > LEAVE && e.rate > 2) e.rate = 1.7;
    for (let i = 0; i < 4; i++) {
      const x = q - UP[i]; rise[i] = x <= 0 ? 0 : 1 - Math.exp(-4.4 * x) * (Math.cos(3.4 * x) + 1.29 * Math.sin(3.4 * x));
      gold[i] = goldTo[i] = soft(at(POUR[i], 1.5, q)); goldV[i] = 0; g += gold[i] / 4;
      if (q > Math.max(POUR[i], UP[i]) && !e.said["r" + i]) { e.said["r" + i] = 1; ring(i, i < 2 ? 0.05 : 0.15); }
    }
    light = soft(at(0.05, 1.0, q)) * mixf(2.3, 1, g); az = -1.9 * (1 - soft(at(0, 3.1, q)));
    if (q > NAME) cue("name");
    if (q > LEAVE) cue("leave");
    if (q > LEAVE + 0.72) cue("page");
    e.z = cubic(at(BACK[0], BACK[1], q)); e.k = quint(at(LEAVE, MOVE, q)); place();
    if (q > LEAVE + MOVE) { ent = null; rise.fill(1); gold.fill(1); goldTo.fill(1); light = 1; size(); e.cue("end"); }
  };

  /* ---------- size: the bars sit exactly on the box in the page, the canvas is larger than the box ---------- */
  let V = [0, 0, 7, 1.7];
  const place = () => {
    const c = canvas.getBoundingClientRect(), a = box.getBoundingClientRect(); if (!c.height || !a.height) return;
    let x = a.left + a.width / 2, y = a.top + a.height / 2, h = a.height;
    if (ent) { const q = ent.seat.getBoundingClientRect(), k = ent.k; x = mixf(q.left + q.width / 2, x, k); y = mixf(q.top + q.height / 2, y, k); h = Math.exp(mixf(Math.log(q.height), Math.log(h), k)); }
    const u = MARK_H / h;   // world units per css pixel
    V = [((c.left + c.width / 2) - x) * u, (y - (c.top + c.height / 2)) * u, c.height * u, 1.7];
    if (ent && ent.z < 1) {   // close on the first bars, then straight back: one point of the picture never moves
      const A = c.width > c.height ? [-1.02, 0.5, 2.25 + 0.12 * ent.t] : [-1.5, 0.75, 3.1 + 0.14 * ent.t], v = Math.exp(mixf(Math.log(A[2]), Math.log(V[2]), ent.z)), w = (v - V[2]) / (A[2] - V[2]);
      V = [V[0] + (A[0] - V[0]) * w, V[1] + (A[1] - V[1]) * w, v, 1.7];
    }
  };
  const size = () => {
    const c = canvas.getBoundingClientRect(), b = box.getBoundingClientRect();
    if (!c.width || !c.height || !b.height) return;
    const dpr = Math.min(2, window.devicePixelRatio || 1), cap = Math.sqrt(MAX_PIXELS / (c.width * c.height * dpr * dpr));
    const k = dpr * Math.min(1, cap) * scale, w = Math.max(2, Math.round(c.width * k)), h = Math.max(2, Math.round(c.height * k));
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
    place(); dirty = true;
  };

  const draw = () => {
    if (!ready || lost) return;
    gl.viewport(0, 0, canvas.width, canvas.height);
    gl.uniform2f(U.R, canvas.width, canvas.height);
    gl.uniform4f(U.V, V[0], V[1], V[2], V[3]);
    gl.uniform1f(U.T, t);
    const h = BASE.map((v, i) => v * rise[i] + 0.21 * en[i] * (0.4 + 0.6 * gold[i]));
    gl.uniform4f(U.H, h[0], h[1], h[2], h[3]);
    gl.uniform4f(U.G, gold[0], gold[1], gold[2], gold[3]);
    gl.uniform4f(U.E, en[0], en[1], en[2], en[3]);
    gl.uniform3f(U.L, light * (1 + 0.10 * en[0] + 0.35 * flash), az, glow * (1 + 1.6 * en[0]) + 0.05 * flash);
    rings.forEach((r, i) => { W[i * 4] = r.x; W[i * 4 + 1] = r.t; W[i * 4 + 2] = r.t < 4 ? r.a : 0; W[i * 4 + 3] = 0; });
    gl.uniform4fv(U.W, W);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    if (onFirst) { const f = onFirst; onFirst = null; requestAnimationFrame(f); }
  };

  const ring = (i, a) => {
    if (reduced) return;
    let r = rings[0]; rings.forEach((q) => { if (q.t > r.t) r = q; });
    r.x = i * 1.2 - 1.8; r.t = 0; r.a = a;
  };

  const tick = (now) => {
    raf = requestAnimationFrame(tick);
    const dt = Math.min(0.05, (now - last) / 1000 || 0.016);
    if (!playing && !busy() && now - last < 30) return;   // at rest, half the frames are enough
    const raw = now - last; last = now;
    // machines that cannot keep up get fewer pixels, and if that is not enough the still picture. 30 frames a second is fine: phones do that to save battery
    if (raw < 500) { seen++; if (raw > (playing || busy() ? 40 : 60)) slow++; if (seen > 45) { if (slow > 22) { if (scale > 0.5) { scale *= 0.8; size(); } else if (raw > 60) { lost = true; halt(); if (opts.onLost) opts.onLost(); return; } } seen = slow = 0; } }
    t += dt;
    for (let i = 0; i < 4; i++) {
      if (delay[i] > 0) { delay[i] -= dt; continue; }
      // a heavy liquid: quick to start, soft to settle
      const d = goldTo[i] - gold[i];
      if (Math.abs(d) > 0.0005 || Math.abs(goldV[i]) > 0.001) {
        goldV[i] += (d * 46 - goldV[i] * 11.5) * dt; gold[i] = Math.max(0, Math.min(1, gold[i] + goldV[i] * dt));
      } else { gold[i] = goldTo[i]; goldV[i] = 0; }
    }
    for (let i = 0; i < 4; i++) en[i] += (enTo[i] - en[i]) * (1 - Math.exp(-dt * (enTo[i] > en[i] ? 34 : 9)));
    rings.forEach((r) => { r.t += dt; });
    const e = 1 - Math.exp(-dt * 3.2);
    if (ent) { entrance(dt); glow = mixf(glow, glowTo, e); draw(); return; }
    light = mixf(light, lightTo, 1 - Math.exp(-dt * 2.6)); glow = mixf(glow, glowTo, e); flash *= Math.exp(-dt * 3.4);
    az = mixf(az, azTo + (reduced ? 0 : 0.07 * Math.sin(t * 0.33)), 1 - Math.exp(-dt * 1.9));
    if (!playing && !reduced) { idleRing -= dt; if (idleRing < 0) { idleRing = 5.5 + Math.random() * 3; ring(Math.floor(Math.random() * 4), 0.045); } }
    draw();
  };
  const busy = () => !!ent || gold.some((g, i) => Math.abs(g - goldTo[i]) > 0.002) || light < 0.985 || flash > 0.02;

  const run = () => { if (raf || !ready || !visible || document.hidden) return; last = performance.now(); raf = requestAnimationFrame(tick); };
  const halt = () => { cancelAnimationFrame(raf); raf = 0; };

  /* reduced motion: a still picture, redrawn only when something changes */
  const still = () => { for (let i = 0; i < 4; i++) { gold[i] = goldTo[i]; en[i] = 0; } light = lightTo; glow = glowTo; az = 0; draw(); };

  const io = new IntersectionObserver((es) => { visible = es.some((x) => x.isIntersecting); if (visible) { size(); reduced ? still() : run(); } else halt(); }, { rootMargin: "60px" });
  io.observe(canvas);
  document.addEventListener("visibilitychange", () => { if (document.hidden) halt(); else if (!reduced) run(); });
  const ro = new ResizeObserver(() => { size(); if (reduced || !raf) draw(); });
  ro.observe(canvas); ro.observe(box);
  canvas.addEventListener("webglcontextlost", (e) => { e.preventDefault(); lost = true; halt(); if (opts.onLost) opts.onLost(); });

  const begin = () => { if (!setup()) { if (opts.onLost) opts.onLost(); return; } size(); if (opts.onReady) opts.onReady(); if (reduced) still(); else { draw(); run(); } };
  // the driver may compile in parallel: wait for it instead of blocking the page
  const ext = gl.getExtension("KHR_parallel_shader_compile");
  if (ext) { const wait = () => { if (gl.getProgramParameter(prog, ext.COMPLETION_STATUS_KHR)) begin(); else setTimeout(wait, 30); }; setTimeout(wait, 0); } else setTimeout(begin, 0);   // never at once: the caller does not have its stage yet

  return {
    /* which bars are gold; step is the pause between one bar and the next, in seconds */
    gold(mask, step = 0) { let k = 0; mask.forEach((m, i) => { const to = m ? 1 : 0; if (to !== goldTo[i]) { goldTo[i] = to; delay[i] = step * k++; } }); glowTo = 0.004 + 0.018 * (mask.filter(Boolean).length / 4); if (reduced) still(); },
    energy(e) { for (let i = 0; i < 4; i++) enTo[i] = e[i]; },
    ring, flash(v) { flash = Math.max(flash, v); if (reduced) flash = 0; },
    light(v) { lightTo = v; if (reduced) still(); },
    aim(x) { azTo = Math.max(-0.22, Math.min(0.22, x)); },
    playing(on) { playing = on; if (!on) { enTo.fill(0); idleRing = 3; } if (!reduced) run(); },
    enter(seat, say) { ent = { t: 0, rate: 1, z: 0, k: 0, seat, cue: say, said: {} }; gold.fill(0); goldTo.fill(0); goldV.fill(0); delay.fill(0); light = 0; lightTo = 1; az = -1.9; azTo = 0; glow = 0; glowTo = 0.022; size(); run(); },
    /* the visitor is in a hurry: go to the end of the entrance */
    hurry() { if (ent) { ent.rate = ent.t < LEAVE ? 5 : 1.7; ent.said.name = 1; } },
    ok: () => ready && !lost
  };
}
