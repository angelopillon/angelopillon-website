---
slug: catena-vocale-ordine-plugin
title: "Catena vocale: in che ordine mettere i plugin sulla voce (e perché)"
seo_title: "Catena vocale: l’ordine giusto dei plugin sulla voce"
description: "La catena vocale anello per anello: pulizia, intonazione, EQ, compressione, de-esser, saturazione, riverbero e delay. L’ordine dei plugin sulla voce che uso in studio, con i valori di partenza."
dek: "Gli stessi plugin, in un ordine diverso, danno una voce diversa. Ecco la catena che uso sulla voce principale, anello per anello, e quando ha senso cambiarla."
date: 2026-12-14
category: tutorial
tutorial: true
howto:
  time: PT40M
  tools: ["DAW", "Melodyne o Auto-Tune", "EQ", "Compressori", "De-esser", "Saturatore", "Riverbero e delay in mandata"]
order: 49
---

<div class="howto-meta"><span><b>Tempo</b>40 minuti su una voce</span><span><b>Livello</b>Intermedio</span><span><b>Serve</b>Il tuo DAW, un EQ, due compressori, un de-esser, riverbero e delay</span></div>

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>L’ordine che uso sulla voce principale: pulizia, intonazione, EQ sottrattivo, compressione, de-esser, EQ di colore, saturazione, poi riverbero e delay in mandata.</li>
<li>Prima si toglie, poi si controlla, infine si colora: un compressore che riceve frequenze inutili lavora male, un boost messo prima della compressione viene schiacciato.</li>
<li>Il de-esser va dopo la compressione, perché la compressione alza le sibilanti.</li>
<li>Non è un dogma: l’ordine cambia per motivi precisi, e l’ultimo passaggio è sempre l’automazione del volume.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa6%2FNeumann_U87_Condenser_Microphone_-_Studio_A%252C_In_Your_Ear_Studios.jpg%2F1920px-Neumann_U87_Condenser_Microphone_-_Studio_A%252C_In_Your_Ear_Studios.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa6%2FNeumann_U87_Condenser_Microphone_-_Studio_A%252C_In_Your_Ear_Studios.jpg%2F1920px-Neumann_U87_Condenser_Microphone_-_Studio_A%252C_In_Your_Ear_Studios.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fa%2Fa6%2FNeumann_U87_Condenser_Microphone_-_Studio_A%252C_In_Your_Ear_Studios.jpg%2F1920px-Neumann_U87_Condenser_Microphone_-_Studio_A%252C_In_Your_Ear_Studios.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="933" alt="Microfono a condensatore Neumann U 87 su sospensione in una sala di registrazione" loading="lazy" decoding="async"><figcaption>Un Neumann U 87 in sala: la catena vocale comincia qui, ma è nel mix che si decide come arriva la voce. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Neumann_U87_Condenser_Microphone_-_Studio_A,_In_Your_Ear_Studios.jpg" rel="noopener" target="_blank">Will Fisher</a>, <a href="https://creativecommons.org/licenses/by-sa/2.0/" rel="noopener" target="_blank">CC BY-SA 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

Quando dico «catena vocale» intendo la sequenza di processori che la voce attraversa dal canale del DAW fino al mix. Sul mio [Instagram](https://www.instagram.com/angelopillon.studio/), nel format «Vocal chain of…», racconto le catene vocali di dischi famosi; qui spiego la logica che sta sotto, quella che uso ogni giorno sulle voci dei clienti.

Il principio è semplice: **prima si toglie, poi si controlla, infine si colora**. Ogni anello riceve il lavoro di quello prima. Se l’ordine è sbagliato, ogni plugin lavora contro il successivo e la voce diventa dura, piccola o finta.

## La catena in una tabella

| # | Anello | Cosa fa | Perché in quel punto |
|---|---|---|---|
| 1 | Pulizia | volume per frase, click, rumori, respiri | ogni processore dopo lavora su un segnale pulito |
| 2 | Intonazione e tempo | Melodyne, Auto-Tune, allineamenti | la correzione legge meglio una voce non ancora compressa |
| 3 | EQ sottrattivo | passa-alto, risonanze, «scatola» | il compressore non deve reagire a frequenze inutili |
| 4 | Compressione | livello costante, voce davanti | lavora su una voce già pulita e intonata |
| 5 | De-esser | sibilanti sotto controllo | la compressione ha appena alzato le «s» |
| 6 | EQ di colore | presenza, aria, calore | i boost non vengono schiacciati dal compressore |
| 7 | Saturazione | densità e armoniche | aiuta la voce a farsi sentire anche sul telefono |
| 8 | Spazio in mandata | riverbero e delay filtrati | lo spazio si dosa senza toccare la voce asciutta |

## La catena, passo per passo

<ol class="steps-list">
<li><div><h3>Pulisci prima di tutto</h3><p>Livella con il clip gain le frasi troppo forti o troppo deboli, togli click, pop e rumori di bocca, e abbassa i respiri troppo forti senza cancellarli: una voce senza respiri suona finta. Se la registrazione ha rumore di fondo, toglilo qui, non alla fine. Se la voce non è ancora registrata, parti da <a href="/it/articoli/come-registrare-la-voce-a-casa">come registrarla bene in casa</a>.</p></div></li>
<li><div><h3>Intona e allinea</h3><p>Melodyne o Auto-Tune vanno prima della dinamica: un segnale non compresso ha un’intonazione più leggibile e la correzione suona più naturale. Nel rap e nella trap l’Auto-Tune fa parte del suono e spesso si sente già in registrazione: resta comunque il primo anello. Qui trovi come <a href="/it/articoli/intonare-la-voce-con-melodyne">intonare la voce con Melodyne</a> senza farla suonare robotica.</p></div></li>
<li><div><h3>Togli con l’EQ sottrattivo</h3><p>Un passa-alto tra 70 e 120 Hz, a seconda della voce, toglie rimbombi e rumori di manipolazione. Un taglio tra 200 e 500 Hz toglie l’effetto «scatola», e uno stretto su una risonanza fastidiosa toglie durezza. Movimenti piccoli: se devi tagliare tanto, il problema è nella ripresa.</p></div></li>
<li><div><h3>Comprimi in due tempi</h3><p>Sulla voce principale uso un LA-2A in serie, 3–5 dB sulle frasi forti, per rotondità e controllo, e un 1176 in parallelo per densità e presenza. In alternativa funzionano due compressori in serie che lavorano poco ciascuno. Ho spiegato le differenze in <a href="/it/articoli/la-2a-vs-1176-voce">LA-2A o 1176 sulla voce</a>.</p></div></li>
<li><div><h3>Controlla le sibilanti</h3><p>Dopo la compressione le «s» sono più forti di prima. Un de-esser tra 5 e 9 kHz, a seconda della voce, con 2–4 dB di riduzione solo sulle sibilanti. Ascolta in contesto: una voce troppo de-essata sembra sdentata. Tutti i dettagli nel tutorial sul <a href="/it/articoli/de-esser-sibilanti">de-esser</a>.</p></div></li>
<li><div><h3>Colora con l’EQ</h3><p>Ora si aggiunge: presenza tra 2 e 5 kHz, aria con uno scaffale morbido sopra i 10 kHz, calore tra 150 e 250 Hz se manca corpo. Un EQ in stile Pultec qui è perfetto, perché i suoi boost sono larghi e musicali. Movimenti da 1 a 3 dB.</p></div></li>
<li><div><h3>Aggiungi densità con la saturazione</h3><p>Un nastro, una valvola o un trasformatore, dosati poco, aggiungono armoniche che fanno sentire la voce anche sulle casse del telefono, dove le frequenze basse spariscono. Se la senti come distorsione, è troppa. Ne parlo nell’articolo sulla <a href="/it/articoli/saturazione-mix-master">saturazione</a>.</p></div></li>
<li><div><h3>Crea lo spazio in mandata, poi automatizza</h3><p>Riverbero e delay sempre su bus in mandata, al 100% wet, con un passa-alto intorno a 200-300 Hz e un passa-basso intorno a 6-8 kHz sui ritorni: lo spazio si sente, ma non sporca la voce. Infine l’automazione del volume, parola per parola dove serve: nessun compressore ascolta il testo. Per lo spazio c’è il tutorial su <a href="/it/articoli/riverbero-delay-spazio-mix">riverbero e delay nel mix</a>.</p></div></li>
</ol>

<blockquote class="pull">Prima si toglie, poi si controlla, infine si colora. Ogni anello deve rendere più facile il lavoro di quello dopo.</blockquote>

## Quando cambiare l’ordine

L’ordine sopra è il punto di partenza, non una legge. Ci sono buoni motivi per cambiarlo:

**De-esser prima del compressore.** Se le sibilanti sono fortissime già in registrazione, il compressore reagisce alle «s» e schiaccia la parola dopo. Un primo de-esser leggero all’inizio della catena, e il secondo dopo la compressione, risolve.

**Saturazione prima del compressore.** Nel rock e nel rap a volte voglio una voce più sporca e compatta: saturo prima e lascio che il compressore tenga insieme le armoniche che ho aggiunto.

**Un boost prima della compressione.** Se una voce è molto scura, un piccolo boost di presenza prima del compressore lo fa reagire di più sulle parole chiare. Lo faccio di rado, e sempre con movimenti minimi.

**Auto-Tune come effetto.** Quando il suono intonato «a scatti» è un effetto voluto, il correttore resta il primo anello, ma va impostato prima di tutto il resto, perché cambia timbro e dinamica.

## Cosa cambia da un genere all’altro

| Genere | Cosa cambia nella catena |
|---|---|
| Pop e R&B | compressione morbida e costante, molta aria, riverberi e delay curati e automatizzati |
| Rap e trap | Auto-Tune in testa, compressione più decisa, parallelo quasi sempre, voce asciutta e vicina |
| Rock | saturazione più presente, 1176 più spinto, meno aria e più medie |
| Topline EDM | molta compressione e presenza, spazi lunghi in mandata, sidechain sui ritorni |

Per il rap trovi la catena completa nell’articolo sulla [voce rap e trap con Auto-Tune](/it/articoli/voce-rap-trap-autotune), per il pop e l’R&B in quello sul [mix della voce pop e R&B](/it/articoli/mixare-la-voce-pop-rnb). E quando la voce principale è pronta, tocca ai [cori, alle armonie e agli ad-lib](/it/articoli/mixare-cori-armonie-ad-lib).

## Gli errori più comuni

**Troppi plugin.** Una catena di quindici anelli non è più professionale di una da sei. Ogni plugin deve avere un motivo per esserci.

**Boost prima della compressione.** Il compressore schiaccia proprio la frequenza che hai alzato, e la voce diventa dura.

**Riverbero in insert.** Con il riverbero direttamente sulla traccia non puoi filtrarlo, automatizzarlo o condividerlo con i cori. Usa sempre le mandate.

**Giudicare in solo e a volume diverso.** Ogni anello va giudicato nel mix e a pari volume con il bypass. Più forte sembra sempre meglio.

Per l’ultimo anello, lo spazio, ci sono i valori per genere in [riverbero sulla voce](/it/articoli/riverbero-sulla-voce-impostazioni).

## Domande frequenti

**In che ordine vanno EQ e compressore sulla voce?** L’EQ sottrattivo prima del compressore, l’EQ di colore dopo. Così il compressore non reagisce a frequenze inutili e i boost non vengono schiacciati.

**Il de-esser va prima o dopo il compressore?** Di solito dopo, perché la compressione alza le sibilanti. Con sibilanti molto forti in registrazione si usa un de-esser leggero anche prima.

**Dove va l’Auto-Tune nella catena?** All’inizio, prima di EQ e compressione: la correzione dell’intonazione funziona meglio su un segnale pulito e non compresso.

**Quanti plugin servono su una voce?** Spesso bastano sei o sette anelli ben scelti. Conta che ognuno faccia una cosa precisa, e che tu sappia dire quale.

<div class="callout"><p><strong>Vuoi una voce davanti, chiara e piena, che regge su ogni impianto?</strong> Mix con catena vocale ibrida, LA-2A e 1176 hardware, intonazione compresa.</p><a class="cta" href="/it/mix-e-mastering-online">Mix e mastering online</a></div>
