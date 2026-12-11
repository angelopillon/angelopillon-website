---
slug: clipper-o-limiter
group: clipper-vs-limiter
title: "Clipper o limiter? Come ottenere volume senza uccidere l’impatto"
seo_title: "Clipper o limiter nel mix e nel mastering"
description: "Un clipper taglia i picchi all’istante e aggiunge armoniche, un limiter li abbassa con attacco e rilascio. Come suonano, dove va ciascuno e come combinarli per un master forte che colpisce ancora."
dek: "I clipper sono tornati di moda, e non per caso. Usati bene permettono a un master di salire senza il pompaggio di un limiter spinto troppo. Usati male trasformano un mix in friggitoria."
date: 2026-11-07
category: mastering
order: 48
---

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>Un clipper taglia all’istante ogni campione sopra la soglia, senza attacco né rilascio: mantiene l’impatto ma aggiunge distorsione armonica.</li>
<li>Un limiter abbassa il livello con il lookahead e un tempo di rilascio: è più pulito, ma spinto forte pompa e ammorbidisce i transienti.</li>
<li>Il meglio dei due: un clipper rade i picchi più brevi di uno o due decibel, poi un limiter true peak chiude il lavoro con un tetto tra −0,3 e −0,2 dBTP.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fb1%2FAvalon_Design_AD2055_Equalizer%252C_AD2044_Opto-Compressor%252C_Neve_33609J_Stereo_Limiter_Compressor%252C_Avex_Honolulu_Studios.jpg%2F1920px-Avalon_Design_AD2055_Equalizer%252C_AD2044_Opto-Compressor%252C_Neve_33609J_Stereo_Limiter_Compressor%252C_Avex_Honolulu_Studios.jpg&amp;w=1400&amp;q=82" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fb1%2FAvalon_Design_AD2055_Equalizer%252C_AD2044_Opto-Compressor%252C_Neve_33609J_Stereo_Limiter_Compressor%252C_Avex_Honolulu_Studios.jpg%2F1920px-Avalon_Design_AD2055_Equalizer%252C_AD2044_Opto-Compressor%252C_Neve_33609J_Stereo_Limiter_Compressor%252C_Avex_Honolulu_Studios.jpg&amp;w=800&amp;q=82 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fb1%2FAvalon_Design_AD2055_Equalizer%252C_AD2044_Opto-Compressor%252C_Neve_33609J_Stereo_Limiter_Compressor%252C_Avex_Honolulu_Studios.jpg%2F1920px-Avalon_Design_AD2055_Equalizer%252C_AD2044_Opto-Compressor%252C_Neve_33609J_Stereo_Limiter_Compressor%252C_Avex_Honolulu_Studios.jpg&amp;w=1400&amp;q=82 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Rack con un equalizzatore Avalon, un compressore ottico e un compressore limiter Neve 33609" loading="lazy" decoding="async"><figcaption>I limiter hardware come il Neve 33609 reagiscono con un tempo di rilascio; un clipper no. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Avalon_Design_AD2055_Equalizer,_AD2044_Opto-Compressor,_Neve_33609J_Stereo_Limiter_Compressor,_Avex_Honolulu_Studios.jpg" rel="noopener" target="_blank">Justin De La Ornellas</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

La batteria è la cosa più difficile da rendere forte. Un colpo di rullante è un picco che dura pochi millisecondi e porta pochissima energia, ma fissa il tetto per tutto il resto. Come gestisci quei picchi decide se un master forte colpisce ancora o suona solo denso.

## Cosa fa un clipper

Il clipper è il processore di dinamica più semplice: tutto ciò che supera la soglia viene tagliato. Non c’è attacco né rilascio, quindi la riduzione avviene sul campione e sparisce al campione dopo. La forma d’onda del rullante resta quella, manca solo la punta.

Il prezzo è la distorsione. Tagliare la cima di una forma d’onda crea nuove armoniche. Sui picchi brevissimi non le senti come distorsione ma come un po’ di grinta in più. Sui suoni lunghi, come basso, voce o synth sostenuti, le senti subito come friggere.

Il **clipping duro** taglia piatto; il **clipping morbido** arrotonda lo spigolo e suona più liscio. I buoni clipper usano il sovracampionamento per evitare che le nuove armoniche ricadano come aliasing.

## Cosa fa un limiter

Un limiter è un compressore velocissimo con rapporto infinito. Vede arrivare i picchi grazie al lookahead, abbassa tutto il segnale poco prima e lo lascia risalire con un tempo di rilascio. Distorce molto meno, ma quando lavora tanto può pompare, e ammorbidisce i transienti perché abbassa l’attacco del rullante insieme a tutto il resto.

## Come combinarli

L’ordine che funziona per me nel mastering:

1. **Prima il clipper, con delicatezza.** Uno o due decibel di riduzione, solo sui picchi più veloci. Se lo senti lavorare su voce o basso, torna indietro.
2. **Per ultimo il limiter true peak.** Pochi decibel al massimo, con il tetto tra **−0,3 e −0,2 dBTP**. Il clipper può creare picchi tra i campioni, e il limiter true peak li cattura, come spiego in [true peak e il mito dei −1 dBTP](/it/articoli/true-peak-1-dbtp).
3. **Confronta allo stesso volume.** Più forte sembra sempre meglio. Allinea i livelli prima di giudicare, come nel [confronto A/B con una reference](/it/strumenti/confronto-ab-reference).

Nel mix, un clipper sul bus della batteria o sui singoli colpi fa lo stesso lavoro prima e lascia meno lavoro al master.

## Quando non usare il clipper

Musica acustica, jazz, classica e tutto ciò in cui la dinamica è il punto: qui il limiter da solo, usato leggero, è la scelta giusta. E non mettere mai un clipper sul master di un mix che mandi al mastering; lascia i picchi intorno a −6 dBFS, come spiego in [il limiter nel mastering](/it/articoli/limiter-mastering).

<blockquote class="pull">Il clipper toglie i picchi più appuntiti, il limiter tiene il tetto. Nessuno dei due deve mai diventare il suono.</blockquote>

<div class="callout">Vuoi un master forte che colpisca ancora? È proprio l’equilibrio su cui lavoro. <a class="cta" href="/it/#contact">Scrivimi</a></div>

## Domande frequenti

**Il clipping è sbagliato?** Gli over digitali in uscita sono sbagliati. Un clipper usato di proposito, uno o due decibel su picchi brevi, è uno strumento standard.

**Clipper prima o dopo il limiter?** Prima. Il limiter, con un tetto true peak, deve essere l’ultimo processore della catena.

**Quanto clipping è troppo?** Quando lo senti sui suoni sostenuti come voce e basso, è troppo.
