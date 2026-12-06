---
slug: parallelkompression
group: compressione-parallela
title: "Parallelkompression: Dichte und Energie, ohne die Transienten zu verlieren"
seo_title: "Parallelkompression: so nutzt du sie im Mix"
description: "Was Parallelkompression ist, wie du sie auf Drums, Gesang, Bass und Gitarren einstellst, wie viel du beimischst und welche Fehler du vermeiden solltest."
dek: "Stark komprimieren, wenig beimischen: der Trick, der einem Mix Körper und Energie gibt, ohne ihn plattzudrücken. So nutze ich ihn, Instrument für Instrument."
date: 2026-11-21
category: tutorial
tutorial: true
howto:
  time: PT20M
  tools: ["DAW", "Kompressor", "Aux-Bus oder Mix-Regler"]
order: 0
---

<div class="howto-meta"><span><b>Zeit</b>20 Minuten</span><span><b>Niveau</b>Fortgeschritten</span><span><b>Du brauchst</b>Deine DAW, einen Kompressor und einen Aux-Bus</span></div>

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>Parallelkompression mischt eine stark komprimierte Kopie eines Signals mit dem unbearbeiteten Original.</li>
<li>Das Original behält die Transienten, die komprimierte Kopie hebt leise Details und das Ausklingen der Noten an.</li>
<li>Typische Einstellungen: schneller Attack, hohe Ratio, 10-20 dB Gain Reduction, mit 10-30 % beigemischt.</li>
<li>Prüf immer Phase und Latenz, und vergleich bei gleicher Lautstärke.</li>
</ul></div>

Parallelkompression, auch „New York Compression“ genannt, ist eine der Techniken, die ich am häufigsten nutze, um einen lauten, energiegeladenen Sound zu bekommen, der nie dumpf oder mechanisch wird. Die Idee ist einfach: Statt eine Spur direkt zu komprimieren, komprimierst du eine Kopie übertrieben stark und mischst sie unter das Original.

Das Original behält seinen Attack, seine Dynamik, das Leben der Performance. Die komprimierte Kopie holt alles nach oben, was sonst unten bleibt: das Ausklingen der Snare, den Atem in der Stimme, das Sustain des Basses. Das Ergebnis ist dichter und präsenter, aber es atmet noch.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F0%2F03%2FLA-2A%252C_1176%252C_Distressors%252C_PCM_196.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F0%2F03%2FLA-2A%252C_1176%252C_Distressors%252C_PCM_196.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F0%2F03%2FLA-2A%252C_1176%252C_Distressors%252C_PCM_196.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Rack mit LA-2A, 1176 und zwei Distressor-Kompressoren" width="1400" height="1147" loading="lazy" decoding="async"><figcaption>LA-2A, 1176 und Distressor: drei klassische Kompressoren, die ich auch parallel einsetze, jeder mit eigenem Charakter. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:LA-2A,_1176,_Distressors,_PCM_196.jpg" rel="noopener" target="_blank">The Midnite Wolf</a>, <a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener" target="_blank">CC0</a>, via Wikimedia Commons</span></figcaption></figure>

## Warum es funktioniert

Ein normaler Kompressor senkt die Spitzen ab. Parallelkompression macht fast das Gegenteil: Sie lässt die Spitzen unberührt und hebt die leisen Stellen an. Es ist eine Form von Kompression „nach oben“, die das Ohr als natürlicher empfindet, weil die Transienten bleiben, wo die Performance sie gesetzt hat.

| | Serielle Kompression | Parallelkompression |
|---|---|---|
| Transienten | werden kürzer | bleiben intakt |
| Leise Details | bleiben, wo sie sind | kommen nach oben |
| Dichte | steigt, manchmal zu sehr | steigt kontrolliert |
| Charakter | hängt ganz vom Kompressor ab | mit einem Fader dosierbar |
| Risiko | plattgedrückter Klang | Matsch und Phasenprobleme |

## So richtest du sie ein, Schritt für Schritt

<ol class="steps-list">
<li><div><h3>Leg einen Parallel-Bus an</h3><p>Leg einen Aux-Bus an und schick die Spuren, die du komprimieren willst, per Post-Fader-Send dorthin. Alternativ nutzt du den Mix-Regler des Kompressors, falls vorhanden: Das Prinzip ist dasselbe, aber auf einem Bus kannst du nur den komprimierten Anteil equalisieren und sättigen.</p></div></li>
<li><div><h3>Komprimier ohne Angst</h3><p>Auf dem Bus läuft der Kompressor zu 100 %. Schneller Attack (0,1-1 ms), mittelschnelles Release (50-150 ms, im Tempo des Songs), hohe Ratio (8:1 bis 20:1). Ziel sind 10-20 dB Gain Reduction: Solo sollte es fast hässlich klingen.</p></div></li>
<li><div><h3>Bei null anfangen und langsam hochziehen</h3><p>Zieh den Bus-Fader ganz herunter und dann langsam hoch, während du den ganzen Mix hörst. Hör auf, wenn Dichte und Gewicht kommen, bevor man die Kompression hört. Meist sind das 10 bis 30 % des Originalsignals.</p></div></li>
<li><div><h3>Phase und Latenz prüfen</h3><p>Die DAW gleicht die Latenz der Plugins aus, aber bei Outboard, Plugins mit Lookahead oder komplexen Ketten lohnt sich die Kontrolle. Wird der Klang beim Beimischen hohler statt voller, gibt es eine Verzögerung zwischen den Signalen: Richte sie aus, bevor du weitermachst. Wie, erkläre ich im Tutorial zu <a href="/de/artikel/phase-und-mono-kompatibilitaet">Phase und Mono-Kompatibilität</a>.</p></div></li>
<li><div><h3>Nur die Kopie equalisieren</h3><p>Ein Hochpass auf dem Parallel-Bus um 100-150 Hz verhindert, dass die Kompression den Bass aufbläht. Eine leichte Präsenzanhebung oder etwas Sättigung auf dem Bus bringt Energie, ohne das Original anzufassen.</p></div></li>
<li><div><h3>Bei gleicher Lautstärke vergleichen</h3><p>Der Bus bringt Pegel dazu: Im Vergleich mit dem Mix ohne Parallelspur gewinnt er immer, weil er lauter ist. Senk das Gesamtniveau beim Einschalten etwas ab und urteile dann.</p></div></li>
</ol>

## Instrument für Instrument

| Instrument | Typischer Kompressor | Starteinstellungen | Anteil |
|---|---|---|---|
| Drums | FET wie der 1176, Distressor | schneller Attack und Release, hohe Ratio, 15-20 dB Reduktion | 15-30 % |
| Gesang | FET wie der 1176 | mittelschneller Attack, Ratio 8:1, 8-12 dB Reduktion | 10-25 % |
| Bass | optisch oder FET | Ratio 4-8:1, 6-10 dB Reduktion | 20-40 % |
| Gitarren | Distressor, FET | schneller Attack, etwas Sättigung | 10-20 % |
| Mixbus | sanfter VCA | langsamer Attack, 3-5 dB Reduktion | 5-15 %, selten |

Beim Bass ist die Parallelkompression besonders wertvoll für alle, die am Handy hören: Die Noten bleiben gleichmäßiger und die Obertöne präsenter, also hört man den Bass auch ohne Subwoofer.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F1%2F14%2FUA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg%2F1920px-UA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F1%2F14%2FUA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg%2F1920px-UA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F1%2F14%2FUA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg%2F1920px-UA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Universal-Audio-1176-Limiter im Rack, von der Seite" width="1400" height="933" loading="lazy" decoding="async"><figcaption>Der 1176 parallel auf dem Gesang: Dichte und Biss, während die Hauptspur natürlich bleibt. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:UA_LA1176_Rev.A_(Universal_Audio_Limiting_Amplifier)_angled_-_1093_Studios,_Athens,_Georgia_(2010-06-21_03.14.39_by_John_Tuggle).jpg" rel="noopener" target="_blank">John Tuggle</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## Wie ich sie beim Gesang einsetze

Auf Gesang nutze ich den 1176 nicht in Serie: Bei starker Gain Reduction verändert er die Klangfarbe zu sehr, und die Stimme verliert ihre Natürlichkeit. Ich setze ihn parallel ein, kräftig gefahren, und mische ihn unter die Hauptstimme, die in Serie durch einen LA-2A läuft, für Rundheit, Fülle und Kontrolle.

So hat die Stimme den Biss und die Konstanz, die sie über dem Mix braucht, während der Attack der Konsonanten und der Atem echt bleiben. Die komplette Kette findest du im Tutorial zur [Vocal-Kompression](/de/artikel/vocal-kompression), und wenn der Gesang noch nicht aufgenommen ist, fang mit [Gesang zu Hause aufnehmen](/de/artikel/gesang-zuhause-aufnehmen) an.

<blockquote class="pull">Das Originalsignal behält das Leben, das komprimierte bringt das Gewicht. Das ganze Geheimnis liegt in der Dosis.</blockquote>

## Die häufigsten Fehler

**Zu viel beigemischt.** Ab einem gewissen Punkt ist parallel nicht mehr parallel: Der Mix klingt so plattgedrückt wie bei normaler Kompression, nur lauter.

**Die Phase ignorieren.** Eine Verzögerung von wenigen Samples zwischen Original und Kopie erzeugt einen Kammfilter. Der Klang wird dünner, gerade als du ihn füllen wolltest.

**Auch den Bass komprimieren.** Die komprimierte Kopie bläht alles unter 150 Hz auf. Ohne Hochpass wird der Mix matschig, und das Mastering verliert Headroom.

**Überall einsetzen.** Drums, Gesang und Bass reichen oft. Hat jede Spur ihren eigenen Parallel-Bus, sticht nichts mehr heraus.

Auf dem Mixbus kann Parallelkompression funktionieren, aber nur sehr behutsam: Dafür gibt es das Tutorial zur [Mixbus-Kompression](/de/artikel/mixbus-kompression).

## Häufige Fragen

**Was ist der Unterschied zwischen Parallel-Bus und Mix-Regler am Kompressor?** Das Ergebnis ist ähnlich. Ein Bus erlaubt dir zusätzlich, nur den komprimierten Anteil zu equalisieren, zu sättigen und zu automatisieren, und mehrere Spuren gleichzeitig hinzuschicken.

**Wie viel Kompression braucht der Parallel-Bus?** Viel: 10-20 dB Reduktion sind normal. Wie viel am Ende ankommt, bestimmt der Bus-Fader, nicht der Threshold.

**Kann man Parallelkompression auf dem Master nutzen?** Man kann, in kleinen Dosen und mit langsamem Attack. Im Mastering baue ich Dichte lieber mit der analogen Kette und dem Bandgerät auf.

**Warum heißt sie New York Compression?** Weil sie in den Studios von New York sehr häufig auf Schlagzeug eingesetzt wurde. Heute ist sie in jedem Genre Standard.

<div class="callout"><p><strong>Du willst einen dichten, energiegeladenen Mix, der noch atmet?</strong> Parallele und serielle Kompression in der analogen Kette, mit 1176, LA-2A und Distressor.</p><a class="cta" href="/de/mixing-engineer">Mix und Master</a></div>
