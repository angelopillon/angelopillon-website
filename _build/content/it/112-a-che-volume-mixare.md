---
slug: a-che-volume-mixare
title: "A che volume mixare? Livello d’ascolto, curve isofoniche e orecchie stanche"
seo_title: "A che volume mixare? Il livello d’ascolto giusto in dB"
description: "A che volume mixare e masterizzare: perché il livello cambia quello che senti, i dB SPL di riferimento per una stanza piccola, come calibrare le casse con un fonometro e quanto ascoltare senza rischi."
dek: "Più alzi il volume, più il mix sembra bello. È una trappola: l’orecchio cambia risposta con il livello. Ecco a che volume lavoro e come fissarlo una volta per tutte."
date: 2026-12-14
category: mixing
tutorial: true
howto:
  time: PT20M
  tools: ["Fonometro o app NIOSH SLM", "Rumore rosa a −20 dBFS RMS", "Controller o manopola del volume delle casse"]
order: 50
---

<div class="howto-meta"><span><b>Tempo</b>20 minuti, una volta sola</span><span><b>Livello</b>Base</span><span><b>Serve</b>Un fonometro o un’app di misura, rumore rosa e le tue casse</span></div>

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>L’orecchio non ha una risposta piatta: a volume basso sentiamo meno basse e meno alte, a volume alto tutto sembra più pieno e più bello. Per questo il volume cambia le decisioni di mix.</li>
<li>Gli standard da studio calibrano le casse con rumore rosa a −20 dBFS RMS: 85 dB SPL per cassa nelle sale cinema, 83 nel K-System di Bob Katz, meno nelle stanze piccole.</li>
<li>Nella pratica lavoro quasi sempre a un livello medio, tra 75 e 80 dB SPL nel punto d’ascolto, controllo spesso a volume basso e alzo solo per pochi secondi.</li>
<li>Le orecchie si stancano: 85 dBA per 8 ore è il limite consigliato dal NIOSH, e ogni 3 dB in più il tempo si dimezza.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F8%2F85%2FOcean_Way_and_Yamaha_NS-10_Monitors_at_Audio_Mix_House%252C_Studio_B_%252813430242813%2529.jpg&amp;w=1351&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F8%2F85%2FOcean_Way_and_Yamaha_NS-10_Monitors_at_Audio_Mix_House%252C_Studio_B_%252813430242813%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F8%2F85%2FOcean_Way_and_Yamaha_NS-10_Monitors_at_Audio_Mix_House%252C_Studio_B_%252813430242813%2529.jpg&amp;w=1351&amp;q=80 1351w" sizes="(max-width: 760px) 100vw, 760px" width="1351" height="900" alt="Monitor da studio Yamaha NS-10 e casse principali sopra un banco di missaggio" loading="lazy" decoding="async"><figcaption>Yamaha NS-10 e monitor principali sul banco: lo stesso mix suona diverso su casse diverse, ma anche sulle stesse casse a volumi diversi. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Ocean_Way_and_Yamaha_NS-10_Monitors_at_Audio_Mix_House,_Studio_B_(13430242813).jpg" rel="noopener" target="_blank">Audio Mix House</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

È una delle domande che mi fanno più spesso i produttori che mixano da soli: a che volume devo lavorare? Sembra una questione di gusto, invece cambia il mix. Lo stesso brano, ascoltato a 65 o a 90 dB, porta a decisioni diverse su basse, alte, voce e compressione.

La risposta breve: **a un volume medio, sempre lo stesso, con controlli frequenti più in basso**. La risposta lunga spiega perché, e come fissare quel volume con una misura invece che a sensazione.

## Perché il volume cambia quello che senti

L’orecchio umano non è un microfono di misura. La sua sensibilità cambia con la frequenza e con il livello: a volume basso perdiamo soprattutto le frequenze basse e, in misura minore, le altissime. Alzando il volume la risposta si appiattisce, e il suono sembra più pieno, più ricco, più bello.

Fletcher e Munson lo misurarono già nel 1933; oggi queste curve di uguale sensazione sonora, chiamate curve isofoniche, sono descritte dallo standard ISO 226. La conseguenza pratica per chi mixa è semplice:

- **Se mixi troppo forte**, le basse ti sembrano abbondanti e le tieni basse. A volume normale il mix risulta magro.
- **Se mixi troppo piano**, ti sembrano scarse e le alzi. A volume normale il mix rimbomba.
- **Se cambi volume di continuo**, ogni confronto è falsato: vince sempre la versione più forte.

Per lo stesso motivo nessun confronto tra due versioni, due plugin o due master è onesto se non è fatto a pari volume. Per questo ho messo sul sito un [confronto A/B con reference a pari loudness](/it/strumenti/confronto-ab-reference).

<blockquote class="pull">Più forte sembra sempre meglio. Il volume giusto è quello che non ti fa più cadere in questa trappola.</blockquote>

## Quanto forte, in pratica

Gli standard professionali partono da una calibrazione: si manda un rumore rosa a −20 dBFS RMS a una cassa alla volta e si regola il volume finché un fonometro, in pesatura C e risposta lenta, legge un certo valore nel punto d’ascolto.

| Contesto | Rumore rosa a −20 dBFS RMS, per cassa |
|---|---|
| Sala cinema, standard Dolby | 85 dB SPL |
| Home theatre, raccomandazione Dolby | 79 dB SPL |
| K-System K-20 di Bob Katz | 83 dB SPL |
| Pop, secondo Bob Katz | circa 77 dB SPL |
| Project studio | più basso: per una stanza di esempio Sound On Sound indica 76 dB SPL |

Il motivo per cui le stanze piccole vogliono livelli più bassi è semplice: sei più vicino alle casse e le riflessioni arrivano prima e più forti. Lo stesso volume che in una grande regia è comodo, in una cameretta è stancante.

C’è poi un dettaglio che la tabella non dice: la musica di oggi è molto più forte di un rumore rosa a −20 dBFS RMS. Un master moderno può stare 10 dB sopra. Per questo, oltre alla calibrazione, conviene misurare direttamente il brano mentre suona: nella mia stanza lavoro quasi sempre con la musica tra 75 e 80 dB SPL nel punto d’ascolto, il livello di una conversazione animata.

## Come fissare il tuo volume, passo per passo

<ol class="steps-list">
<li><div><h3>Procurati un fonometro o un’app di misura</h3><p>Un fonometro economico va benissimo per questo scopo. In alternativa c’è l’app NIOSH SLM per iPhone, sviluppata dall’ente americano per la sicurezza sul lavoro. Imposta la pesatura C, risposta lenta, e tieni il microfono nel punto dove sta la tua testa quando mixi, all’altezza delle orecchie.</p></div></li>
<li><div><h3>Genera rumore rosa a −20 dBFS RMS</h3><p>Puoi usare il <a href="/it/strumenti/generatore-di-toni">generatore di toni del sito</a>: produce rumore rosa a un livello preciso, sul canale sinistro, destro o su entrambi. Parti con il volume delle casse basso: il rumore rosa è fastidioso.</p></div></li>
<li><div><h3>Calibra una cassa alla volta</h3><p>Manda il rumore solo alla cassa sinistra e alza il volume finché leggi il valore scelto, per esempio 76 dB SPL in una stanza piccola. Ripeti con la destra e verifica che le due letture coincidano. Se sono diverse di più di un dB, controlla posizione e impostazioni delle casse.</p></div></li>
<li><div><h3>Segna la posizione della manopola</h3><p>Con un pezzo di nastro o una nota sul controller, segna il punto trovato. Da oggi quello è il tuo zero: ci torni ogni volta che inizi a lavorare, così il volume non cambia da un giorno all’altro senza che tu te ne accorga.</p></div></li>
<li><div><h3>Verifica con la musica</h3><p>Fai suonare una reference ben masterizzata del tuo genere e misura il livello medio nel punto d’ascolto. Se supera stabilmente gli 85 dB SPL, abbassa: lavorerai stanco dopo un’ora. Se sei sotto i 70, rischi di gonfiare le basse.</p></div></li>
<li><div><h3>Lavora al livello fisso, controlla più piano</h3><p>Fai il grosso del lavoro al livello segnato. Ogni tanto abbassa di 10–15 dB: a volume basso si sente subito se la voce è troppo bassa o se la cassa sparisce. Alza solo per pochi secondi, per controllare l’energia del ritornello, poi torna giù.</p></div></li>
</ol>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F6%2F60%2FDB_meter_%25283593475816%2529.jpg%2F1920px-DB_meter_%25283593475816%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F6%2F60%2FDB_meter_%25283593475816%2529.jpg%2F1920px-DB_meter_%25283593475816%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F6%2F60%2FDB_meter_%25283593475816%2529.jpg%2F1920px-DB_meter_%25283593475816%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="1050" alt="Fonometro analogico con lancetta e selettore di scala davanti a un monitor" loading="lazy" decoding="async"><figcaption>Anche un fonometro economico basta per fissare il volume di lavoro una volta per tutte. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:DB_meter_(3593475816).jpg" rel="noopener" target="_blank">Jean-Etienne Minh-Duy Poirrier</a>, <a href="https://creativecommons.org/licenses/by-sa/2.0/" rel="noopener" target="_blank">CC BY-SA 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## Orecchie stanche: pause e limiti

Dopo un’ora di ascolto continuo, anche a volume ragionevole, l’orecchio perde sensibilità sulle frequenze alte. Il risultato tipico è un mix che alla sera sembra perfetto e la mattina dopo suona duro e troppo brillante: lo hai equalizzato con orecchie stanche.

Il NIOSH, l’istituto americano per la sicurezza sul lavoro, indica come limite di esposizione consigliato 85 dBA per 8 ore, con una regola semplice: ogni 3 dB in più il tempo si dimezza.

| Livello medio | Tempo massimo consigliato al giorno |
|---|---|
| 85 dBA | 8 ore |
| 88 dBA | 4 ore |
| 91 dBA | 2 ore |
| 94 dBA | 1 ora |
| 100 dBA | 15 minuti |

Le regole che seguo: pausa di qualche minuto ogni 45–60 minuti, niente decisioni importanti su EQ e brillantezza a fine giornata, e un riascolto a orecchie fresche il giorno dopo prima di consegnare.

## E in cuffia?

In cuffia misurare è difficile, e il rischio è alzare senza accorgersene, perché manca la sensazione fisica delle casse. Regola il volume con lo stesso brano di riferimento finché lo senti al livello delle casse, e tienilo lì. Tutto il resto lo trovi nell’articolo su come [mixare in cuffia](/it/articoli/mixare-in-cuffia), e se la stanza è il problema, nel tutorial sul [trattamento acustico dell’home studio](/it/articoli/trattamento-acustico-home-studio).

## Gli errori più comuni

**Alzare il volume per decidere.** Più forte tutto sembra migliore, quindi ogni decisione presa alzando il volume è sbilanciata.

**Cambiare volume ogni sessione.** Senza un riferimento fisso, ogni giorno parti da un orecchio diverso e il mix cambia direzione.

**Mixare sempre piano.** Il volume basso è un controllo prezioso, non un modo di lavorare: le basse finiscono per essere troppe.

**Ignorare la fatica.** Un mix chiuso all’una di notte dopo sei ore di ascolto va sempre riascoltato il giorno dopo.

## Domande frequenti

**Qual è il volume giusto per mixare in dB?** In una stanza piccola, un livello medio della musica tra 75 e 80 dB SPL nel punto d’ascolto è un buon punto di partenza. Negli studi grandi si calibra più in alto, fino a 83–85 dB SPL per cassa con rumore rosa.

**Mixare a volume basso è meglio?** È utile per controllare l’equilibrio, ma non per tutto il lavoro: a volume basso l’orecchio sente meno basse e tende a farti esagerare.

**A che volume si fa il mastering?** Allo stesso livello fisso, calibrato e sempre uguale: nel mastering il confronto con le reference a pari volume è ancora più importante.

**Serve davvero un fonometro?** Per fissare il volume una volta, sì: anche uno economico o un’app ben fatta bastano. Poi basta la tacca sulla manopola.

<div class="callout"><p><strong>Non sei sicuro di quello che senti nella tua stanza?</strong> Ascolto il tuo mix su un sistema calibrato e ti dico cosa cambiare, punto per punto.</p><a class="cta" href="/it/feedback-mix">Feedback sul mix</a></div>

## Fonti

- [NIOSH, Understand Noise Exposure](https://www.cdc.gov/niosh/noise/prevent/understand.html)
- [NIOSH Science Blog, limiti di esposizione al rumore](https://blogs.cdc.gov/niosh-science-blog/2016/02/08/noise/)
- [Bob Katz, calibrazione dei monitor con il K-System](https://www.digido.com/ufaqs/monitor-calibration-with-k-system/)
- [Sound On Sound, livelli di ascolto di riferimento per il project studio](https://www.soundonsound.com/techniques/establishing-project-studio-reference-monitoring-levels)
