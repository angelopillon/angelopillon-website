---
slug: loudness-for-tiktok-instagram-youtube-shorts
group: loudness-tiktok-instagram-youtube
title: "How loud should music be for TikTok, Instagram Reels and YouTube Shorts?"
seo_title: "LUFS for TikTok, Reels and YouTube Shorts: what to use"
description: "TikTok and Instagram publish no number, YouTube turns down anything above about −14 LUFS. What each app does to your master and why the phone matters more."
dek: "Most people will first hear your song in a 15-second clip on a phone speaker. That is where a master is really tested, and the answer is not a special loudness number."
date: 2026-11-15
updated: 2026-12-23
category: loudness
order: 45
---

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>Use your <strong>streaming master</strong>: for today’s music that usually means between <strong>−8 and −11 LUFS</strong>, with the true peak between −0.3 and −0.2 dBTP. You do not need a file for every app.</li>
<li><strong>YouTube Shorts</strong> turns down whatever goes above about −14 LUFS and does not raise the rest. <strong>Instagram</strong> brings Reels to the same average level without saying which. <strong>TikTok</strong> states nothing.</li>
<li>So a louder master does not make the clip play louder. What makes the difference is how it comes across on the phone speaker.</li>
<li>Measured: of a pure 50 Hz sub, almost nothing is left on a phone. With the right harmonics you can follow the bass line.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F9f%2FWoman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg%2F1920px-Woman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg&amp;w=1400&amp;q=82" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F9f%2FWoman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg%2F1920px-Woman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg&amp;w=800&amp;q=82 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F9f%2FWoman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg%2F1920px-Woman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg&amp;w=1400&amp;q=82 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Person listening to music on a smartphone with earphones" loading="lazy" decoding="async"><figcaption>Short videos are heard on phones, often on the built-in speaker: that is the real test of a master. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Woman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg" rel="noopener" target="_blank">Shixart1985</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

“Do I need a louder master for TikTok?” is one of the questions I get most from artists promoting a release. The short answer is no. The long answer explains what each app really does to the volume, why the clip still sounds worse than it should, and what helps.

## What each app does to your song’s loudness

| App | Official number | If you upload loud | If you upload quiet | Who adjusts the volume | How to check |
|---|---|---|---|---|---|
| YouTube Shorts | not published; the observed reference is about −14 LUFS | it is turned down | it stays quiet | the player, while you watch | “Stats for nerds” in the browser |
| Instagram Reels | not published | it is brought to the common level | it is brought to the common level | the phone, using data stored in the file | you cannot see it |
| TikTok | not published | no stated rule | no stated rule | not stated | you cannot see it |

**YouTube** is the only one that lets you check. Open the video in a browser, right-click and choose “Stats for nerds”: if you read “content loudness 5.0 dB”, your video is 5 dB above the reference and will be turned down by 5 dB. If the value is negative, it stays as it is.

**Instagram** changed the rules without many musicians noticing. In 2023 Meta’s engineers explained that Reels and Stories use the xHE-AAC codec, which brings every video to the same average level right on the phone. They did not write down the number.

**TikTok** publishes nothing. You will find charts online that give −14 LUFS as its official rule: it is not.

## What happens to your master on YouTube

<!--grid-->

| Your master | YouTube | You hear it at |
|---|---|---|
| **−6 LUFS** | −8 dB | −14 LUFS |
| **−8 LUFS** | −6 dB | −14 LUFS |
| **−11 LUFS** | −3 dB | −14 LUFS |
| **−14 LUFS** | 0 dB | −14 LUFS |
| **−18 LUFS** | 0 dB | −18 LUFS |

The −6 master and the −11 one arrive at the same volume. The first gets there after losing its peaks and its breath, so it sounds flatter among the others. On the other hand, a master that is too quiet stays quiet: below −14 LUFS, on YouTube, you really do lose out.

## So what LUFS should you use?

I do not make separate masters for social apps, and I advise against it. The file you send to Spotify and Apple Music is the right file for clips too, as long as it is made properly:

- **Sensible loudness for the genre.** Between −8 and −11 LUFS for almost all of today’s music. The full reasoning is in [how loud your master should be](/how-loud-should-your-master-be).
- **True peak between −0.3 and −0.2 dBTP** with a good true peak limiter. It leaves the encoder enough room without throwing away level.
- **A clip that starts well.** If you use the chorus, make sure it stands up on its own, without the build-up that introduces it in the full song.

## The phone speaker test, measured

A phone speaker reproduces almost nothing below 200 Hz and is often mono. To see how much that matters, for this article the same 50 Hz bass note was tested in different versions, at matched level, and filtered below 250 Hz, which is roughly what a small speaker does. It is a simulation, not the measurement of one specific phone. This is what is left:

| The bass, on the same note | What is left on the phone |
|---|---|
| Pure sine, a sub with no harmonics | −56 dB: gone |
| Light saturation | −40 dB: almost gone |
| Medium saturation | −29 dB: a hint |
| Heavy saturation | −18 dB: you can follow the line |
| A sound rich in harmonics, like a sawtooth | −10 dB: it is there |

No limiter can win back those 56 dB. Harmonics can, because they sit higher up, where the phone can reach. That is why an 808 with a bit of distortion is still recognisable in a Reel, and a perfectly clean one is not.

The other two things to check:

- **Mono.** Anything wide with negative correlation shrinks or cancels. Check the master in mono, as I explain in [phase and mono compatibility](/phase-and-mono-compatibility).
- **Vocal level.** On a small speaker the voice is everything. If you have to strain to hear the words in the clip, the voice is too low in the mix, not too quiet in the master.

## How to check a clip before you post it

<ol class="steps-list">
<li><div><h3>Measure the master</h3><p>Drop it into the <a href="/loudness-meter">LUFS meter</a> and look at the integrated value and the true peak. The <a href="/tools/streaming-loudness-calculator">streaming loudness calculator</a> tells you what each platform will do with it.</p></div></li>
<li><div><h3>Cut the clip from the master, not from an MP3</h3><p>Leave the music volume at 100% in the editing app. Beyond that, it distorts.</p></div></li>
<li><div><h3>Upload it where only you can see it</h3><p>On YouTube as a private video, on TikTok with the visibility set to “Only you”. That way you hear it after the app’s own compression.</p></div></li>
<li><div><h3>Listen on the phone, next to two others</h3><p>Medium volume, no headphones, right before and right after two clips in the same genre. Clear voice? Recognisable bass? Then it is ready.</p></div></li>
</ol>

<blockquote class="pull">A clip sounds good on a phone when the mix translates, not when the master is louder.</blockquote>

If the problem isn’t loudness but quality, start from [why music sounds bad on TikTok and Instagram](/why-music-sounds-bad-on-tiktok-and-instagram): it has the export settings step by step.

<div class="callout"><p><strong>Promoting a release with short videos?</strong> I master for streaming and phone speakers at the same time.</p><a class="cta" href="/#contact">Get in touch</a></div>

## Frequently asked questions

**What LUFS for TikTok?** TikTok publishes no target. Use your streaming master, usually between −8 and −11 LUFS: extreme loudness brings no advantage after re-encoding.

**What LUFS for Instagram Reels?** Meta does not give the number, but it states that Reels and Stories are brought to the same average level on the phone. Uploading louder does not make it play louder.

**What LUFS for YouTube Shorts?** YouTube turns down whatever goes above about −14 LUFS and does not raise the rest. Just do not go below that level.

**Should I master to −14 LUFS for social media?** No. It is the level YouTube plays at, not a mastering target. A pop song at −14 only risks sounding weak next to the others.

**Do I need a separate master for Instagram Reels?** No. A master that translates on phones works everywhere.

**Why is my song quieter than others on TikTok?** Almost always because of the volume slider in the app’s editor, lowered to make room for the voice, or because the mix is short on midrange. Check those before you raise the master.

**Why does my song sound worse in a Reel than on Spotify?** Re-encoding, the phone speaker and often a clip that starts in the middle of a phrase. Check translation in mono and on a phone before blaming the master.

## Sources

- [Meta Engineering, xHE-AAC on Facebook and Instagram](https://engineering.fb.com/2023/04/11/video-engineering/high-quality-audio-xhe-aac-codec-meta/)
- [Fora Soft, loudness levels by platform, November 2026](https://www.forasoft.com/learn/audio-for-video/articles-audio/lufs-targets-per-platform-2026)
