---
slug: noise-gate-settings
group: noise-gate-come-usarlo
title: "Noise gate settings for drums, vocals and guitar"
seo_title: "Noise gate settings: threshold, hold and release"
description: "Threshold, attack, hold, release and range explained, with starting values for kick, snare, toms, guitar and vocals, and when a gate does more harm."
dek: "A well-set gate can’t be heard. A badly set one cuts tails, eats words and turns your drummer into a robot."
date: 2026-12-27
category: tutorial
order: 13
---

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>A gate closes the channel when the signal falls below the threshold.</li>
<li>The control that saves everything is range: reducing by 10-15 dB sounds better than closing fully.</li>
<li>With sidechain filters, the snare gate stops opening for the hi-hat.</li>
</ul></div>

A gate is a door controlled by volume. If the sound is above the threshold, it passes. If it drops below, the door shuts. It was made to remove microphone bleed on drums, and there it still has no rival. On vocals, much less so.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F55%2FDrawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half%252C_angled_%25282015-02-01_by_mikael_altemark%2529.jpg%2F1920px-Drawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half%252C_angled_%25282015-02-01_by_mikael_altemark%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F55%2FDrawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half%252C_angled_%25282015-02-01_by_mikael_altemark%2529.jpg%2F1920px-Drawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half%252C_angled_%25282015-02-01_by_mikael_altemark%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F55%2FDrawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half%252C_angled_%25282015-02-01_by_mikael_altemark%2529.jpg%2F1920px-Drawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half%252C_angled_%25282015-02-01_by_mikael_altemark%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="933" alt="Drawmer DS201 noise gate with threshold, attack, hold and decay knobs" loading="lazy" decoding="async"><figcaption>The DS201 made key filters famous: the gate opens only for the sound you choose. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Drawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half,_angled_(2015-02-01_by_mikael_altemark).jpg" rel="noopener" target="_blank">mikael altemark</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## The controls, in order

1. **Threshold:** raise it until the bleed disappears, then lower it until even the softest hits get through.
2. **Range:** how many dB it turns down when closed. Start at −12 dB.
3. **Attack:** fast on hits, below 1 ms. If you hear a click, lengthen it slightly.
4. **Hold:** how long it stays open after the hit. It keeps the door from chattering.
5. **Release:** how long it takes to close. It should follow the tail of the instrument.

## Starting values

| Source | Range | Attack | Hold | Release |
|---|---|---|---|---|
| Kick | −15 dB | 0.1-0.5 ms | 50-80 ms | 100-150 ms |
| Snare | −10 dB | 0.1-0.5 ms | 60-100 ms | 120-200 ms |
| Toms | −20 dB | 0.5-1 ms | 150-250 ms | 300-600 ms |
| High-gain guitar | −30 dB | 1 ms | 20-50 ms | 50-150 ms |
| Vocals | −6 dB | 2-5 ms | 100-200 ms | 200-300 ms |

## The filter trick

Does the snare gate open with the hi-hat? Use the sidechain filters and let it listen only to 150-500 Hz, where the snare lives and the hi-hat doesn’t. Do the same for toms, around their fundamental. The sound that comes out stays complete, because the filter only affects the trigger.

## Gate or expander?

An expander is a polite gate: instead of closing, it turns down in proportion. At a 2:1 ratio it’s the better choice on vocals, on acoustic guitar, and on a snare played with lots of ghost notes.

## When to leave it off

- **Vocals:** cutting the silences by hand is better, as I explain in [removing background noise](/remove-background-noise-from-vocals).
- **Jazz and very dynamic drums:** bleed is part of the sound.
- **Overheads:** never. They are the drum kit.
- **Toms played four times in the whole song:** cut the clips, it’s quicker.

<blockquote class="pull">Bleed isn’t always an enemy. Often it is the glue that holds the kit together.</blockquote>

## Frequently asked questions

**Does the gate go before or after the compressor?** Before. A compressor lifts the noise between hits and makes the threshold harder to find.

**Why does my gate cut off the snare tail?** Hold and release are too short, or the range is too wide. Set the range to −10 dB and lengthen the release.

**Do sampled drums need a gate?** Hardly ever, because there is no bleed. To shorten a sample use its envelope or a transient shaper.

<div class="callout"><p><strong>Are your drums full of bleed?</strong> I clean them hit by hit without losing their breath, then bring them into the mix.</p><a class="cta" href="/mixing-engineer">Mixing and mastering</a></div>
