/* dB calculator: decibels and ratios, sum of levels, dBu / dBV / volts, level over distance */
(function () {
  "use strict";
  var A = window.APT, d = document, root = d.getElementById("db");
  if (!root || !A) return;
  var $ = function (s) { return root.querySelector(s); };
  var $$ = function (s) { return Array.prototype.slice.call(root.querySelectorAll(s)); };
  var LANG = (d.documentElement.lang || "en").slice(0, 2), LOC = ({ it: "it-IT", de: "de-DE", es: "es-ES", pt: "pt-BR", zh: "zh-CN", ja: "ja-JP" })[LANG] || "en-US";
  function nf(v, dg) { return new Intl.NumberFormat(LOC, { maximumFractionDigits: dg, minimumFractionDigits: dg, useGrouping: false }).format(v); }
  function nfx(v, dg) { return new Intl.NumberFormat(LOC, { maximumFractionDigits: dg, useGrouping: false }).format(v); }
  function signed(v, dg) { var s = nf(Math.abs(v), dg), z = parseFloat(Math.abs(v).toFixed(dg)) === 0; return (z ? "" : v < 0 ? "−" : "+") + s; }
  function minus(v, dg) { var z = parseFloat(Math.abs(v).toFixed(dg)) === 0; return (v < 0 && !z ? "−" : "") + nf(Math.abs(v), dg); }
  var log10 = function (x) { return Math.log(x) / Math.LN10; };
  function num(el) { var v = parseFloat(el.value); return isFinite(v) ? v : NaN; }
  /* value for a number field: four significant figures, never exponent notation for ordinary sizes */
  function field(v) {
    if (!isFinite(v)) return "";
    if (v === 0) return "0";
    var a = Math.abs(v);
    if (a >= 1e-4 && a < 1e7) return String(parseFloat(v.toPrecision(4)));
    return v.toExponential(3);
  }
  function dbField(v) { return isFinite(v) ? String(Math.round(v * 100) / 100) : ""; }
  function pct(x) { return x >= 100 ? nf(x, 0) : x >= 10 ? nf(x, 1) : x >= 0.1 ? nf(x, 2) : nf(x, 4); }

  /* ---- decibels and ratios ---- */
  var R = { db: $("[data-r=db]"), amp: $("[data-r=amp]"), pow: $("[data-r=pow]") };
  function ratio(from) {
    var db;
    if (from === "amp") { var a = num(R.amp); db = a > 0 ? 20 * log10(a) : NaN; }
    else if (from === "pow") { var p = num(R.pow); db = p > 0 ? 10 * log10(p) : NaN; }
    else db = num(R.db);
    if (!isFinite(db)) { $("[data-r-out]").textContent = ""; return; }
    var amp = Math.pow(10, db / 20), pow = Math.pow(10, db / 10);
    if (from !== "db") R.db.value = dbField(db);
    if (from !== "amp") R.amp.value = field(amp);
    if (from !== "pow") R.pow.value = field(pow);
    $("[data-r-out]").textContent = minus(db, 2) + " dB: " + A.t("ratio_out", { a: pct(amp * 100), p: pct(pow * 100) });
  }
  Object.keys(R).forEach(function (k) { R[k].addEventListener("input", function () { ratio(k); }); });

  /* ---- sum of levels ---- */
  var rows = $("[data-sum-rows]"), START = [80, 80];
  function addRow(v) {
    var n = rows.children.length + 1; if (n > 8) return;
    var lab = d.createElement("label"); lab.className = "gfield";
    lab.innerHTML = "<span>" + A.t("src", { n: n }) + "</span><input type=\"number\" step=\"any\" inputmode=\"decimal\" value=\"" + v + "\" style=\"width:120px\">";
    rows.appendChild(lab);
  }
  function sum() {
    var p = 0, a = 0, k = 0;
    $$("[data-sum-rows] input").forEach(function (el) { var v = num(el); if (isFinite(v)) { p += Math.pow(10, v / 10); a += Math.pow(10, v / 20); k++; } });
    $("[data-sum-inc]").textContent = k ? minus(10 * log10(p), 1) : "—";
    $("[data-sum-coh]").textContent = k ? minus(20 * log10(a), 1) : "—";
    $("[data-sum-add]").disabled = rows.children.length >= 8; $("[data-sum-del]").disabled = rows.children.length <= 2;
  }
  START.forEach(addRow);
  rows.addEventListener("input", sum);
  $("[data-sum-add]").addEventListener("click", function () { var last = rows.lastElementChild.querySelector("input"); addRow(isFinite(num(last)) ? num(last) : 80); sum(); });
  $("[data-sum-del]").addEventListener("click", function () { if (rows.children.length > 2) rows.removeChild(rows.lastElementChild); sum(); });

  /* ---- dBu, dBV, volts: 0 dBu is 0.7746 V RMS (1 mW into 600 ohms), 0 dBV is 1 V RMS ---- */
  var V0 = Math.sqrt(0.6), V = { dbu: $("[data-v=dbu]"), dbv: $("[data-v=dbv]"), volt: $("[data-v=volt]") };
  function volts(from) {
    var x = num(V[from]), v;
    if (from === "dbu") v = V0 * Math.pow(10, x / 20); else if (from === "dbv") v = Math.pow(10, x / 20); else v = x;
    if (!isFinite(v) || v <= 0) return;
    if (from !== "dbu") V.dbu.value = dbField(20 * log10(v / V0));
    if (from !== "dbv") V.dbv.value = dbField(20 * log10(v));
    if (from !== "volt") V.volt.value = field(v);
  }
  Object.keys(V).forEach(function (k) { V[k].addEventListener("input", function () { volts(k); }); });
  $$("[data-v-set]").forEach(function (b) { b.addEventListener("click", function () { var p = b.getAttribute("data-v-set").split(":"); V[p[0]].value = p[1]; volts(p[0]); }); });

  /* ---- level and distance: inverse square law ---- */
  var D = { l1: $("[data-d=l1]"), d1: $("[data-d=d1]"), d2: $("[data-d=d2]") };
  function dist() {
    var l1 = num(D.l1), d1 = num(D.d1), d2 = num(D.d2), out = $("[data-d-out]");
    if (!isFinite(l1) || !(d1 > 0) || !(d2 > 0)) { out.textContent = ""; return; }
    var c = -20 * log10(d2 / d1);
    out.textContent = A.t("dist_out", { l: minus(l1 + c, 1), d: nfx(d2, 2), c: signed(c, 1) });
  }
  Object.keys(D).forEach(function (k) { D[k].addEventListener("input", dist); });

  ratio("db"); sum(); volts("dbu"); dist();
})();
