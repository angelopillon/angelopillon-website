/* angelopillon.com, the client globe (December 2026). Plain WebGL, no library.
   A black glass planet, its land in fine dots, and a gold line from Milan to every country that has sent a track.
   It goes through the countries one by one: the line is drawn, the name lights up in the list. Touch a name and the globe turns there;
   drag to turn it by hand. It never takes the page scroll, and it stops when it is off screen. */
import DATA from "./globe-cities.json";
import { drawnByHand } from "./home/stage.js";

const VQ = "attribute vec2 p;varying vec2 q;uniform float M;void main(){q=p*M;gl_Position=vec4(p,0.,1.);}";
/* the planet: black glass with a gold edge, lit from the upper left, and the thin glow around it */
const FQ = `precision highp float;varying vec2 q;
void main(){
  float r2=dot(q,q),r=sqrt(r2);vec3 L=normalize(vec3(-.62,.66,.42)),gold=vec3(.92,.79,.57);
  float d=max(r-.998,0.),s=smoothstep(-.7,.95,dot(q/max(r,1e-3),normalize(L.xy)));
  float g=(exp(-d*22.)*.42+exp(-d*7.)*.16)*(.10+.90*s)*smoothstep(.42,.12,d);
  vec3 n=vec3(q,sqrt(max(1.-r2,0.)));float f=1.-n.z,k=max(dot(n,L),0.);
  vec3 c=vec3(.020,.018,.015)+vec3(.050,.042,.030)*k*k;
  c+=gold*(pow(f,3.2)*(.10+.95*smoothstep(-.25,.9,dot(n,L)))+pow(f,14.)*.5*smoothstep(-.6,.6,dot(n,L)));
  float a=smoothstep(1.,.993,r);gl_FragColor=vec4(gold*g*(1.-a)+c*a,a+g*.6*(1.-a));
}`;
const ROT = "uniform mat3 R;uniform float M,S;";
const VL = `attribute vec3 p;varying float l;varying float f;${ROT}
void main(){vec3 w=R*p;f=w.z;l=clamp(dot(w,normalize(vec3(-.62,.66,.42)))*.5+.5,0.,1.);gl_Position=vec4(w.xy/M,0.,1.);gl_PointSize=S*(.35+.65*smoothstep(0.,.6,w.z));}`;
const FL = `precision mediump float;varying float l;varying float f;
void main(){float d=length(gl_PointCoord-.5);float a=smoothstep(.5,.22,d)*smoothstep(.0,.16,f);gl_FragColor=vec4(mix(vec3(.24,.205,.155),vec3(.93,.85,.70),l*l)*a,a);}`;
/* lines: thin ribbons, always the same width on screen */
const VA = `attribute vec3 p;attribute vec3 n;attribute vec3 k;varying float t;varying float i;varying vec3 w;varying float e;${ROT}uniform float W,A;
void main(){w=R*p;vec3 v=R*n;vec2 d=normalize(v.xy-w.xy+1e-6);float on=step(abs(k.y-A),.5);t=k.x;i=k.y;e=k.z;
  gl_Position=vec4((w.xy+vec2(-d.y,d.x)*k.z*W*(1.+on*1.1))/M,0.,1.);}`;
const FA = `precision highp float;varying float t;varying float i;varying vec3 w;varying float e;uniform float A,D,O,P,Q;
void main(){
  float hid=(w.z<0.&&dot(w.xy,w.xy)<1.)?0.:1.;if(hid<.5)discard;
  float soft=1.-smoothstep(.45,1.,abs(e));float a=.20*smoothstep(-.35,.5,w.z);vec3 c=vec3(.84,.72,.51);
  if(abs(i-P)<.5)a+=.75*Q;
  if(abs(i-A)<.5){float on=step(t,D)*O;float g=exp(-max(D-t,0.)*9.)*step(t,D)*step(D,1.02);a+=on*.8+g*.6;c=mix(vec3(.98,.86,.62),vec3(1.,.95,.80),g);}
  a*=soft*(1.-smoothstep(1.19,1.29,length(w.xy)));gl_FragColor=vec4(c*a,a*.5);
}`;
const VC = `attribute vec3 p;attribute vec2 k;varying float f;varying float o;varying float h;${ROT}uniform float A,D;
void main(){vec3 w=R*p;f=w.z;h=k.y;o=step(abs(k.x-A),.5)*smoothstep(.9,1.,D);gl_Position=vec4(w.xy/M,0.,1.);gl_PointSize=S*(k.y>.5?11.:4.6+o*9.);}`;
const FC = `precision mediump float;varying float f;varying float o;varying float h;uniform float T;
void main(){float d=length(gl_PointCoord-.5)*2.;float core=smoothstep(h>.5?.34:mix(.95,.36,o),h>.5?.22:mix(.55,.24,o),d);
  float ring=(h+o)*smoothstep(.12,.0,abs(d-(.62+.26*fract(T*.6))))*(1.-fract(T*.6));float a=(core+ring*.8)*smoothstep(-.02,.2,f);
  gl_FragColor=vec4(mix(vec3(1.,.90,.70),vec3(1.,.96,.86),o)*a,a);}`;

const rad = Math.PI / 180;
const unit = (la, lo) => { la *= rad; lo *= rad; return [Math.cos(la) * Math.sin(lo), Math.sin(la), Math.cos(la) * Math.cos(lo)]; };
const slerp = (a, b, t) => { const w = Math.acos(Math.max(-1, Math.min(1, a[0] * b[0] + a[1] * b[1] + a[2] * b[2]))); if (w < 1e-4) return a; const s = Math.sin(w), x = Math.sin((1 - t) * w) / s, y = Math.sin(t * w) / s; return [a[0] * x + b[0] * y, a[1] * x + b[1] * y, a[2] * x + b[2] * y]; };

function start(host, land) {
  const canvas = host.querySelector("canvas"), tag = host.querySelector("[data-tag]");
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const gl = canvas.getContext("webgl", { alpha: true, antialias: true, premultipliedAlpha: true, powerPreference: "low-power", failIfMajorPerformanceCaveat: location.hash !== "#debug" });
  if (!gl || (location.hash !== "#debug" && drawnByHand(gl))) return false;
  const prog = (v, f) => {
    const p = gl.createProgram(); [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]].forEach(([k, s]) => { const o = gl.createShader(k); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(o)); gl.attachShader(p, o); });
    gl.linkProgram(p); const u = {}, a = {}; let i, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); for (i = 0; i < n; i++) { const x = gl.getActiveUniform(p, i).name; u[x] = gl.getUniformLocation(p, x); }
    n = gl.getProgramParameter(p, gl.ACTIVE_ATTRIBUTES); for (i = 0; i < n; i++) { const x = gl.getActiveAttrib(p, i).name; a[x] = gl.getAttribLocation(p, x); } return { p, u, a };
  };
  const buf = (arr) => { const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(arr), gl.STATIC_DRAW); return b; };
  const use = (P, list) => { gl.useProgram(P.p); for (let i = 0; i < 4; i++) gl.disableVertexAttribArray(i); list.forEach(([n, b, size, stride, off]) => { gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.enableVertexAttribArray(P.a[n]); gl.vertexAttribPointer(P.a[n], size, gl.FLOAT, false, (stride || 0) * 4, (off || 0) * 4); }); };
  const Q = prog(VQ, FQ), L = prog(VL, FL), A = prog(VA, FA), C = prog(VC, FC);
  const quad = buf([-1, -1, 3, -1, -1, 3]), landB = buf(land), nLand = land.length / 3;

  /* a line for each country: rises with the distance, two edges per point */
  const home = unit(DATA.home[0], DATA.home[1]), cities = DATA.cities, SEG = 54, ribbons = [];
  cities.forEach((c, i) => {
    const v = unit(c[1], c[2]), ang = Math.acos(Math.max(-1, Math.min(1, home[0] * v[0] + home[1] * v[1] + home[2] * v[2]))), lift = .02 + .30 * ang / Math.PI;
    const at = (t) => { const p = slerp(home, v, t), h = 1.004 + lift * Math.sin(Math.PI * t); return [p[0] * h, p[1] * h, p[2] * h]; };
    for (let s = 0; s < SEG; s++) {
      const t0 = s / SEG, t1 = (s + 1) / SEG, p0 = at(t0), p1 = at(t1), p2 = at(t1 + 1 / SEG);
      const V = (p, n, t, e) => ribbons.push(p[0], p[1], p[2], n[0], n[1], n[2], t, i, e);
      V(p0, p1, t0, -1); V(p0, p1, t0, 1); V(p1, p2, t1, -1); V(p1, p2, t1, -1); V(p0, p1, t0, 1); V(p1, p2, t1, 1);
    }
  });
  const arcB = buf(ribbons), nArc = ribbons.length / 9;
  const dots = [home[0], home[1], home[2], -1, 1]; cities.forEach((c, i) => { const v = unit(c[1], c[2]); dots.push(v[0], v[1], v[2], i, 0); });
  const dotB = buf(dots), nDot = dots.length / 5;

  /* where the globe looks: always between Milan and the country, closer to the country */
  const M = 1.3; let W = 0, dpr = 1;
  const look = (i) => { const c = cities[i], v = unit(c[1], c[2]), m = slerp(home, v, .6); return { y: -Math.atan2(m[0], m[2]), x: Math.max(-.5, Math.min(.72, Math.asin(m[1]) * .86)) }; };
  let ry = -DATA.home[1] * rad + .5, rx = .52, vy = 0, vx = 0, goal = null, active = -1, prev = -1, tDraw = 0, tPrev = 9, next = .6, hold = 0, drag = null, T = 0;
  const R = new Float32Array(9), mat = () => { const a = Math.cos(ry), b = Math.sin(ry), c = Math.cos(rx), d = Math.sin(rx); R.set([a, b * d, -b * c, 0, c, d, b, -a * d, a * c]); };
  const turn = (p) => [R[0] * p[0] + R[3] * p[1] + R[6] * p[2], R[1] * p[0] + R[4] * p[1] + R[7] * p[2], R[2] * p[0] + R[5] * p[1] + R[8] * p[2]];

  /* the names in the list next to it */
  const names = new Map(); document.querySelectorAll("[data-cc]").forEach((li) => names.set(li.dataset.cc, li));
  const order = cities.map((_, i) => (i * 23 + 11) % cities.length); let step = 0;
  const show = (i) => {
    if (i === active) return; const old = active >= 0 && names.get(cities[active][0]); if (old) old.classList.remove("is-on");
    prev = active; tPrev = 0; active = i; tDraw = 0; const g = look(i); goal = g; while (goal.y - ry > Math.PI) goal.y -= 2 * Math.PI; while (goal.y - ry < -Math.PI) goal.y += 2 * Math.PI;
    const li = names.get(cities[i][0]); if (li) { li.classList.add("is-on"); if (tag) tag.textContent = li.textContent; }
    if (reduced) { ry = goal.y; rx = goal.x; tDraw = 9; tPrev = 9; draw(); }
  };
  names.forEach((li, cc) => {
    const i = cities.findIndex((c) => c[0] === cc); if (i < 0) return;
    li.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse") { show(i); hold = 5; } });
    li.addEventListener("click", () => { show(i); hold = 7; const b = host.getBoundingClientRect(); if (b.bottom < 90 || b.top > innerHeight - 90) host.scrollIntoView({ behavior: reduced ? "auto" : "smooth", block: "center" }); });
  });

  function draw() {
    mat(); gl.viewport(0, 0, W, W); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
    use(Q, [["p", quad, 2]]); gl.uniform1f(Q.u.M, M); gl.drawArrays(gl.TRIANGLES, 0, 3);
    use(L, [["p", landB, 3]]); gl.uniformMatrix3fv(L.u.R, false, R); gl.uniform1f(L.u.M, M); gl.uniform1f(L.u.S, Math.max(1.6, W / 268)); gl.drawArrays(gl.POINTS, 0, nLand);
    const D = Math.min(1.3, tDraw / 1.05), O = Math.min(1, tDraw * 4), P = Math.max(0, 1 - tPrev / .7);
    use(A, [["p", arcB, 3, 9, 0], ["n", arcB, 3, 9, 3], ["k", arcB, 3, 9, 6]]); gl.uniformMatrix3fv(A.u.R, false, R); gl.uniform1f(A.u.M, M); gl.uniform1f(A.u.W, 1.25 * dpr * 2 * M / W); gl.uniform1f(A.u.A, active); gl.uniform1f(A.u.D, D); gl.uniform1f(A.u.O, O); gl.uniform1f(A.u.P, prev); gl.uniform1f(A.u.Q, P); gl.drawArrays(gl.TRIANGLES, 0, nArc);
    use(C, [["p", dotB, 3, 5, 0], ["k", dotB, 2, 5, 3]]); gl.uniformMatrix3fv(C.u.R, false, R); gl.uniform1f(C.u.M, M); gl.uniform1f(C.u.S, Math.max(1, W / 760)); gl.uniform1f(C.u.A, active); gl.uniform1f(C.u.D, D); gl.uniform1f(C.u.T, reduced ? 0 : T); gl.drawArrays(gl.POINTS, 0, nDot);
    if (tag) {
      const w = active >= 0 ? turn(unit(cities[active][1], cities[active][2])) : [0, 0, -1], ok = w[2] > .02 && D >= .95;
      tag.classList.toggle("is-on", ok); if (ok) tag.style.transform = `translate(${((w[0] / M * .5 + .5) * host.clientWidth).toFixed(1)}px, ${((.5 - w[1] / M * .5) * host.clientHeight).toFixed(1)}px) translate(-50%, -175%)`;
    }
  }
  function size() { dpr = Math.min(2, window.devicePixelRatio || 1); const n = Math.round(Math.min(1500, host.clientWidth * dpr)); if (n === W || !n) return; W = canvas.width = canvas.height = n; if (!running) draw(); }
  let running = false, raf = 0, last = 0;
  function loop(now) {
    raf = requestAnimationFrame(loop); const dt = Math.min(.05, (now - (last || now)) / 1000); last = now; T += dt; tDraw += dt; tPrev += dt;
    if (!drag) {
      hold = Math.max(0, hold - dt); next -= dt;
      if (next <= 0 && !hold) { show(order[step++ % order.length]); next = 3.1; }
      if (goal) { vy += ((goal.y - ry) * 7.5 - vy * 5.4) * dt; vx += ((goal.x - rx) * 7.5 - vx * 5.4) * dt; } else { vy *= 1 - 2.2 * dt; vx *= 1 - 2.2 * dt; }
      ry += vy * dt; rx = Math.max(-1.1, Math.min(1.1, rx + vx * dt));
    }
    draw();
  }
  const play = () => { if (running || reduced) return; running = true; last = 0; raf = requestAnimationFrame(loop); }, stop = () => { running = false; cancelAnimationFrame(raf); };

  canvas.addEventListener("pointerdown", (e) => { drag = { x: e.clientX, y: e.clientY, t: performance.now() }; goal = null; vy = vx = 0; canvas.setPointerCapture(e.pointerId); host.classList.add("is-dragging"); });
  canvas.addEventListener("pointermove", (e) => {
    if (!drag) return; const k = 2 * M / host.clientWidth, dx = (e.clientX - drag.x) * k, dy = e.pointerType === "mouse" ? (e.clientY - drag.y) * k : 0, now = performance.now(), s = Math.max(.008, (now - drag.t) / 1000);
    ry += dx; rx = Math.max(-1.1, Math.min(1.1, rx + dy)); vy = vy * .6 + dx / s * .4; vx = vx * .6 + dy / s * .4; drag = { x: e.clientX, y: e.clientY, t: now }; if (!running) draw();
  });
  const up = () => { if (!drag) return; if (performance.now() - drag.t > 90) vy = vx = 0; drag = null; hold = 4.5; host.classList.remove("is-dragging"); };
  canvas.addEventListener("pointerup", up); canvas.addEventListener("pointercancel", up);
  let seen = true; new IntersectionObserver((es) => { seen = es[es.length - 1].isIntersecting; if (seen && !document.hidden) play(); else stop(); }, { rootMargin: "80px" }).observe(host);
  document.addEventListener("visibilitychange", () => { if (document.hidden) stop(); else if (seen) play(); });
  canvas.addEventListener("webglcontextlost", (e) => { e.preventDefault(); stop(); host.classList.remove("is-ready"); });
  if (window.ResizeObserver) new ResizeObserver(size).observe(host); else addEventListener("resize", size);
  size(); if (reduced) show(cities.findIndex((c) => c[0] === "US")); draw(); host.classList.add("is-ready");
  if (location.hash === "#debug") window.__globe = { show, draw, look: (y, x) => { goal = null; vy = vx = 0; ry = y; rx = x; hold = 99; draw(); }, still: (y, x, i) => { stop(); goal = null; ry = y; rx = x; active = i === undefined ? -1 : i; tDraw = 9; prev = -1; if (tag) tag.style.visibility = "hidden"; draw(); return canvas.toDataURL("image/png"); } };
  return true;
}

/* fine, even dots wherever there is land: a sunflower spiral over the sphere, kept where the map says so */
function dotsFrom(img) {
  const c = document.createElement("canvas"), W = c.width = img.naturalWidth, H = c.height = img.naturalHeight, x = c.getContext("2d", { willReadFrequently: true }); x.drawImage(img, 0, 0);
  const d = x.getImageData(0, 0, W, H).data, N = 46000, g = Math.PI * (3 - Math.sqrt(5)), out = [];
  for (let i = 0; i < N; i++) {
    const y = 1 - (i + .5) / N * 2, r = Math.sqrt(1 - y * y), a = g * i, X = Math.sin(a) * r, Z = Math.cos(a) * r, la = Math.asin(y), lo = Math.atan2(X, Z);
    if (d[(Math.min(H - 1, Math.floor((.5 - la / Math.PI) * H)) * W + Math.min(W - 1, Math.floor((lo / Math.PI * .5 + .5) * W))) * 4] > 127) out.push(X, y, Z);
  }
  return out;
}
const host = document.querySelector("[data-globe]");
if (host) {
  const img = new Image(); img.decoding = "async";
  img.onload = () => { try { if (!start(host, dotsFrom(img))) host.classList.add("is-static"); } catch (e) { host.classList.add("is-static"); if (location.hash === "#debug") console.error(e); } };
  img.src = host.dataset.land;
}
