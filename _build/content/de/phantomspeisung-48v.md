---
slug: phantomspeisung-48v
group: phantom-power-48v
title: "Phantomspeisung 48 V: wofür sie da ist und welche Mikrofone sie gefährdet"
seo_title: "Phantomspeisung 48 V: wofür und wann ausschalten"
description: "Was 48 V Phantomspeisung ist, welche Mikrofone sie brauchen, ob sie dynamischen und Bändchenmikrofonen schadet und wie du sie richtig schaltest."
dek: "Der gefürchtetste Knopf am Interface ist viel harmloser, als man sagt. Mit einer Ausnahme und einer guten Gewohnheit."
date: 2026-12-27
category: mixing
order: 26
---

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>Die Phantomspeisung versorgt das Mikrofon über dasselbe XLR-Kabel, das den Ton überträgt.</li>
<li>Kondensatormikrofone, aktive DI-Boxen und Inline-Booster brauchen sie. Dynamische nicht.</li>
<li>Ein richtig angeschlossenes dynamisches Mikrofon nimmt keinen Schaden. Bei passiven Bändchen schaltest du sie ab.</li>
</ul></div>

Phantom heißt sie, weil sie unbemerkt auf dem Signalkabel mitläuft. Dieselbe Spannung liegt an Pin 2 und 3 des XLR und fließt über die Abschirmung zurück. Ein dynamisches Mikrofon hat an beiden Enden seiner Spule die gleiche Spannung, also fließt kein Strom, und nichts passiert.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Ff%2Ffc%2F48V_Phantom_power_supply_%252822333439800%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Ff%2Ffc%2F48V_Phantom_power_supply_%252822333439800%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Ff%2Ffc%2F48V_Phantom_power_supply_%252822333439800%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="933" alt="Platine einer 48-Volt-Phantomspeisung mit Kondensatoren, Widerständen und Kühlkörper" loading="lazy" decoding="async"><figcaption>Eine Phantomspeisung ohne Gehäuse: wenige Bauteile, die 48 Volt zum Mikrofon bringen. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:48V_Phantom_power_supply_(22333439800).jpg" rel="noopener" target="_blank">Dilshan Jayakody</a>, <a href="https://creativecommons.org/licenses/by-sa/2.0/" rel="noopener" target="_blank">CC BY-SA 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## Wer sie will und wer nicht

| Gerät | Braucht 48 V? | Wenn sie an bleibt |
|---|---|---|
| Studio-Kondensator | ja | funktioniert |
| Röhrenmikrofon | nein, hat ein eigenes Netzteil | meist harmlos, besser aus |
| Dynamisch (SM57, SM58, SM7B) | nein | kein Problem mit symmetrischem Kabel |
| Passives Bändchen | nein | Risiko bei defekten Kabeln oder Umstecken unter Spannung |
| Aktives Bändchen | ja | funktioniert |
| Aktive DI-Box | oft ja | funktioniert |
| Inline-Booster | ja | die meisten nutzen sie und geben sie nicht ans Mikrofon weiter |

## Die Ausnahme: Bändchen

Das Bändchen eines passiven Mikrofons ist dünn wie Folie. Mit einem intakten Kabel berührt die Phantomspeisung es nicht. Hat das Kabel aber einen Kurzschluss oder steckst du an einer Klinken-Patchbay um, während 48 V anliegen, berührt ein Pol kurz vor dem anderen, und der Impuls kann es verbiegen. Deshalb schaltet man ab.

## Die richtige Reihenfolge

1. Gain und Lautsprecher herunterdrehen.
2. Mikrofon anschließen.
3. 48 V einschalten und ein paar Sekunden warten.
4. Gain aufdrehen.

Beim Abziehen umgekehrt, und warte nach dem Ausschalten etwa zehn Sekunden, damit sich die Kondensatoren entladen. Der Knall bei einem Fehler zerstört das Mikrofon fast nie, kann aber Lautsprechern und Ohren schaden.

## Wenn das Kondensatormikrofon stumm bleibt

- Sind 48 V am richtigen Kanal an? Bei vielen Interfaces gelten sie für zwei Eingänge zusammen.
- Ist das Kabel wirklich XLR auf XLR? Ein Adapter von XLR auf Klinke überträgt sie meist nicht.
- Bekommt das Interface genug Strom? Manche liefern am passiven USB-Hub zu wenig.
- Braucht das Mikrofon viel Strom? Der Standard erlaubt bis 10 mA, einige mobile Interfaces schaffen weniger.

Weißt du noch nicht, welches Mikrofon du kaufen sollst, fang hier an: [dynamisch oder Kondensator](/de/artikel/dynamisches-oder-kondensatormikrofon).

<blockquote class="pull">Erst das Kabel, dann der Strom, dann der Gain. Beim Abbauen umgekehrt.</blockquote>

## Häufige Fragen

**Schadet die Phantomspeisung einem Shure SM58?** Nein. Es ist symmetrisch und dynamisch, die Speisung fließt nicht hindurch. Shure selbst schreibt, dass sie in der großen Mehrheit der Fälle keinen Schaden anrichtet.

**Kann ich 48 V immer anlassen?** Bei Kondensatormikrofonen ja. Schalte ab, wenn du Kabel steckst oder ziehst und wenn du passive Bändchen nutzt.

**Verändert die Phantomspeisung den Klang?** Nicht, wenn sie stabil ist. Bei zu niedriger Spannung verzerrt das Mikrofon früher oder rauscht.

## Quellen

- [Shure, was ist Phantomspeisung](https://www.shure.com/en-US/performance-production/louder/what-is-phantom-power-why-do-i-need-it)
- [DPA Microphones, Grundlagen der Phantomspeisung](https://dpamicrophones.com/mic-university/know-the-basics-about-phantom-power)
- [Sound On Sound, SM57 und SM58 mit Phantomspeisung](https://www.soundonsound.com/sound-advice/q-are-sm57s-and-sm58s-sensitive-phantom-power)

<div class="callout"><p><strong>Aufnahme fertig, nur der Mix fehlt?</strong> Schick mir die Spuren, wie sie sind. Ich prüfe sie und sage dir sofort, ob etwas neu gemacht werden muss.</p><a class="cta" href="/de/mixing-engineer">Mix und Master</a></div>
