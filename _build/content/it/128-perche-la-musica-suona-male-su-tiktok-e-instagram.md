---
slug: perche-la-musica-suona-male-su-tiktok-e-instagram
title: "Perché la musica suona male su TikTok e Instagram, e come esportare il video"
seo_title: "Perché la musica suona male su TikTok e Instagram"
description: "La tua musica perde qualità su TikTok e Instagram Reels? Dove si perde davvero, quanto pesa la doppia compressione (misurata) e come esportare il video."
dek: "Nel tuo studio spacca, nel Reel sembra registrata in un barattolo. Le app comprimono l’audio, è vero, ma il danno più grande di solito lo facciamo prima di caricare."
date: 2026-12-23
category: loudness
tutorial: true
howto:
  time: PT20M
  tools: ["Master in WAV", "App o programma di montaggio video", "Telefono per la prova finale"]
order: 58
---

<div class="howto-meta"><span><b>Tempo</b>20 minuti</span><span><b>Livello</b>Base</span><span><b>Serve</b>Il master in WAV, un programma di montaggio, il telefono</span></div>

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>Le app ricodificano sempre l’audio. Per i Reel la documentazione di Meta indica AAC a 128 kbps; TikTok non pubblica un valore preciso.</li>
<li>Quello che puoi controllare è cosa gli dai: parti dal WAV ed esporta il video con audio AAC a 320 kbps, 48 kHz.</li>
<li>La perdita peggiore è la catena MP3 → app di montaggio → app social: tre compressioni in fila.</li>
<li>Quasi tutti ascoltano dall’altoparlante del telefono: se il basso non ha armoniche, lì non esiste.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F92%2FDSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg%2F1920px-DSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F92%2FDSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg%2F1920px-DSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F92%2FDSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg%2F1920px-DSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="931" alt="Persone che filmano un concerto serale con lo smartphone" loading="lazy" decoding="async"><figcaption>Quasi tutta la musica sui social passa da un altoparlante grande come un’unghia. È lì che devi controllare. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:DSC_6203_Concert_night_through_phone_screens_-_capturing_the_moment_one_photo_at_a_time.jpg" rel="noopener" target="_blank">PattayaPatrol</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener" target="_blank">CC BY-SA 4.0</a>, via Wikimedia Commons</span></figcaption></figure>

Ogni volta che carichi un video, la piattaforma lo smonta e lo rimonta in un formato più leggero. L’audio passa per una nuova compressione, e su questo non puoi farci niente. Puoi però decidere quante altre compressioni ha già subito quando arriva lì. È la parte che quasi nessuno controlla.

## Dove si perde la qualità

| Passaggio | Cosa succede | Quanto pesa |
|---|---|---|
| MP3 o file preso da una chat | prima compressione, alte già tagliate | molto |
| Export dell’app di montaggio | audio a bitrate basso, spesso senza dirtelo | molto |
| Ricodifica della piattaforma | compressione finale, uguale per tutti | medio |
| Cursori del volume oltre il 100% | distorsione | molto, se li tocchi |
| Altoparlante del telefono | spariscono i suoni sotto i 200-300 Hz | sempre |

## Quanto pesa la doppia compressione

Per questo articolo un master elettronico è stato compresso una prima volta a qualità diverse, come farebbe un’app di montaggio, e poi una seconda volta in AAC a 128 kbps, come fa un social. Poi il risultato è stato confrontato con l’originale. Il valore è il rapporto tra segnale ed errore: più è alto, meno si è perso.

| Audio nel video che carichi | Dopo la seconda compressione | Rispetto al WAV |
|---|---|---|
| WAV | 16,6 dB | riferimento |
| AAC 320 kbps | 16,1 dB | −0,5 dB |
| AAC 256 kbps | 15,9 dB | −0,7 dB |
| AAC 192 kbps | 15,5 dB | −1,1 dB |
| AAC 128 kbps | 15,2 dB | −1,4 dB |
| AAC 96 kbps | 13,9 dB | −2,7 dB |

La prova è fatta con il codificatore AAC di FFmpeg: con altri codificatori i numeri assoluti cambiano, l’ordine no. A 320 kbps perdi quasi nulla rispetto al WAV. A 96 ti porti dietro un danno che nessuno potrà togliere.

<blockquote class="pull">Non puoi scegliere come comprime la piattaforma. Puoi scegliere di non arrivarci già compresso.</blockquote>

## Come esportare, passo per passo

<ol class="steps-list">
<li><div><h3>Parti dal master in WAV</h3><p>Non dall’MP3 che hai mandato agli amici, non dall’audio di un altro video. Se il brano è già pubblicato, chiedi il WAV a chi lo ha masterizzato.</p></div></li>
<li><div><h3>Scegli i 15-20 secondi giusti</h3><p>Sui social nessuno aspetta l’intro. Taglia dove succede qualcosa: l’attacco del ritornello, il drop, la frase che resta.</p></div></li>
<li><div><h3>Metti una dissolvenza brevissima</h3><p>Cinque millisecondi in entrata e in uscita evitano il clic all’inizio del loop.</p></div></li>
<li><div><h3>Non alzare i volumi nell’app</h3><p>Il master è già al suo livello massimo. Tieni il cursore della musica al 100%: oltre, distorce. Se il brano deve stare sotto una voce, abbassa la musica, non alzare la voce.</p></div></li>
<li><div><h3>Esporta con l’audio al massimo</h3><p>Video MP4 in H.264, verticale 1080 × 1920, audio AAC a 48 kHz e 320 kbps, stereo. Se il programma offre solo «alta, media, bassa», scegli alta e verifica il file.</p></div></li>
<li><div><h3>Attiva il caricamento in alta qualità</h3><p>Sia Instagram sia TikTok hanno un’opzione per il caricamento in alta qualità, nelle impostazioni o nella schermata di pubblicazione. Riguarda soprattutto il video, ma evita un passaggio di riduzione in più.</p></div></li>
<li><div><h3>Riascolta dal telefono, in vivavoce</h3><p>A volume medio, in cucina, non in cuffia. Senti la voce? Riconosci il basso? Se la risposta è no, il problema è nel mix, non nella piattaforma.</p></div></li>
</ol>

## Il mix che regge sul telefono

L’altoparlante di uno smartphone non riproduce i 50 Hz. Il tuo sub, lì, è silenzio. Tre cose fanno la differenza:

- **Armoniche sul basso.** Un po’ di [saturazione](/it/articoli/saturazione-mix-master) lo rende udibile tra 200 e 800 Hz.
- **Voce e lead tra 1 e 4 kHz**, senza chitarre e synth che li coprono.
- **Compatibilità mono.** Molti telefoni sommano i canali. Controlla con l’[analizzatore di fase](/it/strumenti/analizzatore-fase-stereo) che niente sparisca.

Non serve un master diverso per i social. Serve un mix che si traduce: è lo stesso motivo per cui [una canzone suona diversa in macchina](/it/articoli/perche-una-canzone-suona-diversa-in-macchina).

## E il volume?

Un master schiacciato non esce più forte: esce più rovinato, perché la compressione lossy lavora peggio sui segnali già appiattiti. Tengo lo stesso ceiling che uso per lo streaming, tra −0,3 e −0,2 dBTP. I dettagli sono in [quanto forte deve essere la musica per TikTok, Reels e Shorts](/it/articoli/loudness-tiktok-instagram-youtube-shorts).

## Audio originale o brano ufficiale?

Se il pezzo è già distribuito, usa il suono ufficiale dalla libreria dell’app. Il video resta collegato al brano, chi lo riusa porta ascolti a te e non a un file anonimo, e la clip arriva dal tuo distributore, non dal tuo montaggio. L’audio originale tienilo per anteprime, versioni alternative e pezzi non ancora usciti.

## Domande frequenti

**Perché TikTok abbassa la qualità dell’audio?** Perché ricodifica ogni caricamento per farlo pesare poco e partire subito. Non lo puoi evitare, ma puoi arrivarci con un file pulito.

**Che formato audio usare per i Reel?** AAC a 48 kHz dentro un MP4, al bitrate più alto che il tuo programma permette, partendo da un WAV.

**Perché il basso sparisce nel video?** Non è la compressione: è l’altoparlante del telefono. Il basso va reso udibile con le armoniche, non alzato.

**Meglio caricare dal telefono o dal computer?** Conta il file, non il dispositivo. Evita solo di passarlo da una chat: molte app di messaggistica lo comprimono di nuovo.

<div class="callout"><p><strong>Vuoi un brano che regge anche dall’altoparlante di un telefono?</strong> Controllo ogni mix su sistemi grandi e piccoli prima della consegna.</p><a class="cta" href="/it/mix-e-mastering-online">Mix e mastering online</a></div>

## Fonti

- [Meta for Developers, specifiche dei Reel (IG User Media)](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media)
- [The Post Flow, impostazioni di export per YouTube, Instagram e TikTok](https://thepostflow.com/post-production/post-production-workflows/export-settings-youtube-instagram-tiktok/)
