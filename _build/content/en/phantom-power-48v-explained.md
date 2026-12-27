---
slug: phantom-power-48v-explained
group: phantom-power-48v
title: "48 V phantom power: what it’s for and which mics it can damage"
seo_title: "Phantom power 48V explained: when to switch it off"
description: "What 48 V phantom power is, which microphones need it, whether it damages dynamic and ribbon mics, and the right order to switch it on and off."
dek: "The most feared button on an audio interface is far less dangerous than people say. With one exception, and one good habit."
date: 2026-12-27
category: mixing
order: 26
---

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>Phantom power feeds the microphone through the same XLR cable that carries the sound.</li>
<li>Condensers, active DI boxes and inline boosters need it. Dynamics don’t use it.</li>
<li>A dynamic mic connected properly is safe. With passive ribbons, switch it off.</li>
</ul></div>

It’s called phantom because it travels on the signal cable without being noticed. The same voltage reaches pins 2 and 3 of the XLR and returns through the shield. A dynamic mic sees equal voltage at both ends of its coil, so no current flows and nothing happens.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Ff%2Ffc%2F48V_Phantom_power_supply_%252822333439800%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Ff%2Ffc%2F48V_Phantom_power_supply_%252822333439800%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Ff%2Ffc%2F48V_Phantom_power_supply_%252822333439800%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="933" alt="Circuit board of a 48-volt phantom power supply with capacitors, resistors and heat sink" loading="lazy" decoding="async"><figcaption>A phantom power supply without its case: a handful of parts that bring 48 volts to the mic. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:48V_Phantom_power_supply_(22333439800).jpg" rel="noopener" target="_blank">Dilshan Jayakody</a>, <a href="https://creativecommons.org/licenses/by-sa/2.0/" rel="noopener" target="_blank">CC BY-SA 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## Who wants it and who doesn’t

| Device | Needs 48 V? | If it stays on |
|---|---|---|
| Studio condenser | yes | it works |
| Tube condenser | no, it has its own supply | usually harmless, better off |
| Dynamic (SM57, SM58, SM7B) | no | no problem with a balanced cable |
| Passive ribbon | no | risk with faulty cables or hot-plugging |
| Active ribbon | yes | it works |
| Active DI | often yes | it works |
| Inline booster | yes | most models use it and don’t pass it to the mic |

## The exception: ribbons

The ribbon in a passive mic is as thin as foil. With a healthy cable, phantom power never touches it. But if the cable is shorted, or you go through a jack patchbay while 48 V is on, one pole connects before the other for an instant and the pulse can bend it. That’s why you switch it off.

## The right order

1. Turn down the gain and the speakers.
2. Plug in the microphone.
3. Switch on 48 V and wait a few seconds.
4. Bring up the gain.

To unplug, do the reverse, and wait about ten seconds after switching off so the internal capacitors can discharge. The thump you hear when you get it wrong hardly ever ruins the mic, but it can hurt speakers and ears.

## If your condenser is silent

- Is 48 V on for the right channel? On many interfaces it covers two inputs together.
- Is the cable a true XLR to XLR? An XLR-to-jack adapter usually doesn’t carry it.
- Is the interface getting enough power? Some deliver less than they should from a passive USB hub.
- Does the mic draw a lot of current? The standard goes up to 10 mA, and some portable interfaces stop short of that.

If you still don’t know which microphone to buy, start with [dynamic vs condenser](/dynamic-vs-condenser-microphone-for-vocals).

<blockquote class="pull">Cable first, then power, then gain. The other way round when you pack up.</blockquote>

## Frequently asked questions

**Does phantom power damage a Shure SM58?** No. It is a balanced dynamic, and phantom doesn’t flow through it. Shure itself says it causes no damage in the vast majority of cases.

**Can I leave 48 V on all the time?** With condensers, yes. Switch it off when plugging and unplugging cables, and when you use passive ribbons.

**Does phantom power change the sound?** Not if it is stable. If the voltage is too low, the mic may distort earlier or get noisy.

## Sources

- [Shure, what is phantom power](https://www.shure.com/en-US/performance-production/louder/what-is-phantom-power-why-do-i-need-it)
- [DPA Microphones, the basics of phantom power](https://dpamicrophones.com/mic-university/know-the-basics-about-phantom-power)
- [Sound On Sound, SM57s and SM58s with phantom power](https://www.soundonsound.com/sound-advice/q-are-sm57s-and-sm58s-sensitive-phantom-power)

<div class="callout"><p><strong>Recording done, mix still missing?</strong> Send me the tracks as they are. I check them and tell you straight away if anything needs redoing.</p><a class="cta" href="/mixing-engineer">Mixing and mastering</a></div>
