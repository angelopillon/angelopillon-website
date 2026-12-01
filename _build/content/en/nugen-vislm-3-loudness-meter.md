---
slug: nugen-vislm-3-loudness-meter
group: nugen-vislm-3
title: "NUGEN VisLM 3: does the broadcast loudness meter make sense for music?"
seo_title: "NUGEN VisLM 3: what’s new, price and use in mastering"
description: "NUGEN VisLM 3 adds stem monitoring, timestamped notes, QC reports and 9.1.6 support. What changes, what it costs and when it makes sense for music mastering."
dek: "The new version of the reference loudness meter is aimed mainly at post and broadcast. Here is what actually matters if you work on music."
date: 2026-11-19
category: loudness
order: 1
---

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>VisLM 3 came out at the end of October 2026, shown at the AES Show in Nashville, at $499; existing VisLM users upgrade from their NUGEN account.</li>
<li>The main additions: several stems in one instance, timestamped notes on the graph, Loudness QC Report export, LDR measurement and up to 9.1.6 channels.</li>
<li>The classic strengths stay: ReMEM history up to 24 hours, true peak with intersample flags, faster than real-time measurement in AudioSuite.</li>
<li>For music mastering you need integrated, short-term, LRA and true peak: VisLM 3 shines when deliverables are many and must be documented.</li>
</ul></div>

In broadcast and post-production, VisLM has been the reference loudness meter for years. At the end of October 2026 NUGEN Audio released version 3, the first genuinely new one in a long time, and showed it at the AES Show in Nashville. I measure loudness every day, on every master that leaves the studio, so here is what changes and who should spend 499 dollars on it.

<figure class="fig-plugin"><img src="/.netlify/images?url=https%3A%2F%2Fnugenaudio.com%2Fwp-content%2Fuploads%2F2026%2F10%2Fvislm3ui1.jpg&amp;w=1400&amp;q=82" srcset="/.netlify/images?url=https%3A%2F%2Fnugenaudio.com%2Fwp-content%2Fuploads%2F2026%2F10%2Fvislm3ui1.jpg&amp;w=800&amp;q=82 800w, /.netlify/images?url=https%3A%2F%2Fnugenaudio.com%2Fwp-content%2Fuploads%2F2026%2F10%2Fvislm3ui1.jpg&amp;w=1400&amp;q=82 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="NUGEN VisLM 3 loudness meter interface with history graph and loudness readings" loading="lazy" decoding="async"><figcaption>VisLM 3: integrated reading, true peak and loudness history in the same window. <span class="credit">Image: <a href="https://nugenaudio.com/vislm" rel="noopener" target="_blank">NUGEN Audio</a>, press material</span></figcaption></figure>

## What is new in VisLM 3

**Stems in one instance.** A dedicated tab collects readings, history and loudness distribution from several instances of the plug-in: full mix, dialogue, music and effects, all in one window, without a meter on every track.

**Timestamped notes.** Using NUGEN’s Jotter technology you can leave comments and flags right on the history graph, at the exact point in the song or programme.

**Loudness QC Report.** The meter exports a compliance report. For anyone delivering to broadcasters and platforms it replaces screenshots and handwritten logs.

**LDR measurement.** Loudness to dialogue ratio, designed for the new rules on dialogue intelligibility.

**Immersive up to 9.1.6.** On top of 7.1.4, for Dolby Atmos and next-generation formats.

The features that made VisLM a standard are still there: ReMEM history locked to the DAW timecode for up to 24 hours, an integrated reading that updates when you play over an edited section, an AudioSuite version that runs faster than real time, and presets for BS.1770, EBU R128, ATSC A/85 (including the July 2026 revision) and Netflix. Formats are 64-bit AAX, VST3, AU and AudioSuite, on macOS 11 and Windows 10 or later.

## What music mastering really needs

Here is my view. For a single going to Spotify, Apple Music or Beatport you need four numbers: integrated loudness, short-term, loudness range and true peak. Any BS.1770-compliant meter gives you those, including the one already in your DAW. If you want to try, this site has a free [LUFS meter](/loudness-meter) that analyses your file right in the browser.

The point is not the most expensive meter, it is reading the numbers the right way. Two things I repeat often:

**Integrated loudness is not a target.** Platforms normalise: a master at -7 LUFS and one at -10 LUFS end up at the same volume. What counts is how the track sounds after normalisation. More in the article on [LUFS targets for streaming](/lufs-streaming-targets-2026).

**True peak is something to manage, not to fear.** With a good true peak limiter I work with a ceiling between -0.3 and -0.2 dBTP: codec overshoot with a well-built limiter is far smaller than 1 dB, so going down to -1 dBTP just gives loudness away. I explain why in the article on [true peak at -1 dBTP](/true-peak-minus-1-dbtp).

<figure class="fig-plugin"><img src="/.netlify/images?url=https%3A%2F%2Fnugenaudio.com%2Fwp-content%2Fuploads%2F2026%2F10%2Fvislm3ui2.jpg&amp;w=1400&amp;q=82" srcset="/.netlify/images?url=https%3A%2F%2Fnugenaudio.com%2Fwp-content%2Fuploads%2F2026%2F10%2Fvislm3ui2.jpg&amp;w=800&amp;q=82 800w, /.netlify/images?url=https%3A%2F%2Fnugenaudio.com%2Fwp-content%2Fuploads%2F2026%2F10%2Fvislm3ui2.jpg&amp;w=1400&amp;q=82 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="VisLM 3 screen showing the stems view and timestamped notes" loading="lazy" decoding="async"><figcaption>VisLM 3’s stems view: several plug-in instances read together, each with its own history. <span class="credit">Image: <a href="https://nugenaudio.com/vislm" rel="noopener" target="_blank">NUGEN Audio</a>, press material</span></figcaption></figure>

## Where VisLM 3 helps in music too

**Long history.** Seeing short-term loudness across the whole track tells you at once whether the chorus really lifts over the verse or the limiter flattened everything. It is one of the first checks I make when a master “doesn’t breathe”.

**Albums and EPs.** When I master a full record, the job is consistency between tracks. A navigable history and notes on the graph help you remember where to step in, especially during revisions.

**Stem mastering and multiple deliverables.** Main version, instrumental, a cappella, sync version: if you deliver them all and a client asks for documentation, the QC report saves real time.

**Music for picture and Atmos.** If you work on scores, commercials or immersive mixes, 9.1.6 support and LDR are not a luxury.

<blockquote class="pull">The meter tells you how loud the master is. Your ears tell you whether it is right.</blockquote>

## Is it worth 499 dollars?

For post-production, broadcast, podcasts with certified deliveries or music for picture, yes: that is what it was built for. For a producer finishing their own singles, no: a free compliant meter and a good true peak limiter are enough, and the difference comes from how you listen, not how you measure. Production Expert reached a similar conclusion for music-only mastering in its coverage.

## Frequently asked questions

**Does VisLM 3 measure LUFS like other meters?** Yes, it follows ITU-R BS.1770. The numbers should match any compliant meter; what changes is the analysis, history and reporting.

**Is there a demo?** Yes, NUGEN offers a free trial.

**Does it work in Pro Tools as AudioSuite?** Yes, and it measures a file faster than real time.

<div class="callout">Want a master that is loud, clean on true peak and still full of dynamics? Send me your mix. <a class="cta" href="/#contact">Get in touch</a></div>

## Sources

- [NUGEN Audio, VisLM](https://nugenaudio.com/vislm)
- [Mix, NUGEN Audio Launches Next-Gen VisLM 3](https://www.mixonline.com/technology/news-products/nugen-audio-launches-next-gen-vislm-3)
- [Production Expert, NUGEN VisLM 3](https://www.production-expert.com/production-expert-1/nugen-vislm-3-adds-stem-monitoring-ldr-measurement-and-qc-reports)
- [TV Technology, VisLM 3](https://www.tvtechnology.com/production/nugen-audio-unveils-vislm-3-loudness-metering)
