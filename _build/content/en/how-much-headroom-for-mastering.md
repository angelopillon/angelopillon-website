---
slug: how-much-headroom-for-mastering
group: headroom-per-il-mastering
title: "Headroom for mastering: how much to leave, and why −6 dB is a myth"
seo_title: "How much headroom for mastering? The −6 dB myth, tested"
description: "How many dB of headroom do you need before mastering? The same mix exported from +6 to −24 dBFS and compared: the results, a simple rule and what to send."
dek: "\"Leave 6 dB of headroom\" is the most repeated and least explained advice in mastering. We exported the same mix at seven levels and in three formats to see what really changes."
date: 2026-12-23
category: mastering
order: 61
---

<div class="tldr"><span class="box__title">In short</span>
<ul>
<li>In a 32-bit float WAV headroom isn't an issue: a file exported at +6 dBFS and one at −24 dBFS, brought back to the same volume, are identical.</li>
<li>At 24 bit any peak between −1 and −12 dBFS is fine. The only mistake you can't undo is going over zero.</li>
<li>What matters isn't the spare dB, it's having no limiter on the master and a mix that breathes.</li>
<li>In practice: 32-bit float if you can, otherwise 24 bit with peaks around −3 or −6. And no normalisation.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F24%2FVU_meter_%2526_Peak_lamp%252C_TL_Audio_VTC%252C_Metway_Studios.jpg%2F1920px-VU_meter_%2526_Peak_lamp%252C_TL_Audio_VTC%252C_Metway_Studios.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F24%2FVU_meter_%2526_Peak_lamp%252C_TL_Audio_VTC%252C_Metway_Studios.jpg%2F1920px-VU_meter_%2526_Peak_lamp%252C_TL_Audio_VTC%252C_Metway_Studios.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F24%2FVU_meter_%2526_Peak_lamp%252C_TL_Audio_VTC%252C_Metway_Studios.jpg%2F1920px-VU_meter_%2526_Peak_lamp%252C_TL_Audio_VTC%252C_Metway_Studios.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1050" alt="Backlit TL Audio VU meter with its red peak light on" loading="lazy" decoding="async"><figcaption>The PEAK light of an analog console: there, going over the limit really does distort. Inside a DAW it is a different story. <span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:VU_meter_%26_Peak_lamp,_TL_Audio_VTC,_Metway_Studios.jpg" rel="noopener" target="_blank">Jeremy Keith</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

Headroom is the space between the highest peak in your mix and digital zero. If the peak hits −6 dBFS, you have 6 dB of headroom. So far, so simple. The trouble is the rule built on top of it: "leave 6 dB, or the engineer can't work".

That isn't true, and it can be measured.

## The test: one mix, seven levels, three formats

For this article the same electronic track was exported at different levels and formats, brought back to the same volume and subtracted from the original. What remains is the difference: the lower the number, the closer the two files. Below −100 dB nobody can hear it.

| Exported file | Peak | Difference from the original | Audible? |
|---|---|---|---|
| WAV 32-bit float | +6 dBFS | −152 dB | no |
| WAV 32-bit float | −6 dBFS | −152 dB | no |
| WAV 32-bit float | −24 dBFS | −152 dB | no |
| WAV 24 bit | 0 dBFS | −128 dB | no |
| WAV 24 bit | −6 dBFS | −121 dB | no |
| WAV 24 bit | −12 dBFS | −115 dB | no |
| WAV 24 bit | −24 dBFS | −103 dB | no |
| WAV 24 bit | 6 dB over zero | −29.5 dB | yes, it is distortion |
| WAV 16 bit | −6 dBFS | −79 dB | borderline, in the tails |

Two things stand out. First: at 32-bit float the level changes nothing, not even above zero. Second: at 24 bit, going 6 dB lower costs about 6 dB of precision, but you start from so far down that it doesn't matter. The only row to avoid is the file that went over zero: those clipped peaks are gone for good.

<blockquote class="pull">A premaster that is too quiet takes a second to turn up. A clipped one can't be repaired.</blockquote>

## Where the −6 dB rule comes from

It has three origins, all reasonable and all outdated:

- **16 bit.** With less resolution, levels mattered more and people looked for a compromise between noise and safety.
- **Analog.** Consoles and tape distort progressively near the limit, so everyone worked with a margin.
- **Convenience.** Saying "leave 6 dB" is quicker than explaining formats, and it keeps away people who export with a limiter at zero.

As a safety margin it still works. As a technical requirement it doesn't: if your mix peaks at −2 dBFS and it is clean, there is no need to turn it down to please me.

## When level really matters

**When you export at 24 bit.** There, zero is a wall. Check that the master never went into the red, and look at the file with the [LUFS meter](/loudness-meter), which flags clipped samples.

**When plugins emulate hardware.** A modelled compressor or tape machine reacts to input level. If the mix goes in too hot, they saturate sooner than you want. That is the real reason why [gain staging](/gain-staging-in-your-daw) still matters.

**When the signal goes through analog gear.** In my chain the audio leaves the computer and enters real machines: I set the right level before the converter myself, whatever the level of the file you sent.

## If the master is in the red

Don't pull down the individual faders: you would change how the tracks push into buses and compressors, and so the mix itself. Put a gain plugin at the end of the master chain and take off the dB you need, or export at 32-bit float. The balance stays identical.

And if the red comes from the limiter you added "to hear how it will turn out", switch it off before exporting. Do send me the limited version too, as a reference: it tells me where you want to go.

## What to send for mastering

| Item | What works | What to avoid |
|---|---|---|
| Format | WAV 32-bit float or 24 bit | MP3, 16-bit WAV |
| Sample rate | the one of the project | converting before sending |
| Peaks | below zero, ideally between −1 and −12 dBFS | clipped 24-bit files |
| Master bus | light compression, if it is part of the sound | limiter, clipper, normalisation |
| Tails | 2 seconds of silence at the end | a chopped ending |

The other mistakes I see most often are in [premaster mistakes](/premaster-mistakes).

## Frequently asked questions

**How many dB of headroom should I leave for mastering?** With a 24-bit WAV, keep peaks between −1 and −12 dBFS, with no limiter. With a 32-bit float WAV the level makes no difference.

**Are −6 dBFS and −6 LUFS the same thing?** No. dBFS measures the peak, LUFS the average perceived loudness. A mix peaking at −6 dBFS can sit at −18 LUFS. The difference is explained in [LUFS explained](/lufs-explained).

**My mix goes over zero in the DAW: is it ruined?** Not if you export at 32-bit float: the signal above zero stays intact and comes back when you turn it down. If you export at 24 or 16 bit, the peaks are cut off for good.

**Should I normalise before sending the file?** No. Normalising only changes the volume and can push peaks to zero without giving you anything in return.

<div class="callout"><p><strong>Is the mix ready, but you aren't sure about the level?</strong> Send it as it is: I check levels, format and clipping before I start the master.</p><a class="cta" href="/mastering-engineer">Mastering</a></div>
