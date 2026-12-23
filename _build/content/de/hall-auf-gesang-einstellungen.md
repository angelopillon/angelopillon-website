---
slug: hall-auf-gesang-einstellungen
group: riverbero-sulla-voce-impostazioni
title: "Hall auf Gesang: Einstellungen für Decay, Pre-Delay und EQ nach Genre"
seo_title: "Hall auf Gesang: Einstellungen für jedes Genre"
description: "Welcher Hall auf Gesang: Plate, Hall, Room oder Spring, mit Decay und Pre-Delay für Pop, Rap, R&B, Balladen und House, den richtigen Filtern und einer BPM-Tabelle."
dek: "Guten Hall auf der Stimme bemerkt man erst, wenn man ihn abschaltet. Hier sind meine Startwerte für jedes Genre und wie du entfernte Stimmen und den Badezimmer-Effekt vermeidest."
date: 2026-12-23
category: mixing
tutorial: true
howto:
  time: PT30M
  tools: ["Ein Hall mit Plate und Hall", "Ein Send-Bus", "Ein Equalizer", "Ein De-Esser"]
order: 67
---

<div class="howto-meta"><span><b>Zeit</b>30 Minuten</span><span><b>Niveau</b>Einsteiger bis Fortgeschrittene</span><span><b>Du brauchst</b>Ein Hall mit Plate-Algorithmus, ein EQ auf dem Return, eine bereits komprimierte Stimme</span></div>

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>Fang mit einer <strong>Plate</strong> an, 1,2-1,8 Sekunden Decay und 20-40 ms Pre-Delay: Das passt zu den meisten modernen Stimmen.</li>
<li>Leg den Hall auf einen <strong>Send</strong>, nie direkt auf die Spur, und filtere den Return: unter 250 Hz und über 8 kHz weg.</li>
<li>Die Hallfahne muss enden, bevor die nächste Zeile beginnt. Sonst ist sie zu lang oder zu laut.</li>
<li>Letzter Test: Return hochziehen, bis du ihn bemerkst, dann 2-3 dB leiser.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F8%2F83%2FEMT_140.jpg%2F1920px-EMT_140.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F8%2F83%2FEMT_140.jpg%2F1920px-EMT_140.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F8%2F83%2FEMT_140.jpg%2F1920px-EMT_140.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1423" alt="Innenansicht eines Plattenhalls EMT 140 mit aufgehängter Metallplatte" loading="lazy" decoding="async"><figcaption>Der Plattenhall EMT 140: eine große Stahlplatte, die in einem Gehäuse schwingt. Er stammt von 1957, und hier beginnt der „Plate“-Klang heutiger Plugins. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:EMT_140.jpg" rel="noopener" target="_blank">EMT-Archiv-Lahr</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener" target="_blank">CC BY-SA 4.0</a>, via Wikimedia Commons</span></figcaption></figure>

Eine trockene Stimme klebt im Gesicht. Mit zu viel Hall rutscht sie ans Ende des Raums. Dazwischen liegt ein kleiner Bereich, in dem sie vorn bleibt und trotzdem atmet, und den findest du mit vier Parametern: Typ, Länge, Pre-Delay und Filter. Alles andere ist Feinschliff.

## Welchen Typ wählen

| Typ | Wie er klingt | Wofür |
|---|---|---|
| Plate | dicht, hell, sofort voll | Pop, R&B, Rock, fast immer |
| Hall | weit, öffnet sich langsam | Balladen, Filmisches, langsamer Gesang |
| Room | kurz, natürlich, fast unsichtbar | Rap, Podcast, Stimmen, die nah bleiben sollen |
| Spring | metallisch, mit Charakter | Indie, Surf, Dub, deutliche Effekte |

Die Plate gewinnt oft aus einem technischen Grund: Sie hat keine erkennbaren Erstreflexionen und beschreibt deshalb keinen Raum. Sie gibt Körper, ohne zu sagen „diese Person steht in einer Kirche“.

## Startwerte nach Genre

| Genre | Typ | Decay | Pre-Delay | Hinweis |
|---|---|---|---|---|
| Pop | Plate | 1,2-1,8 s | 20-40 ms | dazu ein leises Achtel-Delay |
| Rap und Trap | Room oder kurze Plate | 0,4-0,9 s | 0-20 ms | den Raum machen die Delays |
| R&B | Plate plus leichter Hall | 1,5-2,5 s | 30-60 ms | zwei Hallgeräte, das lange kaum hörbar |
| Klavierballade | Hall | 2,2-3,5 s | 40-80 ms | derselbe Hall auch am Klavier, leiser |
| Rock | Room oder Plate | 0,8-1,5 s | 10-30 ms | kurz, sonst deckt er die Gitarren zu |
| House und Techno | Plate oder Hall mit Ducking | 1,5-3 s | im Tempo, 1/32 | die Fahne kommt nur zwischen den Zeilen hoch |

Das sind Startpunkte, keine Regeln. Eine geflüsterte Stimme verträgt viel mehr Hall als eine geschriene.

## So stellst du ihn ein, Schritt für Schritt

<ol class="steps-list">
<li><div><h3>Einen Send benutzen</h3><p>Leg einen Bus mit 100 % Wet an und schick die Stimme hinein. So kannst du den Hall filtern, komprimieren und automatisieren, ohne die trockene Spur anzufassen.</p></div></li>
<li><div><h3>Einen De-Esser vor den Hall setzen</h3><p>Jedes „s“ regt die Fahne an und lässt sie zischeln. Ein De-Esser auf dem Send, kräftiger als der auf der Stimme, löst fast alles. Die Methode steht im Leitfaden zu <a href="/de/artikel/de-esser-zischlaute">Zischlauten</a>.</p></div></li>
<li><div><h3>Typ und Länge wählen</h3><p>Hör im Song, nie im Solo. Kürze das Decay, bis das Ende einer Zeile den Anfang der nächsten nicht mehr verdeckt.</p></div></li>
<li><div><h3>Das Pre-Delay einstellen</h3><p>Das ist die Stille zwischen Stimme und Hallbeginn. Bei 0 ms verschmilzt die Stimme mit dem Raum und rückt weg; über 100 ms löst sich der Hall und klingt wie ein Echo. Zwischen 20 und 60 bleibt die Stimme vorn.</p></div></li>
<li><div><h3>Den Return filtern</h3><p>Hochpass zwischen 200 und 300 Hz, Tiefpass zwischen 6 und 9 kHz. Im sehr dichten Mix darfst du unten bis 600 Hz gehen: Die alte Gewohnheit englischer Studios, kaum Bass auf die Platten zu schicken, funktioniert noch immer.</p></div></li>
<li><div><h3>Mit Ducking Platz schaffen</h3><p>Ein Kompressor auf dem Return, gesteuert von der trockenen Stimme, mit 3-5 dB Reduktion. Beim Singen geht der Hall zurück, in den Pausen kommt er hoch.</p></div></li>
<li><div><h3>Automatisieren</h3><p>Mehr Hall im Refrain, weniger in der Strophe, eine Öffnung auf dem letzten Wort vor dem Drop. Ein einziger Pegel für den ganzen Song ist fast immer ein Kompromiss.</p></div></li>
</ol>

<blockquote class="pull">Den richtigen Hall bemerkst du nicht, wenn er da ist. Du bemerkst ihn, wenn du ihn abschaltest.</blockquote>

## Pre-Delay und Decay im Tempo

Die Zeiten ans BPM zu koppeln ist keine Pflicht, hilft aber bei rhythmischer Musik: Die Fahne atmet mit dem Groove, statt ihn zu verschmieren.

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

Für andere Tempi gibt es den [Delay- und Hallrechner](/de/tools/delay-hall-rechner), und die [Tabelle BPM in Millisekunden](/de/artikel/bpm-in-ms-tabelle-delay) enthält alle Unterteilungen.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F4%2F45%2FSpring_Reverb_8325.jpg%2F1920px-Spring_Reverb_8325.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F4%2F45%2FSpring_Reverb_8325.jpg%2F1920px-Spring_Reverb_8325.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F4%2F45%2FSpring_Reverb_8325.jpg%2F1920px-Spring_Reverb_8325.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="805" alt="Federhall-Einheit mit sichtbaren Metallfedern" loading="lazy" decoding="async"><figcaption>Ein Federhall: Der Klang bringt die Federn zum Schwingen und kommt mit dem metallischen Charakter zurück, den man von Verstärkern kennt. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Spring_Reverb_8325.jpg" rel="noopener" target="_blank">Ashley Pomeroy</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener" target="_blank">CC BY-SA 4.0</a>, via Wikimedia Commons</span></figcaption></figure>

## Die häufigsten Probleme

| Was du hörst | Ursache | Abhilfe |
|---|---|---|
| Entfernte Stimme | kein Pre-Delay, laute Fahne | Pre-Delay auf 30-50 ms, Return leiser |
| Badezimmer-Effekt | Room mit deutlichen Erstreflexionen | zur Plate wechseln oder Early Reflections senken |
| Matschiger Mix | Bass in der Fahne | Hochpass bei 300 Hz auf dem Return |
| Zischen, das stehen bleibt | „s“ im Send | De-Esser vor dem Hall, Tiefpass bei 7 kHz |
| Stimme verschwindet in Mono | sehr breiter Hall | Return schmaler machen oder absenken |

Ist das Problem allgemeiner, fang bei [warum dein Mix matschig klingt](/de/artikel/warum-klingt-mein-mix-matschig) an.

## Hall oder Delay?

Beides, mit verschiedenen Aufgaben. Delay gibt Tiefe und lässt die Stimme klar, Hall verbindet sie mit dem Song. In modernen Produktionen leistet oft das Delay mehr. Brauchst du beide, schick etwas Delay in den Hall: Dann klingen sie wie ein Raum. Das ganze Thema steht in [Hall und Delay im Send](/de/artikel/hall-und-delay-im-mix), die Reihenfolge aller Prozessoren in [Vocal Chain](/de/artikel/vocal-chain-reihenfolge-plugins).

## Häufige Fragen

**Wie viel Hall gehört auf die Stimme?** Weniger, als dir im Solo gefällt. Zieh den Return hoch, bis du ihn im Song bemerkst, dann nimm 2-3 dB weg.

**Kommt Hall vor oder nach dem Kompressor?** Danach, auf einem Send. Wer eine verhallte Stimme komprimiert, hebt auch die Fahne an.

**Stereo- oder Monohall auf der Stimme?** Meist stereo. Eine Mono-Plate ist ideal, wenn du Tiefe ohne Breite willst, zum Beispiel in der Strophe.

**Welches Pre-Delay für Gesang?** 20 bis 40 ms im Pop, bis 80 bei Balladen. Bei 120 BPM entspricht eine Zweiunddreißigstel 62 ms.

<div class="callout"><p><strong>Klingt deine Stimme vom Beat losgelöst?</strong> Ich setze sie in denselben Raum wie den Song, vorn und verständlich, mit der passenden Kette für dein Genre.</p><a class="cta" href="/de/mixing-engineer">Mix und Master</a></div>
