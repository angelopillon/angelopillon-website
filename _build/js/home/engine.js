/* The sound of the site. One engine for everything that plays: the opening, the twelve before/after tracks, the small player.
   Before and after are decoded together and started on the same sample, so switching is instant and stays in time.
   Both play at their own level, as they were delivered: nothing is normalised.

   The opening can also pass a track from "before" to "after" one part at a time: low end, body, width, air.
   Both versions run through the same crossovers (Linkwitz-Riley, 140 Hz and 5 kHz, mid and side apart), so each part
   can come from one version or the other. With no part or all parts switched the signal takes the direct path, untouched. */

const AC = window.AudioContext || window.webkitAudioContext;
const F1 = 140, F2 = 5000, Q = Math.SQRT1_2;
const TRIM = 0.94;   // headroom for what mp3 decoding adds above full scale, the same for both versions
const db = (v) => Math.pow(10, v / 20);

/* iPhone: Web Audio follows the ring/silent switch unless the page asks for the "playback" session.
   Safari 16.4+ has navigator.audioSession; older iOS gets the same session from a silent looping <audio>. */
const iOS = /iP(hone|ad|od)/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
let keep = null;
function session(on) {
  try { if (navigator.audioSession) { navigator.audioSession.type = on ? "playback" : "auto"; return; } } catch (e) {}
  if (!iOS) return;
  if (!on) { if (keep) keep.pause(); return; }
  if (!keep) {
    const n = 800, b = new Uint8Array(44 + n), dv = new DataView(b.buffer), w = (o, s) => { for (let i = 0; i < s.length; i++) b[o + i] = s.charCodeAt(i); };
    w(0, "RIFF"); dv.setUint32(4, 36 + n, true); w(8, "WAVEfmt "); dv.setUint32(16, 16, true); dv.setUint16(20, 1, true); dv.setUint16(22, 1, true); dv.setUint32(24, 8000, true); dv.setUint32(28, 8000, true); dv.setUint16(32, 1, true); dv.setUint16(34, 8, true); w(36, "data"); dv.setUint32(40, n, true); b.fill(128, 44);
    keep = document.createElement("audio"); keep.setAttribute("playsinline", ""); keep.setAttribute("x-webkit-airplay", "deny"); keep.loop = true;
    keep.src = URL.createObjectURL(new Blob([b], { type: "audio/wav" }));
  }
  const p = keep.play(); if (p && p.catch) p.catch(() => {});
}

export function createEngine() {
  const subs = {}, on = (n, f) => { (subs[n] = subs[n] || []).push(f); }, emit = (n, v) => (subs[n] || []).forEach((f) => f(v));
  let ctx = null, out = null, an = null, anS = null, anL = null, anR = null, fine = false, clip = null, split = null, graph = null;
  let track = null, playing = false, offset = 0, startedAt = 0, token = 0, loading = false;
  let mask = [0, 0, 0, 0], guided = false, timers = [];
  const cache = new Map();

  const boot = () => {
    if (ctx) return;
    ctx = new AC({ latencyHint: "interactive" });
    // a call or another app takes the sound away: the player shows it
    ctx.onstatechange = () => { if (playing && ctx.state !== "running") pause(); };
    out = ctx.createGain(); out.gain.value = TRIM; out.connect(ctx.destination);
    an = ctx.createAnalyser(); an.fftSize = 2048; an.smoothingTimeConstant = 0; out.connect(an);
    // side signal, for the width of what is playing
    const sp = ctx.createChannelSplitter(2), l = ctx.createGain(), r = ctx.createGain(); l.gain.value = 0.5; r.gain.value = -0.5;
    anS = ctx.createAnalyser(); anS.fftSize = 1024; out.connect(sp); sp.connect(l, 0); sp.connect(r, 1); l.connect(anS); r.connect(anS);
    // left and right on their own, for the two channels of the tape machine
    anL = ctx.createAnalyser(); anR = ctx.createAnalyser(); anL.fftSize = anR.fftSize = 1024; sp.connect(anL, 0); sp.connect(anR, 1);
    // the parts meet here: a soft ceiling, because filters move the peaks of a finished master
    clip = ctx.createWaveShaper(); const n = 4097, c = new Float32Array(n), k = 0.8;
    for (let i = 0; i < n; i++) { const x = (i / (n - 1)) * 4 - 2, a = Math.abs(x); c[i] = Math.sign(x) * (a <= k ? a : k + (1.04 - k) * Math.tanh((a - k) / (1.04 - k))); }
    clip.curve = c; clip.oversample = "2x";
    const pre = ctx.createGain(); pre.gain.value = 0.5; split = ctx.createGain(); split.gain.value = 0;
    pre.connect(clip); clip.connect(split); split.connect(out); clip.input = pre;
  };

  /* ---------- files ---------- */
  const load = (url) => {
    if (!cache.has(url)) {
      const p = fetch(url).then((r) => { if (!r.ok) throw new Error(r.status); return r.arrayBuffer(); }).then((ab) => new Promise((ok, no) => { const q = ctx.decodeAudioData(ab, ok, no); if (q && q.catch) q.catch(no); }));
      p.catch(() => cache.delete(url)); cache.set(url, p);
    }
    return cache.get(url);
  };

  /* ---------- one version split in four parts ---------- */
  const bq = (type, f) => { const b = ctx.createBiquadFilter(); b.type = type; b.frequency.value = f; b.Q.value = 20 * Math.log10(Q); return b; };
  const lr = (type, f, from) => { const a = bq(type, f), b = bq(type, f); from.connect(a); a.connect(b); return b; };
  const bank = (src) => {
    const g = [0, 1, 2, 3].map(() => { const x = ctx.createGain(); x.gain.value = 0; return x; });
    const sp = ctx.createChannelSplitter(2); src.connect(sp);
    const mid = ctx.createGain(), side = ctx.createGain(), hl = ctx.createGain(), hr = ctx.createGain(), nl = ctx.createGain(), nr = ctx.createGain();
    hl.gain.value = hr.gain.value = nl.gain.value = 0.5; nr.gain.value = -0.5;
    [mid, side].forEach((x) => { x.channelCount = 1; x.channelCountMode = "explicit"; });
    sp.connect(hl, 0); sp.connect(hr, 1); hl.connect(mid); hr.connect(mid); sp.connect(nl, 0); sp.connect(nr, 1); nl.connect(side); nr.connect(side);
    // a mono part goes to both channels, a side part goes to the right with the sign turned
    const both = (n, to) => { const m = ctx.createChannelMerger(2); n.connect(m, 0, 0); n.connect(m, 0, 1); m.connect(to); };
    const apart = (n, to) => { const m = ctx.createChannelMerger(2), inv = ctx.createGain(); inv.gain.value = -1; n.connect(inv); n.connect(m, 0, 0); inv.connect(m, 0, 1); m.connect(to); };
    both(lr("lowpass", F1, mid), g[0]); apart(lr("lowpass", F1, side), g[0]);
    const mh = lr("highpass", F1, mid), sh = lr("highpass", F1, side);
    both(lr("lowpass", F2, mh), g[1]); both(lr("highpass", F2, mh), g[3]);
    apart(lr("lowpass", F2, sh), g[2]); apart(lr("highpass", F2, sh), g[2]);
    g.forEach((x) => x.connect(clip.input));
    return g;
  };

  const teardown = () => { if (!graph) return; stopSources(); [graph.ib, graph.ia, graph.db, graph.da].concat(graph.pb || [], graph.pa || []).forEach((n) => { try { n.disconnect(); } catch (e) {} }); graph = null; };
  const build = (tr, b, a) => {
    teardown();
    const G = () => { const g = ctx.createGain(); g.gain.value = 0; return g; };
    graph = { tr, b, a, ib: ctx.createGain(), ia: ctx.createGain(), db: G(), da: G(), dur: Math.min(b.duration, a.duration), lead: 0 };
    graph.ib.connect(graph.db); graph.ia.connect(graph.da); graph.db.connect(out); graph.da.connect(out);
    if (tr.parts) {
      graph.pb = bank(graph.ib); graph.pa = bank(graph.ia);
      // where the first beat really is: browsers add a different bit of silence in front of an mp3
      const d = a.getChannelData(0), lim = Math.min(d.length, a.sampleRate); let i = 0; while (i < lim && Math.abs(d[i]) < 0.02) i++;
      graph.lead = i < lim ? i / a.sampleRate : 0.05;
    }
  };

  /* ---------- time ---------- */
  const duration = () => (graph && graph.tr === track ? graph.dur : track ? track.dur : 0);
  const position = () => (playing ? Math.max(0, Math.min(duration(), offset + ctx.currentTime - startedAt)) : offset);
  const latency = () => Math.min(0.25, (ctx && (ctx.outputLatency || ctx.baseLatency)) || 0);

  /* ---------- gains ---------- */
  const sum = (m) => m[0] + m[1] + m[2] + m[3];
  const levels = (m) => {
    // the whole gets louder one part at a time, from the level of the first version to the level of the finished one
    const k = sum(m), d = graph.tr.delta || 0, ga = db(-d * (1 - k / 4)), gb = db(d * (k / 4)), pure = k === 0 || k === 4;
    return { db: k === 0 ? 1 : 0, da: k === 4 ? 1 : 0, sp: pure ? 0 : 1, pa: m.map((x) => (x ? ga : 0)), pb: m.map((x) => (x ? 0 : gb)) };
  };
  const ramp = (p, v, t, len) => { p.cancelScheduledValues(t); p.setTargetAtTime(v, t, len / 3); };
  const apply = (m, t, len) => {
    if (!graph) return;
    const L = levels(m);
    ramp(graph.db.gain, L.db, t, len); ramp(graph.da.gain, L.da, t, len);
    if (graph.pa) { ramp(split.gain, L.sp, t, len); if (L.sp) for (let i = 0; i < 4; i++) { ramp(graph.pa[i].gain, L.pa[i], t, len); ramp(graph.pb[i].gain, L.pb[i], t, len); } }
    else ramp(split.gain, 0, t, len);
  };

  /* ---------- the guided pass: each part comes in on the bar ---------- */
  const clearTimers = () => { timers.forEach(clearTimeout); timers = []; };
  const at = (sec, f) => { const d = (startedAt + (sec - offset) - ctx.currentTime + latency()) * 1000; if (d > -40) timers.push(setTimeout(f, Math.max(0, d))); };
  const maskAt = (pos) => { let m = [0, 0, 0, 0]; track.steps.forEach((s) => { if (pos >= graph.lead + s.at - 0.002) m = s.mask.slice(); }); return m; };
  const plan = () => {
    clearTimers();
    mask = maskAt(offset); apply(mask, startedAt, 0.006);
    out.gain.cancelScheduledValues(0); out.gain.setValueAtTime(TRIM, startedAt);
    track.steps.forEach((s) => {
      const tt = graph.lead + s.at; if (tt <= offset) return;
      const when = startedAt + (tt - offset);
      const L = levels(s.mask), P = (p, v, len) => p.setTargetAtTime(v, when - 0.004, len / 3);
      if (s.drop) { // half a beat of silence, then the finished record
        out.gain.setValueAtTime(TRIM, when - s.drop); out.gain.linearRampToValueAtTime(0.0001, when - s.drop + 0.03);
        out.gain.setValueAtTime(0.0001, when - 0.006); out.gain.linearRampToValueAtTime(TRIM, when - 0.001);
        at(tt - s.drop, () => { if (guided) emit("hush", s); });
      }
      const len = s.drop ? 0.003 : 0.03;
      P(graph.db.gain, L.db, len); P(graph.da.gain, L.da, len); P(split.gain, L.sp, len);
      if (L.sp) for (let i = 0; i < 4; i++) { P(graph.pa[i].gain, L.pa[i], len); P(graph.pb[i].gain, L.pb[i], len); }
      at(tt, () => { if (!guided) return; mask = s.mask.slice(); if (s === track.steps[track.steps.length - 1]) guided = false; emit("mask", { mask, step: s, guided: true }); });
    });
  };

  /* ---------- transport ---------- */
  function stopSources() { clearTimers(); if (!graph || !graph.sb) return; [graph.sb, graph.sa].forEach((s) => { s.onended = null; try { s.stop(); } catch (e) {} s.disconnect(); }); graph.sb = graph.sa = null; }
  const startSources = () => {
    stopSources();
    const sb = ctx.createBufferSource(), sa = ctx.createBufferSource(), o = Math.max(0, Math.min(offset, graph.dur - 0.05)), when = ctx.currentTime + 0.05;
    sb.buffer = graph.b; sa.buffer = graph.a; sb.connect(graph.ib); sa.connect(graph.ia); sb.start(when, o); sa.start(when, o); offset = o; startedAt = when;
    graph.sb = sb; graph.sa = sa;
    sb.onended = () => { if (playing && position() >= duration() - 0.08) { pause(); offset = 0; emit("end", track); } };
    if (guided) plan(); else { out.gain.cancelScheduledValues(0); out.gain.setValueAtTime(TRIM, when); apply(mask, when, 0.006); }
  };
  const setPlaying = (v) => { playing = v; emit("play", v); if (v) loop(); };
  const pause = () => { if (!playing) return; offset = position(); stopSources(); setPlaying(false); session(false); };

  const play = (tr, o = {}) => {
    if (!AC) { emit("error"); return Promise.resolve(false); }
    session(true); boot();
    const my = ++token, changed = tr !== track;
    if (changed) { if (playing) { stopSources(); playing = false; emit("play", false); } track = tr; offset = 0; }
    if (o.at !== undefined) offset = o.at;
    if (o.guided !== undefined) guided = o.guided;
    if (o.mask) mask = o.mask.slice();
    emit("track", { track, changed, mask: guided ? [0, 0, 0, 0] : mask });
    // some phones never answer: after a moment it starts anyway, and the sound comes as soon as the system lets it through
    const wake = ctx.state !== "running" ? Promise.race([ctx.resume().catch(() => {}), new Promise((r) => setTimeout(r, 1500))]) : Promise.resolve();
    if (graph && graph.tr === tr) return wake.then(() => { if (my !== token) return false; startSources(); setPlaying(true); return true; });
    loading = true; emit("load", true);
    return Promise.all([load(tr.before), load(tr.after), wake]).then(([b, a]) => {
      if (my !== token) return false;
      loading = false; emit("load", false);
      const kept = new Set([tr.before, tr.after]); [...cache.keys()].forEach((u) => { if (!kept.has(u)) cache.delete(u); });
      build(tr, b, a); startSources(); setPlaying(true); return true;
    }).catch(() => { if (my !== token) return false; loading = false; emit("load", false); emit("error"); return false; });
  };

  const setMask = (m, o = {}) => {
    const was = guided; guided = false; mask = m.slice();
    if (graph && playing) { if (was) { clearTimers(); out.gain.cancelScheduledValues(0); out.gain.setTargetAtTime(TRIM, ctx.currentTime, 0.01); } apply(mask, ctx.currentTime, o.fast ? 0.012 : 0.04); }
    emit("mask", { mask, step: null, guided: false });
  };
  const seek = (sec) => { offset = Math.max(0, Math.min(sec, Math.max(0, duration() - 0.05))); if (playing) startSources(); emit("seek", offset); };

  /* ---------- what is sounding now, for everything that moves ---------- */
  const TEN = [28, 63, 110, 190, 330, 580, 1000, 1900, 3600, 6800, 15000], ten = new Array(10).fill(-90); let left = -90, right = -90;
  const bins = { f: null, s: null, x: null }, env = [0, 0, 0, 0], avg = [0, 0, 0, 0], lastHit = [0, 0, 0, 0]; let vu = 0, raf = 0, prev = 0;
  const meter = (now) => {
    if (!bins.f) { bins.f = new Float32Array(an.frequencyBinCount); bins.s = new Float32Array(anS.fftSize); bins.x = new Float32Array(anL.fftSize); }
    an.getFloatFrequencyData(bins.f); anS.getFloatTimeDomainData(bins.s);
    const hz = ctx.sampleRate / an.fftSize, band = (a, b) => { let e = 0; for (let i = Math.max(1, Math.floor(a / hz)); i <= Math.min(bins.f.length - 1, Math.ceil(b / hz)); i++) e += Math.pow(10, bins.f[i] / 10); return 10 * Math.log10(e + 1e-12); };
    let ss = 0; for (let i = 0; i < bins.s.length; i++) ss += bins.s[i] * bins.s[i];
    const lv = [band(28, F1), band(F1, F2), 10 * Math.log10(ss / bins.s.length + 1e-12), band(F2, 15000)];
    const lo = [-38, -44, -52, -60], hi = [-7, -16, -21, -26];
    for (let i = 0; i < 4; i++) {
      const v = Math.max(0, Math.min(1, (lv[i] - lo[i]) / (hi[i] - lo[i]))); env[i] = v * v * (3 - 2 * v);
      const rise = env[i] - avg[i]; avg[i] += (env[i] - avg[i]) * 0.12;
      if (rise > (i ? 0.2 : 0.16) && env[i] > 0.28 && now - lastHit[i] > (i === 0 ? 260 : i === 3 ? 420 : 520)) { lastHit[i] = now; emit("hit", { i, v: Math.min(1, env[i]) }); }
    }
    const tot = 10 * Math.log10(Math.pow(10, lv[0] / 10) + Math.pow(10, lv[1] / 10) + Math.pow(10, lv[3] / 10)), dt = Math.min(0.1, (now - prev) / 1000 || 0.016); prev = now;
    vu += (tot - vu) * (1 - Math.exp(-dt / 0.13));
    if (fine) {
      const side = (a) => { a.getFloatTimeDomainData(bins.x); let e = 0; for (let i = 0; i < bins.x.length; i++) e += bins.x[i] * bins.x[i]; return 10 * Math.log10(e / bins.x.length + 1e-9); };
      for (let i = 0; i < 10; i++) ten[i] = band(TEN[i], TEN[i + 1]); left = side(anL); right = side(anR);
    }
    emit("level", { dt, ten, left, right, bands: env, vu: Math.max(0, Math.min(1, (vu + 30) / 27)), position: position(), duration: duration() });
  };
  const loop = () => { cancelAnimationFrame(raf); const f = (now) => { if (!playing) return; meter(now); raf = requestAnimationFrame(f); }; raf = requestAnimationFrame(f); };

  document.addEventListener("visibilitychange", () => { if (document.hidden) pause(); });

  return {
    on, play, pause, seek, setMask, duration, position,
    supported: !!AC,
    set fine(v) { fine = v; },
    get track() { return track; }, get playing() { return playing; }, get loading() { return loading; }, get mask() { return mask; }, get guided() { return guided; },
    get version() { const k = sum(mask); return k === 0 ? "before" : k === 4 ? "after" : "mix"; }
  };
}
