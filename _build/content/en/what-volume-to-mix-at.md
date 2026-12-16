---
slug: what-volume-to-mix-at
group: a-che-volume-mixare
title: "What volume should you mix at? Monitoring level, equal-loudness curves and tired ears"
seo_title: "What volume should you mix at? The right monitoring level in dB"
description: "What volume to mix and master at: why level changes what you hear, reference dB SPL for a small room, how to calibrate your monitors with an SPL meter and how long you can listen safely."
dek: "The louder you turn it up, the better the mix seems. It is a trap: your ears change their response with level. Here is the volume I work at and how to set it once and for all."
date: 2026-12-14
category: mixing
tutorial: true
howto:
  time: PT20M
  tools: ["SPL meter or the NIOSH SLM app", "Pink noise at −20 dBFS RMS", "Monitor controller or speaker volume knob"]
order: 50
---

<div class="howto-meta"><span><b>Time</b>20 minutes, once</span><span><b>Level</b>Beginner</span><span><b>You need</b>An SPL meter or a measuring app, pink noise and your monitors</span></div>

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>Our hearing is not flat: at low volume we hear less bass and less extreme treble, at high volume everything sounds fuller and better. That is why volume changes mixing decisions.</li>
<li>Studio standards calibrate monitors with pink noise at −20 dBFS RMS: 85 dB SPL per speaker in cinema rooms, 83 in Bob Katz's K-System, less in small rooms.</li>
<li>In practice I almost always work at a medium level, 75 to 80 dB SPL at the listening position, check often at low volume and only go loud for a few seconds.</li>
<li>Ears get tired: 85 dBA for 8 hours is the limit NIOSH recommends, and every 3 dB more halves the time.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F8%2F85%2FOcean_Way_and_Yamaha_NS-10_Monitors_at_Audio_Mix_House%252C_Studio_B_%252813430242813%2529.jpg&amp;w=1351&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F8%2F85%2FOcean_Way_and_Yamaha_NS-10_Monitors_at_Audio_Mix_House%252C_Studio_B_%252813430242813%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F8%2F85%2FOcean_Way_and_Yamaha_NS-10_Monitors_at_Audio_Mix_House%252C_Studio_B_%252813430242813%2529.jpg&amp;w=1351&amp;q=80 1351w" sizes="(max-width: 760px) 100vw, 760px" width="1351" height="900" alt="Yamaha NS-10 studio monitors and main monitors above a mixing console" loading="lazy" decoding="async"><figcaption>Yamaha NS-10s and main monitors on the console: the same mix sounds different on different speakers, but also on the same speakers at different volumes. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Ocean_Way_and_Yamaha_NS-10_Monitors_at_Audio_Mix_House,_Studio_B_(13430242813).jpg" rel="noopener" target="_blank">Audio Mix House</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

It is one of the questions producers who mix their own tracks ask me most: what volume should I work at? It sounds like a matter of taste, yet it changes the mix. The same track, heard at 65 or 90 dB, leads to different decisions on low end, top end, vocal level and compression.

The short answer: **at a medium volume, always the same one, with frequent checks lower down**. The long answer explains why, and how to set that volume with a measurement instead of a feeling.

## Why volume changes what you hear

The human ear is not a measurement microphone. Its sensitivity changes with frequency and with level: at low volume we lose mostly the low frequencies and, to a lesser extent, the very highs. As the volume goes up the response flattens, and the sound seems fuller, richer, better.

Fletcher and Munson measured this as early as 1933; today these curves of equal perceived loudness, called equal-loudness contours, are described by the ISO 226 standard. The practical consequence for anyone mixing is simple:

- **If you mix too loud**, the low end sounds plentiful and you keep it down. At normal volume the mix sounds thin.
- **If you mix too quietly**, it sounds lacking and you push it up. At normal volume the mix booms.
- **If you keep changing the volume**, every comparison is skewed: the louder version always wins.

For the same reason, no comparison between two versions, two plugins or two masters is honest unless it is level-matched. That is why the site has a [loudness-matched A/B reference player](/tools/ab-reference-player).

<blockquote class="pull">Louder always sounds better. The right volume is the one that stops you falling into that trap.</blockquote>

## How loud, in practice

Professional standards start from a calibration: you send pink noise at −20 dBFS RMS to one speaker at a time and adjust the volume until an SPL meter, C-weighted with slow response, reads a set value at the listening position.

| Context | Pink noise at −20 dBFS RMS, per speaker |
|---|---|
| Cinema room, Dolby standard | 85 dB SPL |
| Home theatre, Dolby recommendation | 79 dB SPL |
| Bob Katz's K-System, K-20 | 83 dB SPL |
| Pop, according to Bob Katz | about 77 dB SPL |
| Project studio | lower: for an example room, Sound On Sound gives 76 dB SPL |

The reason small rooms want lower levels is simple: you sit closer to the speakers and the reflections arrive earlier and louder. A volume that is comfortable in a big control room is tiring in a bedroom.

There is one detail the table does not tell you: today's music is much louder than pink noise at −20 dBFS RMS. A modern master can sit 10 dB above it. That is why, beyond calibration, it is worth measuring the track itself while it plays: in my room I almost always work with the music between 75 and 80 dB SPL at the listening position, the level of a lively conversation.

## How to set your volume, step by step

<ol class="steps-list">
<li><div><h3>Get an SPL meter or a measuring app</h3><p>A cheap SPL meter is perfectly fine for this. Alternatively there is the NIOSH SLM app for iPhone, developed by the US occupational safety institute. Set C weighting and slow response, and hold the microphone where your head is when you mix, at ear height.</p></div></li>
<li><div><h3>Generate pink noise at −20 dBFS RMS</h3><p>You can use the <a href="/tools/tone-generator">tone generator on this site</a>: it produces pink noise at a precise level, on the left, right or both channels. Start with the monitor volume low: pink noise is unpleasant.</p></div></li>
<li><div><h3>Calibrate one speaker at a time</h3><p>Send the noise to the left speaker only and raise the volume until you read your chosen value, for example 76 dB SPL in a small room. Repeat with the right one and check that the two readings match. If they differ by more than a dB, check the position and settings of the speakers.</p></div></li>
<li><div><h3>Mark the knob position</h3><p>With a piece of tape or a note on the controller, mark the point you found. From today, that is your zero: you go back to it every time you start work, so the volume does not drift from day to day without you noticing.</p></div></li>
<li><div><h3>Check with music</h3><p>Play a well-mastered reference in your genre and measure the average level at the listening position. If it sits above 85 dB SPL, turn down: you will be working tired after an hour. If you are below 70, you risk overdoing the low end.</p></div></li>
<li><div><h3>Work at the fixed level, check quieter</h3><p>Do most of the work at the marked level. Every now and then turn down 10–15 dB: at low volume you immediately hear if the vocal is too low or the kick disappears. Go loud only for a few seconds, to check the energy of the chorus, then come back down.</p></div></li>
</ol>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F6%2F60%2FDB_meter_%25283593475816%2529.jpg%2F1920px-DB_meter_%25283593475816%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F6%2F60%2FDB_meter_%25283593475816%2529.jpg%2F1920px-DB_meter_%25283593475816%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F6%2F60%2FDB_meter_%25283593475816%2529.jpg%2F1920px-DB_meter_%25283593475816%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1050" alt="Analog SPL meter with a needle and range selector in front of a monitor" loading="lazy" decoding="async"><figcaption>Even a cheap SPL meter is enough to set your working volume once and for all. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:DB_meter_(3593475816).jpg" rel="noopener" target="_blank">Jean-Etienne Minh-Duy Poirrier</a>, <a href="https://creativecommons.org/licenses/by-sa/2.0/" rel="noopener" target="_blank">CC BY-SA 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## Tired ears: breaks and limits

After an hour of continuous listening, even at a reasonable volume, the ear loses sensitivity in the high frequencies. The typical result is a mix that sounds perfect in the evening and harsh and too bright the next morning: you equalised it with tired ears.

NIOSH, the US institute for occupational safety and health, sets its recommended exposure limit at 85 dBA for 8 hours, with a simple rule: every 3 dB more halves the time.

| Average level | Maximum recommended time per day |
|---|---|
| 85 dBA | 8 hours |
| 88 dBA | 4 hours |
| 91 dBA | 2 hours |
| 94 dBA | 1 hour |
| 100 dBA | 15 minutes |

The rules I follow: a few minutes' break every 45–60 minutes, no important decisions on EQ and brightness at the end of the day, and a fresh-eared re-listen the next day before delivering.

## And on headphones?

On headphones measuring is hard, and the risk is turning up without noticing, because you lack the physical sensation of speakers. Set the volume with the same reference track until it sounds as loud as on your monitors, and keep it there. Everything else is in the article on [mixing on headphones](/mixing-on-headphones), and if the room is the problem, in the tutorial on [home studio acoustic treatment](/home-studio-acoustic-treatment).

## The most common mistakes

**Turning up to decide.** Louder, everything sounds better, so every decision made by turning up is biased.

**Changing the volume every session.** Without a fixed reference, every day you start from a different ear and the mix changes direction.

**Always mixing quietly.** Low volume is a valuable check, not a way of working: the low end ends up being too much.

**Ignoring fatigue.** A mix finished at one in the morning after six hours of listening always needs a re-listen the next day.

## Frequently asked questions

**What is the right volume to mix at, in dB?** In a small room, an average music level between 75 and 80 dB SPL at the listening position is a good starting point. Large studios calibrate higher, up to 83–85 dB SPL per speaker with pink noise.

**Is mixing at low volume better?** It is useful for checking balance, but not for all the work: at low volume the ear hears less bass and tends to make you overdo it.

**What volume is mastering done at?** At the same fixed, calibrated level, always the same: in mastering, level-matched comparison with references matters even more.

**Do you really need an SPL meter?** To set your volume once, yes: even a cheap one or a good app will do. After that, the mark on the knob is enough.

<div class="callout"><p><strong>Not sure what you are hearing in your room?</strong> I listen to your mix on a calibrated system and tell you what to change, point by point.</p><a class="cta" href="/mix-feedback">Mix feedback</a></div>

## Sources

- [NIOSH, Understand Noise Exposure](https://www.cdc.gov/niosh/noise/prevent/understand.html)
- [NIOSH Science Blog, noise exposure limits](https://blogs.cdc.gov/niosh-science-blog/2016/02/08/noise/)
- [Bob Katz, monitor calibration with the K-System](https://www.digido.com/ufaqs/monitor-calibration-with-k-system/)
- [Sound On Sound, establishing project studio reference monitoring levels](https://www.soundonsound.com/techniques/establishing-project-studio-reference-monitoring-levels)
