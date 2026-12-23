---
slug: vocal-chain-reihenfolge-plugins
group: catena-vocale-ordine-plugin
title: "Vocal Chain: in welcher Reihenfolge die Plugins auf den Gesang gehören (und warum)"
seo_title: "Vocal Chain: die richtige Reihenfolge der Plugins auf Vocals"
description: "Die Vocal Chain Glied für Glied: Bereinigung, Tuning, EQ, Kompression, De-Esser, Sättigung, Hall und Delay. Die Plugin-Reihenfolge auf dem Gesang, die ich im Studio nutze, mit Startwerten."
dek: "Dieselben Plugins in anderer Reihenfolge ergeben eine andere Stimme. Hier ist die Kette, die ich auf der Leadstimme nutze, Glied für Glied, und wann es sinnvoll ist, sie zu ändern."
date: 2026-12-14
category: tutorial
tutorial: true
howto:
  time: PT40M
  tools: ["DAW", "Melodyne oder Auto-Tune", "EQ", "Kompressoren", "De-Esser", "Sättiger", "Hall und Delay auf Sends"]
order: 49
---

<div class="howto-meta"><span><b>Zeit</b>40 Minuten pro Stimme</span><span><b>Niveau</b>Fortgeschritten</span><span><b>Du brauchst</b>Deine DAW, einen EQ, zwei Kompressoren, einen De-Esser, Hall und Delay</span></div>

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>Die Reihenfolge, die ich auf der Leadstimme nutze: Bereinigung, Tuning, subtraktiver EQ, Kompression, De-Esser, Klang-EQ, Sättigung, dann Hall und Delay auf Sends.</li>
<li>Erst wegnehmen, dann kontrollieren, zuletzt färben: Ein Kompressor, der nutzlose Frequenzen bekommt, arbeitet schlecht, und ein Boost vor der Kompression wird plattgedrückt.</li>
<li>Der De-Esser kommt nach der Kompression, weil die Kompression die Zischlaute anhebt.</li>
<li>Das ist kein Dogma: Die Reihenfolge ändert sich aus konkreten Gründen, und der letzte Schritt ist immer die Lautstärke-Automation.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa6%2FNeumann_U87_Condenser_Microphone_-_Studio_A%252C_In_Your_Ear_Studios.jpg%2F1920px-Neumann_U87_Condenser_Microphone_-_Studio_A%252C_In_Your_Ear_Studios.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa6%2FNeumann_U87_Condenser_Microphone_-_Studio_A%252C_In_Your_Ear_Studios.jpg%2F1920px-Neumann_U87_Condenser_Microphone_-_Studio_A%252C_In_Your_Ear_Studios.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa6%2FNeumann_U87_Condenser_Microphone_-_Studio_A%252C_In_Your_Ear_Studios.jpg%2F1920px-Neumann_U87_Condenser_Microphone_-_Studio_A%252C_In_Your_Ear_Studios.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="933" alt="Kondensatormikrofon Neumann U 87 in einer Spinne in einem Aufnahmeraum" loading="lazy" decoding="async"><figcaption>Ein Neumann U 87 im Aufnahmeraum: Die Vocal Chain beginnt hier, aber erst im Mix entscheidet sich, wie die Stimme ankommt. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Neumann_U87_Condenser_Microphone_-_Studio_A,_In_Your_Ear_Studios.jpg" rel="noopener" target="_blank">Will Fisher</a>, <a href="https://creativecommons.org/licenses/by-sa/2.0/" rel="noopener" target="_blank">CC BY-SA 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

Mit „Vocal Chain“ meine ich die Folge von Prozessoren, die eine Stimme vom DAW-Kanal bis in den Mix durchläuft. Auf meinem [Instagram](https://www.instagram.com/angelopillon.studio/) zerlege ich im Format „Vocal chain of…“ die Vocal Chains bekannter Platten; hier erkläre ich die Logik dahinter, die ich jeden Tag auf den Stimmen meiner Kunden anwende.

Das Prinzip ist einfach: **erst wegnehmen, dann kontrollieren, zuletzt färben**. Jedes Glied bekommt die Arbeit des vorherigen. Stimmt die Reihenfolge nicht, arbeitet jedes Plugin gegen das nächste, und die Stimme wird hart, klein oder künstlich.

## Die Kette in einer Tabelle

| # | Glied | Was es tut | Warum an dieser Stelle |
|---|---|---|---|
| 1 | Bereinigung | Pegel pro Phrase, Klicks, Geräusche, Atmer | jeder folgende Prozessor arbeitet mit einem sauberen Signal |
| 2 | Tuning und Timing | Melodyne, Auto-Tune, Ausrichten | die Korrektur liest eine unkomprimierte Stimme besser |
| 3 | Subtraktiver EQ | Hochpass, Resonanzen, „Pappkarton“ | der Kompressor soll nicht auf nutzlose Frequenzen reagieren |
| 4 | Kompression | gleichmäßiger Pegel, Stimme vorne | arbeitet auf einer sauberen, gestimmten Stimme |
| 5 | De-Esser | Zischlaute unter Kontrolle | die Kompression hat die S-Laute gerade angehoben |
| 6 | Klang-EQ | Präsenz, Luft, Wärme | die Boosts werden nicht vom Kompressor plattgedrückt |
| 7 | Sättigung | Dichte und Obertöne | hilft der Stimme, auch auf dem Handy durchzukommen |
| 8 | Raum auf Sends | gefilterter Hall und Delay | Raum lässt sich dosieren, ohne die trockene Stimme anzufassen |

## Die Kette, Schritt für Schritt

<ol class="steps-list">
<li><div><h3>Zuerst bereinigen</h3><p>Gleiche mit Clip Gain zu laute oder zu leise Phrasen aus, entferne Klicks, Pops und Mundgeräusche und senke zu laute Atmer ab, ohne sie zu löschen: Eine Stimme ohne Atmer klingt künstlich. Hat die Aufnahme Hintergrundrauschen, entferne es hier, nicht am Ende. Ist die Stimme noch nicht aufgenommen, fang mit <a href="/de/artikel/gesang-zuhause-aufnehmen">Gesang zu Hause gut aufnehmen</a> an.</p></div></li>
<li><div><h3>Stimmen und ausrichten</h3><p>Melodyne oder Auto-Tune kommen vor die Dynamik: Ein unkomprimiertes Signal hat eine besser lesbare Tonhöhe, und die Korrektur klingt natürlicher. In Rap und Trap gehört Auto-Tune zum Sound und ist oft schon bei der Aufnahme zu hören: Es bleibt trotzdem das erste Glied. Hier steht, wie du <a href="/de/artikel/gesang-stimmen-mit-melodyne">Gesang mit Melodyne stimmst</a>, ohne dass er roboterhaft klingt.</p></div></li>
<li><div><h3>Mit dem subtraktiven EQ wegnehmen</h3><p>Ein Hochpass zwischen 70 und 120 Hz, je nach Stimme, entfernt Dröhnen und Griffgeräusche. Ein Cut zwischen 200 und 500 Hz nimmt den Pappkarton-Klang weg, ein schmaler auf einer störenden Resonanz die Härte. Kleine Eingriffe: Musst du viel wegschneiden, liegt das Problem in der Aufnahme.</p></div></li>
<li><div><h3>In zwei Stufen komprimieren</h3><p>Auf der Leadstimme nutze ich einen LA-2A seriell, 3–5 dB auf den lauten Phrasen, für Rundheit und Kontrolle, und einen 1176 parallel für Dichte und Präsenz. Zwei serielle Kompressoren, die jeweils wenig tun, funktionieren ebenfalls. Die Unterschiede erkläre ich in <a href="/de/artikel/la-2a-vs-1176-gesang">LA-2A oder 1176 auf dem Gesang</a>.</p></div></li>
<li><div><h3>Die Zischlaute kontrollieren</h3><p>Nach der Kompression sind die S-Laute lauter als vorher. Ein De-Esser zwischen 5 und 9 kHz, je nach Stimme, mit 2–4 dB Reduktion nur auf den Zischlauten. Hör im Kontext: Eine zu stark de-esste Stimme klingt zahnlos. Alle Details im Tutorial zum <a href="/de/artikel/de-esser-zischlaute">De-Esser</a>.</p></div></li>
<li><div><h3>Mit dem EQ färben</h3><p>Jetzt wird hinzugefügt: Präsenz zwischen 2 und 5 kHz, Luft mit einem sanften Kuhschwanz über 10 kHz, Wärme zwischen 150 und 250 Hz, wenn Körper fehlt. Ein EQ im Pultec-Stil ist hier ideal, weil seine Boosts breit und musikalisch sind. Eingriffe von 1 bis 3 dB.</p></div></li>
<li><div><h3>Mit Sättigung Dichte hinzufügen</h3><p>Band, Röhre oder Übertrager, sparsam dosiert, fügen Obertöne hinzu, durch die die Stimme auch auf Handylautsprechern hörbar bleibt, wo die tiefen Frequenzen verschwinden. Hörst du es als Verzerrung, ist es zu viel. Mehr dazu im Artikel über <a href="/de/artikel/saettigung-im-mix-und-master">Sättigung</a>.</p></div></li>
<li><div><h3>Raum auf Sends schaffen, dann automatisieren</h3><p>Hall und Delay immer auf Send-Bussen, 100 % wet, mit einem Hochpass um 200-300 Hz und einem Tiefpass um 6-8 kHz auf den Returns: Man hört den Raum, aber er verschmiert die Stimme nicht. Zum Schluss die Lautstärke-Automation, Wort für Wort, wo nötig: Kein Kompressor hört auf den Text. Für den Raum gibt es das Tutorial zu <a href="/de/artikel/hall-und-delay-im-mix">Hall und Delay im Mix</a>.</p></div></li>
</ol>

<blockquote class="pull">Erst wegnehmen, dann kontrollieren, zuletzt färben. Jedes Glied soll dem nächsten die Arbeit leichter machen.</blockquote>

## Wann du die Reihenfolge änderst

Die Reihenfolge oben ist ein Startpunkt, kein Gesetz. Es gibt gute Gründe, sie zu ändern:

**De-Esser vor dem Kompressor.** Sind die Zischlaute schon in der Aufnahme extrem, reagiert der Kompressor auf die S-Laute und drückt das nächste Wort. Ein erster, leichter De-Esser am Anfang der Kette plus der zweite nach der Kompression löst das.

**Sättigung vor dem Kompressor.** In Rock und Rap will ich manchmal eine schmutzigere, kompaktere Stimme: Ich sättige zuerst und lasse den Kompressor die hinzugefügten Obertöne zusammenhalten.

**Ein Boost vor der Kompression.** Ist eine Stimme sehr dunkel, lässt ein kleiner Präsenz-Boost vor dem Kompressor ihn stärker auf die hellen Worte reagieren. Das mache ich selten und immer mit minimalen Eingriffen.

**Auto-Tune als Effekt.** Wenn der gestufte, gestimmte Sound ein gewollter Effekt ist, bleibt das Tuning das erste Glied, muss aber vor allem anderen eingestellt werden, weil es Klangfarbe und Dynamik verändert.

## Was sich von Genre zu Genre ändert

| Genre | Was sich in der Kette ändert |
|---|---|
| Pop und R&amp;B | weiche, gleichmäßige Kompression, viel Luft, sorgfältig automatisierte Hallräume und Delays |
| Rap und Trap | Auto-Tune vorne, kräftigere Kompression, fast immer parallel, trockene und nahe Stimme |
| Rock | mehr Sättigung, härter gefahrener 1176, weniger Luft und mehr Mitten |
| EDM-Topline | starke Kompression und Präsenz, lange Räume auf Sends, Sidechain auf den Returns |

Für Rap steht die komplette Kette im Artikel über [Rap- und Trap-Vocals mit Auto-Tune](/de/artikel/rap-trap-vocals-autotune), für Pop und R&amp;B in dem über [Vocals mischen in Pop und R&amp;B](/de/artikel/vocals-mischen-pop-rnb). Und wenn die Leadstimme steht, sind die [Backing Vocals, Harmonien und Ad-libs](/de/artikel/backing-vocals-mischen) dran.

## Die häufigsten Fehler

**Zu viele Plugins.** Eine Kette aus fünfzehn Gliedern ist nicht professioneller als eine aus sechs. Jedes Plugin braucht einen Grund, dort zu sein.

**Boost vor der Kompression.** Der Kompressor drückt genau die Frequenz platt, die du angehoben hast, und die Stimme wird hart.

**Hall als Insert.** Mit dem Hall direkt auf der Spur kannst du ihn weder filtern noch automatisieren noch mit den Backings teilen. Nutze immer Sends.

**Im Solo und bei anderer Lautstärke urteilen.** Jedes Glied wird im Mix und pegelgleich zum Bypass beurteilt. Lauter klingt immer besser.

Für das letzte Glied, den Raum, gibt es Werte nach Genre in [Hall auf Gesang](/de/artikel/hall-auf-gesang-einstellungen).

## Häufige Fragen

**In welcher Reihenfolge kommen EQ und Kompressor auf den Gesang?** Subtraktiver EQ vor dem Kompressor, Klang-EQ danach. So reagiert der Kompressor nicht auf nutzlose Frequenzen, und die Boosts werden nicht plattgedrückt.

**Kommt der De-Esser vor oder nach den Kompressor?** Meist danach, weil die Kompression die Zischlaute anhebt. Bei sehr starken Zischlauten in der Aufnahme kommt zusätzlich ein leichter De-Esser davor.

**Wo gehört Auto-Tune in die Kette?** An den Anfang, vor EQ und Kompression: Die Tonhöhenkorrektur funktioniert besser auf einem sauberen, unkomprimierten Signal.

**Wie viele Plugins braucht eine Stimme?** Oft reichen sechs oder sieben gut gewählte Glieder. Wichtig ist, dass jedes eine konkrete Aufgabe hat und du sagen kannst, welche.

<div class="callout"><p><strong>Du willst eine Stimme, die vorne steht, klar und voll, auf jedem System?</strong> Mix mit hybrider Vocal Chain, LA-2A und 1176 als Hardware, Tuning inklusive.</p><a class="cta" href="/de/mixing-engineer">Mix und Master</a></div>
