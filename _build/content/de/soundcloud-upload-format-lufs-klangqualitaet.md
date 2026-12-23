---
slug: soundcloud-upload-format-lufs-klangqualitaet
group: soundcloud-formato-lufs-qualita-audio
title: "SoundCloud: welches Format hochladen, wie viel LUFS und warum der Track schlechter klingt"
seo_title: "SoundCloud: Format, LUFS und Klangqualität"
description: "Welche Datei du auf SoundCloud hochlädst, wie viel LUFS sinnvoll sind und warum der Track anders klingt: was Gratis- und Go+-Hörer bekommen, mit Checkliste."
dek: "SoundCloud ist noch immer das Schaufenster für DJs und Producer. Aber die Datei, die du hochlädst, ist nicht die, die man hört. Das passiert dazwischen, laut SoundCloud selbst."
date: 2026-12-23
category: loudness
order: 75
---

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>Lade eine verlustfreie Datei hoch: WAV, FLAC, AIFF oder ALAC, mindestens 16 Bit und 44,1 kHz. Nur so ist auch hohe Qualität möglich.</li>
<li>Wer gratis hört, bekommt AAC mit 160 kbit/s. Go+-Abonnenten mit aktivierter hoher Qualität bekommen AAC mit 256 kbit/s.</li>
<li>SoundCloud normalisiert die Lautstärke bei der Wiedergabe und empfiehlt −14 LUFS. Ein lauterer Club-Master wird abgesenkt, nicht abgelehnt.</li>
<li>Klingt der Track schlechter, war der Ausgangspunkt fast immer ein MP3 oder ein zu stark limitierter Master.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fc%2Fc4%2FPioneer_DDJ-RX_DJ-Controller_%2528front%2529_with_computer_running_mixing_software_Rekordbox.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fc%2Fc4%2FPioneer_DDJ-RX_DJ-Controller_%2528front%2529_with_computer_running_mixing_software_Rekordbox.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fc%2Fc4%2FPioneer_DDJ-RX_DJ-Controller_%2528front%2529_with_computer_running_mixing_software_Rekordbox.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="951" alt="Controller Pioneer DDJ-RX an einem Rechner mit Rekordbox" loading="lazy" decoding="async"><figcaption>Für viele Producer läuft der erste Höreindruck eines DJs noch immer über einen SoundCloud-Link. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Pioneer_DDJ-RX_DJ-Controller_(front)_with_computer_running_mixing_software_Rekordbox.jpg" rel="noopener" target="_blank">Jonn Leffmann</a>, <a href="https://creativecommons.org/licenses/by/3.0/" rel="noopener" target="_blank">CC BY 3.0</a>, via Wikimedia Commons</span></figcaption></figure>

Demos für Labels, Remixe, Sets, private Vorschauen: In der elektronischen Musik kommt hier noch immer jeder vorbei. Deshalb lohnt es sich zu wissen, was SoundCloud mit deiner Datei macht und wie du möglichst wenig verlierst.

## Was deine Hörer wirklich hören

SoundCloud bewahrt dein Original auf, streamt es aber nicht: Es erzeugt komprimierte Versionen. Laut Hilfebereich:

| Wer hört | Format | Bedingung |
|---|---|---|
| Kostenloses Konto | AAC 160 kbit/s | immer |
| Go+ mit hoher Qualität | AAC 256 kbit/s | nur bei geeigneter Datei |
| Download, wenn du ihn erlaubst | die Originaldatei | abhängig von Abo und Einstellungen |

Geeignet sind verlustfreie Dateien, ein MP3 mit 320 oder ein AAC mit 256 kbit/s. Ein MP3 mit 128 verschafft niemandem den besseren Stream, auch zahlenden Hörern nicht.

## Warum ein MP3 die falsche Wahl ist

Einem MP3 fehlen schon Informationen. SoundCloud öffnet es und komprimiert es erneut zu AAC, die Verluste addieren sich also: Becken werden sandig, Hallfahnen bröseln, der Anschlag der Kick wird weich. Beim WAV gibt es nur eine Kompression. Die Datei ist größer, aber du lädst sie nur einmal hoch. Wie groß sie wird, sagt dir der [Dateigrößen-Rechner](/de/tools/audio-dateigroesse-rechner).

## Auf wie viel LUFS mastern?

Die offizielle Antwort ist klar: SoundCloud normalisiert bei der Wiedergabe und empfiehlt einen Master mit −14 LUFS und True Peak unter −1 dBTP. Den genauen Wiedergabepegel veröffentlicht es nicht.

In der Praxis veröffentlicht in der elektronischen Musik kaum jemand mit −14. Ein Techno- oder Tech-House-Track liegt zwischen −9 und −6 LUFS, weil er so klingen soll. Was passiert? Er wird bei der Wiedergabe abgesenkt und bleibt, wie er ist.

Meine Haltung ist dieselbe wie beim Streaming: Man mastert für die Musik, nicht für die Plattform. Mit einem guten True-Peak-Limiter halte ich das Ceiling zwischen −0,3 und −0,2 dBTP und überlasse dem Dienst die Lautstärke. Den technischen Grund erkläre ich in [warum −1 dBTP keine Regel ist](/de/artikel/true-peak-minus-1-dbtp).

<blockquote class="pull">Die Lautstärke auf SoundCloud bestimmt SoundCloud. Den Druck bestimmst du, im Mix.</blockquote>

## Wenn der Track nach dem Upload schlechter klingt

**Sandige oder metallische Höhen.** Du hast ein MP3 hochgeladen, oder der Master hat viel Energie über 10 kHz und wenig Dynamik. Lade neu vom WAV hoch.

**Schwammiger Bass.** Zu viel Sub und ein Limiter am Anschlag: Der Encoder gibt seine Bits dort aus, wo er am meisten Energie findet, und der Rest bezahlt dafür. Ein Hochpass bei 25-30 Hz hilft, ebenso ein gutes Verhältnis von [Kick und Bass](/de/artikel/kick-und-bass-mischen).

**Leiser als die Tracks daneben.** Entweder liegt dein Master unter der Referenz, oder der andere Track hat mehr Mitten. Vergleich beide Dateien bei [gleicher Lautstärke](/de/tools/ab-referenz-player), bevor du neu masterst.

**Nur auf dem Handy anders.** Das ist der Lautsprecher, nicht die Plattform. Probier es mit Kopfhörern.

## Bevor du auf Hochladen klickst

- WAV mit 24 oder 16 Bit, in der Samplerate des Projekts
- keine übersteuerten Samples, geprüft mit dem [LUFS-Meter](/de/tools/lufs-meter)
- eine halbe Sekunde Stille am Anfang, vollständiger Ausklang am Ende
- Titel, Artist und BPM richtig geschrieben, Tonart, wenn es für DJs ist
- privater Track mit geheimem Link, wenn es eine Demo ist
- Probehören über den Link, auf einem anderen Gerät und ausgeloggt

Geht der Link an ein Label, lies auch [wie du eine Demo verschickst](/de/artikel/demo-an-ein-label-schicken): Ein privater Streaming-Link ist fast immer lieber gesehen als ein Anhang.

## SoundCloud, Beatport oder Spotify: Brauchst du verschiedene Master?

Zum Hören nicht. Derselbe Club-Master funktioniert überall: Beatport verkauft ihn, wie er ist, die anderen senken ihn ab. Eine zweite Version ergibt nur Sinn, wenn ein Track zwei Leben hat, eines auf der Tanzfläche und eines im Kopfhörer. Mehr dazu in [Mastering für Beatport oder Spotify](/de/artikel/mastering-beatport-vs-spotify).

## Häufige Fragen

**Was ist das beste Format für SoundCloud?** WAV oder FLAC, mindestens 16 Bit und 44,1 kHz. Sie sind verlustfrei und machen den Track für hohe Qualität geeignet.

**Normalisiert SoundCloud die Lautstärke?** Ja, das steht im Hilfebereich: Ein Track wird nicht immer mit dem Pegel abgespielt, mit dem er gemastert wurde. Empfohlen werden −14 LUFS.

**Warum klingt mein Track auf SoundCloud schlechter als in der DAW?** Weil du eine komprimierte AAC-Version bei anderer Lautstärke hörst. Ist der Unterschied groß, prüf, ob du wirklich das WAV hochgeladen hast.

**Lohnt sich ein Upload mit 24 Bit?** Er schadet nicht, aber die Hörer bekommen trotzdem AAC. Der Vorteil ist ein hochwertiges Original für die Zukunft.

<div class="callout"><p><strong>Du schickst den Track gleich an ein Label oder einen DJ?</strong> Ein Master, der im Kopfhörer, im Auto und auf der Tanzfläche besteht, bereit zum Hochladen.</p><a class="cta" href="/de/mastering-engineer">Mastering</a></div>

## Quellen

- [SoundCloud Help, Streaming in hoher Qualität](https://help.soundcloud.com/hc/en-us/articles/360051838074-High-Quality-Streaming)
- [SoundCloud Help, wird mein Track mit seinem Masterpegel abgespielt?](https://help.soundcloud.com/hc/en-us/articles/360053660014-Will-SoundCloud-play-my-track-at-the-level-it-s-mastered)
