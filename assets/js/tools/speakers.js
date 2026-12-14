/* Speaker and headphone test: left and right, polarity, bass and treble limits, full sweep.
   One sound at a time. Every test ends on the audio clock, so nothing keeps playing by mistake. */
(function () {
  "use strict";
  var A = window.APT, d = document, root = d.getElementById("speakers");
  if (!root || !A) return;
  var $ = function (s) { return root.querySelector(s); };
  var $$ = function (s) { return Array.prototype.slice.call(root.querySelectorAll(s)); };
  var LANG = (d.documentElement.lang || "en").slice(0, 2), LOC = ({ it: "it-IT", de: "de-DE", es: "es-ES", pt: "pt-BR", zh: "zh-CN", ja: "ja-JP" })[LANG] || "en-US";
  function nf(v, dg) { return new Intl.NumberFormat(LOC, { maximumFractionDigits: dg, useGrouping: false }).format(v); }
  function hz(f) { return f >= 1000 ? nf(f / 1000, f >= 10000 ? 1 : 2) + " kHz" : nf(f, f >= 100 ? 0 : 1) + " Hz"; }
  var ctx = null, master = null, cur = null, raf = 0;
  var state = $("[data-state-text]"), stopBtn = $("[data-stop]"), volIn = $("[data-vol]");
  var NOISE_TRIM = 0.5;   /* pink noise sits 6 dB under the tones: it is broadband, so it sounds louder at the same level */

  function say(s) { state.lastChild.textContent = " " + s; }
  function vol() { return Math.pow(10, parseFloat(volIn.value) / 20); }
  function ensure() {
    if (ctx) return;
    var AC = window.AudioContext || window.webkitAudioContext; ctx = new AC();
    master = ctx.createGain(); master.gain.value = vol(); master.connect(ctx.destination);
  }
  function lit(btn) {
    $$("[aria-pressed]").forEach(function (b) { b.setAttribute("aria-pressed", b === btn ? "true" : "false"); });
    stopBtn.disabled = !btn;
  }
  function stop() {
    var v = cur; cur = null; cancelAnimationFrame(raf); lit(null); say(A.t("idle"));
    if (!v || !ctx) return;
    var t = ctx.currentTime;
    try { v.env.gain.cancelScheduledValues(t); v.env.gain.setValueAtTime(v.env.gain.value, t); v.env.gain.linearRampToValueAtTime(0, t + 0.04); v.src.stop(t + 0.06); } catch (e) {}
  }
  /* src -> env -> left and right gains (a negative gain flips the polarity) -> merger -> master */
  function play(btn, label, make) {
    var same = cur && cur.btn === btn;
    stop();
    if (same) return;
    ensure(); if (ctx.state === "suspended") ctx.resume();
    var t = ctx.currentTime + 0.02, v = { btn: btn, env: ctx.createGain(), gl: ctx.createGain(), gr: ctx.createGain() };
    var merger = ctx.createChannelMerger(2);
    v.env.gain.setValueAtTime(0, t);
    var end = make(v, t);
    v.src.connect(v.env); v.env.connect(v.gl); v.env.connect(v.gr); v.gl.connect(merger, 0, 0); v.gr.connect(merger, 0, 1); merger.connect(master);
    v.src.onended = function () { try { merger.disconnect(); } catch (e) {} if (cur === v) { cur = null; cancelAnimationFrame(raf); lit(null); say(A.t("idle")); } };
    v.src.start(t); v.src.stop(end + 0.06);
    cur = v; lit(btn); say(A.t("playing", { what: label }));
    return v;
  }
  function noiseSrc(v) { v.src = ctx.createBufferSource(); v.src.buffer = A.noise(ctx, "pink").buf; v.src.loop = true; }
  function hold(v, t, dur, level) {   /* fade in, hold, fade out; returns the end time */
    v.env.gain.linearRampToValueAtTime(level, t + 0.04); v.env.gain.setValueAtTime(level, t + dur - 0.05); v.env.gain.linearRampToValueAtTime(0, t + dur);
    return t + dur;
  }

  $$("[data-lr]").forEach(function (b) {
    b.addEventListener("click", function () {
      var side = b.getAttribute("data-lr");
      play(b, b.textContent, function (v, t) {
        noiseSrc(v); v.gl.gain.value = side === "right" ? 0 : 1; v.gr.gain.value = side === "left" ? 0 : 1;
        for (var k = 0; k < 3; k++) {
          var s = t + k * 0.5;
          v.env.gain.setValueAtTime(0, s); v.env.gain.linearRampToValueAtTime(NOISE_TRIM, s + 0.012);
          v.env.gain.setValueAtTime(NOISE_TRIM, s + 0.28); v.env.gain.linearRampToValueAtTime(0, s + 0.31);
        }
        return t + 1.4;
      });
    });
  });
  $$("[data-pol]").forEach(function (b) {
    b.addEventListener("click", function () {
      var out = b.getAttribute("data-pol") === "out";
      play(b, b.textContent, function (v, t) { noiseSrc(v); v.gl.gain.value = 1; v.gr.gain.value = out ? -1 : 1; return hold(v, t, 5, NOISE_TRIM); });
    });
  });
  $$("[data-tone]").forEach(function (b) {
    b.addEventListener("click", function () {
      var f = parseFloat(b.getAttribute("data-tone"));
      play(b, b.textContent, function (v, t) {
        v.src = ctx.createOscillator(); v.src.type = "sine"; v.src.frequency.setValueAtTime(Math.min(f, ctx.sampleRate / 2 - 1), t);
        return hold(v, t, 8, 1);
      });
    });
  });
  var swBtn = $("[data-sweep]");
  swBtn.addEventListener("click", function () {
    var f0 = 20, f1 = 20000, dur = 20, v = play(swBtn, A.t("sweep_name"), function (v, t) {
      v.src = ctx.createOscillator(); v.src.type = "sine"; f1 = Math.min(f1, ctx.sampleRate / 2 - 1);
      v.src.frequency.setValueAtTime(f0, t); v.src.frequency.exponentialRampToValueAtTime(f1, t + dur);
      v.t0 = t;
      return hold(v, t, dur, 1);
    });
    if (!v) return;
    (function tick() {
      if (cur !== v) return;
      var e = Math.min(1, Math.max(0, (ctx.currentTime - v.t0) / dur));
      say(A.t("now", { what: A.t("sweep_name"), f: hz(f0 * Math.pow(f1 / f0, e)) }));
      raf = requestAnimationFrame(tick);
    })();
  });
  stopBtn.addEventListener("click", stop);
  volIn.addEventListener("input", function () {
    var db = parseFloat(volIn.value);
    $("[data-vol-read]").textContent = "−" + Math.abs(db) + " dB";
    if (ctx) master.gain.setTargetAtTime(vol(), ctx.currentTime, 0.02);
  });
  d.addEventListener("keydown", function (e) { if (e.key === "Escape") stop(); });
})();
