/* The opening of the home: a track gets mixed while you listen.
   The four bars start black (the track as it arrived) and turn to gold on the beat, one part of the sound at a time.
   The headline steps aside and tells what is happening. Every bar is also a switch. */
import { createStage } from "./stage.js";
import { createFlat } from "./flat.js";
import { clock, digits } from "./player.js";
const $ = (s, c) => c.querySelector(s), $$ = (s, c) => Array.from(c.querySelectorAll(s));
const ALL = [1, 1, 1, 1], NONE = [0, 0, 0, 0];

export function createOpening(el, engine, reduced) {
  const cfg = JSON.parse($("[data-open]", el).textContent), track = Object.assign({ parts: true }, cfg.track);
  const canvas = $("canvas", el), mark = $("[data-mark]", el), parts = $$("[data-part]", el), play = $("[data-play]", el), info = $("[data-info]", el), infoB = $("b", info), infoS = $("span", info), sw = $$("[data-v]", el);
  const deck = $(".stage__deck", el), live = $("[data-live-words]", el), word = $("[data-word]", live), note = $("[data-note]", live);
  let stage = null, visible = true, restore = 0, played = false, loadingT = 0, told = "";

  const mine = () => engine.track === track, on = () => mine() && engine.playing;
  const say = (lines, sub, gold, hold) => {
    clearTimeout(restore);
    word.innerHTML = ""; lines.forEach((l, i) => { const s = document.createElement("span"); s.textContent = l; if (gold === true || gold === i) s.className = "is-gold"; word.appendChild(s); if (i < lines.length - 1) word.appendChild(document.createTextNode(" ")); });
    note.textContent = sub || ""; live.hidden = false; live.classList.toggle("is-first", !el.classList.contains("is-telling")); el.classList.add("is-telling");
    live.classList.remove("is-in"); void live.offsetWidth; live.classList.add("is-in");
    if (hold) restore = setTimeout(rest, hold);
  };
  const rest = () => { clearTimeout(restore); el.classList.remove("is-telling"); restore = setTimeout(() => { live.hidden = true; }, 420); };

  const show = (mask, step) => {
    parts.forEach((b, i) => b.setAttribute("aria-pressed", mask[i] ? "true" : "false"));
    const k = mask.reduce((a, b) => a + b, 0), v = k === 0 ? "before" : k === 4 ? "after" : "";
    sw.forEach((b) => b.setAttribute("aria-pressed", b.dataset.v === v ? "true" : "false"));
    el.dataset.version = v || "mix";
    if (stage) stage.gold(mask, step || 0);
  };
  const begin = (o) => {
    played = true; deck.style.minHeight = deck.offsetHeight + "px";   // the words under the bars get shorter while it plays: nothing may move
    if (o.guided) { show(NONE, 0.07); if (stage) stage.light(0.62); say([cfg.raw[0]], cfg.raw[1]); }
    engine.play(track, o);
  };
  const guided = () => begin({ guided: true, at: 0, mask: NONE });

  play.addEventListener("click", () => {
    if (on()) { engine.pause(); return; }
    if (mine() && engine.position() > 0.05) { engine.play(track); return; }
    guided();
    if (window.innerWidth < 900) { const r = mark.getBoundingClientRect(); if (r.top < 40 || r.bottom > window.innerHeight - 40) el.scrollIntoView({ block: "start", behavior: reduced ? "auto" : "smooth" }); }
  });
  parts.forEach((b, i) => b.addEventListener("click", () => {
    if (!on()) { if (mine() && engine.position() > 0.05) engine.play(track); else guided(); return; }
    const m = engine.mask.slice(); m[i] = m[i] ? 0 : 1; engine.setMask(m); if (stage && m[i]) stage.ring(i, 0.11);
    say([cfg.steps[i][0]], cfg.steps[i][1], !!m[i], 5200);
  }));
  sw.forEach((b) => b.addEventListener("click", () => {
    const after = b.dataset.v === "after", m = after ? ALL : NONE;
    if (!on()) { if (stage) stage.light(1); begin({ guided: false, mask: m, at: mine() ? undefined : 0 }); show(m, 0.05); } else engine.setMask(m);
    if (after) { say([cfg.done[0], cfg.done[1]], cfg.done[2], 1, 5200); if (stage) { stage.flash(0.7); stage.ring(0, 0.16); } } else say([cfg.raw[0]], cfg.raw[1], false, 5200);
  }));

  engine.on("mask", ({ mask, step, guided: g }) => {
    if (!mine()) return;
    show(mask, g ? 0 : 0.05);
    if (stage) stage.light(1);
    if (!g || !step) return;
    const k = mask.reduce((a, b) => a + b, 0);
    if (step.drop) { say([cfg.done[0], cfg.done[1]], cfg.done[2], 1, 6500); if (stage) { stage.flash(1); stage.ring(0, 0.2); stage.ring(1, 0.12); } }
    else if (k) { const i = k - 1; say([cfg.steps[i][0]], cfg.steps[i][1], true); if (stage) stage.ring(i, 0.13); }
  });
  engine.on("hush", () => { if (mine() && stage) { stage.light(0.12); stage.energy(NONE); } });
  engine.on("track", ({ track: t }) => { if (t !== track) { rest(); show(ALL, 0.04); if (stage) { stage.light(1); stage.playing(false); } } });
  engine.on("load", (v) => { clearTimeout(loadingT); if (!mine()) return; if (v) loadingT = setTimeout(() => el.classList.add("is-loading"), 350); else el.classList.remove("is-loading"); });
  engine.on("error", () => { if (mine()) { rest(); show(ALL, 0); infoB.textContent = cfg.error; } });
  engine.on("play", (v) => {
    const m = v && mine(); el.classList.toggle("is-playing", m); play.setAttribute("aria-label", m ? cfg.pause : cfg.playLabel);
    infoB.textContent = m ? track.title : played ? cfg.again : cfg.play;
    if (!m) { infoS.textContent = cfg.note; told = ""; }
    if (stage) stage.playing(m || (v && visible));
    if (!v && mine()) { rest(); if (stage) stage.light(1); }
  });
  engine.on("end", (t) => { if (t === track) show(ALL, 0.05); });
  engine.on("level", (l) => {
    if (mine()) { const s = clock(l.position) + " / " + clock(l.duration); if (told !== s) { told = s; infoS.innerHTML = digits(s); } el.style.setProperty("--p", (l.position / l.duration).toFixed(4)); }
    if (stage && visible && !reduced) stage.energy(l.bands);
  });
  engine.on("hit", (h) => { if (stage && visible && !reduced && !(mine() && engine.guided && h.i > 1)) stage.ring(h.i, (h.i === 0 ? 0.085 : 0.035) * h.v * (engine.mask[h.i] ? 1 : 0.55)); });

  window.addEventListener("resize", () => { deck.style.minHeight = ""; }, { passive: true });
  el.addEventListener("pointermove", (e) => { if (!stage || e.pointerType === "touch") return; stage.aim((e.clientX / window.innerWidth - 0.5) * 0.42); }, { passive: true });
  new IntersectionObserver((es) => { visible = es.some((x) => x.isIntersecting); }, { rootMargin: "0px 0px -18% 0px" }).observe(mark);

  const flat = () => { el.classList.remove("is-live"); stage = createFlat($(".stage__poster", el)); stage.gold(engine.track === track ? engine.mask : ALL); };
  const make = () => { stage = createStage(canvas, mark, { reduced, intro: false, onFirst: () => el.classList.add("is-live"), onLost: flat }); if (stage) stage.gold(engine.track === track ? engine.mask : ALL); else flat(); };
  const idle = window.requestIdleCallback || ((f) => setTimeout(f, 200));
  if (document.readyState === "complete") idle(make, { timeout: 1200 }); else window.addEventListener("load", () => idle(make, { timeout: 1200 }));
  show(ALL);
  return { el, track, get visible() { return visible; } };
}
