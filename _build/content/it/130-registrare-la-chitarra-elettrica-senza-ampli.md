---
slug: registrare-la-chitarra-elettrica-senza-ampli
title: "Registrare la chitarra elettrica senza ampli: DI, amp sim e IR, passo per passo"
seo_title: "Registrare la chitarra elettrica senza amplificatore"
description: "Registrare la chitarra elettrica in casa senza amplificatore: ingresso Hi-Z, livello della DI, amp sim, impulse response e doppie, con i valori che uso in studio."
dek: "Niente microfono, niente vicini che bussano, e un suono che puoi cambiare anche a mix finito. A patto di registrare bene la parte noiosa: la chitarra pulita."
date: 2026-12-23
category: tutorial
tutorial: true
howto:
  time: PT45M
  tools: ["Scheda audio con ingresso Hi-Z", "Cavo corto", "Amp simulator", "Impulse response", "DAW"]
order: 68
---

<div class="howto-meta"><span><b>Tempo</b>45 minuti</span><span><b>Livello</b>Base-intermedio</span><span><b>Serve</b>Una scheda audio con ingresso strumento, un amp simulator, corde nuove</span></div>

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>Entra nell’ingresso strumento (Hi-Z o INST), mai in quello di linea: con l’impedenza sbagliata la chitarra perde alte e attacco.</li>
<li>Registra sempre la DI pulita, con i picchi tra −12 e −6 dBFS, e tieni l’amp sim solo in ascolto. L’ampli lo scegli dopo.</li>
<li>La cassa conta più dell’ampli: cambia l’impulse response prima di toccare l’EQ.</li>
<li>Meno distorsione di quanta ne vorresti, e doppie suonate due volte, non copiate.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F54%2FTelecaster_Thinline_type_guitar_with_pedalboard_%2528SecretPreamp%252CMXR10BandEQ%252CSupa-Trem%252CPOG2%252CSP_Comp%252CTuner%252CBigSky%252CSeaMachine%252CGigaDelay%252CTimmyOverdrive%252CBroadcast%252CVolumPedal%2529_-_The_Smith_Center%252C_Las_Vegas_%25282017-04-29_10.28.27_piqsels.com_en%2529.jpg%2F1920px-thumbnail.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F54%2FTelecaster_Thinline_type_guitar_with_pedalboard_%2528SecretPreamp%252CMXR10BandEQ%252CSupa-Trem%252CPOG2%252CSP_Comp%252CTuner%252CBigSky%252CSeaMachine%252CGigaDelay%252CTimmyOverdrive%252CBroadcast%252CVolumPedal%2529_-_The_Smith_Center%252C_Las_Vegas_%25282017-04-29_10.28.27_piqsels.com_en%2529.jpg%2F1920px-thumbnail.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F54%2FTelecaster_Thinline_type_guitar_with_pedalboard_%2528SecretPreamp%252CMXR10BandEQ%252CSupa-Trem%252CPOG2%252CSP_Comp%252CTuner%252CBigSky%252CSeaMachine%252CGigaDelay%252CTimmyOverdrive%252CBroadcast%252CVolumPedal%2529_-_The_Smith_Center%252C_Las_Vegas_%25282017-04-29_10.28.27_piqsels.com_en%2529.jpg%2F1920px-thumbnail.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="801" alt="Chitarra tipo Telecaster Thinline appoggiata accanto a una pedaliera" loading="lazy" decoding="async"><figcaption>Chitarra, cavo, pedali: tutto quello che c’è prima dell’ampli resta fondamentale anche quando l’ampli è un plugin. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Telecaster_Thinline_type_guitar_with_pedalboard_(SecretPreamp,MXR10BandEQ,Supa-Trem,POG2,SP_Comp,Tuner,BigSky,SeaMachine,GigaDelay,TimmyOverdrive,Broadcast,VolumPedal)_-_The_Smith_Center,_Las_Vegas_(2017-04-29_10.28.27_piqsels.com_en).jpg" rel="noopener" target="_blank">piqsels</a>, <a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener" target="_blank">CC0</a>, via Wikimedia Commons</span></figcaption></figure>

Suono la chitarra da dodici anni e nel mio studio registro sempre la DI pulita, anche quando so già che suono voglio. Il motivo è semplice: l’amplificatore si può cambiare fino all’ultimo giorno di mix, la mano no. Con le emulazioni di oggi, UAD e Neural DSP nel mio caso, il punto debole non è più l’ampli virtuale. È come ci entri.

## Cosa ti serve davvero

Una scheda audio con un ingresso per strumenti, un cavo corto e un amp simulator. Basta così. L’ingresso strumento ha un’impedenza alta, di solito un milione di ohm, ed è quello che un pickup si aspetta di trovare: è l’equivalente della presa di un amplificatore. In un ingresso di linea la stessa chitarra diventa spenta e gommosa, e nessun plugin le restituisce quello che ha perso.

## Il procedimento, passo per passo

<ol class="steps-list">
<li><div><h3>Prepara la chitarra</h3><p>Corde nuove, intonazione controllata, accordatura verificata a ogni take. Una DI è spietata: tutto quello che un ampli maschera, qui si sente.</p></div></li>
<li><div><h3>Entra nell’ingresso giusto e regola il livello</h3><p>Attiva INST o Hi-Z, volume e tono della chitarra al massimo. Suona la parte più forte che ti serve e tieni i picchi tra −12 e −6 dBFS. Mai in rosso: una DI in clip diventa una distorsione brutta sotto quella bella.</p></div></li>
<li><div><h3>Metti l’amp sim solo in ascolto</h3><p>Inseriscilo sulla traccia, non stamparlo. In cuffia suoni con il suono finito, sul disco finisce la chitarra pulita. Se senti ritardo, abbassa il buffer: i numeri sono nella <a href="/it/articoli/latenza-scheda-audio-buffer">tabella della latenza</a>.</p></div></li>
<li><div><h3>Scegli l’ampli per la parte, non per gusto</h3><p>Prima domanda: che ruolo ha questa chitarra? Una ritmica che riempie vuole medie, un arpeggio vuole spazio e poca distorsione, un solo vuole sustain. La tabella qui sotto è un punto di partenza.</p></div></li>
<li><div><h3>Cambia la cassa prima dell’EQ</h3><p>L’impulse response, o IR, è la fotografia sonora di una cassa ripresa da un microfono. È metà del timbro. Prova tre o quattro IR sulla stessa parte prima di aprire un equalizzatore.</p></div></li>
<li><div><h3>Togli gli estremi</h3><p>Passa-alto tra 80 e 110 Hz, passa-basso tra 8 e 11 kHz. La grana fastidiosa che fa dire «si sente che è finta» quasi sempre abita sopra i 9 kHz.</p></div></li>
<li><div><h3>Suona le doppie due volte</h3><p>Due take diverse, una tutta a sinistra e una tutta a destra, meglio ancora con due chitarre o due pickup diversi. Copiare e spostare la stessa traccia crea solo problemi di fase.</p></div></li>
<li><div><h3>Dalle una stanza</h3><p>Un ampli vero sta in un ambiente. Un riverbero corto, 0,4-0,8 secondi, molto basso, toglie l’effetto «chitarra attaccata all’orecchio».</p></div></li>
</ol>

<blockquote class="pull">L’ampli si può cambiare anche il giorno prima del master. La mano no. Per questo si registra la DI.</blockquote>

## Punti di partenza per ruolo

| Ruolo | Chitarra e pickup | Ampli virtuale | Distorsione |
|---|---|---|---|
| Pulito pop, funk | Stratocaster, posizioni intermedie | americano pulito | quasi zero |
| Arpeggi, indie | Telecaster o P90 | inglese a basso guadagno | leggera |
| Ritmica rock | humbucker al ponte | inglese anni ’60-’70 | media |
| Solo | humbucker al manico | inglese spinto, più delay | medio-alta |
| Metal | humbucker al ponte, corde grosse | high-gain moderno | meno di quanto credi |

In studio ho una Les Paul Standard ’60s con pickup Custombucker, una Stratocaster American Professional e una Telecaster Thinline con i P90. La cosa che ho imparato è che la scelta del pickup vale più di dieci minuti di EQ, e si fa prima di premere rec.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa9%2FKeith_Richards%2527_1959_Gibson_Les_Paul_Standard%2528serial_9_3182%2529_-_Play_It_Loud._MET_%25282019-05-13_19-09-12_by_Eden%252C_Janine_and_Jim%2529.jpg%2F1920px-Keith_Richards%2527_1959_Gibson_Les_Paul_Standard%2528serial_9_3182%2529_-_Play_It_Loud._MET_%25282019-05-13_19-09-12_by_Eden%252C_Janine_and_Jim%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa9%2FKeith_Richards%2527_1959_Gibson_Les_Paul_Standard%2528serial_9_3182%2529_-_Play_It_Loud._MET_%25282019-05-13_19-09-12_by_Eden%252C_Janine_and_Jim%2529.jpg%2F1920px-Keith_Richards%2527_1959_Gibson_Les_Paul_Standard%2528serial_9_3182%2529_-_Play_It_Loud._MET_%25282019-05-13_19-09-12_by_Eden%252C_Janine_and_Jim%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa9%2FKeith_Richards%2527_1959_Gibson_Les_Paul_Standard%2528serial_9_3182%2529_-_Play_It_Loud._MET_%25282019-05-13_19-09-12_by_Eden%252C_Janine_and_Jim%2529.jpg%2F1920px-Keith_Richards%2527_1959_Gibson_Les_Paul_Standard%2528serial_9_3182%2529_-_Play_It_Loud._MET_%25282019-05-13_19-09-12_by_Eden%252C_Janine_and_Jim%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="930" alt="Gibson Les Paul Standard del 1959 con vibrato Bigsby su pannelli acustici scuri" loading="lazy" decoding="async"><figcaption>La Les Paul del 1959 appartenuta a Keith Richards, esposta al Metropolitan Museum: humbucker, mogano e tanto sustain. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Keith_Richards'_1959_Gibson_Les_Paul_Standard(serial_9_3182)_-_Play_It_Loud._MET_(2019-05-13_19-09-12_by_Eden,_Janine_and_Jim).jpg" rel="noopener" target="_blank">Eden, Janine and Jim</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## I problemi più comuni

| Come suona | Perché | Cosa fare |
|---|---|---|
| Finta, con una grana fastidiosa | troppa distorsione, alte non filtrate | meno gain, passa-basso a 8-10 kHz, altra IR |
| Sottile e spenta | ingresso di linea al posto dello strumento | attiva Hi-Z e registra di nuovo |
| Impastata nel ritornello | troppe tracce distorte | due chitarre larghe battono sei al centro |
| Rumorosa | single coil vicino a schermi e alimentatori | girati di 90 gradi, noise gate prima dell’ampli |
| Fredda | nessun ambiente | riverbero corto, un filo di nastro |

Quando le parti sono registrate, il passo dopo è la guida su come [mixare le chitarre distorte](/it/articoli/mixare-chitarre-elettriche-distorte).

## Quando serve ancora un ampli vero

Quando il suono nasce dal rapporto tra chitarra, cassa e stanza: il feedback controllato, un combo valvolare tirato, una band che suona insieme. In tutti gli altri casi la differenza la fanno l’esecuzione e la scelta della IR. E se domani trovi l’ampli giusto, con la DI in tasca puoi mandarla lì dentro e registrarla di nuovo.

## Domande frequenti

**Cos’è una DI?** È la registrazione diretta della chitarra, pulita, senza ampli né effetti. Si tiene sempre, perché permette di cambiare suono in qualunque momento.

**Si può registrare la chitarra senza scheda audio?** Sì, con un cavo o un’interfaccia USB per chitarra collegati al computer o al telefono. Per fissare idee va benissimo; per un disco meglio una scheda con un buon ingresso strumento.

**Le impulse response gratuite vanno bene?** Sì, e quasi tutti gli amp simulator ne includono di ottime. Meglio conoscerne bene cinque che averne cinquecento.

**A che livello registro la chitarra?** Picchi tra −12 e −6 dBFS sulla DI. Se l’amp sim ha un controllo di ingresso, regola lì la risposta, non il livello di registrazione.

<div class="callout"><p><strong>Ti serve una chitarra vera sul tuo brano?</strong> Ritmiche, arpeggi e soli suonati da me, consegnati in WAV con la DI pulita.</p><a class="cta" href="/it/produzione-musicale">Produzione e chitarre</a></div>
