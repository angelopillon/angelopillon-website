---
slug: compressione-parallela
title: "Compressione parallela: densità ed energia senza perdere i transienti"
seo_title: "Compressione parallela: come usarla nel mix"
description: "Cos’è la compressione parallela, come impostarla su batteria, voce, basso e chitarre, quanto mescolarla e gli errori da evitare. Con i valori che uso in studio."
dek: "Comprimere forte e mescolare poco: il trucco che dà corpo ed energia a un mix senza schiacciarlo. Ecco come lo uso, strumento per strumento."
date: 2026-11-21
category: tutorial
tutorial: true
howto:
  time: PT20M
  tools: ["DAW", "Compressore", "Bus ausiliario o controllo mix"]
order: 0
---

<div class="howto-meta"><span><b>Tempo</b>20 minuti</span><span><b>Livello</b>Intermedio</span><span><b>Serve</b>Il tuo DAW, un compressore e un bus ausiliario</span></div>

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>La compressione parallela mescola un segnale molto compresso con l’originale intatto.</li>
<li>L’originale conserva i transienti, la copia compressa alza i dettagli deboli e la coda delle note.</li>
<li>Impostazioni tipiche: attacco veloce, rapporto alto, 10-20 dB di riduzione, mescolata al 10-30%.</li>
<li>Controlla sempre fase e latenza, e confronta a pari volume.</li>
</ul></div>

La compressione parallela, chiamata anche «New York compression», è una delle tecniche che uso di più per ottenere un suono carico ed energico senza che diventi spento o meccanico. L’idea è semplice: invece di comprimere direttamente una traccia, ne comprimi una copia in modo esagerato e la mescoli sotto l’originale.

Il segnale originale mantiene l’attacco, la dinamica, la vita della performance. La copia compressa porta in superficie tutto quello che normalmente resta sotto: la coda del rullante, il respiro della voce, il sustain del basso. Il risultato è più denso e più presente, ma respira ancora.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F0%2F03%2FLA-2A%252C_1176%252C_Distressors%252C_PCM_196.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F0%2F03%2FLA-2A%252C_1176%252C_Distressors%252C_PCM_196.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F0%2F03%2FLA-2A%252C_1176%252C_Distressors%252C_PCM_196.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Rack con compressori LA-2A, 1176 e due Distressor" width="1400" height="1147" loading="lazy" decoding="async"><figcaption>LA-2A, 1176 e Distressor: tre compressori classici che uso anche in parallelo, ognuno con il suo carattere. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:LA-2A,_1176,_Distressors,_PCM_196.jpg" rel="noopener" target="_blank">The Midnite Wolf</a>, <a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener" target="_blank">CC0</a>, via Wikimedia Commons</span></figcaption></figure>

## Perché funziona

Un compressore normale abbassa i picchi. La compressione parallela fa quasi il contrario: lascia intatti i picchi e alza le parti deboli. È una forma di compressione «verso l’alto» che l’orecchio percepisce come più naturale, perché i transienti restano dove la performance li aveva messi.

| | Compressione in serie | Compressione parallela |
|---|---|---|
| Transienti | si accorciano | restano intatti |
| Dettagli deboli | restano dove sono | salgono |
| Densità | aumenta, a volte troppo | aumenta in modo controllato |
| Carattere | dipende tutto dal compressore | dosabile con un fader |
| Rischio | suono schiacciato | fango e problemi di fase |

## Come impostarla, passo per passo

<ol class="steps-list">
<li><div><h3>Crea un bus parallelo</h3><p>Crea un bus ausiliario e mandaci le tracce che vuoi comprimere, con una mandata dopo il fader. In alternativa usa la manopola mix del compressore, se ce l’ha: il principio è lo stesso, ma con un bus puoi equalizzare e saturare solo la parte compressa.</p></div></li>
<li><div><h3>Comprimi senza paura</h3><p>Sul bus metti il compressore al 100%. Attacco veloce (0,1-1 ms), rilascio medio-veloce (50-150 ms, a tempo con il brano), rapporto alto (da 8:1 a 20:1). Cerca 10-20 dB di riduzione del guadagno: in solo deve suonare quasi brutto.</p></div></li>
<li><div><h3>Parti da zero e sali piano</h3><p>Abbassa del tutto il fader del bus, poi alzalo mentre ascolti il mix completo. Fermati quando senti arrivare densità e peso, prima che si senta la compressione. Di solito siamo tra il 10 e il 30% del segnale originale.</p></div></li>
<li><div><h3>Controlla fase e latenza</h3><p>Il DAW compensa la latenza dei plugin, ma con hardware esterno, plugin con lookahead o catene complesse conviene verificare. Se mescolando il suono si svuota invece di riempirsi, c’è un ritardo tra i due segnali: allinealo prima di andare avanti. Ne parlo nel tutorial su <a href="/it/articoli/fase-compatibilita-mono">fase e compatibilità mono</a>.</p></div></li>
<li><div><h3>Equalizza solo la copia</h3><p>Un passa-alto sul bus parallelo intorno ai 100-150 Hz evita che la compressione gonfi i bassi. Un leggero aumento di presenza o un po’ di saturazione sul bus aggiungono energia senza toccare l’originale.</p></div></li>
<li><div><h3>Confronta a pari volume</h3><p>Il bus aggiunge livello: se lo confronti con il mix senza parallelo, vincerà sempre perché è più forte. Abbassa leggermente l’insieme quando lo attivi, poi giudica.</p></div></li>
</ol>

## Strumento per strumento

| Strumento | Compressore tipico | Impostazioni di partenza | Dose |
|---|---|---|---|
| Batteria | FET tipo 1176, Distressor | attacco e rilascio veloci, rapporto alto, 15-20 dB di riduzione | 15-30% |
| Voce | FET tipo 1176 | attacco medio-veloce, rapporto 8:1, 8-12 dB di riduzione | 10-25% |
| Basso | ottico o FET | rapporto 4-8:1, 6-10 dB di riduzione | 20-40% |
| Chitarre | Distressor, FET | attacco veloce, un po’ di saturazione | 10-20% |
| Bus del mix | VCA morbido | attacco lento, 3-5 dB di riduzione | 5-15%, raramente |

Sul basso il parallelo è prezioso soprattutto per chi ascolta sul telefono: le note restano più costanti e le armoniche più presenti, quindi il basso si sente anche senza sub.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F1%2F14%2FUA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg%2F1920px-UA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F1%2F14%2FUA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg%2F1920px-UA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F1%2F14%2FUA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg%2F1920px-UA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Compressore limitatore Universal Audio 1176 in un rack, visto di lato" width="1400" height="933" loading="lazy" decoding="async"><figcaption>Il 1176 in parallelo sulla voce: densità e grinta, mentre la traccia principale resta naturale. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:UA_LA1176_Rev.A_(Universal_Audio_Limiting_Amplifier)_angled_-_1093_Studios,_Athens,_Georgia_(2010-06-21_03.14.39_by_John_Tuggle).jpg" rel="noopener" target="_blank">John Tuggle</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## Come la uso sulla voce

Sulla voce non uso il 1176 in serie: con riduzioni importanti trasforma troppo il timbro e la voce perde naturalezza. Lo uso in parallelo, spinto, e lo mescolo sotto la voce principale, che in serie passa invece da un LA-2A per rotondità, pienezza e controllo.

Così la voce ha la grinta e la costanza che servono per stare sopra il mix, ma l’attacco delle consonanti e il respiro restano veri. Trovi la catena completa nel tutorial sulla [compressione della voce](/it/articoli/compressione-voce), e se la voce non è ancora registrata, parti da [come registrarla bene in casa](/it/articoli/come-registrare-la-voce-a-casa).

<blockquote class="pull">Il segnale originale tiene la vita, quello compresso porta il peso. Tutto il segreto è nella dose.</blockquote>

## Gli errori più comuni

**Troppa dose.** Oltre una certa soglia il parallelo smette di essere parallelo: il mix suona schiacciato come con una compressione normale, solo più forte.

**Ignorare la fase.** Un ritardo di pochi campioni tra originale e copia crea un filtro a pettine. Il suono diventa sottile proprio mentre pensavi di riempirlo.

**Comprimere anche i bassi.** La copia compressa gonfia tutto quello che sta sotto i 150 Hz. Senza un passa-alto il mix diventa fangoso e il mastering perde headroom.

**Metterla ovunque.** Batteria, voce e basso spesso bastano. Se ogni traccia ha il suo parallelo, nessuna risalta più.

Sul bus del mix il parallelo può funzionare, ma con molta delicatezza: per quel lavoro c’è il tutorial sulla [compressione del bus del mix](/it/articoli/compressione-bus-mix).

## Domande frequenti

**Che differenza c’è tra un bus parallelo e la manopola mix del compressore?** Il risultato è simile. Il bus ti permette in più di equalizzare, saturare e automatizzare solo la parte compressa, e di mandarci più tracce insieme.

**Quanta compressione serve sul bus parallelo?** Molta: 10-20 dB di riduzione sono normali. La quantità finale la decide il fader del bus, non la soglia.

**Si può usare la compressione parallela sul master?** Si può, con dosi minime e attacco lento. Nel mastering preferisco lavorare sulla densità con la catena analogica e con il nastro.

**Perché si chiama New York compression?** Perché era una tecnica molto usata sulle batterie dai fonici degli studi di New York. Oggi è uno standard in ogni genere.

<div class="callout"><p><strong>Vuoi un mix denso ed energico che respira ancora?</strong> Compressione in parallelo e in serie nella catena analogica, con 1176, LA-2A e Distressor.</p><a class="cta" href="/it/mix-e-mastering-online">Mix e mastering online</a></div>
