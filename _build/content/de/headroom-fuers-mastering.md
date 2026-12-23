---
slug: headroom-fuers-mastering
group: headroom-per-il-mastering
title: "Headroom fürs Mastering: wie viel wirklich nötig ist und warum −6 dB ein Mythos ist"
seo_title: "Wie viel Headroom fürs Mastering? −6 dB im Test"
description: "Wie viel dB Headroom braucht das Mastering? Derselbe Mix von +6 bis −24 dBFS exportiert und verglichen: Ergebnisse, einfache Regel und was du schicken solltest."
dek: "„Lass 6 dB Headroom“ ist der meistwiederholte und am wenigsten erklärte Rat im Mastering. Wir haben denselben Mix mit sieben Pegeln und in drei Formaten exportiert, um zu sehen, was sich wirklich ändert."
date: 2026-12-23
category: mastering
order: 61
---

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>Bei WAV mit 32 Bit Float ist Headroom kein Thema: Eine Datei mit +6 dBFS und eine mit −24 dBFS sind, auf gleiche Lautstärke gebracht, identisch.</li>
<li>Bei 24 Bit ist jede Spitze zwischen −1 und −12 dBFS in Ordnung. Der einzige Fehler ohne Rückweg ist, über null zu gehen.</li>
<li>Entscheidend sind nicht die freien dB, sondern dass kein Limiter auf dem Master liegt und der Mix atmet.</li>
<li>In der Praxis: 32 Bit Float, wenn möglich, sonst 24 Bit mit Spitzen um −3 oder −6. Und keine Normalisierung.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F24%2FVU_meter_%2526_Peak_lamp%252C_TL_Audio_VTC%252C_Metway_Studios.jpg%2F1920px-VU_meter_%2526_Peak_lamp%252C_TL_Audio_VTC%252C_Metway_Studios.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F24%2FVU_meter_%2526_Peak_lamp%252C_TL_Audio_VTC%252C_Metway_Studios.jpg%2F1920px-VU_meter_%2526_Peak_lamp%252C_TL_Audio_VTC%252C_Metway_Studios.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F24%2FVU_meter_%2526_Peak_lamp%252C_TL_Audio_VTC%252C_Metway_Studios.jpg%2F1920px-VU_meter_%2526_Peak_lamp%252C_TL_Audio_VTC%252C_Metway_Studios.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1050" alt="Beleuchtetes VU-Meter von TL Audio mit leuchtender roter Peak-Anzeige" loading="lazy" decoding="async"><figcaption>Die PEAK-Leuchte eines analogen Pults: Dort verzerrt es wirklich, wenn man über die Grenze geht. In der DAW ist das anders. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:VU_meter_%26_Peak_lamp,_TL_Audio_VTC,_Metway_Studios.jpg" rel="noopener" target="_blank">Jeremy Keith</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

Headroom ist der Abstand zwischen der höchsten Spitze deines Mixes und der digitalen Null. Liegt die Spitze bei −6 dBFS, hast du 6 dB Headroom. So weit, so einfach. Das Problem ist die Regel, die darauf gebaut wurde: „Lass 6 dB, sonst kann der Engineer nicht arbeiten.“

Das stimmt nicht, und man kann es messen.

## Der Test: ein Mix, sieben Pegel, drei Formate

Für diesen Artikel wurde derselbe elektronische Track mit verschiedenen Pegeln und Formaten exportiert, auf dieselbe Lautstärke gebracht und vom Original abgezogen. Übrig bleibt der Unterschied: Je niedriger die Zahl, desto gleicher die Dateien. Unter −100 dB hört ihn niemand.

| Exportierte Datei | Spitze | Unterschied zum Original | Hörbar? |
|---|---|---|---|
| WAV 32 Bit Float | +6 dBFS | −152 dB | nein |
| WAV 32 Bit Float | −6 dBFS | −152 dB | nein |
| WAV 32 Bit Float | −24 dBFS | −152 dB | nein |
| WAV 24 Bit | 0 dBFS | −128 dB | nein |
| WAV 24 Bit | −6 dBFS | −121 dB | nein |
| WAV 24 Bit | −12 dBFS | −115 dB | nein |
| WAV 24 Bit | −24 dBFS | −103 dB | nein |
| WAV 24 Bit | 6 dB über null | −29,5 dB | ja, das ist Verzerrung |
| WAV 16 Bit | −6 dBFS | −79 dB | grenzwertig, in den Ausklängen |

Zwei Dinge fallen auf. Erstens: Bei 32 Bit Float ändert der Pegel nichts, nicht einmal über null. Zweitens: Bei 24 Bit kosten 6 dB weniger Pegel rund 6 dB Genauigkeit, aber man startet so weit unten, dass es egal ist. Zu vermeiden ist nur die Zeile mit der Datei über null: Diese abgeschnittenen Spitzen kommen nicht zurück.

<blockquote class="pull">Ein zu leiser Premaster ist in einer Sekunde lauter. Ein übersteuerter lässt sich nicht reparieren.</blockquote>

## Woher die −6-dB-Regel kommt

Sie hat drei Ursprünge, alle vernünftig und alle überholt:

- **16 Bit.** Bei geringerer Auflösung zählten Pegel mehr, man suchte einen Kompromiss zwischen Rauschen und Sicherheit.
- **Analogtechnik.** Pulte und Bandmaschinen verzerren nahe der Grenze allmählich, also arbeitete man mit Reserve.
- **Bequemlichkeit.** „Lass 6 dB“ ist schneller gesagt, als Formate zu erklären, und hält alle fern, die mit Limiter bei null exportieren.

Als Sicherheitsreserve taugt sie weiterhin. Als technische Vorgabe nicht: Hat dein Mix Spitzen bei −2 dBFS und ist sauber, musst du ihn nicht mir zuliebe leiser machen.

## Wann der Pegel wirklich zählt

**Beim Export mit 24 Bit.** Dort ist null eine Wand. Prüf, dass der Master nie rot wurde, und sieh dir die Datei im [LUFS-Meter](/de/tools/lufs-meter) an, das übersteuerte Samples anzeigt.

**Wenn Plugins Hardware nachbilden.** Ein modellierter Kompressor oder eine Bandmaschine reagiert auf den Eingangspegel. Kommt der Mix zu heiß an, sättigen sie früher, als du willst. Das ist der eigentliche Grund, warum [Gain Staging](/de/artikel/gain-staging-im-daw) wichtig bleibt.

**Wenn es durch analoge Geräte geht.** In meiner Kette verlässt das Signal den Rechner und läuft durch echte Maschinen: Den richtigen Pegel stelle ich vor dem Wandler selbst ein, egal wie laut deine Datei ist.

## Wenn der Master rot ist

Zieh nicht die einzelnen Fader herunter: Du würdest ändern, wie die Spuren in Busse und Kompressoren drücken, und damit den Mix. Setz ein Gain-Plugin ans Ende der Masterkette und nimm die nötigen dB weg, oder exportiere mit 32 Bit Float. Die Balance bleibt identisch.

Und wenn das Rot vom Limiter kommt, den du „nur zum Reinhören“ eingesetzt hast, schalte ihn vor dem Export aus. Schick mir die Version mit Limiter gern als Referenz mit: Sie zeigt mir, wohin du willst.

## Was du zum Mastering schickst

| Punkt | Was passt | Was du vermeidest |
|---|---|---|
| Format | WAV 32 Bit Float oder 24 Bit | MP3, WAV mit 16 Bit |
| Samplerate | die des Projekts | Umwandeln vor dem Versand |
| Spitzen | unter null, am besten zwischen −1 und −12 dBFS | übersteuerte 24-Bit-Dateien |
| Masterbus | leichte Kompression, wenn sie zum Klang gehört | Limiter, Clipper, Normalisierung |
| Ausklang | 2 Sekunden Stille am Ende | abgeschnittenes Ende |

Die übrigen Fehler, die mir am häufigsten begegnen, stehen in [Fehler im Premaster](/de/artikel/fehler-im-premaster).

## Häufige Fragen

**Wie viel dB Headroom soll ich fürs Mastering lassen?** Bei WAV mit 24 Bit Spitzen zwischen −1 und −12 dBFS, ohne Limiter. Bei 32 Bit Float macht der Pegel keinen Unterschied.

**Sind −6 dBFS und −6 LUFS dasselbe?** Nein. dBFS misst die Spitze, LUFS die durchschnittlich empfundene Lautheit. Ein Mix mit Spitzen bei −6 dBFS kann bei −18 LUFS liegen. Mehr dazu in [LUFS erklärt](/de/artikel/lufs-erklaert).

**Mein Mix geht in der DAW über null: Ist er ruiniert?** Beim Export mit 32 Bit Float nicht: Das Signal über null bleibt erhalten und kommt zurück, wenn du leiser machst. Bei 24 oder 16 Bit werden die Spitzen endgültig abgeschnitten.

**Soll ich vor dem Versand normalisieren?** Nein. Das ändert nur die Lautstärke und kann die Spitzen auf null heben, ohne dir etwas zu bringen.

<div class="callout"><p><strong>Der Mix ist fertig, aber du bist dir beim Pegel unsicher?</strong> Schick ihn, wie er ist: Ich prüfe Pegel, Format und Clipping, bevor ich mit dem Master beginne.</p><a class="cta" href="/de/mastering-engineer">Mastering</a></div>
