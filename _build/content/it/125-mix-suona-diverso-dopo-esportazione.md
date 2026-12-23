---
slug: mix-suona-diverso-dopo-esportazione
title: "Perché il mix suona diverso dopo l’esportazione? Le cause, dalla più probabile"
seo_title: "Mix diverso dopo l’esportazione? Cause e soluzioni"
description: "Il mix esportato suona diverso dalla DAW? Le cause dalla più probabile, il null test in dieci minuti e le impostazioni di FL Studio, Logic e Ableton."
dek: "Nella DAW suona bene, il file esportato no. Prima di dare la colpa all’export, misura: nella maggior parte dei casi il file è identico, ed è cambiato tutto il resto."
date: 2026-12-23
category: tutorial
tutorial: true
howto:
  time: PT10M
  tools: ["DAW", "Il file esportato in WAV", "Un plugin gain con inversione di polarità"]
order: 66
---

<div class="howto-meta"><span><b>Tempo</b>10 minuti</span><span><b>Livello</b>Base</span><span><b>Serve</b>La tua sessione, il file esportato, un plugin gain</span></div>

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>Un WAV a 24 bit esportato bene è identico a quello che senti nella DAW: nella nostra prova la differenza è −136 dB, cioè niente.</li>
<li>Le cause vere sono quasi sempre il lettore (equalizzatore, volume automatico, audio spaziale) o un volume d’ascolto diverso.</li>
<li>Subito dopo: correzione della stanza attiva sul master, MP3 al posto del WAV, normalizzazione accesa.</li>
<li>Il null test ti dice in dieci minuti se il file è davvero diverso. Se si annulla, l’export non c’entra.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa2%2FThe_Sanctuary_Studio_Project.jpg%2F1920px-The_Sanctuary_Studio_Project.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa2%2FThe_Sanctuary_Studio_Project.jpg%2F1920px-The_Sanctuary_Studio_Project.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa2%2FThe_Sanctuary_Studio_Project.jpg%2F1920px-The_Sanctuary_Studio_Project.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1046" alt="Home studio con schermo, controller, tastiera e casse monitor" loading="lazy" decoding="async"><figcaption>Nella DAW ascolti attraverso una catena precisa. Il lettore del telefono ne usa un’altra. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:The_Sanctuary_Studio_Project.jpg" rel="noopener" target="_blank">Pwoolfy</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0/" rel="noopener" target="_blank">CC BY-SA 3.0</a>, via Wikimedia Commons</span></figcaption></figure>

È una delle domande che ricevo più spesso, e la sensazione è reale: riapri il file il giorno dopo e le basse non ci sono più, la voce è arretrata, tutto sembra più piccolo. Ma tra «suona diverso» e «è diverso» passa molta strada.

## Quanto cambia davvero un file esportato

Per questo articolo lo stesso master è stato esportato in vari formati e sottratto dall’originale. Più il numero è basso, più i due file sono uguali:

| Cosa cambia | Differenza | Si sente? |
|---|---|---|
| WAV 24 bit | −136 dB | no |
| Conversione 44,1 → 48 → 44,1 kHz, fatta bene | −154 dB | no |
| WAV 16 bit con dither | −88 dB | no |
| Solo il volume, +0,1 dB | −39 dB | no |
| Ogg Vorbis 320 kbps | −31 dB | quasi mai |
| Solo il volume, +0,5 dB | −24,5 dB | sì, sembra «meglio» |
| MP3 320 kbps | −22 dB | di rado |
| MP3 128 kbps | −16 dB | sì, su piatti e ambienti |

La riga più istruttiva è quella del volume. Mezzo decibel in più crea una differenza maggiore di una codifica Ogg a 320 kbps, e l’orecchio lo scambia per qualità. Se il file esportato è appena più basso della sessione, ti sembrerà peggiore anche se è perfetto.

<blockquote class="pull">Se due file non suonano allo stesso volume, non stai confrontando il suono. Stai confrontando il volume.</blockquote>

## Le cause, dalla più probabile

**Il lettore modifica il suono.** Verifica volume automatico, equalizzatore, «migliora l’audio», audio spaziale sulle cuffie. Sui telefoni e su Windows uno di questi è spesso attivo senza che tu l’abbia scelto.

**La correzione della stanza.** Se usi un software di correzione per casse o cuffie sul canale master, hai due rischi: lo esporti dentro il file, oppure lo senti nella DAW e non nel lettore. Va messo sull’uscita di ascolto, mai sul master che esporti.

**Un formato compresso.** Confronta sempre il WAV, non l’MP3 e non il file che l’app di messaggistica ha ricompresso.

**La normalizzazione.** Se è attiva, il file esce più forte o più piano della sessione. Tienila spenta.

**Il punto di fine.** Se esporti solo la regione del ciclo, tagli la coda dell’ultimo riverbero e l’attacco del primo colpo.

**Plugin che cambiano a ogni passaggio.** Chorus, nastri, LFO liberi e strumenti con campioni casuali non suonano mai due volte uguali. L’export è una ripresa diversa, non una sbagliata.

**Hardware e plugin in modalità render.** Gli insert esterni vogliono un bounce in tempo reale. Alcuni plugin alzano la qualità solo in esportazione, quindi il file può risultare un filo più dolce.

**Frequenza di campionamento sbagliata.** Un file a 48 kHz letto come 44,1 suona più lento e quasi un semitono e mezzo più basso. È raro, ma inconfondibile.

## Il null test, passo per passo

<ol class="steps-list">
<li><div><h3>Esporta in WAV</h3><p>24 o 32 bit, alla frequenza della sessione, senza normalizzazione e senza dither.</p></div></li>
<li><div><h3>Rimetti il file nella sessione</h3><p>Su una traccia nuova, allineato al campione con l’inizio dell’export, senza plugin e con il fader a zero. Deve saltare gli effetti del master.</p></div></li>
<li><div><h3>Inverti la polarità</h3><p>Con un plugin gain inverti la fase del file esportato e fai partire tutto insieme alla sessione.</p></div></li>
<li><div><h3>Ascolta il silenzio</h3><p>Se non senti nulla, o solo un fruscio lontanissimo, il file è identico: il problema è nel modo in cui lo ascolti. Se senti il brano sottile in sottofondo, alza o abbassa il file di pochi decimi finché sparisce: era solo volume.</p></div></li>
<li><div><h3>Leggi quello che resta</h3><p>Se rimangono solo riverberi e modulazioni, sono plugin che cambiano a ogni passaggio. Se rimane una traccia intera, era in mute, in solo o fuori dall’area di esportazione.</p></div></li>
</ol>

## Le impostazioni giuste nella tua DAW

| DAW | Controlla |
|---|---|
| FL Studio | Tail su «Leave remainder», ricampionamento su un valore sinc alto, WAV a 24 o 32 bit |
| Logic Pro | Normalize su Off, «Include Audio Tail» attivo, Offline o Realtime se usi hardware |
| Ableton Live | Normalize spento, durata impostata con qualche battuta in più, frequenza uguale al progetto |
| Pro Tools | Bounce Mix dall’uscita giusta, formato interleaved, selezione con la coda |

Se stai preparando le tracce per un fonico, la guida completa è [come esportare le tracce per mix e mastering](/it/articoli/esportare-tracce-mix-mastering).

## E se il file è uguale ma in macchina suona male?

Allora l’export è innocente e il problema è la traduzione: il tuo ascolto ti nasconde qualcosa. È un’altra storia, e la racconto in [perché una canzone suona diversa in macchina](/it/articoli/perche-una-canzone-suona-diversa-in-macchina).

## Domande frequenti

**Perché il mio brano suona più piano dopo l’export?** Di solito perché il lettore applica una normalizzazione, oppure perché nella DAW ascoltavi con il master alzato dopo il fader. Misura il file con il [misuratore LUFS](/it/strumenti/misuratore-lufs) e confronta con la sessione.

**In FL Studio l’export suona diverso, perché?** Le cause tipiche sono la coda tagliata, il ricampionamento impostato basso e i plugin con qualità diversa in tempo reale e in render. Esporta in WAV e fai il null test.

**Meglio esportare offline o in tempo reale?** Il risultato è lo stesso. Il tempo reale serve solo se hai hardware esterno negli insert.

**L’MP3 a 320 kbps rovina il mix?** Quasi nessuno lo distingue in un ascolto normale. Ma per confrontare o per il mastering usa sempre il WAV.

<div class="callout"><p><strong>Vuoi un parere su un file che non ti convince?</strong> Mandami il WAV: ti dico se il problema è nel file, nel mix o nell’ascolto.</p><a class="cta" href="/it/feedback-mix">Feedback sul mix</a></div>
