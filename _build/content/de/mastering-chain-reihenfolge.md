---
slug: mastering-chain-reihenfolge
group: catena-mastering-ordine
title: "Die Mastering-Kette: die Reihenfolge der Prozessoren, erklärt von einem Mastering-Engineer"
seo_title: "Mastering-Kette: die richtige Reihenfolge der Prozessoren"
description: "Die Reihenfolge der Prozessoren in einer Mastering-Kette: Korrektur-EQ, Kompression, Klang-EQ, Sättigung, Stereobild, Clipper und Limiter, Dither. Mit der hybriden Kette, die ich nutze, und Startwerten."
dek: "Im Mastering arbeitet jeder Prozessor auf dem ganzen Song, deshalb zählt die Reihenfolge noch mehr als im Mix. Hier ist die typische Kette, Glied für Glied, und wie ich sie in meinem Studio aufbaue."
date: 2026-12-15
category: mastering
tutorial: true
howto:
  time: PT60M
  tools: ["DAW oder Mastering-Editor", "EQ mit Mid/Side-Modus", "Bus-Kompressor", "Sättiger oder Bandemulation", "True-Peak-Limiter", "LUFS-Meter"]
order: 52
---

<div class="howto-meta"><span><b>Zeit</b>Eine Stunde pro Song</span><span><b>Niveau</b>Profi</span><span><b>Du brauchst</b>Einen Mid/Side-EQ, einen Bus-Kompressor, einen Sättiger, einen True-Peak-Limiter und ein LUFS-Meter</span></div>

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>Die typische Reihenfolge: Korrektur-EQ, Kompression, Klang-EQ, Sättigung, Stereobild, Clipper und Limiter, Dither. Die Messung von Lautheit und True Peak schließt die Kette.</li>
<li>Zuerst werden Probleme behoben, dann kommt Zusammenhalt, dann Farbe und Dichte; der Limiter kommt zuletzt und bringt den Pegel, ohne den Klang zu verändern.</li>
<li>Im Mastering sind die Eingriffe klein: 1–2 dB Kompression, EQ von einem halben bis anderthalb dB, wenige dB Limiting.</li>
<li>Mein True-Peak-Ceiling liegt bei −0,3/−0,2 dBTP mit True-Peak-Limiter und Oversampling; die Lautheit bestimmt das Genre, nicht eine feste Zahl.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fd%2Fde%2FManley_%2528AES_124%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fd%2Fde%2FManley_%2528AES_124%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fd%2Fde%2FManley_%2528AES_124%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1446" alt="Rack mit Manley-Mastering-Prozessoren, darunter ein Massive-Passive-Equalizer und ein Variable-Mu-Kompressor" loading="lazy" decoding="async"><figcaption>Eine Manley-Kette im Rack: Backbone-Umschalter, ein Equalizer der Massive-Passive-Familie, SLAM!-Limiter und Variable Mu. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Manley_(AES_124).jpg" rel="noopener" target="_blank">Hens Zimmerman</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

Im Mix arbeitet jeder Prozessor auf einer Spur. Im Mastering arbeitet jeder Prozessor auf dem ganzen Song: Ein dB EQ verändert Kick, Stimme und Becken gleichzeitig, und ein Kompressor, der auf die Bässe reagiert, bewegt auch die Gitarren. Deshalb zählt die Reihenfolge der Kette mehr als an jeder anderen Stelle der Produktion.

Es gibt keine Reihenfolge, die für jede Platte gilt, aber es gibt eine Logik: **zuerst Probleme beheben, dann Zusammenhalt schaffen, dann Farbe und Dichte, und erst am Ende den Pegel bringen**. Der Limiter ist das letzte Glied und darf nie die Arbeit der anderen machen.

## Die Kette in einer Tabelle

| # | Prozessor | Zweck | Wie viel, meistens |
|---|---|---|---|
| 1 | Korrektur-EQ | Resonanzen, Dröhnen, Bässe in Mono | schmale Cuts von 1–2 dB, nur wo nötig |
| 2 | Kompression | Zusammenhalt, Dynamikkontrolle | Ratio 1,5–2:1, 1–2 dB Gain Reduction |
| 3 | Klang-EQ | Gesamtbalance | breite Kuhschwänze von 0,5 bis 1,5 dB |
| 4 | Sättigung oder Band | Dichte, Obertöne, Kleber | so viel, dass man es erst im Bypass merkt |
| 5 | Stereobild | Breite, nur wenn nötig | minimale Eingriffe, Mono prüfen |
| 6 | Clipper und Limiter | Endpegel und True Peak | 1–2 dB am Clipper, 2–4 dB auf Spitzen am Limiter |
| 7 | Dither | Reduktion der Auflösung | nur beim Reduzieren der Bittiefe |

## Die Kette, Schritt für Schritt

<ol class="steps-list">
<li><div><h3>Hör zu und wähle Referenzen</h3><p>Bevor du einen Prozessor einsetzt, hör den ganzen Mix auf mehreren Systemen und wähle zwei oder drei gemasterte Referenzen aus dem Genre. Vergleiche sie immer bei gleicher Lautheit, sonst gewinnt der lautere Song: Der <a href="/de/tools/ab-referenz-player">A/B-Player dieser Seite</a> macht das automatisch. Die ganze Methode steht im Artikel über <a href="/de/artikel/referenztracks">Referenztracks</a>.</p></div></li>
<li><div><h3>Mit dem EQ korrigieren</h3><p>Das erste Glied beseitigt Probleme: eine Resonanz in den Mitten, Dröhnen zwischen 100 und 200 Hz, stechende Zischlaute. Kleine, schmale Cuts, nie mehr als nötig. Hier nutze ich oft Mid/Side: Bässe unter 100–120 Hz in der Mitte machen den Song stabiler und monosicherer. Mehr dazu im Artikel über <a href="/de/artikel/mid-side-eq-im-mastering">Mid/Side-EQ im Mastering</a>.</p></div></li>
<li><div><h3>Mit Kompression Zusammenhalt schaffen</h3><p>Ein Bus-Kompressor mit niedriger Ratio, 1,5 oder 2:1, Attack zwischen 10 und 30 ms, damit die Transienten durchkommen, und automatisches oder im Songtempo gesetztes Release. 1–2 dB Gain Reduction in den lautesten Passagen reichen: Der Song rückt zusammen und atmet als Ganzes. Ist nur ein Frequenzbereich das Problem, ist ein dynamischer EQ besser als ein Multiband: Die Unterschiede stehen in <a href="/de/artikel/multiband-kompression-oder-dynamischer-eq">Multiband-Kompression oder dynamischer EQ</a>.</p></div></li>
<li><div><h3>Mit dem Klang-EQ ausbalancieren</h3><p>Jetzt geht es um die Gesamtfarbe, mit breiten Kurven: etwas Gewicht unten, etwas Luft oben, eine kleine Präsenzkorrektur. Passive EQs im Pultec-Stil sind ideal, weil ihre Kuhschwänze breit und musikalisch sind. Ein halbes bis anderthalb dB: Im Mastering ist ein dB viel. Der berühmteste Handgriff ist der <a href="/de/artikel/pultec-trick-bass">Pultec-Trick im Bass</a>.</p></div></li>
<li><div><h3>Mit Sättigung oder Band Dichte hinzufügen</h3><p>Ein Band oder ein leichter Sättiger fügt Obertöne hinzu, rundet die härtesten Transienten ab und macht die Bässe dichter. Die richtige Dosis erkennst du, wenn du den Prozessor herausnimmst, nicht wenn du ihn einsetzt. Mehr dazu im Artikel über <a href="/de/artikel/saettigung-im-mix-und-master">Sättigung im Mix und Master</a>.</p></div></li>
<li><div><h3>Nur verbreitern, wenn nötig</h3><p>Ist der Mix schon offen, bleibt das Stereobild, wie es ist. Ist er schmal, eine leichte Verbreiterung der Mitten und Höhen, nie der Bässe. Prüf jedes Mal Mono: Ein breiter Master, der in Mono die Stimme verliert, ist ein falscher Master. Die Methode steht in <a href="/de/artikel/stereobreite-ohne-phasenprobleme">Stereobreite ohne Phasenprobleme</a>.</p></div></li>
<li><div><h3>Mit Clipper und Limiter den Pegel bringen</h3><p>Ein leichter Clipper kann 1–2 dB sehr kurzer Spitzen vor dem Limiter abschneiden, der dann besser arbeitet und weniger pumpt. Danach der Limiter im True-Peak-Modus mit Oversampling, Ceiling bei −0,3/−0,2 dBTP: Mit einem guten True-Peak-Limiter ist der Overshoot der Codecs viel kleiner als ein dB, und ein Ceiling von −1 dBTP verschenkt ohne Grund Lautheit. Mehr dazu in <a href="/de/artikel/clipper-oder-limiter">Clipper oder Limiter</a>, im Tutorial zum <a href="/de/artikel/limiter-im-mastering">Limiter</a> und im Artikel über <a href="/de/artikel/true-peak-minus-1-dbtp">True Peak</a>.</p></div></li>
<li><div><h3>Dither setzen und messen</h3><p>Dither kommt nur zum Einsatz, wenn die Auflösung reduziert wird, etwa von 32 auf 24 oder 16 Bit, und ist immer der letzte Prozessor. Dann messen: integrierte und Short-Term-Lautheit, LRA und True Peak, mit dem <a href="/de/tools/lufs-meter">LUFS-Meter dieser Seite</a> oder deinem eigenen. Zum Schluss hörst du den ganzen Song bei gleicher Lautstärke mit den Referenzen, auf mehreren Systemen.</p></div></li>
</ol>

<blockquote class="pull">Der Limiter bringt den Pegel. Muss er auch noch Kleber, Dichte und Glanz liefern, hat vor ihm etwas seine Arbeit nicht gemacht.</blockquote>

## Meine hybride Kette

In meinem Studio ist die Kette hybrid: ein analoger und ein digitaler Teil. Jedes Gerät hat eine genaue Aufgabe.

- **SSL Fusion**: Kleber und Tiefe, der erste Schritt, damit der Mix wie eine Platte klingt.
- **API 2500**: Bus-Kompression und Punch, für einen Song, der schiebt, ohne platt zu werden.
- **Bandmaschine**: Obertöne und Dichte im Bass.
- **Pultec**: Klangformung, breit und musikalisch.

Digital arbeite ich mit UAD, FabFilter, Waves und Ozone 12, für chirurgische Korrekturen, Mid/Side, Limiting und Messung. Die Reihenfolge ändert sich von Song zu Song, aber die Logik bleibt die der Tabelle: Probleme werden zuerst gelöst, der digitale Limiter schließt die Kette. Wenn du wissen willst, was jedes Gerät wirklich tut, gibt es den Artikel über [analoges Mastering](/de/artikel/analoges-mastering).

<figure class="fig-web"><img src="/assets/img/studio-2-1400.webp" srcset="/assets/img/studio-2-900.webp 900w, /assets/img/studio-2-1400.webp 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Angelo Pillon stellt die analoge Kette in seinem Mixing- und Mastering-Studio ein" width="1400" height="840" loading="lazy" decoding="async"><figcaption>In meinem Studio, an der analogen Kette: Jeder Regler bewegt sich nur wenig, aber auf dem ganzen Song.</figcaption></figure>

## Wann sich die Reihenfolge ändert

**Sättigung vor der Kompression.** Soll der Kompressor auch die hinzugefügten Obertöne zusammenkleben, kommt das Band zuerst. Der Klang wird kompakter und weniger offen: Das mache ich bei aggressiveren Genres.

**Klang-EQ vor der Kompression.** Ein Boost vor dem Kompressor lässt ihn stärker auf diesen Bereich reagieren. Nützlich, wenn die Kompression der Kick oder der Stimme folgen soll, riskant, wenn der Boost im Bass liegt.

**Mid/Side vor allem anderen.** Hat der Mix viel Sub an den Seiten, hole ich ihn am Anfang in die Mitte: Ein Kompressor, der auf phasenverschobene Bässe reagiert, arbeitet für den Rest der Kette schlecht.

**Gar keine Kompression.** Manche Mixe sind schon kompakt: Sie weiter zu komprimieren, nimmt ihnen das Leben. Gutes Mastering weiß auch, wann man einen Prozessor weglässt.

## Wie laut soll der Master sein

Die finale Lautheit hängt vom Genre ab und davon, wo der Song laufen wird. Für elektronische Clubmusik liegen meine Referenzen je nach Projekt zwischen −7 und −9 LUFS integriert; für akustischen Pop, Jazz oder dynamischere Musik deutlich darunter. Streamingdienste normalisieren die Lautstärke, ein lauterer Master klingt auf Spotify also nicht lauter, kann aber dichter oder gequetschter klingen. Mehr dazu in [wie laut sollte ein Master sein](/de/artikel/wie-laut-sollte-ein-master-sein) und im Artikel über [LUFS und Streaming 2026](/de/artikel/lufs-streaming-2026).

## Die häufigsten Fehler

**Der Limiter macht alles.** 8–10 dB Limiting auf einem unvorbereiteten Mix ergeben einen Master, der pumpt und verzerrt. Dichte entsteht vorher.

**Zu viele Prozessoren.** Jedes Glied bringt einen kleinen Kompromiss. Eine Kette aus vier gut gewählten Prozessoren klingt besser als eine aus zwölf.

**Vergleiche bei unterschiedlicher Lautstärke.** Ein lauterer Master wirkt immer besser. Jeder Vergleich, mit dem Mix und mit Referenzen, gehört lautheitsangeglichen.

**Mono und True Peak vergessen.** Ein Master, der in Mono hohl wird oder das True-Peak-Ceiling überschreitet, klingt genau dort schlecht, wo die Leute hören: im Auto, auf dem Handy, im Streaming.

## Häufige Fragen

**In welcher Reihenfolge kommen EQ und Kompressor im Mastering?** Meist Korrektur-EQ vor dem Kompressor und Klang-EQ danach. So reagiert der Kompressor nicht auf die Probleme, und die Farben werden nicht plattgedrückt.

**Kommt der Limiter immer zuletzt?** Ja, nur vor dem Dither. Nach dem Limiter kann jeder Prozessor die Spitzen wieder über das True-Peak-Ceiling heben.

**Wie viele LUFS soll ein Master haben?** Das hängt vom Genre ab: bei elektronischer Clubmusik oft zwischen −7 und −9 LUFS integriert, bei dynamischeren Genres weniger. Entscheidend ist, wie er nach der Normalisierung der Plattformen klingt, nicht die Zahl.

**Braucht man eine analoge Kette für einen guten Master?** Nein, man kann auch komplett digital gut mastern. Analog bringt Tiefe und Dichte, die anders schwer zu erreichen sind, und deshalb nutze ich es, aber die Ohren dessen, der arbeitet, zählen mehr.

<div class="callout"><p><strong>Du willst einen lauten, tiefen, sauberen Master, bereit für Streaming und Club?</strong> Mastering mit hybrider analoger und digitaler Kette, True Peak unter Kontrolle, Apple-Digital-Masters-zertifiziert.</p><a class="cta" href="/de/mastering-engineer">Mastering</a></div>
