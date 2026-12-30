---
slug: cassa-e-basso-nel-mix
title: "Cassa e basso nel mix: come farli convivere, con la prova della fase"
seo_title: "Cassa e basso nel mix: EQ, fase e sidechain"
description: "Come mixare cassa e basso senza che si coprano: chi comanda sotto, tabella EQ per genere, fase, sidechain e controllo in mono. Con una misura: 5 dB solo di fase."
dek: "Se le basse sono confuse, di solito si prende l’EQ. Spesso il problema è prima: due suoni sulla stessa nota che si tirano in direzioni opposte."
date: 2026-12-23
category: mixing
tutorial: true
howto:
  time: PT45M
  tools: ["DAW", "EQ", "Compressore con sidechain", "Correlatore di fase", "Cuffie o sub"]
order: 60
---

<div class="howto-meta"><span><b>Tempo</b>45 minuti</span><span><b>Livello</b>Intermedio</span><span><b>Serve</b>Le tracce separate di cassa e basso, un EQ, un sidechain, un controllo in mono</span></div>

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>Decidi chi sta sotto: o la cassa ha il sub e il basso parte più su, o il contrario. Mai tutti e due.</li>
<li>Prima dell’EQ controlla la fase. Nella nostra prova, spostando solo la fase del basso, l’energia sotto i 120 Hz cambia di 5,2 dB.</li>
<li>Sidechain breve: 3-6 dB di riduzione che si chiude entro un ottavo di battuta.</li>
<li>Sotto i 100-120 Hz tieni tutto in mono, e ascolta anche su una cassa piccola.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F95%2FRolandTR-909-front.jpg%2F1920px-RolandTR-909-front.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F95%2FRolandTR-909-front.jpg%2F1920px-RolandTR-909-front.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F95%2FRolandTR-909-front.jpg%2F1920px-RolandTR-909-front.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="821" alt="Drum machine Roland TR-909 vista dall’alto" loading="lazy" decoding="async"><figcaption>La TR-909: la sua cassa scende di tono in pochi millisecondi. È lì che decidi quanto spazio lasciare al basso. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:RolandTR-909-front.jpg" rel="noopener" target="_blank">909 bd</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0/" rel="noopener" target="_blank">CC BY-SA 3.0</a>, via Wikimedia Commons</span></figcaption></figure>

Cassa e basso si dividono due ottave scarse, dove l’orecchio fatica a separare i suoni e dove le casse di casa mentono di più. È il punto in cui si decide se un brano spinge o rimbomba. E quasi sempre si parte dall’attrezzo sbagliato.

## Prima la fase, poi l’EQ

Due suoni sulla stessa frequenza non si sommano per forza. Se le onde salgono insieme, il risultato è più forte. Se una sale mentre l’altra scende, si cancellano. Con due toni uguali va così:

| Sfasamento | Somma | A 50 Hz corrisponde a |
|---|---|---|
| 0° | +6 dB | 0 ms |
| 90° | +3 dB | 5 ms |
| 120° | 0 dB | 6,7 ms |
| 150° | −5,7 dB | 8,3 ms |
| 180° | silenzio | 10 ms |

Pochi millisecondi, quindi. Per questo articolo abbiamo messo insieme una cassa sintetica che scende a 50 Hz e un basso fermo sulla stessa nota, poi abbiamo spostato solo la fase del basso, senza toccare i volumi. L’energia tra 30 e 120 Hz è cambiata di **5,2 dB** fra il caso migliore e il peggiore. Nessun EQ sistema una differenza così: puoi alzare 50 Hz quanto vuoi, se le due onde si annullano.

<blockquote class="pull">Prima di alzare le basse, controlla che cassa e basso non si stiano cancellando.</blockquote>

## Il metodo, passo per passo

<ol class="steps-list">
<li><div><h3>Scegli chi comanda sotto</h3><p>Ascolta il brano e decidi. Se il basso è lungo e melodico, il sub è suo e la cassa vive tra 60 e 100 Hz. Se il basso è corto o ritmico, la cassa può scendere a 45-55 Hz e il basso parte da sopra.</p></div></li>
<li><div><h3>Accorda la cassa</h3><p>Una cassa stonata rispetto al basso batte sempre male. Portala sulla tonica o sulla quinta: c’è il tutorial su come <a href="/it/articoli/accordare-kick-808">accordare kick e 808</a>, con lo strumento per <a href="/it/strumenti/accordatura-kick-808">trovare la nota</a>.</p></div></li>
<li><div><h3>Controlla la fase</h3><p>Metti in loop una battuta, ascolta in mono e inverti la polarità del basso. Se con l’inversione il suono diventa più pieno, lasciala. Poi prova a spostare il basso di 1-5 ms avanti e indietro e tieni la posizione dove senti più peso.</p></div></li>
<li><div><h3>Togli prima di aggiungere</h3><p>Passa-alto su chi non ha il sub. Poi un taglio di 2-4 dB sul basso alla frequenza fondamentale della cassa, e un taglio sulla cassa dove il basso ha il corpo, di solito tra 100 e 200 Hz.</p></div></li>
<li><div><h3>Usa il sidechain come un respiro</h3><p>Compressore sul basso, comandato dalla cassa: attacco veloce, 3-6 dB di riduzione, release che finisce entro un ottavo. A 124 BPM sono 242 ms, li trovi nella <a href="/it/articoli/tabella-bpm-millisecondi-delay">tabella dei BPM</a>.</p></div></li>
<li><div><h3>Aggiungi armoniche al basso</h3><p>Sulle casse piccole i 50 Hz non esistono. Un po’ di saturazione crea armoniche tra 100 e 400 Hz e il basso si sente anche dal telefono, senza alzare il sub.</p></div></li>
<li><div><h3>Chiudi in mono sotto i 120 Hz</h3><p>Tieni al centro tutto quello che sta sotto. Controlla con l’<a href="/it/strumenti/analizzatore-fase-stereo">analizzatore di fase</a>: sulle basse la correlazione deve restare vicino a +1.</p></div></li>
</ol>

## Valori di partenza per genere

| Genere | Cassa | Basso | Sidechain |
|---|---|---|---|
| House, tech house | 50-60 Hz, attacco a 3-4 kHz | corpo 80-150 Hz | 3-5 dB, veloce |
| Techno | 45-55 Hz, più rumble | dietro la cassa, spesso è il rumble | 5-8 dB |
| Afro e melodic house | 50-60 Hz, corta | sub lungo 40-55 Hz | 4-6 dB, morbido |
| Trap, hip hop | 80-100 Hz, clic a 2-5 kHz | 808 da 35-60 Hz | 1-3 dB, o niente |
| Pop | 60-80 Hz | 80-200 Hz, armoniche fino a 1 kHz | 1-3 dB |
| Rock, basso elettrico | 60-80 Hz, battente a 3-5 kHz | 80-250 Hz | raro, meglio l’EQ |

Sono punti di partenza, non preset: la nota del brano cambia tutto. Per la melodic techno ho scritto una guida a parte sulle [basse nella melodic techno](/it/articoli/basse-melodic-techno). Come suonano in un brano finito lo senti in [mix e mastering house e tech house](/it/mix-mastering-house-tech-house).

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F9%2F99%2FRoland_TB-303_Bass_Line_Computer_Controlled.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F9%2F99%2FRoland_TB-303_Bass_Line_Computer_Controlled.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F9%2F99%2FRoland_TB-303_Bass_Line_Computer_Controlled.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1050" alt="Sintetizzatore di basso Roland TB-303" loading="lazy" decoding="async"><figcaption>La TB-303 lavora soprattutto sulle armoniche: per questo convive così bene con una cassa piena sotto. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Roland_TB-303_Bass_Line_Computer_Controlled.jpg" rel="noopener" target="_blank">eternal jamzzzz</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## Come capire se funziona

**A volume basso.** Se la cassa si segue anche piano, il rapporto è giusto. Se sparisce, le manca l’attacco, non il sub.

**Sul telefono.** Devi capire la linea di basso. Se la perdi, mancano le armoniche.

**Con un riferimento.** Confronta le basse con un brano del tuo genere allo stesso volume: è il modo più veloce per scoprire che ne hai troppe.

## Domande frequenti

**A che frequenza si separano cassa e basso?** Non esiste un valore fisso. Dai la prima ottava, sotto i 60 Hz circa, a uno solo dei due, e fai lavorare l’altro sopra.

**Il sidechain è obbligatorio?** No. Se cassa e basso non suonano insieme, o se l’arrangiamento li alterna, non serve. È indispensabile quando il basso è lungo e continuo.

**Meglio passa-alto sul basso o sulla cassa?** Su quello che non ha il sub. Metterlo su tutti e due allo stesso punto svuota il brano.

**Le basse vanno sempre in mono?** Sotto i 100-120 Hz sì, per i club, il vinile e le casse piccole. Le armoniche del basso possono aprirsi ai lati.

<div class="callout"><p><strong>Le basse in studio suonano bene e fuori no?</strong> È il punto che curo di più: rapporto cassa e basso, fase e tenuta su ogni impianto.</p><a class="cta" href="/it/mix-e-mastering-online">Mix e mastering online</a></div>
