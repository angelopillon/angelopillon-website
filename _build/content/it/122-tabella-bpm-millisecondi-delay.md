---
slug: tabella-bpm-millisecondi-delay
title: "BPM in millisecondi: la tabella dei tempi di delay, da 60 a 180 BPM"
seo_title: "BPM in ms: tabella dei tempi di delay da 60 a 180 BPM"
description: "La tabella BPM in millisecondi per delay, pre-delay e riverbero: quarto, ottavo, ottavo puntato, terzina e sedicesimo da 60 a 180 BPM, con la formula e gli usi."
dek: "Tieni aperta questa pagina mentre mixi: tutti i tempi di delay in millisecondi, i pre-delay e le code di riverbero che stanno nel groove, e quando usare ciascuno."
date: 2026-12-23
category: mixing
order: 70
---

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>La formula: 60.000 ÷ BPM = millisecondi di un quarto. A 120 BPM un quarto dura 500 ms, un ottavo 250.</li>
<li>Ottavo puntato = quarto × 0,75. Terzina di ottavo = quarto ÷ 3. Sedicesimo = quarto ÷ 4.</li>
<li>Per la voce i tempi più usati sono quarto, ottavo e ottavo puntato. Per il pre-delay 1/64 o 1/32.</li>
<li>Un delay perfettamente a tempo a volte si nasconde. Spostarlo di pochi millisecondi lo fa sentire.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Ff%2Ffb%2FRE201_Face.JPG%2F1920px-RE201_Face.JPG&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Ff%2Ffb%2FRE201_Face.JPG%2F1920px-RE201_Face.JPG&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Ff%2Ffb%2FRE201_Face.JPG%2F1920px-RE201_Face.JPG&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1050" alt="Roland Space Echo RE-201, delay a nastro con manopole di velocità e intensità" loading="lazy" decoding="async"><figcaption>Un Roland RE-201: sul nastro il tempo si cercava a orecchio con la manopola Repeat Rate. Oggi basta una divisione. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:RE201_Face.JPG" rel="noopener" target="_blank">Bdjames</a>, <a href="https://commons.wikimedia.org/wiki/Commons:Copyright_tags" rel="noopener" target="_blank">pubblico dominio</a>, via Wikimedia Commons</span></figcaption></figure>

Quasi tutti i plugin hanno il pulsante sync, quindi a cosa serve ancora una tabella? A tre cose: ai plugin e all’hardware che vogliono i millisecondi, al pre-delay del riverbero, che quasi mai ha il sync, e a capire cosa stai facendo quando il sync non basta.

## La tabella: BPM in millisecondi

Valori in millisecondi. Per una minima (1/2) moltiplica il quarto per due.

<!--grid-->

| BPM | 1/4 | 1/8 puntato | 1/8 | 1/8 terzina | 1/16 |
|---|---|---|---|---|---|
| **60** | 1000 | 750 | 500 | 333,3 | 250 |
| **65** | 923,1 | 692,3 | 461,5 | 307,7 | 230,8 |
| **70** | 857,1 | 642,9 | 428,6 | 285,7 | 214,3 |
| **75** | 800 | 600 | 400 | 266,7 | 200 |
| **80** | 750 | 562,5 | 375 | 250 | 187,5 |
| **85** | 705,9 | 529,4 | 352,9 | 235,3 | 176,5 |
| **90** | 666,7 | 500 | 333,3 | 222,2 | 166,7 |
| **95** | 631,6 | 473,7 | 315,8 | 210,5 | 157,9 |
| **100** | 600 | 450 | 300 | 200 | 150 |
| **105** | 571,4 | 428,6 | 285,7 | 190,5 | 142,9 |
| **110** | 545,5 | 409,1 | 272,7 | 181,8 | 136,4 |
| **115** | 521,7 | 391,3 | 260,9 | 173,9 | 130,4 |
| **120** | 500 | 375 | 250 | 166,7 | 125 |
| **122** | 491,8 | 368,9 | 245,9 | 163,9 | 123,0 |
| **124** | 483,9 | 362,9 | 241,9 | 161,3 | 121,0 |
| **126** | 476,2 | 357,1 | 238,1 | 158,7 | 119,0 |
| **128** | 468,8 | 351,6 | 234,4 | 156,2 | 117,2 |
| **130** | 461,5 | 346,2 | 230,8 | 153,8 | 115,4 |
| **132** | 454,5 | 340,9 | 227,3 | 151,5 | 113,6 |
| **135** | 444,4 | 333,3 | 222,2 | 148,1 | 111,1 |
| **138** | 434,8 | 326,1 | 217,4 | 144,9 | 108,7 |
| **140** | 428,6 | 321,4 | 214,3 | 142,9 | 107,1 |
| **145** | 413,8 | 310,3 | 206,9 | 137,9 | 103,4 |
| **150** | 400 | 300 | 200 | 133,3 | 100 |
| **160** | 375 | 281,2 | 187,5 | 125 | 93,8 |
| **170** | 352,9 | 264,7 | 176,5 | 117,6 | 88,2 |
| **174** | 344,8 | 258,6 | 172,4 | 114,9 | 86,2 |
| **180** | 333,3 | 250 | 166,7 | 111,1 | 83,3 |

Il tuo tempo non c’è, o vuoi anche le note puntate più lunghe? Il [calcolatore di delay e riverbero](/it/strumenti/calcolatore-delay-riverbero) fa il conto per qualsiasi BPM, e se non conosci il tempo del brano lo trova lo strumento [tonalità e BPM](/it/strumenti/trova-tonalita-bpm).

## Quale nota scegliere

| Tempo | Effetto | Dove funziona |
|---|---|---|
| 1/4 | eco chiaro, riempie le pause | voce pop e rap, fine frase |
| 1/8 | movimento, senza farsi notare | voce, chitarra ritmica, synth |
| 1/8 puntato | rimbalzo tra le note | arpeggi, chitarre pulite, lead |
| 1/8 terzina | dondolio, tensione | trap, dub, passaggi |
| 1/16 | raddoppio veloce | ad-lib, percussioni, effetti |

<blockquote class="pull">Il delay a tempo tiene il groove. Il delay leggermente fuori tempo si fa sentire. Servono entrambi.</blockquote>

## Pre-delay e code di riverbero a tempo

Il pre-delay separa la voce dalla sua coda; la coda deve finire prima di sporcare la battuta dopo. Se li leghi al BPM, il riverbero respira insieme al brano:

<!--grid-->

| BPM | Pre-delay 1/64 | Pre-delay 1/32 | Coda 1/2 battuta | Coda 1 battuta |
|---|---|---|---|---|
| **80** | 47 ms | 94 ms | 1,50 s | 3,00 s |
| **90** | 42 ms | 83 ms | 1,33 s | 2,67 s |
| **100** | 38 ms | 75 ms | 1,20 s | 2,40 s |
| **110** | 34 ms | 68 ms | 1,09 s | 2,18 s |
| **120** | 31 ms | 62 ms | 1,00 s | 2,00 s |
| **124** | 30 ms | 60 ms | 0,97 s | 1,94 s |
| **128** | 29 ms | 59 ms | 0,94 s | 1,88 s |
| **140** | 27 ms | 54 ms | 0,86 s | 1,71 s |
| **174** | 22 ms | 43 ms | 0,69 s | 1,38 s |

Il pre-delay da 1/64 va bene quasi sempre per la voce. Quello da 1/32 la stacca di più e funziona nei brani lenti. Per la coda parti da mezza battuta nelle strofe e da una battuta nei ritornelli. Il resto delle impostazioni è nella guida al [riverbero sulla voce](/it/articoli/riverbero-sulla-voce-impostazioni).

## Tre trucchi che la tabella non dice

**Sposta il delay di 5-15 ms.** Se l’eco cade esattamente sotto il rullante, sparisce. Un ottavo a 124 BPM vale 241,9 ms: prova 250. Resta nel groove ma si sente.

**Destra e sinistra diverse.** Un ottavo a sinistra e un ottavo puntato a destra aprono lo stereo senza toccare la voce. Controlla sempre in [mono](/it/strumenti/analizzatore-fase-stereo).

**Filtra i ritorni.** Passa-alto a 300 Hz e passa-basso a 5 kHz: l’eco sta dietro, le parole davanti.

## I millisecondi per il compressore

Gli stessi numeri servono per il release. Un compressore sul bus che torna a zero in un sedicesimo o in un ottavo si muove con il brano invece di trattenerlo. A 124 BPM un sedicesimo sono 121 ms: è un ottimo punto di partenza, poi si regola a orecchio come spiego in [attack e release del compressore](/it/articoli/attack-e-release-del-compressore).

## Domande frequenti

**Come si calcolano i millisecondi dai BPM?** Dividi 60.000 per i BPM e ottieni la durata di un quarto. Per l’ottavo dividi per due, per il sedicesimo per quattro.

**Quanti millisecondi sono 120 BPM?** Un quarto dura 500 ms, un ottavo 250, un ottavo puntato 375, un sedicesimo 125.

**Quanti millisecondi sono 90, 130 e 140 BPM?** Un quarto dura 666,7 ms a 90 BPM, 461,5 a 130 e 428,6 a 140. L’ottavo è sempre la metà.

**Meglio il sync o i millisecondi a mano?** Il sync per partire. I millisecondi quando vuoi un delay appena fuori griglia, quando usi hardware o quando devi impostare il pre-delay.

<div class="callout"><p><strong>Vuoi una voce con lo spazio giusto, a tempo e senza fango?</strong> Nel mix imposto delay e riverberi sul tuo brano, non da un preset.</p><a class="cta" href="/it/mix-e-mastering-online">Mix e mastering online</a></div>
