---
slug: pultec-trick-bass
group: trucco-pultec-basse-frequenze
title: "Der Pultec-Trick: Bässe auf derselben Frequenz anheben und absenken"
seo_title: "Der Pultec-Trick: so nutzt du ihn auf Kick, Bass und Mix"
description: "Was der Pultec Low-End-Trick ist, warum sich Boost und Absenkung auf derselben Frequenz nicht aufheben und wie du ihn auf Kick, Bass, 808 und Mixbus einstellst, mit Startwerten."
dek: "Das Handbuch rät davon ab. Engineers machen es seit über sechzig Jahren trotzdem: Boost und Absenkung auf derselben Frequenz, für Bässe, die gleichzeitig voller und straffer klingen."
date: 2026-12-12
category: mixing
tutorial: true
howto:
  time: PT15M
  tools: ["EQ im Stil des Pultec EQP-1A, Hardware oder Plugin", "DAW", "Spektrumanalyzer"]
order: 46
---

<div class="howto-meta"><span><b>Zeit</b>15 Minuten</span><span><b>Niveau</b>Fortgeschritten</span><span><b>Du brauchst</b>Einen EQ im Pultec-Stil, Hardware oder Plugin</span></div>

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>Beim Pultec EQP-1A sind Boost und Absenkung der Bässe zwei getrennte Regler auf derselben Frequenz, und die beiden Kurven haben unterschiedliche Formen: deshalb heben sie sich nicht auf.</li>
<li>Zusammen ergeben sie eine Anhebung unterhalb der gewählten Frequenz und eine Senke knapp darüber: mehr Gewicht und weniger Matsch in einem Schritt.</li>
<li>Startpunkt: 30 oder 60 Hz auf der Kick, 60 oder 100 Hz auf dem Bass, Boost bei etwa 4 und Absenkung ein bis zwei Stufen darunter.</li>
<li>Vergleiche immer bei gleicher Lautstärke und prüfe das Ergebnis in Mono und auf kleinen Lautsprechern.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fba%2FPultec_EQP1.jpg%2F1920px-Pultec_EQP1.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fba%2FPultec_EQP1.jpg%2F1920px-Pultec_EQP1.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fba%2FPultec_EQP1.jpg%2F1920px-Pultec_EQP1.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1050" alt="Eingeschalteter Röhren-Equalizer Pultec der EQP-1-Serie in einem Studio-Rack" loading="lazy" decoding="async"><figcaption>Ein Pultec der EQP-1-Serie: links die Bass-Sektion, mit Boost und Absenkung auf zwei getrennten Reglern. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Pultec_EQP1.jpg" rel="noopener" target="_blank">The Midnite Wolf</a>, <a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener" target="_blank">CC0</a>, via Wikimedia Commons</span></figcaption></figure>

Der Pultec EQP-1A ist ein passiver Equalizer mit einer Röhrenstufe, die den Pegelverlust der Schaltung ausgleicht. Pulse Techniques nannte ihn „Program Equalizer“, einen EQ für den letzten Schliff an einem ganzen Programm. In meinem Studio steckt ein echter Hardware-Pultec in der analogen Kette, und der Handgriff, den ich am häufigsten nutze, ist genau der, von dem das Handbuch abrät: die Bässe auf derselben Frequenz anheben und absenken.

Das nennt sich Pultec-Trick oder Pultec Low-End-Trick. Er funktioniert auf Kick, Bass, 808 und Mixbus und lässt sich auch mit Emulationen nachbauen. Es lohnt sich aber, zuerst zu verstehen, warum er funktioniert, sonst wird er zu einem Preset, das man blind draufpackt.

## So funktioniert die Bass-Sektion

Die Bass-Sektion des EQP-1A hat drei Bedienelemente: einen Wahlschalter für die Frequenz zwischen 20, 30, 60 und 100 Hz, einen Boost-Regler und einen Regler für die Absenkung. Anders als bei fast allen modernen EQs sind Anheben und Absenken nicht zwei Richtungen desselben Reglers, sondern zwei verschiedene Schaltungen, die sich die Frequenz teilen.

| Regler | Funktion | Bereich |
|---|---|---|
| Frequenz (CPS) | legt fest, wo Boost und Absenkung arbeiten | 20, 30, 60, 100 Hz |
| Boost | anhebendes Kuhschwanzfilter mit leichter Resonanz | bis etwa 13,5 dB |
| Atten | absenkendes Kuhschwanzfilter mit anderer Flankensteilheit | bis etwa 17,5 dB |

Die Zahlen von 0 bis 10 auf den Reglern sind keine Dezibel. Deshalb stellst du den Trick nach Gehör ein, nicht nach der Skala.

## Warum sich Boost und Absenkung nicht aufheben

Die beiden Kurven haben unterschiedliche Formen und Steilheiten. Der Boost steigt sanfter an, mit einer kleinen Resonanz in der Nähe der gewählten Frequenz; die Absenkung setzt anders ein und fällt anders ab. Zusammen ergibt das keine gerade Linie, sondern eine Anhebung der tiefsten Frequenzen und eine Senke knapp oberhalb der gewählten Frequenz.

Universal Audio, Hersteller der offiziellen Emulationen, beschreibt das als resonante Senke, die den Bass strafft, während sie ihn anhebt. In der Praxis bekommt die Kick mehr Gewicht und Ausklang, während der Bereich direkt darüber, wo Dröhnen und Matsch entstehen, aufgeräumt wird. Genau diese Kombination will man im Bass fast immer, und deshalb hat der Trick jede Plugin-Generation überlebt.

<blockquote class="pull">Mehr Gewicht unten, weniger Matsch darüber, mit zwei Reglern. Der Rest ist Dosierung.</blockquote>

## So stellst du ihn ein, Schritt für Schritt

<ol class="steps-list">
<li><div><h3>Wähle die Frequenz passend zur Quelle</h3><p>Auf der Kick startest du bei 60 Hz, bei einer elektronischen Kick mit viel Sub bei 30 Hz. Auf E-Bass und 808 probierst du 60 oder 100 Hz. Auf dem Mixbus bleibst du bei 30 Hz, oder bei 20 Hz, wenn du unten nur etwas Luft willst.</p></div></li>
<li><div><h3>Dreh den Boost auf, bis du das Gewicht spürst</h3><p>Lass die Absenkung auf null und bring den Boost auf etwa 4. Hör dir den ganzen Song an, nicht die Spur im Solo: Du suchst den Punkt, an dem Kick oder Bass voll werden, ohne zu dröhnen.</p></div></li>
<li><div><h3>Füge die Absenkung unterhalb des Boosts hinzu</h3><p>Jetzt drehst du die Absenkung auf ein bis zwei Punkte unter den Boost. Das Dröhnen wird enger, der Ton definierter. Liegt die Absenkung über dem Boost, klingt es hohl: Geh zurück.</p></div></li>
<li><div><h3>Gleiche das Ergebnis mit dem restlichen Bassbereich ab</h3><p>Der Trick verändert das Verhältnis von Kick und Bass. Wenn sich die beiden danach verdecken, verschiebst du die Frequenz von einem der beiden: zum Beispiel Kick auf 60 Hz und Bass auf 100 Hz, damit jeder seinen Bereich hat.</p></div></li>
<li><div><h3>Vergleiche bei gleicher Lautstärke</h3><p>Der Boost fügt Pegel hinzu, und die Original-Hardware bringt schon allein im Signalweg etwa 1,1 dB mehr, ein Verhalten, das auch die Emulationen nachbilden. Senke den Ausgang, bis die empfundene Lautstärke dem Bypass entspricht, und urteile erst dann.</p></div></li>
<li><div><h3>Prüfe in Mono und auf kleinen Lautsprechern</h3><p>Hör in Mono, über Kopfhörer und auf dem Handy. Auf kleinen Lautsprechern verschwindet der Sub: Übrig bleiben müssen die Obertöne von Kick und Bass. Hat der Trick nur Sub hinzugefügt, den man nicht hört, nimm den Boost zurück oder geh mit der Frequenz höher.</p></div></li>
</ol>

## Quelle für Quelle

Das sind Startwerte für eine EQP-1A-Emulation, die du nach Gehör anpasst:

| Quelle | Frequenz | Boost | Atten | Was du suchst |
|---|---|---|---|---|
| Akustische Kick | 60 Hz | 4 – 5 | 2 – 3 | Gewicht und Ausklang, weniger „Pappe“ |
| Elektronische Kick | 30 Hz | 3 – 4 | 2 | runderer Sub, Attack bleibt |
| 808 | 60 Hz | 3 | 1 – 2 | Körper, ohne die Kick zu verdecken |
| E-Bass | 100 Hz | 3 – 4 | 2 – 3 | klare Töne, weniger Dröhnen |
| Mixbus | 30 Hz | 1 – 2 | 1 | etwas Fundament, mehr nicht |

Für 808s gilt eine Regel mehr: [Stimm Kick und 808 zuerst auf die Tonart des Songs](/de/artikel/kick-und-808-stimmen). Eine 808, die nicht zur Kick passt, rettet kein EQ.

## Vor oder nach dem Kompressor?

Das hängt davon ab, was du willst. Vor dem Kompressor lässt der Bass-Boost die Kompression stärker reagieren, und der Sound pumpt mehr: Auf Drums kann das ein gewollter Effekt sein. Nach dem Kompressor formt der Trick einen bereits kontrollierten Sound und ist berechenbarer. Meistens setze ich ihn danach und nutze ihn als Klangfarbe, nicht als Korrektur-EQ.

## Der Pultec im Mastering

Im Mastering arbeite ich am Hardware-Pultec mit sehr kleinen Dosen: ein halber Punkt Boost bei 20 oder 30 Hz und ein Hauch Absenkung verändern schon das Fundament eines Tracks. Im Hochtonbereich ist der Boost bei 16 kHz mit breiter Bandbreite berühmt dafür, Luft ohne Härte zu bringen. Den Rest der Kette, von der Kompression bis zum Limiter, erkläre ich im Artikel über die [Mastering-Kette](/de/artikel/mastering-chain-reihenfolge) und in dem über [analoges Mastering](/de/artikel/analoges-mastering).

## Geht das mit jedem EQ?

Das Prinzip ja: Ein anhebendes Kuhschwanzfilter im Bass und ein glockenförmiger Cut darüber, etwa bei 150 bis 300 Hz, bilden dieselbe Form nach. Was ein beliebiger digitaler EQ nicht liefert, ist das Verhalten der Originalkurven und die leichte Sättigung von Übertragern und Röhren, die den Bass dichter macht. Deshalb ziehe ich auch im Mix eine gute Emulation einer Kopie der Kurve vor. Für die Grundlagen fang mit dem [subtraktiven EQ](/de/artikel/subtraktiver-eq) und der [Frequenztabelle der Instrumente](/de/artikel/frequenzen-der-instrumente-eq) an.

## Die häufigsten Fehler

**Zu viel Boost.** Sub, den du im Kopfhörer nicht hörst, frisst Headroom und lässt im Mastering den Limiter arbeiten. Wenn der Master auf der Kick pumpt, beginnt das Problem oft hier.

**Ihn überall einsetzen.** Kick, Bass, 808 und Mixbus, alle gleich behandelt, drücken am Ende auf dieselbe Stelle. Wähle eine Quelle, die den Bassbereich anführt.

**Urteilen ohne Pegelausgleich.** Lauter klingt immer besser. Ohne Vergleich bei gleicher Lautstärke gewinnt der Trick auch dann, wenn er den Mix verschlechtert.

**Mono und kleine Lautsprecher nicht prüfen.** Der Bassbereich entscheidet, ob ein Song im Auto und auf dem Handy funktioniert: mehr dazu in [warum ein Song im Auto anders klingt](/de/artikel/warum-ein-song-im-auto-anders-klingt).

## Häufige Fragen

**Funktioniert der Pultec-Trick auch bei 808s?** Ja, mit kleineren Dosen: Eine 808 hat unter 60 Hz bereits sehr viel Energie. Arbeite bei 60 Hz und achte darauf, dass die Kick klar bleibt.

**Was ist der Unterschied zwischen EQP-1A und MEQ-5?** Der EQP-1A bearbeitet Bässe und Höhen, der MEQ-5 die Mitten. Oft werden beide zusammen eingesetzt, aber der Bass-Trick gehört zum EQP-1A.

**Brauchst du die Hardware für den Pultec-Sound?** Nein. Moderne Emulationen bilden Kurven und Verhalten gut nach. Die Hardware bringt ihren Röhrencharakter mit, der im Mastering bei Dichte und Tiefe den Unterschied macht.

**Warum rät das Handbuch davon ab, Boost und Absenkung gleichzeitig zu nutzen?** Weil der Pultec mit zwei Reglern für getrennte Aufgaben entworfen wurde. Der Trick entstand später, aus den Ohren der Engineers.

<div class="callout"><p><strong>Volle, saubere Bässe, die auch auf dem Handy durchkommen?</strong> Mix und Master mit einer echten analogen Kette, Pultec inklusive.</p><a class="cta" href="/de/mixing-engineer">Mix und Master</a></div>

## Quellen

- [Universal Audio, Handbuch des Pultec EQP-1A](https://help.uaudio.com/hc/en-us/articles/7183176266260)
- [Sweetwater, Pultec-Shootout: Kurven von Boost und Absenkung](https://www.sweetwater.com/insync/pultec-shootout-with-sound-samples/)
- [Vintage King, die Geschichte von Pultec EQP-1 und EQP-1A](https://vintageking.com/blog/2017/11/pultec-eqp-1-equalizer-history/)
