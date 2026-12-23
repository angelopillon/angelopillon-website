---
slug: why-music-sounds-bad-on-tiktok-and-instagram
group: perche-la-musica-suona-male-su-tiktok-e-instagram
title: "Why music sounds bad on TikTok and Instagram, and how to export your video"
seo_title: "Why music sounds bad on TikTok and Instagram: fixes"
description: "Does your music lose quality on TikTok and Instagram Reels? Where it really gets lost, how much double compression costs (measured), and how to export the video."
dek: "In your studio it slams, in the Reel it sounds like it was recorded in a tin can. The apps do compress audio, but most of the damage is usually done before we upload."
date: 2026-12-23
category: loudness
tutorial: true
howto:
  time: PT20M
  tools: ["WAV master", "Video editing app or software", "Phone for the final check"]
order: 58
---

<div class="howto-meta"><span><b>Time</b>20 minutes</span><span><b>Level</b>Beginner</span><span><b>You need</b>Your WAV master, a video editor, your phone</span></div>

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>The apps always re-encode audio. For Reels, Meta's documentation lists AAC at 128 kbps; TikTok doesn't publish an exact figure.</li>
<li>What you can control is what you feed them: start from the WAV and export the video with AAC audio at 320 kbps, 48 kHz.</li>
<li>The worst loss comes from the chain MP3 → editing app → social app: three compressions in a row.</li>
<li>Almost everyone listens on the phone speaker: if your bass has no harmonics, it doesn't exist there.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F92%2FDSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg%2F1920px-DSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F92%2FDSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg%2F1920px-DSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F92%2FDSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg%2F1920px-DSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="931" alt="People filming an evening concert with their smartphones" loading="lazy" decoding="async"><figcaption>Nearly all the music on social media goes through a speaker the size of a fingernail. That is where you need to check. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:DSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg" rel="noopener" target="_blank">PattayaPatrol</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener" target="_blank">CC BY-SA 4.0</a>, via Wikimedia Commons</span></figcaption></figure>

Every time you upload a video, the platform takes it apart and rebuilds it in a lighter format. The audio goes through a new round of compression, and there is nothing you can do about that. But you can decide how many other rounds it has already been through when it gets there. That is the part hardly anyone checks.

## Where quality gets lost

| Step | What happens | How much it costs |
|---|---|---|
| MP3, or a file taken from a chat | first compression, top end already cut | a lot |
| Export from the editing app | low audio bitrate, often without telling you | a lot |
| Platform re-encode | final compression, the same for everyone | medium |
| Volume sliders above 100% | distortion | a lot, if you touch them |
| Phone speaker | sounds below 200-300 Hz disappear | always |

## What double compression costs

For this article an electronic master was compressed once at different qualities, as an editing app would do, and then a second time to AAC at 128 kbps, as a social platform does. The result was then compared with the original. The value is the signal to error ratio: the higher it is, the less was lost.

| Audio in the video you upload | After the second compression | Compared with WAV |
|---|---|---|
| WAV | 16.6 dB | reference |
| AAC 320 kbps | 16.1 dB | −0.5 dB |
| AAC 256 kbps | 15.9 dB | −0.7 dB |
| AAC 192 kbps | 15.5 dB | −1.1 dB |
| AAC 128 kbps | 15.2 dB | −1.4 dB |
| AAC 96 kbps | 13.9 dB | −2.7 dB |

The test uses FFmpeg's AAC encoder: with other encoders the absolute numbers change, the ranking doesn't. At 320 kbps you lose next to nothing compared with WAV. At 96 you carry damage nobody will ever be able to remove.

<blockquote class="pull">You can't choose how the platform compresses. You can choose not to arrive already compressed.</blockquote>

## How to export, step by step

<ol class="steps-list">
<li><div><h3>Start from the WAV master</h3><p>Not from the MP3 you sent to friends, not from the audio of another video. If the song is already out, ask whoever mastered it for the WAV.</p></div></li>
<li><div><h3>Pick the right 15-20 seconds</h3><p>Nobody waits for an intro on social media. Cut where something happens: the start of the chorus, the drop, the line that sticks.</p></div></li>
<li><div><h3>Add a tiny fade</h3><p>Five milliseconds in and out avoid the click at the start of the loop.</p></div></li>
<li><div><h3>Don't raise the volume in the app</h3><p>The master is already at its maximum level. Keep the music slider at 100%: beyond that, it distorts. If the song has to sit under a voice, turn the music down, don't push the voice up.</p></div></li>
<li><div><h3>Export with audio at maximum</h3><p>MP4 video in H.264, vertical 1080 × 1920, AAC audio at 48 kHz and 320 kbps, stereo. If the software only offers "high, medium, low", choose high and check the file.</p></div></li>
<li><div><h3>Switch on high quality uploads</h3><p>Both Instagram and TikTok have a high quality upload option, in the settings or on the posting screen. It mostly concerns the picture, but it saves you one more reduction step.</p></div></li>
<li><div><h3>Listen back on the phone speaker</h3><p>At medium volume, in the kitchen, not on headphones. Can you hear the vocal? Can you recognise the bass? If not, the problem is in the mix, not in the platform.</p></div></li>
</ol>

## A mix that survives on a phone

A smartphone speaker doesn't reproduce 50 Hz. Your sub, there, is silence. Three things make the difference:

- **Harmonics on the bass.** A little [saturation](/saturation-in-mix-and-master) makes it audible between 200 and 800 Hz.
- **Vocal and lead between 1 and 4 kHz**, with no guitars and synths covering them.
- **Mono compatibility.** Many phones sum the channels. Use the [phase analyser](/tools/stereo-phase-analyzer) to make sure nothing vanishes.

You don't need a different master for social media. You need a mix that translates: it is the same reason why [a song sounds different in the car](/why-a-song-sounds-different-in-the-car).

## What about loudness?

A crushed master doesn't come out louder: it comes out more damaged, because lossy compression works worse on signals that are already flat. I keep the same ceiling I use for streaming, between −0.3 and −0.2 dBTP. The details are in [how loud music should be for TikTok, Reels and Shorts](/loudness-for-tiktok-instagram-youtube-shorts).

## Original audio or the official song?

If the track has already been released, use the official sound from the app's library. The video stays linked to the song, people who reuse it bring plays to you and not to an anonymous file, and the clip comes from your distributor, not from your edit. Keep original audio for previews, alternative versions and unreleased music.

## Frequently asked questions

**Why does TikTok lower audio quality?** Because it re-encodes every upload to keep it light and make it start instantly. You can't avoid it, but you can arrive with a clean file.

**What audio format should I use for Reels?** AAC at 48 kHz inside an MP4, at the highest bitrate your software allows, starting from a WAV.

**Why does the bass disappear in my video?** It isn't the compression: it is the phone speaker. Bass has to be made audible with harmonics, not turned up.

**Is it better to upload from the phone or the computer?** The file matters, not the device. Just avoid sending it through a chat: many messaging apps compress it again.

<div class="callout"><p><strong>Want a track that holds up even on a phone speaker?</strong> I check every mix on large and small systems before delivery.</p><a class="cta" href="/mixing-engineer">Mixing and mastering</a></div>

## Sources

- [Meta for Developers, Reel specifications (IG User Media)](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media)
- [The Post Flow, export settings for YouTube, Instagram and TikTok](https://thepostflow.com/post-production/post-production-workflows/export-settings-youtube-instagram-tiktok/)
