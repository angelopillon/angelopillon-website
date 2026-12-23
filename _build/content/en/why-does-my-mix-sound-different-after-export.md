---
slug: why-does-my-mix-sound-different-after-export
group: mix-suona-diverso-dopo-esportazione
title: "Why does my mix sound different when I export it? The causes, most likely first"
seo_title: "Why does my mix sound different when I export it?"
description: "Your exported mix sounds different from the DAW? The causes from the most likely, a ten-minute null test, and the right settings in FL Studio, Logic and Ableton."
dek: "It sounds great in the DAW and wrong in the exported file. Before you blame the export, measure it: most of the time the file is identical, and everything else has changed."
date: 2026-12-23
category: tutorial
tutorial: true
howto:
  time: PT10M
  tools: ["DAW", "The exported WAV file", "A gain plugin with polarity invert"]
order: 66
---

<div class="howto-meta"><span><b>Time</b>10 minutes</span><span><b>Level</b>Beginner</span><span><b>You need</b>Your session, the exported file, a gain plugin</span></div>

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>A properly exported 24-bit WAV is identical to what you hear in the DAW: in our test the difference is −136 dB, in other words nothing.</li>
<li>The real causes are almost always the player (equaliser, automatic volume, spatial audio) or a different listening level.</li>
<li>Right after that: room correction left on the master, MP3 instead of WAV, normalisation switched on.</li>
<li>A null test tells you in ten minutes whether the file is really different. If it cancels, the export is innocent.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa2%2FThe_Sanctuary_Studio_Project.jpg%2F1920px-The_Sanctuary_Studio_Project.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa2%2FThe_Sanctuary_Studio_Project.jpg%2F1920px-The_Sanctuary_Studio_Project.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa2%2FThe_Sanctuary_Studio_Project.jpg%2F1920px-The_Sanctuary_Studio_Project.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1046" alt="Home studio with screen, controller, keyboard and studio monitors" loading="lazy" decoding="async"><figcaption>In the DAW you listen through one precise chain. The player on your phone uses another. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:The_Sanctuary_Studio_Project.jpg" rel="noopener" target="_blank">Pwoolfy</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0/" rel="noopener" target="_blank">CC BY-SA 3.0</a>, via Wikimedia Commons</span></figcaption></figure>

This is one of the questions I get most, and the feeling is real: you open the file the next day and the low end is gone, the vocal has stepped back, everything seems smaller. But there is a long way between "it sounds different" and "it is different".

## How much an exported file really changes

For this article the same master was exported in several formats and subtracted from the original. The lower the number, the closer the two files:

| What changes | Difference | Audible? |
|---|---|---|
| WAV 24 bit | −136 dB | no |
| 44.1 → 48 → 44.1 kHz conversion, done well | −154 dB | no |
| WAV 16 bit with dither | −88 dB | no |
| Volume only, +0.1 dB | −39 dB | no |
| Ogg Vorbis 320 kbps | −31 dB | hardly ever |
| Volume only, +0.5 dB | −24.5 dB | yes, it seems "better" |
| MP3 320 kbps | −22 dB | rarely |
| MP3 128 kbps | −16 dB | yes, on cymbals and ambience |

The volume row teaches the most. Half a decibel creates a bigger difference than a 320 kbps Ogg encode, and the ear mistakes it for quality. If the exported file is slightly quieter than the session, it will seem worse even when it is perfect.

<blockquote class="pull">If two files don't play at the same volume, you aren't comparing sound. You are comparing volume.</blockquote>

## The causes, most likely first

**The player changes the sound.** Check automatic volume, equaliser, "sound enhancer" and spatial audio on your headphones. On phones and on Windows one of these is often on without you having chosen it.

**Room correction.** If you run speaker or headphone correction on the master channel, you have two risks: printing it into the file, or hearing it in the DAW but not in the player. It belongs on the monitoring output, never on the master you export.

**A compressed format.** Always compare the WAV, not the MP3, and not the file your messaging app has squeezed again.

**Normalisation.** When it is on, the file comes out louder or quieter than the session. Keep it off.

**The end point.** If you export only the loop region, you cut the tail of the last reverb and the attack of the first hit.

**Plugins that change every pass.** Choruses, tape, free-running LFOs and instruments with random samples never play twice the same. The export is a different take, not a wrong one.

**Hardware and render modes.** External inserts need a real-time bounce. Some plugins raise their quality only on export, so the file can come out slightly smoother.

**Wrong sample rate.** A 48 kHz file played as 44.1 sounds slower and almost a semitone and a half lower. It is rare, but unmistakable.

## The null test, step by step

<ol class="steps-list">
<li><div><h3>Export as WAV</h3><p>24 or 32 bit, at the session's sample rate, with no normalisation and no dither.</p></div></li>
<li><div><h3>Put the file back into the session</h3><p>On a new track, aligned to the sample with the start of the export, no plugins, fader at zero. It has to skip the master effects.</p></div></li>
<li><div><h3>Flip the polarity</h3><p>Use a gain plugin to invert the phase of the exported file, then play it together with the session.</p></div></li>
<li><div><h3>Listen to the silence</h3><p>If you hear nothing, or only a very distant hiss, the file is identical: the problem is how you listen to it. If you hear a thin version of the song, turn the file up or down by a few tenths until it disappears: it was only volume.</p></div></li>
<li><div><h3>Read what is left</h3><p>If only reverbs and modulation remain, those are plugins that change every pass. If a whole track remains, it was muted, soloed or outside the export range.</p></div></li>
</ol>

## The right settings in your DAW

| DAW | Check |
|---|---|
| FL Studio | Tail set to "Leave remainder", resampling on a high sinc value, WAV at 24 or 32 bit |
| Logic Pro | Normalize Off, "Include Audio Tail" on, Offline, or Realtime if you use hardware |
| Ableton Live | Normalize off, a few extra bars of length, sample rate equal to the project |
| Pro Tools | Bounce Mix from the right output, interleaved, selection including the tail |

If you are preparing tracks for an engineer, the full guide is [how to export tracks for mixing and mastering](/export-tracks-for-mixing-and-mastering).

## What if the file is identical but sounds bad in the car?

Then the export is innocent and the problem is translation: your monitoring is hiding something. That is a different story, told in [why a song sounds different in the car](/why-a-song-sounds-different-in-the-car).

## Frequently asked questions

**Why is my song quieter after exporting?** Usually because the player applies normalisation, or because in the DAW you were listening with extra gain after the master fader. Measure the file with the [LUFS meter](/loudness-meter) and compare it with the session.

**Why does my export sound different in FL Studio?** The typical causes are a cut tail, resampling set too low, and plugins that use a different quality in real time and on render. Export a WAV and run the null test.

**Is it better to export offline or in real time?** The result is the same. You only need real time when there is external hardware on your inserts.

**Does a 320 kbps MP3 ruin the mix?** Almost nobody can tell in normal listening. For comparisons and for mastering, always use the WAV.

<div class="callout"><p><strong>Want an opinion on a file that doesn't convince you?</strong> Send me the WAV: I'll tell you whether the problem is in the file, the mix or the listening.</p><a class="cta" href="/mix-feedback">Mix feedback</a></div>
