---
slug: 32-bit-float-erklaert
group: 32-bit-float-spiegato
title: "32 Bit Float erklärt: wann es wirklich hilft und wann nicht"
seo_title: "32 Bit Float erklärt: Brauchst du das?"
description: "24 Bit oder 32 Bit Float: warum es nicht clippt, wann du es für Aufnahme, Export und Abgabe nimmst und welches Problem es niemals beheben kann."
dek: "Das Format, das „nie verzerrt“, verzerrt sehr wohl, wenn der Schaden vorher passiert ist. Das macht es wirklich."
date: 2026-12-27
category: mixing
order: 21
---

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>In 32 Bit Float bleiben Werte über null erhalten. Du senkst den Pegel, und sie sind wieder sauber.</li>
<li>Am nützlichsten ist es in der DAW und beim Austausch zwischen Mix und Mastering.</li>
<li>Einen übersteuerten Preamp oder ein übersteuertes Mikrofon rettet es nicht.</li>
</ul></div>

Eine 24-Bit-Datei hat eine feste Skala: Ganz oben liegt 0 dBFS, und alles darüber wird abgeschnitten. Eine 32-Bit-Float-Datei nutzt eine bewegliche Skala, ähnlich der wissenschaftlichen Schreibweise: Die Genauigkeit bleibt bei 24 Bit, aber der Nullpunkt kann wandern. Das ergibt theoretisch über 1500 dB Dynamik, mehr als jeder existierende Klang.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F0%2F00%2FMix_Pre_3_Sound_Device.jpg%2F1920px-Mix_Pre_3_Sound_Device.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F0%2F00%2FMix_Pre_3_Sound_Device.jpg%2F1920px-Mix_Pre_3_Sound_Device.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F0%2F00%2FMix_Pre_3_Sound_Device.jpg%2F1920px-Mix_Pre_3_Sound_Device.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="933" alt="Tragbarer Recorder Sound Devices MixPre-3 mit seinen Reglern" loading="lazy" decoding="async"><figcaption>Bei Fieldrecordern kam 32 Bit Float früh, denn draußen gibt es keinen zweiten Versuch. In der MixPre-Reihe brachte es die Version II. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Mix_Pre_3_Sound_Device.jpg" rel="noopener" target="_blank">Jenkuh</a>, <a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener" target="_blank">CC0</a>, via Wikimedia Commons</span></figcaption></figure>

## 16, 24, 32 Float

| Format | Theoretische Dynamik | Über 0 dBFS | Typischer Einsatz |
|---|---|---|---|
| 16 Bit | 96 dB | schneidet ab | CD, Hören |
| 24 Bit | 144 dB | schneidet ab | Aufnahme, Vertrieb |
| 32 Bit Float | über 1500 dB | bleibt erhalten | Bearbeitung, Austausch, Fieldrecording |

## Wo es einen Unterschied macht

1. **In der DAW.** Fast alle rechnen schon mit Gleitkomma. Deshalb darf ein Kanal in den roten Bereich, solange du den Master absenkst. Anders ist es bei Plugins, die analoge Geräte nachbilden und auf Pegel reagieren: siehe [Gain Staging](/de/artikel/gain-staging-im-daw).
2. **Zwischen Mix und Mastering.** Liegt ein Mix versehentlich 2 dB über null, hole ich ihn in 32 Bit Float vollständig zurück. Bei 24 Bit gibt es diese Spitzen nicht mehr.
3. **Zwischen zwei Programmen.** Exportieren, bearbeiten, importieren, ohne jedes Mal zu dithern.
4. **Unterwegs.** Recorder mit doppeltem Wandler nehmen Flüstern und Schreien auf, ohne dass du den Gain anfasst.

## Wo sich nichts ändert

- **Beim Hören.** Niemand hört einen Unterschied zwischen einem Master mit 24 Bit und demselben mit 32.
- **Mit einem normalen Audiointerface.** Ist der Wandler ein 24-Bit-Modell, macht 32 Float nur die Dateien größer: Das Clipping passiert vorher, im Wandler.
- **Bei schon aufgenommener Verzerrung.** Ein übersteuertes Mikrofon bleibt übersteuert.

## Was du schickst und was du veröffentlichst

Zum Mastering schickst du 32 Bit Float, ohne Limiter und ohne Normalisieren. Der Vertrieb braucht fast immer 16 oder 24 Bit, und diese Umwandlung übernimmt das Mastering mit passendem Dither. Warum, steht in [Dither erklärt](/de/artikel/dither-erklaert).

<blockquote class="pull">32 Bit Float ist ein Sicherheitsnetz. Seiltanzen lernst du damit nicht.</blockquote>

## Häufige Fragen

**Nehme ich mit 24 Bit oder 32 Bit Float auf?** Mit einem klassischen Interface reichen 24 Bit: Halte die Spitzen um −12 dBFS. 32 Float lohnt sich bei Recordern, die dafür gebaut sind.

**Klingt 32 Bit Float besser als 24 Bit?** Nein, es klingt gleich. Es lässt sich bequemer bearbeiten und verzeiht Pegelfehler.

**Muss ich mir Sorgen machen, wenn der Mix in 32 Float rot wird?** Die Datei ist sicher. Senke den Master trotzdem, denn wer sie in 24 Bit umwandelt, würde das Clipping hören.

<div class="callout"><p><strong>Du willst mir deinen Mix ohne Risiko schicken?</strong> WAV mit 32 Bit Float, Abtastrate des Projekts, kein Limiter. Den Rest übernehme ich.</p><a class="cta" href="/de/mastering-engineer">Online-Mastering</a></div>
