---
slug: warum-musik-auf-tiktok-und-instagram-schlecht-klingt
group: perche-la-musica-suona-male-su-tiktok-e-instagram
title: "Warum Musik auf TikTok und Instagram schlecht klingt und wie du das Video exportierst"
seo_title: "Warum klingt Musik auf TikTok und Instagram schlecht?"
description: "Verliert deine Musik auf TikTok und Instagram Reels an Qualität? Wo sie wirklich verloren geht, was doppelte Kompression kostet (gemessen) und der richtige Export."
dek: "Im Studio drückt es, im Reel klingt es wie aus der Dose. Die Apps komprimieren den Ton, das stimmt, aber der größte Schaden entsteht meist schon vor dem Hochladen."
date: 2026-12-23
category: loudness
tutorial: true
howto:
  time: PT20M
  tools: ["Master als WAV", "Videoschnitt-App oder -Programm", "Handy für den letzten Test"]
order: 58
---

<div class="howto-meta"><span><b>Zeit</b>20 Minuten</span><span><b>Niveau</b>Einsteiger</span><span><b>Du brauchst</b>Der Master als WAV, ein Schnittprogramm, dein Handy</span></div>

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>Die Apps kodieren den Ton immer neu. Für Reels nennt die Dokumentation von Meta AAC mit 128 kbit/s; TikTok veröffentlicht keinen genauen Wert.</li>
<li>Steuern kannst du, was du ihnen gibst: Fang mit dem WAV an und exportiere das Video mit AAC-Ton, 320 kbit/s und 48 kHz.</li>
<li>Am meisten geht in der Kette MP3 → Schnitt-App → Social-App verloren: drei Kompressionen hintereinander.</li>
<li>Fast alle hören über den Handylautsprecher: Hat dein Bass keine Obertöne, gibt es ihn dort nicht.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F92%2FDSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg%2F1920px-DSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F92%2FDSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg%2F1920px-DSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F92%2FDSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg%2F1920px-DSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="931" alt="Menschen filmen abends ein Konzert mit dem Smartphone" loading="lazy" decoding="async"><figcaption>Fast alle Musik in sozialen Netzwerken läuft durch einen Lautsprecher, so groß wie ein Fingernagel. Genau dort musst du prüfen. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:DSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg" rel="noopener" target="_blank">PattayaPatrol</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener" target="_blank">CC BY-SA 4.0</a>, via Wikimedia Commons</span></figcaption></figure>

Bei jedem Upload zerlegt die Plattform dein Video und baut es in einem leichteren Format wieder zusammen. Der Ton durchläuft eine neue Kompression, und daran kannst du nichts ändern. Du kannst aber bestimmen, wie viele Kompressionen er bis dahin schon hinter sich hat. Genau das prüft kaum jemand.

## Wo die Qualität verloren geht

| Schritt | Was passiert | Wie stark es wiegt |
|---|---|---|
| MP3 oder Datei aus einem Chat | erste Kompression, Höhen schon beschnitten | stark |
| Export der Schnitt-App | niedrige Audiobitrate, oft ohne Hinweis | stark |
| Neukodierung der Plattform | letzte Kompression, für alle gleich | mittel |
| Lautstärkeregler über 100 % | Verzerrung | stark, wenn du sie anfasst |
| Handylautsprecher | Töne unter 200-300 Hz verschwinden | immer |

## Was doppelte Kompression kostet

Für diesen Artikel wurde ein elektronischer Master zunächst in verschiedenen Qualitäten komprimiert, wie es eine Schnitt-App tun würde, und danach ein zweites Mal in AAC mit 128 kbit/s, wie es ein soziales Netzwerk macht. Dann haben wir das Ergebnis mit dem Original verglichen. Der Wert ist das Verhältnis von Signal zu Fehler: je höher, desto weniger ging verloren.

| Ton im hochgeladenen Video | Nach der zweiten Kompression | Gegenüber WAV |
|---|---|---|
| WAV | 16,6 dB | Referenz |
| AAC 320 kbit/s | 16,1 dB | −0,5 dB |
| AAC 256 kbit/s | 15,9 dB | −0,7 dB |
| AAC 192 kbit/s | 15,5 dB | −1,1 dB |
| AAC 128 kbit/s | 15,2 dB | −1,4 dB |
| AAC 96 kbit/s | 13,9 dB | −2,7 dB |

Gemessen wurde mit dem AAC-Encoder von FFmpeg: Bei anderen Encodern ändern sich die absoluten Zahlen, die Reihenfolge nicht. Mit 320 kbit/s verlierst du gegenüber WAV fast nichts. Mit 96 schleppst du einen Schaden mit, den niemand mehr entfernen kann.

<blockquote class="pull">Wie die Plattform komprimiert, kannst du nicht wählen. Du kannst wählen, nicht schon komprimiert anzukommen.</blockquote>

## So exportierst du, Schritt für Schritt

<ol class="steps-list">
<li><div><h3>Mit dem WAV-Master anfangen</h3><p>Nicht mit dem MP3, das du Freunden geschickt hast, und nicht mit dem Ton eines anderen Videos. Ist der Song schon draußen, frag denjenigen, der ihn gemastert hat, nach dem WAV.</p></div></li>
<li><div><h3>Die richtigen 15-20 Sekunden wählen</h3><p>In sozialen Netzwerken wartet niemand auf das Intro. Schneide dort, wo etwas passiert: Beginn des Refrains, Drop, die Zeile, die hängen bleibt.</p></div></li>
<li><div><h3>Eine winzige Blende setzen</h3><p>Fünf Millisekunden am Anfang und am Ende verhindern das Klicken im Loop.</p></div></li>
<li><div><h3>Lautstärke in der App nicht anheben</h3><p>Der Master ist schon am Maximum. Lass den Musikregler bei 100 %: Darüber verzerrt er. Soll der Song unter einer Stimme liegen, mach die Musik leiser, nicht die Stimme lauter.</p></div></li>
<li><div><h3>Mit maximaler Audioqualität exportieren</h3><p>MP4-Video in H.264, hochkant 1080 × 1920, AAC-Ton mit 48 kHz und 320 kbit/s, stereo. Bietet das Programm nur „hoch, mittel, niedrig“, nimm hoch und prüf die Datei.</p></div></li>
<li><div><h3>Upload in hoher Qualität einschalten</h3><p>Instagram und TikTok bieten beide eine Option für hochwertige Uploads, in den Einstellungen oder im Posting-Fenster. Sie betrifft vor allem das Bild, erspart dir aber einen weiteren Reduktionsschritt.</p></div></li>
<li><div><h3>Über den Handylautsprecher gegenhören</h3><p>Bei mittlerer Lautstärke, in der Küche, nicht im Kopfhörer. Hörst du die Stimme? Erkennst du den Bass? Wenn nicht, liegt das Problem im Mix, nicht an der Plattform.</p></div></li>
</ol>

## Ein Mix, der auf dem Handy besteht

Ein Smartphone-Lautsprecher gibt keine 50 Hz wieder. Dein Sub ist dort Stille. Drei Dinge machen den Unterschied:

- **Obertöne im Bass.** Etwas [Sättigung](/de/artikel/saettigung-im-mix-und-master) macht ihn zwischen 200 und 800 Hz hörbar.
- **Stimme und Lead zwischen 1 und 4 kHz**, ohne Gitarren und Synths, die sie verdecken.
- **Monokompatibilität.** Viele Handys summieren die Kanäle. Prüf mit dem [Phasen-Analysator](/de/tools/stereo-phasen-analysator), dass nichts verschwindet.

Du brauchst keinen eigenen Master für soziale Netzwerke. Du brauchst einen Mix, der sich überträgt: Aus demselben Grund [klingt ein Song im Auto anders](/de/artikel/warum-ein-song-im-auto-anders-klingt).

## Und die Lautheit?

Ein gequetschter Master kommt nicht lauter an, sondern kaputter, weil verlustbehaftete Kompression mit platten Signalen schlechter arbeitet. Ich bleibe beim selben Ceiling wie fürs Streaming, zwischen −0,3 und −0,2 dBTP. Die Details stehen in [wie laut Musik für TikTok, Reels und Shorts sein sollte](/de/artikel/lautheit-tiktok-instagram-youtube-shorts).

## Originalton oder offizieller Song?

Ist der Track schon veröffentlicht, nimm den offiziellen Sound aus der Bibliothek der App. Das Video bleibt mit dem Song verknüpft, wer ihn weiterverwendet, bringt dir Streams und nicht einer anonymen Datei, und der Ausschnitt kommt von deinem Distributor, nicht aus deinem Schnitt. Den Originalton hebst du dir für Vorschauen, Alternativversionen und Unveröffentlichtes auf.

## Häufige Fragen

**Warum verschlechtert TikTok die Audioqualität?** Weil es jeden Upload neu kodiert, damit er klein bleibt und sofort startet. Vermeiden lässt sich das nicht, aber du kannst mit einer sauberen Datei ankommen.

**Welches Audioformat für Reels?** AAC mit 48 kHz in einem MP4, mit der höchsten Bitrate, die dein Programm erlaubt, ausgehend von einem WAV.

**Warum verschwindet der Bass im Video?** Nicht wegen der Kompression, sondern wegen des Handylautsprechers. Bass macht man mit Obertönen hörbar, nicht mit mehr Pegel.

**Lieber vom Handy oder vom Rechner hochladen?** Entscheidend ist die Datei, nicht das Gerät. Schick sie nur nicht durch einen Chat: Viele Messenger komprimieren sie noch einmal.

<div class="callout"><p><strong>Dein Track soll auch auf dem Handylautsprecher bestehen?</strong> Vor der Abgabe prüfe ich jeden Mix auf großen und kleinen Systemen.</p><a class="cta" href="/de/mixing-engineer">Mix und Master</a></div>

## Quellen

- [Meta for Developers, Vorgaben für Reels (IG User Media)](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media)
- [The Post Flow, Exporteinstellungen für YouTube, Instagram und TikTok](https://thepostflow.com/post-production/post-production-workflows/export-settings-youtube-instagram-tiktok/)
