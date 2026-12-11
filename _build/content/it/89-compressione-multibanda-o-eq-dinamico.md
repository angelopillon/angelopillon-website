---
slug: compressione-multibanda-o-eq-dinamico
group: multibanda-vs-eq-dinamico
title: "Compressione multibanda o EQ dinamico? Quando usare l’uno o l’altro"
seo_title: "Compressione multibanda o EQ dinamico nel mix e nel mastering"
description: "Entrambi controllano una sola parte dello spettro e solo quando diventa troppo forte. In cosa differiscono compressore multibanda ed EQ dinamico, quale scegliere per voci aspre, basse rimbombanti, risonanze e mastering, e come evitare gli effetti collaterali classici."
dek: "Risolvono lo stesso tipo di problema da due angolazioni diverse. Scegliere quello giusto fa la differenza tra un intervento chirurgico e un mix che perde colore."
date: 2026-10-26
category: mastering
order: 54
---

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>Un compressore multibanda divide il segnale in bande larghe con dei crossover e comprime ogni banda separatamente.</li>
<li>Un EQ dinamico applica una campana o uno shelf che tagliano o alzano solo quando quella frequenza supera una soglia, senza dividere il segnale.</li>
<li>EQ dinamico per problemi stretti e precisi come risonanze e sillabe aspre; multibanda per un controllo ampio dell’equilibrio tra basse, medie e alte.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F6%2F62%2FTube-Tech_SMC_2B_Stereo_Multiband_Compressor_%2526_CL_1B_Opto_Compressor%252C_right_half%252C_Outboard_racks_2-4%252C_PatchWerk_Recording_Studios%252C_2007.jpg%2F1920px-Tube-Tech_SMC_2B_Stereo_Multiband_Compressor_%2526_CL_1B_Opto_Compressor%252C_right_half%252C_Outboard_racks_2-4%252C_PatchWerk_Recording_Studios%252C_2007.jpg&amp;w=1400&amp;q=82" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F6%2F62%2FTube-Tech_SMC_2B_Stereo_Multiband_Compressor_%2526_CL_1B_Opto_Compressor%252C_right_half%252C_Outboard_racks_2-4%252C_PatchWerk_Recording_Studios%252C_2007.jpg%2F1920px-Tube-Tech_SMC_2B_Stereo_Multiband_Compressor_%2526_CL_1B_Opto_Compressor%252C_right_half%252C_Outboard_racks_2-4%252C_PatchWerk_Recording_Studios%252C_2007.jpg&amp;w=800&amp;q=82 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F6%2F62%2FTube-Tech_SMC_2B_Stereo_Multiband_Compressor_%2526_CL_1B_Opto_Compressor%252C_right_half%252C_Outboard_racks_2-4%252C_PatchWerk_Recording_Studios%252C_2007.jpg%2F1920px-Tube-Tech_SMC_2B_Stereo_Multiband_Compressor_%2526_CL_1B_Opto_Compressor%252C_right_half%252C_Outboard_racks_2-4%252C_PatchWerk_Recording_Studios%252C_2007.jpg&amp;w=1400&amp;q=82 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Processori hardware Tube-Tech in un rack da mastering" loading="lazy" decoding="async"><figcaption>Nel mastering ogni intervento per banda deve restare musicale: la correzione non deve mai sentirsi come un effetto. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Tube-Tech_SMC_2B_Stereo_Multiband_Compressor_%26_CL_1B_Opto_Compressor,_right_half,_Outboard_racks_2-4,_PatchWerk_Recording_Studios,_2007.jpg" rel="noopener" target="_blank">Jon Gos</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

“Le basse rimbombano solo su alcune note.” “La voce diventa aspra solo quando spinge.” “I piatti vanno bene nella strofa e sono troppi nel ritornello.” Un EQ statico non può risolvere nessuno di questi casi senza rovinare i momenti in cui il problema non c’è. Qui entra in gioco l’elaborazione dinamica per frequenza.

## Compressione multibanda

Un compressore multibanda usa filtri di crossover per dividere il segnale in bande, di solito da tre a cinque, per esempio basse, medio-basse, medio-alte e alte. Ogni banda ha il suo compressore con soglia, rapporto, attack e release.

**Punti di forza:** controllo ampio. Può tenere ferme le basse per tutta una canzone o domare i piatti solo nelle parti forti.

**Punti deboli:** i crossover possono cambiare la fase intorno alle loro frequenze, e comprimere un’intera banda può farla suonare più piccola o farla pompare. Nel mastering, tanto lavoro multibanda spesso significa che il mix va sistemato alla fonte.

## EQ dinamico

Un EQ dinamico sembra un EQ normale, ma ogni banda può muoversi solo quando il segnale in quella zona supera una soglia. Una campana a 3 kHz con un Q moderato può tagliare 3 dB sulle sillabe aspre e non fare nulla su quelle morbide.

**Punti di forza:** precisione. Risonanze strette, una singola nota di basso che rimbomba, una frequenza che fischia in una ripresa ambientale. Il resto dello spettro resta intatto.

**Punti deboli:** su problemi molto ampi può suonare meno naturale di una banda multibanda ben regolata, e troppe bande dinamiche insieme diventano difficili da giudicare.

## Quale, per cosa

| Problema | La mia prima scelta |
|---|---|
| Voce aspra sulle note forti | EQ dinamico, campana tra 2 e 5 kHz |
| Sibilanti | de-esser o EQ dinamico; vedi [il de-esser](/it/articoli/de-esser-sibilanti) |
| Una sola nota di basso che rimbomba | EQ dinamico, campana stretta |
| Basse che cambiano lungo la canzone | multibanda, solo banda bassa |
| Piatti troppo forti nei ritornelli | multibanda o shelf dinamico sulle alte |
| Risonanze che si spostano | soppressori di risonanze; vedi [Quance o soothe3](/it/articoli/quance-vs-soothe3) |

## Sul master

Sul master uso l’EQ dinamico molto più spesso del multibanda: una o due bande, delicate, dove il problema c’è davvero. Se un master ha bisogno di tanto multibanda, di solito chiedo prima una modifica al mix. Confronta sempre allo stesso volume e controlla il risultato con il [misuratore di loudness](/it/strumenti/misuratore-lufs), perché i tagli dinamici possono cambiare il livello integrato.

<blockquote class="pull">L’EQ dinamico è un bisturi, la compressione multibanda è una mano sull’equilibrio. La maggior parte dei problemi chiede il bisturi.</blockquote>

<div class="callout">Un mix con problemi che compaiono solo in alcune sezioni è esattamente ciò a cui serve il mastering. Mandamelo. <a class="cta" href="/it/#contact">Scrivimi</a></div>

## Domande frequenti

**Un EQ dinamico può sostituire un de-esser?** Spesso sì, con una campana o uno shelf alto sulla zona delle sibilanti e un attack veloce.

**I compressori multibanda rovinano il mix?** Non se usati leggeri. Sono le impostazioni pesanti con release veloce su ogni banda a creare pompaggio e risultati spenti.
