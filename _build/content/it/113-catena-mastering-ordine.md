---
slug: catena-mastering-ordine
title: "Catena di mastering: l’ordine dei processori, spiegato da un fonico di mastering"
seo_title: "Catena di mastering: l’ordine giusto dei processori"
description: "L’ordine dei processori in una catena di mastering: EQ correttivo, compressione, EQ di tono, saturazione, immagine stereo, clipper e limiter, dither. Con la catena ibrida che uso e i valori di partenza."
dek: "Nel mastering ogni processore lavora sul brano intero, quindi l’ordine conta ancora più che nel mix. Ecco la catena tipica, anello per anello, e come la costruisco nel mio studio."
date: 2026-12-15
category: mastering
tutorial: true
howto:
  time: PT60M
  tools: ["DAW o editor di mastering", "EQ con modalità mid/side", "Compressore bus", "Saturatore o emulazione a nastro", "Limiter true peak", "Misuratore LUFS"]
order: 52
---

<div class="howto-meta"><span><b>Tempo</b>Un’ora per brano</span><span><b>Livello</b>Avanzato</span><span><b>Serve</b>Un EQ mid/side, un compressore bus, un saturatore, un limiter true peak e un misuratore LUFS</span></div>

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>L’ordine tipico: EQ correttivo, compressione, EQ di tono, saturazione, immagine stereo, clipper e limiter, dither. La misura di loudness e true peak chiude la catena.</li>
<li>Prima si correggono i problemi, poi si dà coesione, poi colore e densità; il limiter arriva per ultimo e porta il livello senza cambiare il suono.</li>
<li>Nel mastering i movimenti sono piccoli: 1–2 dB di compressione, EQ da mezzo dB a un dB e mezzo, pochi dB di limitazione.</li>
<li>Il mio tetto di true peak è −0,3/−0,2 dBTP con un limiter true peak e oversampling; la loudness la decide il genere, non un numero fisso.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fd%2Fde%2FManley_%2528AES_124%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fd%2Fde%2FManley_%2528AES_124%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fd%2Fde%2FManley_%2528AES_124%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1446" alt="Rack di processori Manley per il mastering con equalizzatore Massive Passive e compressore Variable Mu" loading="lazy" decoding="async"><figcaption>Una catena Manley in rack: commutatore Backbone, equalizzatore della famiglia Massive Passive, limiter SLAM! e Variable Mu. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Manley_(AES_124).jpg" rel="noopener" target="_blank">Hens Zimmerman</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

Nel mix ogni processore lavora su una traccia. Nel mastering ogni processore lavora su tutto il brano: un dB di EQ cambia la cassa, la voce e i piatti insieme, e un compressore che reagisce alle basse muove anche le chitarre. Per questo l’ordine della catena conta più che in qualsiasi altro punto della produzione.

Non esiste un ordine unico valido per ogni disco, ma esiste una logica: **prima si correggono i problemi, poi si dà coesione, poi colore e densità, e solo alla fine si porta il livello**. Il limiter è l’ultimo anello, e non deve mai fare il lavoro degli altri.

## La catena in una tabella

| # | Processore | Scopo | Quanto, di solito |
|---|---|---|---|
| 1 | EQ correttivo | risonanze, rimbombi, basse in mono | tagli stretti di 1–2 dB, solo dove serve |
| 2 | Compressione | coesione, controllo della dinamica | rapporto 1,5–2:1, 1–2 dB di riduzione |
| 3 | EQ di tono | bilanciamento generale | scaffali larghi da 0,5 a 1,5 dB |
| 4 | Saturazione o nastro | densità, armoniche, colla | quanto basta per sentirlo solo in bypass |
| 5 | Immagine stereo | larghezza, solo se serve | movimenti minimi, controllando il mono |
| 6 | Clipper e limiter | livello finale e true peak | 1–2 dB al clipper, 2–4 dB sui picchi al limiter |
| 7 | Dither | riduzione della risoluzione | solo quando si scende di bit |

## La catena, passo per passo

<ol class="steps-list">
<li><div><h3>Ascolta e scegli le reference</h3><p>Prima di inserire un processore, ascolta il mix intero su più impianti e scegli due o tre reference del genere, già masterizzate. Le confronti sempre a pari loudness, altrimenti vince il brano più forte: il <a href="/it/strumenti/confronto-ab-reference">confronto A/B del sito</a> lo fa in automatico. Tutto il metodo è nell’articolo sulle <a href="/it/articoli/tracce-di-riferimento">tracce di riferimento</a>.</p></div></li>
<li><div><h3>Correggi con l’EQ</h3><p>Il primo anello toglie i problemi: una risonanza nelle medie, un rimbombo tra 100 e 200 Hz, sibilanti che pungono. Tagli stretti e piccoli, mai più di quanto serve. Qui uso spesso il mid/side: le basse sotto i 100–120 Hz al centro rendono il brano più solido e più sicuro in mono. Ne parlo nell’articolo sull’<a href="/it/articoli/eq-mid-side-mastering">EQ mid/side nel mastering</a>.</p></div></li>
<li><div><h3>Dai coesione con la compressione</h3><p>Un compressore bus con rapporto basso, 1,5 o 2:1, attacco tra 10 e 30 ms per lasciare passare i transienti e rilascio automatico o a tempo con il brano. Bastano 1–2 dB di riduzione sui passaggi più forti: il brano si stringe e respira insieme. Se un solo intervallo di frequenze è il problema, meglio un EQ dinamico di un multibanda: le differenze sono in <a href="/it/articoli/compressione-multibanda-o-eq-dinamico">multibanda o EQ dinamico</a>.</p></div></li>
<li><div><h3>Bilancia con l’EQ di tono</h3><p>Ora si lavora sul colore generale, con curve larghe: un po’ di peso sotto, un po’ d’aria sopra, una piccola correzione di presenza. Gli EQ passivi in stile Pultec sono perfetti, perché i loro scaffali sono ampi e musicali. Da mezzo dB a un dB e mezzo: nel mastering un dB è tanto. Il gesto più famoso è il <a href="/it/articoli/trucco-pultec-basse-frequenze">trucco del Pultec sulle basse</a>.</p></div></li>
<li><div><h3>Aggiungi densità con saturazione o nastro</h3><p>Un nastro o un saturatore leggero aggiungono armoniche, arrotondano i transienti più duri e rendono le basse più dense. La dose giusta si sente quando togli il processore, non quando lo inserisci. Più dettagli nell’articolo sulla <a href="/it/articoli/saturazione-mix-master">saturazione nel mix e nel master</a>.</p></div></li>
<li><div><h3>Allarga solo se serve</h3><p>Se il mix è già ben aperto, l’immagine stereo non si tocca. Se è stretto, un allargamento leggero delle medie e delle alte, mai delle basse. Ogni volta controlla il mono: un master largo che in mono perde la voce è un master sbagliato. Il metodo è in <a href="/it/articoli/allargare-lo-stereo-senza-problemi-di-fase">allargare lo stereo senza problemi di fase</a>.</p></div></li>
<li><div><h3>Porta il livello con clipper e limiter</h3><p>Un clipper leggero può togliere 1–2 dB di picchi molto brevi prima del limiter, che lavora meglio e pompa meno. Poi il limiter, in modalità true peak e con oversampling, con il tetto a −0,3/−0,2 dBTP: con un limiter true peak fatto bene l’overshoot dei codec è molto più piccolo di un dB, e un tetto a −1 dBTP regala volume senza motivo. Ne parlo in <a href="/it/articoli/clipper-o-limiter">clipper o limiter</a>, nel tutorial sul <a href="/it/articoli/limiter-mastering">limiter</a> e nell’articolo sul <a href="/it/articoli/true-peak-1-dbtp">true peak</a>.</p></div></li>
<li><div><h3>Applica il dither e misura</h3><p>Il dither va solo quando si riduce la risoluzione, per esempio da 32 bit a 24 o 16, ed è sempre l’ultimo processore. Poi misura: loudness integrata, short-term, LRA e true peak, con il <a href="/it/strumenti/misuratore-lufs">misuratore LUFS del sito</a> o il tuo. Infine riascolta tutto il brano a pari volume con le reference, su più impianti.</p></div></li>
</ol>

<blockquote class="pull">Il limiter porta il livello. Se deve anche dare colla, densità e brillantezza, qualcosa prima di lui non ha fatto il suo lavoro.</blockquote>

## La mia catena ibrida

Nel mio studio la catena è ibrida: una parte analogica, una parte digitale. Ogni macchina ha un ruolo preciso.

- **SSL Fusion**: colla e profondità, il primo passo per far suonare il mix come un disco.
- **API 2500**: compressione bus e punch, per un brano che spinge senza schiacciarsi.
- **Macchina a nastro**: armoniche e densità delle basse.
- **Pultec**: modellazione del tono, larga e musicale.

In digitale lavoro con UAD, FabFilter, Waves e Ozone 12, per le correzioni chirurgiche, il mid/side, la limitazione e la misura. L’ordine cambia da brano a brano, ma la logica resta quella della tabella: i problemi si risolvono prima, il limiter digitale chiude la catena. Se vuoi capire cosa fa davvero ogni macchina, c’è l’articolo sul [mastering analogico](/it/articoli/mastering-analogico).

<figure class="fig-web"><img src="/assets/img/studio-2-1400.webp" srcset="/assets/img/studio-2-900.webp 900w, /assets/img/studio-2-1400.webp 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Angelo Pillon regola la catena analogica nel suo studio di mix e mastering" width="1400" height="840" loading="lazy" decoding="async"><figcaption>Nel mio studio, sulla catena analogica: ogni manopola si muove di poco, ma su tutto il brano.</figcaption></figure>

## Quando l’ordine cambia

**Saturazione prima della compressione.** Se voglio che il compressore «incolli» anche le armoniche aggiunte, il nastro va prima. Il suono diventa più compatto e meno aperto: lo faccio sui generi più aggressivi.

**EQ di tono prima della compressione.** Un boost prima del compressore lo fa reagire di più a quella zona. Utile quando voglio che la compressione segua la cassa o la voce, rischioso se il boost è sulle basse.

**Mid/side prima di tutto.** Se il mix ha molto sub ai lati, lo porto al centro all’inizio: un compressore che reagisce a basse fuori fase lavora male per tutto il resto della catena.

**Nessuna compressione.** Alcuni mix sono già compatti: comprimerli ancora toglie vita. Un buon mastering sa anche quando non inserire un processore.

## Quanto forte deve essere il master

La loudness finale dipende dal genere e da dove andrà il brano. Per la musica elettronica da club i miei riferimenti stanno tra −7 e −9 LUFS integrati, a seconda del progetto; per pop acustico, jazz o musica più dinamica molto meno. Le piattaforme di streaming normalizzano il volume, quindi un master più forte non suona più forte su Spotify, ma può suonare più denso o più schiacciato. Ne parlo in [quanto forte deve essere il master](/it/articoli/quanto-forte-deve-essere-il-master) e nell’articolo su [LUFS e streaming nel 2026](/it/articoli/lufs-streaming-2026).

## Gli errori più comuni

**Il limiter che fa tutto.** 8–10 dB di limitazione su un mix non preparato danno un master che pompa e distorce. La densità si costruisce prima.

**Troppi processori.** Ogni anello aggiunge un piccolo compromesso. Una catena di quattro processori ben scelti suona meglio di una di dodici.

**Confronti a volume diverso.** Un master più forte sembra sempre migliore. Ogni confronto, con il mix e con le reference, va fatto a pari loudness.

**Dimenticare il mono e il true peak.** Un master che si svuota in mono o che supera il tetto di true peak suona male proprio dove la gente lo ascolta: in macchina, sul telefono, in streaming.

## Domande frequenti

**In che ordine si mettono EQ e compressore nel mastering?** Di solito EQ correttivo prima del compressore ed EQ di tono dopo. Così il compressore non reagisce ai problemi e i colori non vengono schiacciati.

**Il limiter va sempre per ultimo?** Sì, prima solo del dither. Dopo il limiter ogni processore può alzare di nuovo i picchi oltre il tetto di true peak.

**Quanti LUFS deve avere un master?** Dipende dal genere: per l’elettronica da club spesso tra −7 e −9 LUFS integrati, per generi più dinamici meno. Conta come suona dopo la normalizzazione delle piattaforme, non il numero.

**Serve una catena analogica per un buon master?** No, si può masterizzare bene anche tutto in digitale. L’analogico aggiunge profondità e densità difficili da ottenere altrimenti, ed è il motivo per cui lo uso, ma conta di più l’orecchio di chi lavora.

<div class="callout"><p><strong>Vuoi un master forte, profondo e pulito, pronto per streaming e club?</strong> Mastering con catena ibrida analogica e digitale, true peak sotto controllo, certificato Apple Digital Masters.</p><a class="cta" href="/it/mastering-online">Mastering online</a></div>
