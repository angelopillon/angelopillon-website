---
slug: la-2a-vs-1176-voce
title: "LA-2A o 1176 sulla voce? Differenze, impostazioni e come usarli insieme"
seo_title: "LA-2A vs 1176 sulla voce: differenze e impostazioni"
description: "LA-2A ottico o 1176 FET: come funzionano, tempi di attacco e rilascio, impostazioni di partenza sulla voce e perché io uso l’LA-2A in serie e il 1176 in parallelo."
dek: "Sono i due compressori più famosi della storia e finiscono quasi sempre sulla stessa voce. Ma non fanno la stessa cosa: uno leviga, l’altro morde."
date: 2026-12-13
category: mixing
tutorial: true
howto:
  time: PT20M
  tools: ["Compressore ottico stile LA-2A", "Compressore FET stile 1176", "Bus ausiliario", "DAW"]
order: 47
---

<div class="howto-meta"><span><b>Tempo</b>20 minuti</span><span><b>Livello</b>Intermedio</span><span><b>Serve</b>Un compressore stile LA-2A, uno stile 1176 e un bus ausiliario</span></div>

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>L’LA-2A è un compressore ottico: attacco medio di 10 ms, rilascio in due fasi, due sole manopole. Livella la voce in modo morbido e musicale.</li>
<li>Il 1176 è un compressore FET: attacco da 20 a 800 microsecondi, rilascio da 50 ms a 1,1 secondi, quattro rapporti. Prende i picchi e dà grinta.</li>
<li>Sulla voce uso l’LA-2A in serie, per rotondità, pienezza e controllo, e il 1176 in parallelo, per densità e presenza senza snaturare il timbro.</li>
<li>Se ne hai uno solo: LA-2A per pop, R&B e ballad, 1176 per rap, rock e voci che devono graffiare.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fac%2FTeletronix_LA-2A_Leveling_Amplifier_-_PatchWerk_Recording_Studios%252C_2007_%2528edit_%2526_clip%2529.jpg%2F1920px-Teletronix_LA-2A_Leveling_Amplifier_-_PatchWerk_Recording_Studios%252C_2007_%2528edit_%2526_clip%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fac%2FTeletronix_LA-2A_Leveling_Amplifier_-_PatchWerk_Recording_Studios%252C_2007_%2528edit_%2526_clip%2529.jpg%2F1920px-Teletronix_LA-2A_Leveling_Amplifier_-_PatchWerk_Recording_Studios%252C_2007_%2528edit_%2526_clip%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fac%2FTeletronix_LA-2A_Leveling_Amplifier_-_PatchWerk_Recording_Studios%252C_2007_%2528edit_%2526_clip%2529.jpg%2F1920px-Teletronix_LA-2A_Leveling_Amplifier_-_PatchWerk_Recording_Studios%252C_2007_%2528edit_%2526_clip%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="797" alt="Due compressori ottici Teletronix LA-2A montati in un rack di studio" loading="lazy" decoding="async"><figcaption>Due Teletronix LA-2A in rack: Gain, Peak Reduction e un VU meter. Non serve altro. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Teletronix_LA-2A_Leveling_Amplifier_-_PatchWerk_Recording_Studios,_2007_(edit_%26_clip).jpg" rel="noopener" target="_blank">Jon Gos, elaborazione di Clusternote</a>, <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener" target="_blank">CC BY 4.0</a>, via Wikimedia Commons</span></figcaption></figure>

Se apri la catena vocale di un disco pop, rap o R&B, c’è un’alta probabilità di trovarci un LA-2A, un 1176, o tutti e due. Nel mio studio li ho entrambi in hardware, e sono gli stessi due compressori che uso quasi su ogni voce principale. Ma metterli uno dopo l’altro senza capire cosa fanno è il modo più veloce per ottenere una voce piatta.

La differenza non è di marca, è di tecnologia. Uno reagisce con la lentezza di una cellula ottica, l’altro con la velocità di un transistor. Da qui nasce tutto il resto.

## Due macchine, due filosofie

L’**LA-2A** è stato progettato da James F. Lawrence II e costruito da Teletronix dal 1962. Il cuore è la cellula T4: un pannello che si illumina con il segnale audio e una fotoresistenza che legge quella luce e abbassa il volume. La luce non si accende e non si spegne di colpo, e per questo la compressione è morbida e dipende dal materiale. Universal Audio lo produce di nuovo dal 1999.

Il **1176** è nato in casa Universal Audio, l’azienda di Bill Putnam, e nel 1968 veniva presentato come un limitatore di picco con circuiti tutti a transistor. Usa un FET al posto della cellula ottica, ed è velocissimo. Ha una soglia fissa: la quantità di compressione la decide quanto spingi la manopola Input.

| | LA-2A | 1176 |
|---|---|---|
| Tecnologia | ottica, cellula T4 | FET |
| Attacco | medio di 10 ms | da 20 a 800 µs |
| Rilascio | circa 60 ms per il primo 50%, poi da 1 a 15 s | da 50 ms a 1,1 s |
| Rapporto | Compress o Limit, nessun valore da scegliere | 4:1, 8:1, 12:1, 20:1 e «all buttons» |
| Comandi | Gain, Peak Reduction | Input, Output, Attack, Release, Ratio |
| Carattere | morbido, rotondo, costante | veloce, presente, con grinta |
| Sulla voce | livellare | prendere i picchi e dare energia |

Un dettaglio che confonde tutti: sul 1176 attacco e rilascio sono più veloci con le manopole girate verso destra, al contrario di quasi tutti gli altri compressori.

## Come suona l’LA-2A sulla voce

L’LA-2A non «prende» le parole, le accompagna. Il rilascio in due fasi è il suo segreto: la prima metà torna indietro in fretta, il resto molto lentamente, in base a quanto ha lavorato prima. Il risultato è una voce che resta davanti, piena e rotonda, senza che si senta il compressore che apre e chiude.

Si imposta in un minuto. Peak Reduction decide quanto comprimere, Gain recupera il volume. Sulle frasi forti cerco 3–5 dB di riduzione, con l’interruttore su Compress. In modalità Limit la compressione diventa più decisa: la uso solo se la voce ha salti dinamici molto grandi.

## Come suona il 1176 sulla voce

Il 1176 è il contrario: reagisce alle consonanti, ai colpi di voce, alle sillabe che scappano. Con attacco veloce e rapporto alto aggiunge una leggera distorsione e una presenza che fa sembrare la voce più vicina e più aggressiva. Nella modalità «all buttons», tutti i rapporti premuti insieme, il rapporto finisce tra 12:1 e 20:1 e il comportamento del circuito cambia: è il suono schiacciato e graffiante di tanti dischi rock e rap.

È anche il motivo per cui non lo uso in serie sulla voce principale: con riduzioni importanti trasforma troppo il timbro, e la voce perde naturalezza.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F1%2F14%2FUA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg%2F1920px-UA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F1%2F14%2FUA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg%2F1920px-UA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F1%2F14%2FUA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg%2F1920px-UA_LA1176_Rev.A_%2528Universal_Audio_Limiting_Amplifier%2529_angled_-_1093_Studios%252C_Athens%252C_Georgia_%25282010-06-21_03.14.39_by_John_Tuggle%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Compressore limitatore Universal Audio 1176 in un rack di studio, visto di lato" width="1400" height="933" loading="lazy" decoding="async"><figcaption>Il 1176: soglia fissa, Input che decide la compressione e i quattro pulsanti dei rapporti. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:UA_LA1176_Rev.A_(Universal_Audio_Limiting_Amplifier)_angled_-_1093_Studios,_Athens,_Georgia_(2010-06-21_03.14.39_by_John_Tuggle).jpg" rel="noopener" target="_blank">John Tuggle</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## Come li uso insieme, passo per passo

<ol class="steps-list">
<li><div><h3>Livella prima con il clip gain</h3><p>Abbassa le frasi che saltano fuori e alza quelle che spariscono, prima di qualsiasi compressore. Così l’LA-2A lavora su una voce già regolare e non deve passare da zero a dieci dB nella stessa frase. Ne parlo nel tutorial sul <a href="/it/articoli/gain-staging-daw">gain staging</a>.</p></div></li>
<li><div><h3>LA-2A in serie, con calma</h3><p>Interruttore su Compress, Peak Reduction finché le frasi più forti scendono di 3–5 dB. Poi alza Gain finché il volume in bypass e quello compresso sono uguali. La voce deve sembrare più ferma e più piena, non più piccola.</p></div></li>
<li><div><h3>Crea un bus parallelo per il 1176</h3><p>Manda la voce a un bus ausiliario con il 1176 al 100%. Rapporto 8:1 o «all buttons», attacco intorno a 3 sulla manopola (sul 1176 resta comunque sotto il millisecondo), rilascio veloce, intorno a 7. Spingi Input fino a 10–15 dB di riduzione: in solo deve suonare quasi troppo.</p></div></li>
<li><div><h3>Mescola il parallelo sotto la voce</h3><p>Parti con il bus a zero e alzalo mentre ascolti il mix intero. Di solito mi fermo tra il 10 e il 25% del livello della voce: arriva densità, arriva presenza, ma attacco delle consonanti e respiro restano quelli veri. Il principio è lo stesso della <a href="/it/articoli/compressione-parallela">compressione parallela</a>.</p></div></li>
<li><div><h3>Tieni d’occhio le sibilanti</h3><p>Un 1176 spinto alza le «s». Se succede, metti un de-esser sul bus parallelo prima del compressore, e un secondo de-esser leggero sulla voce dopo l’LA-2A. Qui trovi come impostarlo senza togliere vita: <a href="/it/articoli/de-esser-sibilanti">de-esser sulla voce</a>.</p></div></li>
<li><div><h3>Confronta a pari volume, nel mix</h3><p>Metti in bypass tutta la catena compensando il volume. Se con la compressione capisci ogni parola anche a volume basso, e la voce non sembra incollata a un livello fisso, hai finito.</p></div></li>
</ol>

<blockquote class="pull">L’LA-2A in serie tiene la voce ferma. Il 1176 in parallelo le dà il peso. Nessuno dei due deve lavorare troppo.</blockquote>

## La catena classica: 1176 e poi LA-2A in serie

In tanti dischi trovi i due compressori in serie: prima il 1176, che toglie 2–3 dB sui picchi più duri, poi l’LA-2A, che livella con calma. Funziona, soprattutto nel rock e nel rap, quando la grinta del FET fa parte del suono. È la catena che descrivo anche nel tutorial sulla [compressione della voce](/it/articoli/compressione-voce), con l’alternativa di invertire l’ordine.

Io la evito quando il 1176 cambia troppo il timbro, cioè quasi sempre su voci pop, R&B e cantautorali. Con il parallelo ottengo la stessa energia, ma il timbro della voce resta quello che il cantante ha registrato.

## Se ne puoi usare uno solo

**Scegli l’LA-2A** se la voce deve restare naturale e calda: pop, R&B, [blues e soul](/it/mix-mastering-blues-soul), ballad, cantautorato. Perdona molto ed è difficile da sbagliare.

**Scegli il 1176** se la voce deve tagliare il mix e avere attitudine: rap, trap, rock, punk, pop aggressivo. Con un rapporto 4:1 e attacco lento può essere anche molto discreto.

Le emulazioni ufficiali e quelle più diffuse, come le collezioni Universal Audio o il CLA-2A e il CLA-76 di Waves, sono abbastanza fedeli da usarle senza pensieri. Se lavori su rap e trap, trovi la mia catena completa nell’articolo sulla [voce rap e trap con Auto-Tune](/it/articoli/voce-rap-trap-autotune).

## Gli errori più comuni

**Troppa riduzione sull’LA-2A.** Oltre i 6–7 dB costanti la voce si spegne e perde le dinamiche che la rendono umana.

**Attacco del 1176 al massimo, sempre.** Con l’attacco più veloce il 1176 schiaccia le consonanti e la voce perde definizione. Rallentalo finché le «t» e le «p» tornano a sentirsi.

**Giudicare in solo.** Un compressore che in solo sembra perfetto può far sparire la voce nel mix, e viceversa. Decidi sempre con tutto il brano.

**Non pareggiare il volume.** Qualsiasi compressione che alza il livello sembra migliore. Il confronto onesto è a pari volume.

## Domande frequenti

**Meglio l’LA-2A o il 1176 per il rap?** Di solito il 1176, che tiene il flow sempre davanti e aggiunge grinta. Ma un LA-2A dopo, in serie o in parallelo, aiuta a rendere la voce più piena.

**Si possono usare sul basso?** Sì, sono due classici anche sul basso: l’LA-2A per un livello costante e morbido, il 1176 per attacco e definizione delle note.

**Cosa significa «all buttons in»?** Premere insieme tutti i pulsanti dei rapporti del 1176. Il rapporto sale tra 12:1 e 20:1 e il circuito cambia comportamento, con una compressione molto aggressiva e colorata.

**In che ordine vanno LA-2A e 1176 se li metto in serie?** L’ordine classico è 1176 prima, per i picchi, e LA-2A dopo, per livellare. Invertirli dà un suono più morbido, con il 1176 che prende solo gli ultimi picchi.

<div class="callout"><p><strong>Vuoi una voce davanti, piena e naturale?</strong> Mix con LA-2A e 1176 hardware nella catena analogica, intonazione compresa.</p><a class="cta" href="/it/mix-e-mastering-online">Mix e mastering online</a></div>

## Fonti

- [Universal Audio, tips & tricks per il 1176](https://www.uaudio.com/blogs/ua/1176-collection-tips)
- [Universal Audio, la storia del 1176](https://www.uaudio.com/blog/analog-obsession-1176-history)
- [Wikipedia, LA-2A Leveling Amplifier](https://en.wikipedia.org/wiki/LA-2A_Leveling_Amplifier)
- [Wikipedia, 1176 Peak Limiter](https://en.wikipedia.org/wiki/1176_Peak_Limiter)
