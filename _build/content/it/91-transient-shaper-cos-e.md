---
slug: transient-shaper-cos-e
group: transient-shaper
title: "Il transient shaper spiegato: più o meno impatto, senza compressore"
seo_title: "Transient shaper: cosa fa e come usarlo nel mix"
description: "Un transient shaper cambia attacco e sustain di un suono senza soglia. In cosa è diverso da un compressore, come usarlo su cassa, rullante, microfoni ambientali, chitarre e loop, e gli errori che rendono la batteria sottile o troppo cliccata."
dek: "Due manopole, attack e sustain, e nessuna soglia da inseguire. È uno dei modi più rapidi per sistemare una batteria che non colpisce, e uno dei più facili da esagerare."
date: 2026-10-29
category: mixing
order: 52
---

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>Un transient shaper alza o abbassa l’inizio di un suono (attack) e la parte che segue (sustain), indipendentemente dal livello.</li>
<li>A differenza del compressore non ha soglia, quindi lavora allo stesso modo sui colpi piano e su quelli forti.</li>
<li>Usalo per dare schiocco alla batteria, stringere ambienti e loop o spingere indietro un suono riducendo l’attack; confronta sempre a volume allineato.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F8%2F8c%2FStudio_A%252C_In_Your_Ear_Studios.jpg%2F1920px-Studio_A%252C_In_Your_Ear_Studios.jpg&amp;w=1400&amp;q=82" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F8%2F8c%2FStudio_A%252C_In_Your_Ear_Studios.jpg%2F1920px-Studio_A%252C_In_Your_Ear_Studios.jpg&amp;w=800&amp;q=82 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F8%2F8c%2FStudio_A%252C_In_Your_Ear_Studios.jpg%2F1920px-Studio_A%252C_In_Your_Ear_Studios.jpg&amp;w=1400&amp;q=82 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Grande console di registrazione nella regia di uno studio professionale" loading="lazy" decoding="async"><figcaption>La modellazione dei transienti è nata in hardware; oggi è uno degli strumenti più comuni sul bus della batteria. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Studio_A,_In_Your_Ear_Studios.jpg" rel="noopener" target="_blank">Will Fisher</a>, <a href="https://creativecommons.org/licenses/by-sa/2.0/" rel="noopener" target="_blank">CC BY-SA 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

Quando una cassa non ha attacco o un rullante suona come una scatola di cartone, il primo istinto è spesso l’EQ o un compressore con attack lento. Un transient shaper ci arriva in modo più diretto.

## Come funziona

Un transient shaper segue l’inviluppo del suono con due rilevatori, uno veloce e uno lento. Dove quello veloce supera quello lento, il suono sta iniziando: è l’attack. Dove prevale quello lento, il suono sta decadendo: è il sustain. Il plugin ti permette di alzare o abbassare ciascuna parte.

Siccome guarda la forma del suono e non il suo livello, **non ha soglia**. Una ghost note e un accento ricevono lo stesso trattamento. È la differenza principale rispetto al compressore, che lavora solo su ciò che supera la soglia.

## Dove lo uso

| Sorgente | Intervento | Risultato |
|---|---|---|
| Cassa | attack su, sustain leggermente giù | più click, più corta, basse più strette |
| Rullante | attack su | più schiocco |
| Microfoni ambientali | sustain giù | meno coda, batteria più asciutta |
| Loop e campioni di batteria | sustain giù | groove più stretto, spazio per il basso |
| Chitarra acustica | attack giù | plettrata più morbida, sta più indietro |
| Pad e riverberi | attack giù | entrata più morbida, meno confusione |

## Gli errori comuni

- **Troppo attack.** Il click diventa aspro, soprattutto dopo il limiter. Sul master, transienti molto appuntiti sono la prima cosa contro cui il limiter deve combattere.
- **Sustain giù su tutto.** La batteria suona secca e piccola. Ambiente e coda fanno parte del suono.
- **Giudicare migliore ciò che è più forte.** Aggiungere attack fa sembrare un suono più forte. Allinea i livelli e confronta, per esempio con il [confronto A/B con una reference](/it/strumenti/confronto-ab-reference).
- **Dimenticare le basse.** Tagliare il sustain su una cassa o su un 808 accorcia anche la nota di basso; controlla come si incastra con la linea di basso.

## Transient shaper o compressore?

Anche un compressore con attack lento e release veloce può enfatizzare i transienti, e aggiunge il suo carattere. Il transient shaper è più prevedibile e indipendente dal livello. In pratica li uso entrambi: lo shaper per dare la forma, il compressore per il controllo e il colore. Sui tempi del compressore trovi di più in [attack e release](/it/articoli/attack-e-release-del-compressore) e sulla batteria in [come mixare la batteria](/it/articoli/come-mixare-la-batteria).

<blockquote class="pull">Un transient shaper cambia la forma di un suono, non il suo livello. Per questo funziona dove un compressore fatica.</blockquote>

<div class="callout">Una batteria che non colpisce è uno dei problemi che sistemo più spesso. Mandami il tuo mix. <a class="cta" href="/it/#contact">Scrivimi</a></div>

## Domande frequenti

**Posso usare un transient shaper sul master?** Solo con molta delicatezza. Cambia tutto il mix in una volta e può far lavorare di più il limiter.

**Un transient shaper è come un expander?** No. Un expander dipende da livello e soglia; un transient shaper dipende dall’inviluppo di ogni colpo.
