---
slug: mit-welcher-lautstaerke-mischen
group: a-che-volume-mixare
title: "Mit welcher Lautstärke mischen? Abhörpegel, Kurven gleicher Lautstärke und müde Ohren"
seo_title: "Mit welcher Lautstärke mischen? Der richtige Abhörpegel in dB"
description: "Mit welcher Lautstärke du mischen und mastern solltest: warum der Pegel verändert, was du hörst, Referenzwerte in dB SPL für kleine Räume, wie du deine Monitore mit einem Pegelmesser kalibrierst und wie lange du sicher hören kannst."
dek: "Je lauter du aufdrehst, desto schöner wirkt der Mix. Das ist eine Falle: Das Ohr ändert seinen Frequenzgang mit dem Pegel. So laut arbeite ich, und so legst du deinen Pegel ein für alle Mal fest."
date: 2026-12-14
category: mixing
tutorial: true
howto:
  time: PT20M
  tools: ["Schallpegelmesser oder die App NIOSH SLM", "Rosa Rauschen bei −20 dBFS RMS", "Monitor-Controller oder Lautstärkeregler"]
order: 50
---

<div class="howto-meta"><span><b>Zeit</b>20 Minuten, einmalig</span><span><b>Niveau</b>Einsteiger</span><span><b>Du brauchst</b>Einen Pegelmesser oder eine Mess-App, rosa Rauschen und deine Monitore</span></div>

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>Unser Gehör ist nicht linear: Leise hören wir weniger Bässe und weniger extreme Höhen, laut klingt alles voller und schöner. Deshalb verändert die Lautstärke die Mix-Entscheidungen.</li>
<li>Studiostandards kalibrieren Monitore mit rosa Rauschen bei −20 dBFS RMS: 85 dB SPL pro Lautsprecher im Kino, 83 im K-System von Bob Katz, weniger in kleinen Räumen.</li>
<li>In der Praxis arbeite ich fast immer mit mittlerem Pegel, 75 bis 80 dB SPL am Abhörplatz, prüfe oft leise und drehe nur für ein paar Sekunden laut.</li>
<li>Ohren ermüden: 85 dBA für 8 Stunden ist der von NIOSH empfohlene Grenzwert, und alle 3 dB mehr halbieren die Zeit.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F8%2F85%2FOcean_Way_and_Yamaha_NS-10_Monitors_at_Audio_Mix_House%252C_Studio_B_%252813430242813%2529.jpg&amp;w=1351&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F8%2F85%2FOcean_Way_and_Yamaha_NS-10_Monitors_at_Audio_Mix_House%252C_Studio_B_%252813430242813%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F8%2F85%2FOcean_Way_and_Yamaha_NS-10_Monitors_at_Audio_Mix_House%252C_Studio_B_%252813430242813%2529.jpg&amp;w=1351&amp;q=80 1351w" sizes="(max-width: 760px) 100vw, 760px" width="1351" height="900" alt="Studiomonitore Yamaha NS-10 und Hauptmonitore über einem Mischpult" loading="lazy" decoding="async"><figcaption>Yamaha NS-10 und Hauptmonitore auf dem Pult: Derselbe Mix klingt auf verschiedenen Lautsprechern anders, aber auch auf denselben Lautsprechern bei verschiedener Lautstärke. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Ocean_Way_and_Yamaha_NS-10_Monitors_at_Audio_Mix_House,_Studio_B_(13430242813).jpg" rel="noopener" target="_blank">Audio Mix House</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

Es ist eine der Fragen, die mir Produzenten, die selbst mischen, am häufigsten stellen: Mit welcher Lautstärke soll ich arbeiten? Klingt nach Geschmackssache, verändert aber den Mix. Derselbe Song, bei 65 oder bei 90 dB gehört, führt zu anderen Entscheidungen bei Bässen, Höhen, Stimme und Kompression.

Die kurze Antwort: **mit mittlerer Lautstärke, immer derselben, und häufigen Kontrollen leiser**. Die lange Antwort erklärt, warum, und wie du diesen Pegel mit einer Messung statt nach Gefühl festlegst.

## Warum die Lautstärke verändert, was du hörst

Das menschliche Ohr ist kein Messmikrofon. Seine Empfindlichkeit ändert sich mit der Frequenz und mit dem Pegel: Leise verlieren wir vor allem die tiefen Frequenzen und in geringerem Maß die ganz hohen. Mit steigender Lautstärke wird der Frequenzgang gleichmäßiger, und der Klang wirkt voller, reicher, schöner.

Fletcher und Munson haben das schon 1933 gemessen; heute beschreibt die Norm ISO 226 diese Kurven gleicher Lautstärkeempfindung, die Isophonen. Die praktische Folge für alle, die mischen, ist einfach:

- **Mischst du zu laut**, wirkt der Bass üppig, und du hältst ihn knapp. Bei normaler Lautstärke klingt der Mix dünn.
- **Mischst du zu leise**, wirkt er mager, und du drehst ihn hoch. Bei normaler Lautstärke dröhnt der Mix.
- **Änderst du ständig die Lautstärke**, ist jeder Vergleich verzerrt: Es gewinnt immer die lautere Version.

Aus demselben Grund ist kein Vergleich zwischen zwei Versionen, zwei Plugins oder zwei Mastern ehrlich, wenn er nicht pegelgleich ist. Deshalb gibt es auf der Seite einen [A/B-Referenzplayer mit Lautheitsausgleich](/de/tools/ab-referenz-player).

<blockquote class="pull">Lauter klingt immer besser. Die richtige Lautstärke ist die, bei der du nicht mehr in diese Falle tappst.</blockquote>

## Wie laut, in der Praxis

Professionelle Standards beginnen mit einer Kalibrierung: Du schickst rosa Rauschen bei −20 dBFS RMS auf jeweils einen Lautsprecher und regelst die Lautstärke, bis ein Pegelmesser, C-bewertet mit langsamer Anzeige, am Abhörplatz einen bestimmten Wert zeigt.

| Umgebung | Rosa Rauschen bei −20 dBFS RMS, pro Lautsprecher |
|---|---|
| Kino, Dolby-Standard | 85 dB SPL |
| Heimkino, Dolby-Empfehlung | 79 dB SPL |
| K-System K-20 von Bob Katz | 83 dB SPL |
| Pop, laut Bob Katz | etwa 77 dB SPL |
| Projektstudio | niedriger: Für einen Beispielraum nennt Sound On Sound 76 dB SPL |

Warum kleine Räume niedrigere Pegel brauchen, ist einfach: Du sitzt näher an den Lautsprechern, und die Reflexionen kommen früher und lauter an. Eine Lautstärke, die in einer großen Regie angenehm ist, ermüdet in einem kleinen Zimmer.

Ein Detail steht nicht in der Tabelle: Heutige Musik ist viel lauter als rosa Rauschen bei −20 dBFS RMS. Ein moderner Master kann 10 dB darüber liegen. Deshalb lohnt es sich, neben der Kalibrierung den laufenden Song selbst zu messen: In meinem Raum arbeite ich fast immer mit der Musik zwischen 75 und 80 dB SPL am Abhörplatz, etwa der Pegel eines lebhaften Gesprächs.

## So legst du deine Lautstärke fest, Schritt für Schritt

<ol class="steps-list">
<li><div><h3>Besorg dir einen Pegelmesser oder eine Mess-App</h3><p>Ein günstiger Schallpegelmesser reicht dafür völlig. Alternativ gibt es die App NIOSH SLM für das iPhone, entwickelt vom US-Institut für Arbeitsschutz. Stell C-Bewertung und langsame Anzeige ein und halte das Mikrofon dort, wo dein Kopf beim Mischen ist, auf Ohrhöhe.</p></div></li>
<li><div><h3>Erzeuge rosa Rauschen bei −20 dBFS RMS</h3><p>Du kannst den <a href="/de/tools/tongenerator">Tongenerator dieser Seite</a> nutzen: Er erzeugt rosa Rauschen mit genauem Pegel, auf dem linken, dem rechten oder beiden Kanälen. Starte mit leise gedrehten Monitoren: Rosa Rauschen ist unangenehm.</p></div></li>
<li><div><h3>Kalibriere einen Lautsprecher nach dem anderen</h3><p>Schick das Rauschen nur auf den linken Lautsprecher und dreh lauter, bis du den gewählten Wert abliest, zum Beispiel 76 dB SPL in einem kleinen Raum. Wiederhole das rechts und prüfe, ob beide Werte übereinstimmen. Weichen sie um mehr als ein dB ab, prüf Aufstellung und Einstellungen der Lautsprecher.</p></div></li>
<li><div><h3>Markiere die Reglerposition</h3><p>Markiere den gefundenen Punkt mit etwas Klebeband oder einer Notiz am Controller. Ab heute ist das deine Null: Du kehrst jedes Mal dorthin zurück, wenn du anfängst, damit die Lautstärke nicht unbemerkt von Tag zu Tag wandert.</p></div></li>
<li><div><h3>Prüfe mit Musik</h3><p>Spiel eine gut gemasterte Referenz deines Genres und miss den Durchschnittspegel am Abhörplatz. Liegt er dauerhaft über 85 dB SPL, dreh leiser: Nach einer Stunde arbeitest du müde. Liegst du unter 70, riskierst du zu viel Bass.</p></div></li>
<li><div><h3>Arbeite am festen Pegel, prüfe leiser</h3><p>Mach den Großteil der Arbeit am markierten Pegel. Dreh zwischendurch 10–15 dB leiser: Leise hörst du sofort, ob die Stimme zu leise ist oder die Kick verschwindet. Dreh nur für ein paar Sekunden laut, um die Energie des Refrains zu prüfen, dann wieder zurück.</p></div></li>
</ol>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F6%2F60%2FDB_meter_%25283593475816%2529.jpg%2F1920px-DB_meter_%25283593475816%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F6%2F60%2FDB_meter_%25283593475816%2529.jpg%2F1920px-DB_meter_%25283593475816%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F6%2F60%2FDB_meter_%25283593475816%2529.jpg%2F1920px-DB_meter_%25283593475816%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1050" alt="Analoger Schallpegelmesser mit Zeiger und Bereichswahlschalter vor einem Monitor" loading="lazy" decoding="async"><figcaption>Schon ein günstiger Pegelmesser reicht, um die Arbeitslautstärke ein für alle Mal festzulegen. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:DB_meter_(3593475816).jpg" rel="noopener" target="_blank">Jean-Etienne Minh-Duy Poirrier</a>, <a href="https://creativecommons.org/licenses/by-sa/2.0/" rel="noopener" target="_blank">CC BY-SA 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## Müde Ohren: Pausen und Grenzwerte

Nach einer Stunde Dauerhören, selbst bei vernünftiger Lautstärke, verliert das Ohr Empfindlichkeit in den Höhen. Das typische Ergebnis ist ein Mix, der abends perfekt klingt und am nächsten Morgen hart und zu hell: Du hast ihn mit müden Ohren entzerrt.

NIOSH, das US-Institut für Arbeitssicherheit und Gesundheit, empfiehlt als Grenzwert 85 dBA für 8 Stunden, mit einer einfachen Regel: Alle 3 dB mehr halbieren die Zeit.

| Durchschnittspegel | Maximal empfohlene Zeit pro Tag |
|---|---|
| 85 dBA | 8 Stunden |
| 88 dBA | 4 Stunden |
| 91 dBA | 2 Stunden |
| 94 dBA | 1 Stunde |
| 100 dBA | 15 Minuten |

Meine Regeln: alle 45–60 Minuten ein paar Minuten Pause, keine wichtigen Entscheidungen zu EQ und Helligkeit am Ende des Tages und vor der Abgabe ein Nachhören mit frischen Ohren am nächsten Tag.

## Und auf Kopfhörern?

Auf Kopfhörern ist Messen schwierig, und die Gefahr ist, unbemerkt lauter zu drehen, weil das körperliche Gefühl der Lautsprecher fehlt. Stell die Lautstärke mit demselben Referenzsong so ein, dass er so laut klingt wie auf den Monitoren, und bleib dabei. Alles Weitere steht im Artikel über [Mischen mit Kopfhörern](/de/artikel/mischen-mit-kopfhoerern), und wenn der Raum das Problem ist, im Tutorial zur [Akustik im Homestudio](/de/artikel/akustik-im-homestudio).

## Die häufigsten Fehler

**Zum Entscheiden lauter drehen.** Lauter klingt alles besser, also ist jede Entscheidung beim Lauterdrehen verzerrt.

**In jeder Session eine andere Lautstärke.** Ohne festen Bezug startest du jeden Tag mit einem anderen Ohr, und der Mix wechselt die Richtung.

**Immer leise mischen.** Geringe Lautstärke ist eine wertvolle Kontrolle, keine Arbeitsweise: Der Bass wird am Ende zu viel.

**Die Ermüdung ignorieren.** Ein Mix, der um ein Uhr nachts nach sechs Stunden Hören fertig wird, gehört am nächsten Tag immer nochmal gehört.

## Häufige Fragen

**Welche Lautstärke ist zum Mischen richtig, in dB?** In einem kleinen Raum ist ein durchschnittlicher Musikpegel zwischen 75 und 80 dB SPL am Abhörplatz ein guter Startpunkt. Große Studios kalibrieren höher, bis zu 83–85 dB SPL pro Lautsprecher mit rosa Rauschen.

**Ist leise mischen besser?** Es ist nützlich, um die Balance zu prüfen, aber nicht für die ganze Arbeit: Leise hört das Ohr weniger Bass und verleitet zum Übertreiben.

**Mit welcher Lautstärke wird gemastert?** Mit demselben festen, kalibrierten Pegel, immer gleich: Im Mastering ist der pegelgleiche Vergleich mit Referenzen noch wichtiger.

**Braucht man wirklich einen Pegelmesser?** Um die Lautstärke einmal festzulegen, ja: Auch ein günstiger oder eine gute App reicht. Danach genügt die Markierung am Regler.

<div class="callout"><p><strong>Du bist nicht sicher, was du in deinem Raum hörst?</strong> Ich höre deinen Mix auf einem kalibrierten System und sage dir Punkt für Punkt, was du ändern solltest.</p><a class="cta" href="/de/mix-feedback">Mix-Feedback</a></div>

## Quellen

- [NIOSH, Understand Noise Exposure](https://www.cdc.gov/niosh/noise/prevent/understand.html)
- [NIOSH Science Blog, Grenzwerte für Lärmbelastung](https://blogs.cdc.gov/niosh-science-blog/2016/02/08/noise/)
- [Bob Katz, Monitorkalibrierung mit dem K-System](https://www.digido.com/ufaqs/monitor-calibration-with-k-system/)
- [Sound On Sound, Referenz-Abhörpegel im Projektstudio](https://www.soundonsound.com/techniques/establishing-project-studio-reference-monitoring-levels)
