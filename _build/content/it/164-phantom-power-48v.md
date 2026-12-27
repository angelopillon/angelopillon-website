---
slug: phantom-power-48v
title: "Phantom power 48 V: a cosa serve e quali microfoni può danneggiare"
seo_title: "Phantom power 48V: a cosa serve e quando spegnerla"
description: "Cos’è l’alimentazione phantom a 48 V, quali microfoni la richiedono, se rovina i dinamici e i nastri, e l’ordine giusto per accenderla e spegnerla."
dek: "Il pulsante più temuto della scheda audio è molto meno pericoloso di quanto si dica. Con un’eccezione, e una buona abitudine."
date: 2026-12-27
category: mixing
order: 26
---

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>La phantom porta corrente al microfono sullo stesso cavo XLR che trasporta il suono.</li>
<li>Serve ai condensatori, ai DI attivi e ai booster in linea. I dinamici non la usano.</li>
<li>Un dinamico collegato bene non si rovina. Con i nastri passivi meglio spegnerla.</li>
</ul></div>

Si chiama «phantom», fantasma, perché viaggia sullo stesso cavo del segnale senza farsi notare. La tensione arriva uguale sui poli 2 e 3 dell’XLR e torna dallo schermo. Un microfono dinamico vede la stessa tensione ai due capi della bobina, quindi non passa corrente e non succede niente.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Ff%2Ffc%2F48V_Phantom_power_supply_%252822333439800%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Ff%2Ffc%2F48V_Phantom_power_supply_%252822333439800%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Ff%2Ffc%2F48V_Phantom_power_supply_%252822333439800%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="933" alt="Circuito di un alimentatore phantom a 48 volt con condensatori, resistenze e dissipatore" loading="lazy" decoding="async"><figcaption>Un alimentatore phantom senza scatola: pochi componenti per portare 48 volt al microfono. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:48V_Phantom_power_supply_(22333439800).jpg" rel="noopener" target="_blank">Dilshan Jayakody</a>, <a href="https://creativecommons.org/licenses/by-sa/2.0/" rel="noopener" target="_blank">CC BY-SA 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## Chi la vuole e chi no

| Apparecchio | Serve la 48 V? | Se resta accesa |
|---|---|---|
| Condensatore da studio | sì | funziona |
| Condensatore valvolare | no, ha il suo alimentatore | di solito nessun danno, meglio spenta |
| Dinamico (SM57, SM58, SM7B) | no | nessun problema con cavo bilanciato |
| Nastro passivo | no | rischio con cavi difettosi o collegamenti a caldo |
| Nastro attivo | sì | funziona |
| DI attiva | spesso sì | funziona |
| Booster in linea | sì | la usa e non la passa al microfono, nella maggior parte dei modelli |

## L’eccezione: i nastri

Il nastrino di un microfono passivo è sottile come carta stagnola. Con un cavo in ordine la phantom non lo tocca. Ma se il cavo è in corto, o se passi da una patchbay jack mentre la 48 V è accesa, per un attimo un polo tocca prima dell’altro e l’impulso può piegarlo. Per questo si spegne.

## L’ordine giusto

1. Abbassa il gain e il volume delle casse.
2. Collega il microfono.
3. Accendi la 48 V e aspetta qualche secondo.
4. Alza il gain.

Per scollegare fai il contrario, e aspetta una decina di secondi dopo aver spento: i condensatori interni si devono scaricare. Il botto che senti quando sbagli non rovina quasi mai il microfono, ma può fare male alle casse e alle orecchie.

## Se il condensatore non si sente

- La 48 V è accesa sul canale giusto? Su molte schede vale per due ingressi insieme.
- Il cavo è un vero XLR-XLR? Un adattatore XLR-jack di solito non la porta.
- L’interfaccia è alimentata bene? Alcune, collegate a un hub USB passivo, erogano meno del dovuto.
- Il microfono chiede tanta corrente? Lo standard arriva a 10 mA, qualche scheda portatile si ferma prima.

Se invece non sai ancora quale microfono comprare, parti da [dinamico o condensatore](/it/articoli/microfono-dinamico-o-condensatore).

<blockquote class="pull">Prima il cavo, poi la corrente, poi il gain. Al contrario per smontare.</blockquote>

## Domande frequenti

**La phantom rovina lo Shure SM58?** No. È un dinamico bilanciato e la phantom non lo attraversa. Shure stessa indica che nella grande maggioranza dei casi non fa danni.

**Posso lasciare la 48 V sempre accesa?** Con i condensatori sì. Spegnila quando colleghi e scolleghi i cavi, e se usi nastri passivi.

**La phantom cambia il suono?** No, se è stabile. Se la tensione è troppo bassa il microfono può distorcere prima o fare rumore.

## Fonti

- [Shure, cos’è la phantom power](https://www.shure.com/en-US/performance-production/louder/what-is-phantom-power-why-do-i-need-it)
- [DPA Microphones, le basi della phantom power](https://dpamicrophones.com/mic-university/know-the-basics-about-phantom-power)
- [Sound On Sound, SM57 e SM58 con la phantom](https://www.soundonsound.com/sound-advice/q-are-sm57s-and-sm58s-sensitive-phantom-power)

<div class="callout"><p><strong>Registrazione fatta, ora manca il mix?</strong> Mandami le tracce così come sono: le controllo e ti dico subito se c’è qualcosa da rifare.</p><a class="cta" href="/it/mix-e-mastering-online">Mix e mastering online</a></div>
