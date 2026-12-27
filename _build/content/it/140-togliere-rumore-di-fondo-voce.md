---
slug: togliere-rumore-di-fondo-voce
title: "Come togliere il rumore di fondo dalla voce senza rovinarla"
seo_title: "Togliere il rumore di fondo dalla voce registrata"
description: "Fruscio, ronzio, ventola, stanza: come riconoscere il rumore e toglierlo dalla voce registrata senza farla suonare metallica o sott’acqua."
dek: "Il denoiser è l’ultimo passaggio, non il primo. Prima capisci che rumore hai, poi togli solo quello che si sente davvero nel brano."
date: 2026-12-27
category: tutorial
order: 2
---

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>Prima di pulire ascolta la voce dentro il brano: spesso il rumore è già coperto dalla musica.</li>
<li>Ogni rumore ha il suo strumento: filtro per il rimbombo, notch per il ronzio, denoiser per il fruscio.</li>
<li>Due passate leggere suonano meglio di una pesante.</li>
<li>L’eco della stanza non è rumore, ed è la cosa più difficile da togliere.</li>
</ul></div>

Una voce troppo pulita suona peggio di una voce con un filo di fruscio. Il rumore sparisce sotto la musica, gli artefatti no: quella voce metallica, acquosa, che perde le consonanti. L’obiettivo quindi non è il silenzio assoluto, è che nessuno si accorga di niente.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F21%2FCondenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg%2F1920px-Condenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F21%2FCondenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg%2F1920px-Condenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F21%2FCondenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg%2F1920px-Condenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="933" alt="Microfono a condensatore con filtro anti-pop e pannello riflettente dietro" loading="lazy" decoding="async"><figcaption>La voce più facile da pulire è quella registrata vicino al microfono, in una stanza silenziosa. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Condenser_Microphone_with_Pop_Filter_and_Reflection_Filter.jpg" rel="noopener" target="_blank">Tim Sheerman-Chase</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## Che rumore è?

| Cosa senti | Causa tipica | Cosa usare |
|---|---|---|
| Fruscio costante | preamp, gain troppo alto, mic lontano | denoiser leggero |
| Ronzio basso e fisso | corrente a 50 Hz e armoniche | de-hum o filtri notch |
| Rimbombo | traffico, passi, aria | passa-alto a 70-100 Hz |
| Click e schiocchi | bocca, saliva, cavo | de-click o taglio a mano |
| Ventola del computer | distanza dal microfono | denoiser con campione del rumore |
| Eco della stanza | pareti nude | de-reverb, con prudenza |

## La procedura

1. **Taglia i silenzi.** Tra una frase e l’altra elimina la traccia e metti brevi dissolvenze. È metà del lavoro, e non tocca la voce.
2. **Passa-alto.** Toglie il rimbombo prima di tutto il resto. Trovi i valori nella [tabella del passa-alto](/it/articoli/filtro-passa-alto-frequenze).
3. **Ronzio.** In Italia la rete è a 50 Hz: i filtri vanno a 50, 100, 150, 200 Hz. Stretti, e solo quelli che servono.
4. **Denoiser.** Fagli imparare il rumore da un pezzo dove non canti, poi riduci di 4-8 dB. Ascolta le finali e le «s»: se cambiano, sei andato troppo oltre.
5. **Compressione dopo.** Il compressore alza le parti deboli, quindi anche il fruscio. Si pulisce prima, si comprime dopo.

## Il trucco del segnale differenza

Quasi tutti i denoiser hanno un pulsante che fa sentire solo quello che stai togliendo. Usalo. Se dentro riconosci parole, stai buttando via la voce.

## Quando conviene ricantare

- C’è un rumore forte sopra le parole, non tra le parole.
- L’eco della stanza è lungo quanto le sillabe.
- La voce è distorta in ingresso.

Dieci minuti di nuova registrazione battono un’ora di restauro. La guida su [come registrare la voce a casa](/it/articoli/come-registrare-la-voce-a-casa) evita quasi tutti questi problemi. Per i casi seri esistono strumenti dedicati, come la [suite di restauro di Acon](/it/articoli/acon-restoration-suite-3).

<blockquote class="pull">Il miglior denoiser è avvicinarsi al microfono.</blockquote>

## Domande frequenti

**Il noise gate toglie il rumore dalla voce?** Solo nelle pause. Mentre canti il gate è aperto e il rumore passa. Per la voce funziona meglio tagliare a mano o usare un expander leggero.

**Perché dopo il denoiser la voce suona metallica?** La riduzione è troppo forte. Torna a 4-6 dB, oppure dividi il lavoro in due passate da 3 dB.

**Posso togliere il rumore gratis?** Sì: molte DAW hanno un gate, un EQ con filtri notch e a volte un denoiser di base. Con il taglio dei silenzi e un passa-alto risolvi gran parte dei casi.

<div class="callout"><p><strong>Hai una voce buona registrata in un posto rumoroso?</strong> La pulisco, la intono e la metto nel brano senza farle perdere carattere.</p><a class="cta" href="/it/mix-e-mastering-online">Mix e mastering online</a></div>
