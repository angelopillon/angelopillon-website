---
slug: pultec-low-end-trick
group: trucco-pultec-basse-frequenze
title: "The Pultec low-end trick: boost and cut the low end at the same frequency"
seo_title: "The Pultec low-end trick: how to use it on kick, bass and mix"
description: "What the Pultec low-end trick is, why boosting and attenuating the same frequency does not cancel out, and how to set it on kick, bass, 808 and the mix bus, with starting values."
dek: "The manual tells you not to do it. Engineers have done it anyway for more than sixty years: boost and cut at the same frequency, for a low end that is fuller and tighter at the same time."
date: 2026-12-12
category: mixing
tutorial: true
howto:
  time: PT15M
  tools: ["Pultec EQP-1A style EQ, hardware or plugin", "DAW", "Spectrum analyzer"]
order: 46
---

<div class="howto-meta"><span><b>Time</b>15 minutes</span><span><b>Level</b>Intermediate</span><span><b>You need</b>A Pultec-style EQ, hardware or plugin</span></div>

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>On the Pultec EQP-1A, low boost and low attenuation are two separate knobs on the same frequency, and the two curves have different shapes: that is why they do not cancel out.</li>
<li>Used together they give a lift below the chosen frequency and a dip just above it: more weight and less mud in one move.</li>
<li>Starting point: 30 or 60 Hz on the kick, 60 or 100 Hz on bass, boost around 4 and attenuation a couple of steps lower.</li>
<li>Always compare at matched volume and check the result in mono and on small speakers.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fba%2FPultec_EQP1.jpg%2F1920px-Pultec_EQP1.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fba%2FPultec_EQP1.jpg%2F1920px-Pultec_EQP1.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fba%2FPultec_EQP1.jpg%2F1920px-Pultec_EQP1.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1050" alt="Pultec EQP-1 series tube equalizer switched on in a studio rack" loading="lazy" decoding="async"><figcaption>A Pultec from the EQP-1 series: on the left, the low section, with boost and attenuation on two separate knobs. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Pultec_EQP1.jpg" rel="noopener" target="_blank">The Midnite Wolf</a>, <a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener" target="_blank">CC0</a>, via Wikimedia Commons</span></figcaption></figure>

The Pultec EQP-1A is a passive equalizer with a tube stage that makes up the level the circuit loses. Pulse Techniques called it a "program equalizer", an EQ for putting the final touch on a whole programme. My studio has a real hardware Pultec in the analog chain, and the move I use most is exactly the one the manual advises against: boosting and cutting the low end at the same frequency.

It is called the Pultec trick, or Pultec low-end trick. It works on kick, bass, 808 and the mix bus, and you can recreate it with emulations too. But it is worth understanding why it works first, otherwise it becomes a preset applied at random.

## How the low section works

The EQP-1A low section has three controls: a knob that selects the frequency between 20, 30, 60 and 100 Hz, a boost knob and an attenuation knob. Unlike almost every modern EQ, boost and cut are not two directions of the same knob: they are two different circuits that share the frequency.

| Control | What it does | Range |
|---|---|---|
| Frequency (CPS) | sets where boost and attenuation work | 20, 30, 60, 100 Hz |
| Boost | rising shelf, with a slight resonance | up to about 13.5 dB |
| Atten | falling shelf, with a different slope | up to about 17.5 dB |

The numbers from 0 to 10 on the knobs are not decibels. That is why the trick is done by ear, not by reading the scale.

## Why boost and cut do not cancel out

The two curves have different shapes and slopes. The boost rises more gently, with a small resonance near the chosen frequency; the attenuation starts and falls in another way. Added together they do not give a flat line: they give a lift on the lowest frequencies and a dip just above the chosen frequency.

Universal Audio, which makes the official emulations, describes it as a resonant dip that tightens the low end while it lifts it. In practice the kick gains weight and tail, while the area just above, where boom and mud live, cleans up. It is the combination you want on the low end almost every time, and that is why the trick has survived every generation of plugins.

<blockquote class="pull">More weight below, less mud above, with two knobs. The rest is dosage.</blockquote>

## How to set it, step by step

<ol class="steps-list">
<li><div><h3>Pick the frequency for the source</h3><p>On kick, start at 60 Hz, or at 30 Hz for an electronic kick with a lot of sub. On electric bass and 808s, try 60 or 100 Hz. On the mix bus, stay at 30 Hz, or at 20 Hz if you only want a little air underneath.</p></div></li>
<li><div><h3>Raise the boost until you feel the weight</h3><p>Leave the attenuation at zero and bring the boost to around 4. Listen to the whole track, not the soloed channel: you are looking for the point where the kick or bass gets full without booming.</p></div></li>
<li><div><h3>Add attenuation below the boost</h3><p>Now raise the attenuation to one or two points below the boost. The boom tightens and the note gets more defined. If the attenuation goes above the boost, the sound hollows out: back off.</p></div></li>
<li><div><h3>Balance it against the rest of the low end</h3><p>The trick changes the relationship between kick and bass. If the two start masking each other, move the frequency of one of them: kick at 60 Hz and bass at 100 Hz, for example, so each has its own zone.</p></div></li>
<li><div><h3>Compare at matched volume</h3><p>The boost adds level, and the original hardware adds about 1.1 dB just by being in the signal path, a behaviour the emulations reproduce too. Lower the output until the perceived volume matches the bypassed signal, then judge.</p></div></li>
<li><div><h3>Check in mono and on small speakers</h3><p>Listen in mono, on headphones and on a phone. On small speakers the sub disappears: what has to survive are the harmonics of the kick and bass. If the trick only added sub you cannot hear, reduce the boost or move up in frequency.</p></div></li>
</ol>

## Source by source

These are starting values on an EQP-1A emulation, to be adjusted by ear:

| Source | Frequency | Boost | Atten | What you are after |
|---|---|---|---|---|
| Acoustic kick | 60 Hz | 4 – 5 | 2 – 3 | weight and tail, less cardboard |
| Electronic kick | 30 Hz | 3 – 4 | 2 | rounder sub, attack intact |
| 808 | 60 Hz | 3 | 1 – 2 | body without hiding the kick |
| Electric bass | 100 Hz | 3 – 4 | 2 – 3 | defined notes, less boom |
| Mix bus | 30 Hz | 1 – 2 | 1 | a little foundation, nothing more |

With 808s there is one more rule: first [tune the kick and 808 to the key of the track](/tuning-kick-and-808). No EQ saves an 808 that is out of tune with the kick.

## Before or after the compressor?

It depends on what you want. Before the compressor, the low boost makes the compression react more and the sound pumps more: that can be a wanted effect on drums. After the compressor, the trick shapes a sound that is already under control and is more predictable. Most of the time I put it after, and use it as a colour EQ, not a corrective one.

## The Pultec in mastering

In mastering I work on the hardware Pultec with very small amounts: half a point of boost at 20 or 30 Hz and a touch of attenuation already change the foundation of a track. At the top, the 16 kHz boost with a broad bandwidth is famous for adding air without harshness. The rest of the chain, from compression to the limiter, is in the article on the [mastering chain](/mastering-chain-order) and in the one on [analog mastering](/analog-mastering).

## Can you do it with any EQ?

The principle, yes: a low shelf boost and a bell cut higher up, around 150-300 Hz, recreate the same shape. What a generic digital EQ does not give you is the behaviour of the original curves and the gentle saturation of transformers and tubes, which makes the low end denser. That is why, even in the mix, I prefer a well-made emulation to a copy of the curve. To revisit the basics, start with [subtractive EQ](/subtractive-eq) and the [instrument frequency chart](/instrument-frequency-chart-eq).

## The most common mistakes

**Too much boost.** Sub you cannot hear on headphones eats headroom and makes the limiter work in mastering. If the master pumps on the kick, the problem often starts here.

**Using it on everything.** Kick, bass, 808 and mix bus all treated the same way end up pushing in the same spot. Choose one source to lead the low end.

**Judging without matching the level.** Louder always sounds better. Without a matched-volume comparison, the trick wins even when it makes the mix worse.

**Not checking mono and small speakers.** The low end decides whether a track sounds right in the car and on a phone: more on that in [why a song sounds different in the car](/why-a-song-sounds-different-in-the-car).

## Frequently asked questions

**Does the Pultec trick work on 808s?** Yes, with smaller amounts: an 808 already has a lot of energy below 60 Hz. Work at 60 Hz and make sure the kick stays clear.

**What is the difference between the EQP-1A and the MEQ-5?** The EQP-1A works on lows and highs, the MEQ-5 on the mids. They are often used as a pair, but the low-end trick belongs to the EQP-1A.

**Do you need the hardware to get the Pultec sound?** No. Modern emulations reproduce the curves and behaviour well. The hardware adds its tube character, which in mastering makes a difference to density and depth.

**Why does the manual say not to use boost and attenuation together?** Because the Pultec was designed with two controls meant for separate uses. The trick came later, from engineers' ears.

<div class="callout"><p><strong>A full, clean low end that still comes through on a phone?</strong> Mixing and mastering through a real analog chain, Pultec included.</p><a class="cta" href="/mixing-engineer">Mixing and mastering</a></div>

## Sources

- [Universal Audio, Pultec EQP-1A manual](https://help.uaudio.com/hc/en-us/articles/7183176266260)
- [Sweetwater, Pultec shootout: boost and attenuation curves](https://www.sweetwater.com/insync/pultec-shootout-with-sound-samples/)
- [Vintage King, the history of the Pultec EQP-1 and EQP-1A](https://vintageking.com/blog/2017/11/pultec-eqp-1-equalizer-history/)
