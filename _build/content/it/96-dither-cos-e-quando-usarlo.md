---
slug: dither-cos-e-quando-usarlo
group: dither-quando-usarlo
title: "Il dither spiegato: cos’è, quando usarlo e quando lasciarlo spento"
seo_title: "Dither: cos’è e quando usarlo nel mastering"
description: "Il dither aggiunge una quantità minima di rumore per nascondere la distorsione quando si riduce la risoluzione in bit. Quando serve, quando no, quale tipo scegliere e gli errori più comuni nell’esportare un master."
dek: "Una casella nella finestra di esportazione che quasi nessuno capisce. Conta in una sola situazione, e in quella situazione conta molto."
date: 2026-11-11
category: mastering
order: 47
---

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>Il dither è un rumore a livello bassissimo aggiunto quando si riduce la risoluzione, per esempio da 24 a 16 bit, per trasformare la distorsione dell’arrotondamento in un rumore liscio e impercettibile.</li>
<li>Si usa una sola volta, come ultimissimo passaggio, solo quando i bit diminuiscono; un master a 24 bit non ha bisogno di un dither a 16 bit.</li>
<li>Mai il dither due volte, e mai sui file che verranno lavorati ancora, come le stem per il mix o il mix per il mastering.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F3%2F30%2FRendering_audio_on_Cubase%252C_%2540Tom_America.jpg%2F1920px-Rendering_audio_on_Cubase%252C_%2540Tom_America.jpg&amp;w=1400&amp;q=82" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F3%2F30%2FRendering_audio_on_Cubase%252C_%2540Tom_America.jpg%2F1920px-Rendering_audio_on_Cubase%252C_%2540Tom_America.jpg&amp;w=800&amp;q=82 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F3%2F30%2FRendering_audio_on_Cubase%252C_%2540Tom_America.jpg%2F1920px-Rendering_audio_on_Cubase%252C_%2540Tom_America.jpg&amp;w=1400&amp;q=82 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Finestra di esportazione di Cubase durante il rendering di un file audio" loading="lazy" decoding="async"><figcaption>Il dither va nell’esportazione finale, dopo il limiter, solo quando si riduce la risoluzione. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Rendering_audio_on_Cubase,_%40Tom_America.jpg" rel="noopener" target="_blank">Marco Raaphorst</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

Ogni DAW e ogni limiter da mastering ha un’opzione di dither. Molti la accendono ovunque, altri non la toccano mai. Entrambi sbagliano la metà delle volte.

## Perché esiste il dither

Un file digitale memorizza ogni campione come un numero con un certo numero di bit: 16 bit per il CD, 24 bit per quasi tutto il lavoro professionale, 32 bit float dentro la DAW. Quando passi da più bit a meno bit, l’informazione in eccesso viene arrotondata. Nei passaggi forti nessuno lo sente. In quelli piano, come code di riverbero, dissolvenze e il decadimento di un pianoforte, l’arrotondamento crea una distorsione aspra e granulosa che segue la musica.

Il dither aggiunge un minuscolo rumore casuale prima dell’arrotondamento. L’errore non segue più il segnale, quindi al posto della distorsione ottieni un rumore di fondo liscio molto sotto la musica, circa −96 dBFS a 16 bit. L’orecchio perdona il rumore molto più della distorsione.

## Quando serve

| Situazione | Dither? |
|---|---|
| Master a 24 bit verso un file a 16 bit (CD, alcuni distributori) | Sì, alla fine |
| Sessione a 32 bit float esportata a 24 bit | Facoltativo; il rumore di fondo a 24 bit è già sotto la soglia di udibilità |
| Master consegnato a 24 bit | Niente dither a 16 bit |
| Stem per il mix, mix per il mastering | No: esporta a 24 o 32 bit float, senza dither |
| Codifica MP3 o AAC | No: i codificatori lavorano dal file ad alta risoluzione |

## Quale tipo

Il **dither piatto (TPDF)** aggiunge rumore bianco ed è la scelta sicura. Il **dither con noise shaping** sposta il rumore verso le alte frequenze, dove sentiamo meno, quindi suona più silenzioso. È una buona scelta per un master finale a 16 bit, mai per un file che verrà lavorato ancora, perché ogni nuova elaborazione può far emergere quel rumore spostato.

## Gli errori che vedo più spesso

- **Dither sul bus master di un mix.** Il mix va poi al mastering; il dither qui aggiunge solo rumore che compressione e limiter alzeranno.
- **Dither due volte.** Una volta nel limiter, una nella finestra di esportazione. Scegline uno.
- **Elaborare dopo il dither.** Una dissolvenza o una normalizzazione dopo il dither ne annulla lo scopo. Il dither è l’ultima cosa che tocca il file, dopo il limiter true peak.

Sui formati dei file trovi di più in [formati di consegna del master](/it/articoli/formati-consegna-master), e puoi confrontare la dimensione di un file a 16 e a 24 bit con il [calcolatore della dimensione dei file audio](/it/strumenti/calcolatore-dimensione-file-audio).

<blockquote class="pull">Il dither è l’ultimo passaggio di un master, mai un passaggio del mix.</blockquote>

<div class="callout">Ti serve un master in tutti i formati richiesti da un’uscita, 24 e 16 bit compresi? Fa parte del lavoro. <a class="cta" href="/it/#contact">Scrivimi</a></div>

## Domande frequenti

**Il dither si sente?** A volumi normali no. Si sente la sua assenza nelle dissolvenze piano ridotte a 16 bit.

**Serve il dither per Spotify?** Se consegni a 24 bit, non serve un dither a 16 bit. Se il distributore chiede 16 bit, applicalo una volta alla fine.
