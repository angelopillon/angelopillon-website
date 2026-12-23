---
slug: how-to-record-electric-guitar-without-an-amp
group: registrare-la-chitarra-elettrica-senza-ampli
title: "How to record electric guitar without an amp: DI, amp sims and IRs, step by step"
seo_title: "How to record electric guitar at home without an amp"
description: "Record electric guitar at home without an amp: Hi-Z input, DI level, amp simulators, impulse responses and real doubles, with the settings I use in the studio."
dek: "No microphone, no neighbours knocking, and a tone you can still change when the mix is finished. As long as you get the boring part right: the clean guitar."
date: 2026-12-23
category: tutorial
tutorial: true
howto:
  time: PT45M
  tools: ["Audio interface with Hi-Z input", "Short cable", "Amp simulator", "Impulse responses", "DAW"]
order: 68
---

<div class="howto-meta"><span><b>Time</b>45 minutes</span><span><b>Level</b>Beginner to intermediate</span><span><b>You need</b>An interface with an instrument input, an amp simulator, new strings</span></div>

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>Plug into the instrument input (Hi-Z or INST), never into line: with the wrong impedance the guitar loses top end and attack.</li>
<li>Always record the clean DI, with peaks between −12 and −6 dBFS, and use the amp sim for monitoring only. You choose the amp later.</li>
<li>The cabinet matters more than the amp: change the impulse response before you touch the EQ.</li>
<li>Less distortion than you want, and doubles played twice, not copied.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F54%2FTelecaster_Thinline_type_guitar_with_pedalboard_%2528SecretPreamp%252CMXR10BandEQ%252CSupa-Trem%252CPOG2%252CSP_Comp%252CTuner%252CBigSky%252CSeaMachine%252CGigaDelay%252CTimmyOverdrive%252CBroadcast%252CVolumPedal%2529_-_The_Smith_Center%252C_Las_Vegas_%25282017-04-29_10.28.27_piqsels.com_en%2529.jpg%2F1920px-thumbnail.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F54%2FTelecaster_Thinline_type_guitar_with_pedalboard_%2528SecretPreamp%252CMXR10BandEQ%252CSupa-Trem%252CPOG2%252CSP_Comp%252CTuner%252CBigSky%252CSeaMachine%252CGigaDelay%252CTimmyOverdrive%252CBroadcast%252CVolumPedal%2529_-_The_Smith_Center%252C_Las_Vegas_%25282017-04-29_10.28.27_piqsels.com_en%2529.jpg%2F1920px-thumbnail.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F54%2FTelecaster_Thinline_type_guitar_with_pedalboard_%2528SecretPreamp%252CMXR10BandEQ%252CSupa-Trem%252CPOG2%252CSP_Comp%252CTuner%252CBigSky%252CSeaMachine%252CGigaDelay%252CTimmyOverdrive%252CBroadcast%252CVolumPedal%2529_-_The_Smith_Center%252C_Las_Vegas_%25282017-04-29_10.28.27_piqsels.com_en%2529.jpg%2F1920px-thumbnail.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="801" alt="Telecaster Thinline style guitar lying next to a pedalboard" loading="lazy" decoding="async"><figcaption>Guitar, cable, pedals: everything before the amp still matters when the amp is a plugin. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Telecaster_Thinline_type_guitar_with_pedalboard_(SecretPreamp,MXR10BandEQ,Supa-Trem,POG2,SP_Comp,Tuner,BigSky,SeaMachine,GigaDelay,TimmyOverdrive,Broadcast,VolumPedal)_-_The_Smith_Center,_Las_Vegas_(2017-04-29_10.28.27_piqsels.com_en).jpg" rel="noopener" target="_blank">piqsels</a>, <a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener" target="_blank">CC0</a>, via Wikimedia Commons</span></figcaption></figure>

I have been playing guitar for twelve years, and in my studio I always record the clean DI, even when I already know which sound I want. The reason is simple: you can change the amplifier until the last day of the mix, but not the hands. With today's emulations, UAD and Neural DSP in my case, the weak point is no longer the virtual amp. It is how you go into it.

## What you really need

An audio interface with an instrument input, a short cable and an amp simulator. That's it. The instrument input has a high impedance, usually one million ohms, which is what a pickup expects to see: it is the equivalent of the jack on an amplifier. Into a line input the same guitar turns dull and rubbery, and no plugin gives back what it lost.

## The process, step by step

<ol class="steps-list">
<li><div><h3>Prepare the guitar</h3><p>New strings, intonation checked, tuning verified on every take. A DI is merciless: everything an amp hides, you can hear here.</p></div></li>
<li><div><h3>Use the right input and set the level</h3><p>Switch on INST or Hi-Z, guitar volume and tone on full. Play the loudest part you need and keep peaks between −12 and −6 dBFS. Never in the red: a clipped DI becomes ugly distortion underneath the good one.</p></div></li>
<li><div><h3>Use the amp sim for monitoring only</h3><p>Insert it on the track, don't print it. You play with the finished sound in your headphones, and the clean guitar goes to disk. If you feel a delay, lower the buffer: the numbers are in the <a href="/audio-interface-latency-buffer-size-chart">latency chart</a>.</p></div></li>
<li><div><h3>Choose the amp for the part, not for taste</h3><p>First question: what is the role of this guitar? A rhythm part that fills wants mids, an arpeggio wants space and little distortion, a solo wants sustain. The table below is a starting point.</p></div></li>
<li><div><h3>Change the cabinet before the EQ</h3><p>An impulse response, or IR, is the sonic snapshot of a cabinet captured by a microphone. It is half of the tone. Try three or four IRs on the same part before you open an equaliser.</p></div></li>
<li><div><h3>Trim the extremes</h3><p>High-pass between 80 and 110 Hz, low-pass between 8 and 11 kHz. The fizz that makes people say "you can tell it's fake" almost always lives above 9 kHz.</p></div></li>
<li><div><h3>Play the doubles twice</h3><p>Two different takes, one hard left and one hard right, better still with two guitars or two pickups. Copying and nudging the same track only creates phase problems.</p></div></li>
<li><div><h3>Give it a room</h3><p>A real amp stands in a space. A short reverb, 0.4-0.8 seconds, very low in level, removes the "guitar glued to your ear" effect.</p></div></li>
</ol>

<blockquote class="pull">You can change the amp the day before mastering. You can't change the hands. That is why you record the DI.</blockquote>

## Starting points by role

| Role | Guitar and pickup | Virtual amp | Distortion |
|---|---|---|---|
| Clean pop, funk | Stratocaster, in-between positions | clean American | almost none |
| Arpeggios, indie | Telecaster or P90 | low-gain British | light |
| Rock rhythm | bridge humbucker | British, 60s-70s | medium |
| Solo | neck humbucker | pushed British, plus delay | medium-high |
| Metal | bridge humbucker, heavy strings | modern high-gain | less than you think |

In the studio I have a Les Paul Standard '60s with Custombucker pickups, an American Professional Stratocaster and a Telecaster Thinline with P90s. What I have learned is that the choice of pickup is worth more than ten minutes of EQ, and you make it before you hit record.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa9%2FKeith_Richards%2527_1959_Gibson_Les_Paul_Standard%2528serial_9_3182%2529_-_Play_It_Loud._MET_%25282019-05-13_19-09-12_by_Eden%252C_Janine_and_Jim%2529.jpg%2F1920px-Keith_Richards%2527_1959_Gibson_Les_Paul_Standard%2528serial_9_3182%2529_-_Play_It_Loud._MET_%25282019-05-13_19-09-12_by_Eden%252C_Janine_and_Jim%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa9%2FKeith_Richards%2527_1959_Gibson_Les_Paul_Standard%2528serial_9_3182%2529_-_Play_It_Loud._MET_%25282019-05-13_19-09-12_by_Eden%252C_Janine_and_Jim%2529.jpg%2F1920px-Keith_Richards%2527_1959_Gibson_Les_Paul_Standard%2528serial_9_3182%2529_-_Play_It_Loud._MET_%25282019-05-13_19-09-12_by_Eden%252C_Janine_and_Jim%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa9%2FKeith_Richards%2527_1959_Gibson_Les_Paul_Standard%2528serial_9_3182%2529_-_Play_It_Loud._MET_%25282019-05-13_19-09-12_by_Eden%252C_Janine_and_Jim%2529.jpg%2F1920px-Keith_Richards%2527_1959_Gibson_Les_Paul_Standard%2528serial_9_3182%2529_-_Play_It_Loud._MET_%25282019-05-13_19-09-12_by_Eden%252C_Janine_and_Jim%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="930" alt="1959 Gibson Les Paul Standard with Bigsby vibrato on dark acoustic panels" loading="lazy" decoding="async"><figcaption>Keith Richards' former 1959 Les Paul, on show at the Metropolitan Museum: humbuckers, mahogany and a lot of sustain. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Keith_Richards'_1959_Gibson_Les_Paul_Standard(serial_9_3182)_-_Play_It_Loud._MET_(2019-05-13_19-09-12_by_Eden,_Janine_and_Jim).jpg" rel="noopener" target="_blank">Eden, Janine and Jim</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## The most common problems

| How it sounds | Why | What to do |
|---|---|---|
| Fake and fizzy | too much distortion, unfiltered highs | less gain, low-pass at 8-10 kHz, another IR |
| Thin and dull | line input instead of instrument | switch on Hi-Z and record again |
| Muddy in the chorus | too many distorted tracks | two wide guitars beat six in the centre |
| Noisy | single coils near screens and power supplies | turn 90 degrees, noise gate before the amp |
| Cold | no ambience | short reverb, a touch of tape |

Once the parts are recorded, the next step is the guide to [mixing distorted guitars](/how-to-mix-distorted-guitars).

## When you still need a real amp

When the sound comes from the relationship between guitar, speaker and room: controlled feedback, a cranked valve combo, a band playing together. In every other case the performance and the choice of IR make the difference. And if you find the right amp tomorrow, with the DI in your pocket you can send it in there and record it again.

## Frequently asked questions

**What is a DI?** It is the direct recording of the guitar, clean, with no amp and no effects. Always keep it, because it lets you change the sound at any time.

**Can I record guitar without an audio interface?** Yes, with a USB guitar cable or adapter connected to your computer or phone. It is fine for capturing ideas; for a release, an interface with a good instrument input is better.

**Are free impulse responses any good?** Yes, and most amp simulators include excellent ones. Knowing five of them well beats owning five hundred.

**What level should I record guitar at?** Peaks between −12 and −6 dBFS on the DI. If the amp sim has an input control, adjust the response there, not with the recording level.

<div class="callout"><p><strong>Need a real guitar on your track?</strong> Rhythm parts, arpeggios and solos played by me, delivered as WAV with the clean DI.</p><a class="cta" href="/music-production">Production and guitars</a></div>
