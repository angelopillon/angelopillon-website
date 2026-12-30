/* The stage: the four bars of the mark, solid metal standing in black liquid.
   Black is the track as it arrived, gold is the track once it is finished.
   One full-screen triangle and one shader (stage.frag.glsl): every ray is solved exactly, no meshes, no library.
   It draws only while it is on screen, and it lowers its own resolution on machines that cannot keep up. */
import FRAG from "./stage.frag.glsl";

const BASE = [2.8, 1.9, 1.25, 0.75];           // half heights of the bars, one unit is ten units of the logo
const MARK_H = 5.6;                            // height of the whole mark, reflection included
const MAX_PIXELS = 2.4e6;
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
  let light = opts.intro && !reduced ? 0.0 : 1, lightTo = 1, az = opts.intro && !reduced ? -0.7 : 0, azTo = 0, glow = 0.02, glowTo = 0.02, flash = 0;
  let playing = false, dirty = true, visible = true, raf = 0, last = 0, t = 2, idleRing = 3.2, slow = 0, seen = 0, scale = 1, onFirst = opts.onFirst;

  /* ---------- size: the bars sit exactly on the box in the page, the canvas is larger than the box ---------- */
  let V = [0, 0, 7, 1.7];
  const size = () => {
    const c = canvas.getBoundingClientRect(), b = box.getBoundingClientRect();
    if (!c.width || !c.height || !b.height) return;
    const dpr = Math.min(2, window.devicePixelRatio || 1), cap = Math.sqrt(MAX_PIXELS / (c.width * c.height * dpr * dpr));
    const k = dpr * Math.min(1, cap) * scale, w = Math.max(2, Math.round(c.width * k)), h = Math.max(2, Math.round(c.height * k));
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
    const u = MARK_H / b.height;   // world units per css pixel
    V = [((c.left + c.width / 2) - (b.left + b.width / 2)) * u, ((b.top + b.height / 2) - (c.top + c.height / 2)) * u, c.height * u, 1.7];
    dirty = true;
  };

  const draw = () => {
    if (!ready || lost) return;
    gl.viewport(0, 0, canvas.width, canvas.height);
    gl.uniform2f(U.R, canvas.width, canvas.height);
    gl.uniform4f(U.V, V[0], V[1], V[2], V[3]);
    gl.uniform1f(U.T, t);
    const h = BASE.map((v, i) => v + 0.21 * en[i] * (0.4 + 0.6 * gold[i]));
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
    light = mixf(light, lightTo, 1 - Math.exp(-dt * 2.6)); glow = mixf(glow, glowTo, e); flash *= Math.exp(-dt * 3.4);
    az = mixf(az, azTo + (reduced ? 0 : 0.07 * Math.sin(t * 0.33)), 1 - Math.exp(-dt * 1.9));
    if (!playing && !reduced) { idleRing -= dt; if (idleRing < 0) { idleRing = 5.5 + Math.random() * 3; ring(Math.floor(Math.random() * 4), 0.045); } }
    draw();
  };
  const busy = () => gold.some((g, i) => Math.abs(g - goldTo[i]) > 0.002) || light < 0.985 || flash > 0.02;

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

  const begin = () => { if (!setup()) { if (opts.onLost) opts.onLost(); return; } size(); if (reduced) still(); else { draw(); run(); } };
  // the driver may compile in parallel: wait for it instead of blocking the page
  const ext = gl.getExtension("KHR_parallel_shader_compile");
  if (ext) { const wait = () => { if (gl.getProgramParameter(prog, ext.COMPLETION_STATUS_KHR)) begin(); else setTimeout(wait, 30); }; wait(); } else setTimeout(begin, 0);

  return {
    /* which bars are gold; step is the pause between one bar and the next, in seconds */
    gold(mask, step = 0) { let k = 0; mask.forEach((m, i) => { const to = m ? 1 : 0; if (to !== goldTo[i]) { goldTo[i] = to; delay[i] = step * k++; } }); glowTo = 0.004 + 0.018 * (mask.filter(Boolean).length / 4); if (reduced) still(); },
    energy(e) { for (let i = 0; i < 4; i++) enTo[i] = e[i]; },
    ring, flash(v) { flash = Math.max(flash, v); if (reduced) flash = 0; },
    light(v) { lightTo = v; if (reduced) still(); },
    aim(x) { azTo = Math.max(-0.22, Math.min(0.22, x)); },
    playing(on) { playing = on; if (!on) { enTo.fill(0); idleRing = 3; } if (!reduced) run(); },
    ok: () => ready && !lost
  };
}
