---
slug: intonare-la-voce-con-melodyne
title: "Intonare la voce con Melodyne: naturale, non robotica"
seo_title: "Intonare la voce con Melodyne: guida pratica"
description: "Correzione nota per nota, centro dell’intonazione, vibrato, transizioni, sibilanti e timing: come intonare la voce con Melodyne 5 senza che suoni artificiale."
dek: "L’intonazione perfetta non esiste, e non serve. Serve una voce che suoni intonata e viva. Ecco il metodo che uso con Melodyne su ogni voce che mixo."
date: 2026-11-26
category: tutorial
tutorial: true
howto:
  time: PT45M
  tools: ["Melodyne 5", "DAW con supporto ARA", "Cuffie o monitor"]
order: 0
---

<div class="howto-meta"><span><b>Tempo</b>30-60 minuti per una voce principale</span><span><b>Livello</b>Intermedio</span><span><b>Serve</b>Melodyne 5 e un DAW, meglio se con integrazione ARA</span></div>

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>Si corregge nota per nota, non selezionando tutto e agganciando al 100%.</li>
<li>Il vibrato e le transizioni tra le note sono lo stile del cantante: si ritoccano, non si cancellano.</li>
<li>Formanti e sibilanti vanno controllati a parte, prima del de-esser e della compressione.</li>
<li>Il giudizio finale si dà nel mix, a pari volume con l’originale.</li>
</ul></div>

L’intonazione della voce è compresa in ogni mix che faccio, e quasi sempre la faccio con Melodyne. Non perché l’Auto-Tune sia sbagliato: è uno strumento diverso, con un altro scopo. L’Auto-Tune in tempo reale è spesso un effetto, una parte del suono del rap e della trap. Melodyne è un lavoro di cesello: si guarda ogni nota, si decide cosa correggere e cosa lasciare.

La differenza tra una voce intonata e una voce robotica non sta nel software, ma in quanto si corregge. Una voce perfettamente piatta su ogni semitono suona finta anche con il miglior algoritmo del mondo.

<figure class="fig-plugin"><img src="/.netlify/images?url=https%3A%2F%2Fassets.celemony.com%2Fcode%2FCMS-Shoprahmen-M5%3Flanguage%3Den%26dppx%3D2x&amp;w=1200&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fassets.celemony.com%2Fcode%2FCMS-Shoprahmen-M5%3Flanguage%3Den%26dppx%3D2x&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fassets.celemony.com%2Fcode%2FCMS-Shoprahmen-M5%3Flanguage%3Den%26dppx%3D2x&amp;w=1200&amp;q=80 1200w" sizes="(max-width: 760px) 100vw, 760px" alt="Finestra di Melodyne 5 con le note della voce visualizzate come blob sulla griglia" width="1200" height="700" loading="lazy" decoding="async"><figcaption>Melodyne 5: ogni nota cantata diventa un blob che si può spostare, allungare e rifinire. <span class="credit">Immagine: <a href="https://www.celemony.com/en/melodyne/what-can-melodyne-do" rel="noopener" target="_blank">Celemony</a>, materiale stampa</span></figcaption></figure>

## Il metodo in otto passaggi

<ol class="steps-list">
<li><div><h3>Prepara la traccia</h3><p>Fai prima il comping: scegli le parti migliori e uniscile in una sola traccia. Poi apri Melodyne, in ARA se il tuo DAW lo supporta (Logic Pro, Pro Tools, Cubase e Studio One, tra gli altri), così le modifiche seguono la sessione senza esportare nulla.</p></div></li>
<li><div><h3>Controlla il rilevamento</h3><p>Usa l’algoritmo Melodic per le voci. Verifica che le note siano divise dove il cantante cambia nota e che le sibilanti siano riconosciute come tali: in Melodyne 5 appaiono tratteggiate e non vengono toccate dalle correzioni di intonazione. Dove una nota è spezzata male, sistemala con lo strumento di separazione.</p></div></li>
<li><div><h3>Imposta la tonalità</h3><p>Fai riconoscere la scala o impostala tu, così la griglia aggancia le note della tonalità del brano e non semitoni a caso. Se non conosci la tonalità, trovala con il <a href="/it/strumenti/misuratore-lufs">misuratore LUFS con rilevamento della tonalità</a>.</p></div></li>
<li><div><h3>Correggi nota per nota</h3><p>Con lo strumento di intonazione, un doppio clic porta il centro della nota sul semitono più vicino. Fallo solo sulle note che suonano davvero calanti o crescenti, ascoltando. Le note brevi e di passaggio spesso stanno meglio come sono.</p></div></li>
<li><div><h3>Rispetta vibrato e deriva</h3><p>Il cursore di deriva dell’intonazione stabilizza le note che ondeggiano lentamente: usalo a metà, non al massimo. Il vibrato si regola con lo strumento di modulazione: riducilo solo se è troppo largo. Una voce senza movimento sembra campionata.</p></div></li>
<li><div><h3>Cura le transizioni</h3><p>Il modo in cui il cantante scivola da una nota all’altra è il suo stile. Se una transizione suona strana dopo la correzione, ammorbidiscila o accorciala, ma non eliminarla.</p></div></li>
<li><div><h3>Formanti, sibilanti e timing</h3><p>Se sposti una nota di più di un semitono, controlla le formanti per evitare l’effetto «voce di cartone animato». Abbassa le S troppo forti con il bilanciamento delle sibilanti, prima del <a href="/it/articoli/de-esser-sibilanti">de-esser</a>. Sul timing correggi solo gli attacchi evidentemente fuori: il groove della voce non va quantizzato.</p></div></li>
<li><div><h3>Ascolta nel mix e confronta</h3><p>Ascolta la voce con tutto il brano, poi confronta con l’originale a pari volume. Se senti la correzione, hai corretto troppo. Se non la senti ma la voce ora sta sulla musica, hai finito.</p></div></li>
</ol>

## Problema per problema

| Problema | Strumento di Melodyne | Come usarlo |
|---|---|---|
| Nota calante o crescente | strumento di intonazione | doppio clic sulla nota, poi ritocco a orecchio |
| La nota ondeggia lentamente | deriva dell’intonazione | riduzione parziale, mai al 100% |
| Vibrato troppo largo | modulazione dell’intonazione | riduzione leggera |
| Voce innaturale dopo uno spostamento | formanti | riporta le formanti verso l’originale |
| S e Z troppo forti | bilanciamento delle sibilanti | abbassa la parte sibilante della nota |
| Attacco in ritardo | strumento di timing | sposta solo l’attacco, non tutta la frase |
| Note troppo forti o deboli | ampiezza e macro di livellamento | uniforma senza appiattire la dinamica |

<figure class="fig-plugin"><img src="/.netlify/images?url=https%3A%2F%2Fassets.celemony.com%2Fcode%2FCMS-Toolkit_M5%3Flanguage%3Den%26dppx%3D2x&amp;w=938&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fassets.celemony.com%2Fcode%2FCMS-Toolkit_M5%3Flanguage%3Den%26dppx%3D2x&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fassets.celemony.com%2Fcode%2FCMS-Toolkit_M5%3Flanguage%3Den%26dppx%3D2x&amp;w=938&amp;q=80 938w" sizes="(max-width: 760px) 100vw, 760px" alt="Blob di una nota con curva di intonazione e palette degli strumenti di Melodyne" width="938" height="697" loading="lazy" decoding="async"><figcaption>La curva dentro il blob mostra vibrato e deriva della nota: sono loro, più del centro, a far sembrare una voce vera. <span class="credit">Immagine: <a href="https://www.celemony.com/en/melodyne/what-can-melodyne-do" rel="noopener" target="_blank">Celemony</a>, materiale stampa</span></figcaption></figure>

<blockquote class="pull">Se senti la correzione, hai corretto troppo.</blockquote>

## Melodyne o Auto-Tune?

| | Melodyne | Auto-Tune in tempo reale |
|---|---|---|
| Come lavora | nota per nota, sulla registrazione | in tempo reale, mentre la voce suona |
| Risultato tipico | naturale, invisibile | da trasparente a effetto evidente |
| Controllo | totale su ogni nota | parametri globali per tutta la traccia |
| Quando lo uso | voci pop, R&B, rock, cori | rap, trap, quando l’effetto fa parte del suono |

Spesso li uso insieme: Melodyne per sistemare le note che servono, l’Auto-Tune come colore. Come lo imposto nel rap e nella trap lo racconto nell’articolo sulla [voce rap e trap con Auto-Tune](/it/articoli/voce-rap-trap-autotune).

## Gli errori più comuni

**Selezionare tutto e agganciare al 100%.** È il modo più veloce per ottenere una voce robotica.

**Correggere in solo.** Molte micro-imprecisioni scompaiono con la musica sotto. Correggi quello che si sente nel mix.

**Dimenticare i cori.** Le doppie e le armonie, se non sono coerenti con la voce principale, creano battimenti che sembrano stonature.

**Partire da una registrazione con troppo riverbero.** Melodyne rileva peggio le note e gli artefatti aumentano. Per questo conta [registrare bene la voce](/it/articoli/come-registrare-la-voce-a-casa) già in partenza.

## Domande frequenti

**Melodyne fa sembrare la voce finta?** Solo se si corregge troppo. Lavorando nota per nota e lasciando vibrato e transizioni, la correzione non si sente.

**Quale versione di Melodyne serve per la voce?** Per una voce principale bastano le funzioni di intonazione e timing delle versioni base. Le versioni superiori aggiungono gli strumenti avanzati e il lavoro su più tracce insieme.

**Meglio Melodyne o Auto-Tune?** Melodyne per un risultato naturale e preciso, l’Auto-Tune quando l’effetto fa parte del suono. Molti mix li usano entrambi.

**Quanto tempo serve per intonare una voce?** Per una voce principale di tre minuti, da trenta a sessanta minuti di lavoro attento. Le parti difficili richiedono di più.

<div class="callout"><p><strong>Vuoi una voce intonata che suoni ancora umana?</strong> Intonazione nota per nota con Melodyne, compresa nel mix, insieme a compressione, spazio e catena analogica.</p><a class="cta" href="/it/mix-e-mastering-online">Mix e mastering online</a></div>

## Fonti

- [Celemony, cosa può fare Melodyne](https://www.celemony.com/en/melodyne/what-can-melodyne-do)
- [Celemony Help Center, cronologia delle versioni di Melodyne 5](https://helpcenter.celemony.com/M5/doc/melodyneStudio5/en/M5tour_VersionHistory)
