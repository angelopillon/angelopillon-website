---
slug: why-does-my-mix-sound-muddy
group: perche-il-mix-suona-impastato
title: "Why does my mix sound muddy? A ten-minute diagnosis"
seo_title: "Why does my mix sound muddy, thin or flat? Fixes"
description: "Muddy, thin, flat, harsh or muffled mix: a table of symptoms, causes and fixes, plus a ten-minute method to find the track that is creating the problem."
dek: "Muddy, thin, flat, harsh, muffled: different illnesses, with different cures. Before you open another plugin, find out which one you have."
date: 2026-12-23
category: mixing
tutorial: true
howto:
  time: PT10M
  tools: ["DAW", "A reference track", "EQ", "Mono button", "Phone"]
order: 65
---

<div class="howto-meta"><span><b>Time</b>10 minutes</span><span><b>Level</b>Beginner to intermediate</span><span><b>You need</b>Your mix, a reference track, a mono button</span></div>

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>"Muddy" means too much energy between 200 and 500 Hz, almost always added up by many tracks that are innocent on their own.</li>
<li>The most common cause isn't EQ: it is the arrangement, with three instruments in the same octave.</li>
<li>The quickest test: mute one track at a time and listen for the moment the mix opens up.</li>
<li>An EQ on the master hides the problem, it doesn't solve it. Go back to the tracks.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F0%2F02%2FNeve_VR_Legend_72_ch._with_Encore_Automation%252C_Genelec_1039A%252C_Quested_VS2108%252C_Yamaha_NS-10M_Studio_-_Studio_One%252C_Windmill_Lane_Studios%252C_Dublin_%25282017-04-16_%2540pxhere_1392967%2529.jpg%2F1920px-thumbnail.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F0%2F02%2FNeve_VR_Legend_72_ch._with_Encore_Automation%252C_Genelec_1039A%252C_Quested_VS2108%252C_Yamaha_NS-10M_Studio_-_Studio_One%252C_Windmill_Lane_Studios%252C_Dublin_%25282017-04-16_%2540pxhere_1392967%2529.jpg%2F1920px-thumbnail.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F0%2F02%2FNeve_VR_Legend_72_ch._with_Encore_Automation%252C_Genelec_1039A%252C_Quested_VS2108%252C_Yamaha_NS-10M_Studio_-_Studio_One%252C_Windmill_Lane_Studios%252C_Dublin_%25282017-04-16_%2540pxhere_1392967%2529.jpg%2F1920px-thumbnail.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1050" alt="Large Neve console in a recording studio with Yamaha NS-10 and Genelec monitors" loading="lazy" decoding="async"><figcaption>The more tracks you have, the more often mud comes from the sum and not from a single sound. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Neve_VR_Legend_72_ch._with_Encore_Automation,_Genelec_1039A,_Quested_VS2108,_Yamaha_NS-10M_Studio_-_Studio_One,_Windmill_Lane_Studios,_Dublin_(2017-04-16_@pxhere_1392967).jpg" rel="noopener" target="_blank">pxhere</a>, <a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener" target="_blank">CC0</a>, via Wikimedia Commons</span></figcaption></figure>

When someone writes to me "the mix isn't working", the word they use already tells me where to look. Each of these feelings has a frequency range and a typical cause. Recognising it saves you hours.

## Symptom, cause, fix

| How it sounds | Where the problem is | Most likely cause | First fix |
|---|---|---|---|
| Muddy, bloated | too much 200-500 Hz | too many instruments in one octave, unfiltered reverbs | cut 2-3 dB on two or three tracks, high-pass the returns |
| Thin, empty | missing 100-250 Hz | high-pass too high on everything, phase between tracks | lower the high-pass filters, check polarity |
| Flat, lifeless | dynamics and depth | too much compression, everything on one plane | less limiting, automation, different reverbs |
| Harsh, tiring | too much 2-5 kHz | vocal, guitars and cymbals adding up, clipping | dynamic EQ, saturation instead of a boost |
| Muffled, distant | above 5 kHz | too many dark tracks, reverb on everything | open up vocal and snare, dry out the rest |
| Boomy | 40-120 Hz | a room that lies, kick and bass overlapping | compare on headphones, [separate kick and bass](/how-to-mix-kick-and-bass) |

<figure class="fig-plugin fig-plugin--strip"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fc%2Fc8%2FProfessional_equalizer_from_dbx_for_19_inch_rack.jpg%2F1920px-Professional_equalizer_from_dbx_for_19_inch_rack.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fc%2Fc8%2FProfessional_equalizer_from_dbx_for_19_inch_rack.jpg%2F1920px-Professional_equalizer_from_dbx_for_19_inch_rack.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fc%2Fc8%2FProfessional_equalizer_from_dbx_for_19_inch_rack.jpg%2F1920px-Professional_equalizer_from_dbx_for_19_inch_rack.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="380" alt="Close-up of a dbx graphic equaliser with many sliders" loading="lazy" decoding="async"><figcaption>Mud lives in the middle of the keyboard: vocals, guitars, keys and the body of the snare all pass through there. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Professional_equalizer_from_dbx_for_19_inch_rack.jpg" rel="noopener" target="_blank">mytdx 4</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## The ten-minute diagnosis

<ol class="steps-list">
<li><div><h3>Minutes 1-2: compare with a reference</h3><p>Put a track in your genre next to the mix, at the <a href="/tools/ab-reference-player">same loudness</a>. Don't ask which one is better. Ask where yours has more: at the bottom, in the middle or at the top.</p></div></li>
<li><div><h3>Minutes 3-4: listen quietly, then in mono</h3><p>At low volume, mud covers the vocal. In mono, tracks that clash have no sides left to hide in. If the mix turns to paste in mono, the problem is arrangement or phase, not EQ.</p></div></li>
<li><div><h3>Minutes 5-7: mute one track at a time</h3><p>This is the step that saves the most mixes. Loop the busiest section and mute keys, guitars, pads and backing vocals, one by one. When the song suddenly opens up, you have found the culprit. Often it is a track you had forgotten about.</p></div></li>
<li><div><h3>Minutes 8-9: decide what to do with that track</h3><p>In this order: can you remove it in that section? Can you move it an octave? Can you pan it? Only then, cut it with EQ where it covers the vocal.</p></div></li>
<li><div><h3>Minute 10: turn off the reverbs</h3><p>Mute all the returns together. If the mix clears up, the mud was there: high-pass the returns at 250-300 Hz and shorten the tails.</p></div></li>
</ol>

<blockquote class="pull">Mud rarely has a single culprit. It is eight tracks each asking for 1 dB in the same place.</blockquote>

## Why it happens even with good sounds

A well recorded guitar has a warm body at 250 Hz. So does the piano. So does the vocal. In solo they are gorgeous, together they build a wall. Mixing means deciding who keeps that warmth and who gives it up. In solo, that track will sound skinny: that is how it should be.

To know who lives where, keep the [instrument frequency chart](/instrument-frequency-chart-eq) open. And before you boost something, try [taking away from something else](/subtractive-eq).

## What if it is the room?

If the mix sounds perfect in your room and bloated in the car, your speakers are hiding the bass from you, so you added too much. No plugin fixes that while you listen from there. Start with [studio monitor placement](/studio-monitor-placement-small-room), then cross-check on headphones you know well.

## Frequently asked questions

**What frequency should I cut to remove mud?** Usually between 200 and 500 Hz, but on individual tracks and by 2-3 dB. One big cut on the master empties the vocal and the snare too.

**Why does my mix sound good on headphones but bad on speakers?** On headphones left and right don't blend, so overlaps are less obvious and reverbs seem clearer. Check in mono and on a small speaker.

**Can mastering fix a muddy mix?** It can lighten it, it can't separate the instruments. If there is a lot of mud, go back to the mix, or work on groups with [stem mastering](/what-is-stem-mastering).

**Why does my mix sound flat even though it is loud?** Because it is loud all the time. Without a difference between verse and chorus, the ear adapts within seconds: you need [automation](/mix-automation), not more level.

<div class="callout"><p><strong>Can't work out what is wrong?</strong> I send you a written analysis of your mix: what works, what doesn't, and in which order to fix it.</p><a class="cta" href="/mix-feedback">Mix feedback</a></div>
