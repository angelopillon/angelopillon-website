---
slug: vocal-compression
group: compressione-voce
title: "Vocal compression: a tutorial with two compressors in series"
h1: "Compressing vocals naturally, step by step"
seo_title: "Vocal compression: step-by-step tutorial"
description: "How to compress vocals in the mix: clip gain, a fast compressor on the peaks, an optical one for cohesion, de-esser and automation. With practical starting values."
dek: "One compressor doing all the work is audible. Two doing half each are not. Here is the chain I start from almost every time."
date: 2025-10-18
category: tutorial
tutorial: true
howto:
  time: PT40M
  tools: ["DAW", "Equalizer", "Fast FET or VCA-style compressor", "Optical compressor", "De-esser"]
order: 4
updated: 2026-12-06
---

<div class="howto-meta"><span><b>Time</b>40 minutes on one vocal</span><span><b>Level</b>Intermediate</span><span><b>You need</b>An EQ, a fast compressor, an optical one and a de-esser</span></div>

The vocal is the most dynamic element in almost every track. A whisper and a full note can be more than 20 dB apart, and even a very steady rap has hard consonants and words that jump out. The job of compression is to deliver every word to the listener without the work being audible.

The secret is not the right compressor but the division of labour: first you level by hand, then a fast compressor catches the peaks, then a slow one adds cohesion. Each does a little, and the result sounds natural.

## The chain, step by step

<ol class="steps-list">
<li><div><h3>Level with clip gain first</h3><p>Listen to the track and use clip gain to lower the phrases or syllables that jump out and raise the ones that disappear. A few minutes are enough. The compressor works much better on a signal that is already steady, instead of swinging from 0 to 12 dB of gain reduction within the same phrase.</p></div></li>
<li><div><h3>Clean up with a high-pass filter and subtractive EQ</h3><p>A high-pass between 70 and 100 Hz for male vocals, between 100 and 150 Hz for female vocals, removes rumble and handling noise that would make the compressor react for nothing. Make sure you do not thin the voice out. If it sounds “boxy”, a narrow cut between 250 and 500 Hz is usually enough.</p></div></li>
<li><div><h3>First compressor: fast, on the peaks only</h3><p>A FET or VCA-style compressor with a ratio between 4:1 and 8:1, fast attack (under a millisecond on a 1176-type FET, 1 to 5 ms on a VCA) and release between 50 and 100 ms. Set the threshold so it works only on the loudest parts, with 3–6 dB of reduction on the peaks and almost nothing on the rest.</p></div></li>
<li><div><h3>Second compressor: slow, optical, constant</h3><p>An optical compressor, or one set with a ratio between 2:1 and 3:1, attack around 10 ms and a slow or program-dependent release. It should move little but all the time: 2–3 dB of constant reduction. This is what makes the vocal steady and “upfront” without squashing it.</p></div></li>
<li><div><h3>De-esser after compression</h3><p>Compression brings up sibilance, so the de-esser goes after it. Find the frequency of the “s” sounds between 5 and 8 kHz (between 4 and 10 kHz on some voices) and aim for 2–4 dB of reduction on the sibilants only. Listen in context: an over-de-essed vocal sounds toothless.</p></div></li>
<li><div><h3>Colour EQ, after dynamics</h3><p>Now you can add: a little presence between 2 and 5 kHz, soft air above 10 kHz, warmth between 150 and 250 Hz if the body is missing. Small moves, 1 to 3 dB. If you have to boost a lot, the problem is earlier, in the recording or the subtractive cut.</p></div></li>
<li><div><h3>Parallel compression, if you need density</h3><p>Send the vocal to a bus with an aggressive compressor (10 dB of reduction or more, fast attack) and blend it under the main vocal, usually between 10 and 20%. It adds body and presence without taking dynamics away. You do not always need it: on ballads it is often too much.</p></div></li>
<li><div><h3>Automation: the last dB is yours</h3><p>No compressor listens to the lyrics. After the chain, automate the level of the words that get lost and the tails that drop. They are often one-dB moves, but they make the difference between a compressed vocal and a vocal that speaks to the listener.</p></div></li>
<li><div><h3>Compare at matched level and at low volume</h3><p>Bypass the whole chain while setting the output so the perceived level is the same: only then can you tell whether you improved the vocal or just made it louder. Then listen to the mix at a very low volume. If you understand every word without effort, the compression works.</p></div></li>
</ol>

## The starting values in a table

| Stage | Ratio | Attack | Release | Reduction |
|---|---|---|---|---|
| First compressor, fast | 4:1 – 8:1 | under 1 to 5 ms | 50 – 100 ms | 3 – 6 dB on the peaks |
| Second compressor, optical | 2:1 – 3:1 | about 10 ms | slow or program-dependent | 2 – 3 dB constant |
| De-esser | — | fast | fast | 2 – 4 dB on sibilants |
| Parallel bus | 4:1 or more | fast | medium | 10 dB or more, blended low |

You can also swap the first two stages, optical first and fast second: it is the order I often use in pop and R&B, where I want the slow compressor to shape the vocal and the fast one to catch only the last peaks. Both work: what matters is that each one does little.

These are starting points, not recipes. A soul vocal with big dynamic jumps asks for a firmer first stage; an already steady rap delivery sometimes does not need the second.

<blockquote class="pull">Two compressors doing a little sound better than one doing a lot. And the last dB always comes from automation.</blockquote>

## Rap and trap: what changes

In rap the vocal is the rhythm of the track: it has to sit at the same level over the beat all the time. Here I push both stages harder and almost always use the parallel bus. Ad-libs get compressed even more and kept lower and narrower than the lead. If you use Auto-Tune as an effect, I cover it in detail in the article on [mixing rap and trap vocals](/rap-trap-vocals-autotune).

## Signs you are over-compressing

- Breaths become as loud as the words.
- Sibilance grows even with the de-esser on.
- Mouth noises appear that were not there before.
- The vocal feels glued to a fixed level and loses intention: the intimate verses sound as loud as the chorus.

If it happens, go back one stage and lower the threshold, or let clip gain do more of the work.

To give the vocal even more density without squashing it, add a [parallel compression](/parallel-compression) bus. And before compression comes tuning: here is how to [tune vocals with Melodyne](/natural-vocal-tuning-with-melodyne) without making them sound robotic.

To see compression inside a complete chain, there is [how to mix vocals over a beat](/how-to-mix-vocals-over-a-beat).

<div class="callout"><p><strong>The vocal is the centre of the track.</strong> Mix and master from $125, tuning included: timing, dynamics and effects shaped around your voice.</p><a class="cta" href="/#contact">Start a project</a></div>
