---
slug: 32-bit-float-explained
group: 32-bit-float-spiegato
title: "32-bit float explained: when it really helps and when it doesn’t"
seo_title: "32-bit float explained: do you need it?"
description: "24-bit vs 32-bit float: why it doesn’t clip, when to use it for recording, exporting and delivery, and the one problem it can never fix for you."
dek: "The format that \"never distorts\" distorts all right, if the damage was done before it. Here is what it really does."
date: 2026-12-27
category: mixing
order: 21
---

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>In 32-bit float, values above zero stay intact. Turn the volume down and they come back clean.</li>
<li>It is most useful inside the DAW and when files travel between mixing and mastering.</li>
<li>It can’t rescue a preamp or a microphone that has already distorted.</li>
</ul></div>

A 24-bit file has a fixed scale: the top is 0 dBFS and anything above is cut off. A 32-bit float file uses a sliding scale, like scientific notation: the precision is still 24 bits, but the zero point can move where it’s needed. In theory that gives you more than 1500 dB of dynamic range, beyond any sound that exists.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F0%2F00%2FMix_Pre_3_Sound_Device.jpg%2F1920px-Mix_Pre_3_Sound_Device.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F0%2F00%2FMix_Pre_3_Sound_Device.jpg%2F1920px-Mix_Pre_3_Sound_Device.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F0%2F00%2FMix_Pre_3_Sound_Device.jpg%2F1920px-Mix_Pre_3_Sound_Device.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="933" alt="Sound Devices MixPre-3 portable recorder with its knobs" loading="lazy" decoding="async"><figcaption>Field recorders adopted 32-bit float early, because out there you can’t redo a take. In the MixPre line it came with version II. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Mix_Pre_3_Sound_Device.jpg" rel="noopener" target="_blank">Jenkuh</a>, <a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener" target="_blank">CC0</a>, via Wikimedia Commons</span></figcaption></figure>

## 16, 24, 32 float

| Format | Theoretical range | Above 0 dBFS | Typical use |
|---|---|---|---|
| 16-bit | 96 dB | cuts | CD, listening |
| 24-bit | 144 dB | cuts | recording, distribution |
| 32-bit float | over 1500 dB | keeps | processing, exchange, field recording |

## Where it makes a difference

1. **Inside the DAW.** Nearly all of them already work in floating point. That’s why a channel can go into the red without harm, as long as you turn the master down. Plugins that emulate analogue gear are another story, since they react to level: read [gain staging](/gain-staging-in-your-daw).
2. **Between mixing and mastering.** If a mix goes 2 dB over zero by mistake, I can recover it whole in 32-bit float. At 24-bit those peaks no longer exist.
3. **Between two programs.** Export, work, import again, with no need for dither each time.
4. **In the field.** Recorders with dual converters capture a whisper and a scream without touching the gain.

## Where nothing changes

- **Listening.** Nobody hears a difference between a 24-bit master and the same one at 32.
- **With an ordinary audio interface.** If the converter is 24-bit, recording in 32 float only makes bigger files: clipping happens earlier, in the converter.
- **On distortion already recorded.** A saturated mic or preamp stays saturated.

## What to send and what to release

For mastering, send 32-bit float, no limiter, no normalising. Distribution nearly always needs 16 or 24-bit, and the mastering engineer does that conversion with the right dither. The reason is in [dither explained](/dither-explained).

<blockquote class="pull">32-bit float is a safety net. It isn’t a way to learn tightrope walking.</blockquote>

## Frequently asked questions

**Should I record at 24-bit or 32-bit float?** With a traditional interface 24-bit is enough: keep peaks around −12 dBFS. 32 float makes sense on recorders designed for it.

**Does 32-bit float sound better than 24-bit?** No, it sounds the same. It is easier to process and more forgiving of level mistakes.

**Should I worry if my mix goes into the red in 32 float?** The file is safe, but turn the master down anyway: someone opening it in software that converts to 24-bit would hear the clipping.

<div class="callout"><p><strong>Want to send me your mix without risking anything?</strong> WAV at 32-bit float, project sample rate, no limiter. I take care of the rest.</p><a class="cta" href="/mastering-engineer">Online mastering</a></div>
