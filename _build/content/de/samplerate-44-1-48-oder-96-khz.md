---
slug: samplerate-44-1-48-oder-96-khz
group: frequenza-campionamento-44-48-96
title: "44,1, 48 oder 96 kHz: Mit welcher Samplerate aufnehmen und mischen?"
seo_title: "Samplerate: 44,1 vs. 48 vs. 96 kHz in der Musikproduktion"
description: "44,1, 48 oder 96 kHz? Was die Samplerate wirklich ändert, wann eine höhere Rate Plugins hilft, warum Hochrechnen nichts bringt und welche Rate man für Aufnahme, Mix und Master-Abgabe nutzt."
dek: "Höhere Zahlen sehen auf dem Papier besser aus. In einer echten Session ist die richtige Samplerate die, die dem Projekt dient, und sie mittendrin zu ändern ist der einzige echte Fehler."
date: 2026-11-13
category: mixing
order: 46
---

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>Die Samplerate bestimmt die höchste Frequenz, die eine Datei enthalten kann: etwa 22 kHz bei 44,1 kHz, 24 kHz bei 48 kHz, 48 kHz bei 96 kHz.</li>
<li>Für die meiste Musik reichen 44,1 oder 48 kHz; 48 kHz ist Standard, sobald die Musik zu Video gehört.</li>
<li>Wähl die Rate zu Beginn, behalte sie bis zum Master und rechne eine fertige Aufnahme nie hoch in der Hoffnung, sie klinge besser.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F26%2FTASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional%252C_US-2x2_USB_Audio_Interface%252C_TM-80_Condenser_Microphone%252C_TH-02_Headphone_-_2017_NAMM_Show_%25282017-01-20_15.52.21_by_Pete_Brown_%2540_Flickr_32473938735%2529.jpg%2F1920px-TASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional%252C_US-2x2_USB_Audio_Interface%252C_TM-80_Condenser_Microphone%252C_TH-02_Headphone_-_2017_NAMM_Show_%25282017-01-20_15.52.21_by_Pete_Brown_%2540_Flickr_32473938735%2529.jpg&amp;w=1400&amp;q=82" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F26%2FTASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional%252C_US-2x2_USB_Audio_Interface%252C_TM-80_Condenser_Microphone%252C_TH-02_Headphone_-_2017_NAMM_Show_%25282017-01-20_15.52.21_by_Pete_Brown_%2540_Flickr_32473938735%2529.jpg%2F1920px-TASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional%252C_US-2x2_USB_Audio_Interface%252C_TM-80_Condenser_Microphone%252C_TH-02_Headphone_-_2017_NAMM_Show_%25282017-01-20_15.52.21_by_Pete_Brown_%2540_Flickr_32473938735%2529.jpg&amp;w=800&amp;q=82 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F26%2FTASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional%252C_US-2x2_USB_Audio_Interface%252C_TM-80_Condenser_Microphone%252C_TH-02_Headphone_-_2017_NAMM_Show_%25282017-01-20_15.52.21_by_Pete_Brown_%2540_Flickr_32473938735%2529.jpg%2F1920px-TASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional%252C_US-2x2_USB_Audio_Interface%252C_TM-80_Condenser_Microphone%252C_TH-02_Headphone_-_2017_NAMM_Show_%25282017-01-20_15.52.21_by_Pete_Brown_%2540_Flickr_32473938735%2529.jpg&amp;w=1400&amp;q=82 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Kompaktes Aufnahme-Setup mit USB-Audiointerface, Kondensatormikrofon und Kopfhörern" loading="lazy" decoding="async"><figcaption>Die Samplerate wird vor dem ersten Take in der Session und am Interface eingestellt. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:TASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional,_US-2x2_USB_Audio_Interface,_TM-80_Condenser_Microphone,_TH-02_Headphone_-_2017_NAMM_Show_(2017-01-20_15.52.21_by_Pete_Brown_%40_Flickr_32473938735).jpg" rel="noopener" target="_blank">Pete Brown</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

„Soll ich mit 96 kHz aufnehmen?“ kommt in fast jedem Gespräch mit Produzenten, die ein Homestudio einrichten. Die ehrliche Antwort: Die Samplerate zählt weniger, als viele denken, aber an bestimmten Stellen zählt sie.

## Was die Samplerate ist

Digitales Audio misst das Signal viele Male pro Sekunde. Um eine Frequenz zu speichern, braucht man mindestens zwei Samples pro Schwingung, also ist die höchste Frequenz einer Datei die Hälfte der Samplerate:

| Samplerate | Höchste Frequenz | Typische Nutzung |
|---|---|---|
| 44,1 kHz | etwa 22 kHz | Musik, CD |
| 48 kHz | etwa 24 kHz | Musik, Video, Rundfunk |
| 88,2 / 96 kHz | etwa 44 / 48 kHz | hochauflösende Aufnahme, manche Produktionsarbeit |

Das menschliche Gehör endet bei etwa 20 kHz, bei den meisten Erwachsenen deutlich darunter. 44,1 kHz decken also schon alles ab, was wir hören.

## Wo eine höhere Rate hilft

**In manchen Plugins.** Prozesse, die neue Obertöne erzeugen, etwa Sättigung, Verzerrung, Clipping und aggressive Kompression, können Frequenzen über der Grenze erzeugen, die als Aliasing nach unten zurückfallen. Bei höherer Session-Rate ist mehr Platz, bevor das passiert. Die meisten guten Plugins lösen das heute mit internem Oversampling, deshalb klingt eine 48-kHz-Session meist wie eine mit 96 kHz.

**Starkes Time-Stretching und Pitch-Shifting.** Wenn man eine Aufnahme stark verlangsamt, etwa im Sounddesign, helfen die zusätzlichen Informationen.

## Was eine höhere Rate kostet

Doppelte Samplerate heißt doppelte CPU-Last und doppelter Speicherplatz. Eine 24-Bit-Stereodatei mit 96 kHz braucht doppelt so viel Platz wie dieselbe Datei mit 48 kHz, und eine große Session wird schwerer, ohne hörbaren Gewinn. Größen prüfst du mit dem [Rechner für die Größe von Audiodateien](/tools/audio-file-size-calculator).

## Was ich empfehle

- **Zu Beginn wählen.** 44,1 kHz für reine Musikprojekte, 48 kHz, wenn Video dazukommt, oder einfach 48 kHz für alles.
- **Bis zum Ende beibehalten.** Exportiere Stems in der Session-Rate, wie ich in [Spuren für Mixing und Mastering exportieren](/de/artikel/spuren-exportieren-fuer-mixing-und-mastering) erkläre.
- **Nie hochrechnen, um eine Datei zu „verbessern“.** Von 44,1 auf 96 kHz zu konvertieren fügt keine Information hinzu, nur größere Dateien.
- **In der Session-Rate abgeben.** Das Master kann in dieser Rate mit 24 Bit bleiben; Distributoren und [Apple Digital Masters](/de/artikel/apple-digital-masters-erklaert) akzeptieren hochauflösende Dateien.

<blockquote class="pull">Bittiefe und gute Wandlung zählen mehr als eine große Zahl bei der Samplerate.</blockquote>

<div class="callout">Du bist nicht sicher, ob deine Sessions richtig eingerichtet sind, bevor du sie zum Mix schickst? Frag mich vor dem Export. <a class="cta" href="/de/#contact">Schreib mir</a></div>

Bei gleichem Puffer halbiert sich die Latenz mit 96 kHz: Die Zahlen stehen in der [Latenz-Tabelle](/de/artikel/audio-interface-latenz-puffergroesse).

## Häufige Fragen

**Klingt 96 kHz besser als 48 kHz?** Im Blindtest ist der Unterschied bei fertiger Musik sehr klein oder gar nicht vorhanden. Der Vorteil liegt in manchen Bearbeitungen, nicht in der Wiedergabe.

**Kann ich 44,1- und 48-kHz-Dateien in einer Session mischen?** Die DAW konvertiert sie, aber besser bewusst mit einem guten Konverter vor dem Import als nebenbei.

**Welche Samplerate für Spotify?** Distributoren akzeptieren meist 44,1 kHz oder mehr. Spotify spielt eigene codierte Versionen, also gib die beste Datei in ihrer Originalrate ab.
