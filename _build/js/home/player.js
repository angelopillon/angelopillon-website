/* Before and after. A row of genres in large type, one waveform across the page, one switch.
   The waveform is drawn with the bars of the mark. It shows the loudness of the version you hear and grows when you switch:
   silver is the track as it arrived, gold is the finished one. */
const $ = (s, c) => c.querySelector(s), $$ = (s, c) => Array.from(c.querySelectorAll(s));
export const clock = (t) => { t = Math.max(0, Math.floor(t)); return Math.floor(t / 60) + ":" + ("0" + (t % 60)).slice(-2); };
export const digits = (s) => s.replace(/\d/g, "<i>$&</i>");
const decode = (b64) => { const s = atob(b64 || ""), a = new Float32Array(s.length); for (let i = 0; i < s.length; i++) a[i] = s.charCodeAt(i) / 255; return a; };

export function createPlayer(el, engine, reduced) {
  const buttons = $$("[data-track]", el), play = $("[data-play]", el), time = $("[data-time]", el), name = $("[data-name]", el), seek = $("[data-seek]", el), status = $("[data-status]", el);
  const canvas = $("canvas", el), g = canvas.getContext("2d"), sw = $$("[data-v]", el);
  const T = el.dataset;
  const tracks = buttons.map((b) => ({ title: b.dataset.title, before: b.dataset.before, after: b.dataset.after, dur: +b.dataset.dur, eb: decode(b.dataset.eb), ea: decode(b.dataset.ea), lib: true }));
  let cur = 0, version = "before", tint = 0, shown = null, morph = 1, from = null, tintFrom = 0, morphAt = 0, visible = false, deck = false, dragging = false, hover = -1, W = 0, H = 0, DPR = 1, lvl = 0, raf = 0;

  const mine = () => engine.track === tracks[cur];
  const dur = () => (mine() ? engine.duration() : 0) || tracks[cur].dur;
  const pos = () => (mine() ? engine.position() : 0);
  const target = () => (version === "after" ? tracks[cur].ea : tracks[cur].eb);

  const size = () => {
    const r = canvas.getBoundingClientRect(); DPR = Math.min(2, window.devicePixelRatio || 1);
    W = Math.max(1, Math.round(r.width)); H = Math.max(1, Math.round(r.height)); canvas.width = W * DPR; canvas.height = H * DPR; g.setTransform(DPR, 0, 0, DPR, 0, 0); paint();
  };
  const mixc = (a, b) => a.map((v, i) => Math.round(v + (b[i] - v) * tint));
  const paint = () => {
    if (!W || !shown) return;
    g.clearRect(0, 0, W, H);
    const bw = W < 620 ? 3 : 4, step = bw + (W < 620 ? 2.5 : 3.6), n = Math.floor((W + step - bw) / step), x0 = (W - (n * step - (step - bw))) / 2, mid = H / 2, p = Math.max(0, Math.min(1, pos() / dur())), px = p * W;
    const on = mixc([246, 242, 234], [216, 181, 108]).join(","), len = shown.length;
    for (let i = 0; i < n; i++) {
      const a = Math.floor((i / n) * len), b = Math.max(a + 1, Math.floor(((i + 1) / n) * len)); let v = 0; for (let k = a; k < b; k++) if (shown[k] > v) v = shown[k];
      const x = x0 + i * step, near = Math.max(0, 1 - Math.abs(x + bw / 2 - px) / 46), h = Math.max(bw, v * (H - 8) * (1 + near * near * lvl * 0.22)), done = x + bw / 2 <= px;
      g.fillStyle = `rgba(${on},${done ? 1 : 0.34 + 0.3 * near * (lvl > 0.02 ? 1 : 0)})`;
      const hh = Math.min(H, h); g.beginPath(); if (g.roundRect) g.roundRect(x, mid - hh / 2, bw, hh, bw / 2); else g.rect(x, mid - hh / 2, bw, hh); g.fill();
    }
    if (p > 0) { g.fillStyle = "#fff"; g.fillRect(Math.min(W - 1.5, px), 0, 1.5, H); }
    if (hover >= 0) { g.fillStyle = "rgba(255,255,255,.4)"; g.fillRect(hover, 0, 1, H); }
  };
  const stepMorph = (now) => {
    if (morph >= 1) return false;
    morph = Math.min(1, (now - morphAt) / 620); const k = 1 - Math.pow(1 - morph, 4), to = target(), n = to.length, src = from;
    const out = new Float32Array(n); for (let i = 0; i < n; i++) { const f = src[Math.min(src.length - 1, i)]; out[i] = f + (to[i] - f) * k; } shown = out; tint = tintFrom + ((version === "after" ? 1 : 0) - tintFrom) * k; return true;
  };
  const go = () => { if (raf) return; const f = (now) => { const more = stepMorph(now); paint(); raf = more ? requestAnimationFrame(f) : 0; }; raf = requestAnimationFrame(f); };
  const startMorph = () => { if (!shown || reduced) { shown = new Float32Array(target()); tint = version === "after" ? 1 : 0; morph = 1; paint(); return; } from = shown; tintFrom = tint; morph = 0; morphAt = performance.now(); go(); };

  const labels = () => {
    const t = tracks[cur]; name.textContent = t.title;
    buttons.forEach((b, i) => { b.setAttribute("aria-pressed", i === cur ? "true" : "false"); b.classList.toggle("is-on", i === cur && mine() && engine.playing); });
    sw.forEach((b) => b.setAttribute("aria-pressed", b.dataset.v === version ? "true" : "false"));
    el.dataset.version = version; clockUp();
  };
  let told = ""; const tell = (s) => { if (s !== told) { told = s; time.innerHTML = digits(s); } };
  const clockUp = () => { tell(clock(pos()) + " / " + clock(dur())); if (!dragging) { seek.value = Math.round((pos() / dur()) * 1000) || 0; } };
  const start = (at) => engine.play(tracks[cur], { mask: version === "after" ? [1, 1, 1, 1] : [0, 0, 0, 0], guided: false, at });
  const setVersion = (v) => { if (v === version) return; version = v; if (mine()) engine.setMask(v === "after" ? [1, 1, 1, 1] : [0, 0, 0, 0]); labels(); startMorph(); };
  const select = (i, thenPlay) => { const same = i === cur; cur = i; if (!same) { shown = shown || new Float32Array(target()); startMorph(); } labels(); if (thenPlay) start(same && mine() ? undefined : 0); };

  play.addEventListener("click", () => { if (mine() && engine.playing) engine.pause(); else start(mine() ? undefined : 0); });
  buttons.forEach((b, i) => b.addEventListener("click", () => { if (i === cur && mine() && engine.playing) engine.pause(); else select(i, true); }));
  sw.forEach((b) => b.addEventListener("click", () => { setVersion(b.dataset.v); if (!mine() || !engine.playing) start(mine() ? undefined : 0); }));
  seek.addEventListener("input", () => { dragging = true; const t = (seek.value / 1000) * dur(); tell(clock(t) + " / " + clock(dur())); });
  seek.addEventListener("change", () => { dragging = false; const t = (seek.value / 1000) * dur(); if (mine()) { engine.seek(t); if (!engine.playing) start(t); } else start(t); });
  seek.addEventListener("pointermove", (e) => { const r = canvas.getBoundingClientRect(); hover = Math.round(e.clientX - r.left); if (!engine.playing) paint(); });
  seek.addEventListener("pointerleave", () => { hover = -1; if (!engine.playing) paint(); });
  el.addEventListener("keydown", (e) => { const k = e.key.toLowerCase(); if (e.metaKey || e.ctrlKey || e.altKey) return; if (k === "a") setVersion("after"); else if (k === "b") setVersion("before"); });

  engine.on("track", ({ track }) => { const i = tracks.indexOf(track); if (i >= 0 && i !== cur) { cur = i; startMorph(); } labels(); });
  engine.on("mask", ({ mask }) => { if (!mine()) return; const v = mask[0] ? "after" : "before"; if (v !== version) { version = v; startMorph(); } labels(); });
  engine.on("load", (v) => { const m = mine(); el.classList.toggle("is-loading", v && m); status.textContent = v && m ? T.loading : ""; });
  engine.on("error", () => { if (mine() || !engine.supported) status.textContent = T.error; });
  engine.on("play", (v) => { const m = mine(); el.classList.toggle("is-playing", v && m); play.setAttribute("aria-label", v && m ? T.pause : T.playLabel); if (!v) { lvl = 0; if (visible) paint(); } labels(); });
  engine.on("end", () => { labels(); paint(); });
  engine.on("seek", () => { clockUp(); paint(); });
  engine.on("level", (l) => { if (!mine()) return; if (visible || deck) clockUp(); if (!visible) return; lvl = reduced ? 0 : l.bands[0]; stepMorph(performance.now()); paint(); });

  if (window.ResizeObserver) new ResizeObserver(size).observe(canvas); else window.addEventListener("resize", size);
  new IntersectionObserver((es) => { visible = es.some((x) => x.isIntersecting); if (visible) paint(); }).observe(canvas);
  new IntersectionObserver((es) => { deck = es.some((x) => x.isIntersecting); if (deck) clockUp(); }).observe(time);
  if (!engine.supported) status.textContent = T.error;
  shown = new Float32Array(target()); size(); labels();
  return { el, tracks, get visible() { return visible; }, setVersion, start: () => start(mine() ? undefined : 0) };
}
