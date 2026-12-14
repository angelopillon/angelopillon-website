/* Audio file size and bitrate calculator */
(function () {
  "use strict";
  var A = window.APT, d = document, root = d.getElementById("filesize");
  if (!root || !A) return;
  var $ = function (s) { return root.querySelector(s); };
  var LANG = (d.documentElement.lang || "en").slice(0, 2);
  var LOC = ({ it: "it-IT", de: "de-DE", es: "es-ES", pt: "pt-BR", zh: "zh-CN", ja: "ja-JP" })[LANG] || "en-US";
  function nf(v, dg) { return new Intl.NumberFormat(LOC, { maximumFractionDigits: dg, minimumFractionDigits: dg }).format(v); }
  function size(bytes) {
    if (bytes >= 1e9) return nf(bytes / 1e9, 2) + " GB";
    if (bytes >= 1e6) return nf(bytes / 1e6, 1) + " MB";
    return nf(bytes / 1e3, 0) + " kB";
  }
  function sizeWin(bytes) {
    if (bytes >= 1073741824) return nf(bytes / 1073741824, 2) + " GB";
    if (bytes >= 1048576) return nf(bytes / 1048576, 1) + " MB";
    return nf(bytes / 1024, 0) + " KB";
  }
  function kbps(bps) { return nf(bps / 1000, 0) + " kbps"; }
  function dur(s) {
    var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), sec = Math.round(s % 60);
    if (sec === 60) { sec = 0; m++; }
    return h ? h + " h " + m + " min" : m + " min" + (sec ? " " + sec + " s" : "");
  }
  var FLAC_LO = 0.5, FLAC_HI = 0.7, FLAC_MID = 0.6;
  function bitsPerSec(o) {
    if (o.fmt === "mp3" || o.fmt === "aac") return o.br * 1000;
    var pcm = o.sr * o.bits * o.ch;
    return o.fmt === "flac" ? pcm * FLAC_MID : pcm;
  }
  function label(o) {
    var sr = nf(o.sr / 1000, o.sr % 1000 ? 1 : 0);
    if (o.fmt === "mp3") return "MP3 " + o.br + " kbps";
    if (o.fmt === "aac") return "AAC " + o.br + " kbps";
    return (o.fmt === "flac" ? "FLAC " : "WAV ") + (o.bits === 32 ? "32f" : o.bits) + "/" + sr;
  }
  function read() {
    var fmt = $("[data-fmt]").value;
    var s = Math.max(0, (parseFloat($("[data-min]").value) || 0) * 60 + (parseFloat($("[data-sec]").value) || 0));
    return { fmt: fmt, sr: +$("[data-sr]").value, bits: +$("[data-bits]").value, ch: +$("[data-ch]").value, br: +$("[data-br]").value, s: s };
  }
  function render() {
    var o = read(), lossy = o.fmt === "mp3" || o.fmt === "aac";
    root.querySelectorAll("[data-pcm-only]").forEach(function (el) { el.hidden = lossy; });
    root.querySelectorAll("[data-lossy-only]").forEach(function (el) { el.hidden = !lossy; });
    var bps = bitsPerSec(o), bytes = bps / 8 * o.s;
    var sz = size(bytes).split(" "), pm = size(bps / 8 * 60).split(" ");
    $("[data-size]").textContent = (o.fmt === "flac" ? "≈ " : "") + sz[0];
    $("[data-size-u]").textContent = sz[1];
    $("[data-win]").textContent = A.t("win", { v: sizeWin(bytes) });
    $("[data-rate]").textContent = (o.fmt === "flac" ? "≈ " : "") + nf(bps / 1000, 0);
    $("[data-permin]").textContent = pm[0];
    $("[data-permin-u]").textContent = pm[1];
    var note = "";
    if (o.fmt === "flac") { var pcm = o.sr * o.bits * o.ch / 8 * o.s; note = A.t("flacRange", { a: size(pcm * FLAC_LO), b: size(pcm * FLAC_HI) }); }
    if (o.fmt === "pcm" && bytes > 4294967295) note = A.t("over4");
    $("[data-note]").textContent = note;
    var ch = o.ch;
    var cmp = [
      { fmt: "pcm", sr: 44100, bits: 16, ch: ch }, { fmt: "pcm", sr: 44100, bits: 24, ch: ch }, { fmt: "pcm", sr: 48000, bits: 24, ch: ch },
      { fmt: "pcm", sr: 48000, bits: 32, ch: ch }, { fmt: "pcm", sr: 96000, bits: 24, ch: ch }, { fmt: "flac", sr: 48000, bits: 24, ch: ch },
      { fmt: "mp3", br: 320 }, { fmt: "aac", br: 256 }
    ];
    $("[data-cmp]").innerHTML = cmp.map(function (c) {
      var b = bitsPerSec(c), same = c.fmt === o.fmt && (lossy ? c.br === o.br : c.sr === o.sr && c.bits === o.bits);
      return "<tr" + (same ? " class=\"is-hi\"" : "") + "><td>" + label(c) + "</td><td class=\"r\">" + (c.fmt === "flac" ? "≈ " : "") + size(b / 8 * o.s) + "</td><td class=\"r\">" + kbps(b) + "</td></tr>";
    }).join("");
    var gb = parseFloat($("[data-space]").value) || 0;
    $("[data-fits]").textContent = bps > 0 && gb > 0 ? A.t("fits", { m: dur(gb * 1e9 * 8 / bps) }) : "";
  }
  root.addEventListener("input", render);
  root.addEventListener("change", render);
  render();
})();
