/* What moves with the music besides the stage: the mark in the header, the needles and the reels of the rack.
   With no music everything rests where a real unit rests: level at the bottom, gain reduction at zero, reels still. */
export function createReactive(engine, reduced, fallback) {
  const root = document.documentElement, mark = document.querySelector(".site-header .brand__mark"), bars = mark ? Array.from(mark.querySelectorAll("rect")) : [];
  const needles = reduced ? [] : Array.from(document.querySelectorAll("[data-needle]")), any = document.querySelector("[data-play-any]");
  let near = false; const room = needles.length ? needles[0].closest("section") : null;
  if (room) new IntersectionObserver((es) => { near = es[es.length - 1].isIntersecting; }, { rootMargin: "60px" }).observe(room);
  /* -20 to +3 VU on 92 degrees, as printed on the dial. Each needle has its own part of the sound and its own ballistics:
     the FET unit grabs fast and lets go fast, the optical one leans in slowly, the last one reads the level. */
  const REST = { vu: -46, gr: 23.5, opto: 23.5 }, UP = { vu: 0.24, gr: 0.42, opto: 0.14 }, DOWN = { vu: 0.1, gr: 0.13, opto: 0.035 };
  const cur = needles.map(() => 0);
  engine.on("play", (v) => {
    if (!reduced) root.classList.toggle("is-sounding", v);
    if (!v) { bars.forEach((b) => { b.style.transform = ""; }); needles.forEach((n, i) => { n.style.transform = ""; cur[i] = 0; }); }
    if (any) any.lastElementChild.textContent = v ? any.dataset.stop : any.dataset.start;
  });
  const paint = ({ mask }) => bars.forEach((b, i) => { b.style.fill = mask[i] ? "var(--gold)" : ""; });
  engine.on("mask", paint); engine.on("track", paint);
  if (any && engine.supported) {
    any.hidden = false; any.dataset.start = any.lastElementChild.textContent;
    any.addEventListener("click", () => { if (engine.playing) engine.pause(); else if (engine.track) engine.play(engine.track, { mask: engine.mask }); else fallback(); });
  }
  if (reduced) return;
  engine.on("level", (l) => {
    bars.forEach((b, i) => { b.style.transform = `scaleY(${(0.62 + 0.46 * l.bands[i]).toFixed(3)})`; });
    if (near) needles.forEach((n, i) => {
      const k = n.dataset.needle, want = k === "vu" ? Math.min(1, l.vu * 1.02) : k === "gr" ? Math.max(l.bands[1], l.bands[0] * 0.8) * l.vu : l.vu * l.vu * 0.85;
      cur[i] += (want - cur[i]) * (want > cur[i] ? UP[k] : DOWN[k]);
      n.style.transform = `rotate(${(k === "vu" ? REST.vu + 84 * cur[i] : REST[k] - 44 * cur[i]).toFixed(2)}deg)`;
    });
  });
}
