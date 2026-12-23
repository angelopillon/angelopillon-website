---
slug: bpm-in-ms-tabelle-delay
group: tabella-bpm-millisecondi-delay
title: "BPM in ms: die Tabelle der Delay-Zeiten von 60 bis 180 BPM"
seo_title: "BPM in ms: Tabelle der Delay-Zeiten, 60 bis 180 BPM"
description: "Tabelle BPM in Millisekunden für Delay, Pre-Delay und Hall: Viertel, Achtel, punktierte Achtel, Triole und Sechzehntel von 60 bis 180 BPM, mit Formel und Tipps."
dek: "Lass diese Seite beim Mischen offen: alle Delay-Zeiten in Millisekunden, dazu Pre-Delays und Hallzeiten, die im Groove sitzen, und wann du was benutzt."
date: 2026-12-23
category: mixing
order: 70
---

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>Die Formel: 60.000 ÷ BPM = Millisekunden einer Viertel. Bei 120 BPM dauert eine Viertel 500 ms, eine Achtel 250.</li>
<li>Punktierte Achtel = Viertel × 0,75. Achteltriole = Viertel ÷ 3. Sechzehntel = Viertel ÷ 4.</li>
<li>Auf Vocals sind Viertel, Achtel und punktierte Achtel am gebräuchlichsten. Für das Pre-Delay 1/64 oder 1/32.</li>
<li>Ein perfekt synchrones Delay versteckt sich manchmal. Ein paar Millisekunden Versatz machen es hörbar.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Ff%2Ffb%2FRE201_Face.JPG%2F1920px-RE201_Face.JPG&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Ff%2Ffb%2FRE201_Face.JPG%2F1920px-RE201_Face.JPG&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Ff%2Ffb%2FRE201_Face.JPG%2F1920px-RE201_Face.JPG&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1050" alt="Bandecho Roland Space Echo RE-201 mit Reglern für Geschwindigkeit und Intensität" loading="lazy" decoding="async"><figcaption>Ein Roland RE-201: Beim Bandecho suchte man die Zeit mit dem Regler Repeat Rate nach Gehör. Heute genügt eine Division. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:RE201_Face.JPG" rel="noopener" target="_blank">Bdjames</a>, <a href="https://commons.wikimedia.org/wiki/Commons:Copyright_tags" rel="noopener" target="_blank">gemeinfrei</a>, via Wikimedia Commons</span></figcaption></figure>

Fast jedes Plugin hat einen Sync-Knopf. Wozu also noch eine Tabelle? Für drei Dinge: für Plugins und Hardware, die Millisekunden verlangen, für das Pre-Delay im Hall, das selten einen Sync hat, und um zu verstehen, was du tust, wenn der Sync nicht reicht.

## Die Tabelle: BPM in Millisekunden

Werte in ms. Für halbe Noten verdoppelst du die Viertel.

<!--grid-->

| BPM | 1/4 | 1/8 punktiert | 1/8 | 1/8-Triole | 1/16 |
|---|---|---|---|---|---|
| **60** | 1000 | 750 | 500 | 333,3 | 250 |
| **65** | 923,1 | 692,3 | 461,5 | 307,7 | 230,8 |
| **70** | 857,1 | 642,9 | 428,6 | 285,7 | 214,3 |
| **75** | 800 | 600 | 400 | 266,7 | 200 |
| **80** | 750 | 562,5 | 375 | 250 | 187,5 |
| **85** | 705,9 | 529,4 | 352,9 | 235,3 | 176,5 |
| **90** | 666,7 | 500 | 333,3 | 222,2 | 166,7 |
| **95** | 631,6 | 473,7 | 315,8 | 210,5 | 157,9 |
| **100** | 600 | 450 | 300 | 200 | 150 |
| **105** | 571,4 | 428,6 | 285,7 | 190,5 | 142,9 |
| **110** | 545,5 | 409,1 | 272,7 | 181,8 | 136,4 |
| **115** | 521,7 | 391,3 | 260,9 | 173,9 | 130,4 |
| **120** | 500 | 375 | 250 | 166,7 | 125 |
| **122** | 491,8 | 368,9 | 245,9 | 163,9 | 123,0 |
| **124** | 483,9 | 362,9 | 241,9 | 161,3 | 121,0 |
| **126** | 476,2 | 357,1 | 238,1 | 158,7 | 119,0 |
| **128** | 468,8 | 351,6 | 234,4 | 156,2 | 117,2 |
| **130** | 461,5 | 346,2 | 230,8 | 153,8 | 115,4 |
| **132** | 454,5 | 340,9 | 227,3 | 151,5 | 113,6 |
| **135** | 444,4 | 333,3 | 222,2 | 148,1 | 111,1 |
| **138** | 434,8 | 326,1 | 217,4 | 144,9 | 108,7 |
| **140** | 428,6 | 321,4 | 214,3 | 142,9 | 107,1 |
| **145** | 413,8 | 310,3 | 206,9 | 137,9 | 103,4 |
| **150** | 400 | 300 | 200 | 133,3 | 100 |
| **160** | 375 | 281,2 | 187,5 | 125 | 93,8 |
| **170** | 352,9 | 264,7 | 176,5 | 117,6 | 88,2 |
| **174** | 344,8 | 258,6 | 172,4 | 114,9 | 86,2 |
| **180** | 333,3 | 250 | 166,7 | 111,1 | 83,3 |

Dein Tempo fehlt, oder du brauchst längere punktierte Noten? Der [Delay- und Hall-Rechner](/de/tools/delay-hall-rechner) rechnet für jedes BPM, und wenn du das Tempo des Songs nicht kennst, findet es der [Tonart- und BPM-Finder](/de/tools/tonart-bpm-finder).

## Welcher Notenwert passt

| Zeit | Wirkung | Wo es funktioniert |
|---|---|---|
| 1/4 | klares Echo, füllt Pausen | Pop- und Rap-Vocals, Phrasenenden |
| 1/8 | Bewegung, ohne aufzufallen | Vocals, Rhythmusgitarre, Synths |
| 1/8 punktiert | springt zwischen den Noten | Arpeggios, cleane Gitarren, Leads |
| 1/8-Triole | Schwingen, Spannung | Trap, Dub, Übergänge |
| 1/16 | schnelle Dopplung | Ad-libs, Percussion, Effekte |

<blockquote class="pull">Ein Delay im Tempo hält den Groove. Ein Delay knapp daneben fällt auf. Du brauchst beides.</blockquote>

## Pre-Delay und Hallzeiten im Tempo

Das Pre-Delay trennt die Stimme von ihrer Hallfahne; die Fahne muss enden, bevor sie den nächsten Takt verschmiert. An das Tempo gekoppelt, atmet der Hall mit dem Song:

<!--grid-->

| BPM | Pre-Delay 1/64 | Pre-Delay 1/32 | Hall 1/2 Takt | Hall 1 Takt |
|---|---|---|---|---|
| **80** | 47 ms | 94 ms | 1,50 s | 3,00 s |
| **90** | 42 ms | 83 ms | 1,33 s | 2,67 s |
| **100** | 38 ms | 75 ms | 1,20 s | 2,40 s |
| **110** | 34 ms | 68 ms | 1,09 s | 2,18 s |
| **120** | 31 ms | 62 ms | 1,00 s | 2,00 s |
| **124** | 30 ms | 60 ms | 0,97 s | 1,94 s |
| **128** | 29 ms | 59 ms | 0,94 s | 1,88 s |
| **140** | 27 ms | 54 ms | 0,86 s | 1,71 s |
| **174** | 22 ms | 43 ms | 0,69 s | 1,38 s |

Ein Pre-Delay von 1/64 passt auf Vocals fast immer. 1/32 löst die Stimme stärker und funktioniert in langsamen Songs. Für die Hallzeit startest du in den Strophen mit einem halben Takt, in den Refrains mit einem ganzen. Alle weiteren Einstellungen stehen im Leitfaden zum [Hall auf Gesang](/de/artikel/hall-auf-gesang-einstellungen).

## Drei Tricks, die in keiner Tabelle stehen

**Verschieb das Delay um 5-15 ms.** Fällt das Echo genau unter die Snare, verschwindet es. Eine Achtel bei 124 BPM sind 241,9 ms: Probier 250. Es bleibt im Groove, ist aber hörbar.

**Links und rechts verschieden.** Eine Achtel links und eine punktierte Achtel rechts öffnen das Stereobild, ohne die Stimme anzufassen. Immer in [Mono](/de/tools/stereo-phasen-analysator) prüfen.

**Filtere die Returns.** Hochpass bei 300 Hz, Tiefpass bei 5 kHz: Das Echo bleibt hinten, die Worte vorn.

## Millisekunden für den Kompressor

Dieselben Zahlen helfen beim Release. Ein Buskompressor, der innerhalb einer Sechzehntel oder Achtel zurückkehrt, bewegt sich mit dem Song, statt ihn festzuhalten. Bei 124 BPM ist eine Sechzehntel 121 ms lang: ein sehr guter Startpunkt, danach nach Gehör, wie in [Attack und Release beim Kompressor](/de/artikel/attack-und-release-beim-kompressor) erklärt.

## Häufige Fragen

**Wie rechnet man BPM in Millisekunden um?** 60.000 durch die BPM teilen ergibt die Länge einer Viertel. Für die Achtel durch zwei teilen, für die Sechzehntel durch vier.

**Wie viele Millisekunden sind 120 BPM?** Eine Viertel dauert 500 ms, eine Achtel 250, eine punktierte Achtel 375, eine Sechzehntel 125.

**Wie viele ms sind 90, 130 und 140 BPM?** Eine Viertel dauert 666,7 ms bei 90 BPM, 461,5 bei 130 und 428,6 bei 140. Die Achtel ist immer die Hälfte.

**Sync oder Millisekunden von Hand?** Sync für den Anfang. Millisekunden, wenn das Delay knapp neben dem Raster liegen soll, bei Hardware oder für das Pre-Delay.

<div class="callout"><p><strong>Du willst eine Stimme mit dem richtigen Raum, im Tempo und ohne Matsch?</strong> Im Mix stelle ich Delays und Hall auf deinen Song ein, nicht nach Preset.</p><a class="cta" href="/de/mixing-engineer">Mix und Master</a></div>
