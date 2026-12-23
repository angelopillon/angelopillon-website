---
slug: e-gitarre-aufnehmen-ohne-verstaerker
group: registrare-la-chitarra-elettrica-senza-ampli
title: "E-Gitarre aufnehmen ohne Verstärker: DI, Amp-Simulation und IRs, Schritt für Schritt"
seo_title: "E-Gitarre aufnehmen ohne Verstärker: Anleitung"
description: "E-Gitarre zu Hause ohne Verstärker aufnehmen: Hi-Z-Eingang, DI-Pegel, Amp-Simulation, Impulsantworten und echte Dopplungen, mit den Werten aus meinem Studio."
dek: "Kein Mikrofon, keine klopfenden Nachbarn und ein Sound, den du auch nach dem Mix noch ändern kannst. Vorausgesetzt, der langweilige Teil stimmt: die cleane Gitarre."
date: 2026-12-23
category: tutorial
tutorial: true
howto:
  time: PT45M
  tools: ["Audio-Interface mit Hi-Z-Eingang", "Kurzes Kabel", "Amp-Simulation", "Impulsantworten", "DAW"]
order: 68
---

<div class="howto-meta"><span><b>Zeit</b>45 Minuten</span><span><b>Niveau</b>Einsteiger bis Fortgeschrittene</span><span><b>Du brauchst</b>Ein Interface mit Instrumenteneingang, eine Amp-Simulation, neue Saiten</span></div>

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>Geh in den Instrumenteneingang (Hi-Z oder INST), nie in den Line-Eingang: Mit falscher Impedanz verliert die Gitarre Höhen und Anschlag.</li>
<li>Nimm immer das cleane DI-Signal auf, Spitzen zwischen −12 und −6 dBFS, und nutze die Amp-Simulation nur zum Mithören. Den Verstärker wählst du später.</li>
<li>Die Box zählt mehr als der Verstärker: Wechsle die Impulsantwort, bevor du zum EQ greifst.</li>
<li>Weniger Verzerrung, als du gern hättest, und Dopplungen zweimal gespielt, nicht kopiert.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F54%2FTelecaster_Thinline_type_guitar_with_pedalboard_%2528SecretPreamp%252CMXR10BandEQ%252CSupa-Trem%252CPOG2%252CSP_Comp%252CTuner%252CBigSky%252CSeaMachine%252CGigaDelay%252CTimmyOverdrive%252CBroadcast%252CVolumPedal%2529_-_The_Smith_Center%252C_Las_Vegas_%25282017-04-29_10.28.27_piqsels.com_en%2529.jpg%2F1920px-thumbnail.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F54%2FTelecaster_Thinline_type_guitar_with_pedalboard_%2528SecretPreamp%252CMXR10BandEQ%252CSupa-Trem%252CPOG2%252CSP_Comp%252CTuner%252CBigSky%252CSeaMachine%252CGigaDelay%252CTimmyOverdrive%252CBroadcast%252CVolumPedal%2529_-_The_Smith_Center%252C_Las_Vegas_%25282017-04-29_10.28.27_piqsels.com_en%2529.jpg%2F1920px-thumbnail.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F54%2FTelecaster_Thinline_type_guitar_with_pedalboard_%2528SecretPreamp%252CMXR10BandEQ%252CSupa-Trem%252CPOG2%252CSP_Comp%252CTuner%252CBigSky%252CSeaMachine%252CGigaDelay%252CTimmyOverdrive%252CBroadcast%252CVolumPedal%2529_-_The_Smith_Center%252C_Las_Vegas_%25282017-04-29_10.28.27_piqsels.com_en%2529.jpg%2F1920px-thumbnail.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="801" alt="Gitarre im Stil einer Telecaster Thinline neben einem Pedalboard" loading="lazy" decoding="async"><figcaption>Gitarre, Kabel, Pedale: Alles vor dem Verstärker bleibt wichtig, auch wenn der Verstärker ein Plugin ist. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Telecaster_Thinline_type_guitar_with_pedalboard_(SecretPreamp,MXR10BandEQ,Supa-Trem,POG2,SP_Comp,Tuner,BigSky,SeaMachine,GigaDelay,TimmyOverdrive,Broadcast,VolumPedal)_-_The_Smith_Center,_Las_Vegas_(2017-04-29_10.28.27_piqsels.com_en).jpg" rel="noopener" target="_blank">piqsels</a>, <a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener" target="_blank">CC0</a>, via Wikimedia Commons</span></figcaption></figure>

Ich spiele seit zwölf Jahren Gitarre und nehme in meinem Studio immer das cleane DI-Signal auf, auch wenn ich den Sound schon im Kopf habe. Der Grund ist einfach: Den Verstärker kannst du bis zum letzten Tag des Mixes wechseln, die Hände nicht. Bei heutigen Emulationen, in meinem Fall UAD und Neural DSP, ist die Schwachstelle nicht mehr der virtuelle Verstärker. Es ist die Art, wie du hineingehst.

## Was du wirklich brauchst

Ein Audio-Interface mit Instrumenteneingang, ein kurzes Kabel und eine Amp-Simulation. Mehr nicht. Der Instrumenteneingang hat eine hohe Impedanz, meist eine Million Ohm, und genau das erwartet ein Tonabnehmer: Er entspricht der Buchse eines Verstärkers. In einem Line-Eingang klingt dieselbe Gitarre dumpf und gummiartig, und kein Plugin bringt zurück, was sie verloren hat.

## Der Ablauf, Schritt für Schritt

<ol class="steps-list">
<li><div><h3>Die Gitarre vorbereiten</h3><p>Neue Saiten, Oktavreinheit geprüft, vor jedem Take gestimmt. Ein DI-Signal ist gnadenlos: Alles, was ein Verstärker kaschiert, hört man hier.</p></div></li>
<li><div><h3>Den richtigen Eingang und Pegel wählen</h3><p>INST oder Hi-Z einschalten, Volume und Tone der Gitarre voll auf. Spiel die lauteste Stelle, die du brauchst, und halte die Spitzen zwischen −12 und −6 dBFS. Nie in den roten Bereich: Ein übersteuertes DI-Signal wird zur hässlichen Verzerrung unter der schönen.</p></div></li>
<li><div><h3>Die Amp-Simulation nur zum Mithören</h3><p>Leg sie auf die Spur, aber rendere sie nicht mit. Im Kopfhörer spielst du mit dem fertigen Sound, auf der Platte landet die cleane Gitarre. Spürst du eine Verzögerung, senk den Puffer: Die Zahlen stehen in der <a href="/de/artikel/audio-interface-latenz-puffergroesse">Latenz-Tabelle</a>.</p></div></li>
<li><div><h3>Den Verstärker nach der Rolle wählen</h3><p>Erste Frage: Welche Aufgabe hat diese Gitarre? Eine füllende Rhythmusgitarre braucht Mitten, ein Arpeggio Raum und wenig Verzerrung, ein Solo Sustain. Die Tabelle unten ist ein Startpunkt.</p></div></li>
<li><div><h3>Erst die Box wechseln, dann der EQ</h3><p>Eine Impulsantwort, kurz IR, ist das Klangabbild einer mikrofonierten Box. Sie macht die Hälfte des Klangs aus. Probier drei oder vier IRs auf demselben Part, bevor du einen Equalizer öffnest.</p></div></li>
<li><div><h3>Die Enden beschneiden</h3><p>Hochpass zwischen 80 und 110 Hz, Tiefpass zwischen 8 und 11 kHz. Das Kratzen, bei dem man sofort „künstlich“ denkt, sitzt fast immer über 9 kHz.</p></div></li>
<li><div><h3>Dopplungen zweimal spielen</h3><p>Zwei verschiedene Takes, einer ganz links, einer ganz rechts, noch besser mit zwei Gitarren oder zwei Tonabnehmern. Dieselbe Spur zu kopieren und zu verschieben bringt nur Phasenprobleme.</p></div></li>
<li><div><h3>Gib ihr einen Raum</h3><p>Ein echter Verstärker steht in einem Raum. Ein kurzer Hall, 0,4-0,8 Sekunden, sehr leise, nimmt den Eindruck, die Gitarre klebe am Ohr.</p></div></li>
</ol>

<blockquote class="pull">Den Verstärker kannst du noch am Tag vor dem Mastering wechseln. Die Hände nicht. Deshalb nimmt man das DI-Signal auf.</blockquote>

## Startpunkte nach Rolle

| Rolle | Gitarre und Tonabnehmer | Virtueller Verstärker | Verzerrung |
|---|---|---|---|
| Cleaner Pop, Funk | Stratocaster, Zwischenstellungen | amerikanisch, clean | fast keine |
| Arpeggios, Indie | Telecaster oder P90 | britisch, wenig Gain | leicht |
| Rock-Rhythmus | Humbucker am Steg | britisch, 60er-70er | mittel |
| Solo | Humbucker am Hals | britisch angetrieben, plus Delay | mittel bis hoch |
| Metal | Humbucker am Steg, dicke Saiten | modernes High-Gain | weniger, als du denkst |

Im Studio habe ich eine Les Paul Standard ’60s mit Custombucker-Tonabnehmern, eine American Professional Stratocaster und eine Telecaster Thinline mit P90. Gelernt habe ich: Die Wahl des Tonabnehmers bringt mehr als zehn Minuten EQ, und sie fällt, bevor man auf Aufnahme drückt.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa9%2FKeith_Richards%2527_1959_Gibson_Les_Paul_Standard%2528serial_9_3182%2529_-_Play_It_Loud._MET_%25282019-05-13_19-09-12_by_Eden%252C_Janine_and_Jim%2529.jpg%2F1920px-Keith_Richards%2527_1959_Gibson_Les_Paul_Standard%2528serial_9_3182%2529_-_Play_It_Loud._MET_%25282019-05-13_19-09-12_by_Eden%252C_Janine_and_Jim%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa9%2FKeith_Richards%2527_1959_Gibson_Les_Paul_Standard%2528serial_9_3182%2529_-_Play_It_Loud._MET_%25282019-05-13_19-09-12_by_Eden%252C_Janine_and_Jim%2529.jpg%2F1920px-Keith_Richards%2527_1959_Gibson_Les_Paul_Standard%2528serial_9_3182%2529_-_Play_It_Loud._MET_%25282019-05-13_19-09-12_by_Eden%252C_Janine_and_Jim%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa9%2FKeith_Richards%2527_1959_Gibson_Les_Paul_Standard%2528serial_9_3182%2529_-_Play_It_Loud._MET_%25282019-05-13_19-09-12_by_Eden%252C_Janine_and_Jim%2529.jpg%2F1920px-Keith_Richards%2527_1959_Gibson_Les_Paul_Standard%2528serial_9_3182%2529_-_Play_It_Loud._MET_%25282019-05-13_19-09-12_by_Eden%252C_Janine_and_Jim%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="930" alt="Gibson Les Paul Standard von 1959 mit Bigsby-Vibrato vor dunklen Akustikplatten" loading="lazy" decoding="async"><figcaption>Die Les Paul von 1959, die einmal Keith Richards gehörte, im Metropolitan Museum: Humbucker, Mahagoni und viel Sustain. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Keith_Richards'_1959_Gibson_Les_Paul_Standard(serial_9_3182)_-_Play_It_Loud._MET_(2019-05-13_19-09-12_by_Eden,_Janine_and_Jim).jpg" rel="noopener" target="_blank">Eden, Janine and Jim</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## Die häufigsten Probleme

| So klingt es | Warum | Was hilft |
|---|---|---|
| Künstlich und kratzig | zu viel Verzerrung, ungefilterte Höhen | weniger Gain, Tiefpass bei 8-10 kHz, andere IR |
| Dünn und dumpf | Line- statt Instrumenteneingang | Hi-Z einschalten und neu aufnehmen |
| Matschig im Refrain | zu viele verzerrte Spuren | zwei breite Gitarren schlagen sechs in der Mitte |
| Rauschend | Single Coils neben Bildschirm und Netzteil | um 90 Grad drehen, Noise Gate vor den Verstärker |
| Kalt | kein Raum | kurzer Hall, ein Hauch Band |

Sind die Parts aufgenommen, geht es weiter mit dem Leitfaden zum [Mischen verzerrter Gitarren](/de/artikel/verzerrte-gitarren-mischen).

## Wann du noch einen echten Verstärker brauchst

Wenn der Sound aus dem Zusammenspiel von Gitarre, Lautsprecher und Raum entsteht: kontrolliertes Feedback, ein aufgerissener Röhrencombo, eine Band, die zusammen spielt. In allen anderen Fällen entscheiden das Spiel und die Wahl der IR. Und findest du morgen den richtigen Verstärker, schickst du das DI-Signal hinein und nimmst es neu auf.

## Häufige Fragen

**Was ist ein DI-Signal?** Die direkte Aufnahme der Gitarre, clean, ohne Verstärker und Effekte. Heb es immer auf, denn damit kannst du den Sound jederzeit ändern.

**Kann man E-Gitarre ohne Audio-Interface aufnehmen?** Ja, mit einem USB-Gitarrenkabel oder Adapter an Rechner oder Handy. Für Ideen reicht das; für eine Veröffentlichung ist ein Interface mit gutem Instrumenteneingang besser.

**Taugen kostenlose Impulsantworten?** Ja, und die meisten Amp-Simulationen bringen sehr gute mit. Fünf gut zu kennen ist besser, als fünfhundert zu besitzen.

**Mit welchem Pegel nehme ich die Gitarre auf?** Spitzen zwischen −12 und −6 dBFS auf dem DI-Signal. Hat die Amp-Simulation einen Eingangsregler, stell die Ansprache dort ein, nicht über den Aufnahmepegel.

<div class="callout"><p><strong>Dein Track braucht eine echte Gitarre?</strong> Rhythmusparts, Arpeggios und Soli, von mir gespielt, als WAV mit cleanem DI-Signal.</p><a class="cta" href="/de/musikproduktion">Produktion und Gitarren</a></div>
