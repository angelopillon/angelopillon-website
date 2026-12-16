---
slug: mastering-chain-order
group: catena-mastering-ordine
title: "The mastering chain: the order of processors, explained by a mastering engineer"
seo_title: "Mastering chain: the right order of processors"
description: "The order of processors in a mastering chain: corrective EQ, compression, tonal EQ, saturation, stereo imaging, clipper and limiter, dither. With the hybrid chain I use and starting values."
dek: "In mastering every processor works on the whole track, so the order matters even more than in the mix. Here is the typical chain, link by link, and how I build it in my studio."
date: 2026-12-15
category: mastering
tutorial: true
howto:
  time: PT60M
  tools: ["DAW or mastering editor", "EQ with mid/side mode", "Bus compressor", "Saturator or tape emulation", "True peak limiter", "LUFS meter"]
order: 52
---

<div class="howto-meta"><span><b>Time</b>One hour per track</span><span><b>Level</b>Advanced</span><span><b>You need</b>A mid/side EQ, a bus compressor, a saturator, a true peak limiter and a LUFS meter</span></div>

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>The typical order: corrective EQ, compression, tonal EQ, saturation, stereo imaging, clipper and limiter, dither. Loudness and true peak measurement closes the chain.</li>
<li>First you fix the problems, then you add cohesion, then colour and density; the limiter comes last and brings up the level without changing the sound.</li>
<li>In mastering the moves are small: 1–2 dB of compression, EQ from half a dB to a dB and a half, a few dB of limiting.</li>
<li>My true peak ceiling is −0.3/−0.2 dBTP with a true peak limiter and oversampling; the loudness is set by the genre, not by a fixed number.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fd%2Fde%2FManley_%2528AES_124%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fd%2Fde%2FManley_%2528AES_124%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fd%2Fde%2FManley_%2528AES_124%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1446" alt="Rack of Manley mastering processors with a Massive Passive equalizer and a Variable Mu compressor" loading="lazy" decoding="async"><figcaption>A Manley chain in a rack: Backbone switcher, an equalizer from the Massive Passive family, SLAM! limiter and Variable Mu. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Manley_(AES_124).jpg" rel="noopener" target="_blank">Hens Zimmerman</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

In the mix, each processor works on one track. In mastering, each processor works on the whole song: one dB of EQ changes the kick, the vocal and the cymbals at once, and a compressor reacting to the low end moves the guitars too. That is why the order of the chain matters more than anywhere else in production.

There is no single order that works for every record, but there is a logic: **first fix the problems, then add cohesion, then colour and density, and only at the end bring up the level**. The limiter is the last link, and it should never do the others' work.

## The chain in one table

| # | Processor | Purpose | How much, usually |
|---|---|---|---|
| 1 | Corrective EQ | resonances, boom, low end in mono | narrow cuts of 1–2 dB, only where needed |
| 2 | Compression | cohesion, dynamic control | 1.5–2:1 ratio, 1–2 dB of gain reduction |
| 3 | Tonal EQ | overall balance | broad shelves of 0.5 to 1.5 dB |
| 4 | Saturation or tape | density, harmonics, glue | just enough that you only notice it in bypass |
| 5 | Stereo imaging | width, only if needed | minimal moves, checking mono |
| 6 | Clipper and limiter | final level and true peak | 1–2 dB at the clipper, 2–4 dB on peaks at the limiter |
| 7 | Dither | reducing resolution | only when reducing bit depth |

## The chain, step by step

<ol class="steps-list">
<li><div><h3>Listen and pick your references</h3><p>Before inserting any processor, listen to the whole mix on several systems and pick two or three mastered references in the genre. Always compare them at matched loudness, otherwise the louder track wins: the <a href="/tools/ab-reference-player">A/B player on this site</a> does it automatically. The whole method is in the article on <a href="/reference-tracks">reference tracks</a>.</p></div></li>
<li><div><h3>Correct with EQ</h3><p>The first link removes problems: a resonance in the mids, boom between 100 and 200 Hz, piercing sibilance. Small, narrow cuts, never more than needed. I often use mid/side here: low end below 100–120 Hz in the centre makes the track more solid and safer in mono. More in the article on <a href="/mid-side-eq-mastering">mid/side EQ in mastering</a>.</p></div></li>
<li><div><h3>Add cohesion with compression</h3><p>A bus compressor with a low ratio, 1.5 or 2:1, attack between 10 and 30 ms to let the transients through, and auto release or release timed to the track. 1–2 dB of gain reduction on the loudest passages is enough: the track tightens and breathes as one. If a single frequency range is the problem, a dynamic EQ is better than a multiband: the differences are in <a href="/multiband-compression-vs-dynamic-eq">multiband compression or dynamic EQ</a>.</p></div></li>
<li><div><h3>Balance with tonal EQ</h3><p>Now you work on the overall colour, with broad curves: a little weight below, a little air above, a small presence correction. Passive Pultec-style EQs are perfect, because their shelves are wide and musical. Half a dB to a dB and a half: in mastering, one dB is a lot. The most famous move is the <a href="/pultec-low-end-trick">Pultec low-end trick</a>.</p></div></li>
<li><div><h3>Add density with saturation or tape</h3><p>Tape or a light saturator adds harmonics, rounds off the hardest transients and makes the low end denser. You can tell the right amount when you remove the processor, not when you insert it. More detail in the article on <a href="/saturation-in-mix-and-master">saturation in mixing and mastering</a>.</p></div></li>
<li><div><h3>Widen only if needed</h3><p>If the mix is already open, leave the stereo image alone. If it is narrow, a light widening of the mids and highs, never the lows. Check mono every time: a wide master that loses the vocal in mono is a wrong master. The method is in <a href="/stereo-width-without-phase-problems">how to make a mix wider without phase problems</a>.</p></div></li>
<li><div><h3>Bring up the level with clipper and limiter</h3><p>A light clipper can shave 1–2 dB of very short peaks before the limiter, which then works better and pumps less. Then the limiter, in true peak mode with oversampling, with the ceiling at −0.3/−0.2 dBTP: with a well-made true peak limiter, codec overshoot is far smaller than a dB, and a −1 dBTP ceiling gives away loudness for no reason. More in <a href="/clipper-vs-limiter">clipper or limiter</a>, in the <a href="/mastering-limiter-settings">limiter tutorial</a> and in the article on <a href="/true-peak-minus-1-dbtp">true peak</a>.</p></div></li>
<li><div><h3>Apply dither and measure</h3><p>Dither only goes on when you reduce resolution, from 32 bit to 24 or 16 for example, and it is always the last processor. Then measure: integrated and short-term loudness, LRA and true peak, with the <a href="/loudness-meter">LUFS meter on this site</a> or your own. Finally, listen to the whole track again at matched volume with the references, on several systems.</p></div></li>
</ol>

<blockquote class="pull">The limiter brings up the level. If it also has to provide glue, density and brightness, something before it did not do its job.</blockquote>

## My hybrid chain

In my studio the chain is hybrid: an analog part and a digital part. Every machine has a precise role.

- **SSL Fusion**: glue and depth, the first step in making the mix sound like a record.
- **API 2500**: bus compression and punch, for a track that drives without getting squashed.
- **Tape machine**: harmonics and low-end density.
- **Pultec**: tone shaping, broad and musical.

In the digital domain I work with UAD, FabFilter, Waves and Ozone 12, for surgical corrections, mid/side, limiting and metering. The order changes from track to track, but the logic is the one in the table: problems are solved first, the digital limiter closes the chain. If you want to know what each machine really does, there is the article on [analog mastering](/analog-mastering).

<figure class="fig-web"><img src="/assets/img/studio-2-1400.webp" srcset="/assets/img/studio-2-900.webp 900w, /assets/img/studio-2-1400.webp 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Angelo Pillon adjusting the analog chain in his mixing and mastering studio" width="1400" height="840" loading="lazy" decoding="async"><figcaption>In my studio, at the analog chain: every knob moves only a little, but on the whole track.</figcaption></figure>

## When the order changes

**Saturation before compression.** If I want the compressor to glue the added harmonics too, the tape goes first. The sound gets more compact and less open: I do it on more aggressive genres.

**Tonal EQ before compression.** A boost before the compressor makes it react more to that area. Useful when I want the compression to follow the kick or the vocal, risky if the boost is in the low end.

**Mid/side before everything.** If the mix has a lot of sub on the sides, I bring it to the centre at the start: a compressor reacting to out-of-phase lows works badly for the rest of the chain.

**No compression at all.** Some mixes are already compact: compressing them further takes the life out. Good mastering also knows when not to insert a processor.

## How loud should the master be

The final loudness depends on the genre and on where the track will go. For club electronic music my references sit between −7 and −9 LUFS integrated, depending on the project; for acoustic pop, jazz or more dynamic music, much less. Streaming platforms normalise the volume, so a louder master does not sound louder on Spotify, but it can sound denser or more squashed. More in [how loud should your master be](/how-loud-should-your-master-be) and in the article on [LUFS and streaming in 2026](/lufs-streaming-targets-2026).

## The most common mistakes

**The limiter doing everything.** 8–10 dB of limiting on an unprepared mix gives a master that pumps and distorts. Density is built earlier.

**Too many processors.** Every link adds a small compromise. A chain of four well-chosen processors sounds better than one of twelve.

**Comparisons at different volumes.** A louder master always seems better. Every comparison, with the mix and with references, has to be loudness-matched.

**Forgetting mono and true peak.** A master that hollows out in mono or goes over the true peak ceiling sounds bad exactly where people listen: in the car, on a phone, on streaming.

## Frequently asked questions

**In what order do EQ and compressor go in mastering?** Usually corrective EQ before the compressor and tonal EQ after. That way the compressor does not react to the problems and the colours do not get squashed.

**Does the limiter always go last?** Yes, before only the dither. After the limiter, any processor can push the peaks back over the true peak ceiling.

**How many LUFS should a master have?** It depends on the genre: for club electronic music often between −7 and −9 LUFS integrated, for more dynamic genres less. What matters is how it sounds after the platforms' normalisation, not the number.

**Do you need an analog chain for a good master?** No, you can master well entirely in the box. Analog adds depth and density that are hard to get otherwise, which is why I use it, but the ears of whoever is working matter more.

<div class="callout"><p><strong>Want a loud, deep, clean master, ready for streaming and the club?</strong> Mastering with a hybrid analog and digital chain, true peak under control, Apple Digital Masters certified.</p><a class="cta" href="/mastering-engineer">Mastering</a></div>
