---
slug: loudness-tiktok-instagram-youtube-shorts
group: loudness-tiktok-instagram-youtube
title: "Quanto forte deve essere la musica per TikTok, Instagram Reels e YouTube Shorts?"
seo_title: "LUFS per TikTok, Reels e YouTube Shorts: quali usare"
description: "TikTok e Instagram non pubblicano un numero, YouTube abbassa ciò che supera circa −14 LUFS. Cosa fa ogni app al tuo master e perché conta di più il telefono."
dek: "La maggior parte delle persone sentirà la tua canzone per la prima volta in una clip di 15 secondi dall’altoparlante di un telefono. È lì che un master viene messo davvero alla prova, e la risposta non è un numero di loudness speciale."
date: 2026-11-15
updated: 2026-12-23
category: loudness
order: 45
---

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>Usa il <strong>master per lo streaming</strong>: per la musica di oggi vuol dire di solito tra <strong>−8 e −11 LUFS</strong>, con true peak tra −0,3 e −0,2 dBTP. Non serve un file per ogni app.</li>
<li><strong>YouTube Shorts</strong> abbassa quello che supera circa −14 LUFS e non alza il resto. <strong>Instagram</strong> porta i Reels allo stesso livello medio, senza dire quale. <strong>TikTok</strong> non dichiara niente.</li>
<li>Un master più forte quindi non fa suonare più forte la clip. La differenza la fa come si sente dall’altoparlante del telefono.</li>
<li>Prova misurata: di un sub puro a 50 Hz, su un telefono non resta quasi nulla. Con le armoniche giuste la linea di basso si segue.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F9f%2FWoman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg%2F1920px-Woman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg&amp;w=1400&amp;q=82" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F9f%2FWoman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg%2F1920px-Woman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg&amp;w=800&amp;q=82 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F9f%2FWoman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg%2F1920px-Woman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg&amp;w=1400&amp;q=82 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Persona che ascolta musica con lo smartphone e gli auricolari" loading="lazy" decoding="async"><figcaption>I video brevi si ascoltano sul telefono, spesso dall’altoparlante: è la vera prova di un master. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Woman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg" rel="noopener" target="_blank">Shixart1985</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

“Mi serve un master più forte per TikTok?” è una delle domande che ricevo più spesso da chi promuove un’uscita. La risposta breve è no. Quella lunga spiega cosa fa davvero ogni app al volume, perché la clip suona comunque peggio del dovuto e cosa aiuta.

## Cosa fa ogni app al volume del tuo brano

| App | Numero ufficiale | Se carichi forte | Se carichi piano | Chi regola il volume | Come verificarlo |
|---|---|---|---|---|---|
| YouTube Shorts | non pubblicato; il riferimento osservato è circa −14 LUFS | viene abbassato | resta piano | il player, mentre guardi | “Statistiche per nerd” nel browser |
| Instagram Reels | non pubblicato | viene portato al livello comune | viene portato al livello comune | il telefono, con i dati salvati nel file | non si può vedere |
| TikTok | non pubblicato | nessuna regola dichiarata | nessuna regola dichiarata | non dichiarato | non si può vedere |

**YouTube** è l’unico che ti fa controllare. Apri il video nel browser, tasto destro, “Statistiche per nerd”: se leggi “content loudness 5.0 dB”, il tuo video è 5 dB sopra il riferimento e verrà abbassato di 5 dB. Se il valore è negativo, resta com’è.

**Instagram** ha cambiato le carte senza farlo sapere a molti musicisti. Nel 2023 gli ingegneri di Meta hanno raccontato che Reels e Stories usano il codec xHE-AAC, che porta tutti i video allo stesso livello medio direttamente sul telefono. Il numero non l’hanno scritto.

**TikTok** non pubblica nulla. In rete trovi tabelle che gli attribuiscono −14 LUFS come regola ufficiale: non lo è.

## Cosa succede al tuo master su YouTube

<!--grid-->

| Il tuo master | YouTube | Si sente a |
|---|---|---|
| **−6 LUFS** | −8 dB | −14 LUFS |
| **−8 LUFS** | −6 dB | −14 LUFS |
| **−11 LUFS** | −3 dB | −14 LUFS |
| **−14 LUFS** | 0 dB | −14 LUFS |
| **−18 LUFS** | 0 dB | −18 LUFS |

Il master a −6 e quello a −11 arrivano allo stesso volume. Il primo però ci arriva dopo aver perso picchi e respiro, quindi in mezzo agli altri sembra più piatto. In compenso un master troppo piano resta piano: sotto i −14 LUFS, su YouTube, perdi davvero.

## Quindi, quanti LUFS?

Non faccio master separati per i social e lo sconsiglio. Il file che mandi a Spotify e Apple Music è quello giusto anche per le clip, purché sia fatto bene:

- **Loudness sensata per il genere.** Tra −8 e −11 LUFS per quasi tutta la musica di oggi. Il ragionamento completo è in [quanto forte deve essere il master](/it/articoli/quanto-forte-deve-essere-il-master).
- **True peak tra −0,3 e −0,2 dBTP** con un buon limiter true peak. Lascia abbastanza spazio al codificatore senza buttare via livello.
- **Una clip che parte bene.** Se usi il ritornello, assicurati che regga da solo, senza la salita che lo introduce nel brano intero.

## La prova dell’altoparlante del telefono, misurata

L’altoparlante di un telefono non riproduce quasi nulla sotto i 200 Hz ed è spesso mono. Per capire quanto conta, per questo articolo la stessa nota di basso a 50 Hz è stata provata in versioni diverse, a parità di livello, e filtrata sotto i 250 Hz come fa più o meno un altoparlante piccolo. È una simulazione, non la misura di un telefono preciso. Ecco quanto resta:

| Il basso, sulla stessa nota | Cosa resta sul telefono |
|---|---|
| Sinusoide pura, un sub senza armoniche | −56 dB: sparito |
| Saturazione leggera | −40 dB: quasi sparito |
| Saturazione media | −29 dB: si intuisce |
| Saturazione decisa | −18 dB: la linea si segue |
| Suono ricco di armoniche, tipo dente di sega | −10 dB: c’è |

Nessun limiter può recuperare quei 56 dB. Le armoniche sì, perché stanno più in alto, dove il telefono arriva. È il motivo per cui una 808 con un po’ di distorsione si riconosce anche in un Reel e una pulitissima no.

Le altre due cose da controllare:

- **Mono.** Tutto ciò che è largo con correlazione negativa si restringe o si cancella. Controlla il master in mono, come spiego in [fase e compatibilità mono](/it/articoli/fase-compatibilita-mono).
- **Livello della voce.** Su un altoparlante piccolo la voce è tutto. Se nella clip devi sforzarti per capire le parole, la voce è bassa nel mix, non è il master a essere piano.

## Come controllare una clip prima di pubblicarla

<ol class="steps-list">
<li><div><h3>Misura il master</h3><p>Trascinalo nel <a href="/it/strumenti/misuratore-lufs">misuratore LUFS</a> e guarda il valore integrated e il true peak. Il <a href="/it/strumenti/calcolatore-loudness-streaming">calcolatore della loudness in streaming</a> ti dice cosa ne farà ogni piattaforma.</p></div></li>
<li><div><h3>Taglia la clip dal master, non da un MP3</h3><p>Lascia il volume della musica al 100% nell’app di montaggio. Oltre, distorce.</p></div></li>
<li><div><h3>Caricala dove la vedi solo tu</h3><p>Su YouTube come video privato, su TikTok con visibilità “Solo tu”. Così la senti già passata dalla compressione dell’app.</p></div></li>
<li><div><h3>Ascoltala dal telefono, accanto ad altre due</h3><p>Volume medio, niente cuffie, subito prima e subito dopo due clip dello stesso genere. Voce chiara? Basso riconoscibile? Allora è pronta.</p></div></li>
</ol>

<blockquote class="pull">Una clip suona bene sul telefono quando il mix si traduce, non quando il master è più forte.</blockquote>

Se il problema non è il volume ma la qualità, parti da [perché la musica suona male su TikTok e Instagram](/it/articoli/perche-la-musica-suona-male-su-tiktok-e-instagram): c’è l’export passo per passo.

<div class="callout"><p><strong>Promuovi un’uscita con i video brevi?</strong> Masterizzo per lo streaming e per gli altoparlanti del telefono nello stesso momento.</p><a class="cta" href="/it/#contact">Scrivimi</a></div>

## Domande frequenti

**Quanti LUFS per TikTok?** TikTok non pubblica un valore. Usa il master per lo streaming, di solito tra −8 e −11 LUFS: una loudness estrema non porta vantaggi dopo la ricodifica.

**Quanti LUFS per Instagram Reels?** Meta non dice il numero, ma dichiara che Reels e Stories vengono portati allo stesso livello medio sul telefono. Caricare più forte non fa suonare più forte.

**Quanti LUFS per YouTube Shorts?** YouTube abbassa ciò che supera circa −14 LUFS e non alza il resto. Basta non stare sotto quel livello.

**Devo masterizzare a −14 LUFS per i social?** No. È il livello a cui YouTube riproduce, non un obiettivo di mastering. Un brano pop a −14 rischia solo di sembrare debole accanto agli altri.

**Serve un master a parte per Instagram Reels?** No. Un master che si traduce bene sul telefono funziona ovunque.

**Perché la mia canzone si sente più piano delle altre su TikTok?** Quasi sempre per il cursore del volume nell’editor dell’app, abbassato per lasciare spazio alla voce, o per un mix con poche medie. Controlla quelli prima di alzare il master.

**Perché la mia canzone suona peggio in un Reel che su Spotify?** Ricodifica, altoparlante del telefono e spesso una clip che parte a metà frase. Controlla la resa in mono e sul telefono prima di dare la colpa al master.

## Fonti

- [Meta Engineering, xHE-AAC su Facebook e Instagram](https://engineering.fb.com/2023/04/11/video-engineering/high-quality-audio-xhe-aac-codec-meta/)
- [Fora Soft, i livelli di loudness per piattaforma, novembre 2026](https://www.forasoft.com/learn/audio-for-video/articles-audio/lufs-targets-per-platform-2026)
