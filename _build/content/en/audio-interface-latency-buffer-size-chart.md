---
slug: audio-interface-latency-buffer-size-chart
group: latenza-scheda-audio-buffer
title: "Audio interface latency: buffer size chart, how many ms you can hear, how to cut it"
seo_title: "Audio interface latency: buffer size chart in ms"
description: "How many milliseconds is a 64, 128 or 512 sample buffer? A chart at 44.1, 48 and 96 kHz, how much latency you notice when singing or playing, and how to cut it."
dek: "You sing and hear yourself late, or the DAW crackles. It is the same slider, set to the wrong side. Here are the numbers, and what to use when you record and when you mix."
date: 2026-12-23
category: tutorial
tutorial: true
howto:
  time: PT15M
  tools: ["Audio interface with its own driver", "DAW", "Cable for a loopback test"]
order: 69
---

<div class="howto-meta"><span><b>Time</b>15 minutes</span><span><b>Level</b>Beginner</span><span><b>You need</b>Your audio interface, your DAW, an up-to-date driver</span></div>

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>Buffer latency = samples ÷ sample rate. 128 samples at 48 kHz is 2.7 ms, which becomes at least 5.3 for the round trip.</li>
<li>Record at 64 or 128 samples. Mix at 512 or 1024: you don't need low latency there.</li>
<li>Singers on headphones are the most sensitive. If you hear a delay, switch on your interface's direct monitoring.</li>
<li>Clicks and dropouts mean the buffer is too small for the work your CPU is doing.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F58%2FFocusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_%2528by_Matt_Vanacoro%2529.jpg%2F1920px-Focusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_%2528by_Matt_Vanacoro%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F58%2FFocusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_%2528by_Matt_Vanacoro%2529.jpg%2F1920px-Focusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_%2528by_Matt_Vanacoro%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F58%2FFocusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_%2528by_Matt_Vanacoro%2529.jpg%2F1920px-Focusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_%2528by_Matt_Vanacoro%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="933" alt="Focusrite Forte USB audio interface next to a keyboard" loading="lazy" decoding="async"><figcaption>Everything you hear on headphones while recording passes through here twice: once in, once out. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Focusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_(by_Matt_Vanacoro).jpg" rel="noopener" target="_blank">Matt Vanacoro</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

Latency is the time between singing or playing a note and hearing it on your headphones. The computer doesn't work sample by sample: it collects them in groups, the buffer, processes them and sends them back out. The bigger the group, the calmer the computer, and the longer you wait.

## The chart: how many milliseconds is your buffer?

<!--grid-->

| Buffer | 44.1 kHz | 48 kHz | 96 kHz | Round trip at 48 kHz | Like standing at |
|---|---|---|---|---|---|
| **32** | 0.7 ms | 0.7 ms | 0.3 ms | 1.3 ms | 0.5 m |
| **64** | 1.5 ms | 1.3 ms | 0.7 ms | 2.7 ms | 0.9 m |
| **128** | 2.9 ms | 2.7 ms | 1.3 ms | 5.3 ms | 1.8 m |
| **256** | 5.8 ms | 5.3 ms | 2.7 ms | 10.7 ms | 3.7 m |
| **512** | 11.6 ms | 10.7 ms | 5.3 ms | 21.3 ms | 7.3 m |
| **1024** | 23.2 ms | 21.3 ms | 10.7 ms | 42.7 ms | 14.6 m |
| **2048** | 46.4 ms | 42.7 ms | 21.3 ms | 85.3 ms | 29.3 m |

The first three columns are the delay of a single buffer. In reality you go through at least two, one in and one out: that is the "round trip" column. Converters and a driver safety margin add a little more, usually between 1 and 3 ms.

The last column turns the number into something familiar: sound travels about 34 centimetres per millisecond in air. Playing guitar with 10.7 ms of latency is like standing less than four metres from the amp. Nobody on a stage calls that a delay.

## How much latency is too much?

It depends on what you do and how you listen. A study by Lester and Boley, presented at the Audio Engineering Society, found that acceptable latency ranges from 42 ms down to less than 1.4 ms depending on the instrument and the monitoring, and that people tolerate more delay from wedges than from in-ears. These are the practical limits I suggest:

| What you do | Stay below | Why |
|---|---|---|
| Singing on headphones | 5 ms, or direct monitoring | your voice reaches you instantly through your skull and adds to the late one |
| Drums, percussion, finger drumming | 6-8 ms | attack is everything |
| Guitar or bass through an amp sim | 10 ms | like standing three metres from the amp |
| MIDI keys and synths | 10-12 ms | soft attacks are forgiving |
| Mixing and editing | doesn't matter | you are listening, not playing |

## How to reduce it, step by step

<ol class="steps-list">
<li><div><h3>Use the right driver</h3><p>On Windows choose the manufacturer's ASIO driver, not the generic one. On a Mac, Core Audio takes care of it. This step makes the biggest difference, more than USB versus Thunderbolt.</p></div></li>
<li><div><h3>Lower the buffer only while recording</h3><p>Start at 128 samples. If the computer copes, go to 64. If you hear clicks, go back up. When the take is done, return to 512 or 1024.</p></div></li>
<li><div><h3>Switch on low latency mode</h3><p>Look-ahead limiters, linear phase EQs, de-noisers and convolution reverbs add delay that the buffer setting doesn't show. Almost every DAW has a mode that suspends them while you record: use it, or bypass them by hand.</p></div></li>
<li><div><h3>Go for direct monitoring</h3><p>Many interfaces send the microphone to the headphones without passing through the computer: almost zero latency. Interfaces with DSP do the same with compression and reverb on. I work with a UA Apollo, which does exactly that: the singer hears a finished sound with no delay.</p></div></li>
<li><div><h3>Freeze the heavy tracks</h3><p>Synths and long plugin chains eat CPU. Freeze or bounce them before you lower the buffer.</p></div></li>
<li><div><h3>Measure the real latency</h3><p>Connect an output to an input with a cable, play a click and record it on another track. The gap between the two is the delay your DAW isn't compensating. If it is more than a few samples, correct it in the audio settings.</p></div></li>
</ol>

<blockquote class="pull">Small buffer when you play, large buffer when you mix. That is the only rule to remember.</blockquote>

## Does latency ruin the recording?

Normally not. The DAW knows how much delay the interface introduces and shifts the recorded track back, so it stays in time. The only problem is what you hear while playing, but that changes how you play: people who hear themselves late tend to slow down.

If your tracks are always late against the click, the driver is reporting the wrong value. The cable test tells you in a minute.

## Is it worth working at 96 kHz for lower latency?

With the same buffer the delay halves, but the computer has twice as many samples to process, so it often forces you into a larger buffer. The gain is small and the files double in size. Choose your sample rate for other reasons: they are in [44.1, 48 or 96 kHz](/sample-rate-44-1-48-or-96-khz).

## Frequently asked questions

**What buffer size should I use to record vocals?** 64 or 128 samples at 48 kHz, or the interface's direct monitoring with any buffer. The second way is the most comfortable for singers.

**What buffer size is best for mixing?** 512 or 1024 samples. The CPU can breathe and you can run more plugins. The exported audio is identical whatever the buffer.

**Why do I hear clicks and crackles?** The computer can't fill the buffer in time. Raise it, freeze heavy tracks, close other programs and plug the interface straight into the computer, with no hub.

**Does Thunderbolt have lower latency than USB?** It can, but driver quality matters most. A good USB interface beats a Thunderbolt one with a mediocre driver.

<div class="callout"><p><strong>Recorded at home and want it to sound like a record?</strong> Send me the tracks: I clean them, align them and take them to a finished mix and master.</p><a class="cta" href="/mixing-engineer">Mixing and mastering</a></div>

## Sources

- [Lester and Boley, The Effects of Latency on Live Sound Monitoring, AES 123](https://aes2.org/publications/elibrary-page/?id=14256)
- [ProSoundWeb, putting latency into context](https://www.prosoundweb.com/a-matter-of-timing-clarifying-latency-and-putting-it-into-context/)
