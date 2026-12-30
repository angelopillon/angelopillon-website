/* angelopillon.com — core behaviour (no dependencies) */
(function () {
  "use strict";
  var d = document, root = d.documentElement, body = d.body;
  function store(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function recall(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function $(s, c) { return (c || d).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); }

  /* ---------- toast ---------- */
  var toastEl = null, toastT = null;
  function toast(msg) {
    if (!toastEl) { toastEl = d.createElement("div"); toastEl.className = "toast"; toastEl.setAttribute("role", "status"); body.appendChild(toastEl); }
    toastEl.textContent = msg; toastEl.hidden = false;
    clearTimeout(toastT); toastT = setTimeout(function () { toastEl.hidden = true; }, 2200);
  }
  window.APtoast = toast;

  /* ---------- pictures ----------
     Article pictures pass through the image service of the host. Right after a new version goes online the first request
     can fail: the picture is asked again, twice at most. Until it arrives its tile stays plain, never a broken icon. */
  function again(i) {
    var n = +(i.getAttribute("data-try") || 0);
    i.style.visibility = "hidden";
    if (n > 1) return;
    setTimeout(function () {
      var c = i.cloneNode(false);
      c.setAttribute("data-try", n + 1); c.style.visibility = "";
      if (i.parentNode) i.parentNode.replaceChild(c, i);
    }, 700 + 1800 * n);
  }
  function mine(i) { return i.tagName === "IMG" && (i.getAttribute("src") || "").indexOf("/.netlify/images") === 0; }
  d.addEventListener("error", function (e) { if (mine(e.target)) again(e.target); }, true);
  $$("img").forEach(function (i) { if (mine(i) && i.complete && !i.naturalWidth && i.loading !== "lazy") again(i); });

  /* ---------- mobile menu ---------- */
  var menuBtn = $(".menu-btn");
  function closeMenu() { body.classList.remove("menu-open"); if (menuBtn) menuBtn.setAttribute("aria-expanded", "false"); if (window.APLenis) window.APLenis.start(); }
  if (menuBtn) {
    menuBtn.addEventListener("click", function () {
      var open = body.classList.toggle("menu-open");
      if (window.APLenis) { if (open) window.APLenis.stop(); else window.APLenis.start(); }
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    $$(".nav a").forEach(function (a) { a.addEventListener("click", closeMenu); });
    d.addEventListener("keydown", function (e) { if (e.key === "Escape") closeMenu(); });
  }
  d.addEventListener("click", function (e) {
    $$("details.lang[open]").forEach(function (det) { if (!det.contains(e.target)) det.removeAttribute("open"); });
  });

  /* ---------- consent + analytics (GA4, Consent Mode v2) ----------
     One banner only: Google's certified consent message (IAB TCF) asks on every page.
     GA4 loads only after that choice allows it (TCF purpose 1), or where no choice is required. */
  var GA = root.getAttribute("data-ga");
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  window.gtag("consent", "default", { ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied", analytics_storage: "denied", wait_for_update: 500 });
  function loadAnalytics() {
    if (!GA || window.__ga4) return;
    window.__ga4 = true;
    window.gtag("js", new Date());
    window.gtag("config", GA, { anonymize_ip: true, allow_google_signals: false, allow_ad_personalization_signals: false });
    var s = d.createElement("script");
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(GA);
    s.async = true;
    d.head.appendChild(s);
  }
  function onTcf(tc, ok) {
    if (!ok || !tc) return;
    if (tc.gdprApplies === false) {
      window.__apGdpr = false;
      window.gtag("consent", "update", { analytics_storage: "granted" });
      loadAnalytics();
      return;
    }
    window.__apGdpr = true;
    if (tc.eventStatus !== "tcloaded" && tc.eventStatus !== "useractioncomplete") return;
    var p = (tc.purpose && tc.purpose.consents) || {};
    if (p[1]) { window.gtag("consent", "update", { analytics_storage: "granted" }); loadAnalytics(); }
    else window.gtag("consent", "update", { analytics_storage: "denied" });
  }
  if (GA) {
    var tries = 0;
    (function waitTcf() {
      if (typeof window.__tcfapi === "function") { window.__tcfapi("addEventListener", 2, onTcf); return; }
      if (++tries < 40) setTimeout(waitTcf, 250);
    })();
  }
  $$("[data-consent-open]").forEach(function (b) {
    b.addEventListener("click", function () {
      if (window.__apGdpr === false) { toast(b.getAttribute("data-consent-none") || ""); return; }
      window.googlefc = window.googlefc || {};
      window.googlefc.callbackQueue = window.googlefc.callbackQueue || [];
      window.googlefc.callbackQueue.push({ CONSENT_DATA_READY: function () { window.googlefc.showRevocationMessage(); } });
    });
  });

  /* ---------- table of contents starts folded on small screens ---------- */
  var tocD = $(".toc details");
  if (tocD && window.matchMedia && matchMedia("(max-width:1040px)").matches) tocD.removeAttribute("open");

  /* ---------- article: progress, TOC scrollspy, share ---------- */
  var prog = $(".progress"), art = $("article .prose");
  if (prog && art) {
    var ticking = false;
    var upd = function () {
      var r = art.getBoundingClientRect(), h = r.height - innerHeight * 0.6;
      var p = h > 0 ? Math.min(1, Math.max(0, -r.top / h)) : 0;
      prog.style.transform = "scaleX(" + p.toFixed(4) + ")";
      ticking = false;
    };
    addEventListener("scroll", function () { if (!ticking) { ticking = true; requestAnimationFrame(upd); } }, { passive: true });
    upd();
  }
  var tocLinks = $$(".toc a[href^='#']");
  if (tocLinks.length && "IntersectionObserver" in window) {
    var map = {};
    tocLinks.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });
    var heads = Object.keys(map).map(function (id) { return d.getElementById(id); }).filter(Boolean);
    var active = null;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          if (active) active.classList.remove("is-active");
          active = map[en.target.id]; if (active) active.classList.add("is-active");
        }
      });
    }, { rootMargin: "-20% 0px -70% 0px" });
    heads.forEach(function (h) { io.observe(h); });
  }
  $$("[data-share='copy']").forEach(function (b) {
    b.addEventListener("click", function () {
      var url = location.href.split("#")[0];
      var done = function () { toast(b.getAttribute("data-done") || "Link copied"); };
      if (navigator.clipboard) navigator.clipboard.writeText(url).then(done, function () { prompt("", url); });
      else { prompt("", url); }
    });
  });
  $$("[data-share='native']").forEach(function (b) {
    if (!navigator.share) { b.remove(); return; }
    b.addEventListener("click", function () { navigator.share({ title: d.title, url: location.href.split("#")[0] }).catch(function () {}); });
  });

  /* ---------- hub: search + category filter ---------- */
  var hub = $("[data-hub]");
  if (hub) {
    var q = $("[data-hub-search]", hub), chips = $$("[data-filter]", hub), rows = $$("[data-row]", hub);
    var empty = $(".hub-empty", hub), count = $(".hub-count", hub), more = $("[data-hub-more]", hub), cat = "all";
    /* every article is in the page; they are shown a page at a time, so the list never runs for metres on a phone */
    var PAGE = parseInt(hub.getAttribute("data-page"), 10) || 1e6, limit = PAGE;
    var norm = function (s) { return (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); };
    var texts = rows.map(function (r) { return norm(r.getAttribute("data-text")); });
    var apply = function (keep) {
      var term = norm(q && q.value).trim(), found = 0;
      if (keep !== true) limit = PAGE;
      rows.forEach(function (r, i) {
        var ok = (cat === "all" || (r.getAttribute("data-cat") || "").split(" ").indexOf(cat) >= 0) && (!term || texts[i].indexOf(term) >= 0);
        if (ok) found++;
        r.hidden = !ok || found > limit;
      });
      if (empty) empty.hidden = found > 0;
      if (more) more.hidden = found <= limit;
      if (count) count.textContent = (count.getAttribute("data-tpl") || "{n}").replace("{n}", found);
    };
    if (more) more.addEventListener("click", function () {
      var from = limit; limit += PAGE; apply(true);
      var next = rows.filter(function (r) { return !r.hidden; })[from]; if (next) next.focus({ preventScroll: true });
    });
    if (q) q.addEventListener("input", apply);
    chips.forEach(function (c) {
      c.addEventListener("click", function () {
        cat = c.getAttribute("data-filter");
        chips.forEach(function (x) { x.setAttribute("aria-pressed", x === c ? "true" : "false"); });
        apply();
      });
    });
    var params = new URLSearchParams(location.search);
    if (params.get("q") && q) q.value = params.get("q");
    apply();
  }

  /* what happens on the page, for Analytics (only when the visitor accepted statistics) */
  var tell = function (name, data) { try { window.gtag("event", name, data || {}); } catch (e) {} };
  var place = function (el) { var s = el.closest("section[id], header, footer, aside"); return s ? s.id || s.className.split(" ")[0] : "page"; };

  /* ---------- the form: it shows the list price while it is filled in (Netlify Forms) ---------- */
  var form = $("#contact-form");
  if (form) {
    var kinds = $$("input[name=service]", form), text = $("textarea[name=message]", form), link = $("input[name=files]", form), status = $(".form-status", form);
    var nEl = $("[data-n]", form), sumEl = $("[data-sum]", form), timeEl = $("[data-time]", form), saveEl = $("[data-save]", form), n = 1, total = 0;
    var picked = function () { return kinds.filter(function (r) { return r.checked; })[0] || kinds[0]; };
    var money = function (v) { return "$" + v.toLocaleString("en-US"); };
    var tally = function () {
      var k = picked(), p = parseInt(k.getAttribute("data-price"), 10) || 0, pack = (k.getAttribute("data-pack") || "").split(":"), full = p * n, label;
      total = full;
      if (pack.length === 2) { var size = parseInt(pack[0], 10); total = Math.floor(n / size) * parseInt(pack[1], 10) + (n % size) * p; }
      label = !p || n === 1 ? k.getAttribute("data-label") : form.getAttribute("data-fmt").replace("${p}", money(total));
      nEl.textContent = n; sumEl.textContent = label;
      saveEl.textContent = total < full ? form.getAttribute("data-save").replace("{p}", money(full - total)) : "";
      timeEl.textContent = n === 1 || !p ? k.getAttribute("data-when") : form.getAttribute("data-multi");
      form.elements.tracks.value = n; form.elements.estimate.value = label;
    };
    /* a service can be chosen by its name (the buttons of the price list) or by its key (links from other pages) */
    var choose = function (want) {
      var k = kinds.filter(function (r) { return r.value === want || r.getAttribute("data-k") === want; })[0];
      if (k) { k.checked = true; tally(); }
    };
    /* a first line for the message: it never covers what the visitor has written */
    var note = function (t) { if (text && t && (!text.value.trim() || text.value === text.getAttribute("data-note"))) { text.value = t; text.setAttribute("data-note", t); } };
    kinds.forEach(function (r) { r.addEventListener("change", function () { tally(); tell("select_service", { service: r.value }); }); });
    $("[data-minus]", form).addEventListener("click", function () { n = Math.max(1, n - 1); tally(); });
    $("[data-plus]", form).addEventListener("click", function () { n = Math.min(30, n + 1); tally(); });
    $$("[data-svc]").forEach(function (a) {
      a.addEventListener("click", function () {
        choose(a.getAttribute("data-svc"));
        var like = a.getAttribute("data-like"), t = like && $(".ab [data-track][aria-pressed=true]");
        if (t) note(like.replace("{t}", t.getAttribute("data-title")));
        if (a.hasAttribute("data-msg")) note(a.getAttribute("data-msg"));
      });
    });
    /* coming from a page that asks for one service (?s=prod), or from a tool or an article that has already said what is needed */
    var want = (location.search.match(/[?&]s=([a-z]+)/) || [])[1];
    if (want) choose(want);
    try {
      var go = JSON.parse(sessionStorage.getItem("ap-go") || "null"); sessionStorage.removeItem("ap-go");
      if (go) { if (go.k) choose(go.k); if (go.m) note(go.m); }
    } catch (e) {}
    tally();
    /* a link pasted without https:// is still a link */
    var fixLink = function () {
      if (!link) return;
      var v = link.value.trim();
      if (v && !/^[a-z][a-z0-9+.-]*:\/\//i.test(v)) v = "https://" + v.replace(/^\/+/, "");
      link.value = v;
    };
    if (link) link.addEventListener("blur", fixLink);
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      fixLink();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var btn = $("button[type=submit]", form);
      btn.disabled = true;
      status.className = "form-status"; status.textContent = form.getAttribute("data-busy") || "Sending…";
      var data = new URLSearchParams(new FormData(form)).toString();
      var lead = { form_name: "contact", service: picked().value, tracks: n, page_path: location.pathname };
      var mail = form.elements.email.value.trim();
      if (total) { lead.value = total; lead.currency = "USD"; }
      fetch(form.getAttribute("action") || "/", { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" }, body: data })
        .then(function (r) {
          if (!r.ok) throw new Error(r.status);
          status.textContent = form.getAttribute("data-ok").replace("{mail}", mail); status.className = "form-status is-ok"; form.reset(); n = 1; tally();
          tell("generate_lead", lead);
        })
        .catch(function () { status.innerHTML = form.getAttribute("data-err"); status.className = "form-status is-err"; })
        .finally(function () { btn.disabled = false; });
    });
  }
  /* every button that leads to the form: from where it was pressed, and what it carries to the form of another page */
  d.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href$="#contact"]');
    if (!a) return;
    tell("cta_click", { place: place(a), label: a.textContent.trim().slice(0, 60), page_path: location.pathname });
    if (a.hasAttribute("data-go") || a.hasAttribute("data-note")) { try { sessionStorage.setItem("ap-go", JSON.stringify({ k: a.getAttribute("data-go") || "", m: a.getAttribute("data-note") || "" })); } catch (x) {} }
  });

  /* ---------- the strip of reviews: two arrows for who has a mouse ---------- */
  $$(".voices").forEach(function (v) {
    var strip = $(".voices__strip", v), go = $$("[data-step]", v);
    if (!strip || go.length < 2) return;
    var ends = function () {
      go[0].setAttribute("aria-disabled", strip.scrollLeft < 4 ? "true" : "false");
      go[1].setAttribute("aria-disabled", strip.scrollLeft > strip.scrollWidth - strip.clientWidth - 4 ? "true" : "false");
    };
    go.forEach(function (b) {
      b.addEventListener("click", function () {
        if (b.getAttribute("aria-disabled") === "true") return;
        strip.scrollBy({ left: strip.firstElementChild.getBoundingClientRect().width * b.getAttribute("data-step"), behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
      });
    });
    strip.addEventListener("scroll", ends, { passive: true }); window.addEventListener("resize", ends, { passive: true }); ends();
  });

  /* ---------- the reviews: on a phone a group starts with the first seven ---------- */
  $$(".quotes[data-more]").forEach(function (q) {
    var rest = $$(".quote", q).slice(7);
    if (!rest.length) return;
    var b = d.createElement("button");
    b.type = "button"; b.className = "btn btn--line quotes__more"; b.textContent = q.getAttribute("data-more").replace("{n}", rest.length);
    q.classList.add("is-short"); q.parentNode.insertBefore(b, q.nextSibling);
    b.addEventListener("click", function () { q.classList.remove("is-short"); b.remove(); rest[0].tabIndex = -1; rest[0].focus({ preventScroll: true }); });
  });

  /* ---------- year, service worker ---------- */
  $$("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
  // the old service worker is retired: remove any registration still alive in this browser
  if ("serviceWorker" in navigator && navigator.serviceWorker.getRegistrations) {
    navigator.serviceWorker.getRegistrations().then(function (rs) { rs.forEach(function (r) { r.unregister(); }); }).catch(function () {});
  }

  /* language menu: remember the choice, so the home stops redirecting by browser language or country */
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("details.lang a[hreflang]");
    if (!a) return;
    var code = a.getAttribute("hreflang"), y = "; path=/; max-age=31536000; SameSite=Lax";
    document.cookie = "nf_lang=" + code + y;
    document.cookie = "nf_country=" + (code === "it" ? "IT" : code === "de" ? "DE" : code === "es" ? "ES" : "US") + y;
  });
})();
