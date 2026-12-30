/* angelopillon.com, everything that sounds and moves on the home and on the service pages (December 2026) */
import { createEngine } from "./home/engine.js";
import { createPlayer } from "./home/player.js";
import { createOpening } from "./home/opening.js";
import { createMini } from "./home/mini.js";
import { createReactive } from "./home/reactive.js";

const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const engine = createEngine();
const q = (s) => document.querySelector(s);
const open = q("[data-hero]") ? createOpening(q("[data-hero]"), engine, reduced) : null;
const player = q("[data-ab]") ? createPlayer(q("[data-ab]"), engine, reduced) : null;
if (q("[data-mini]")) createMini(q("[data-mini]"), engine, [open, player]);
createReactive(engine, reduced, () => { if (player) { player.setVersion("after"); player.start(); } else if (open) open.start(); });

/* the presentation: its words light up as they are read. Native scroll, nothing is held in place */
const tale = q("[data-tale]");
if (tale && !reduced) {
  const p = tale.querySelector("p"), words = Array.from(p.querySelectorAll("span")); let lit = -1, due = false, near = false;
  const read = () => { due = false; if (!near) return; const r = p.getBoundingClientRect(), vh = window.innerHeight, n = Math.round(Math.max(0, Math.min(1, (vh * 0.86 - r.top) / (r.height + vh * 0.3))) * words.length); if (n === lit) return; lit = n; words.forEach((w, i) => w.classList.toggle("on", i < n)); };
  const ask = () => { if (near && !due) { due = true; requestAnimationFrame(read); } };
  new IntersectionObserver((es) => { near = es[es.length - 1].isIntersecting; tale.classList.toggle("is-read", near); if (near) read(); }, { rootMargin: "0px 0px -24px 0px" }).observe(tale);
  window.addEventListener("scroll", ask, { passive: true }); window.addEventListener("resize", ask, { passive: true });
}
if (location.hash === "#debug") window.__ap = { engine, open, player };
