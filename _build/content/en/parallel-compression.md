---
slug: parallel-compression
group: compressione-parallela
title: "Parallel compression: density and energy without losing the transients"
seo_title: "Parallel compression: how to use it in a mix"
description: "What parallel compression is, how to set it up on drums, vocals, bass and guitars, how much to blend in and which mistakes to avoid, with studio settings."
dek: "Compress hard, blend in a little: the trick that gives a mix body and energy without squashing it. Here is how I use it, instrument by instrument."
date: 2026-11-21
category: tutorial
tutorial: true
howto:
  time: PT20M
  tools: ["DAW", "Compressor", "Aux bus or mix control"]
order: 0
---

<div class="howto-meta"><span><b>Time</b>20 minutes</span><span><b>Level</b>Intermediate</span><span><b>You need</b>Your DAW, a compressor and an aux bus</span></div>

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>Parallel compression blends a heavily compressed copy of a signal with the untouched original.</li>
<li>The original keeps the transients, the compressed copy lifts the quiet details and the tail of the notes.</li>
<li>Typical settings: fast attack, high ratio, 10-20 dB of gain reduction, blended in at 10-30%.</li>
<li>Always check phase and latency, and compare at matched volume.</li>
</ul></div>

Parallel compression, also called “New York compression”, is one of the techniques I use most to get a sound that is loud and energetic without becoming dull or mechanical. The idea is simple: instead of compressing a track directly, you compress a copy of it to an exaggerated degree and blend it in underneath the original.

The original signal keeps its attack, its dynamics, the life of the performance. The compressed copy brings up everything that normally stays underneath: the tail of the snare, the breath in the vocal, the sustain of the bass. The result is denser and more present, but it still breathes.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F0%2F03%2FLA-2A%252C_1176%252C_Distressors%252C_PCM_196.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F0%2F03%2FLA-2A%252C_1176%252C_Distressors%252C_PCM_196.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F0%2F03%2FLA-2A%252C_1176%252C_Distressors%252C_PCM_196.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Rack with LA-2A, 1176 and two Distressor compressors" width="1400" height="1147" loading="lazy" decoding="async"><figcaption>LA-2A, 1176 and Distressor: three classic compressors I also use in parallel, each with its own character. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:LA-2A,_1176,_Distressors,_PCM_196.jpg" rel="noopener" target="_blank">The Midnite Wolf</a>, <a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener" target="_blank">CC0</a>, via Wikimedia Commons</span></figcaption></figure>

## Why it works

A normal compressor turns the peaks down. Parallel compression does almost the opposite: it leaves the peaks intact and brings the quiet parts up. It is a form of “upward” compression that the ear hears as more natural, because the transients stay where the performance put them.

| | Series compression | Parallel compression |
|---|---|---|
| Transients | get shorter | stay intact |
| Quiet details | stay where they are | come up |
| Density | increases, sometimes too much | increases in a controlled way |
| Character | all down to the compressor | adjustable with a fader |
| Risk | squashed sound | mud and phase problems |

## How to set it up, step by step

<ol class="steps-list">
<li><div><h3>Create a parallel bus</h3><p>Create an aux bus and send the tracks you want to compress to it, post-fader. Alternatively use the compressor’s mix knob if it has one: the principle is the same, but a bus lets you EQ and saturate only the compressed part.</p></div></li>
<li><div><h3>Compress without fear</h3><p>On the bus, set the compressor 100% wet. Fast attack (0.1-1 ms), medium-fast release (50-150 ms, in time with the song), high ratio (8:1 to 20:1). Aim for 10-20 dB of gain reduction: in solo it should sound almost ugly.</p></div></li>
<li><div><h3>Start from zero and bring it up slowly</h3><p>Pull the bus fader all the way down, then raise it while listening to the full mix. Stop when you feel density and weight arrive, before you can hear the compression. That is usually 10 to 30% of the original signal.</p></div></li>
<li><div><h3>Check phase and latency</h3><p>Your DAW compensates for plugin latency, but with outboard gear, lookahead plugins or complex chains it is worth checking. If the sound gets hollow instead of fuller as you blend in, there is a delay between the two signals: align them before moving on. I explain how in the tutorial on <a href="/phase-and-mono-compatibility">phase and mono compatibility</a>.</p></div></li>
<li><div><h3>EQ only the copy</h3><p>A high-pass on the parallel bus around 100-150 Hz stops the compression from bloating the low end. A small presence boost or a touch of saturation on the bus adds energy without touching the original.</p></div></li>
<li><div><h3>Compare at matched volume</h3><p>The bus adds level: compare it with the mix without the parallel and it will always win because it is louder. Pull the overall level down slightly when you engage it, then judge.</p></div></li>
</ol>

## Instrument by instrument

| Instrument | Typical compressor | Starting settings | Blend |
|---|---|---|---|
| Drums | FET like the 1176, Distressor | fast attack and release, high ratio, 15-20 dB of reduction | 15-30% |
| Vocals | FET like the 1176 | medium-fast attack, 8:1 ratio, 8-12 dB of reduction | 10-25% |
| Bass | optical or FET | 4-8:1 ratio, 6-10 dB of reduction | 20-40% |
| Guitars | Distressor, FET | fast attack, some saturation | 10-20% |
| Mix bus | gentle VCA | slow attack, 3-5 dB of reduction | 5-15%, rarely |

On bass, parallel compression is especially valuable for phone listeners: the notes stay more even and the harmonics more present, so the bass comes through even without a sub.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F1%2F14%2FUA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg%2F1920px-UA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F1%2F14%2FUA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg%2F1920px-UA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F1%2F14%2FUA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg%2F1920px-UA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Universal Audio 1176 limiting amplifier in a rack, seen from the side" width="1400" height="933" loading="lazy" decoding="async"><figcaption>The 1176 in parallel on vocals: density and grit, while the main track stays natural. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:UA_LA1176_Rev.A_(Universal_Audio_Limiting_Amplifier)_angled_-_1093_Studios,_Athens,_Georgia_(2010-06-21_03.14.39_by_John_Tuggle).jpg" rel="noopener" target="_blank">John Tuggle</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## How I use it on vocals

On vocals I do not use the 1176 in series: with heavy gain reduction it changes the tone too much and the vocal loses its naturalness. I use it in parallel, pushed hard, and blend it under the main vocal, which goes through an LA-2A in series for roundness, fullness and control.

That way the vocal has the grit and consistency it needs to sit on top of the mix, while the attack of the consonants and the breath stay real. You will find the complete chain in the tutorial on [vocal compression](/vocal-compression), and if the vocal is not recorded yet, start with [how to record it well at home](/how-to-record-vocals-at-home).

<blockquote class="pull">The original signal keeps the life, the compressed one brings the weight. The whole secret is in the blend.</blockquote>

## The most common mistakes

**Too much blend.** Past a certain point parallel stops being parallel: the mix sounds as squashed as with normal compression, just louder.

**Ignoring phase.** A delay of a few samples between the original and the copy creates a comb filter. The sound gets thinner just when you thought you were filling it out.

**Compressing the low end too.** The compressed copy bloats everything below 150 Hz. Without a high-pass the mix turns muddy and the master loses headroom.

**Putting it everywhere.** Drums, vocals and bass are often enough. If every track has its own parallel, nothing stands out any more.

Parallel can work on the mix bus, but very gently: for that job there is the tutorial on [mix bus compression](/mix-bus-compression).

## Frequently asked questions

**What is the difference between a parallel bus and a compressor’s mix knob?** The result is similar. A bus also lets you EQ, saturate and automate only the compressed part, and send several tracks to it at once.

**How much compression should the parallel bus have?** A lot: 10-20 dB of reduction is normal. The final amount is set by the bus fader, not the threshold.

**Can you use parallel compression on the master?** You can, in tiny amounts and with a slow attack. In mastering I prefer to build density with the analogue chain and tape.

**Why is it called New York compression?** Because engineers in New York studios used it heavily on drums. Today it is standard in every genre.

<div class="callout"><p><strong>Want a dense, energetic mix that still breathes?</strong> Parallel and series compression through the analogue chain, with 1176, LA-2A and Distressor.</p><a class="cta" href="/mixing-engineer">Mixing and mastering</a></div>
