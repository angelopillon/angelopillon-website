/* Note frequency chart: every note from C0 to B8 in equal temperament, Hz to note and note to Hz, any A4 reference */
(function () {
  "use strict";
  var A = window.APT, d = document, root = d.getElementById("notes");
  if (!root || !A) return;
  var $ = function (s) { return root.querySelector(s); };
  var $$ = function (s) { return Array.prototype.slice.call(root.querySelectorAll(s)); };
  var LANG = (d.documentElement.lang || "en").slice(0, 2), LOC = ({ it: "it-IT", de: "de-DE", es: "es-ES", pt: "pt-BR", zh: "zh-CN", ja: "ja-JP" })[LANG] || "en-US";
  function nf(v, dg) { return new Intl.NumberFormat(LOC, { maximumFractionDigits: dg, minimumFractionDigits: dg, useGrouping: false }).format(v); }
  var INTL = { sharps: ["C", "C♯", "D", "D♯", "E", "F", "F♯", "G", "G♯", "A", "A♯", "B"], flats: ["C", "D♭", "D", "E♭", "E", "F", "G♭", "G", "A♭", "A", "B♭", "B"] };
  var S = { acc: "sharps", sel: 69 };
  var ctx = null, osc = null;
  var a4In = $("[data-a4]"), hzIn = $("[data-hz]"), nameSel = $("[data-n-name]"), octSel = $("[data-n-oct]"), midiIn = $("[data-n-midi]"), chart = $("[data-chart]");
  var LO = 12, HI = 119;   /* C0 to B8 */

  function ref() { var v = parseFloat(a4In.value); return isFinite(v) && v >= 400 && v <= 480 ? v : 440; }
  function freq(m) { return ref() * Math.pow(2, (m - 69) / 12); }
  function local() { var n = A.t(S.acc); return Array.isArray(n) ? n : INTL[S.acc]; }
  function pc(m) { return ((m % 12) + 12) % 12; }
  function oct(m) { return Math.floor(m / 12) - 1; }
  function name(m) { return local()[pc(m)] + oct(m); }
  /* Italian pages add the letter name that DAWs show next to the Italian one */
  function both(m) { var a = local()[pc(m)], b = INTL[S.acc][pc(m)]; return a === b ? a + oct(m) : a + oct(m) + " (" + b + oct(m) + ")"; }
  function shown(f) { return nf(f, f < 100 ? 2 : f < 1000 ? 1 : 0); }
  function centsText(c) { return c === 0 ? A.t("inTune") : (c > 0 ? "+" : "−") + Math.abs(c) + " " + A.t("cents"); }

  function build() {
    var names = local(), intl = INTL[S.acc], h = "", r, o, m;
    for (r = 0; r < 12; r++) {
      h += "<tr><th scope=\"row\">" + names[r] + (names[r] !== intl[r] ? "<small>" + intl[r] + "</small>" : "") + "</th>";
      for (o = 0; o <= 8; o++) { m = 12 * (o + 1) + r; h += "<td><button type=\"button\" data-m=\"" + m + "\" aria-pressed=\"" + (m === S.sel ? "true" : "false") + "\" aria-label=\"" + names[r] + o + "\">" + shown(freq(m)) + "</button></td>"; }
      h += "</tr>";
    }
    chart.innerHTML = h;
    var keep = nameSel.value;
    nameSel.innerHTML = names.map(function (n, i) { return "<option value=\"" + i + "\">" + n + (n !== intl[i] ? " (" + intl[i] + ")" : "") + "</option>"; }).join("");
    nameSel.value = keep === "" ? "9" : keep;
  }
  function fromHz() {
    var f = parseFloat(hzIn.value);
    if (!isFinite(f) || f <= 0) { $("[data-hz-note]").textContent = "—"; $("[data-hz-cents]").textContent = ""; $("[data-hz-midi]").textContent = "—"; $("[data-hz-exact]").textContent = ""; return; }
    var x = 69 + 12 * Math.log(f / ref()) / Math.LN2, m = Math.round(x), c = Math.round((x - m) * 100);
    $("[data-hz-note]").textContent = name(m);
    $("[data-hz-cents]").textContent = centsText(c);
    $("[data-hz-midi]").textContent = m >= 0 && m <= 127 ? m : "—";
    $("[data-hz-exact]").textContent = A.t("exact", { n: both(m), f: nf(freq(m), 2) });
  }
  function fromNote() {
    var m = S.sel, f = freq(m), wl = 343 / f;
    $("[data-n-freq]").textContent = nf(f, f < 1000 ? 2 : 1);
    $("[data-n-wl]").textContent = wl >= 1 ? nf(wl, 2) : nf(wl * 100, 1);
    $("[data-n-wl-u]").textContent = wl >= 1 ? "m" : "cm";
  }
  function select(m, from) {
    m = Math.min(HI, Math.max(LO, m)); S.sel = m;
    if (from !== "midi") midiIn.value = m;
    nameSel.value = String(pc(m)); octSel.value = String(oct(m));
    $$("[data-m]").forEach(function (b) { b.setAttribute("aria-pressed", +b.getAttribute("data-m") === m ? "true" : "false"); });
    fromNote();
  }
  function tone(f) {
    var AC = window.AudioContext || window.webkitAudioContext; if (!ctx) ctx = new AC();
    if (ctx.state === "suspended") ctx.resume();
    if (osc) { try { osc.stop(); } catch (e) {} }
    var vol = parseFloat($("[data-vol]").value) || 0.2, t = ctx.currentTime, g = ctx.createGain();
    osc = ctx.createOscillator(); osc.type = "sine"; osc.frequency.value = Math.min(f, ctx.sampleRate / 2 - 1);
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + 0.02); g.gain.setTargetAtTime(0, t + 0.9, 0.1);
    osc.connect(g); g.connect(ctx.destination); osc.start(t); osc.stop(t + 1.6);
  }

  chart.addEventListener("click", function (e) {
    var b = e.target.closest("[data-m]"); if (!b) return;
    var m = +b.getAttribute("data-m"), f = freq(m);
    select(m); hzIn.value = parseFloat(f.toFixed(f < 1000 ? 2 : 1)); fromHz(); tone(f);
  });
  hzIn.addEventListener("input", fromHz);
  nameSel.addEventListener("change", function () { select(12 * (parseInt(octSel.value, 10) + 1) + parseInt(nameSel.value, 10)); });
  octSel.addEventListener("change", function () { select(12 * (parseInt(octSel.value, 10) + 1) + parseInt(nameSel.value, 10)); });
  midiIn.addEventListener("input", function () { var m = parseInt(midiIn.value, 10); if (isFinite(m) && m >= LO && m <= HI) select(m, "midi"); });
  midiIn.addEventListener("change", function () { select(parseInt(midiIn.value, 10) || S.sel); });
  function refresh() {
    build(); select(S.sel); fromHz();
    $$("[data-a4-set]").forEach(function (b) { b.setAttribute("aria-pressed", parseFloat(b.getAttribute("data-a4-set")) === parseFloat(a4In.value) ? "true" : "false"); });
  }
  a4In.addEventListener("input", refresh);
  $$("[data-a4-set]").forEach(function (b) { b.addEventListener("click", function () { a4In.value = b.getAttribute("data-a4-set"); refresh(); }); });
  $$("[data-acc]").forEach(function (b) {
    b.addEventListener("click", function () {
      S.acc = b.getAttribute("data-acc");
      $$("[data-acc]").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      refresh();
    });
  });
  refresh();
  /* on a narrow screen the chart scrolls sideways: start with the selected note in view */
  (function () {
    var box = chart.closest(".table-scroll"), cell = chart.querySelector("[aria-pressed=\"true\"]");
    if (!box || !cell || box.scrollWidth <= box.clientWidth) return;
    var b = box.getBoundingClientRect(), c = cell.getBoundingClientRect();
    box.scrollLeft = Math.max(0, c.left - b.left - (box.clientWidth - c.width) / 2);
  })();
})();
