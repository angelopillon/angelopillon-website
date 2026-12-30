/* What moves with the music besides the stage: the mark in the header and the needles of the chain.
   With no music everything rests where a real unit rests: level at the bottom, gain reduction at zero.
   The needles read the scale that is printed on their dial, and they move like a VU meter: about 300 ms to get there, a hair past the mark, then still. */
const SCALE = { // dB on the dial -> degrees from upright, measured on each photograph
  b: [[-34, -36.4], [-20, -35.4], [-10, -27.7], [-7, -18.4], [-5, -10.1], [-3, .4], [-2, 6.6], [-1, 12], [0, 17.4], [1, 22.7], [2, 27.6], [3, 32.1], [4, 37.4], [5, 42.6]],
  l: [[-34, -49.2], [-20, -47], [-10, -34.5], [-7, -24.4], [-5, -13.6], [-3, 1], [-1, 15.2], [0, 24.2], [1, 32.5], [2, 40], [3, 47.9]],
  o: [[-20, -48.7], [-10, -37.4], [-7, -28.2], [-5, -19.5], [-3, -7.3], [-2, 0], [-1, 8.1], [0, 17.7]],
  f: [[-20, -51], [-10, -42], [-7, -33.4], [-5, -23.5], [-3, -12.4], [-1, 5.2], [0, 12.1]]
};
SCALE.r = SCALE.l;
/* 0 VU for the ten slices of the console bridge and for the tape machine, measured on the twelve tracks of the page:
   the loud moments of a finished track touch 0, the same track before stays about five decibels lower */
const ZERO = [-19, -18, -26, -27.5, -30, -30, -30.5, -33, -35.5, -35.5], TAPE = -8;
const read = (s, db) => { if (db <= s[0][0]) return s[0][1]; for (let i = 1; i < s.length; i++) if (db <= s[i][0]) { const [a, x] = s[i - 1], [b, y] = s[i]; return x + (y - x) * (db - a) / (b - a); } return s[s.length - 1][1]; };

export function createReactive(engine, reduced, fallback) {
  const root = document.documentElement, mark = document.querySelector(".site-header .brand__mark"), bars = mark ? Array.from(mark.querySelectorAll("rect")) : [];
  const any = document.querySelector("[data-play-any]");
  const needles = reduced ? [] : Array.from(document.querySelectorAll("[data-needle]")).map((el) => { const k = el.dataset.needle, rest = parseFloat(el.style.getPropertyValue("--rest")) || 0; return { el, k: k[0], n: +k.slice(1) || 0, rest, x: rest, v: 0, gr: 0 }; });
  const room = needles.length ? needles[0].el.closest("section") : null; let near = false;
  if (room) new IntersectionObserver((es) => { near = es[es.length - 1].isIntersecting; engine.fine = near; }, { rootMargin: "60px" }).observe(room);
  engine.on("play", (v) => {
    if (!reduced) root.classList.toggle("is-sounding", v);
    if (!v) { bars.forEach((b) => { b.style.transform = ""; }); needles.forEach((n) => { n.el.style.transform = ""; n.x = n.rest; n.v = n.gr = 0; }); }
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
    if (!near) return;
    const dt = Math.min(0.034, l.dt), W = 14, Z = 0.8;
    needles.forEach((n) => {
      let db;
      if (n.k === "b") db = l.ten[n.n] - ZERO[n.n];
      else if (n.k === "l" || n.k === "r") db = (n.k === "l" ? l.left : l.right) - TAPE;
      else { // gain reduction: the FET unit grabs at once and lets go fast, the optical one leans in and takes its time
        const loud = Math.max(l.left, l.right), want = n.k === "f" ? 0.62 * Math.max(0, loud + 14) : 0.45 * Math.max(0, loud + 16), up = n.k === "f" ? 0.012 : 0.09, down = n.k === "f" ? 0.16 : 0.75;
        n.gr += (want - n.gr) * (1 - Math.exp(-dt / (want > n.gr ? up : down))); db = -n.gr;
      }
      const a = W * W * (read(SCALE[n.k], db) - n.x) - 2 * Z * W * n.v;
      n.v += a * dt; n.x += n.v * dt;
      n.el.style.transform = `rotate(${n.x.toFixed(2)}deg)`;
    });
  });
}
