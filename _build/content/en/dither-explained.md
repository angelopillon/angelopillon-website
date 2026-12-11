---
slug: dither-explained
group: dither-quando-usarlo
title: "Dither explained: what it is, when to use it and when to leave it off"
seo_title: "Dither: what it is and when to use it in mastering"
description: "Dither adds a tiny amount of noise to hide the distortion of reducing bit depth. When you need it, when you don’t, which type to choose and the most common mistakes when exporting a master."
dek: "A checkbox in the export window that almost nobody understands. It only matters in one situation, and in that situation it matters a lot."
date: 2026-11-11
category: mastering
order: 47
---

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>Dither is a very low level of noise added when you reduce bit depth, for example from 24 to 16 bits, to turn rounding distortion into smooth, inaudible noise.</li>
<li>Use it once, as the very last step, only when the bit depth goes down; a 24-bit master does not need a 16-bit dither.</li>
<li>Never dither twice, and never dither files that will be processed again, such as stems going to mix or a mix going to mastering.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F3%2F30%2FRendering_audio_on_Cubase%252C_%2540Tom_America.jpg%2F1920px-Rendering_audio_on_Cubase%252C_%2540Tom_America.jpg&amp;w=1400&amp;q=82" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F3%2F30%2FRendering_audio_on_Cubase%252C_%2540Tom_America.jpg%2F1920px-Rendering_audio_on_Cubase%252C_%2540Tom_America.jpg&amp;w=800&amp;q=82 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F3%2F30%2FRendering_audio_on_Cubase%252C_%2540Tom_America.jpg%2F1920px-Rendering_audio_on_Cubase%252C_%2540Tom_America.jpg&amp;w=1400&amp;q=82 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Cubase export window rendering an audio file" loading="lazy" decoding="async"><figcaption>Dither belongs in the final export, after the limiter, only when the bit depth is reduced. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Rendering_audio_on_Cubase,_%40Tom_America.jpg" rel="noopener" target="_blank">Marco Raaphorst</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

Every DAW and every mastering limiter has a dither option. Many people switch it on everywhere, others never touch it. Both are wrong half the time.

## Why dither exists

A digital file stores each sample as a number with a fixed number of bits: 16 bits for CD, 24 bits for most professional work, 32-bit float inside the DAW. When you go from more bits to fewer, the extra information is rounded away. On loud passages nobody hears it. On quiet ones, such as reverb tails, fade-outs and piano decays, rounding creates a harsh, grainy distortion that follows the music.

Dither adds a tiny random noise before the rounding. The error no longer follows the signal, so instead of distortion you get a smooth noise floor far below the music, about −96 dBFS at 16 bits. Ears forgive noise much more than distortion.

## When you need it

| Situation | Dither? |
|---|---|
| 24-bit master to a 16-bit file (CD, some distributors) | Yes, at the very end |
| 32-bit float session exported to 24 bits | Optional; the 24-bit noise floor is already below audibility |
| Master delivered at 24 bits | No 16-bit dither |
| Stems for mixing, mix for mastering | No: export 24 or 32-bit float, no dither |
| MP3 or AAC encoding | No: encoders work from the high-resolution file |

## Which type

**Flat (TPDF) dither** adds white noise and is the safe default. **Noise-shaped dither** moves the noise towards high frequencies, where we hear less, so it sounds quieter. It is a good choice for a final 16-bit master, never for a file that will be processed again, because each new process can bring that shaped noise up.

## The mistakes I see most

- **Dither on the master bus of a mix.** The mix goes on to mastering; dither here only adds noise that will be raised by compression and limiting.
- **Dither twice.** Once in the limiter, once in the export window. Choose one.
- **Processing after dither.** A fade or a normalization after dither undoes its purpose. Dither is the last thing that touches the file, after the true peak limiter.

More on file formats in [master delivery formats](/master-delivery-formats), and you can compare the size of a 16 and a 24-bit file with the [audio file size calculator](/tools/audio-file-size-calculator).

<blockquote class="pull">Dither is the last step of a master, never a step of a mix.</blockquote>

<div class="callout">Need a master in every format a release asks for, 24-bit and 16-bit included? That is part of the job. <a class="cta" href="/#contact">Get in touch</a></div>

## Frequently asked questions

**Can you hear dither?** At normal levels, no. You can hear its absence on quiet fades reduced to 16 bits.

**Do I need dither for Spotify?** If you deliver 24 bits, no 16-bit dither is needed. If your distributor asks for 16 bits, dither once at the end.
