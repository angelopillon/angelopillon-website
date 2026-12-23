---
slug: soundcloud-formato-lufs-qualita-audio
title: "SoundCloud: che formato caricare, a quanti LUFS e perché il brano suona peggio"
seo_title: "SoundCloud: formato, LUFS e qualità audio"
description: "Che file caricare su SoundCloud, a quanti LUFS masterizzare e perché il brano suona diverso: cosa ascolta chi è gratis e chi ha Go+, con la lista prima dell’upload."
dek: "SoundCloud resta la vetrina di DJ e producer. Ma il file che carichi non è quello che sente chi ascolta. Ecco cosa succede in mezzo, secondo la piattaforma stessa."
date: 2026-12-23
category: loudness
order: 75
---

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>Carica un file lossless: WAV, FLAC, AIFF o ALAC, almeno 16 bit e 44,1 kHz. È anche la condizione per l’ascolto in alta qualità.</li>
<li>Chi ascolta gratis riceve AAC a 160 kbps. Chi ha Go+ e attiva l’alta qualità riceve AAC a 256 kbps.</li>
<li>SoundCloud applica una normalizzazione del volume in riproduzione e consiglia −14 LUFS. Un master da club più forte viene abbassato, non rifiutato.</li>
<li>Se il brano suona peggio, quasi sempre è partito da un MP3 o da un master troppo schiacciato.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fc%2Fc4%2FPioneer_DDJ-RX_DJ-Controller_%2528front%2529_with_computer_running_mixing_software_Rekordbox.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fc%2Fc4%2FPioneer_DDJ-RX_DJ-Controller_%2528front%2529_with_computer_running_mixing_software_Rekordbox.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fc%2Fc4%2FPioneer_DDJ-RX_DJ-Controller_%2528front%2529_with_computer_running_mixing_software_Rekordbox.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="951" alt="Controller Pioneer DDJ-RX collegato a un computer con Rekordbox" loading="lazy" decoding="async"><figcaption>Per molti producer il primo ascolto da parte di un DJ passa ancora da un link SoundCloud. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Pioneer_DDJ-RX_DJ-Controller_(front)_with_computer_running_mixing_software_Rekordbox.jpg" rel="noopener" target="_blank">Jonn Leffmann</a>, <a href="https://creativecommons.org/licenses/by/3.0/" rel="noopener" target="_blank">CC BY 3.0</a>, via Wikimedia Commons</span></figcaption></figure>

Demo alle etichette, remix, set, anteprime private: nell’elettronica si passa ancora tutti da qui. Per questo vale la pena capire cosa fa SoundCloud al tuo file, e cosa puoi fare tu per perdere il meno possibile.

## Cosa sente davvero chi ascolta

SoundCloud conserva il tuo originale ma non lo trasmette: ne crea versioni compresse. Secondo il suo centro assistenza:

| Chi ascolta | Formato | Condizione |
|---|---|---|
| Account gratuito | AAC 160 kbps | sempre |
| Go+ con alta qualità attiva | AAC 256 kbps | solo se hai caricato un file adatto |
| Download, se lo attivi | il file originale | dipende dal tuo piano e dalle tue impostazioni |

I file adatti all’alta qualità sono quelli lossless oppure un MP3 a 320 o un AAC a 256 kbps. Un MP3 a 128 non dà a nessuno l’ascolto migliore, nemmeno a chi paga.

## Perché un MP3 è la scelta sbagliata

Un MP3 è già stato privato di informazioni. SoundCloud lo apre e lo comprime di nuovo in AAC, quindi le perdite si sommano: i piatti diventano sabbiosi, le code dei riverberi si sgranano, l’attacco della cassa si ammorbidisce. Con il WAV la compressione è una sola. Il file pesa di più, ma lo carichi una volta. Se vuoi sapere quanto peserà, c’è il [calcolatore della dimensione dei file](/it/strumenti/calcolatore-dimensione-file-audio).

## A quanti LUFS masterizzare

La risposta ufficiale è chiara: SoundCloud applica una normalizzazione durante l’ascolto e consiglia un master a −14 LUFS con true peak sotto −1 dBTP. Non pubblica però il livello esatto a cui riproduce i brani.

Nella pratica quasi nessuno, nell’elettronica, pubblica a −14. Un brano techno o tech house sta tra −9 e −6 LUFS perché quello è il suo suono. Cosa succede? Viene abbassato in riproduzione, e resta com’è.

La mia posizione è la stessa che ho per lo streaming: il master si fa per la musica, non per la piattaforma. Con un buon limiter true peak tengo il ceiling tra −0,3 e −0,2 dBTP, e lascio che sia il servizio a regolare il volume. Il motivo tecnico è in [perché −1 dBTP non è una regola](/it/articoli/true-peak-1-dbtp).

<blockquote class="pull">Il volume su SoundCloud lo decide SoundCloud. L’impatto lo decidi tu, nel mix.</blockquote>

## Se il brano suona peggio dopo l’upload

**Alte sabbiose o metalliche.** Hai caricato un MP3, oppure il master ha molta energia sopra i 10 kHz e poca dinamica. Ricarica dal WAV.

**Basse confuse.** Troppo sub e limiter al limite: la compressione distribuisce i bit dove trova più energia, e il resto ne paga il prezzo. Aiuta un passa-alto a 25-30 Hz e un buon rapporto tra [cassa e basso](/it/articoli/cassa-e-basso-nel-mix).

**Più piano dei brani vicini.** O il tuo master è sotto il riferimento, o l’altro brano ha più medie. Confronta i due file allo [stesso volume](/it/strumenti/confronto-ab-reference) prima di rifare il master.

**Diverso solo sul telefono.** È l’altoparlante, non la piattaforma. Prova in cuffia.

## Prima di premere «carica»

- WAV a 24 o 16 bit, alla frequenza del progetto
- nessun campione in clip, controllato con il [misuratore LUFS](/it/strumenti/misuratore-lufs)
- mezzo secondo di silenzio all’inizio, coda completa alla fine
- titolo, artista e BPM scritti bene, tonalità se è per i DJ
- brano privato con link segreto, se è una demo
- ascolto di prova dal link, da un altro dispositivo e senza essere loggato

Se il link è per un’etichetta, leggi anche [come mandare una demo](/it/articoli/come-mandare-una-demo-a-un-etichetta): un link privato in streaming è quasi sempre preferito a un allegato.

## SoundCloud, Beatport o Spotify: serve un master diverso?

No, per l’ascolto. Lo stesso master da club va bene dappertutto: su Beatport viene venduto com’è, sugli altri viene abbassato. L’unico caso in cui ha senso una seconda versione è quando il brano ha due vite, una in pista e una in cuffia. Ne parlo in [mastering per Beatport o per Spotify](/it/articoli/mastering-beatport-vs-spotify).

## Domande frequenti

**Qual è il formato migliore per SoundCloud?** WAV o FLAC, almeno a 16 bit e 44,1 kHz. Sono lossless e rendono il brano disponibile anche in alta qualità.

**SoundCloud normalizza il volume?** Sì, lo dice nel suo centro assistenza: il brano non viene sempre riprodotto al livello a cui è stato masterizzato. Il valore consigliato per i master è −14 LUFS.

**Perché il mio brano suona peggio su SoundCloud che nella DAW?** Perché ascolti una versione compressa in AAC, a un volume diverso. Se la differenza è grande, controlla di aver caricato il WAV.

**Conviene caricare a 24 bit?** Va bene, ma chi ascolta riceve comunque AAC. Il vantaggio è conservare un originale di qualità per il futuro.

<div class="callout"><p><strong>Stai per mandare il brano a un’etichetta o a un DJ?</strong> Un master che regge in cuffia, in macchina e in pista, pronto da caricare.</p><a class="cta" href="/it/mastering-online">Mastering online</a></div>

## Fonti

- [SoundCloud Help, ascolto in alta qualità](https://help.soundcloud.com/hc/en-us/articles/360051838074-High-Quality-Streaming)
- [SoundCloud Help, il brano verrà riprodotto al suo livello?](https://help.soundcloud.com/hc/en-us/articles/360053660014-Will-SoundCloud-play-my-track-at-the-level-it-s-mastered)
