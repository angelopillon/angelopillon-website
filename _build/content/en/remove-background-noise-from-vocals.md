---
slug: remove-background-noise-from-vocals
group: togliere-rumore-di-fondo-voce
title: "How to remove background noise from vocals without ruining them"
seo_title: "Remove background noise from vocals, step by step"
description: "Hiss, hum, fan noise, room: how to tell which noise you have and remove it from a vocal recording without making it sound metallic or underwater."
dek: "The denoiser is the last step, not the first. Find out which noise you have, then remove only what you can actually hear in the song."
date: 2026-12-27
category: tutorial
order: 2
---

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>Listen to the vocal inside the song before you clean anything: the music often hides the noise already.</li>
<li>Each noise has its own tool: a filter for rumble, notches for hum, a denoiser for hiss.</li>
<li>Two light passes sound better than one heavy pass.</li>
<li>Room echo is not noise, and it is the hardest thing to remove.</li>
</ul></div>

A vocal that is too clean sounds worse than a vocal with a little hiss. Noise disappears under the music. Artefacts don’t: that metallic, watery voice that loses its consonants. So the goal isn’t total silence. It is that nobody notices anything.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F21%2FCondenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg%2F1920px-Condenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F21%2FCondenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg%2F1920px-Condenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F21%2FCondenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg%2F1920px-Condenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="933" alt="Condenser microphone with a pop filter and a reflection filter behind it" loading="lazy" decoding="async"><figcaption>The easiest vocal to clean is one recorded close to the mic in a quiet room. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Condenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg" rel="noopener" target="_blank">Tim Sheerman-Chase</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## Which noise is it?

| What you hear | Typical cause | What to use |
|---|---|---|
| Constant hiss | preamp, too much gain, distant mic | light denoiser |
| Low, steady hum | mains at 50 or 60 Hz plus harmonics | de-hum or notch filters |
| Rumble | traffic, footsteps, air | high-pass at 70-100 Hz |
| Clicks and pops | mouth noise, cable | de-click or manual edits |
| Computer fan | too far from the mic | denoiser with a noise sample |
| Room echo | bare walls | de-reverb, carefully |

## The procedure

1. **Cut the silences.** Remove the audio between phrases and add short fades. That’s half the job, and it never touches the voice.
2. **High-pass filter.** It takes out rumble before anything else. The values are in the [high-pass chart](/high-pass-filter-frequency-chart).
3. **Hum.** Mains power is 50 Hz in Europe and 60 Hz in North America, so the filters go there and on the multiples. Narrow, and only the ones you need.
4. **Denoiser.** Let it learn the noise from a spot where nobody sings, then reduce by 4-8 dB. Listen to word endings and to every "s": if they change, you’ve gone too far.
5. **Compression afterwards.** A compressor lifts quiet parts, and hiss with them. Clean first, compress later.

## The difference signal trick

Most denoisers have a button that plays only what is being removed. Use it. If you recognise words in there, you are throwing the voice away.

## When it’s better to sing it again

- There is a loud noise on top of the words, not between them.
- The room echo lasts as long as the syllables.
- The voice was distorted on the way in.

Ten minutes of new recording beats an hour of repair. The guide on [recording vocals at home](/how-to-record-vocals-at-home) prevents most of these problems. For serious cases there are dedicated tools such as [Acon’s restoration suite](/acon-restoration-suite-3).

<blockquote class="pull">The best denoiser is standing closer to the microphone.</blockquote>

## Frequently asked questions

**Does a noise gate remove noise from vocals?** Only in the pauses. While you sing the gate is open and the noise passes. On vocals, manual edits or a light expander work better.

**Why does my vocal sound metallic after noise reduction?** The reduction is too strong. Go back to 4-6 dB, or split the work into two passes of 3 dB each.

**Can I remove noise for free?** Yes. Most DAWs include a gate, an EQ with notch filters and sometimes a basic denoiser. Cutting the silences and adding a high-pass filter solves most cases.

<div class="callout"><p><strong>Got a great take from a noisy room?</strong> I clean it, tune it and place it in the song without losing its character.</p><a class="cta" href="/mixing-engineer">Mixing and mastering</a></div>
