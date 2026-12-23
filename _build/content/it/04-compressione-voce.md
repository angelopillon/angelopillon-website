---
slug: compressione-voce
title: "Compressione della voce: tutorial con due compressori in serie"
h1: "Comprimere la voce in modo naturale, passo passo"
seo_title: "Compressione della voce: tutorial passo passo"
description: "Come comprimere la voce nel mix: clip gain, un compressore veloce sui picchi, uno ottico per la coesione, de-esser e automazione. Con valori di partenza pratici."
dek: "Un solo compressore che fa tutto il lavoro si sente. Due che ne fanno metà ciascuno no. Ecco la catena da cui parto quasi sempre."
date: 2025-10-18
category: tutorial
tutorial: true
howto:
  time: PT40M
  tools: ["DAW", "Equalizzatore", "Compressore veloce stile FET o VCA", "Compressore ottico", "De-esser"]
order: 4
updated: 2026-12-06
---

<div class="howto-meta"><span><b>Tempo</b>40 minuti su una voce</span><span><b>Livello</b>Intermedio</span><span><b>Serve</b>Un EQ, un compressore veloce, uno ottico e un de-esser</span></div>

La voce è l’elemento più dinamico di quasi ogni brano. Tra un sussurro e una nota piena possono passare più di 20 dB, e anche un rap molto regolare ha consonanti dure e parole che scappano. Il compito della compressione è far arrivare ogni parola all’ascoltatore, senza che si senta il lavoro.

Il segreto non è il compressore giusto, ma la divisione del lavoro: prima si livella a mano, poi un compressore veloce prende i picchi, poi uno lento dà coesione. Ognuno lavora poco, e il risultato suona naturale.

## La catena, passo per passo

<ol class="steps-list">
<li><div><h3>Livella con il clip gain prima di tutto</h3><p>Ascolta la traccia e abbassa con il clip gain le frasi o le sillabe che saltano fuori, alza quelle che spariscono. Bastano pochi minuti. Il compressore lavora molto meglio se riceve un segnale già regolare, invece di passare da 0 a 12 dB di riduzione nella stessa frase.</p></div></li>
<li><div><h3>Pulisci con un filtro passa-alto e un EQ sottrattivo</h3><p>Un passa-alto tra 70 e 100 Hz per le voci maschili, tra 100 e 150 Hz per quelle femminili, toglie rimbombi e rumori di manipolazione che farebbero reagire il compressore a vuoto. Controlla di non assottigliare la voce. Se suona «scatolata», un taglio stretto tra 250 e 500 Hz di solito basta.</p></div></li>
<li><div><h3>Primo compressore: veloce, solo sui picchi</h3><p>Un compressore stile FET o VCA con ratio tra 4:1 e 8:1, attacco rapido (sotto il millisecondo su un FET tipo 1176, tra 1 e 5 ms su un VCA) e rilascio tra 50 e 100 ms. Regola la soglia perché lavori solo sulle parti più forti, con 3–6 dB di riduzione sui picchi e quasi niente sul resto.</p></div></li>
<li><div><h3>Secondo compressore: lento, ottico, costante</h3><p>Un compressore ottico, o uno impostato con ratio tra 2:1 e 3:1, attacco intorno ai 10 ms e rilascio lento o dipendente dal programma. Deve muoversi poco ma sempre: 2–3 dB di riduzione costante. È lui che rende la voce stabile e «davanti», senza schiacciarla.</p></div></li>
<li><div><h3>De-esser dopo la compressione</h3><p>La compressione alza le sibilanti, quindi il de-esser va dopo. Cerca la frequenza delle «s» tra 5 e 8 kHz (su alcune voci tra 4 e 10 kHz) e punta a 2–4 dB di riduzione solo sulle sibilanti. Ascolta in contesto: una voce troppo de-essata sembra sdentata.</p></div></li>
<li><div><h3>EQ di colore, dopo la dinamica</h3><p>Ora puoi aggiungere: un po’ di presenza tra 2 e 5 kHz, un’aria morbida sopra i 10 kHz, calore tra 150 e 250 Hz se manca corpo. Movimenti piccoli, da 1 a 3 dB. Se devi alzare molto, il problema è prima, nella registrazione o nel taglio sottrattivo.</p></div></li>
<li><div><h3>Compressione parallela, se serve densità</h3><p>Manda la voce a un bus con un compressore aggressivo (10 dB di riduzione o più, attacco veloce) e miscelalo sotto la voce principale, di solito tra il 10 e il 20%. Aggiunge corpo e presenza senza togliere dinamica. Non serve sempre: nelle ballad spesso è di troppo.</p></div></li>
<li><div><h3>Automazione: l’ultimo dB lo dai tu</h3><p>Nessun compressore ascolta il testo. Dopo la catena, automatizza il volume delle parole che si perdono e delle code che calano. Sono spesso spostamenti di un dB, ma fanno la differenza tra una voce compressa e una voce che parla all’ascoltatore.</p></div></li>
<li><div><h3>Confronta a pari volume e a volume basso</h3><p>Metti in bypass l’intera catena regolando l’uscita perché il volume percepito sia uguale: solo così capisci se hai migliorato la voce o l’hai solo alzata. Poi ascolta il mix a volume molto basso. Se capisci ogni parola senza sforzo, la compressione funziona.</p></div></li>
</ol>

## I valori di partenza in una tabella

| Stadio | Ratio | Attacco | Rilascio | Riduzione |
|---|---|---|---|---|
| Primo compressore, veloce | 4:1 – 8:1 | da meno di 1 a 5 ms | 50 – 100 ms | 3 – 6 dB sui picchi |
| Secondo compressore, ottico | 2:1 – 3:1 | circa 10 ms | lento o dipendente dal programma | 2 – 3 dB costanti |
| De-esser | — | rapido | rapido | 2 – 4 dB sulle sibilanti |
| Bus parallelo | 4:1 o più | rapido | medio | 10 dB o più, miscelato basso |

Puoi anche invertire i primi due stadi, prima l’ottico e poi il veloce: è l’ordine che uso spesso nel pop e nell’R&B, dove voglio che il compressore lento modelli la voce e quello veloce prenda solo gli ultimi picchi. Funzionano entrambi: conta che ognuno lavori poco.

Sono punti di partenza, non ricette. Una voce soul con grandi salti dinamici chiede un primo stadio più deciso; un parlato rap già regolare a volte non ha bisogno del secondo.

<blockquote class="pull">Due compressori che lavorano poco suonano meglio di uno che lavora tanto. E l’ultimo dB lo danno sempre le automazioni.</blockquote>

## Rap e trap: cosa cambia

Nel rap la voce è il ritmo del brano: deve stare sempre allo stesso livello sopra il beat. Qui spingo di più su entrambi gli stadi e quasi sempre uso il parallelo. Gli ad-lib vanno compressi ancora di più e tenuti più bassi e più stretti della voce principale. Se usi Auto-Tune come effetto, ne parlo in dettaglio nell’articolo sul [mix della voce rap e trap](/it/articoli/voce-rap-trap-autotune).

## Segnali che stai comprimendo troppo

- I respiri diventano forti quanto le parole.
- Le sibilanti crescono anche con il de-esser attivo.
- Si sentono rumori di bocca che prima non c’erano.
- La voce sembra incollata a un volume fisso e perde intenzione: le strofe intime suonano forti quanto il ritornello.

Se succede, torna indietro di uno stadio e riduci la soglia, oppure fai lavorare di più il clip gain.

Per dare ancora più densità alla voce senza schiacciarla, aggiungi un bus in [compressione parallela](/it/articoli/compressione-parallela). E prima della compressione viene l’intonazione: ecco come [intonare la voce con Melodyne](/it/articoli/intonare-la-voce-con-melodyne) senza farla suonare robotica.

Per vedere la compressione dentro una catena completa c’è [mixare la voce su un beat](/it/articoli/mixare-la-voce-su-un-beat).

<div class="callout"><p><strong>La voce è il centro del brano.</strong> Mix e master da $125, con l’intonazione compresa: timing, dinamica ed effetti curati sulla tua voce.</p><a class="cta" href="/it/#contact">Inizia un progetto</a></div>
