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
if (location.hash === "#debug") window.__ap = { engine, open, player };
