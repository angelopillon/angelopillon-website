/* Metronome. Every click is scheduled ahead on the audio clock (a short look-ahead window refilled by a timer),
   so the tempo does not depend on how busy the page is. The dots follow the clicks that were actually scheduled. */
(function () {
  "use strict";
  var A = window.APT, d = document, root = d.getElementById("metronome");
  if (!root || !A) return;
  var $ = function (s) { return root.querySelector(s); };
  var $$ = function (s) { return Array.prototype.slice.call(root.querySelectorAll(s)); };
  var LANG = (d.documentElement.lang || "en").slice(0, 2), LOC = ({ it: "it-IT", de: "de-DE", es: "es-ES", pt: "pt-BR", zh: "zh-CN", ja: "ja-JP" })[LANG] || "en-US";
  function nf(v, dg) { return new Intl.NumberFormat(LOC, { maximumFractionDigits: dg, minimumFractionDigits: dg, useGrouping: false }).format(v); }
  var MIN = 30, MAX = 300;
  var S = { bpm: 120, beats: 4, sub: 1, accent: true, vol: 0.6, on: false };
  var ctx = null, master = null, bus = null, timer = 0, raf = 0, nextT = 0, step = 0, queue = [], taps = [];
  var bpmIn = $("[data-bpm]"), slider = $("[data-slider]"), startBtn = $("[data-start]"), dots = $("[data-dots]"), tapBtn = $("[data-tap]");
  /* the usual Italian tempo markings, by upper limit in BPM */
  var MARKS = [[45, "Grave"], [60, "Largo"], [66, "Larghetto"], [76, "Adagio"], [108, "Andante"], [120, "Moderato"], [156, "Allegro"], [176, "Vivace"], [200, "Presto"], [1e9, "Prestissimo"]];
  function mark(b) { for (var i = 0; i < MARKS.length; i++) if (b <= MARKS[i][0]) return MARKS[i][1]; return ""; }
  function shown(b) { return nf(b, b % 1 ? 1 : 0); }

  function buildDots() {
    var h = ""; for (var i = 0; i < S.beats; i++) h += "<i" + (i === 0 && S.accent ? " class=\"is-first\"" : "") + "></i>";
    dots.innerHTML = h;
  }
  function render() {
    var beat = 60000 / S.bpm, bar = beat * S.beats / 1000;
    $("[data-bpm-read]").textContent = shown(S.bpm);
    $("[data-start-label]").textContent = S.on ? A.t("stop") : A.t("start");
    $("[data-mark-read]").textContent = mark(S.bpm);
    $("[data-beat-ms]").textContent = nf(beat, beat < 300 ? 1 : 0);
    $("[data-bar-s]").textContent = nf(bar, 2);
    startBtn.classList.toggle("is-on", S.on); startBtn.setAttribute("aria-pressed", S.on ? "true" : "false");
    $$("[data-sub]").forEach(function (b) { b.setAttribute("aria-pressed", +b.getAttribute("data-sub") === S.sub ? "true" : "false"); });
  }
  function setBpm(v, from) {
    if (!isFinite(v)) return;
    v = Math.min(MAX, Math.max(MIN, Math.round(v * 10) / 10)); S.bpm = v;
    if (from !== "input") bpmIn.value = v;
    if (from !== "slider") slider.value = Math.round(v);
    render();
    try { history.replaceState(null, "", "?bpm=" + v); } catch (e) {}
  }

  function click(t, s) {
    var onBeat = s % S.sub === 0, first = onBeat && s === 0 && S.accent;
    var o = ctx.createOscillator(), g = ctx.createGain();
    o.type = "triangle"; o.frequency.setValueAtTime(first ? 1760 : onBeat ? 1175 : 880, t);
    var v = first ? 1 : onBeat ? 0.72 : 0.34;
    g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(v, t + 0.002); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.055);
    o.connect(g); g.connect(bus); o.start(t); o.stop(t + 0.07);
    o.onended = function () { try { g.disconnect(); } catch (e) {} };
  }
  function schedule() {
    if (!S.on) return;
    /* a hidden tab runs its timers about once a second, so it gets a longer window */
    var ahead = d.hidden ? 2.5 : 0.14, now = ctx.currentTime;
    if (nextT < now - 0.2) nextT = now + 0.05;   /* the tab was frozen for a while: pick up from here */
    while (nextT < now + ahead) {
      click(nextT, step);
      if (step % S.sub === 0) queue.push({ t: nextT, beat: step / S.sub });
      nextT += 60 / S.bpm / S.sub;
      step = (step + 1) % (S.beats * S.sub);
    }
  }
  function draw() {
    if (!S.on) return;
    var now = ctx.currentTime, hit = null;
    while (queue.length && queue[0].t <= now) hit = queue.shift();
    if (hit) Array.prototype.forEach.call(dots.children, function (el, i) { el.classList.toggle("is-on", i === hit.beat); });
    raf = requestAnimationFrame(draw);
  }
  function start() {
    if (!ctx) { var AC = window.AudioContext || window.webkitAudioContext; ctx = new AC(); master = ctx.createGain(); master.connect(ctx.destination); }
    if (ctx.state === "suspended") ctx.resume();
    master.gain.setValueAtTime(S.vol, ctx.currentTime);
    /* each run has its own bus: clicks still queued from the run before stay silent */
    bus = ctx.createGain(); bus.connect(master);
    S.on = true; step = 0; queue = []; nextT = ctx.currentTime + 0.08;
    schedule(); timer = setInterval(schedule, 25); raf = requestAnimationFrame(draw); render();
  }
  function stop() {
    S.on = false; clearInterval(timer); cancelAnimationFrame(raf); queue = [];
    if (ctx && bus) { var old = bus; bus = null; old.gain.setTargetAtTime(0, ctx.currentTime, 0.008); setTimeout(function () { try { old.disconnect(); } catch (e) {} }, 3000); }
    Array.prototype.forEach.call(dots.children, function (el) { el.classList.remove("is-on"); });
    render();
  }
  function restartBar() { if (S.on) { step = 0; queue = []; } }
  function tap() {
    var now = performance.now();
    if (taps.length && now - taps[taps.length - 1] > 2000) taps = [];
    taps.push(now); if (taps.length > 9) taps.shift();
    tapBtn.classList.add("is-hit"); setTimeout(function () { tapBtn.classList.remove("is-hit"); }, 90);
    if (taps.length >= 2) {
      var sum = 0; for (var i = 1; i < taps.length; i++) sum += taps[i] - taps[i - 1];
      setBpm(60000 / (sum / (taps.length - 1)));
      $("[data-tap-n]").textContent = A.t("taps", { n: taps.length });
    } else $("[data-tap-n]").textContent = A.t("tapMore");
  }

  startBtn.addEventListener("click", function () { if (S.on) stop(); else start(); });
  tapBtn.addEventListener("click", tap);
  bpmIn.addEventListener("input", function () { var v = parseFloat(bpmIn.value); if (isFinite(v) && v >= MIN && v <= MAX) setBpm(v, "input"); });
  bpmIn.addEventListener("change", function () { setBpm(parseFloat(bpmIn.value) || S.bpm); });
  slider.addEventListener("input", function () { setBpm(parseFloat(slider.value), "slider"); });
  $$("[data-nudge]").forEach(function (b) { b.addEventListener("click", function () { setBpm(S.bpm + parseFloat(b.getAttribute("data-nudge"))); }); });
  $("[data-beats]").addEventListener("change", function (e) { S.beats = Math.min(12, Math.max(1, parseInt(e.target.value, 10) || 4)); restartBar(); buildDots(); render(); });
  $$("[data-sub]").forEach(function (b) { b.addEventListener("click", function () { S.sub = +b.getAttribute("data-sub"); restartBar(); render(); }); });
  $("[data-accent]").addEventListener("change", function (e) { S.accent = e.target.checked; buildDots(); });
  $("[data-vol]").addEventListener("input", function (e) { S.vol = parseFloat(e.target.value); if (ctx && S.on) master.gain.setTargetAtTime(S.vol, ctx.currentTime, 0.02); });
  d.addEventListener("keydown", function (e) {
    if (/input|select|textarea|button|a/i.test(e.target.tagName)) return;
    if (e.code === "Space") { e.preventDefault(); if (S.on) stop(); else start(); }
    else if (e.key === "t" || e.key === "T") tap();
  });
  d.addEventListener("visibilitychange", function () { if (S.on) schedule(); });

  var q = parseFloat(new URLSearchParams(location.search).get("bpm"));
  if (isFinite(q)) S.bpm = Math.min(MAX, Math.max(MIN, Math.round(q * 10) / 10));
  bpmIn.value = S.bpm; slider.value = Math.round(S.bpm);
  buildDots(); render();
})();
