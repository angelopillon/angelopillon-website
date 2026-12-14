/* Tone generator: sine, triangle, square and sawtooth, pink and white noise, and a logarithmic sweep.
   Level: peak in dBFS for the four waveforms; for noise the RMS level measured like a sine (AES17),
   so pink noise at -20 dBFS is the usual signal for calibrating monitors. */
(function () {
  "use strict";
  var A = window.APT, d = document, root = d.getElementById("tone");
  if (!root || !A) return;
  var $ = function (s) { return root.querySelector(s); };
  var $$ = function (s) { return Array.prototype.slice.call(root.querySelectorAll(s)); };
  var LANG = (d.documentElement.lang || "en").slice(0, 2), LOC = ({ it: "it-IT", de: "de-DE", es: "es-ES", pt: "pt-BR", zh: "zh-CN", ja: "ja-JP" })[LANG] || "en-US";
  function nf(v, dg) { return new Intl.NumberFormat(LOC, { maximumFractionDigits: dg, useGrouping: false }).format(v); }
  var FMIN = 20, FMAX = 20000;
  var S = { wave: "sine", freq: 440, level: -20, ch: "both", playing: false, sweeping: false };
  var ctx = null, master = null, gL = null, gR = null, voice = null, sw = null, raf = 0;
  var freqIn = $("[data-freq]"), slider = $("[data-slider]"), levelIn = $("[data-level]"), playBtn = $("[data-play]"), swBtn = $("[data-sweep]"), swNow = $("[data-sw-now]");

  function isNoise(w) { return w === "pink" || w === "white"; }
  function clampF(f) { var top = ctx ? Math.min(22000, ctx.sampleRate / 2 - 1) : 22000; return Math.min(top, Math.max(1, f)); }
  function toSlider(f) { return Math.round(1000 * Math.log(Math.min(FMAX, Math.max(FMIN, f)) / FMIN) / Math.log(FMAX / FMIN)); }
  function fromSlider(v) { return FMIN * Math.pow(FMAX / FMIN, v / 1000); }
  function tidy(f) { return f >= 1000 ? Math.round(f) : f >= 100 ? Math.round(f * 10) / 10 : Math.round(f * 100) / 100; }
  function hz(f) { return nf(f, f >= 100 ? 0 : f >= 10 ? 1 : 2) + " Hz"; }
  function noteOf(f) {
    var m = 69 + 12 * Math.log(f / 440) / Math.LN2, n = Math.round(m), c = Math.round((m - n) * 100);
    var names = A.t("notes"); if (!Array.isArray(names)) names = A.KEYS;
    return { name: names[((n % 12) + 12) % 12] + (Math.floor(n / 12) - 1), cents: c };
  }
  function centsText(c) { return c === 0 ? A.t("inTune") : (c > 0 ? "+" : "−") + Math.abs(c) + " " + A.t("cents"); }

  function render(fNow) {
    var noisy = isNoise(S.wave), f = fNow || S.freq, n = noteOf(f);
    $("[data-read]").textContent = noisy ? A.t(S.wave) : hz(f);
    $("[data-note-read]").textContent = noisy ? " " : n.name + (n.cents ? "  " + centsText(n.cents) : "");
    $("[data-note]").textContent = noisy ? "—" : n.name;
    $("[data-cents]").textContent = noisy ? "" : centsText(n.cents);
    var per = 1000 / f, wl = 343 / f;
    $("[data-period]").textContent = noisy ? "—" : nf(per, per < 1 ? 3 : per < 10 ? 2 : 1);
    $("[data-wl]").textContent = noisy ? "—" : (wl >= 1 ? nf(wl, 2) : nf(wl * 100, 1));
    $("[data-wl-u]").textContent = noisy ? "" : (wl >= 1 ? "m" : "cm");
    $("[data-period-u]").textContent = noisy ? "" : "ms";
    $("[data-level-read]").textContent = (S.level < 0 ? "−" : "") + Math.abs(S.level) + " dBFS";
    $("[data-play-label]").textContent = S.playing ? A.t("stop") : A.t("play");
    playBtn.classList.toggle("is-on", S.playing); playBtn.setAttribute("aria-pressed", S.playing ? "true" : "false");
    $$("[data-wave]").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-wave") === S.wave ? "true" : "false"); });
    $$("[data-ch]").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-ch") === S.ch ? "true" : "false"); });
    swBtn.textContent = S.sweeping ? A.t("sw_stop") : A.t("sw_start"); swBtn.disabled = noisy;
    freqIn.disabled = noisy; slider.disabled = noisy;
    if (!S.sweeping) swNow.textContent = noisy ? A.t("noise_note") : A.t("sw_idle");
  }

  function amp() { return Math.pow(10, S.level / 20); }
  function ensure() {
    if (ctx) return;
    var AC = window.AudioContext || window.webkitAudioContext; ctx = new AC();
    master = ctx.createGain(); master.gain.value = amp();
    gL = ctx.createGain(); gR = ctx.createGain();
    var merger = ctx.createChannelMerger(2);
    master.connect(gL); master.connect(gR); gL.connect(merger, 0, 0); gR.connect(merger, 0, 1); merger.connect(ctx.destination);
    gL.gain.value = S.ch === "right" ? 0 : 1; gR.gain.value = S.ch === "left" ? 0 : 1;
  }
  function route() {
    if (!ctx) return; var t = ctx.currentTime;
    gL.gain.setTargetAtTime(S.ch === "right" ? 0 : 1, t, 0.012); gR.gain.setTargetAtTime(S.ch === "left" ? 0 : 1, t, 0.012);
  }
  function capLevel() {
    /* noise is stored at 0 dBFS RMS, so its peaks set how far the level can go before clipping */
    if (!ctx || !isNoise(S.wave)) return;
    var nz = A.noise(ctx, S.wave);
    if (S.level > nz.max) { S.level = nz.max; levelIn.value = nz.max; }
  }
  function release(v, when) {
    if (!v) return;
    var t = Math.max(ctx.currentTime, when || 0);
    try { v.env.gain.cancelScheduledValues(t); v.env.gain.setValueAtTime(v.env.gain.value, t); v.env.gain.linearRampToValueAtTime(0, t + 0.04); v.src.stop(t + 0.06); } catch (e) {}
  }
  function start() {
    ensure(); if (ctx.state === "suspended") ctx.resume();
    endSweep(); release(voice); capLevel();
    var t = ctx.currentTime, v = { env: ctx.createGain() };
    if (isNoise(S.wave)) { v.src = ctx.createBufferSource(); v.src.buffer = A.noise(ctx, S.wave).buf; v.src.loop = true; }
    else { v.src = ctx.createOscillator(); v.src.type = S.wave; v.src.frequency.setValueAtTime(clampF(S.freq), t); }
    v.env.gain.setValueAtTime(0, t); v.env.gain.linearRampToValueAtTime(1, t + 0.04);
    master.gain.cancelScheduledValues(t); master.gain.setValueAtTime(amp(), t);
    v.src.connect(v.env); v.env.connect(master);
    v.src.onended = function () { try { v.env.disconnect(); } catch (e) {} if (voice === v) { voice = null; S.playing = false; endSweep(); render(); } };
    v.src.start(t); voice = v; S.playing = true; render();
  }
  function stop() {
    var v = voice; voice = null; S.playing = false; endSweep();
    if (ctx) release(v);
    render();
  }
  function endSweep() { sw = null; S.sweeping = false; cancelAnimationFrame(raf); }
  function tick() {
    if (!sw || !voice) return;
    var e = (ctx.currentTime - sw.t0) / sw.dur;
    if (e >= 1) { render(); return; }   /* the audio clock stops the voice; onended tidies up */
    var f = sw.f0 * Math.pow(sw.f1 / sw.f0, Math.max(0, e));
    render(f); swNow.textContent = A.t("sw_now", { f: hz(f) });
    raf = requestAnimationFrame(tick);
  }
  function sweep() {
    if (isNoise(S.wave)) return;
    var f0 = parseFloat($("[data-sw-from]").value), f1 = parseFloat($("[data-sw-to]").value), dur = parseFloat($("[data-sw-dur]").value);
    if (!isFinite(f0) || !isFinite(f1) || f0 <= 0 || f1 <= 0) return;
    dur = Math.min(600, Math.max(1, isFinite(dur) ? dur : 20));
    start();
    f0 = clampF(f0); f1 = clampF(f1);
    var t = ctx.currentTime, v = voice;
    v.src.frequency.cancelScheduledValues(t); v.src.frequency.setValueAtTime(f0, t); v.src.frequency.exponentialRampToValueAtTime(f1, t + dur);
    /* the end is scheduled on the audio clock, so the sweep also stops on time in a background tab */
    v.env.gain.setValueAtTime(1, t + dur); v.env.gain.linearRampToValueAtTime(0, t + dur + 0.04); v.src.stop(t + dur + 0.06);
    sw = { f0: f0, f1: f1, t0: t, dur: dur }; S.sweeping = true; render(f0); tick();
  }

  function setFreq(f, from) {
    if (!isFinite(f) || f <= 0) return;
    f = clampF(f); S.freq = f;
    if (from !== "input") freqIn.value = tidy(f);
    if (from !== "slider") slider.value = toSlider(f);
    if (S.sweeping) { stop(); return; }
    if (voice && voice.src.frequency) voice.src.frequency.setTargetAtTime(f, ctx.currentTime, 0.012);
    render();
    try { history.replaceState(null, "", "?f=" + tidy(f)); } catch (e) {}
  }

  playBtn.addEventListener("click", function () { if (S.playing) stop(); else start(); });
  freqIn.addEventListener("input", function () { setFreq(parseFloat(freqIn.value), "input"); });
  freqIn.addEventListener("change", function () { freqIn.value = tidy(S.freq); });
  slider.addEventListener("input", function () { setFreq(tidy(fromSlider(parseFloat(slider.value))), "slider"); });
  levelIn.addEventListener("input", function () {
    S.level = parseFloat(levelIn.value); capLevel();
    if (ctx) master.gain.setTargetAtTime(amp(), ctx.currentTime, 0.02);
    render();
  });
  $$("[data-oct]").forEach(function (b) { b.addEventListener("click", function () { setFreq(tidy(S.freq * parseFloat(b.getAttribute("data-oct")))); }); });
  $$("[data-set]").forEach(function (b) { b.addEventListener("click", function () { setFreq(parseFloat(b.getAttribute("data-set"))); }); });
  $$("[data-wave]").forEach(function (b) { b.addEventListener("click", function () { S.wave = b.getAttribute("data-wave"); if (S.playing) start(); else { endSweep(); render(); } }); });
  $$("[data-ch]").forEach(function (b) { b.addEventListener("click", function () { S.ch = b.getAttribute("data-ch"); route(); render(); }); });
  swBtn.addEventListener("click", function () { if (S.sweeping) stop(); else sweep(); });
  d.addEventListener("keydown", function (e) {
    if (e.code !== "Space" || /input|select|textarea|button|a/i.test(e.target.tagName)) return;
    e.preventDefault(); if (S.playing) stop(); else start();
  });
  d.addEventListener("visibilitychange", function () { if (!d.hidden && sw) { cancelAnimationFrame(raf); tick(); } });

  var q = parseFloat(new URLSearchParams(location.search).get("f"));
  if (isFinite(q) && q > 0) S.freq = Math.min(22000, Math.max(1, q));
  freqIn.value = tidy(S.freq); slider.value = toSlider(S.freq);
  render();
})();
