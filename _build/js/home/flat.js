/* The stage where there is no graphics card (or WebGL is off): the same four bars as two still pictures, gold and black.
   Each bar crosses from one to the other on its own, so the opening tells the same story. Same functions as stage.js. */
const nothing = () => {};
export function createFlat(poster) {
  const bars = [0, 1, 2, 3].map((i) => { const e = document.createElement("i"); e.style.setProperty("--i", i); poster.appendChild(e); return e; });
  return {
    gold(mask, step = 0) { mask.forEach((m, i) => { bars[i].style.transitionDelay = (step * i).toFixed(2) + "s"; bars[i].classList.toggle("is-raw", !m); }); },
    light(v) { poster.style.opacity = v < 1 ? (0.25 + 0.75 * v).toFixed(2) : ""; },
    energy: nothing, ring: nothing, flash: nothing, aim: nothing, playing: nothing, ok: () => true
  };
}
