---
slug: frequenza-di-campionamento-44-48-96-khz
group: frequenza-campionamento-44-48-96
title: "44,1, 48 o 96 kHz: a che frequenza di campionamento registrare e mixare?"
seo_title: "Frequenza di campionamento: 44,1, 48 o 96 kHz per fare musica"
description: "44,1, 48 o 96 kHz? Cosa cambia davvero la frequenza di campionamento, quando una frequenza più alta aiuta i plugin, perché il sovracampionamento non aggiunge nulla e quale usare per registrare, mixare e consegnare il master."
dek: "I numeri più alti sulla carta sembrano migliori. In una sessione vera la frequenza giusta è quella che serve al progetto, e cambiarla a metà è l’unico vero errore."
date: 2026-11-13
category: mixing
order: 46
---

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>La frequenza di campionamento fissa la frequenza più alta che un file può contenere: circa 22 kHz a 44,1 kHz, 24 kHz a 48 kHz, 48 kHz a 96 kHz.</li>
<li>Per quasi tutta la musica 44,1 o 48 kHz bastano; 48 kHz è lo standard quando la musica andrà con un video.</li>
<li>Scegli una frequenza all’inizio, tienila fino al master e non convertire mai una registrazione finita a una frequenza più alta sperando che suoni meglio.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F26%2FTASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional%252C_US-2x2_USB_Audio_Interface%252C_TM-80_Condenser_Microphone%252C_TH-02_Headphone_-_2017_NAMM_Show_%25282017-01-20_15.52.21_by_Pete_Brown_%2540_Flickr_32473938735%2529.jpg%2F1920px-TASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional%252C_US-2x2_USB_Audio_Interface%252C_TM-80_Condenser_Microphone%252C_TH-02_Headphone_-_2017_NAMM_Show_%25282017-01-20_15.52.21_by_Pete_Brown_%2540_Flickr_32473938735%2529.jpg&amp;w=1400&amp;q=82" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F26%2FTASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional%252C_US-2x2_USB_Audio_Interface%252C_TM-80_Condenser_Microphone%252C_TH-02_Headphone_-_2017_NAMM_Show_%25282017-01-20_15.52.21_by_Pete_Brown_%2540_Flickr_32473938735%2529.jpg%2F1920px-TASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional%252C_US-2x2_USB_Audio_Interface%252C_TM-80_Condenser_Microphone%252C_TH-02_Headphone_-_2017_NAMM_Show_%25282017-01-20_15.52.21_by_Pete_Brown_%2540_Flickr_32473938735%2529.jpg&amp;w=800&amp;q=82 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F26%2FTASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional%252C_US-2x2_USB_Audio_Interface%252C_TM-80_Condenser_Microphone%252C_TH-02_Headphone_-_2017_NAMM_Show_%25282017-01-20_15.52.21_by_Pete_Brown_%2540_Flickr_32473938735%2529.jpg%2F1920px-TASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional%252C_US-2x2_USB_Audio_Interface%252C_TM-80_Condenser_Microphone%252C_TH-02_Headphone_-_2017_NAMM_Show_%25282017-01-20_15.52.21_by_Pete_Brown_%2540_Flickr_32473938735%2529.jpg&amp;w=1400&amp;q=82 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Postazione di registrazione compatta con scheda audio USB, microfono a condensatore e cuffie" loading="lazy" decoding="async"><figcaption>La frequenza di campionamento si imposta nella sessione e sulla scheda audio prima della prima ripresa. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:TASCAM_Track_Factory_Project_-_Intel_NUC_TASCAM_ver._pre-loaded_with_SONAR_Professional,_US-2x2_USB_Audio_Interface,_TM-80_Condenser_Microphone,_TH-02_Headphone_-_2017_NAMM_Show_(2017-01-20_15.52.21_by_Pete_Brown_%40_Flickr_32473938735).jpg" rel="noopener" target="_blank">Pete Brown</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

“Devo registrare a 96 kHz?” salta fuori in quasi ogni conversazione con un produttore che sta allestendo lo studio in casa. La risposta onesta è che la frequenza di campionamento conta meno di quanto si pensi, ma conta in punti precisi.

## Cos’è la frequenza di campionamento

L’audio digitale misura il segnale molte volte al secondo. Per memorizzare una frequenza servono almeno due campioni per ciclo, quindi la frequenza più alta che un file può contenere è metà della frequenza di campionamento:

| Frequenza di campionamento | Frequenza più alta | Uso tipico |
|---|---|---|
| 44,1 kHz | circa 22 kHz | musica, CD |
| 48 kHz | circa 24 kHz | musica, video, broadcast |
| 88,2 / 96 kHz | circa 44 / 48 kHz | registrazione ad alta risoluzione, alcune lavorazioni |

L’udito umano finisce intorno ai 20 kHz, e per la maggior parte degli adulti molto prima. Quindi 44,1 kHz copre già tutto ciò che sentiamo.

## Dove una frequenza più alta aiuta

**Dentro alcuni plugin.** I processi che creano nuove armoniche, come saturazione, distorsione, clipping e compressione aggressiva, possono generare frequenze oltre il limite, che ricadono verso il basso come aliasing. Con una sessione a frequenza più alta c’è più spazio prima che succeda. Quasi tutti i buoni plugin oggi risolvono con il sovracampionamento interno, ed è per questo che una sessione a 48 kHz di solito suona come una a 96 kHz.

**Time stretching e pitch shifting estremi.** Rallentare molto una registrazione, come nel sound design, beneficia delle informazioni in più.

## Quanto costa una frequenza più alta

Raddoppia la frequenza e raddoppi il carico sul processore e lo spazio su disco. Un file stereo a 24 bit e 96 kHz occupa il doppio dello stesso file a 48 kHz, e una sessione grande diventa più pesante senza un guadagno udibile. Puoi controllare le dimensioni con il [calcolatore della dimensione dei file audio](/it/strumenti/calcolatore-dimensione-file-audio).

## Cosa consiglio

- **Scegli all’inizio.** 44,1 kHz per progetti solo musicali, 48 kHz se ci sarà un video, oppure semplicemente 48 kHz per tutto.
- **Tienila fino alla fine.** Esporta le stem alla frequenza della sessione, come spiego in [come esportare le tracce per mix e mastering](/it/articoli/esportare-tracce-mix-mastering).
- **Non sovracampionare mai per “migliorare” un file.** Convertire da 44,1 a 96 kHz non aggiunge informazione, solo file più grandi.
- **Consegna alla frequenza della sessione.** Il master può restare a quella frequenza a 24 bit; i distributori e [Apple Digital Masters](/it/articoli/apple-digital-masters-spiegato) accettano file ad alta risoluzione.

<blockquote class="pull">La risoluzione in bit e una buona conversione contano più di un numero grande sulla frequenza di campionamento.</blockquote>

<div class="callout">Non sei sicuro che le tue sessioni siano impostate bene prima di mandarle al mix? Chiedimelo prima di esportare. <a class="cta" href="/it/#contact">Scrivimi</a></div>

A parità di buffer, a 96 kHz la latenza si dimezza: i numeri sono nella [tabella della latenza](/it/articoli/latenza-scheda-audio-buffer).

## Domande frequenti

**96 kHz suona meglio di 48 kHz?** Negli ascolti alla cieca la differenza sulla musica finita è minima o assente. Il vantaggio sta dentro alcune elaborazioni, non nella riproduzione.

**Posso mescolare file a 44,1 e 48 kHz nella stessa sessione?** La DAW li convertirà, ma è meglio convertirli di proposito con un buon convertitore prima di importarli, non al volo.

**Che frequenza per Spotify?** I distributori di solito accettano 44,1 kHz o più. Spotify riproduce le sue versioni codificate, quindi consegna il miglior file che hai alla sua frequenza originale.
