---
slug: noise-gate-einstellen
group: noise-gate-come-usarlo
title: "Noise Gate einstellen: Werte für Drums, Gesang und Gitarre"
seo_title: "Noise Gate einstellen: Threshold, Hold, Release"
description: "Threshold, Attack, Hold, Release und Range erklärt, mit Startwerten für Kick, Snare, Toms, Gitarre und Gesang. Und wann ein Gate eher schadet."
dek: "Ein gut eingestelltes Gate hört man nicht. Ein schlechtes schneidet Ausklänge ab, frisst Wörter und macht den Drummer zum Roboter."
date: 2026-12-27
category: tutorial
order: 13
---

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>Ein Gate schließt den Kanal, sobald das Signal unter den Threshold fällt.</li>
<li>Der wichtigste Regler ist Range: 10-15 dB absenken klingt besser als ganz schließen.</li>
<li>Mit Sidechain-Filtern öffnet das Snare-Gate nicht mehr bei jeder Hi-Hat.</li>
</ul></div>

Ein Gate ist eine Tür, die von der Lautstärke gesteuert wird. Liegt der Klang über dem Threshold, darf er durch. Fällt er darunter, geht die Tür zu. Erfunden wurde es gegen das Übersprechen bei Drums, und dort ist es bis heute unersetzlich. Beim Gesang deutlich weniger.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F55%2FDrawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half%252C_angled_%25282015-02-01_by_mikael_altemark%2529.jpg%2F1920px-Drawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half%252C_angled_%25282015-02-01_by_mikael_altemark%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F55%2FDrawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half%252C_angled_%25282015-02-01_by_mikael_altemark%2529.jpg%2F1920px-Drawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half%252C_angled_%25282015-02-01_by_mikael_altemark%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F55%2FDrawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half%252C_angled_%25282015-02-01_by_mikael_altemark%2529.jpg%2F1920px-Drawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half%252C_angled_%25282015-02-01_by_mikael_altemark%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="933" alt="Noise Gate Drawmer DS201 mit Reglern für Threshold, Attack, Hold und Decay" loading="lazy" decoding="async"><figcaption>Der DS201 hat die Filter im Steuerweg berühmt gemacht: Das Gate öffnet nur für den Klang, den du auswählst. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Drawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half,_angled_(2015-02-01_by_mikael_altemark).jpg" rel="noopener" target="_blank">mikael altemark</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## Die Regler der Reihe nach

1. **Threshold:** Heb ihn an, bis das Übersprechen weg ist, und senk ihn dann, bis auch die leisesten Schläge durchkommen.
2. **Range:** um wie viel dB das geschlossene Gate absenkt. Fang bei −12 dB an.
3. **Attack:** bei Schlägen schnell, unter 1 ms. Hörst du ein Klicken, verlängere sie etwas.
4. **Hold:** wie lange es nach dem Schlag offen bleibt. Verhindert, dass die Tür flattert.
5. **Release:** wie lange das Schließen dauert. Soll dem Ausklang des Instruments folgen.

## Startwerte

| Quelle | Range | Attack | Hold | Release |
|---|---|---|---|---|
| Kick | −15 dB | 0,1-0,5 ms | 50-80 ms | 100-150 ms |
| Snare | −10 dB | 0,1-0,5 ms | 60-100 ms | 120-200 ms |
| Toms | −20 dB | 0,5-1 ms | 150-250 ms | 300-600 ms |
| High-Gain-Gitarre | −30 dB | 1 ms | 20-50 ms | 50-150 ms |
| Gesang | −6 dB | 2-5 ms | 100-200 ms | 200-300 ms |

## Der Trick mit den Filtern

Das Snare-Gate öffnet bei der Hi-Hat? Nutz die Sidechain-Filter und lass es nur den Bereich 150-500 Hz hören, in dem die Snare liegt und die Hi-Hat nicht. Bei Toms machst du dasselbe rund um ihren Grundton. Der Klang am Ausgang bleibt vollständig, denn der Filter wirkt nur auf die Steuerung.

## Gate oder Expander?

Ein Expander ist ein höfliches Gate: Er schließt nicht, er senkt im Verhältnis ab. Mit 2:1 ist er die bessere Wahl bei Gesang, Akustikgitarre und einer Snare mit vielen Ghost Notes.

## Wann du es weglässt

- **Gesang:** Pausen von Hand schneiden ist besser, siehe [Hintergrundrauschen entfernen](/de/artikel/hintergrundrauschen-aus-gesang-entfernen).
- **Jazz und sehr dynamische Drums:** Das Übersprechen gehört zum Klang.
- **Overheads:** nie. Sie sind das Drumkit.
- **Toms, die viermal im Song vorkommen:** Schneide die Clips, das geht schneller.

<blockquote class="pull">Übersprechen ist nicht immer ein Feind. Oft ist es der Kleber, der das Kit zusammenhält.</blockquote>

## Häufige Fragen

**Kommt das Gate vor oder nach dem Kompressor?** Davor. Der Kompressor hebt das Rauschen zwischen den Schlägen an und macht den Threshold schwerer zu finden.

**Warum schneidet das Gate den Ausklang der Snare ab?** Hold und Release sind zu kurz oder die Range ist zu groß. Stell die Range auf −10 dB und verlängere den Release.

**Brauchen gesampelte Drums ein Gate?** Fast nie, denn es gibt kein Übersprechen. Zum Kürzen eines Samples nimm die Hüllkurve oder einen Transient Shaper.

<div class="callout"><p><strong>Deine Drums sind voller Übersprechen?</strong> Ich säubere sie Schlag für Schlag, ohne ihnen den Atem zu nehmen, und hole sie dann in den Mix.</p><a class="cta" href="/de/mixing-engineer">Mix und Master</a></div>
