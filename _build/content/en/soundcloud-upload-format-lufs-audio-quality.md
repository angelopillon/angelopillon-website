---
slug: soundcloud-upload-format-lufs-audio-quality
group: soundcloud-formato-lufs-qualita-audio
title: "SoundCloud upload guide: best format, LUFS, and why your track sounds worse"
seo_title: "SoundCloud audio quality: best upload format and LUFS"
description: "What to upload to SoundCloud, how many LUFS to master to, and why your track sounds different: what free and Go+ listeners really hear, with a pre-upload checklist."
dek: "SoundCloud is still the shop window for DJs and producers. But the file you upload isn't the one people hear. Here is what happens in between, according to SoundCloud itself."
date: 2026-12-23
category: loudness
order: 75
---

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>Upload a lossless file: WAV, FLAC, AIFF or ALAC, at least 16 bit and 44.1 kHz. It is also what makes high quality playback possible.</li>
<li>Free listeners get AAC at 160 kbps. Go+ subscribers with high quality switched on get AAC at 256 kbps.</li>
<li>SoundCloud normalises volume on playback and recommends −14 LUFS. A louder club master is turned down, not rejected.</li>
<li>If your track sounds worse, it almost always started from an MP3 or from an over-limited master.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fc%2Fc4%2FPioneer_DDJ-RX_DJ-Controller_%2528front%2529_with_computer_running_mixing_software_Rekordbox.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fc%2Fc4%2FPioneer_DDJ-RX_DJ-Controller_%2528front%2529_with_computer_running_mixing_software_Rekordbox.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fc%2Fc4%2FPioneer_DDJ-RX_DJ-Controller_%2528front%2529_with_computer_running_mixing_software_Rekordbox.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="951" alt="Pioneer DDJ-RX controller connected to a computer running Rekordbox" loading="lazy" decoding="async"><figcaption>For many producers, the first time a DJ hears their track still happens through a SoundCloud link. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Pioneer_DDJ-RX_DJ-Controller_(front)_with_computer_running_mixing_software_Rekordbox.jpg" rel="noopener" target="_blank">Jonn Leffmann</a>, <a href="https://creativecommons.org/licenses/by/3.0/" rel="noopener" target="_blank">CC BY 3.0</a>, via Wikimedia Commons</span></figcaption></figure>

Demos for labels, remixes, sets, private previews: in electronic music everyone still passes through here. So it is worth knowing what SoundCloud does to your file, and what you can do to lose as little as possible.

## What your listeners really hear

SoundCloud keeps your original but doesn't stream it: it creates compressed versions. According to its Help Center:

| Who is listening | Format | Condition |
|---|---|---|
| Free account | AAC 160 kbps | always |
| Go+ with high quality on | AAC 256 kbps | only if you uploaded an eligible file |
| Download, if you enable it | the original file | depends on your plan and settings |

Eligible files are lossless ones, or a 320 kbps MP3, or a 256 kbps AAC. A 128 kbps MP3 gives nobody the better stream, not even paying listeners.

## Why an MP3 is the wrong choice

An MP3 has already had information removed. SoundCloud opens it and compresses it again to AAC, so the losses add up: cymbals turn sandy, reverb tails break up, the attack of the kick softens. With a WAV there is only one compression. The file is bigger, but you upload it once. If you want to know how big, use the [audio file size calculator](/tools/audio-file-size-calculator).

## How many LUFS should you master to?

The official answer is clear: SoundCloud applies loudness normalisation during playback and recommends a master at −14 LUFS with true peak below −1 dBTP. It doesn't publish the exact level at which tracks are played.

In practice, hardly anyone in electronic music releases at −14. A techno or tech house track sits between −9 and −6 LUFS, because that is what it sounds like. What happens to it? It is turned down on playback, and stays the way it is.

My position is the same as for streaming: you master for the music, not for the platform. With a good true peak limiter I keep the ceiling between −0.3 and −0.2 dBTP, and let the service take care of the volume. The technical reason is in [why −1 dBTP isn't a rule](/true-peak-minus-1-dbtp).

<blockquote class="pull">SoundCloud decides the volume on SoundCloud. You decide the impact, in the mix.</blockquote>

## If your track sounds worse after uploading

**Sandy or metallic highs.** You uploaded an MP3, or the master has a lot of energy above 10 kHz and little dynamics. Upload again from the WAV.

**Blurry low end.** Too much sub and a limiter on the edge: the encoder spends its bits where it finds most energy, and everything else pays for it. A high-pass at 25-30 Hz helps, and so does a good balance of [kick and bass](/how-to-mix-kick-and-bass).

**Quieter than the tracks around it.** Either your master is below the reference, or the other track has more midrange. Compare the two files at the [same loudness](/tools/ab-reference-player) before you redo the master.

**Different only on your phone.** That is the speaker, not the platform. Try headphones.

## Before you hit upload

- WAV at 24 or 16 bit, at the project's sample rate
- no clipped samples, checked with the [LUFS meter](/loudness-meter)
- half a second of silence at the start, full tail at the end
- title, artist and BPM spelled correctly, key if it is for DJs
- private track with a secret link, if it is a demo
- a test listen from the link, on another device and logged out

If the link is for a label, read [how to send a demo](/how-to-send-a-demo-to-a-record-label) too: a private streaming link is almost always preferred to an attachment.

## SoundCloud, Beatport or Spotify: do you need different masters?

Not for listening. The same club master works everywhere: Beatport sells it as it is, the others turn it down. A second version only makes sense when a track has two lives, one on the dancefloor and one on headphones. More in [mastering for Beatport or Spotify](/beatport-vs-spotify-mastering).

## Frequently asked questions

**What is the best format for SoundCloud?** WAV or FLAC, at least 16 bit and 44.1 kHz. They are lossless and make the track eligible for high quality playback.

**Does SoundCloud normalise loudness?** Yes, its Help Center says so: a track isn't always played at the level it was mastered. The recommended level for masters is −14 LUFS.

**Why does my track sound worse on SoundCloud than in my DAW?** Because you are hearing a compressed AAC version at a different volume. If the difference is big, check that you uploaded the WAV.

**Is it worth uploading 24 bit?** It is fine, but listeners get AAC anyway. The advantage is having a high quality original stored for the future.

<div class="callout"><p><strong>About to send the track to a label or a DJ?</strong> A master that holds up on headphones, in the car and on the dancefloor, ready to upload.</p><a class="cta" href="/mastering-engineer">Mastering</a></div>

## Sources

- [SoundCloud Help, High Quality Streaming](https://help.soundcloud.com/hc/en-us/articles/360051838074-High-Quality-Streaming)
- [SoundCloud Help, will SoundCloud play my track at the level it's mastered?](https://help.soundcloud.com/hc/en-us/articles/360053660014-Will-SoundCloud-play-my-track-at-the-level-it-s-mastered)
