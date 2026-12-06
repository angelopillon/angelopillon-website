---
slug: natural-vocal-tuning-with-melodyne
group: intonare-la-voce-con-melodyne
title: "Tuning vocals with Melodyne: natural, not robotic"
seo_title: "Natural vocal tuning with Melodyne"
description: "Note-by-note correction, pitch centre, vibrato, transitions, sibilants and timing: how to tune vocals with Melodyne 5 without making them sound artificial."
dek: "Perfect pitch does not exist, and you do not need it. You need a vocal that sounds in tune and alive. This is the method I use with Melodyne on every vocal I mix."
date: 2026-11-26
category: tutorial
tutorial: true
howto:
  time: PT45M
  tools: ["Melodyne 5", "DAW with ARA support", "Headphones or monitors"]
order: 0
---

<div class="howto-meta"><span><b>Time</b>30-60 minutes for a lead vocal</span><span><b>Level</b>Intermediate</span><span><b>You need</b>Melodyne 5 and a DAW, ideally with ARA integration</span></div>

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>Correct note by note, never by selecting everything and snapping it to 100%.</li>
<li>Vibrato and the transitions between notes are the singer’s style: refine them, do not erase them.</li>
<li>Check formants and sibilants separately, before the de-esser and compression.</li>
<li>Make the final call in the mix, at matched volume with the original.</li>
</ul></div>

Vocal tuning is included in every mix I do, and I almost always do it in Melodyne. Not because Auto-Tune is wrong: it is a different tool with a different purpose. Real-time Auto-Tune is often an effect, part of the sound of rap and trap. Melodyne is detail work: you look at every note and decide what to correct and what to leave alone.

The difference between a tuned vocal and a robotic one is not in the software, but in how much you correct. A vocal flattened perfectly onto every semitone sounds fake even with the best algorithm in the world.

<figure class="fig-plugin"><img src="/.netlify/images?url=https%3A%2F%2Fassets.celemony.com%2Fcode%2FCMS-Shoprahmen-M5%3Flanguage%3Den%26dppx%3D2x&amp;w=1200&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fassets.celemony.com%2Fcode%2FCMS-Shoprahmen-M5%3Flanguage%3Den%26dppx%3D2x&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fassets.celemony.com%2Fcode%2FCMS-Shoprahmen-M5%3Flanguage%3Den%26dppx%3D2x&amp;w=1200&amp;q=80 1200w" sizes="(max-width: 760px) 100vw, 760px" alt="Melodyne 5 window with the vocal notes shown as blobs on the pitch grid" width="1200" height="700" loading="lazy" decoding="async"><figcaption>Melodyne 5: every sung note becomes a blob you can move, stretch and refine. <span class="credit">Image: <a href="https://www.celemony.com/en/melodyne/what-can-melodyne-do" rel="noopener" target="_blank">Celemony</a>, press material</span></figcaption></figure>

## The method in eight steps

<ol class="steps-list">
<li><div><h3>Prepare the track</h3><p>Comp first: choose the best parts and consolidate them onto one track. Then open Melodyne, via ARA if your DAW supports it (Logic Pro, Pro Tools, Cubase and Studio One, among others), so the edits follow the session without exporting anything.</p></div></li>
<li><div><h3>Check the detection</h3><p>Use the Melodic algorithm for vocals. Make sure the notes are split where the singer changes note and that sibilants are recognised as such: in Melodyne 5 they appear hatched and are not affected by pitch corrections. Wherever a note is split badly, fix it with the note separation tool.</p></div></li>
<li><div><h3>Set the key</h3><p>Let Melodyne detect the scale or set it yourself, so the grid snaps to the notes of the song’s key rather than to random semitones. If you do not know the key, find it with the <a href="/loudness-meter">LUFS meter with key detection</a>.</p></div></li>
<li><div><h3>Correct note by note</h3><p>With the pitch tool, a double-click moves the centre of the note to the nearest semitone. Do it only on notes that really sound flat or sharp, while listening. Short passing notes often sound better as they are.</p></div></li>
<li><div><h3>Respect vibrato and drift</h3><p>The pitch drift control steadies notes that waver slowly: use it halfway, not all the way. Vibrato is adjusted with the pitch modulation tool: reduce it only if it is too wide. A vocal with no movement sounds sampled.</p></div></li>
<li><div><h3>Look after the transitions</h3><p>The way a singer slides from one note to the next is their style. If a transition sounds odd after correction, soften or shorten it, but do not remove it.</p></div></li>
<li><div><h3>Formants, sibilants and timing</h3><p>If you move a note by more than a semitone, check the formants to avoid the “cartoon voice” effect. Lower sibilants that are too loud with the sibilant balance tool, before the <a href="/de-essing-vocals">de-esser</a>. On timing, only fix attacks that are clearly off: a vocal’s groove should not be quantised.</p></div></li>
<li><div><h3>Listen in the mix and compare</h3><p>Listen to the vocal with the whole song, then compare it with the original at matched volume. If you can hear the correction, you corrected too much. If you cannot hear it but the vocal now sits on the music, you are done.</p></div></li>
</ol>

## Problem by problem

| Problem | Melodyne tool | How to use it |
|---|---|---|
| Flat or sharp note | pitch tool | double-click the note, then refine by ear |
| Note wavers slowly | pitch drift | partial reduction, never 100% |
| Vibrato too wide | pitch modulation | slight reduction |
| Unnatural voice after a shift | formants | bring the formants back towards the original |
| S and Z too loud | sibilant balance | lower the sibilant part of the note |
| Late attack | timing tool | move only the attack, not the whole phrase |
| Notes too loud or quiet | amplitude and leveling macro | even them out without flattening the dynamics |

<figure class="fig-plugin"><img src="/.netlify/images?url=https%3A%2F%2Fassets.celemony.com%2Fcode%2FCMS-Toolkit_M5%3Flanguage%3Den%26dppx%3D2x&amp;w=938&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fassets.celemony.com%2Fcode%2FCMS-Toolkit_M5%3Flanguage%3Den%26dppx%3D2x&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fassets.celemony.com%2Fcode%2FCMS-Toolkit_M5%3Flanguage%3Den%26dppx%3D2x&amp;w=938&amp;q=80 938w" sizes="(max-width: 760px) 100vw, 760px" alt="Blob of a note with its pitch curve and the Melodyne tool palette" width="938" height="697" loading="lazy" decoding="async"><figcaption>The curve inside the blob shows the vibrato and drift of the note: they, more than the centre, are what make a vocal sound real. <span class="credit">Image: <a href="https://www.celemony.com/en/melodyne/what-can-melodyne-do" rel="noopener" target="_blank">Celemony</a>, press material</span></figcaption></figure>

<blockquote class="pull">If you can hear the correction, you corrected too much.</blockquote>

## Melodyne or Auto-Tune?

| | Melodyne | Real-time Auto-Tune |
|---|---|---|
| How it works | note by note, on the recording | in real time, while the vocal plays |
| Typical result | natural, invisible | from transparent to an obvious effect |
| Control | total, on every note | global settings for the whole track |
| When I use it | pop, R&B, rock vocals, backing vocals | rap, trap, when the effect is part of the sound |

I often use them together: Melodyne to fix the notes that need it, Auto-Tune as colour. How I set it up for rap and trap is in the article on [rap and trap vocals with Auto-Tune](/rap-trap-vocals-autotune).

## The most common mistakes

**Selecting everything and snapping to 100%.** The fastest route to a robotic vocal.

**Correcting in solo.** Many tiny inaccuracies disappear once the music is underneath. Correct what you can hear in the mix.

**Forgetting the backing vocals.** Doubles and harmonies that do not match the lead create beating that sounds like bad tuning.

**Starting from a recording with too much reverb.** Melodyne detects notes less accurately and artefacts increase. That is why [recording the vocal well](/how-to-record-vocals-at-home) matters from the start.

## Frequently asked questions

**Does Melodyne make vocals sound fake?** Only if you correct too much. Working note by note and keeping vibrato and transitions, the correction is inaudible.

**Which version of Melodyne do I need for vocals?** For a lead vocal, the pitch and timing functions of the entry-level editions are enough. The higher editions add advanced tools and multitrack editing.

**Is Melodyne or Auto-Tune better?** Melodyne for a natural, precise result, Auto-Tune when the effect is part of the sound. Many mixes use both.

**How long does it take to tune a vocal?** For a three-minute lead vocal, thirty to sixty minutes of careful work. Difficult parts take longer.

<div class="callout"><p><strong>Want a tuned vocal that still sounds human?</strong> Note-by-note tuning in Melodyne, included in the mix, together with compression, space and the analogue chain.</p><a class="cta" href="/mixing-engineer">Mixing and mastering</a></div>

## Sources

- [Celemony, what Melodyne can do](https://www.celemony.com/en/melodyne/what-can-melodyne-do)
- [Celemony Help Center, Melodyne 5 version history](https://helpcenter.celemony.com/M5/doc/melodyneStudio5/en/M5tour_VersionHistory)
