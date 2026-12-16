---
slug: trucco-pultec-basse-frequenze
title: "Il trucco del Pultec: alzare e tagliare le basse nello stesso punto"
seo_title: "Il trucco del Pultec: come usarlo su cassa, basso e mix"
description: "Cos’è il trucco del Pultec, perché boost e attenuazione sulla stessa frequenza non si annullano e come impostarlo su cassa, basso, 808 e bus del mix, con i valori di partenza."
dek: "Il manuale dice di non farlo. Da più di sessant’anni i fonici lo fanno lo stesso: boost e taglio sulla stessa frequenza, per basse più piene e più strette nello stesso momento."
date: 2026-12-12
category: mixing
tutorial: true
howto:
  time: PT15M
  tools: ["EQ in stile Pultec EQP-1A, hardware o plugin", "DAW", "Analizzatore di spettro"]
order: 46
---

<div class="howto-meta"><span><b>Tempo</b>15 minuti</span><span><b>Livello</b>Intermedio</span><span><b>Serve</b>Un EQ in stile Pultec, hardware o plugin</span></div>

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>Sul Pultec EQP-1A boost e attenuazione delle basse sono due manopole separate sulla stessa frequenza, e le due curve non hanno la stessa forma: per questo non si annullano.</li>
<li>Usate insieme danno una spinta sotto la frequenza scelta e un avvallamento poco sopra: più peso e meno fango, nello stesso gesto.</li>
<li>Punto di partenza: 30 o 60 Hz sulla cassa, 60 o 100 Hz sul basso, boost intorno a 4 e attenuazione un paio di tacche sotto.</li>
<li>Confronta sempre a pari volume e controlla il risultato in mono e su casse piccole.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fba%2FPultec_EQP1.jpg%2F1920px-Pultec_EQP1.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fba%2FPultec_EQP1.jpg%2F1920px-Pultec_EQP1.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fba%2FPultec_EQP1.jpg%2F1920px-Pultec_EQP1.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1050" alt="Equalizzatore valvolare Pultec della serie EQP-1 acceso in un rack di studio" loading="lazy" decoding="async"><figcaption>Un Pultec della serie EQP-1: a sinistra la sezione delle basse, con boost e attenuazione su due manopole separate. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Pultec_EQP1.jpg" rel="noopener" target="_blank">The Midnite Wolf</a>, <a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener" target="_blank">CC0</a>, via Wikimedia Commons</span></figcaption></figure>

Il Pultec EQP-1A è un equalizzatore passivo con uno stadio valvolare che recupera il livello perso dal circuito. Pulse Techniques lo chiamava «program equalizer», un EQ per dare il tocco finale a un programma intero. Nel mio studio c’è un Pultec hardware vero nella catena analogica, e il gesto che uso di più è proprio quello che il manuale sconsiglia: alzare e tagliare le basse sulla stessa frequenza.

Si chiama trucco del Pultec, o Pultec low-end trick. Funziona su cassa, basso, 808 e bus del mix, e si può ricreare anche con le emulazioni. Ma prima conviene capire perché funziona, altrimenti diventa un preset che si applica a caso.

## Come funziona la sezione delle basse

La sezione delle basse dell’EQP-1A ha tre comandi: una manopola che sceglie la frequenza tra 20, 30, 60 e 100 Hz, una manopola di boost e una di attenuazione. A differenza di quasi tutti gli EQ moderni, alzare e tagliare non sono le due direzioni della stessa manopola: sono due circuiti diversi che condividono la frequenza.

| Comando | Cosa fa | Valori |
|---|---|---|
| Frequenza (CPS) | sceglie dove lavorano boost e attenuazione | 20, 30, 60, 100 Hz |
| Boost | scaffale in aumento, con una leggera risonanza | fino a circa 13,5 dB |
| Atten | scaffale in attenuazione, con una pendenza diversa | fino a circa 17,5 dB |

I numeri da 0 a 10 sulle manopole non sono decibel. Per questo il trucco si fa a orecchio, non leggendo la scala.

## Perché boost e taglio non si annullano

Le due curve hanno forme e pendenze diverse. Il boost sale con una curva più morbida e una piccola risonanza vicino alla frequenza scelta; l’attenuazione parte e scende in un altro modo. Sommate, non danno una linea piatta: danno una spinta sulle frequenze più basse e un avvallamento poco sopra la frequenza scelta.

Universal Audio, che produce le emulazioni ufficiali, lo descrive come un avvallamento risonante che stringe le basse mentre le alza. In pratica la cassa guadagna peso e coda, mentre la zona subito sopra, dove nascono rimbombo e fango, si pulisce. È la combinazione che si cerca quasi sempre sulle basse, ed è per questo che il trucco è sopravvissuto a ogni generazione di plugin.

<blockquote class="pull">Più peso sotto, meno fango sopra, con due manopole. Il resto è dosaggio.</blockquote>

## Come impostarlo, passo per passo

<ol class="steps-list">
<li><div><h3>Scegli la frequenza in base alla sorgente</h3><p>Sulla cassa parti da 60 Hz, o da 30 Hz se è un kick elettronico con molto sub. Sul basso elettrico e sugli 808 prova 60 o 100 Hz. Sul bus del mix resta su 30 Hz, o su 20 Hz se vuoi solo un po’ di aria sotto.</p></div></li>
<li><div><h3>Alza il boost finché senti il peso</h3><p>Lascia l’attenuazione a zero e porta il boost intorno a 4. Ascolta il brano intero, non solo la traccia in solo: cerchi il punto in cui la cassa o il basso diventano pieni senza rimbombare.</p></div></li>
<li><div><h3>Aggiungi l’attenuazione sotto il boost</h3><p>Ora alza l’attenuazione fino a uno o due punti sotto il boost. Il rimbombo si stringe, la nota diventa più definita. Se l’attenuazione supera il boost, il suono si svuota: torna indietro.</p></div></li>
<li><div><h3>Bilancia il risultato con il resto delle basse</h3><p>Il trucco cambia il rapporto tra cassa e basso. Se dopo il trattamento i due si coprono, sposta la frequenza di uno dei due: per esempio cassa a 60 Hz e basso a 100 Hz, così ognuno ha la sua zona.</p></div></li>
<li><div><h3>Confronta a pari volume</h3><p>Il boost aggiunge livello e l’hardware originale aggiunge circa 1,1 dB già solo stando nel percorso del segnale, un comportamento che anche le emulazioni riproducono. Abbassa l’uscita finché il volume percepito è uguale a quello in bypass, poi giudica.</p></div></li>
<li><div><h3>Controlla in mono e su casse piccole</h3><p>Ascolta in mono, in cuffia e sul telefono. Sulle casse piccole il sub sparisce: devono restare le armoniche della cassa e del basso. Se il trucco ha solo aggiunto sub che non si sente, riduci il boost o sali di frequenza.</p></div></li>
</ol>

## Strumento per strumento

Sono valori di partenza su un’emulazione dell’EQP-1A, da correggere a orecchio:

| Sorgente | Frequenza | Boost | Atten | Cosa cerchi |
|---|---|---|---|---|
| Cassa acustica | 60 Hz | 4 – 5 | 2 – 3 | peso e coda, meno «cartone» |
| Kick elettronico | 30 Hz | 3 – 4 | 2 | sub più tondo, attacco intatto |
| 808 | 60 Hz | 3 | 1 – 2 | corpo senza nascondere la cassa |
| Basso elettrico | 100 Hz | 3 – 4 | 2 – 3 | note definite, meno rimbombo |
| Bus del mix | 30 Hz | 1 – 2 | 1 | un po’ di base, nient’altro |

Sugli 808 vale una regola in più: prima [accorda cassa e 808 sulla tonalità del brano](/it/articoli/accordare-kick-808). Un 808 stonato rispetto alla cassa non lo salva nessun EQ.

## Prima o dopo il compressore?

Dipende da cosa vuoi. Prima del compressore, il boost delle basse fa reagire di più la compressione e il suono pompa di più: può essere un effetto voluto sulla batteria. Dopo il compressore, il trucco scolpisce un suono già controllato ed è più prevedibile. Nella maggior parte dei casi lo metto dopo, e lo uso come EQ di colore, non come EQ correttivo.

## Il Pultec nel mastering

Nel mastering lavoro sul Pultec hardware con dosi molto piccole: mezzo punto di boost a 20 o 30 Hz e un tocco di attenuazione cambiano già la base di un brano. Sulla parte alta, il boost a 16 kHz con banda larga è famoso per dare aria senza durezza. Il resto della catena, dalla compressione al limiter, lo spiego nell’articolo sulla [catena di mastering](/it/articoli/catena-mastering-ordine) e in quello sul [mastering analogico](/it/articoli/mastering-analogico).

## Si può fare con un EQ qualsiasi?

Il principio sì: uno scaffale in aumento sulle basse e un taglio a campana più su, intorno a 150-300 Hz, ricreano la stessa forma. Quello che un EQ digitale qualsiasi non dà è il comportamento delle curve originali e la leggera saturazione di trasformatori e valvole, che rende le basse più dense. Per questo, anche nel mix, preferisco un’emulazione fatta bene a una copia della curva. Se vuoi ripassare le basi, parti dall’[EQ sottrattivo](/it/articoli/eq-sottrattiva) e dalla [mappa delle frequenze degli strumenti](/it/articoli/frequenze-degli-strumenti-eq).

## Gli errori più comuni

**Troppo boost.** Il sub che non senti in cuffia mangia headroom e fa lavorare il limiter nel mastering. Se il master pompa sulla cassa, spesso il problema nasce qui.

**Usarlo su tutto.** Cassa, basso, 808 e bus del mix trattati tutti allo stesso modo finiscono per spingere nello stesso punto. Scegli una sorgente protagonista per le basse.

**Giudicare senza pareggiare il volume.** Più forte sembra sempre meglio. Senza un confronto a pari volume il trucco vince anche quando peggiora il mix.

**Non controllare il mono e le casse piccole.** Le basse decidono se un brano suona bene in macchina e sul telefono: ne parlo nell’articolo su [perché una canzone suona diversa in macchina](/it/articoli/perche-una-canzone-suona-diversa-in-macchina).

## Domande frequenti

**Il trucco del Pultec funziona anche sugli 808?** Sì, con dosi più basse: un 808 ha già moltissima energia sotto i 60 Hz. Lavora a 60 Hz e controlla che la cassa resti chiara.

**Che differenza c’è tra EQP-1A e MEQ-5?** L’EQP-1A lavora su basse e alte, l’MEQ-5 sulle medie. Spesso si usano in coppia, ma il trucco delle basse è una cosa dell’EQP-1A.

**Serve l’hardware per ottenere il suono del Pultec?** No. Le emulazioni moderne riproducono bene curve e comportamento. L’hardware aggiunge il suo carattere valvolare, che nel mastering fa la differenza su densità e profondità.

**Perché il manuale dice di non usare boost e attenuazione insieme?** Perché il Pultec è stato progettato con due controlli pensati per usi separati. Il trucco è nato dopo, dall’orecchio dei fonici.

<div class="callout"><p><strong>Basse piene e pulite, che si sentono anche sul telefono?</strong> Mix e master con una catena analogica vera, Pultec compreso.</p><a class="cta" href="/it/mix-e-mastering-online">Mix e mastering online</a></div>

## Fonti

- [Universal Audio, manuale del Pultec EQP-1A](https://help.uaudio.com/hc/en-us/articles/7183176266260)
- [Sweetwater, Pultec shootout: le curve di boost e attenuazione](https://www.sweetwater.com/insync/pultec-shootout-with-sound-samples/)
- [Vintage King, la storia del Pultec EQP-1 e dell’EQP-1A](https://vintageking.com/blog/2017/11/pultec-eqp-1-equalizer-history/)
