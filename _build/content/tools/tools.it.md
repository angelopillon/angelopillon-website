=== hub ===
## Perché esistono questi strumenti

Ogni giorno faccio misure: il loudness prima e dopo il mastering, la correlazione di un mix molto largo, il tempo di un delay, l’altezza di una cassa. Questi sono gli stessi controlli, nella versione che volevo poter dare ai miei clienti: gratuiti, senza registrazione e senza caricare da nessuna parte musica ancora inedita.

## Come funzionano

Ogni strumento gira nel tuo browser. I file audio vengono decodificati e analizzati sul tuo computer con la Web Audio API e non vengono mai inviati a un server. Anche gli strumenti che producono suono, cioè il generatore di toni, il test di casse e cuffie e il metronomo, lo sintetizzano direttamente nel browser.

## Cosa non sostituiscono

Un meter ti dice dove si trova un brano, non se suona bene. Usa i numeri per controllare le orecchie, poi fidati delle orecchie. Quando numeri e orecchie non sono d’accordo e non capisci perché, è esattamente il tipo di problema che risolvo nel mix e nel mastering.

Se vuoi approfondire, gli articoli su [LUFS e streaming nel 2026](/it/articoli/lufs-streaming-2026) e sul [true peak](/it/articoli/true-peak-1-dbtp) spiegano i numeri più importanti.

=== meter ===
## Cosa significano i numeri

- **Integrato** è il loudness dell’intero brano, con il gating che impedisce a silenzi e intro tranquille di abbassarlo. È il valore che le piattaforme di streaming usano per decidere il volume di riproduzione.
- **Short-term max** è il tratto di 3 secondi più forte, di solito il drop o il ritornello. **Momentary max** sono i 400 ms più forti.
- **True peak** è il punto più alto della forma d’onda ricostruita, misurato con un sovracampionamento di quattro volte, come prevede la BS.1770. **Picco campione** è il valore del campione più alto. Quando il true peak è più alto, la forma d’onda supera i campioni tra un campione e l’altro.
- **LRA**, il loudness range, è la distanza tra le parti più tranquille e quelle più forti: dal 10° al 95° percentile del loudness short-term, come nella EBU Tech 3342.
- **Ampiezza (S/M)** confronta il segnale side con il mid. Più è basso, più il brano è stretto.
- **Tonalità** e **tempo** sono stime, con un livello di affidabilità per la tonalità. Usale come punto di partenza.

## I target sono riferimenti, non obiettivi

I pulsanti del target (Streaming −14, Apple −16, Club −9 o Altro) decidono solo con cosa confrontare la lettura. Una piattaforma di streaming riproduce un master a −9 LUFS a −14: non premia un master che ci arriva da solo. La tabella delle piattaforme mostra cosa fa ogni servizio al tuo file: il guadagno applicato, il livello a cui suona e dove finiscono i picchi.

## Controlli e confronto

I controlli segnalano clipping, offset DC, problemi di fase e di compatibilità mono, un rapporto tra picchi e loudness insolito e un true peak sopra il tetto. Masterizzo con un tetto tra −0,3 e −0,2 dBTP e un limiter true peak: spiego perché in [questo articolo](/it/articoli/true-peak-1-dbtp).

Trascina un brano commerciale nel pannello di confronto per vedere i due brani affiancati. Confrontare lo short-term del tuo drop con quello del riferimento ti dice più di quanto ti dica l’integrated.

## Precisione e privacy

Il misuratore decodifica il file nel browser, lo ricampiona a 48 kHz e applica la pesatura K, il gating e il sovracampionamento del true peak previsti dalla ITU-R BS.1770-4. Una sinusoide stereo a 997 Hz a −20 dBFS legge −20,0 LUFS, come deve. Il tuo audio non lascia mai il tuo computer.

=== stereo ===
## Cosa misura

- **Correlazione media e minima:** quanto si assomigliano i canali sinistro e destro, da +1 (mono) a 0 (nessuna relazione) a −1 (polarità opposta).
- **Tempo sotto lo zero:** la parte del brano con correlazione negativa. In quei momenti, in mono, il brano perde volume o qualcosa sparisce.
- **Bilanciamento:** se un canale è più forte dell’altro.
- **Ampiezza (S/M):** l’energia del side rispetto a quella del mid.
- **Somma in mono:** di quanto si abbassa il brano sommato in mono, in LU. Un materiale del tutto scorrelato perde 3 LU; una perdita maggiore indica materiale in controfase.
- **Per banda:** correlazione, ampiezza e quota di energia in sei bande, dai sub all’aria.
- **Correlazione nel tempo** e **vettorscopio** degli otto secondi più forti, per trovare esattamente dove l’immagine si sfalda.

## Come leggerlo

Un mix sano sta per gran parte del tempo tra circa +0,3 e +0,9. Brevi discese verso lo zero nelle code dei riverberi sono normali. Sotto i 200 Hz la correlazione dovrebbe restare sopra +0,7: gli impianti da club sommano i sub in mono, e un basso largo si indebolisce proprio dove conta di più. L’analizzatore segnala una correlazione negativa per più del 5% del brano e una perdita in mono oltre 3,5 LU.

## Ascolta quello che sparisce

Passa da **Stereo** a **Mono** e a **Side** mentre il brano suona. Il side è esattamente ciò che si cancella quando il brano viene sommato in mono: se lì senti la cassa, il basso o la voce principale, qualcosa è fuori fase. Il metodo completo è nel [tutorial su fase e compatibilità mono](/it/articoli/fase-compatibilita-mono).

Analisi e riproduzione avvengono nel browser. Nulla viene caricato.

=== ab ===
## Perché pareggiare il loudness

Un brano che suona 1 dB più forte sembra più pieno, più brillante e più coinvolgente, anche quando non è migliore. Confrontare il tuo mix con un riferimento masterizzato senza pareggiare il volume è il modo più comune per prendere le decisioni sbagliate. Questo player misura il loudness integrato dei due brani e applica il guadagno che li rende uguali prima che tu li ascolti.

## Come si usa

1. Carica il tuo brano come A e un riferimento come B. Vanno bene WAV, AIFF, FLAC e MP3.
2. Lascia attivo **Pari loudness**. Il guadagno applicato a ogni brano compare sotto il nome.
3. Premi play e passa dall’uno all’altro con i pulsanti o con la tastiera: lo spazio avvia e ferma, A e B selezionano, X scambia. I due brani restano nella stessa posizione, quindi confronti lo stesso momento.
4. Attiva **Alla cieca** per nascondere quale è quale. Ascolta, decidi, poi premi **Svela**.

## Cosa ascoltare

Comincia dalle basse: allo stesso volume, la tua cassa è chiara quanto quella del riferimento, il basso altrettanto solido? Poi la voce: sta davanti nello stesso modo? Poi gli alti: il riferimento è più morbido, o più aperto? Una differenza che senti ancora a pari loudness è una differenza vera.

Scegli riferimenti recenti nel tuo genere. Tutto avviene sul tuo computer: i file non vengono mai caricati.

=== delay ===
## La tabella dei delay

Ogni riga è una figura musicale al tuo tempo, in millisecondi, in tre versioni: normale, puntata (una volta e mezza più lunga) e terzinata (due terzi). L’ultima colonna dà lo stesso valore come frequenza in hertz, per LFO, tremolo e auto-pan. Fai clic su un valore per copiarlo.

I delay da un quarto stanno nel groove. L’ottavo puntato crea il movimento «rotolante» di tanti dischi pop e dance. Le terzine fanno swingare il delay contro una batteria dritta. Su una voce, un ottavo o un quarto, filtrato in modo che si ripetano solo i medi, non copre la frase successiva.

## Riverbero e dinamica

La tabella del riverbero propone pre-delay e decay per quattro dimensioni di stanza, in modo che la coda finisca a tempo invece di sporcare il colpo successivo. Un pre-delay più lungo tiene la sorgente vicina e le dà spazio intorno. Ne parlo nell’articolo sulla [profondità nel mix](/it/articoli/profondita-mix).

La tabella della dinamica suggerisce i rilasci per compressori, sidechain e gate, legati al tempo. Un rilascio che si chiude poco prima del colpo successivo fa respirare il compressore con il groove invece che contro.

## Tap tempo

Se non conosci il BPM, batti il tempo sul pulsante grande, o con la barra spaziatrice, insieme al brano. Bastano pochi colpi per una lettura stabile. Usa Metà e Doppio per passare tra half-time e double-time.

Sono punti di partenza: un arrangiamento pieno chiede spesso code più corte di quelle che suggerisce il calcolo.

=== tuning ===
## La tabella

Scegli fondamentale e modo del brano. La tabella elenca le note basse di quella tonalità, dai sub profondi ai medio-bassi, con la frequenza e il ruolo: fondamentale, terza o quinta. Sono le altezze su cui possono stare il corpo di una cassa o un 808 senza scontrarsi con l’armonia. Puoi suonarle per sentirle insieme al brano, partendo con il volume basso: sono sinusoidi pure.

## Da Hz a nota

Scrivi una frequenza, per esempio la fondamentale della cassa letta su un analizzatore di spettro, e il convertitore mostra la nota più vicina e di quanti cent è crescente o calante. Riaccorda il campione di quella quantità nel campionatore.

## Riferimento e notazione

Il riferimento predefinito è La = 440 Hz. Se un progetto è accordato a 432 o 442 Hz, cambialo e tutte le frequenze si aggiornano.

La tabella usa la notazione scientifica, in cui il Do centrale è C4. Ableton, Logic, Pro Tools e Cubase di solito chiamano quel Do C3, FL Studio C5. Se il tuo DAW mostra un’ottava diversa, fidati della frequenza. Il metodo completo è nel [tutorial su kick e 808](/it/articoli/accordare-kick-808).

=== streaming ===
## Come funziona il calcolo

Inserisci il loudness integrato e il true peak del tuo master, oppure trascina il file e lascia che la pagina li misuri. Per ogni piattaforma la tabella mostra il livello di riferimento, il guadagno applicato, il livello a cui suonerà il brano e dove finisce il true peak dopo quel guadagno.

- **Più forte del riferimento:** la piattaforma abbassa il brano. Nient’altro cambia.
- **Più basso del riferimento:** Spotify e Apple Music lo alzano solo quanto permettono i picchi; YouTube, Tidal, Amazon Music e Deezer non lo alzano.
- **Spotify Alto**, a −11 LUFS, alza i brani più bassi fino a un limiter che interviene a −1 dB.
- **Beatport e la riproduzione in club** non normalizzano: suona quello che consegni.

## Da dove vengono i valori

Spotify documenta la normalizzazione nel dettaglio: −14 LUFS in modalità Normale, quella predefinita, −11 in Alto, −19 in Basso, con 1 dB di margine sul true peak quando alza un brano. Sound Check di Apple Music lavora a −16. I valori di YouTube, Tidal e Amazon Music (intorno a −14) e di Deezer (intorno a −15) vengono da documentazione più sintetica e da misure. Sono riferimenti affidabili, ma possono cambiare nel tempo.

## Cosa farne

Un master abbassato di 5 dB non viene penalizzato: suona allo stesso volume degli altri, con la densità che ha. La domanda utile non è come arrivare a −14, ma come suona il tuo brano accanto agli altri quando tutti suonano a −14. Per sentirlo, confrontalo con un riferimento a pari loudness nel [confronto A/B](/it/strumenti/confronto-ab-reference). Il quadro completo è in [LUFS e streaming nel 2026](/it/articoli/lufs-streaming-2026).

=== camelot ===
## Come funziona la ruota

Il sistema Camelot assegna a ogni tonalità un codice da 1 a 12, con A per le minori e B per le maggiori. I codici vicini hanno quasi tutte le note in comune, quindi il passaggio dall’uno all’altro suona naturale. Fai clic su una tonalità e si accendono quelle compatibili, con il tipo di passaggio:

- **Stesso codice:** la stessa tonalità, il mix più morbido.
- **Un passo in un senso o nell’altro**, per esempio da 8A a 7A o 9A: il cambio più sicuro.
- **Stesso numero, lettera diversa**, da 8A a 8B: la relativa maggiore o minore, un cambio di atmosfera.
- **Due passi avanti:** una spinta di energia che funziona per poche battute.
- **Un semitono sopra:** un salto drammatico, ideale su un break.

## Trovare la tonalità di un brano

Se non conosci la tonalità, lo strumento [trova tonalità e BPM](/it/strumenti/trova-tonalita-bpm) la stima dal file, con un livello di affidabilità. Sull’elettronica molto densa il riconoscimento è buono ma non perfetto: confermalo a orecchio sulla linea di basso.

## Anche per chi produce

La ruota non serve solo ai DJ. Scrivere in una tonalità vicina a quelle che suonano i DJ del tuo genere rende il brano più facile da mixare, e la ruota aiuta a scegliere la tonalità di un remix o di un edit. Se lavori sulle basse, abbinala allo [strumento di accordatura kick e 808](/it/strumenti/accordatura-kick-808).

=== keybpm ===
## Come funziona il rilevamento

La pagina decodifica il file nel browser e lo analizza due volte. Per la **tonalità** costruisce un profilo cromatico, cioè quanta energia cade su ciascuna delle dodici note lungo tutto il brano, e lo confronta con i profili delle 24 tonalità maggiori e minori. Vince quella più vicina, e lo scarto dalla seconda diventa il livello di affidabilità. Per il **tempo** segue gli attacchi del brano, i punti in cui l’energia sale di colpo, e trova il periodo con cui si ripetono in modo più regolare.

## Quanto fidarsi

- **Affidabilità alta:** sulla maggior parte di pop, house, techno e hip hop la tonalità è giusta al primo colpo. Verificala comunque sulla linea di basso.
- **Media o bassa:** il brano cambia tonalità, usa una scala modale o è costruito più su batteria e rumore che su note. Suona la fondamentale su una tastiera sopra il drop e fidati dell’orecchio.
- **Tempo:** un beat trap in half time può risultare 70 o 140 BPM, e sono giusti tutti e due. Per questo vedi anche i valori dimezzato e doppio.

## Cosa farci

Il codice Camelot ti dice quali brani si mixano armonicamente con questo: le tonalità compatibili sono elencate sotto il risultato e si aprono sulla [ruota di Camelot](/it/strumenti/ruota-camelot). Il tempo si apre nel [calcolatore di delay e riverbero](/it/strumenti/calcolatore-delay-riverbero), così i delay e le code di riverbero cadono a tempo. Se ti servono anche loudness e true peak, il [misuratore LUFS](/it/strumenti/misuratore-lufs) li misura insieme a tonalità e BPM.

=== royalties ===
## Da dove vengono le tariffe

I valori di partenza sono i pagamenti medi ogni 1.000 stream agli artisti indipendenti nel 2024, dal rapporto di Duetti sull’economia della musica: circa 8,80 $ su Amazon Music, 6,80 $ su Tidal, 6,20 $ su Apple Music, 4,80 $ su YouTube Music e Deezer, 3,00 $ su Spotify. Sono medie: la tua tariffa reale dipende da dove vivono i tuoi ascoltatori, da quanti pagano un abbonamento e dal mese dell’anno. Ogni tariffa della tabella si può modificare, così puoi inserire i numeri dei rendiconti del tuo distributore.

## Cosa comprende la stima, e cosa no

- **Compreso:** i diritti sulla registrazione, la quota pagata per il master, che ti arriva tramite distributore o etichetta.
- **Quota di distributore o etichetta:** un distributore ad abbonamento non trattiene nulla sugli stream, uno a commissione di solito tiene dal 10 al 20%, un’etichetta tiene quello che dice il contratto.
- **Non compreso:** i diritti editoriali per autori ed editori, pagati a parte dalle società di gestione collettiva come la SIAE, e i costi di eventuali campioni.
- **Il minimo di Spotify:** dal 2024 un brano deve superare i 1.000 stream in 12 mesi per ricevere i diritti sulla registrazione da Spotify. Con la casella spuntata il calcolatore lo applica.

## Perché il suono conta comunque

Il numero di stream dipende da quante volte la gente riascolta il brano e da quante playlist lo tengono. Un master che regge accanto agli altri brani di una playlist, una volta che la normalizzazione ha portato tutto allo stesso livello, è la parte di questa equazione che controlli in studio. Come si dividono i soldi lo trovi in [Quanto paga Spotify per stream?](/it/articoli/quanto-paga-spotify-per-stream)

=== filesize ===
## Come si calcola la dimensione

Un file WAV o AIFF non compresso è aritmetica semplice: frequenza di campionamento × risoluzione × canali dà i bit al secondo, e la durata fa il resto. Tre minuti di audio stereo a 24 bit e 48 kHz sono 288.000 byte al secondo, circa 51,8 MB. MP3 e AAC hanno un bitrate fisso, quindi la dimensione dipende solo da bitrate e durata. Il FLAC è lossless ma compresso, e quanto dipende dalla musica: un master denso e forte si comprime meno di una registrazione acustica tranquilla.

## MB o MiB

Il calcolatore mostra le dimensioni in megabyte decimali, come li contano macOS e i produttori di dischi. Windows divide per 1.024 invece che per 1.000 e mostra un numero più piccolo per lo stesso file: trovi entrambi i valori.

## Quale formato consegnare

- **A un fonico di mix o mastering:** WAV o AIFF alla frequenza della sessione, a 24 bit o 32 bit float, mai MP3. Come esportare bene le tracce lo spiego in [Esportare le tracce per mix e mastering](/it/articoli/esportare-tracce-mix-mastering).
- **A un distributore:** di solito WAV a 16 o 24 bit e 44,1 kHz o più, secondo le sue specifiche. L’elenco completo è in [Formati di consegna del master](/it/articoli/formati-consegna-master).
- **Oltre i 4 GB:** un WAV standard non può superare i 4 GB. Registrazioni multitraccia lunghe ad alta frequenza di campionamento richiedono RF64 o BWF64.

=== tone ===
## A cosa serve un generatore di toni in studio

Un tono puro è il segnale di test più semplice che esista, ed è proprio per questo che mostra cose che la musica nasconde. Con una sinusoide trovi la frequenza a cui la stanza rimbomba, il punto in cui un altoparlante comincia a vibrare, o la nota su cui cade una risonanza in una registrazione. Mandala in un plugin di saturazione e guarda su un analizzatore quali armoniche aggiunge.

## Forme d’onda e rumore

- **La sinusoide** contiene solo la fondamentale: è il segnale per misurare, accordare e controllare a orecchio un impianto.
- **Triangolare, quadra e dente di sega** contengono armoniche, dalla triangolare più morbida al dente di sega più brillante. Sono i mattoni della sintesi sottrattiva.
- **Il rumore rosa** ha la stessa energia in ogni ottava e per questo suona equilibrato: è il segnale abituale per regolare il livello dei monitor e confrontare le casse.
- **Il rumore bianco** ha la stessa energia a ogni frequenza e suona più chiaro.

## Il livello

Per le quattro forme d’onda il livello è il picco in dBFS. Una sinusoide a −18 o −20 dBFS è il classico tono di riferimento per allineare macchine e convertitori. Per il rumore è il livello RMS, misurato come per una sinusoide: il rumore rosa a −20 dBFS è il segnale standard per calibrare il volume di ascolto. Il rumore ha picchi alti, quindi il suo livello non può arrivare fino a 0 dBFS.

## Sweep, periodo e lunghezza d’onda

Lo sweep passa da una frequenza all’altra in modo logaritmico, quindi ogni ottava dura lo stesso tempo. Fallo suonare piano sui monitor e ascolta le note che diventano più forti o che quasi spariscono: lì stanno i modi e le cancellazioni della tua stanza. La lunghezza d’onda aiuta a capire perché: 100 Hz in aria sono lunghi 3,43 m, ed è per questo che le stanze piccole reagiscono così tanto sulle basse. Cosa fare con la stanza è spiegato in [Trattamento acustico dell’home studio](/it/articoli/trattamento-acustico-home-studio).

=== speakers ===
## Perché controllare l’ascolto

Ogni decisione di mix dipende da quello che casse o cuffie ti fanno sentire. Canali invertiti, una cassa collegata con la polarità al rovescio o bassi che si fermano a 60 Hz possono passare inosservati per anni mentre ascolti musica, e intanto falsano ogni giudizio. I cinque test durano in tutto circa un minuto.

## I cinque test

1. **Sinistra e destra:** il rumore arriva dal lato giusto? I canali invertiti sono più frequenti di quanto si pensi, soprattutto dopo aver spostato l’impianto o cambiato i cavi. Con Entrambi il rumore deve stare esattamente al centro: se pende da un lato, un canale è più forte o non sei seduto al centro.
2. **Polarità:** con le due casse collegate allo stesso modo, il rumore è un punto fermo al centro. Con una al rovescio diventa diffuso, difficile da localizzare, e i bassi spariscono. In cuffia il segnale in controfase suona largo, come se fosse fuori dalla testa.
3. **Bassi:** i toni da 200 a 20 Hz mostrano fin dove scende davvero il tuo impianto. Molti monitor piccoli si fermano intorno a 50 o 60 Hz: sotto mixi alla cieca e ti serve un analizzatore o un secondo ascolto.
4. **Alti:** i toni da 8 a 20 kHz mostrano il limite superiore di impianto e udito insieme. Questo test controlla l’attrezzatura: non è un test dell’udito.
5. **Sweep:** una passata uniforme su tutte le frequenze. Quello che qui vibra, risuona o diventa di colpo più forte fa lo stesso con la musica.

## Cosa fare con il risultato

Sistema prima quello che si può sistemare: collega bene i cavi, metti le casse alla stessa distanza, togli dalla stanza gli oggetti che vibrano. Quello che resta va conosciuto e messo in conto quando mixi, per esempio con le tracce di riferimento. Approfondisci in [Mixare in cuffia](/it/articoli/mixare-in-cuffia) e in [Perché la stessa canzone suona diversa in macchina](/it/articoli/perche-una-canzone-suona-diversa-in-macchina).

=== metronome ===
## Perché questo metronomo non sbanda

Molti metronomi online fanno partire ogni click con un timer del browser, e quel timer oscilla ogni volta che il computer ha altro da fare. Qui ogni click viene programmato in anticipo sul clock audio, lo stesso che governa la riproduzione. La distanza tra due click è quindi precisa al campione, anche quando la pagina è occupata o lavora in background.

## Misura, accento e suddivisione

Imposta i battiti per misura, da 1 a 12: 4 per un 4/4, 3 per un valzer, 6 per un 6/8 se conti gli ottavi. Il primo battito ha una nota più alta quando l’accento è attivo. La suddivisione aggiunge click più bassi tra un battito e l’altro: ottavi, terzine o sedicesimi. Aiuta soprattutto ai tempi lenti, dove la distanza tra due battiti è troppo lunga per sentirla con sicurezza.

## Tap tempo e indicazioni di tempo

Per trovare il tempo di una canzone, batti a tempo sul pulsante del tap o sul tasto T. Sotto il numero trovi l’indicazione di tempo, da Largo ad Andante, Allegro e Presto, come la leggi sugli spartiti.

## Per studiare e per registrare

Studia un passaggio difficile lentamente finché non è pulito, poi alza il tempo a piccoli passi di 5 BPM. In registrazione il click rende due volte: una take a tempo fisso si può editare, unire ad altre take e mixare poi con delay sincronizzati al tempo. I tempi giusti li trovi nel [calcolatore di delay e riverbero](/it/strumenti/calcolatore-delay-riverbero).

=== db ===
## I decibel in una frase

Un decibel non è un valore ma un rapporto su scala logaritmica. Per tensioni e ampiezze dB = 20 × log10 del rapporto, per le potenze dB = 10 × log10. Da qui i numeri da sapere a memoria: +6 dB raddoppiano l’ampiezza, −6 dB la dimezzano, +20 dB sono un fattore 10. Per la potenza bastano +3 dB per raddoppiare.

## Somma di livelli

Due segnali a 80 dB ciascuno non fanno mai 160 dB. Se sono diversi, cioè non correlati come due strumenti, si sommano le potenze: insieme fanno 83 dB. Se sono identici e in fase, per esempio la stessa traccia due volte, si sommano le ampiezze: insieme fanno 86 dB. Ecco perché un bus di mix si riempie così in fretta, e perché la stessa traccia raddoppiata è più forte di 6 dB e non di 3.

## dBu, dBV e volt

I livelli analogici hanno riferimenti fissi: 0 dBu sono 0,775 V, 0 dBV è 1 V. Le macchine professionali lavorano a +4 dBu (1,23 V), quelle consumer a −10 dBV (0,316 V). Tra le due ci sono poco meno di 12 dB: per questo un apparecchio consumer arriva basso a un ingresso professionale. Come tenere puliti i livelli dentro il DAW è nel [tutorial sul gain staging](/it/articoli/gain-staging-daw).

## Livello e distanza

In campo libero una sorgente puntiforme perde 6 dB a ogni raddoppio della distanza. In una stanza si perde meno, perché le riflessioni riportano energia. Resta una buona regola pratica, per esempio per stimare quanto è forte un monitor nel punto di ascolto.

=== notes ===
## Da dove vengono le frequenze

Nel temperamento equabile ogni semitono è più alto del precedente dello stesso fattore: la radice dodicesima di 2, circa 1,0595. Dodici semitoni fanno un’ottava, cioè esattamente il doppio della frequenza. Tutto parte dal diapason, il La4, di norma a 440 Hz. Per qualsiasi nota: frequenza = diapason × 2 elevato a (distanza in semitoni ÷ 12).

## Da Hz a nota e da nota a Hz

Scrivi una frequenza, per esempio una risonanza trovata con l’EQ, e vedi la nota più vicina e di quanti cent si discosta. Un cent è un centesimo di semitono. Al contrario, il secondo riquadro ti dà frequenza, lunghezza d’onda e numero MIDI di qualsiasi nota.

## Perché serve quando mixi

Sapere su quale nota cade una frequenza porta a decisioni di EQ migliori. Una risonanza sulla fondamentale della tonalità spesso fa parte della musica; una che cade tra due note dà quasi sempre fastidio. Per kick e 808 è la nota a decidere se le basse sostengono il brano o gli lavorano contro: per questo c’è lo strumento per [accordare kick e 808](/it/strumenti/accordatura-kick-808). Dove sta ogni strumento nello spettro lo trovi nell’articolo sulle [frequenze degli strumenti](/it/articoli/frequenze-degli-strumenti-eq).

## Diapason e notazione

440 Hz è lo standard. Alcune orchestre accordano a 442 o 443 Hz, alcune produzioni a 432 Hz: cambia il riferimento e tutta la tabella si ricalcola. La tabella usa i nomi italiani delle note con accanto la lettera che vedi nei DAW (La = A, Si = B) e la notazione scientifica delle ottave: il Do centrale è Do4, cioè C4 e nota MIDI 60, anche se alcuni DAW lo chiamano C3.
