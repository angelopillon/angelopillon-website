---
slug: loudness-tiktok-instagram-youtube-shorts
group: loudness-tiktok-instagram-youtube
title: "Quanto forte deve essere la musica per TikTok, Instagram Reels e YouTube Shorts?"
seo_title: "LUFS per TikTok, Instagram Reels e YouTube Shorts"
description: "TikTok e Instagram non pubblicano un valore di loudness, YouTube abbassa i caricamenti troppo forti. Come masterizzare un brano per i video brevi e gli altoparlanti del telefono senza un master per ogni app."
dek: "La maggior parte delle persone sentirà la tua canzone per la prima volta in una clip di 15 secondi dall’altoparlante di un telefono. È lì che un master viene messo davvero alla prova, e la risposta non è un numero di loudness speciale."
date: 2026-11-15
category: loudness
order: 45
---

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>TikTok e Instagram non pubblicano un valore di loudness di riferimento e ricodificano l’audio in formati compressi; YouTube abbassa i caricamenti più forti del suo riferimento.</li>
<li>Basta un master fatto bene: lo stesso file che mandi allo streaming, con true peak tra −0,3 e −0,2 dBTP.</li>
<li>A decidere come suona una clip è la resa sugli altoparlanti del telefono: medie, compatibilità mono e basse che sopravvivono a un altoparlante minuscolo.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F9f%2FWoman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg%2F1920px-Woman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg&amp;w=1400&amp;q=82" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F9f%2FWoman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg%2F1920px-Woman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg&amp;w=800&amp;q=82 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F9f%2FWoman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg%2F1920px-Woman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg&amp;w=1400&amp;q=82 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Persona che ascolta musica con lo smartphone e gli auricolari" loading="lazy" decoding="async"><figcaption>I video brevi si ascoltano sul telefono, spesso dall’altoparlante: è la vera prova di un master. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Woman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg" rel="noopener" target="_blank">Shixart1985</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

“Mi serve un master più forte per TikTok?” è una delle domande che ricevo più spesso da chi promuove un’uscita. La risposta breve è no. Quella lunga spiega perché la clip suona comunque peggio del dovuto, e cosa aiuta davvero.

## Cosa fanno le piattaforme

**YouTube**, Shorts compresi, applica la normalizzazione della loudness: i caricamenti più forti del suo riferimento vengono abbassati, quelli più bassi non vengono alzati. Puoi vederlo da solo in “Statistiche per nerd”, alla voce sul volume del contenuto.

**TikTok e Instagram** non pubblicano un valore ufficiale di loudness. Di certo c’è che l’audio di ogni caricamento viene ricodificato in un formato compresso, e che quasi tutti ascoltano dal telefono, spesso dall’altoparlante. Un master fortissimo e schiacciato dal limiter lì non guadagna niente: la codifica lossy ha ancora meno spazio per i picchi, e un brano schiacciato suona piatto accanto a uno dinamico.

## Un solo master, fatto per tradursi

Non faccio master separati per i social e lo sconsiglio. Il file che mandi a Spotify e Apple Music è quello giusto anche per le clip, purché sia fatto bene:

- **Loudness sensata per il genere.** Lo stesso ragionamento che spiego in [quanto forte deve essere il master](/it/articoli/quanto-forte-deve-essere-il-master).
- **True peak tra −0,3 e −0,2 dBTP** con un buon limiter true peak. Lascia abbastanza spazio al codificatore senza buttare via livello.
- **Una clip che parte bene.** Se la clip usa il ritornello, assicurati che regga da solo, senza la salita che lo introduce nel brano intero.

## La prova dell’altoparlante del telefono

L’altoparlante di un telefono non riproduce quasi nulla sotto i 150-200 Hz ed è spesso mono. Questo cambia cosa devi controllare:

- **Armoniche del basso.** Un sub fatto solo di fondamentale sparisce. Un po’ di saturazione che aggiunge armoniche nelle medie rende udibile la linea di basso anche quando la fondamentale non c’è.
- **Mono.** Tutto ciò che è largo con correlazione negativa si restringe o si cancella. Controlla il master in mono, come spiego in [fase e compatibilità mono](/it/articoli/fase-compatibilita-mono).
- **Livello della voce.** Su un altoparlante piccolo la voce è tutto. Se nella clip devi sforzarti per capire le parole, la voce è bassa nel mix, non è il master a essere piano.

Misura il tuo master con il [misuratore LUFS](/it/strumenti/misuratore-lufs) e guarda come lo tratta ogni piattaforma nel [calcolatore della loudness in streaming](/it/strumenti/calcolatore-loudness-streaming).

<blockquote class="pull">Una clip suona bene sul telefono quando il mix si traduce, non quando il master è più forte.</blockquote>

<div class="callout">Promuovi un’uscita con i video brevi? Masterizzo per lo streaming e per gli altoparlanti del telefono nello stesso momento. <a class="cta" href="/it/#contact">Scrivimi</a></div>

Se il problema non è il volume ma la qualità, parti da [perché la musica suona male su TikTok e Instagram](/it/articoli/perche-la-musica-suona-male-su-tiktok-e-instagram): c’è l’export passo per passo.

## Domande frequenti

**Quanti LUFS per TikTok?** TikTok non pubblica un valore. Usa il master per lo streaming; una loudness estrema non porta vantaggi dopo la ricodifica.

**Serve un master a parte per Instagram Reels?** No. Un master che si traduce bene sul telefono funziona ovunque.

**Perché la mia canzone suona peggio in un Reel che su Spotify?** Ricodifica, altoparlante del telefono e spesso una clip che parte a metà frase. Controlla la resa in mono e sul telefono prima di dare la colpa al master.
