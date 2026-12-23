---
slug: audio-interface-latenz-puffergroesse
group: latenza-scheda-audio-buffer
title: "Latenz beim Audio-Interface: Puffer-Tabelle in ms, was man hört und wie du sie senkst"
seo_title: "Audio-Interface-Latenz: Puffer-Tabelle in ms"
description: "Wie viele Millisekunden sind 64, 128 oder 512 Samples Puffer? Tabelle für 44,1, 48 und 96 kHz, ab wann Latenz beim Spielen stört und wie du sie senkst."
dek: "Du singst und hörst dich zu spät, oder die DAW knackt. Es ist derselbe Regler, nur auf der falschen Seite. Hier sind die Zahlen und was du beim Aufnehmen und beim Mischen einstellst."
date: 2026-12-23
category: tutorial
tutorial: true
howto:
  time: PT15M
  tools: ["Audio-Interface mit eigenem Treiber", "DAW", "Kabel für den Loopback-Test"]
order: 69
---

<div class="howto-meta"><span><b>Zeit</b>15 Minuten</span><span><b>Niveau</b>Einsteiger</span><span><b>Du brauchst</b>Dein Audio-Interface, deine DAW, ein aktueller Treiber</span></div>

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>Latenz eines Puffers = Samples ÷ Samplerate. 128 Samples bei 48 kHz sind 2,7 ms, hin und zurück also mindestens 5,3.</li>
<li>Zum Aufnehmen 64 oder 128 Samples. Zum Mischen 512 oder 1024: Dort brauchst du keine niedrige Latenz.</li>
<li>Am empfindlichsten sind Sänger mit Kopfhörer. Hörst du eine Verzögerung, schalte das Direct Monitoring des Interfaces ein.</li>
<li>Knackser und Aussetzer bedeuten: Der Puffer ist zu klein für das, was die CPU gerade leistet.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F58%2FFocusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_%2528by_Matt_Vanacoro%2529.jpg%2F1920px-Focusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_%2528by_Matt_Vanacoro%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F58%2FFocusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_%2528by_Matt_Vanacoro%2529.jpg%2F1920px-Focusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_%2528by_Matt_Vanacoro%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F58%2FFocusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_%2528by_Matt_Vanacoro%2529.jpg%2F1920px-Focusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_%2528by_Matt_Vanacoro%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="933" alt="USB-Audio-Interface Focusrite Forte neben einer Tastatur" loading="lazy" decoding="async"><figcaption>Alles, was du beim Aufnehmen im Kopfhörer hörst, läuft zweimal hier durch: einmal hinein, einmal hinaus. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Focusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_(by_Matt_Vanacoro).jpg" rel="noopener" target="_blank">Matt Vanacoro</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

Latenz ist die Zeit zwischen dem gesungenen oder gespielten Ton und dem Moment, in dem du ihn im Kopfhörer hörst. Der Rechner arbeitet nicht Sample für Sample: Er sammelt sie in Gruppen, dem Puffer, verarbeitet sie und gibt sie wieder aus. Je größer die Gruppe, desto entspannter der Rechner und desto länger wartest du.

## Die Tabelle: So viele Millisekunden hat dein Puffer

<!--grid-->

| Puffer | 44,1 kHz | 48 kHz | 96 kHz | Hin und zurück bei 48 kHz | Wie im Abstand von |
|---|---|---|---|---|---|
| **32** | 0,7 ms | 0,7 ms | 0,3 ms | 1,3 ms | 0,5 m |
| **64** | 1,5 ms | 1,3 ms | 0,7 ms | 2,7 ms | 0,9 m |
| **128** | 2,9 ms | 2,7 ms | 1,3 ms | 5,3 ms | 1,8 m |
| **256** | 5,8 ms | 5,3 ms | 2,7 ms | 10,7 ms | 3,7 m |
| **512** | 11,6 ms | 10,7 ms | 5,3 ms | 21,3 ms | 7,3 m |
| **1024** | 23,2 ms | 21,3 ms | 10,7 ms | 42,7 ms | 14,6 m |
| **2048** | 46,4 ms | 42,7 ms | 21,3 ms | 85,3 ms | 29,3 m |

Die ersten drei Spalten zeigen die Verzögerung eines einzelnen Puffers. In der Praxis durchläufst du mindestens zwei, einen am Eingang und einen am Ausgang: Das ist die Spalte „hin und zurück“. Dazu kommen die Wandler und eine Sicherheitsreserve des Treibers, meist zwischen 1 und 3 ms.

Die letzte Spalte übersetzt die Zahl in etwas Vertrautes: Schall legt in der Luft etwa 34 Zentimeter pro Millisekunde zurück. Mit 10,7 ms Latenz Gitarre zu spielen ist, als stündest du knapp vier Meter vor dem Verstärker. Auf der Bühne nennt das niemand Verzögerung.

## Wie viel Latenz ist zu viel?

Das hängt davon ab, was du tust und wie du dich hörst. Eine Studie von Lester und Boley, vorgestellt bei der Audio Engineering Society, fand akzeptable Werte von 42 ms bis unter 1,4 ms, je nach Instrument und Monitoring. Über Bühnenmonitore verträgt man mehr Verzögerung als über In-Ears. Das sind die Grenzwerte, die ich empfehle:

| Was du tust | Bleib unter | Warum |
|---|---|---|
| Mit Kopfhörer singen | 5 ms, oder Direct Monitoring | deine Stimme kommt sofort über den Schädelknochen und mischt sich mit der verspäteten |
| Schlagzeug, Percussion, Finger Drumming | 6-8 ms | der Anschlag ist alles |
| Gitarre oder Bass mit Amp-Simulation | 10 ms | wie drei Meter vor dem Verstärker |
| MIDI-Keyboards und Synths | 10-12 ms | weiche Anschläge verzeihen mehr |
| Mischen und Editieren | egal | du hörst zu, du spielst nicht |

## So senkst du sie, Schritt für Schritt

<ol class="steps-list">
<li><div><h3>Den richtigen Treiber nutzen</h3><p>Unter Windows den ASIO-Treiber des Herstellers wählen, nicht den generischen. Am Mac übernimmt das Core Audio. Dieser Schritt bringt am meisten, mehr als USB oder Thunderbolt.</p></div></li>
<li><div><h3>Den Puffer nur beim Aufnehmen senken</h3><p>Fang mit 128 Samples an. Schafft es der Rechner, geh auf 64. Knackt es, wieder hoch. Nach der Aufnahme zurück auf 512 oder 1024.</p></div></li>
<li><div><h3>Den Modus für niedrige Latenz einschalten</h3><p>Limiter mit Look-ahead, linearphasige EQs, De-Noiser und Faltungshall fügen Verzögerung hinzu, die der Puffer nicht anzeigt. Fast jede DAW hat einen Modus, der sie beim Aufnehmen aussetzt: Nutze ihn oder schalte sie von Hand aus.</p></div></li>
<li><div><h3>Auf Direct Monitoring umsteigen</h3><p>Viele Interfaces schicken das Mikrofon direkt in den Kopfhörer, ohne Umweg über den Rechner: fast keine Latenz. Interfaces mit DSP können das auch mit Kompressor und Hall. Ich arbeite mit einem UA Apollo, der genau das macht: Wer singt, hört sich mit fertigem Klang und ohne Verzögerung.</p></div></li>
<li><div><h3>Schwere Spuren einfrieren</h3><p>Synths und lange Pluginketten belasten die CPU. Friere sie ein oder rendere sie, bevor du den Puffer senkst.</p></div></li>
<li><div><h3>Die echte Latenz messen</h3><p>Verbinde einen Ausgang per Kabel mit einem Eingang, spiel einen Klick ab und nimm ihn auf einer zweiten Spur auf. Der Abstand ist die Verzögerung, die deine DAW nicht ausgleicht. Sind es mehr als ein paar Samples, korrigiere sie in den Audioeinstellungen.</p></div></li>
</ol>

<blockquote class="pull">Kleiner Puffer beim Spielen, großer Puffer beim Mischen. Mehr musst du dir nicht merken.</blockquote>

## Ruiniert Latenz die Aufnahme?

Normalerweise nicht. Die DAW kennt die Verzögerung des Interfaces und schiebt die aufgenommene Spur zurück, sie bleibt also im Timing. Das Problem ist nur, was du beim Spielen hörst, und das verändert dein Spiel: Wer sich verspätet hört, wird langsamer.

Liegen deine Spuren immer hinter dem Klick, meldet der Treiber einen falschen Wert. Der Kabeltest verrät es dir in einer Minute.

## Lohnen sich 96 kHz für weniger Latenz?

Bei gleichem Puffer halbiert sich die Verzögerung, aber der Rechner muss doppelt so viele Samples verarbeiten und zwingt dich oft zu einem größeren Puffer. Der Gewinn ist klein, die Dateien werden doppelt so groß. Wähl die Samplerate aus anderen Gründen: Sie stehen in [44,1, 48 oder 96 kHz](/de/artikel/samplerate-44-1-48-oder-96-khz).

## Häufige Fragen

**Welche Puffergröße für Gesangsaufnahmen?** 64 oder 128 Samples bei 48 kHz, oder das Direct Monitoring des Interfaces mit beliebigem Puffer. Für Sänger ist der zweite Weg am angenehmsten.

**Welche Puffergröße zum Mischen?** 512 oder 1024 Samples. Die CPU hat Luft, und du kannst mehr Plugins nutzen. Der Export ist bei jeder Puffergröße identisch.

**Warum knackt und knistert es?** Der Rechner füllt den Puffer nicht rechtzeitig. Erhöhe ihn, friere schwere Spuren ein, schließ andere Programme und steck das Interface direkt an den Rechner, ohne Hub.

**Hat Thunderbolt weniger Latenz als USB?** Möglich, aber entscheidend ist der Treiber. Ein gutes USB-Interface schlägt ein Thunderbolt-Gerät mit mittelmäßigem Treiber.

<div class="callout"><p><strong>Zu Hause aufgenommen, aber es soll wie eine Platte klingen?</strong> Schick mir die Spuren: Ich bereinige sie, richte sie aus und mache daraus Mix und Master.</p><a class="cta" href="/de/mixing-engineer">Mix und Master</a></div>

## Quellen

- [Lester und Boley, The Effects of Latency on Live Sound Monitoring, AES 123](https://aes2.org/publications/elibrary-page/?id=14256)
- [ProSoundWeb, Latenz im Zusammenhang erklärt](https://www.prosoundweb.com/a-matter-of-timing-clarifying-latency-and-putting-it-into-context/)
