/* Streaming royalties calculator: recording royalties per platform, and the streams needed for a target.
   Default rates: average payout per 1,000 streams to independent artists in 2024 (Duetti). */
(function () {
  "use strict";
  var A = window.APT, d = document, root = d.getElementById("royalties");
  if (!root || !A) return;
  var $ = function (s) { return root.querySelector(s); };
  var LANG = (d.documentElement.lang || "en").slice(0, 2);
  var LOC = ({ it: "it-IT", de: "de-DE", es: "es-ES", pt: "pt-BR", zh: "zh-CN", ja: "ja-JP" })[LANG] || "en-US";
  var money = new Intl.NumberFormat(LOC, { style: "currency", currency: "USD", currencyDisplay: "narrowSymbol", maximumFractionDigits: 2, minimumFractionDigits: 2 });
  var money4 = new Intl.NumberFormat(LOC, { style: "currency", currency: "USD", currencyDisplay: "narrowSymbol", maximumFractionDigits: 4, minimumFractionDigits: 4 });
  var int = new Intl.NumberFormat(LOC, { maximumFractionDigits: 0 });
  var P = [
    { id: "spotify", name: "Spotify", rate: 3.0, typical: 70000 },
    { id: "apple", name: "Apple Music", rate: 6.2, typical: 10000 },
    { id: "youtube", name: "YouTube Music", rate: 4.8, typical: 8000 },
    { id: "amazon", name: "Amazon Music", rate: 8.8, typical: 7000 },
    { id: "tidal", name: "Tidal", rate: 6.8, typical: 2000 },
    { id: "deezer", name: "Deezer", rate: 4.8, typical: 3000 }
  ];
  var tb = $("[data-rows]");
  tb.innerHTML = P.map(function (p) {
    return "<tr><td>" + p.name + "</td>" +
      "<td class=\"r\"><input type=\"number\" min=\"0\" step=\"100\" value=\"" + p.typical + "\" data-s=\"" + p.id + "\" aria-label=\"" + p.name + " " + A.t("th_streams") + "\" class=\"ginput\" style=\"width:120px;text-align:right\"></td>" +
      "<td class=\"r\"><input type=\"number\" min=\"0\" step=\"0.1\" value=\"" + p.rate.toFixed(2) + "\" data-r=\"" + p.id + "\" aria-label=\"" + p.name + " " + A.t("th_rate") + "\" class=\"ginput\" style=\"width:90px;text-align:right\"></td>" +
      "<td class=\"r\" data-e=\"" + p.id + "\">—</td></tr>";
  }).join("");
  function val(el) { var v = parseFloat(el.value); return isFinite(v) && v > 0 ? v : 0; }
  function read() {
    return P.map(function (p) {
      return { p: p, s: val(tb.querySelector("[data-s=" + p.id + "]")), r: val(tb.querySelector("[data-r=" + p.id + "]")) };
    });
  }
  function render() {
    var rows = read(), single = $("[data-single]").checked;
    var share = Math.min(100, val($("[data-share]")));
    var total = 0, gross = 0, below = false;
    rows.forEach(function (x) {
      var e = x.s * x.r / 1000;
      if (single && x.p.id === "spotify" && x.s > 0 && x.s < 1000) { e = 0; below = true; }
      total += x.s; gross += e;
      tb.querySelector("[data-e=" + x.p.id + "]").textContent = x.s ? money.format(e) : "—";
    });
    var yours = gross * (1 - share / 100);
    var avg = total ? gross / total * 1000 : 0;
    $("[data-gross]").textContent = money.format(gross);
    $("[data-total]").textContent = int.format(total);
    $("[data-yours]").textContent = money.format(yours);
        $("[data-avg]").textContent = money.format(avg);
    $("[data-per]").textContent = money4.format(avg / 1000);
    $("[data-threshold]").hidden = !below;
    $("[data-summary]").textContent = share ? A.t("summary", { s: int.format(total), g: money.format(gross), y: money.format(yours), p: int.format(share) })
      : A.t("summaryAll", { s: int.format(total), g: money.format(gross) });
    /* target */
    var target = val($("[data-target]"));
    var keep = 1 - share / 100;
    var sp = rows[0].r, needSp = sp && keep ? target / keep / (sp / 1000) : Infinity;
    var needMix = avg && keep ? target / keep / (avg / 1000) : Infinity;
    if (single && needSp < 1000) needSp = 1000;
    $("[data-need]").innerHTML =
      "<tr><td>" + A.t("needSpotify") + "</td><td class=\"r\">" + (isFinite(needSp) ? int.format(Math.ceil(needSp)) + " " + A.t("streamsUnit") : "—") + "</td></tr>" +
      "<tr><td>" + A.t("needMix") + "</td><td class=\"r\">" + (isFinite(needMix) ? int.format(Math.ceil(needMix)) + " " + A.t("streamsUnit") : "—") + "</td></tr>";
  }
  root.addEventListener("input", render);
  root.addEventListener("change", render);
  $("[data-reset]").addEventListener("click", function () {
    P.forEach(function (p) { tb.querySelector("[data-s=" + p.id + "]").value = p.typical; tb.querySelector("[data-r=" + p.id + "]").value = p.rate.toFixed(2); });
    render();
  });
  $("[data-clear]").addEventListener("click", function () {
    P.forEach(function (p) { tb.querySelector("[data-s=" + p.id + "]").value = 0; });
    render();
  });
  render();
})();
