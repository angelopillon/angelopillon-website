/* Key and BPM finder: key, Camelot code and tempo of a track, analysed in the browser */
(function () {
  "use strict";
  var A = window.APT, d = document, root = d.getElementById("keybpm");
  if (!root || !A) return;
  var $ = function (s) { return root.querySelector(s); };
  var state = $("[data-state-text]"), out = $("[data-out]");
  var LANG = (d.documentElement.lang || "en").slice(0, 2), COMMA = LANG === "it" || LANG === "de";
  var R = null, NAME = "";
  function say(s, err) { if (state) { state.lastChild.textContent = " " + s; state.classList.toggle("is-err", !!err); } }
  function num(v, dg) { var s = v.toFixed(dg == null ? 1 : dg); return COMMA ? s.replace(".", ",") : s; }
  function keyName(root12, minor) {
    var n = A.t(minor ? "notes_min" : "notes_maj");
    return A.keyLabel(Array.isArray(n) ? n[root12] : A.KEYS[root12], A.t(minor ? "min" : "maj"));
  }
  /* Camelot code -> key */
  var FROM = {};
  Object.keys(A.CAM_MIN).forEach(function (r) { FROM[A.CAM_MIN[r]] = { root: +r, minor: true }; });
  Object.keys(A.CAM_MAJ).forEach(function (r) { FROM[A.CAM_MAJ[r]] = { root: +r, minor: false }; });
  function neighbours(code) {
    var n = parseInt(code, 10), l = code.slice(-1), o = l === "A" ? "B" : "A";
    var up = n % 12 + 1, dn = (n + 10) % 12 + 1;
    return [code, dn + l, up + l, n + o];
  }
  function show() {
    if (!R) return;
    var k = R.key, minor = k && k.mode === "minor";
    out.hidden = false;
    $("[data-key]").textContent = k ? keyName(k.root, minor) : "—";
    $("[data-rel]").textContent = k ? keyName(minor ? (k.root + 3) % 12 : (k.root + 9) % 12, !minor) : "—";
    $("[data-cam]").textContent = k ? k.cam : "—";
    $("[data-conf]").textContent = k ? A.t("conf") + ": " + A.t("conf_" + k.conf) : "";
    if (R.bpm) {
      $("[data-bpm]").textContent = num(R.bpm, 1);
      $("[data-hd]").textContent = A.t("halfdouble", { h: num(R.bpm / 2, 1), d: num(R.bpm * 2, 1) });
    } else {
      $("[data-bpm]").textContent = "—";
      $("[data-hd]").textContent = R.dur <= 15 ? A.t("tooShort") : A.t("noTempo");
    }
    $("[data-note]").textContent = k && k.conf === "Low" ? A.t("lowNote") : "";
    var wheel = $("[data-wheel]"), delay = $("[data-delay]");
    /* the two links open the wheel and the delay calculator of this page's language (addresses come with the page strings) */
    if (k) { wheel.href = A.t("wheel_href") + "?key=" + k.cam; wheel.hidden = false; } else wheel.hidden = true;
    if (R.bpm) { delay.href = A.t("delay_href") + "?bpm=" + R.bpm.toFixed(1); delay.hidden = false; } else delay.hidden = true;
    var tb = $("[data-compat]");
    tb.innerHTML = k ? neighbours(k.cam).map(function (c, i) {
      var f = FROM[c];
      return "<tr" + (i === 0 ? " class=\"is-hi\"" : "") + "><td>" + c + "</td><td>" + (f ? keyName(f.root, f.minor) : "") + "</td></tr>";
    }).join("") : "";
  }
  A.dropzone($("[data-drop]"), function (file) {
    if (!A.isAudio(file)) { say(A.t("notAudio"), true); return; }
    say(A.t("decoding"));
    A.dsp().then(function (D) {
      return D.decode(file, function () {}).then(function (b) {
        return D.analyze(b, function (txt, p) { say(A.t("busy", { p: Math.round(p * 100) })); });
      });
    }).then(function (res) {
      R = res; NAME = file.name;
      say(A.t("done", { name: file.name }));
      show();
    }).catch(function () { say(A.t("error"), true); });
  });
  $("[data-copy]").addEventListener("click", function () {
    if (!R) return;
    var k = R.key;
    var txt = NAME + ": " + (k ? keyName(k.root, k.mode === "minor") + " (" + k.cam + ")" : "—") + ", " + (R.bpm ? num(R.bpm, 1) + " BPM" : "—");
    A.copy(txt);
  });
})();
