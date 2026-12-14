=== hub ===
## Why these tools exist

I take measurements every day: loudness before and after mastering, correlation on a wide mix, the tempo of a delay, the pitch of a kick. These are the versions of those checks I wanted to be able to hand to clients: free, with no sign-up, and without uploading anyone’s unreleased music anywhere.

## How they work

Every tool runs in your browser. Audio files are decoded and analyzed on your computer with the Web Audio API and are never sent to a server. The tools that make sound themselves, the tone generator, the speaker test and the metronome, also synthesize it right in the browser.

## What they don’t replace

A meter tells you where a track stands, not whether it sounds good. Use the numbers to check your ears, then trust your ears. When the numbers and your ears disagree and you can’t tell why, that is exactly the kind of problem I solve in mixing and mastering.

=== meter ===
## What the numbers mean

- **Integrated** is the loudness of the whole track, gated so that silence and quiet intros don’t drag it down. It is the number streaming platforms use to set your playback level.
- **Short-term max** is the loudest 3-second stretch, usually the drop or the chorus. **Momentary max** is the loudest 400 ms.
- **True peak** is the highest point of the reconstructed waveform, measured with 4× oversampling as BS.1770 specifies. **Sample peak** is the highest sample value. When true peak reads higher, the waveform overshoots between samples.
- **LRA**, the loudness range, is the spread between the quieter and the louder parts: the 10th to the 95th percentile of short-term loudness, as in EBU Tech 3342.
- **Width (S/M)** compares the side signal with the mid. Lower means narrower.
- **Key** and **tempo** are estimates, with a confidence level for the key. Treat them as a starting point.

## Targets are references, not goals

The target buttons (Streaming −14, Apple −16, Club −9 or a custom value) only set what the readout compares against. A streaming platform plays a −9 LUFS master at −14; it doesn’t reward a master that gets there on its own. The platform table shows what each service does to your file: the gain it applies, the level it plays at and where the peaks end up.

## Checks and comparison

The checks flag clipping, DC offset, phase and mono problems, an unusual peak-to-loudness ratio and a true peak above the ceiling. I master with a true peak ceiling of −0.3 to −0.2 dBTP and a true peak limiter; [How loud should your master be](/how-loud-should-your-master-be) explains why.

Drop a commercial reference in the comparison panel to see both tracks side by side. Matching the short-term loudness of your drop to the reference tells you more than matching the integrated.

## Accuracy and privacy

The meter decodes your file in the browser, resamples it to 48 kHz and applies the K-weighting, gating and true peak oversampling of ITU-R BS.1770-4. A stereo 997 Hz sine at −20 dBFS reads −20.0 LUFS, as it should. Your audio never leaves your computer.

=== stereo ===
## What it measures

- **Average and lowest correlation:** how alike the left and right channels are, from +1 (mono) through 0 (unrelated) to −1 (opposite polarity).
- **Time below zero:** the share of the track with negative correlation. Those moments lose level, or vanish, in mono.
- **Balance:** whether one channel is louder than the other.
- **Width (S/M):** side energy relative to mid energy.
- **Mono fold-down:** how much quieter the track gets when summed to mono, in LU. Fully uncorrelated material loses 3 LU; a bigger loss means out-of-phase content.
- **Per band:** correlation, width and share of energy in six bands, from sub to air.
- **Correlation over time** and a **vectorscope** of the loudest eight seconds, to find exactly where the image falls apart.

## How to read it

A healthy mix sits mostly between about +0.3 and +0.9. Short dips towards zero in reverb tails are normal. Below 200 Hz, correlation should stay above +0.7: club systems sum the sub to mono, and a wide low end gets weaker on exactly the systems where it matters most. The analyzer flags negative correlation for more than 5% of the track and a mono loss above 3.5 LU.

## Listen to what disappears

Switch between **Stereo**, **Mono** and **Side** while the track plays. The side signal is exactly what cancels when the track is summed to mono: if you hear the kick, the bass or the lead vocal there, something is out of phase.

Analysis and playback happen in your browser. Nothing is uploaded.

=== ab ===
## Why loudness matching matters

A track that plays 1 dB louder sounds fuller, brighter and more exciting, even when it isn’t better. Comparing your mix with a mastered reference without matching loudness is the most common way to make the wrong decisions. This player measures the integrated loudness of both tracks and applies the gain that makes them equal before you hear them.

## How to use it

1. Load your track as A and a reference as B. WAV, AIFF, FLAC and MP3 all work.
2. Keep **Match loudness** on. The gain applied to each track appears under its name.
3. Press play and switch with the buttons or the keyboard: space plays and pauses, A and B select, X switches. Both tracks keep the same position, so you compare the same moment.
4. Turn on **Blind mode** to hide which is which. Listen, decide, then press **Reveal**.

## What to listen for

Start with the low end: at the same level, is your kick as clear and your bass as solid as the reference? Then the voice: does it sit in front in the same way? Then the top: is the reference smoother, or more open? A difference you still hear at matched loudness is a real difference.

Pick recent references in your genre. Everything runs locally; the files are never uploaded.

=== delay ===
## The delay table

Each row is a note value at your tempo, in milliseconds, in three versions: straight, dotted (one and a half times longer) and triplet (two thirds). The last column gives the same value as a rate in hertz, for LFOs, tremolo and auto-pan. Click any value to copy it.

Quarter-note delays sit with the groove. Dotted eighths create the rolling pattern of so many pop and dance records. Triplets swing against straight drums. On a vocal, an eighth or a quarter, filtered so that only the mids repeat, stays out of the way of the next phrase.

## Reverb and dynamics

The reverb table gives a pre-delay and a decay for four room sizes, so that the tail ends on the beat instead of smearing the next hit. A longer pre-delay keeps the source close while giving it space.

The dynamics table suggests release ranges for compressors, sidechain ducking and gates, locked to the tempo. A release that recovers just before the next beat makes a compressor breathe with the groove instead of against it.

## Tap tempo

If you don’t know the BPM, tap the big button, or the space bar, along with the track. A few taps give a stable reading. Use half and double to move between half-time and double-time feels.

These values are starting points: a busy arrangement often wants shorter tails than the arithmetic suggests.

=== tuning ===
## The chart

Choose the root and the mode of your track. The chart lists the low notes of that key, from the deep sub to the low mids, with their frequency and their role: root, third or fifth. Those are the pitches a kick body or an 808 can sit on without fighting the harmony. Play any of them to hear it against your track, starting with the volume low: they are pure sine waves.

## Hz to note

Type a frequency, for example the fundamental of your kick read on a spectrum analyzer, and the converter shows the nearest note and how many cents sharp or flat it is. Retune the sample by that amount in your sampler.

## Reference pitch and notation

The default is A = 440 Hz. If a project was tuned to 432 or 442 Hz, change it and every frequency follows.

The chart uses scientific notation, where middle C is C4. Ableton, Logic, Pro Tools and Cubase usually call that note C3, FL Studio calls it C5. If your DAW shows a different octave number, trust the frequency.

=== streaming ===
## How the calculation works

Enter the integrated loudness and the true peak of your master, or drop the file and let the page measure it. For each platform, the table shows its reference level, the gain it applies, the level your track plays at and where the true peak ends up after that gain.

- **Louder than the reference:** the platform turns the track down. Nothing else changes.
- **Quieter than the reference:** Spotify and Apple Music raise it only as far as the peaks allow; YouTube, Tidal, Amazon Music and Deezer don’t raise it.
- **Spotify Loud**, at −11 LUFS, raises quieter tracks into a limiter that engages at −1 dB.
- **Beatport and club playback** apply no normalization: what you deliver is what plays.

## Where the values come from

Spotify documents its normalization in detail: −14 LUFS in Normal, the default, −11 in Loud, −19 in Quiet, keeping 1 dB of true peak headroom when it raises a track. Apple Music Sound Check works at −16. The figures for YouTube, Tidal and Amazon Music (around −14) and Deezer (around −15) come from shorter documentation and measurements. They are reliable references, and they can change over time.

## What to do with it

A master that is turned down 5 dB isn’t penalized: it plays at the same level as everything else, with whatever density it has. The useful question isn’t how to hit −14, but how your track sounds next to the others once they all play at −14. To hear that, compare it with a reference at matched loudness in the [A/B reference player](/tools/ab-reference-player).

=== camelot ===
## How the wheel works

The Camelot system gives every key a code from 1 to 12, with A for minor and B for major. Neighbouring codes share almost all their notes, so mixing between them sounds natural. Click a key on the wheel and the compatible ones light up, with the kind of move:

- **Same code:** the same key, the smoothest mix.
- **One step either way**, for example from 8A to 7A or 9A: the safest change.
- **Same number, other letter**, from 8A to 8B: the relative major or minor, a change of mood.
- **Two steps up:** an energy boost that works over a few bars.
- **Up a semitone:** a dramatic lift, best on a breakdown.

## Finding the key of a track

If you don’t know the key, the [key and BPM finder](/tools/key-bpm-finder) estimates it from the file, with a confidence level. Key detection on dense electronic music is good, not perfect: confirm it by ear against the bass line.

## For producers too

The wheel isn’t only for DJs. Writing in a key that sits next to the keys your favourite DJs play makes your track easier to mix, and the wheel helps you choose the key of a remix or an edit. More in [The Camelot wheel and harmonic mixing](/camelot-wheel-harmonic-mixing).

=== keybpm ===
## How the detection works

The page decodes your file in the browser and analyses it twice. For the **key**, it builds a chroma profile, how much energy falls on each of the twelve notes across the whole track, and compares it with the profiles of the 24 major and minor keys. The closest match wins, and the gap to the second best becomes the confidence level. For the **tempo**, it follows the onsets of the track, the moments where energy jumps, and finds the period at which they repeat most regularly.

## How far to trust it

- **High confidence:** on most pop, house, techno and hip-hop the key is right first time. Check it against the bass line anyway.
- **Medium or low:** the track changes key, sits on a modal scale, or is built on drums and noise more than on notes. Play the root on a keyboard over the drop and trust your ears.
- **Tempo:** a half-time trap beat can read as 70 or 140 BPM, and both are right. The half and double values are shown for exactly that reason.

## What to do with the result

The Camelot code tells you which tracks mix harmonically with this one: the compatible keys are listed under the result and open on the [Camelot wheel](/tools/camelot-wheel). The tempo opens in the [delay and reverb calculator](/tools/delay-reverb-calculator), so delay throws and reverb tails sit on the grid. If you also need loudness and true peak, the [LUFS meter](/loudness-meter) measures them together with key and tempo.

=== royalties ===
## Where the rates come from

The default values are the average payouts per 1,000 streams to independent artists in 2024, from Duetti’s music economics report: about $8.80 on Amazon Music, $6.80 on Tidal, $6.20 on Apple Music, $4.80 on YouTube Music and Deezer, and $3.00 on Spotify. They are averages: your real rate depends on where your listeners live, how many of them pay for a subscription and the month of the year. Every rate in the table can be edited, so you can paste in the figures from your own distributor statements.

## What the estimate includes, and what it doesn’t

- **Included:** recording royalties, the share paid for the master, which reaches you through your distributor or label.
- **Distributor or label share:** a flat-fee distributor keeps nothing per stream, a commission distributor usually keeps 10 to 20%, and a label keeps what your contract says.
- **Not included:** publishing royalties for the songwriters and publishers, paid separately through collecting societies, and the fees for buying or using samples.
- **Spotify’s minimum:** since 2024 a track needs at least 1,000 streams in 12 months to earn recording royalties on Spotify. With the box ticked, the calculator applies it.

## Why the sound still matters

The number of streams depends on how often people play the track again and how many playlists keep it. A master that holds up next to the other tracks in a playlist, once normalization has brought everything to the same level, is the part of that equation you control in the studio. More on how the money is split in [How much does Spotify pay per stream?](/how-much-does-spotify-pay-per-stream)

=== filesize ===
## How the size is calculated

An uncompressed WAV or AIFF file is simple arithmetic: sample rate × bit depth × channels gives the bits per second, and the duration does the rest. Three minutes of stereo audio at 24-bit and 48 kHz is 288,000 bytes per second, about 51.8 MB. MP3 and AAC files have a fixed bitrate, so their size depends only on that bitrate and the length. FLAC is lossless but compressed, and how much depends on the music: dense, loud masters compress less than quiet acoustic recordings.

## MB or MiB

The calculator shows sizes in decimal megabytes, as macOS and storage manufacturers count them. Windows divides by 1,024 instead of 1,000 and shows a smaller number for the same file: both values are on the page.

## Which format to deliver

- **To a mix or mastering engineer:** WAV or AIFF at the sample rate of the session, 24-bit or 32-bit float, never MP3. How to export stems properly is in [Export tracks for mixing and mastering](/export-tracks-for-mixing-and-mastering).
- **To a distributor:** usually WAV at 16 or 24-bit and 44.1 kHz or higher, following their specifications. The full list is in [Master delivery formats](/master-delivery-formats).
- **Over 4 GB:** a standard WAV file can’t go beyond 4 GB. Long multitrack recordings at high sample rates need RF64 or BWF64.

=== tone ===
## What a tone generator is for in a studio

A pure tone is the simplest test signal there is, and that is exactly why it shows things music hides. With a sine wave you find the frequency where your room booms, the point where a speaker starts to rattle, or the note a resonance in a recording sits on. Send it through a saturation plug-in and watch on an analyzer which harmonics it adds.

## Waveforms and noise

- **Sine** contains only the fundamental: the signal for measuring, tuning and checking a system by ear.
- **Triangle, square and sawtooth** contain harmonics, from the soft triangle to the bright sawtooth. They are the building blocks of subtractive synthesis.
- **Pink noise** has the same energy in every octave, so it sounds balanced: the usual signal for setting monitor levels and comparing speakers.
- **White noise** has the same energy at every frequency and sounds brighter.

## The level

For the four waveforms the level is the peak in dBFS. A sine at −18 or −20 dBFS is the classic reference tone for lining up equipment and converters. For noise it is the RMS level, measured like a sine: pink noise at −20 dBFS is the standard signal for calibrating your monitoring level. Noise has high peaks, so its level cannot be pushed all the way to 0 dBFS.

## Sweep, period and wavelength

The sweep moves logarithmically from one frequency to the other, so every octave takes the same time. Play it quietly on your monitors and listen for notes that get louder or almost disappear: that is where the modes and cancellations of your room are. The wavelength helps make sense of it: 100 Hz is 3.43 m long in air, which is why small rooms react so strongly in the bass. What to do about the room is in [Home studio acoustic treatment](/home-studio-acoustic-treatment).

=== speakers ===
## Why check your monitoring

Every mix decision depends on what your speakers or headphones show you. Swapped channels, one speaker wired with reversed polarity, or bass that stops at 60 Hz can go unnoticed for years while you listen to music, and they still distort every judgement. The five tests take about a minute together.

## The five tests

1. **Left and right:** does the noise come from the correct side? Swapped channels are more common than you would think, above all after moving a setup or changing cables. With Both, the noise must sit exactly in the middle: if it leans to one side, one channel is louder or you are not sitting in the centre.
2. **Polarity:** with both speakers wired the same way, the noise is a solid point in the middle. With one reversed it turns diffuse and hard to place, and the bass goes missing. On headphones the out-of-phase signal sounds wide, as if it were outside your head.
3. **Bass:** the tones from 200 down to 20 Hz show how low your system really plays. Many small monitors stop around 50 to 60 Hz: below that you are mixing blind and need an analyzer or a second system.
4. **Treble:** the tones from 8 to 20 kHz show the upper limit of the system and your hearing together. This checks your equipment; it is not a hearing test.
5. **Sweep:** an even run through every frequency. Whatever rattles, resonates or suddenly gets louder here does the same with music.

## What to do with the result

Fix what can be fixed first: plug the cables in correctly, put the speakers at the same distance, take rattling objects out of the room. What is left you need to know and allow for when you mix, for example with reference tracks. More in [Mixing on headphones](/mixing-on-headphones) and in [Why the same song sounds different in the car](/why-a-song-sounds-different-in-the-car).

=== metronome ===
## Why this metronome does not drift

Many online metronomes fire each click from a browser timer, and that timer wobbles whenever the computer has something else to do. Here every click is scheduled ahead on the audio clock, the same clock that drives playback. The gap between two clicks is therefore accurate to the sample, even when the page is busy or running in the background.

## Bar, accent and subdivision

Set the beats per bar, from 1 to 12: 4 for a bar of 4/4, 3 for a waltz, 6 for 6/8 if you count the eighths. The first beat gets a higher pitch when the accent is on. The subdivision adds quieter clicks between the beats: eighths, triplets or sixteenths. It helps most at slow tempos, where the gap between two beats is too long to feel reliably.

## Tap tempo and tempo markings

To find the tempo of a song, tap along on the tap button or the T key. Under the number you see the Italian tempo marking, from Largo through Andante and Allegro to Presto, as it appears in sheet music.

## For practice and for recording

Practise a difficult passage slowly until it is clean, then raise the tempo in small steps of 5 BPM. When you record, the click pays off twice: a take at a fixed tempo can be edited, combined with other takes and later mixed with tempo-synced delays. The matching times are in the [delay and reverb calculator](/tools/delay-reverb-calculator).

=== db ===
## Decibels in one sentence

A decibel is not a value but a ratio on a logarithmic scale. For voltages and amplitudes, dB = 20 × log10 of the ratio; for power, dB = 10 × log10. That gives the numbers worth knowing by heart: +6 dB doubles the amplitude, −6 dB halves it, +20 dB is a factor of 10. For power, +3 dB is already double.

## Adding levels

Two signals at 80 dB each never make 160 dB. If they are different, uncorrelated like two instruments, their powers add: 83 dB together. If they are identical and in phase, the same track twice for example, their amplitudes add: 86 dB together. That explains why a mix bus fills up so quickly, and why the same track doubled is 6 dB louder and not just 3.

## dBu, dBV and volts

Analog levels have fixed references: 0 dBu is 0.775 V, 0 dBV is 1 V. Professional gear works at +4 dBu (1.23 V), consumer gear at −10 dBV (0.316 V). The difference between the two is just under 12 dB, which is why a consumer device arrives too quiet at a professional input. How to keep levels clean inside the DAW is in the [gain staging tutorial](/gain-staging-in-your-daw).

## Level and distance

In a free field, a point source loses 6 dB every time the distance doubles. In a room it is less, because reflections bring energy back. The figure is still a useful rule of thumb, for example to estimate how loud a monitor is at the listening position.

=== notes ===
## Where the frequencies come from

In equal temperament every semitone is higher than the one before by the same factor: the twelfth root of 2, about 1.0595. Twelve semitones make an octave, exactly double the frequency. Everything starts from the reference pitch A4, normally 440 Hz. For any note: frequency = reference × 2 to the power of (distance in semitones ÷ 12).

## Hz to note and note to Hz

Type a frequency, for example a resonance you found with an EQ, and you see the nearest note and how far off it is in cents. A cent is one hundredth of a semitone. The other way round, the second panel gives the frequency, the wavelength and the MIDI number of any note.

## Why it helps when you mix

Knowing which note a frequency sits on makes for better EQ decisions. A resonance on the root of the key often belongs to the music; one that falls between notes nearly always gets in the way. For kick and 808 the note decides whether the low end carries the track or fights it: that is what the [kick and 808 tuning](/tools/kick-808-tuning) tool is for. Where each instrument sits in the spectrum is in the [instrument frequency chart](/instrument-frequency-chart-eq).

## Reference pitch and notation

440 Hz is the standard. Some orchestras tune to 442 or 443 Hz, some productions to 432 Hz: change the reference and the whole chart recalculates. The chart uses scientific pitch notation: middle C is C4 and MIDI note 60, though some DAWs call it C3.
