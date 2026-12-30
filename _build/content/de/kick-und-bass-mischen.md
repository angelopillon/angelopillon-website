---
slug: kick-und-bass-mischen
group: cassa-e-basso-nel-mix
title: "Kick und Bass mischen, ohne dass sie sich verdecken: mit Phasentest"
seo_title: "Kick und Bass mischen: EQ, Phase und Sidechain"
description: "Kick und Bass abmischen, ohne dass sie sich verdecken: wem der Sub gehört, EQ-Tabelle nach Genre, Phase, Sidechain, Mono-Check. Gemessen: 5 dB nur durch die Phase."
dek: "Ist der Bassbereich schwammig, greifen die meisten zum EQ. Oft liegt das Problem davor: zwei Klänge auf demselben Ton, die in entgegengesetzte Richtungen ziehen."
date: 2026-12-23
category: mixing
tutorial: true
howto:
  time: PT45M
  tools: ["DAW", "EQ", "Kompressor mit Sidechain", "Korrelationsmesser", "Kopfhörer oder Subwoofer"]
order: 60
---

<div class="howto-meta"><span><b>Zeit</b>45 Minuten</span><span><b>Niveau</b>Fortgeschritten</span><span><b>Du brauchst</b>Getrennte Spuren für Kick und Bass, ein EQ, ein Sidechain, ein Mono-Check</span></div>

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>Entscheide, wer unten sitzt: Entweder gehört der Sub der Kick und der Bass beginnt höher, oder umgekehrt. Nie beide.</li>
<li>Vor dem EQ kommt die Phase. In unserem Test änderte allein die Phase des Basses die Energie unter 120 Hz um 5,2 dB.</li>
<li>Kurzer Sidechain: 3-6 dB Reduktion, die innerhalb einer Achtel vorbei ist.</li>
<li>Unter 100-120 Hz bleibt alles mono, und hör auch auf einem kleinen Lautsprecher.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F95%2FRolandTR-909-front.jpg%2F1920px-RolandTR-909-front.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F95%2FRolandTR-909-front.jpg%2F1920px-RolandTR-909-front.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F95%2FRolandTR-909-front.jpg%2F1920px-RolandTR-909-front.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="821" alt="Drumcomputer Roland TR-909 von oben" loading="lazy" decoding="async"><figcaption>Die TR-909: Ihre Kick fällt in wenigen Millisekunden in der Tonhöhe. Dort entscheidest du, wie viel Platz der Bass bekommt. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:RolandTR-909-front.jpg" rel="noopener" target="_blank">909 bd</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0/" rel="noopener" target="_blank">CC BY-SA 3.0</a>, via Wikimedia Commons</span></figcaption></figure>

Kick und Bass teilen sich knapp zwei Oktaven, genau dort, wo das Ohr Klänge schlecht trennt und Heimlautsprecher am meisten lügen. Hier entscheidet sich, ob ein Track schiebt oder dröhnt. Und fast alle fangen mit dem falschen Werkzeug an.

## Erst die Phase, dann der EQ

Zwei Klänge auf derselben Frequenz addieren sich nicht automatisch. Steigen die Wellen gemeinsam, wird es lauter. Steigt die eine, während die andere fällt, löschen sie sich aus. Bei zwei gleichen Tönen sieht das so aus:

| Phasenversatz | Summe | Bei 50 Hz sind das |
|---|---|---|
| 0° | +6 dB | 0 ms |
| 90° | +3 dB | 5 ms |
| 120° | 0 dB | 6,7 ms |
| 150° | −5,7 dB | 8,3 ms |
| 180° | Stille | 10 ms |

Es geht also um wenige Millisekunden. Für diesen Artikel haben wir eine synthetische Kick, die auf 50 Hz fällt, mit einem stehenden Bass auf demselben Ton kombiniert und nur die Phase des Basses verschoben, ohne die Pegel anzufassen. Die Energie zwischen 30 und 120 Hz änderte sich um **5,2 dB** zwischen dem besten und dem schlechtesten Fall. Das repariert kein EQ: Du kannst 50 Hz anheben, so viel du willst, wenn sich die Wellen auslöschen, kommt nichts an.

<blockquote class="pull">Bevor du den Bass anhebst, prüf, ob sich Kick und Bass gegenseitig auslöschen.</blockquote>

## Die Methode, Schritt für Schritt

<ol class="steps-list">
<li><div><h3>Entscheide, wer unten das Sagen hat</h3><p>Hör den Track an und leg dich fest. Ist der Bass lang und melodisch, gehört ihm der Sub, und die Kick lebt zwischen 60 und 100 Hz. Ist der Bass kurz oder rhythmisch, darf die Kick bis 45-55 Hz hinunter, und der Bass beginnt darüber.</p></div></li>
<li><div><h3>Stimm die Kick</h3><p>Eine Kick, die nicht zum Bass gestimmt ist, trifft nie richtig. Leg sie auf den Grundton oder die Quinte: Es gibt ein Tutorial zum <a href="/de/artikel/kick-und-808-stimmen">Stimmen von Kick und 808</a> und ein Tool, das <a href="/de/tools/kick-808-stimmen">den Ton findet</a>.</p></div></li>
<li><div><h3>Prüf die Phase</h3><p>Loop einen Takt, hör in Mono und dreh die Polarität des Basses um. Klingt es voller, lass sie gedreht. Verschieb den Bass dann um 1-5 ms vor und zurück und bleib dort, wo du am meisten Gewicht hörst.</p></div></li>
<li><div><h3>Erst wegnehmen, dann anheben</h3><p>Hochpass auf den, der den Sub nicht hat. Danach 2-4 dB weniger auf dem Bass beim Grundton der Kick und ein Cut auf der Kick, wo der Bass seinen Körper hat, meist zwischen 100 und 200 Hz.</p></div></li>
<li><div><h3>Sidechain wie ein Atemzug</h3><p>Kompressor auf dem Bass, gesteuert von der Kick: schnelle Attack, 3-6 dB Reduktion, Release innerhalb einer Achtel vorbei. Bei 124 BPM sind das 242 ms, nachzulesen in der <a href="/de/artikel/bpm-in-ms-tabelle-delay">BPM-Tabelle</a>.</p></div></li>
<li><div><h3>Dem Bass Obertöne geben</h3><p>Auf kleinen Lautsprechern gibt es keine 50 Hz. Etwas Sättigung erzeugt Obertöne zwischen 100 und 400 Hz, und der Bass ist auch auf dem Handy hörbar, ohne mehr Sub.</p></div></li>
<li><div><h3>Unter 120 Hz mono halten</h3><p>Alles da unten bleibt in der Mitte. Kontrolliere es mit dem <a href="/de/tools/stereo-phasen-analysator">Phasen-Analysator</a>: Im Bass sollte die Korrelation nahe +1 bleiben.</p></div></li>
</ol>

## Startwerte nach Genre

| Genre | Kick | Bass | Sidechain |
|---|---|---|---|
| House, Tech House | 50-60 Hz, Attack bei 3-4 kHz | Körper 80-150 Hz | 3-5 dB, schnell |
| Techno | 45-55 Hz, mehr Rumble | hinter der Kick, oft ist er der Rumble | 5-8 dB |
| Afro und Melodic House | 50-60 Hz, kurz | langer Sub 40-55 Hz | 4-6 dB, weich |
| Trap, Hip-Hop | 80-100 Hz, Klick bei 2-5 kHz | 808 ab 35-60 Hz | 1-3 dB oder keiner |
| Pop | 60-80 Hz | 80-200 Hz, Obertöne bis 1 kHz | 1-3 dB |
| Rock, E-Bass | 60-80 Hz, Schlägel bei 3-5 kHz | 80-250 Hz | selten, lieber EQ |

Das sind Startpunkte, keine Presets: Die Tonart des Tracks ändert alles. Für Melodic Techno gibt es einen eigenen Leitfaden zum [Low-End im Melodic Techno](/de/artikel/low-end-melodic-techno). Wie sie in einem fertigen Track klingen, hörst du auf der Seite [Mixing und Mastering für House und Tech House](/de/house-tech-house-mixing-mastering).

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F9%2F99%2FRoland_TB-303_Bass_Line_Computer_Controlled.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F9%2F99%2FRoland_TB-303_Bass_Line_Computer_Controlled.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F9%2F99%2FRoland_TB-303_Bass_Line_Computer_Controlled.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1050" alt="Bass-Synthesizer Roland TB-303" loading="lazy" decoding="async"><figcaption>Die TB-303 lebt vor allem von ihren Obertönen: Deshalb verträgt sie sich so gut mit einer vollen Kick darunter. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Roland_TB-303_Bass_Line_Computer_Controlled.jpg" rel="noopener" target="_blank">eternal jamzzzz</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## So merkst du, ob es funktioniert

**Bei leiser Lautstärke.** Kannst du der Kick auch leise folgen, stimmt das Verhältnis. Verschwindet sie, fehlt ihr Attack, nicht Sub.

**Auf dem Handy.** Die Basslinie muss erkennbar sein. Verlierst du sie, fehlen Obertöne.

**Mit einer Referenz.** Vergleich deinen Bassbereich bei gleicher Lautheit mit einem Track deines Genres: So merkst du am schnellsten, dass du zu viel hast.

## Häufige Fragen

**Bei welcher Frequenz trennt man Kick und Bass?** Einen festen Wert gibt es nicht. Gib die unterste Oktave, unter etwa 60 Hz, nur einem von beiden und lass den anderen darüber arbeiten.

**Ist Sidechain Pflicht?** Nein. Spielen Kick und Bass nicht gleichzeitig oder wechselt das Arrangement sie ab, brauchst du ihn nicht. Unverzichtbar ist er bei langen, durchgehenden Bässen.

**Hochpass auf den Bass oder auf die Kick?** Auf den, der den Sub nicht hat. Auf beide an derselben Stelle gesetzt, wird der Track leer.

**Muss der Bass immer mono sein?** Unter 100-120 Hz ja, für Clubs, Vinyl und kleine Lautsprecher. Die Obertöne des Basses dürfen in die Breite gehen.

<div class="callout"><p><strong>Der Bass klingt bei dir gut und draußen nicht mehr?</strong> Genau darauf achte ich am meisten: Verhältnis von Kick und Bass, Phase und Übersetzung auf jedes System.</p><a class="cta" href="/de/mixing-engineer">Mix und Master</a></div>
