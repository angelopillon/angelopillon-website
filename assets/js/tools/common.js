/* angelopillon.com — shared helpers for the browser tools */
(function () {
  "use strict";
  var d = document;
  var T = {};
  var src = d.getElementById("tool-i18n");
  if (src) { try { T = JSON.parse(src.textContent); } catch (e) { T = {}; } }
  function t(k, vars) {
    var s = T[k] != null ? T[k] : k;
    if (vars) Object.keys(vars).forEach(function (v) { s = s.split("{" + v + "}").join(vars[v]); });
    return s;
  }
  /* numbers are read the way the page's language writes them: a comma for the decimals in Italian, German, Spanish and Portuguese */
  var PAGE_LANG = (d.documentElement.lang || "en").slice(0, 2), COMMA = /^(it|de|es|pt)$/.test(PAGE_LANG);
  function num(v, digits) { var s = v.toFixed(digits == null ? 1 : digits); return COMMA ? s.replace(".", ",") : s; }
  function fmt(v, digits, unit) {
    if (v == null || !isFinite(v)) return "—";
    var s = Math.abs(v).toFixed(digits == null ? 1 : digits);
    var sign = v < 0 && parseFloat(s) !== 0 ? "−" : "";
    return sign + num(Math.abs(v), digits) + (unit ? " " + unit : "");
  }
  function fmtSigned(v, digits, unit) {
    if (v == null || !isFinite(v)) return "—";
    var s = Math.abs(v).toFixed(digits == null ? 1 : digits);
    var z = parseFloat(s) === 0;
    return (z ? "" : (v < 0 ? "−" : "+")) + num(Math.abs(v), digits) + (unit ? " " + unit : "");
  }
  function fmtTime(s) { if (!isFinite(s)) return "0:00"; s = Math.max(0, Math.floor(s)); return Math.floor(s / 60) + ":" + ("0" + (s % 60)).slice(-2); }

  /* Canvas sized to its CSS box at device pixel ratio */
  function canvas(cv) {
    var r = cv.getBoundingClientRect(), dpr = Math.min(window.devicePixelRatio || 1, 2);
    var W = Math.max(1, Math.round(r.width)), H = Math.max(1, Math.round(r.height));
    cv.width = W * dpr; cv.height = H * dpr;
    var ctx = cv.getContext("2d"); ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { ctx: ctx, W: W, H: H };
  }
  /* a label written over a trace sits on its own small dark plate, so it can always be read */
  function tag(ctx, text, x, y, align, color) {
    ctx.font = "500 11px 'Mona Sans', sans-serif"; ctx.textAlign = "left"; ctx.textBaseline = "middle";
    var w = ctx.measureText(text).width + 14, h = 20, x0 = align === "right" ? x - w : x, y0 = y - h / 2;
    ctx.fillStyle = "rgba(14,13,11,0.92)"; ctx.beginPath(); if (ctx.roundRect) ctx.roundRect(x0, y0, w, h, 5); else ctx.rect(x0, y0, w, h); ctx.fill();
    ctx.fillStyle = color || COL.vfd; ctx.fillText(text, x0 + 7, y + 0.5); ctx.textBaseline = "alphabetic";
  }
  /* silver for the traces, like the panels; the champagne accent marks targets and selections */
  var COL = { vfd: "#F6F2EA", mid: "rgba(246,242,234,0.62)", dim: "rgba(246,242,234,0.16)", ghost: "rgba(246,242,234,0.07)", over: "#FF5A40", grid: "rgba(246,242,234,0.10)", white: "#FFFFFF", accent: "#E3CB98" };

  /* After a measurement: what the numbers say, and what I would do about it. The texts are in the page, the conditions in the script of each tool.
     The button opens the form of that service with the measured numbers already in the message. */
  function pitch(key, v, noteKey) {
    var el = d.querySelector("[data-pitch]"), c = T.pitch && T.pitch[key];
    if (!el) return;
    if (!c) { el.hidden = true; return; }
    var o = el.querySelector("template").content.querySelector('[data-k="' + c[0] + '"]'), go = el.querySelector(".pitch__go .btn"), img = el.querySelector("img");
    var fill = function (s) { return s.replace(/\{(\w+)\}/g, function (_, k) { return v[k] == null ? "—" : v[k]; }); };
    img.src = img.getAttribute("src").replace(/[a-z]+-900/, c[0] + "-900");
    el.querySelector(".pitch__t").textContent = c[1]; el.querySelector(".pitch__d").textContent = fill(c[2]);
    el.querySelector(".pitch__sum b").textContent = o.getAttribute("data-price"); el.querySelector(".pitch__sum span").textContent = o.getAttribute("data-time");
    go.href = o.getAttribute("href") + "#contact"; go.setAttribute("data-go", c[0]); go.setAttribute("data-note", fill(T.pitch[noteKey])); var more = el.querySelector(".pitch__go .link"); more.href = o.getAttribute("href"); more.textContent = o.getAttribute("data-more");
    el.hidden = false;
  }

  /* File input + drag and drop on a zone */
  function dropzone(zone, onFile) {
    var input = zone.querySelector("input[type=file]");
    var btn = zone.querySelector("[data-pick]");
    if (btn && input) btn.addEventListener("click", function () { input.click(); });
    if (input) input.addEventListener("change", function () { if (input.files && input.files[0]) onFile(input.files[0]); input.value = ""; });
    ["dragenter", "dragover"].forEach(function (ev) { zone.addEventListener(ev, function (e) { e.preventDefault(); zone.classList.add("is-over"); }); });
    ["dragleave", "drop"].forEach(function (ev) { zone.addEventListener(ev, function (e) { e.preventDefault(); zone.classList.remove("is-over"); }); });
    zone.addEventListener("drop", function (e) { var f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0]; if (f) onFile(f); });
  }
  function isAudio(f) { return f && (/^audio\//.test(f.type) || /\.(wav|aiff?|mp3|m4a|aac|flac|ogg|opus|webm)$/i.test(f.name)); }

  /* Platform loudness model (approximate, see page notes) */
  var PLATFORMS = [
    { id: "spotify", name: "Spotify", ref: -14, up: "headroom", note: "spotify" },
    { id: "spotify-loud", name: "Spotify Loud", ref: -11, up: "limiter", note: "spotifyLoud" },
    { id: "spotify-quiet", name: "Spotify Quiet", ref: -19, up: "headroom", note: "spotifyQuiet" },
    { id: "apple", name: "Apple Music", ref: -16, up: "headroom", note: "apple" },
    { id: "youtube", name: "YouTube", ref: -14, up: "none", note: "youtube" },
    { id: "tidal", name: "Tidal", ref: -14, up: "none", note: "tidal" },
    { id: "amazon", name: "Amazon Music", ref: -14, up: "none", note: "amazon" },
    { id: "deezer", name: "Deezer", ref: -15, up: "none", note: "deezer" },
    { id: "club", name: "Beatport / club", ref: null, up: "none", note: "club" }
  ];
  function platformGain(p, I, TP) {
    if (p.ref == null || !isFinite(I)) return { gain: 0, out: I, peak: TP, limited: false, capped: false };
    var g = p.ref - I, limited = false, capped = false;
    if (g > 0) {
      if (p.up === "none") { g = 0; capped = true; }
      else if (p.up === "headroom") { var room = -1 - TP; if (g > room) { g = Math.max(0, room); capped = true; } }
      else if (p.up === "limiter") { if (TP + g > -1) limited = true; }
    }
    return { gain: g, out: I + g, peak: limited ? -1 : TP + g, limited: limited, capped: capped };
  }

  /* Load the DSP core on demand */
  var dspP = null;
  function dsp() {
    if (window.APDSP) return Promise.resolve(window.APDSP);
    if (dspP) return dspP;
    var base = (d.currentScript && d.currentScript.src) || "";
    dspP = new Promise(function (res, rej) {
      var s = d.createElement("script");
      var me = d.querySelector('script[src*="tools/common.js"]');
      s.src = (me ? me.src : base).replace(/tools\/common\.js.*$/, "dsp.js");
      s.onload = function () { res(window.APDSP); };
      s.onerror = rej;
      d.head.appendChild(s);
    });
    return dspP;
  }
  function copy(text, okMsg) {
    var done = function () { if (window.APtoast) window.APtoast(okMsg || t("copied")); };
    if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, function () { prompt("", text); });
    else prompt("", text);
  }
  /* Four seconds of white or pink noise that loop without a seam, stored at 0 dBFS RMS measured like a sine (AES17).
     Returns the buffer and the highest level, in whole dB, it can be played at before its peaks clip. One buffer per context and kind. */
  var noiseCache = [];
  function noise(ctx, kind) {
    for (var c = 0; c < noiseCache.length; c++) if (noiseCache[c].ctx === ctx && noiseCache[c].kind === kind) return noiseCache[c].out;
    var sr = ctx.sampleRate, n = Math.floor(sr * 4), fade = Math.floor(sr * 0.05), warm = Math.floor(sr * 0.25), x = new Float32Array(warm + n + fade), i;
    if (kind === "white") { for (i = 0; i < x.length; i++) x[i] = Math.random() * 2 - 1; }
    else {
      /* Paul Kellet's filter: white noise shaped to -3 dB per octave */
      var b0 = 0, b1 = 0, b2 = 0, b3 = 0, b4 = 0, b5 = 0, b6 = 0, w;
      for (i = 0; i < x.length; i++) {
        w = Math.random() * 2 - 1;
        b0 = 0.99886 * b0 + w * 0.0555179; b1 = 0.99332 * b1 + w * 0.0750759; b2 = 0.96900 * b2 + w * 0.1538520;
        b3 = 0.86650 * b3 + w * 0.3104856; b4 = 0.55000 * b4 + w * 0.5329522; b5 = -0.7616 * b5 - w * 0.0168980;
        x[i] = b0 + b1 + b2 + b3 + b4 + b5 + b6 + w * 0.5362; b6 = w * 0.115926;
      }
    }
    var y = new Float32Array(n), k, sum = 0, pk = 0;
    for (i = 0; i < n; i++) y[i] = x[warm + i];
    for (i = 0; i < fade; i++) { k = i / fade; y[i] = x[warm + i] * Math.sqrt(k) + x[warm + n + i] * Math.sqrt(1 - k); }
    for (i = 0; i < n; i++) sum += y[i] * y[i];
    var g = 1 / (Math.sqrt(sum / n) * Math.SQRT2);
    for (i = 0; i < n; i++) { y[i] *= g; if (Math.abs(y[i]) > pk) pk = Math.abs(y[i]); }
    var buf = ctx.createBuffer(1, n, sr); buf.getChannelData(0).set(y);
    var out = { buf: buf, max: Math.floor(-20 * Math.log(pk) / Math.LN10 - 0.2) };
    noiseCache.push({ ctx: ctx, kind: kind, out: out });
    return out;
  }
  /* "A minor", "La minore", "A-Moll", "A小调", "Aマイナー": German joins the note and the mode with a hyphen, Chinese and Japanese with nothing */
  function keyLabel(note, word) { return note + (PAGE_LANG === "de" ? "-" : PAGE_LANG === "zh" || PAGE_LANG === "ja" ? "" : " ") + word; }
  var KEYS = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"];
  var FLAT = { "C#": "D♭", "D#": "E♭", "F#": "G♭", "G#": "A♭", "A#": "B♭" };
  var CAM_MAJ = { 0: "8B", 7: "9B", 2: "10B", 9: "11B", 4: "12B", 11: "1B", 6: "2B", 1: "3B", 8: "4B", 3: "5B", 10: "6B", 5: "7B" };
  var CAM_MIN = { 9: "8A", 4: "9A", 11: "10A", 6: "11A", 1: "12A", 8: "1A", 3: "2A", 10: "3A", 5: "4A", 0: "5A", 7: "6A", 2: "7A" };

  window.APT = { t: t, num: num, tag: tag, pitch: pitch, fmt: fmt, fmtSigned: fmtSigned, fmtTime: fmtTime, canvas: canvas, COL: COL, dropzone: dropzone, isAudio: isAudio, PLATFORMS: PLATFORMS, platformGain: platformGain, dsp: dsp, copy: copy, noise: noise, keyLabel: keyLabel, KEYS: KEYS, FLAT: FLAT, CAM_MAJ: CAM_MAJ, CAM_MIN: CAM_MIN };
})();
