---
slug: la-2a-vs-1176-gesang
group: la-2a-vs-1176-voce
title: "LA-2A oder 1176 auf dem Gesang? Unterschiede, Einstellungen und wie du sie kombinierst"
seo_title: "LA-2A vs 1176 auf Vocals: Unterschiede und Einstellungen"
description: "Optischer LA-2A oder FET-1176: wie sie funktionieren, Attack- und Release-Zeiten, Startwerte auf dem Gesang und warum ich den LA-2A seriell und den 1176 parallel einsetze."
dek: "Sie sind die zwei berühmtesten Kompressoren der Geschichte und landen fast immer auf derselben Stimme. Aber sie machen nicht dasselbe: Der eine glättet, der andere beißt."
date: 2026-12-13
category: mixing
tutorial: true
howto:
  time: PT20M
  tools: ["Optischer Kompressor im LA-2A-Stil", "FET-Kompressor im 1176-Stil", "Aux-Bus", "DAW"]
order: 47
---

<div class="howto-meta"><span><b>Zeit</b>20 Minuten</span><span><b>Niveau</b>Fortgeschritten</span><span><b>Du brauchst</b>Einen Kompressor im LA-2A-Stil, einen im 1176-Stil und einen Aux-Bus</span></div>

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>Der LA-2A ist ein optischer Kompressor: mittlere Attack von 10 ms, zweistufiges Release, nur zwei Regler. Er glättet die Stimme weich und musikalisch.</li>
<li>Der 1176 ist ein FET-Kompressor: Attack von 20 bis 800 Mikrosekunden, Release von 50 ms bis 1,1 Sekunden, vier Ratios. Er fängt Spitzen ab und bringt Biss.</li>
<li>Auf dem Gesang setze ich den LA-2A seriell ein, für Rundheit, Fülle und Kontrolle, und den 1176 parallel, für Dichte und Präsenz, ohne die Klangfarbe zu verbiegen.</li>
<li>Wenn du nur einen hast: LA-2A für Pop, R&amp;B und Balladen, 1176 für Rap, Rock und Stimmen, die kratzen sollen.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fac%2FTeletronix_LA-2A_Leveling_Amplifier_-_PatchWerk_Recording_Studios%252C_2007_%2528edit_%2526_clip%2529.jpg%2F1920px-Teletronix_LA-2A_Leveling_Amplifier_-_PatchWerk_Recording_Studios%252C_2007_%2528edit_%2526_clip%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fac%2FTeletronix_LA-2A_Leveling_Amplifier_-_PatchWerk_Recording_Studios%252C_2007_%2528edit_%2526_clip%2529.jpg%2F1920px-Teletronix_LA-2A_Leveling_Amplifier_-_PatchWerk_Recording_Studios%252C_2007_%2528edit_%2526_clip%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fac%2FTeletronix_LA-2A_Leveling_Amplifier_-_PatchWerk_Recording_Studios%252C_2007_%2528edit_%2526_clip%2529.jpg%2F1920px-Teletronix_LA-2A_Leveling_Amplifier_-_PatchWerk_Recording_Studios%252C_2007_%2528edit_%2526_clip%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="797" alt="Zwei optische Kompressoren Teletronix LA-2A in einem Studio-Rack" loading="lazy" decoding="async"><figcaption>Zwei Teletronix LA-2A im Rack: Gain, Peak Reduction und ein VU-Meter. Mehr braucht es nicht. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Teletronix_LA-2A_Leveling_Amplifier_-_PatchWerk_Recording_Studios,_2007_(edit_%26_clip).jpg" rel="noopener" target="_blank">Jon Gos, bearbeitet von Clusternote</a>, <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener" target="_blank">CC BY 4.0</a>, via Wikimedia Commons</span></figcaption></figure>

Öffnest du die Vocal Chain einer Pop-, Rap- oder R&amp;B-Platte, findest du mit hoher Wahrscheinlichkeit einen LA-2A, einen 1176 oder beide. In meinem Studio habe ich beide als Hardware, und es sind die zwei Kompressoren, die ich auf fast jeder Leadstimme einsetze. Sie aber einfach hintereinander zu schalten, ohne zu verstehen, was sie tun, ist der schnellste Weg zu einer flachen Stimme.

Der Unterschied liegt nicht in der Marke, sondern in der Technik. Der eine reagiert mit der Trägheit einer optischen Zelle, der andere mit der Geschwindigkeit eines Transistors. Daraus ergibt sich alles andere.

## Zwei Geräte, zwei Philosophien

Der **LA-2A** wurde von James F. Lawrence II entwickelt und ab 1962 von Teletronix gebaut. Sein Herz ist die T4-Zelle: ein Panel, das mit dem Audiosignal aufleuchtet, und ein Fotowiderstand, der dieses Licht liest und den Pegel absenkt. Das Licht geht nicht schlagartig an und aus, deshalb ist die Kompression weich und vom Material abhängig. Universal Audio baut ihn seit 1999 wieder.

Der **1176** stammt von Universal Audio, der Firma von Bill Putnam, und wurde 1968 als Peak-Limiter mit reiner Transistorschaltung vorgestellt. Statt einer optischen Zelle nutzt er einen FET und ist extrem schnell. Sein Threshold ist fest: Wie stark er komprimiert, bestimmst du damit, wie weit du den Input-Regler aufdrehst.

| | LA-2A | 1176 |
|---|---|---|
| Technik | optisch, T4-Zelle | FET |
| Attack | im Mittel 10 ms | 20 bis 800 µs |
| Release | etwa 60 ms für die ersten 50 %, dann 1 bis 15 s | 50 ms bis 1,1 s |
| Ratio | Compress oder Limit, kein Wert zu wählen | 4:1, 8:1, 12:1, 20:1 und „All Buttons“ |
| Regler | Gain, Peak Reduction | Input, Output, Attack, Release, Ratio |
| Charakter | weich, rund, gleichmäßig | schnell, präsent, mit Biss |
| Auf dem Gesang | glätten | Spitzen fangen und Energie geben |

Ein Detail, das alle verwirrt: Beim 1176 werden Attack und Release schneller, je weiter du die Regler nach rechts drehst, genau umgekehrt wie bei fast allen anderen Kompressoren.

## So klingt der LA-2A auf dem Gesang

Der LA-2A packt die Worte nicht, er begleitet sie. Das zweistufige Release ist sein Geheimnis: Die erste Hälfte kehrt schnell zurück, der Rest sehr langsam, je nachdem, wie stark er vorher gearbeitet hat. Das Ergebnis ist eine Stimme, die vorne bleibt, voll und rund, ohne dass man den Kompressor öffnen und schließen hört.

Eingestellt ist er in einer Minute. Peak Reduction bestimmt, wie stark er komprimiert, Gain gleicht den Pegel aus. Auf den lauten Phrasen ziele ich auf 3–5 dB Gain Reduction, mit dem Schalter auf Compress. Im Limit-Modus wird die Kompression bestimmter: Den nutze ich nur, wenn die Stimme sehr große Dynamiksprünge hat.

## So klingt der 1176 auf dem Gesang

Der 1176 ist das Gegenteil: Er reagiert auf Konsonanten, Ausbrüche und Silben, die herausspringen. Mit schneller Attack und hoher Ratio fügt er eine leichte Verzerrung und eine Präsenz hinzu, durch die die Stimme näher und aggressiver wirkt. Im „All Buttons“-Modus, alle Ratio-Tasten gleichzeitig gedrückt, landet die Ratio zwischen 12:1 und 20:1, und das Verhalten der Schaltung ändert sich: Das ist der gequetschte, kratzige Sound unzähliger Rock- und Rap-Platten.

Genau deshalb setze ich ihn auf der Leadstimme nicht seriell ein: Bei starker Gain Reduction verändert er die Klangfarbe zu sehr, und die Stimme verliert ihre Natürlichkeit.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F1%2F14%2FUA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg%2F1920px-UA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F1%2F14%2FUA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg%2F1920px-UA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F1%2F14%2FUA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg%2F1920px-UA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Limiting Amplifier Universal Audio 1176 in einem Studio-Rack, seitlich fotografiert" width="1400" height="933" loading="lazy" decoding="async"><figcaption>Der 1176: fester Threshold, der Input-Regler bestimmt die Kompression, dazu die vier Ratio-Tasten. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:UA_LA1176_Rev.A_(Universal_Audio_Limiting_Amplifier)_angled_-_1093_Studios,_Athens,_Georgia_(2010-06-21_03.14.39_by_John_Tuggle).jpg" rel="noopener" target="_blank">John Tuggle</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## So setze ich sie zusammen ein, Schritt für Schritt

<ol class="steps-list">
<li><div><h3>Erst mit Clip Gain ausgleichen</h3><p>Senke die Phrasen, die herausspringen, und hebe die an, die verschwinden, noch vor jedem Kompressor. So arbeitet der LA-2A auf einer schon gleichmäßigen Stimme und muss nicht innerhalb einer Phrase von null auf zehn dB springen. Mehr dazu im Tutorial zum <a href="/de/artikel/gain-staging-im-daw">Gain Staging</a>.</p></div></li>
<li><div><h3>LA-2A seriell, ganz ruhig</h3><p>Schalter auf Compress, Peak Reduction, bis die lautesten Phrasen um 3–5 dB sinken. Dann Gain hochdrehen, bis Bypass und komprimiertes Signal gleich laut sind. Die Stimme soll ruhiger und voller wirken, nicht kleiner.</p></div></li>
<li><div><h3>Leg einen Parallel-Bus für den 1176 an</h3><p>Schick die Stimme auf einen Aux-Bus mit dem 1176 auf 100 %. Ratio 8:1 oder „All Buttons“, Attack etwa auf 3 (beim 1176 trotzdem unter einer Millisekunde), schnelles Release, etwa auf 7. Dreh den Input auf 10–15 dB Gain Reduction: Im Solo soll es fast zu viel klingen.</p></div></li>
<li><div><h3>Misch den Parallel-Bus unter die Stimme</h3><p>Starte mit dem Bus ganz unten und zieh ihn hoch, während du den ganzen Mix hörst. Meist höre ich zwischen 10 und 25 % des Stimmpegels auf: Dichte und Präsenz kommen dazu, aber der Anschlag der Konsonanten und die Atmer bleiben echt. Das Prinzip ist dasselbe wie bei der <a href="/de/artikel/parallelkompression">Parallelkompression</a>.</p></div></li>
<li><div><h3>Behalte die Zischlaute im Blick</h3><p>Ein hart gefahrener 1176 hebt die S-Laute an. Passiert das, setz einen De-Esser auf den Parallel-Bus vor den Kompressor und einen zweiten, leichten De-Esser auf die Stimme hinter den LA-2A. Hier steht, wie du ihn einstellst, ohne Leben wegzunehmen: <a href="/de/artikel/de-esser-zischlaute">De-Esser auf dem Gesang</a>.</p></div></li>
<li><div><h3>Vergleiche bei gleicher Lautstärke, im Mix</h3><p>Schalte die ganze Kette in Bypass und gleiche den Pegel aus. Wenn du mit Kompression jedes Wort auch leise verstehst und die Stimme nicht an einem festen Pegel festklebt, bist du fertig.</p></div></li>
</ol>

<blockquote class="pull">Der LA-2A seriell hält die Stimme ruhig. Der 1176 parallel gibt ihr Gewicht. Keiner von beiden soll zu viel arbeiten.</blockquote>

## Die klassische Kette: erst 1176, dann LA-2A seriell

Auf vielen Platten findest du die beiden Kompressoren in Serie: zuerst den 1176, der 2–3 dB von den härtesten Spitzen nimmt, dann den LA-2A, der ruhig glättet. Das funktioniert, vor allem in Rock und Rap, wenn der Biss des FET zum Sound gehört. Diese Kette beschreibe ich auch im Tutorial zur [Vocal-Kompression](/de/artikel/vocal-kompression), samt der Variante mit umgekehrter Reihenfolge.

Ich meide sie, wenn der 1176 die Klangfarbe zu sehr verändert, also fast immer bei Pop-, R&amp;B- und Singer-Songwriter-Stimmen. Mit dem Parallel-Weg bekomme ich dieselbe Energie, aber die Klangfarbe bleibt die, die der Sänger aufgenommen hat.

## Wenn du nur einen nutzen kannst

**Nimm den LA-2A**, wenn die Stimme natürlich und warm bleiben soll: Pop, R&amp;B, [Blues und Soul](/de/blues-soul-mixing-mastering), Balladen, Singer-Songwriter. Er verzeiht viel und ist schwer falsch einzustellen.

**Nimm den 1176**, wenn die Stimme den Mix durchschneiden und Attitüde haben soll: Rap, Trap, Rock, Punk, aggressiver Pop. Mit 4:1 und langsamer Attack kann er auch sehr dezent sein.

Die offiziellen und die verbreitetsten Emulationen, etwa die Collections von Universal Audio oder CLA-2A und CLA-76 von Waves, sind treu genug, um sie ohne Bedenken zu nutzen. Wenn du an Rap und Trap arbeitest, findest du meine komplette Kette im Artikel über [Rap- und Trap-Vocals mit Auto-Tune](/de/artikel/rap-trap-vocals-autotune).

## Die häufigsten Fehler

**Zu viel Gain Reduction am LA-2A.** Über konstante 6–7 dB hinaus wird die Stimme matt und verliert die Dynamik, die sie menschlich macht.

**Attack am 1176 immer auf Anschlag.** Mit der schnellsten Attack zerdrückt der 1176 die Konsonanten, und die Stimme verliert Definition. Mach ihn langsamer, bis „t“ und „p“ wieder hörbar sind.

**Im Solo urteilen.** Ein Kompressor, der im Solo perfekt klingt, kann die Stimme im Mix verschwinden lassen, und umgekehrt. Entscheide immer mit dem ganzen Song.

**Den Pegel nicht angleichen.** Jede Kompression, die den Pegel anhebt, klingt besser. Ehrlich ist nur der Vergleich bei gleicher Lautstärke.

## Häufige Fragen

**Ist für Rap der LA-2A oder der 1176 besser?** Meist der 1176, der den Flow immer vorne hält und Biss bringt. Ein LA-2A dahinter, seriell oder parallel, hilft aber, die Stimme voller zu machen.

**Kann man sie auch auf dem Bass einsetzen?** Ja, beide sind auch auf dem Bass Klassiker: der LA-2A für einen gleichmäßigen, weichen Pegel, der 1176 für Anschlag und Definition der Töne.

**Was bedeutet „All Buttons In“?** Alle Ratio-Tasten des 1176 gleichzeitig zu drücken. Die Ratio steigt auf 12:1 bis 20:1, und die Schaltung verhält sich anders, mit sehr aggressiver, gefärbter Kompression.

**In welcher Reihenfolge kommen LA-2A und 1176, wenn ich sie seriell einsetze?** Klassisch zuerst der 1176 für die Spitzen, danach der LA-2A zum Glätten. Umgekehrt klingt es weicher, und der 1176 fängt nur noch die letzten Spitzen ab.

<div class="callout"><p><strong>Du willst eine Stimme, die vorne steht, voll und natürlich?</strong> Mix mit LA-2A und 1176 als Hardware in der analogen Kette, Tuning inklusive.</p><a class="cta" href="/de/mixing-engineer">Mix und Master</a></div>

## Quellen

- [Universal Audio, Tipps und Tricks für den 1176](https://www.uaudio.com/blogs/ua/1176-collection-tips)
- [Universal Audio, die Geschichte des 1176](https://www.uaudio.com/blog/analog-obsession-1176-history)
- [Wikipedia, LA-2A Leveling Amplifier](https://en.wikipedia.org/wiki/LA-2A_Leveling_Amplifier)
- [Wikipedia, 1176 Peak Limiter](https://en.wikipedia.org/wiki/1176_Peak_Limiter)
