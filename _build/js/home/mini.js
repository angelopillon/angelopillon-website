/* The small player: keeps the switch at hand while the page scrolls on. It shows only while something plays out of sight. */
const $ = (s, c) => c.querySelector(s), $$ = (s, c) => Array.from(c.querySelectorAll(s));
export function createMini(el, engine, views) {
  const play = $("[data-play]", el), close = $("[data-close]", el), name = $("[data-name]", el), sw = $$("[data-v]", el);
  let dismissed = false, shown = false;
  const refresh = () => {
    const want = !dismissed && !!engine.track && (engine.playing || (shown && engine.position() > 0.05)) && !views.some((v) => v && v.visible);
    if (want !== shown) { shown = want; el.classList.toggle("is-up", want); el.inert = !want; }
  };
  play.addEventListener("click", () => { if (engine.playing) engine.pause(); else engine.play(engine.track); });
  close.addEventListener("click", () => { engine.pause(); dismissed = true; refresh(); });
  sw.forEach((b) => b.addEventListener("click", () => { engine.setMask(b.dataset.v === "after" ? [1, 1, 1, 1] : [0, 0, 0, 0]); if (!engine.playing) engine.play(engine.track); }));
  const marks = () => { const v = engine.version; sw.forEach((b) => b.setAttribute("aria-pressed", b.dataset.v === v ? "true" : "false")); };
  engine.on("track", ({ track }) => { name.textContent = track.title; dismissed = false; marks(); });
  engine.on("mask", marks);
  engine.on("play", (v) => { el.classList.toggle("is-playing", v); play.setAttribute("aria-label", v ? el.dataset.pause : el.dataset.playLabel); if (v) dismissed = false; marks(); refresh(); });
  el.inert = true;
  let n = 0; engine.on("level", () => { if (n++ % 12 === 0) refresh(); });
  window.addEventListener("scroll", () => { if (engine.track) requestAnimationFrame(refresh); }, { passive: true });
}
