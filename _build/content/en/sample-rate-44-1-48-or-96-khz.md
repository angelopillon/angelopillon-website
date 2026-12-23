---
slug: sample-rate-44-1-48-or-96-khz
group: frequenza-campionamento-44-48-96
title: "44.1, 48 or 96 kHz: which sample rate should you record and mix at?"
seo_title: "Sample rate: 44.1 vs 48 vs 96 kHz for music production"
description: "44.1, 48 or 96 kHz? What sample rate really changes, when a higher rate helps plugins, why upsampling adds nothing, and which rate to use for recording, mixing and delivering a master."
dek: "Higher numbers look better on paper. In a real session the right sample rate is the one that serves the project, and changing it halfway is the only real mistake."
date: 2026-11-13
category: mixing
order: 46
---

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>The sample rate sets the highest frequency a file can hold: about 22 kHz at 44.1 kHz, 24 kHz at 48 kHz, 48 kHz at 96 kHz.</li>
<li>For most music, 44.1 or 48 kHz is enough; 48 kHz is the standard whenever the music will go with video.</li>
<li>Pick a rate at the start, keep it until the master and never upsample a finished recording expecting it to sound better.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F26%2FTASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional%252C_US-2x2_USB_Audio_Interface%252C_TM-80_Condenser_Microphone%252C_TH-02_Headphone_-_2017_NAMM_Show_%25282017-01-20_15.52.21_by_Pete_Brown_%2540_Flickr_32473938735%2529.jpg%2F1920px-TASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional%252C_US-2x2_USB_Audio_Interface%252C_TM-80_Condenser_Microphone%252C_TH-02_Headphone_-_2017_NAMM_Show_%25282017-01-20_15.52.21_by_Pete_Brown_%2540_Flickr_32473938735%2529.jpg&amp;w=1400&amp;q=82" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F26%2FTASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional%252C_US-2x2_USB_Audio_Interface%252C_TM-80_Condenser_Microphone%252C_TH-02_Headphone_-_2017_NAMM_Show_%25282017-01-20_15.52.21_by_Pete_Brown_%2540_Flickr_32473938735%2529.jpg%2F1920px-TASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional%252C_US-2x2_USB_Audio_Interface%252C_TM-80_Condenser_Microphone%252C_TH-02_Headphone_-_2017_NAMM_Show_%25282017-01-20_15.52.21_by_Pete_Brown_%2540_Flickr_32473938735%2529.jpg&amp;w=800&amp;q=82 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F26%2FTASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional%252C_US-2x2_USB_Audio_Interface%252C_TM-80_Condenser_Microphone%252C_TH-02_Headphone_-_2017_NAMM_Show_%25282017-01-20_15.52.21_by_Pete_Brown_%2540_Flickr_32473938735%2529.jpg%2F1920px-TASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional%252C_US-2x2_USB_Audio_Interface%252C_TM-80_Condenser_Microphone%252C_TH-02_Headphone_-_2017_NAMM_Show_%25282017-01-20_15.52.21_by_Pete_Brown_%2540_Flickr_32473938735%2529.jpg&amp;w=1400&amp;q=82 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Compact recording setup with a USB audio interface, condenser microphone and headphones" loading="lazy" decoding="async"><figcaption>The sample rate is set in the session and on the interface before the first take. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:TASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional,_US-2x2_USB_Audio_Interface,_TM-80_Condenser_Microphone,_TH-02_Headphone_-_2017_NAMM_Show_(2017-01-20_15.52.21_by_Pete_Brown_%40_Flickr_32473938735).jpg" rel="noopener" target="_blank">Pete Brown</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

“Should I record at 96 kHz?” comes up in almost every conversation with a producer setting up a home studio. The honest answer is that sample rate matters less than most people think, but it matters in specific places.

## What the sample rate is

Digital audio measures the signal many times per second. To store a frequency you need at least two samples per cycle, so the highest frequency a file can hold is half the sample rate:

| Sample rate | Highest frequency | Typical use |
|---|---|---|
| 44.1 kHz | about 22 kHz | music, CD |
| 48 kHz | about 24 kHz | music, video, broadcast |
| 88.2 / 96 kHz | about 44 / 48 kHz | high-resolution recording, some production work |

Human hearing ends around 20 kHz, and for most adults well below. So 44.1 kHz already covers everything we hear.

## Where a higher rate helps

**Inside some plugins.** Processes that create new harmonics, such as saturation, distortion, clipping and aggressive compression, can generate frequencies above the limit, which fold back down as aliasing. At a higher session rate there is more room before that happens. Most good plugins today solve this with internal oversampling, which is why a 48 kHz session usually sounds the same as a 96 kHz one.

**Heavy time stretching and pitch shifting.** Slowing a recording down a lot, as in sound design, benefits from the extra information.

## What a higher rate costs

Double the sample rate and you double CPU load and disk space. A 24-bit stereo file at 96 kHz takes twice the space of the same file at 48 kHz, and a large session gets heavier for no audible gain. You can check sizes in the [audio file size calculator](/tools/audio-file-size-calculator).

## What I recommend

- **Choose at the start.** 44.1 kHz for music-only projects, 48 kHz if there will be video, or simply 48 kHz for everything.
- **Keep it until the end.** Export stems at the session rate, as I explain in [how to export tracks for mixing and mastering](/export-tracks-for-mixing-and-mastering).
- **Never upsample to “improve” a file.** Converting 44.1 kHz to 96 kHz adds no information, only larger files.
- **Deliver at the session rate.** The master can stay at that rate in 24-bit; distributors and [Apple Digital Masters](/apple-digital-masters-explained) accept high-resolution files.

<blockquote class="pull">Bit depth and good conversion matter more than a big number on the sample rate.</blockquote>

<div class="callout">Not sure your sessions are set up right before sending them to mix? Ask me before you export. <a class="cta" href="/#contact">Get in touch</a></div>

With the same buffer, latency is halved at 96 kHz: the numbers are in the [latency chart](/audio-interface-latency-buffer-size-chart).

## Frequently asked questions

**Does 96 kHz sound better than 48 kHz?** In blind listening the difference on finished music is very small or absent. The advantage is inside some processing, not in playback.

**Can I mix 44.1 and 48 kHz files in one session?** The DAW will convert them, but convert deliberately with a good converter before importing, not on the fly.

**What sample rate for Spotify?** Distributors usually accept 44.1 kHz or higher. Spotify plays its own encoded versions, so deliver the best file you have at its original rate.
