---
slug: hintergrundrauschen-aus-gesang-entfernen
group: togliere-rumore-di-fondo-voce
title: "Hintergrundrauschen aus dem Gesang entfernen, ohne ihn zu ruinieren"
seo_title: "Hintergrundrauschen aus Gesang entfernen"
description: "Rauschen, Brummen, Lüfter, Raum: So erkennst du die Störung und entfernst sie aus der Gesangsaufnahme, ohne dass die Stimme metallisch klingt."
dek: "Der Denoiser kommt zum Schluss, nicht am Anfang. Finde heraus, welche Störung du hast, und entferne nur, was man im Song wirklich hört."
date: 2026-12-27
category: tutorial
order: 2
---

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>Hör die Stimme erst im Song an: Oft verdeckt die Musik das Rauschen schon.</li>
<li>Jede Störung hat ihr Werkzeug: Filter gegen Rumpeln, Notch gegen Brummen, Denoiser gegen Rauschen.</li>
<li>Zwei leichte Durchgänge klingen besser als ein schwerer.</li>
<li>Raumhall ist kein Rauschen und lässt sich am schwersten entfernen.</li>
</ul></div>

Eine zu saubere Stimme klingt schlechter als eine mit etwas Rauschen. Rauschen verschwindet unter der Musik, Artefakte nicht: diese metallische, wässrige Stimme, der die Konsonanten fehlen. Das Ziel ist also nicht absolute Stille, sondern dass niemand etwas bemerkt.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F21%2FCondenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg%2F1920px-Condenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F21%2FCondenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg%2F1920px-Condenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F21%2FCondenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg%2F1920px-Condenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="933" alt="Kondensatormikrofon mit Popschutz und Reflexionsfilter dahinter" loading="lazy" decoding="async"><figcaption>Am leichtesten zu säubern ist eine Stimme, die nah am Mikrofon in einem ruhigen Raum aufgenommen wurde. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Condenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg" rel="noopener" target="_blank">Tim Sheerman-Chase</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## Welche Störung ist es?

| Was du hörst | Typische Ursache | Was hilft |
|---|---|---|
| Gleichmäßiges Rauschen | Preamp, zu viel Gain, Mikrofon zu weit weg | leichter Denoiser |
| Tiefes, konstantes Brummen | Netzstrom bei 50 Hz und Obertöne | De-Hum oder Notch-Filter |
| Rumpeln | Verkehr, Schritte, Luft | Hochpass bei 70-100 Hz |
| Klicks und Knackser | Mundgeräusche, Kabel | De-Click oder Handarbeit |
| Computerlüfter | zu viel Abstand zum Mikrofon | Denoiser mit Rauschprobe |
| Raumhall | kahle Wände | De-Reverb, mit Vorsicht |

## Der Ablauf

1. **Pausen schneiden.** Entferne die Spur zwischen den Phrasen und setze kurze Fades. Das ist die halbe Arbeit und rührt die Stimme nicht an.
2. **Hochpass.** Er nimmt das Rumpeln weg, bevor alles andere kommt. Die Werte stehen in der [Hochpass-Tabelle](/de/artikel/hochpassfilter-frequenzen-tabelle).
3. **Brummen.** Unser Stromnetz hat 50 Hz, also sitzen die Filter bei 50, 100, 150 und 200 Hz. Schmal, und nur die nötigen.
4. **Denoiser.** Lass ihn das Rauschen an einer Stelle ohne Gesang lernen und senke dann um 4-8 dB. Achte auf Wortenden und S-Laute: Verändern sie sich, war es zu viel.
5. **Danach komprimieren.** Der Kompressor hebt leise Stellen an und damit auch das Rauschen. Erst säubern, dann komprimieren.

## Der Trick mit dem Differenzsignal

Fast jeder Denoiser hat einen Knopf, mit dem du nur das hörst, was er entfernt. Nutz ihn. Erkennst du darin Wörter, wirfst du gerade die Stimme weg.

## Wann du besser neu einsingst

- Ein lautes Geräusch liegt auf den Wörtern, nicht dazwischen.
- Der Raumhall ist so lang wie die Silben.
- Die Stimme war schon beim Aufnehmen verzerrt.

Zehn Minuten neu aufnehmen schlagen eine Stunde Reparatur. Mit der Anleitung zum [Gesang aufnehmen zu Hause](/de/artikel/gesang-zuhause-aufnehmen) vermeidest du die meisten dieser Probleme. Für schwere Fälle gibt es Spezialwerkzeuge wie die [Restaurationssuite von Acon](/de/artikel/acon-restoration-suite-3).

<blockquote class="pull">Der beste Denoiser ist ein Schritt näher ans Mikrofon.</blockquote>

## Häufige Fragen

**Entfernt ein Noise Gate das Rauschen aus dem Gesang?** Nur in den Pausen. Während du singst, ist das Gate offen und das Rauschen kommt durch. Bei Gesang sind Schnitte von Hand oder ein leichter Expander besser.

**Warum klingt die Stimme nach dem Denoiser metallisch?** Die Absenkung ist zu stark. Geh auf 4-6 dB zurück oder verteile die Arbeit auf zwei Durchgänge mit je 3 dB.

**Geht das auch kostenlos?** Ja. Die meisten DAWs haben ein Gate, einen EQ mit Notch-Filtern und manchmal einen einfachen Denoiser. Pausen schneiden und Hochpass lösen die meisten Fälle.

<div class="callout"><p><strong>Guter Take, aber lauter Raum?</strong> Ich säubere und stimme den Gesang und setze ihn in den Song, ohne dass er seinen Charakter verliert.</p><a class="cta" href="/de/mixing-engineer">Mix und Master</a></div>
