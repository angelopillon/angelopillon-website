---
slug: come-far-suonare-meglio-una-canzone-suno
title: "Come far suonare meglio una canzone fatta con Suno: stem, mix e mastering"
seo_title: "Come migliorare una canzone Suno: stem, mix e mastering"
description: "Perché i brani di Suno suonano piatti o metallici e come sistemarli: stem in WAV, pulizia, cassa e voce nuove, mix e mastering. Cosa si recupera e cosa no."
dek: "Suno ti dà un brano finito, non un brano finito bene. Ecco cosa si può sistemare davvero, in che ordine, e quali difetti restano anche dopo il miglior mastering."
date: 2026-12-23
category: mixing
tutorial: true
howto:
  time: PT2H
  tools: ["Suno Pro o Premier", "DAW", "EQ dinamico", "De-esser", "Saturazione o nastro", "Limiter true peak"]
order: 56
---

<div class="howto-meta"><span><b>Tempo</b>2-3 ore per brano</span><span><b>Livello</b>Intermedio</span><span><b>Serve</b>Un piano Suno che esporta stem e WAV, una DAW, i plugin di base</span></div>

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>Parti dagli stem in WAV, non dall’MP3: Suno separa un brano fino a 12 tracce con i piani Pro e Premier.</li>
<li>I difetti tipici sono quattro: alte metalliche, fango tra 200 e 400 Hz, basse deboli, dinamica piatta. I primi tre si riducono molto, il quarto si risolve.</li>
<li>La mossa che cambia di più il risultato è sostituire: cassa e sub nuovi, voce ricantata, uno strumento suonato davvero.</li>
<li>Il mastering da solo alza e bilancia, ma non toglie gli artefatti della voce.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F7%2F7b%2FSmall_Bedroom_Studio_%252846795883802%2529.jpg%2F1920px-Small_Bedroom_Studio_%252846795883802%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F7%2F7b%2FSmall_Bedroom_Studio_%252846795883802%2529.jpg%2F1920px-Small_Bedroom_Studio_%252846795883802%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F7%2F7b%2FSmall_Bedroom_Studio_%252846795883802%2529.jpg%2F1920px-Small_Bedroom_Studio_%252846795883802%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="915" alt="Home studio con laptop, controller e pianoforte digitale tra due casse monitor" loading="lazy" decoding="async"><figcaption>Dalla generazione al brano pubblicabile il lavoro si sposta qui: nella DAW, con le tracce separate. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Small_Bedroom_Studio_(46795883802).jpg" rel="noopener" target="_blank">Dejan Krsmanovic</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

Mi arrivano sempre più brani nati con l’AI, e la domanda è quasi sempre la stessa: «la canzone c’è, ma suona finta: si può sistemare?». Sì, in buona parte. Ma non con un limiter e basta. Un file di Suno è già un mix stereo compresso, con i suoi difetti stampati dentro: più lo spingi, più si sentono.

Il lavoro giusto è aprire il brano, sistemare quello che si può, sostituire quello che non si può, e solo alla fine fare il master.

## Perché un brano di Suno suona «AI»

Il modello genera un segnale audio che assomiglia a un mix, non un mix fatto di tracce. Da qui nascono i difetti che riconosci a orecchio:

| Difetto | Dove lo senti | Cosa fare | Quanto si recupera |
|---|---|---|---|
| Alte metalliche o «acquose» | piatti, voce, riverberi, 6-12 kHz | EQ dinamico o soppressore di risonanze, niente boost di aria | molto |
| Fango | 200-400 Hz, tra basso, tastiere e voce | taglio largo sugli stem, non sul master | quasi tutto |
| Basse deboli o confuse | cassa e basso fusi insieme | rifare la cassa e il sub | tutto, se li sostituisci |
| Voce con consonanti impastate | S, T e finali di parola | de-esser, automazione, ricantare i punti peggiori | in parte |
| Dinamica piatta | strofa e ritornello allo stesso livello | automazione e arrangiamento | tutto |
| Stereo instabile | ambienti che «girano» in cuffia | controllo in mono, basse al centro | in parte |

## Il procedimento, passo per passo

<ol class="steps-list">
<li><div><h3>Scegli la generazione giusta</h3><p>Prima di mixare genera più versioni e scegli in base alla voce, non all’arrangiamento. Le parti si rifanno, gli artefatti sulla voce quasi mai. Ascolta in cuffia le S e le code dei riverberi: se lì è pulita, è una buona base.</p></div></li>
<li><div><h3>Esporta gli stem in WAV</h3><p>Con i piani Pro e Premier la funzione Get Stems separa il brano fino a 12 tracce, e il download in WAV è incluso negli stessi piani. L’MP3 aggiunge un secondo strato di compressione sopra quello che stai cercando di togliere.</p></div></li>
<li><div><h3>Controlla che la somma torni</h3><p>Metti gli stem in una sessione alla frequenza di campionamento originale, tutti da zero, e confrontali con il brano intero allo stesso volume. Se in un punto manca qualcosa, usa il mix stereo come base e gli stem solo per rinforzare.</p></div></li>
<li><div><h3>Fissa il tempo</h3><p>I brani generati possono oscillare leggermente di tempo. Se devi aggiungere una cassa o un basso, crea una mappa del tempo che segue il brano. Stirare tutti gli stem per metterli in griglia aggiunge altri artefatti.</p></div></li>
<li><div><h3>Pulisci prima di abbellire</h3><p>Passa-alto su tutto quello che non è cassa o basso, taglio di 2-3 dB tra 200 e 400 Hz dove si accumula il fango, EQ dinamico sulle risonanze metalliche. È <a href="/it/articoli/eq-sottrattiva">EQ sottrattiva</a>, con la mano leggera: uno stem separato ha già dei buchi.</p></div></li>
<li><div><h3>Sostituisci quello che conta</h3><p>Cassa, sub e voce principale sono le tre cose che chi ascolta sente di più. Una cassa vera, <a href="/it/articoli/accordare-kick-808">accordata sul brano</a>, un sub sintetizzato pulito e una voce ricantata trasformano il pezzo più di qualsiasi plugin.</p></div></li>
<li><div><h3>Metti tutto nella stessa stanza</h3><p>Gli stem arrivano con riverberi diversi stampati dentro. Un solo riverbero corto in mandata su tutto, molto basso, incolla le parti. Poi un po’ di <a href="/it/articoli/saturazione-mix-master">saturazione</a> o nastro sul bus: le armoniche riempiono quello che la separazione ha tolto.</p></div></li>
<li><div><h3>Fai il master per ultimo</h3><p>Bilanciamento, compressione leggera, limiter con ceiling tra −0,3 e −0,2 dBTP. Il livello dipende dal genere, come per qualsiasi altro brano. Controlla il risultato con il <a href="/it/strumenti/misuratore-lufs">misuratore LUFS</a>, in mono e sull’altoparlante del telefono.</p></div></li>
</ol>

<blockquote class="pull">Un limiter su un brano generato rende più forti anche gli artefatti. Prima si toglie, poi si alza.</blockquote>

## Perché gli stem di Suno suonano male da soli

Non sono le tracce originali di una registrazione: sono ricavati separando un segnale che era già mescolato. In solo senti buchi, code tagliate e un po’ di voce dentro la batteria. È normale. Quello che conta è come suonano insieme.

Per questo la regola è lavorare sempre nel contesto del brano, con interventi piccoli. Se uno stem in solo ti sembra rotto ma nel mix funziona, lascialo stare.

## Quanto cambia, onestamente

**Con il solo mastering** ottieni un brano più bilanciato, al livello giusto, che regge accanto agli altri in playlist. Le alte metalliche si attenuano, la voce resta quella.

**Con lo stem mastering** puoi trattare voce, basse e batteria separatamente: è il salto più conveniente se la generazione è buona. Spiego come funziona in [stem mastering: cos’è e quando conviene](/it/articoli/stem-mastering-cos-e).

**Con un mix vero e parti sostituite** il brano smette di sembrare generato. È anche il lavoro che lo rende più tuo, e questo oggi conta: alcune piattaforme trattano in modo diverso la musica interamente fatta dall’AI. Ne parlo in [musica fatta con l’AI: Tidal e YouTube](/it/articoli/musica-ai-streaming-tidal-youtube).

## Prima di pubblicare: i diritti

Con il piano gratuito il brano è per uso non commerciale. I diritti d’uso commerciale arrivano con i piani a pagamento, per i brani creati mentre sei abbonato. Le condizioni cambiano spesso: controlla i termini nel giorno in cui esporti, e conserva la sessione con le parti che hai suonato o cantato tu.

## Domande frequenti

**Il mastering toglie il suono metallico di Suno?** Lo riduce, non lo elimina. L’EQ dinamico tra 6 e 12 kHz attenua le risonanze, ma sulla voce gli artefatti restano: lì serve lavorare sullo stem o ricantare.

**Meglio esportare il brano intero o gli stem?** Gli stem in WAV, più il brano intero come riferimento. Se hai solo il file stereo si può comunque fare un buon mastering, con meno margine.

**Perché gli stem non vanno a tempo nella DAW?** Perché il brano non è stato generato su una griglia fissa. Crea una mappa del tempo a partire dalla batteria, invece di spostare o stirare le tracce.

**A quanti LUFS deve stare il master di un brano Suno?** Allo stesso livello di un brano del tuo genere fatto in studio. Non esiste un valore speciale per la musica AI: vedi [quanto forte deve essere il master](/it/articoli/quanto-forte-deve-essere-il-master).

<div class="callout"><p><strong>Hai un brano nato con Suno o Udio e vuoi portarlo a livello da uscita?</strong> Lavoro sugli stem con una catena analogica vera: basse rifatte, alte morbide, voce davanti.</p><a class="cta" href="/it/stem-mastering">Stem mastering</a></div>

## Fonti

- [Suno Help, come ottenere gli stem](https://help.suno.com/en/articles/13925185)
- [Suno, separazione degli stem: modalità e piani](https://suno.com/stem-separation)
- [Suno, separazione della voce e diritti d’uso per piano](https://suno.com/tools/vocal-remover)
