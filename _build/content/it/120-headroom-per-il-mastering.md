---
slug: headroom-per-il-mastering
title: "Headroom per il mastering: quanto lasciarne davvero, e perché −6 dB è un mito"
seo_title: "Quanto headroom lasciare per il mastering? La prova"
description: "Quanti dB di headroom servono prima del mastering? Lo stesso mix esportato da +6 a −24 dBFS e confrontato: i risultati, la regola pratica e cosa mandare."
dek: "«Lascia 6 dB di headroom» è il consiglio più ripetuto e meno spiegato del mastering. Abbiamo esportato lo stesso mix a sette livelli e in tre formati per vedere cosa cambia davvero."
date: 2026-12-23
category: mastering
order: 61
---

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>In WAV a 32 bit float l’headroom non è un problema: un file esportato a +6 dBFS e uno a −24 dBFS, riportati allo stesso volume, sono identici.</li>
<li>A 24 bit va bene qualsiasi picco tra −1 e −12 dBFS. L’unico errore irreversibile è superare lo zero.</li>
<li>Quello che conta non sono i dB liberi, ma che sul master non ci sia un limiter e che il mix respiri.</li>
<li>In pratica: 32 bit float se puoi, altrimenti 24 bit con i picchi intorno a −3 o −6. E niente normalizzazione.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F24%2FVU_meter_%2526_Peak_lamp%252C_TL_Audio_VTC%252C_Metway_Studios.jpg%2F1920px-VU_meter_%2526_Peak_lamp%252C_TL_Audio_VTC%252C_Metway_Studios.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F24%2FVU_meter_%2526_Peak_lamp%252C_TL_Audio_VTC%252C_Metway_Studios.jpg%2F1920px-VU_meter_%2526_Peak_lamp%252C_TL_Audio_VTC%252C_Metway_Studios.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F24%2FVU_meter_%2526_Peak_lamp%252C_TL_Audio_VTC%252C_Metway_Studios.jpg%2F1920px-VU_meter_%2526_Peak_lamp%252C_TL_Audio_VTC%252C_Metway_Studios.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1050" alt="VU meter TL Audio illuminato con la spia di picco rossa accesa" loading="lazy" decoding="async"><figcaption>La spia PEAK di un banco analogico: lì superare il limite distorce sul serio. Dentro una DAW la storia è diversa. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:VU_meter_%26_Peak_lamp,_TL_Audio_VTC,_Metway_Studios.jpg" rel="noopener" target="_blank">Jeremy Keith</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

L’headroom è lo spazio tra il picco più alto del tuo mix e lo zero digitale. Se il picco arriva a −6 dBFS, hai 6 dB di headroom. Fin qui tutto semplice. Il problema è la regola che ci hanno costruito sopra: «lascia 6 dB, altrimenti il fonico non può lavorare».

Non è così. E si può misurare.

## La prova: un mix, sette livelli, tre formati

Per questo articolo la stessa traccia elettronica è stata esportata a livelli e formati diversi, riportata allo stesso volume e sottratta dall’originale. Quello che resta è la differenza: più il numero è basso, più i due file sono uguali. Sotto i −100 dB non la sente nessuno.

| File esportato | Picco | Differenza dall’originale | Si sente? |
|---|---|---|---|
| WAV 32 bit float | +6 dBFS | −152 dB | no |
| WAV 32 bit float | −6 dBFS | −152 dB | no |
| WAV 32 bit float | −24 dBFS | −152 dB | no |
| WAV 24 bit | 0 dBFS | −128 dB | no |
| WAV 24 bit | −6 dBFS | −121 dB | no |
| WAV 24 bit | −12 dBFS | −115 dB | no |
| WAV 24 bit | −24 dBFS | −103 dB | no |
| WAV 24 bit | 6 dB oltre lo zero | −29,5 dB | sì, è distorsione |
| WAV 16 bit | −6 dBFS | −79 dB | al limite, nelle code |

Due cose saltano all’occhio. La prima: a 32 bit float il livello non cambia niente, nemmeno sopra lo zero. La seconda: a 24 bit abbassare di 6 dB costa circa 6 dB di precisione, ma si parte da così in basso che non importa. L’unica riga da evitare è quella del file che ha superato lo zero: quei picchi tagliati non tornano più.

<blockquote class="pull">Un premaster troppo basso si alza in un secondo. Un premaster in clip non si ripara.</blockquote>

## Da dove viene la regola dei −6 dB

Ha tre origini, tutte ragionevoli e tutte superate:

- **I 16 bit.** Con meno risoluzione i livelli contavano di più, e si cercava un compromesso tra rumore e sicurezza.
- **L’analogico.** Banchi e nastri distorcono in modo progressivo vicino al limite, quindi si lavorava con margine.
- **La praticità.** Dire «lascia 6 dB» è più veloce che spiegare i formati, e tiene lontano chi esporta con un limiter a zero.

Come margine di sicurezza va ancora bene. Come requisito tecnico no: se il tuo mix ha i picchi a −2 dBFS ed è pulito, non serve abbassarlo per farmi contento.

## Quando il livello conta davvero

**Quando esporti a 24 bit.** Lì lo zero è un muro. Controlla che nessun canale del master sia andato in rosso, e guarda il file con il [misuratore LUFS](/it/strumenti/misuratore-lufs), che segnala i campioni in clip.

**Quando i plugin emulano hardware.** Un compressore o un nastro emulati reagiscono al livello in ingresso. Se il mix entra troppo forte, saturano prima di quanto vorresti. È il motivo vero per cui il [gain staging](/it/articoli/gain-staging-daw) resta importante.

**Quando si passa per l’analogico.** Nella mia catena il segnale esce dal computer ed entra in macchine vere: il livello giusto lo regolo io prima del convertitore, qualunque sia quello del file che mi hai mandato.

## Se il master è in rosso, cosa fai

Non abbassare i singoli fader: cambieresti il modo in cui le tracce spingono nei bus e nei compressori, quindi il mix. Metti un gain in fondo alla catena del master e togli i dB che servono, oppure esporta a 32 bit float. Il bilanciamento resta identico.

E se il rosso lo causa il limiter che hai messo «per sentire come viene», spegnilo prima di esportare. Mandami pure anche la versione con il limiter, come riferimento: mi dice dove vuoi arrivare.

## Cosa mandare al mastering

| Voce | Cosa va bene | Cosa evitare |
|---|---|---|
| Formato | WAV 32 bit float o 24 bit | MP3, WAV a 16 bit |
| Frequenza | quella del progetto | conversioni prima dell’invio |
| Picchi | sotto lo zero, meglio tra −1 e −12 dBFS | file in clip a 24 bit |
| Master | compressione leggera, se fa parte del suono | limiter, clipper, normalizzazione |
| Code | 2 secondi di silenzio in fondo | finale tagliato |

Gli altri errori che trovo più spesso sono in [gli errori nel premaster](/it/articoli/errori-premaster).

## Domande frequenti

**Quanti dB di headroom devo lasciare per il mastering?** Con un WAV a 24 bit resta tra −1 e −12 dBFS di picco, senza limiter. Con un WAV a 32 bit float il livello non fa differenza.

**−6 dBFS e −6 LUFS sono la stessa cosa?** No. I dBFS misurano il picco, i LUFS il volume percepito medio. Un mix con i picchi a −6 dBFS può stare a −18 LUFS. La differenza è spiegata in [i LUFS spiegati](/it/articoli/lufs-spiegati).

**Il mio mix supera lo zero nella DAW: è rovinato?** Se lo esporti a 32 bit float no, il segnale sopra lo zero resta intatto e si recupera abbassando il volume. Se lo esporti a 24 o 16 bit, i picchi vengono tagliati per sempre.

**Devo normalizzare prima di mandare il file?** No. La normalizzazione cambia solo il volume e può portare i picchi a zero senza darti nulla in cambio.

<div class="callout"><p><strong>Il mix è pronto e non sai se è al livello giusto?</strong> Mandamelo così com’è: controllo livelli, formato e clip prima di iniziare il master.</p><a class="cta" href="/it/mastering-online">Mastering online</a></div>
