---
slug: how-to-mix-kick-and-bass
group: cassa-e-basso-nel-mix
title: "How to mix kick and bass so they work together, with a phase test"
seo_title: "How to mix kick and bass: EQ, phase and sidechain"
description: "How to mix kick and bass without masking: who owns the sub, an EQ table by genre, phase, sidechain and a mono check. With a measurement: 5 dB from phase alone."
dek: "When the low end is blurry, most people reach for the EQ. Often the problem comes earlier: two sounds on the same note, pulling in opposite directions."
date: 2026-12-23
category: mixing
tutorial: true
howto:
  time: PT45M
  tools: ["DAW", "EQ", "Compressor with sidechain", "Phase correlation meter", "Headphones or a sub"]
order: 60
---

<div class="howto-meta"><span><b>Time</b>45 minutes</span><span><b>Level</b>Intermediate</span><span><b>You need</b>Separate kick and bass tracks, an EQ, a sidechain, a mono check</span></div>

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>Decide who sits at the bottom: either the kick owns the sub and the bass starts higher, or the other way round. Never both.</li>
<li>Check phase before EQ. In our test, shifting only the phase of the bass changed the energy below 120 Hz by 5.2 dB.</li>
<li>Keep the sidechain short: 3-6 dB of reduction, gone within an eighth note.</li>
<li>Keep everything below 100-120 Hz in mono, and listen on a small speaker too.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F95%2FRolandTR-909-front.jpg%2F1920px-RolandTR-909-front.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F95%2FRolandTR-909-front.jpg%2F1920px-RolandTR-909-front.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F95%2FRolandTR-909-front.jpg%2F1920px-RolandTR-909-front.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="821" alt="Roland TR-909 drum machine seen from above" loading="lazy" decoding="async"><figcaption>The TR-909: its kick drops in pitch within a few milliseconds. That is where you decide how much room the bass gets. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:RolandTR-909-front.jpg" rel="noopener" target="_blank">909 bd</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0/" rel="noopener" target="_blank">CC BY-SA 3.0</a>, via Wikimedia Commons</span></figcaption></figure>

Kick and bass share barely two octaves, right where the ear struggles to separate sounds and where home speakers lie the most. This is where a track either pushes or booms. And almost everyone starts with the wrong tool.

## Phase first, then EQ

Two sounds at the same frequency don't necessarily add up. If the waves rise together, the result is louder. If one rises while the other falls, they cancel. With two equal tones it goes like this:

| Phase offset | Sum | At 50 Hz that is |
|---|---|---|
| 0° | +6 dB | 0 ms |
| 90° | +3 dB | 5 ms |
| 120° | 0 dB | 6.7 ms |
| 150° | −5.7 dB | 8.3 ms |
| 180° | silence | 10 ms |

A few milliseconds, then. For this article we combined a synthetic kick that drops to 50 Hz with a steady bass on the same note, and moved only the phase of the bass, without touching the levels. The energy between 30 and 120 Hz changed by **5.2 dB** between the best and the worst case. No EQ fixes a gap like that: boost 50 Hz as much as you like, if the two waves cancel, nothing comes out.

<blockquote class="pull">Before you boost the low end, make sure kick and bass aren't cancelling each other.</blockquote>

## The method, step by step

<ol class="steps-list">
<li><div><h3>Choose who rules the bottom</h3><p>Listen to the track and decide. If the bass is long and melodic, the sub belongs to it and the kick lives between 60 and 100 Hz. If the bass is short or rhythmic, the kick can go down to 45-55 Hz and the bass starts above it.</p></div></li>
<li><div><h3>Tune the kick</h3><p>A kick that is out of tune with the bass never hits right. Move it to the root or the fifth: there is a tutorial on <a href="/tuning-kick-and-808">tuning kick and 808</a>, and a tool to <a href="/tools/kick-808-tuning">find the note</a>.</p></div></li>
<li><div><h3>Check the phase</h3><p>Loop one bar, listen in mono and flip the polarity of the bass. If it gets fuller, keep it flipped. Then try nudging the bass 1-5 ms forwards and backwards and stay where you hear the most weight.</p></div></li>
<li><div><h3>Cut before you boost</h3><p>High-pass whichever one doesn't own the sub. Then cut 2-4 dB on the bass at the kick's fundamental, and dip the kick where the bass has its body, usually between 100 and 200 Hz.</p></div></li>
<li><div><h3>Use the sidechain like a breath</h3><p>Compressor on the bass, keyed by the kick: fast attack, 3-6 dB of reduction, release finished within an eighth note. At 124 BPM that is 242 ms, straight from the <a href="/bpm-to-ms-delay-chart">BPM chart</a>.</p></div></li>
<li><div><h3>Add harmonics to the bass</h3><p>On small speakers 50 Hz doesn't exist. A little saturation creates harmonics between 100 and 400 Hz, and the bass can be heard even on a phone, without raising the sub.</p></div></li>
<li><div><h3>Keep it mono below 120 Hz</h3><p>Everything down there stays in the centre. Check with the <a href="/tools/stereo-phase-analyzer">phase analyser</a>: in the lows, correlation should stay close to +1.</p></div></li>
</ol>

## Starting points by genre

| Genre | Kick | Bass | Sidechain |
|---|---|---|---|
| House, tech house | 50-60 Hz, attack at 3-4 kHz | body 80-150 Hz | 3-5 dB, fast |
| Techno | 45-55 Hz, more rumble | behind the kick, often it is the rumble | 5-8 dB |
| Afro and melodic house | 50-60 Hz, short | long sub 40-55 Hz | 4-6 dB, soft |
| Trap, hip hop | 80-100 Hz, click at 2-5 kHz | 808 from 35-60 Hz | 1-3 dB, or none |
| Pop | 60-80 Hz | 80-200 Hz, harmonics up to 1 kHz | 1-3 dB |
| Rock, bass guitar | 60-80 Hz, beater at 3-5 kHz | 80-250 Hz | rare, EQ works better |

These are starting points, not presets: the key of the track changes everything. For melodic techno there is a separate guide to [low end in melodic techno](/low-end-melodic-techno-mixing). How they sound in a finished track is on the [house and tech house mixing and mastering](/house-tech-house-mixing-mastering) page.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F9%2F99%2FRoland_TB-303_Bass_Line_Computer_Controlled.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F9%2F99%2FRoland_TB-303_Bass_Line_Computer_Controlled.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F9%2F99%2FRoland_TB-303_Bass_Line_Computer_Controlled.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1050" alt="Roland TB-303 bass synthesizer" loading="lazy" decoding="async"><figcaption>The TB-303 lives mostly on its harmonics: that is why it gets along so well with a full kick underneath. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Roland_TB-303_Bass_Line_Computer_Controlled.jpg" rel="noopener" target="_blank">eternal jamzzzz</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## How to tell if it works

**At low volume.** If you can still follow the kick quietly, the balance is right. If it vanishes, it lacks attack, not sub.

**On a phone.** You should be able to follow the bass line. If you lose it, the harmonics are missing.

**Against a reference.** Compare your low end with a track in your genre at the same loudness: it is the quickest way to find out you have too much.

## Frequently asked questions

**At what frequency should I split kick and bass?** There is no fixed value. Give the first octave, below about 60 Hz, to only one of the two and let the other work above it.

**Is sidechain compression mandatory?** No. If kick and bass don't play together, or the arrangement alternates them, you don't need it. It is essential when the bass is long and continuous.

**Should I high-pass the bass or the kick?** The one that doesn't own the sub. Doing it on both at the same point leaves the track empty.

**Should low end always be mono?** Below 100-120 Hz yes, for clubs, vinyl and small speakers. The harmonics of the bass can open up to the sides.

<div class="callout"><p><strong>Low end that sounds great in your room and falls apart outside?</strong> It is the part I care about most: kick and bass balance, phase and translation on every system.</p><a class="cta" href="/mixing-engineer">Mixing and mastering</a></div>
