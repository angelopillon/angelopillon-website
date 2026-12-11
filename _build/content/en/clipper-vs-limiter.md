---
slug: clipper-vs-limiter
group: clipper-vs-limiter
title: "Clipper or limiter? How to get loudness without killing the punch"
seo_title: "Clipper vs limiter in mixing and mastering"
description: "A clipper cuts peaks instantly and adds harmonics, a limiter turns them down with attack and release. How they sound, where each one belongs and how to combine them for a loud master that still hits."
dek: "Clippers are back in fashion, and not by chance. Used well, they let a master get louder without the pumping of a limiter pushed too hard. Used badly, they turn a mix into fizz."
date: 2026-11-07
category: mastering
order: 48
---

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>A clipper cuts every sample above the threshold instantly, with no attack or release: it keeps the punch but adds harmonic distortion.</li>
<li>A limiter turns the level down with lookahead and a release time: it is cleaner, but pushed hard it pumps and softens transients.</li>
<li>The best of both: a clipper shaves the shortest peaks by one or two decibels, then a true peak limiter finishes the job with a ceiling between −0.3 and −0.2 dBTP.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fb1%2FAvalon_Design_AD2055_Equalizer%252C_AD2044_Opto-Compressor%252C_Neve_33609J_Stereo_Limiter_Compressor%252C_Avex_Honolulu_Studios.jpg%2F1920px-Avalon_Design_AD2055_Equalizer%252C_AD2044_Opto-Compressor%252C_Neve_33609J_Stereo_Limiter_Compressor%252C_Avex_Honolulu_Studios.jpg&amp;w=1400&amp;q=82" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fb1%2FAvalon_Design_AD2055_Equalizer%252C_AD2044_Opto-Compressor%252C_Neve_33609J_Stereo_Limiter_Compressor%252C_Avex_Honolulu_Studios.jpg%2F1920px-Avalon_Design_AD2055_Equalizer%252C_AD2044_Opto-Compressor%252C_Neve_33609J_Stereo_Limiter_Compressor%252C_Avex_Honolulu_Studios.jpg&amp;w=800&amp;q=82 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fb1%2FAvalon_Design_AD2055_Equalizer%252C_AD2044_Opto-Compressor%252C_Neve_33609J_Stereo_Limiter_Compressor%252C_Avex_Honolulu_Studios.jpg%2F1920px-Avalon_Design_AD2055_Equalizer%252C_AD2044_Opto-Compressor%252C_Neve_33609J_Stereo_Limiter_Compressor%252C_Avex_Honolulu_Studios.jpg&amp;w=1400&amp;q=82 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Rack of hardware with an Avalon equalizer, an opto compressor and a Neve 33609 limiter compressor" loading="lazy" decoding="async"><figcaption>Hardware limiters such as the Neve 33609 react with a release time; a clipper does not. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Avalon_Design_AD2055_Equalizer,_AD2044_Opto-Compressor,_Neve_33609J_Stereo_Limiter_Compressor,_Avex_Honolulu_Studios.jpg" rel="noopener" target="_blank">Justin De La Ornellas</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

Drums are the hardest thing to make loud. A snare hit is a peak that lasts a few milliseconds and carries very little energy, but it sets the ceiling for everything else. How you deal with those peaks decides whether a loud master still hits or just sounds dense.

## What a clipper does

A clipper is the simplest dynamic processor: everything above the threshold is cut. There is no attack and no release, so the gain reduction happens on the sample and disappears on the next one. The waveform of the snare keeps its shape, only the very top is gone.

The price is distortion. Cutting the top of a waveform creates new harmonics. On very short peaks you don’t hear them as distortion but as extra edge. On longer sounds, such as bass, vocals or sustained synths, you hear it immediately as fizz.

**Hard clipping** cuts flat; **soft clipping** rounds the corner and sounds smoother. Good clippers use oversampling to keep the new harmonics from folding back as aliasing.

## What a limiter does

A limiter is a very fast compressor with an infinite ratio. It sees peaks coming through lookahead, turns the whole signal down just before them and lets it come back up with a release time. It distorts much less, but when it works hard it can pump, and it softens transients because it turns down the attack of the snare together with everything else.

## How to combine them

The order that works for me in mastering:

1. **Clipper first, gently.** One or two decibels of gain reduction, only on the fastest peaks. If you can hear it working on vocals or bass, back off.
2. **True peak limiter last.** A few decibels at most, with the ceiling between **−0.3 and −0.2 dBTP**. The clipper can create inter-sample peaks, and the true peak limiter catches them, as I explain in [true peak and the −1 dBTP myth](/true-peak-minus-1-dbtp).
3. **Compare at the same loudness.** Louder always sounds better. Match levels before you judge, as in the [A/B reference player](/tools/ab-reference-player).

In a mix, a clipper on the drum bus or on single drum hits does the same job earlier and leaves less work for the master.

## When not to clip

Acoustic music, jazz, classical and anything where dynamics are the point: here the limiter alone, used lightly, is the right choice. And never clip the master of a mix you are sending to mastering; leave the peaks around −6 dBFS, as I explain in [limiter settings for mastering](/mastering-limiter-settings).

<blockquote class="pull">The clipper takes off the sharpest peaks, the limiter keeps the ceiling. Neither one should ever be the sound.</blockquote>

<div class="callout">Want a master that is loud and still punches? That balance is exactly what I work on. <a class="cta" href="/#contact">Get in touch</a></div>

## Frequently asked questions

**Is clipping bad?** Digital overs on the output are bad. A clipper used on purpose, by a decibel or two on short peaks, is a standard tool.

**Clipper before or after the limiter?** Before. The limiter, with a true peak ceiling, must be the last processor in the chain.

**How much clipping is too much?** When you can hear it on sustained sounds such as vocals and bass, it is too much.
