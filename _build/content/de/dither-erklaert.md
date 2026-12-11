---
slug: dither-erklaert
group: dither-quando-usarlo
title: "Dither erklärt: was es ist, wann man es nutzt und wann man es weglässt"
seo_title: "Dither: was es ist und wann man es im Mastering nutzt"
description: "Dither fügt eine winzige Menge Rauschen hinzu, um die Verzerrung beim Reduzieren der Bittiefe zu verdecken. Wann man es braucht, wann nicht, welcher Typ passt und die häufigsten Fehler beim Export eines Masters."
dek: "Ein Kästchen im Exportfenster, das kaum jemand versteht. Es zählt nur in einer Situation, aber dann sehr."
date: 2026-11-11
category: mastering
order: 47
---

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>Dither ist ein sehr leises Rauschen, das beim Reduzieren der Bittiefe hinzugefügt wird, etwa von 24 auf 16 Bit, damit aus Rundungsverzerrung ein glattes, unhörbares Rauschen wird.</li>
<li>Man nutzt es einmal, als allerletzten Schritt und nur, wenn die Bittiefe sinkt; ein 24-Bit-Master braucht kein 16-Bit-Dither.</li>
<li>Nie zweimal dithern und nie Dateien dithern, die weiterbearbeitet werden, etwa Stems für den Mix oder einen Mix fürs Mastering.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F3%2F30%2FRendering_audio_on_Cubase%252C_%2540Tom_America.jpg%2F1920px-Rendering_audio_on_Cubase%252C_%2540Tom_America.jpg&amp;w=1400&amp;q=82" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F3%2F30%2FRendering_audio_on_Cubase%252C_%2540Tom_America.jpg%2F1920px-Rendering_audio_on_Cubase%252C_%2540Tom_America.jpg&amp;w=800&amp;q=82 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F3%2F30%2FRendering_audio_on_Cubase%252C_%2540Tom_America.jpg%2F1920px-Rendering_audio_on_Cubase%252C_%2540Tom_America.jpg&amp;w=1400&amp;q=82 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Exportfenster von Cubase beim Rendern einer Audiodatei" loading="lazy" decoding="async"><figcaption>Dither gehört in den finalen Export, nach den Limiter, und nur, wenn die Bittiefe reduziert wird. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Rendering_audio_on_Cubase,_%40Tom_America.jpg" rel="noopener" target="_blank">Marco Raaphorst</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

Jede DAW und jeder Mastering-Limiter hat eine Dither-Option. Viele schalten sie überall ein, andere fassen sie nie an. Beide liegen in der Hälfte der Fälle falsch.

## Warum es Dither gibt

Eine digitale Datei speichert jedes Sample als Zahl mit einer festen Anzahl Bits: 16 Bit für CD, 24 Bit für die meiste professionelle Arbeit, 32 Bit Float in der DAW. Wenn man von mehr auf weniger Bits geht, wird die überzählige Information weggerundet. Bei lauten Passagen hört das niemand. Bei leisen, etwa Hallfahnen, Ausblendungen und ausklingendem Klavier, erzeugt die Rundung eine raue, körnige Verzerrung, die der Musik folgt.

Dither fügt vor der Rundung ein winziges zufälliges Rauschen hinzu. Der Fehler folgt dann nicht mehr dem Signal, und statt Verzerrung entsteht ein glattes Grundrauschen weit unter der Musik, bei 16 Bit etwa −96 dBFS. Die Ohren verzeihen Rauschen viel eher als Verzerrung.

## Wann man es braucht

| Situation | Dither? |
|---|---|
| 24-Bit-Master zu einer 16-Bit-Datei (CD, manche Distributoren) | Ja, ganz am Ende |
| 32-Bit-Float-Session als 24 Bit exportiert | Optional; das 24-Bit-Grundrauschen liegt schon unter der Hörschwelle |
| Master in 24 Bit abgegeben | Kein 16-Bit-Dither |
| Stems für den Mix, Mix fürs Mastering | Nein: 24 oder 32 Bit Float exportieren, ohne Dither |
| MP3- oder AAC-Codierung | Nein: Encoder arbeiten mit der hochauflösenden Datei |

## Welcher Typ

**Flaches Dither (TPDF)** fügt weißes Rauschen hinzu und ist der sichere Standard. **Dither mit Noise Shaping** verschiebt das Rauschen in die Höhen, wo wir weniger hören, und klingt deshalb leiser. Das ist eine gute Wahl für ein finales 16-Bit-Master, nie für eine Datei, die weiterbearbeitet wird, weil jede neue Bearbeitung dieses verschobene Rauschen anheben kann.

## Die häufigsten Fehler

- **Dither auf dem Master-Bus eines Mixes.** Der Mix geht noch ins Mastering; Dither fügt hier nur Rauschen hinzu, das Kompression und Limiter anheben.
- **Zweimal dithern.** Einmal im Limiter, einmal im Exportfenster. Entscheide dich für eins.
- **Bearbeitung nach dem Dither.** Eine Ausblendung oder Normalisierung nach dem Dither macht seinen Zweck zunichte. Dither ist das Letzte, was die Datei berührt, nach dem True-Peak-Limiter.

Mehr zu Dateiformaten in [Master-Lieferformate](/de/artikel/master-lieferformate), und die Größe einer 16- und einer 24-Bit-Datei vergleichst du mit dem [Rechner für die Größe von Audiodateien](/tools/audio-file-size-calculator).

<blockquote class="pull">Dither ist der letzte Schritt eines Masters, nie ein Schritt im Mix.</blockquote>

<div class="callout">Du brauchst ein Master in allen Formaten, die ein Release verlangt, inklusive 24 und 16 Bit? Das gehört zur Arbeit. <a class="cta" href="/de/#contact">Schreib mir</a></div>

## Häufige Fragen

**Hört man Dither?** Bei normaler Lautstärke nicht. Man hört sein Fehlen bei leisen Ausblendungen, die auf 16 Bit reduziert wurden.

**Brauche ich Dither für Spotify?** Wenn du 24 Bit abgibst, ist kein 16-Bit-Dither nötig. Verlangt dein Distributor 16 Bit, dither einmal am Ende.
