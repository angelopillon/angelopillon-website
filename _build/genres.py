# -*- coding: utf-8 -*-
"""The pages by genre: one page for each family of music and language, for who looks for "afro house mixing and mastering" and not for "a mix engineer".
Each one has its own before/after tracks, its own way of working, its own questions. Nothing here is generic text with the name of the genre changed:
if a new genre has no track to hear and nothing particular to say, it does not get a page.
Every technical value is the same one written in the articles. The prices come from the price list (strings.py)."""

ORDER = ["afro", "house", "techno", "pop", "rap"]

# titles of _build/prima_dopo.yaml
TRACKS = {
    "afro": ["Afro House", "Melodic House"],
    "house": ["Tech House", "House", "Tech House II"],
    "techno": ["EDM", "Electronic", "EDM II"],
    "pop": ["Pop", "Alt Pop", "Gospel Pop", "Latin Pop", "Acoustic Pop"],
    "rap": ["Melodic Rap"],
}

# keys of reviews.py: first the one that names the genre, then the one in the language of the page
QUOTES = {
    "afro": ["euphor", "depth", "toth", "years20"],
    "house": ["housepop", "genres", "toth", "sits"],
    "techno": ["techno", "check", "crafted", "shows"],
    "pop": ["sits", "vocal", "indiepop", "edits"],
    "rap": ["lowend", "punchy", "traction", "refs"],
}
OWN = {
    "it": dict(afro="moiozz", house="rdm_master", techno="rdm_master", pop="rdm", rap="rdm"),
    "de": dict(afro="druck", house="druck", techno="gus", pop="song", rap="rhis"),
    "es": dict(afro="ganlor", house="ganlor", techno="ganlor", pop="ganlor", rap="ganlor"),
}

# articles to read from each page (group or slug), and the articles whose offer points at the page of the genre
RELATED = {
    "afro": ["mastering-afro-house", "low-end-melodic-techno-mixing", "accordare-kick-808", "beatport-vs-spotify-mastering"],
    "house": ["cassa-e-basso-nel-mix", "traccia-dj-friendly", "beatport-vs-spotify-mastering", "sidechain-compression-edm"],
    "techno": ["mastering-techno", "low-end-melodic-techno-mixing", "sidechain-compression-edm", "rumble-techno-come-farlo"],
    "pop": ["mixing-vocals-pop-rnb", "compressione-voce", "intonare-la-voce-con-melodyne", "esportare-tracce-mix-mastering"],
    "rap": ["voce-rap-trap-autotune", "mixare-la-voce-su-un-beat", "accordare-kick-808", "esportare-tracce-mix-mastering"],
}
ARTICLES = {
    "mastering-afro-house": "afro",
    "cassa-e-basso-nel-mix": "house", "traccia-dj-friendly": "house", "beatport-vs-spotify-mastering": "house", "bpm-generi-musica-elettronica": "house",
    "mastering-techno": "techno", "low-end-melodic-techno-mixing": "techno", "sidechain-compression-edm": "techno", "rumble-techno-come-farlo": "techno", "perche-il-drop-suona-debole": "techno",
    "mixing-vocals-pop-rnb": "pop", "mixare-cori-armonie-ad-lib": "pop", "raddoppiare-la-voce": "pop", "quanto-forte-la-voce-nel-mix": "pop",
    "voce-rap-trap-autotune": "rap", "mixare-la-voce-su-un-beat": "rap", "accordare-kick-808": "rap",
}

UI = {
    "it": dict(label="Generi", h2="Il tuo genere.", lead="Ogni genere chiede un mix diverso. Scegli il tuo: i prima e dopo, cosa curo, cosa mandarmi.", others="Altri generi", services="I servizi", all="Tutti i prima e dopo",
               solo=("Solo mastering, un brano", "Solo mastering, EP di 4 brani"), more="Mix e mastering {g}",
               short=dict(afro="afro house", house="house e tech house", techno="techno ed EDM", pop="pop e R&B", rap="rap e trap")),
    "en": dict(label="Genres", h2="Your genre.", lead="Every genre asks for a different mix. Pick yours: the before and afters, what I look after, what to send me.", others="Other genres", services="Services", all="All the before and afters",
               solo=("Mastering only, one song", "Mastering only, EP of 4 songs"), more="{g} mixing and mastering",
               short=dict(afro="Afro house", house="House and tech house", techno="Techno and EDM", pop="Pop and R&B", rap="Rap and hip hop")),
    "de": dict(label="Genres", h2="Dein Genre.", lead="Jedes Genre braucht einen anderen Mix. Wähle deins: die Vorher-nachher-Beispiele, worauf ich achte, was ich von dir brauche.", others="Weitere Genres", services="Leistungen", all="Alle Vorher-nachher-Beispiele",
               solo=("Nur Mastering, ein Song", "Nur Mastering, EP mit 4 Songs"), more="Mixing und Mastering für {g}",
               short=dict(afro="Afro House", house="House und Tech House", techno="Techno und EDM", pop="Pop und R&B", rap="Rap und Hip-Hop")),
    "es": dict(label="Géneros", h2="Tu género.", lead="Cada género pide una mezcla distinta. Elige el tuyo: los antes y después, qué cuido, qué enviarme.", others="Otros géneros", services="Los servicios", all="Todos los antes y después",
               solo=("Solo mastering, un tema", "Solo mastering, EP de 4 temas"), more="Mezcla y mastering {g}",
               short=dict(afro="afro house", house="house y tech house", techno="techno y EDM", pop="pop y R&B", rap="rap y trap")),
}

PAGES = {}

# ------------------------------------------------------------------ Italiano
PAGES["it"] = {
    "afro": dict(
        path="/it/mix-mastering-afro-house", name="Afro house e melodic house", line="Percussioni vive, basse profonde.",
        title="Mix e mastering afro house e melodic house | Angelo Pillon",
        description="Mix e mastering afro house e melodic house: percussioni vive, basse compatte in mono, voci calde. Due brani prima e dopo da ascoltare. Da $60.",
        h1="Mix e mastering per afro house e melodic house",
        lead="Percussioni che respirano, basse che spingono senza gonfiarsi, voci che stanno sopra senza pungere. Mandami le tracce o il mix: il brano torna pronto per il set e per lo streaming.",
        listen_h="Afro House e Melodic House, prima e dopo.",
        listen_p="Due brani come sono arrivati e come sono usciti dallo studio. Passa da uno all’altro mentre suonano: stesso punto, ognuno al suo volume.",
        sections=[
            ("Le percussioni prima di tutto", [
                "Conga, shaker, djembe e tom sono fatti di attacchi. Se il limiter li appiattisce, il brano suona più forte e meno vivo. Per questo tolgo i picchi prima, con un clipper leggero o con il nastro, e lascio al limiter 1 o 2 dB di lavoro invece di 4 o 5.",
                "Nel mix faccio la stessa cosa con lo spazio: ogni percussione ha la sua distanza e il suo posto nello stereo, così il groove si sente anche quando suonano tutte insieme."]),
            ("Cassa e basso, un solo movimento", [
                "Nell’afro house la cassa è morbida e il basso suona con lei. Controllo che siano accordati al brano, tengo in mono tutto quello che sta sotto i 120-150 Hz e ascolto come si sommano, perché il drop non si gonfi in un club.",
                "Nella melodic house il sub ha un solo padrone alla volta. Se lo tiene il basso, si abbassa di 4-6 dB quando arriva la cassa e torna su con dolcezza prima del colpo dopo. Un po’ di saturazione aggiunge le armoniche che fanno seguire la linea anche dal telefono."]),
            ("Voci, kalimba, flauti: calore senza asprezza", [
                "Voci, cori, kalimba, marimba e flauti vivono tra 1 e 5 kHz, la zona che un limiter rende tagliente. Un EQ dinamico li tiene morbidi nei passaggi forti e li lascia interi negli altri. Se il brano ha una voce, l’intonazione fa parte del mix.",
                "Riverbero e delay costruiscono la profondità: davanti il ritmo, dietro le melodie. È questo che fa sembrare grande un brano afro house, più del volume."]),
        ],
        includes=["Mix completo dalle tue tracce, con il master compreso", "Intonazione della voce, quando c’è", "Basse controllate in mono, percussioni con l’attacco intatto",
                  "Una prima versione con le note su cosa ho cambiato e perché", "Master in WAV per Beatport, club e streaming"],
        need=["Tracce in WAV, esportate tutte dallo stesso punto", "BPM e tonalità del brano", "Nessun limiter sul bus master", "Un brano afro house che ami, come riferimento"],
        faqs=[("Quanto costano mix e mastering di un brano afro house?", "Mix e master partono da $125 fino a 10 stem, sono $185 fino a 30 e $240 fino a 60 stem in catena analogica completa, con revisioni illimitate. Se il mix è già pronto, il mastering costa $60 a brano e $180 per un EP di quattro."),
              ("Quanto deve essere forte un master afro house?", "Per il club i drop stanno di solito tra −8 e −6 LUFS short-term, con il true peak a −0,3 o −0,2 dBTP. Le piattaforme di streaming abbassano da sole lo stesso master, quindi di solito ne basta uno per tutti e due."),
              ("Posso mandarti il mix invece delle tracce?", "Sì. Se il mix funziona, lo masterizzo. Se percussioni o basse hanno ancora bisogno di lavoro te lo dico prima di iniziare: con lo stem mastering posso trattare cassa, basso, percussioni, musica e voci una per una, a $100."),
              ("Prepari anche versioni extended e radio edit?", "Il taglio lo fai tu, la finitura io. Extended, radio edit, strumentale: dimmelo quando mi scrivi, così le metto nel preventivo e suonano tutte allo stesso livello.")]),
    "house": dict(
        path="/it/mix-mastering-house-tech-house", name="House e tech house", line="Cassa e basso che si muovono insieme.",
        title="Mix e mastering house e tech house | Angelo Pillon",
        description="Mix e mastering house e tech house: cassa e basso che si muovono insieme, groove asciutto e vivo, drop che si aprono. Tre brani prima e dopo. Da $60.",
        h1="Mix e mastering per house e tech house",
        lead="Cassa e basso che si muovono insieme, un groove che resta asciutto e vivo, un drop che apre la pista. Mandami le tracce o il mix: il brano torna pronto per stare accanto agli altri del tuo set.",
        listen_h="House e Tech House, prima e dopo.",
        listen_p="Tre brani come sono arrivati e come sono usciti dallo studio. Passa da uno all’altro mentre suonano: stesso punto, ognuno al suo volume.",
        sections=[
            ("Il groove sta tra cassa e basso", [
                "Nella tech house il basso è metà del brano. Lo faccio scendere di 3-5 dB quando arriva la cassa, con un rilascio che segue i BPM: nessuno sente la compressione, si sente solo una cassa che passa. Se si scontrano solo in fondo, abbasso quella banda e lascio intatte le armoniche del basso.",
                "Prima di qualsiasi EQ controllo la fase tra i due. Pochi millisecondi decidono un peso che nessun filtro restituisce. Sotto i 120 Hz resta tutto in mono, così il brano regge anche sugli impianti che sommano i due canali."]),
            ("Hi-hat, clap e voci tagliate", [
                "A volume da club hi-hat e clap stancano in fretta. Li lavoro con un EQ dinamico tra 6 e 10 kHz, che si muove solo sui colpi più taglienti. Le voci corte e i tagli stanno davanti e asciutti, con un delay a tempo invece di un riverbero lungo: il ritmo resta pulito."]),
            ("Un drop che si sente più grande", [
                "Un drop suona debole quando quello che viene prima è già forte e largo. Lavoro sul contrasto, con le automazioni: meno basse e meno ampiezza nella salita, poi tutto insieme sul primo colpo. Il tuo arrangiamento non si tocca.",
                "Alla fine il bus passa nella catena analogica: SSL Fusion per coesione e profondità, API 2500 per il punch."]),
        ],
        includes=["Mix completo dalle tue tracce, con il master compreso", "Cassa e basso allineati in fase e nel tempo", "Automazioni su salite e drop, senza toccare l’arrangiamento",
                  "Una prima versione con le note su cosa ho cambiato e perché", "Master in WAV per Beatport, club e streaming"],
        need=["Tracce in WAV: cassa, basso, batteria, percussioni, synth, voci, effetti", "BPM e tonalità del brano", "Nessun limiter sul bus master", "Un brano del tuo set, come riferimento"],
        faqs=[("Quanto costa il mastering di un brano house?", "$60 per un brano, $180 per un EP di quattro. Se vuoi anche il mix si parte da $125 fino a 10 stem, con il master compreso."),
              ("Il mio brano reggerà accanto agli altri nel set?", "È il motivo per cui ti chiedo un riferimento. Lo ascolto allo stesso volume del tuo e porto basse, attacco e livello in quella zona, senza copiarlo. I master da club stanno di solito tra −8 e −6 LUFS nei drop."),
              ("Quanti stem servono per un brano tech house?", "Quelli che hai. Cassa, basso, batteria, percussioni, synth, voci ed effetti su file separati sono un buon inizio: fino a 10 stem il mix costa $125, fino a 30 sono $185."),
              ("Lavori con le etichette?", "Sì, anche su più uscite: lo stesso suono da un brano all’altro e tempi chiari prima di iniziare. Per EP e cataloghi preparo un’offerta su misura.")]),
    "techno": dict(
        path="/it/mix-mastering-techno-edm", name="Techno ed EDM", line="La cassa davanti, il rumble sotto controllo.",
        title="Mix e mastering techno, melodic techno, EDM | Angelo Pillon",
        description="Mix e mastering techno, melodic techno ed EDM: una cassa che arriva, un rumble sotto controllo, alti che non feriscono. Mastering analogico da $60 in 48 ore.",
        h1="Mix e mastering per techno, melodic techno ed EDM",
        lead="Una cassa che si sente nel petto, un rumble che riempie senza coprirla, alti che brillano senza ferire. Mandami le tracce o il mix: il brano torna pronto per il club, Beatport e lo streaming.",
        listen_h="EDM ed Electronic, prima e dopo.",
        listen_p="Tre brani come sono arrivati e come sono usciti dallo studio. Passa da uno all’altro mentre suonano: stesso punto, ognuno al suo volume.",
        sections=[
            ("La cassa e il rumble", [
                "Nella techno il rapporto tra cassa e rumble è tutto. Se il rumble si muove poco la cassa si impasta, se si muove troppo il brano pompa. Regolo il rilascio sui BPM, lascio passare il colpo e tengo in mono e pulito tutto quello che sta sotto i 100-120 Hz.",
                "Su un mix stereo già chiuso posso ancora correggere qualcosa tra 40 e 80 Hz con un EQ dinamico. Se il rapporto è proprio sbagliato te lo dico, e ti chiedo gli stem."]),
            ("Melodic techno: il lead, gli arpeggi, i break lunghi", [
                "Qui la melodia porta il brano, ma tutto si regge sulle basse: in ogni momento il sub è della cassa o del basso, mai di tutti e due, e sono accordati alla tonalità. Sopra, il lead sta al centro e davanti, mentre arpeggi e pad si aprono ai lati senza sparire in mono.",
                "Nei break lunghi lascio aria e profondità. Così, quando rientra la cassa, il brano sale perché c’è contrasto, non perché il limiter spinge."]),
            ("EDM: il drop, il pompaggio, lo spazio", [
                "Il sidechain fa due lavori. Uno si deve sentire: pad e lead che scendono e risalgono a tempo. L’altro no: 3-5 dB tolti al basso quando suona la cassa, e le code di riverbero che si spostano quando arriva il lead. Li tengo separati, così il drop è pieno e ogni parte si capisce."]),
            ("Sette minuti allo stesso livello", [
                "Un brano da club deve reggere dall’intro all’outro, perché il DJ lo mixa in due punti diversi. Compressione lenta sul bus, nastro per la densità delle basse, un clipper sui picchi più brevi e un limiter che lavora poco. I master da club stanno di solito tra −8 e −6 LUFS, con il true peak a −0,3 o −0,2 dBTP.",
                "La techno l’ho anche prodotta: so cosa succede nel progetto prima del bounce."]),
        ],
        includes=["Mix completo dalle tue tracce, con il master compreso", "Cassa, rumble e sub controllati in mono", "Livello ed energia costanti dall’intro all’outro",
                  "Una prima versione con le note su cosa ho cambiato e perché", "Master in WAV per Beatport, club e streaming"],
        need=["Tracce in WAV, oppure il premaster con i picchi intorno a −6 dBFS", "Nessun limiter o clipper sul bus master", "BPM, tonalità e dove suonerà: peak time o warm up", "Una o due reference dell’etichetta a cui punti"],
        faqs=[("Quanto costa il mastering di un brano techno?", "$60 per un brano in catena analogica, $180 per un EP di quattro brani allineati tra loro. Mix e master insieme partono da $125."),
              ("A quanti LUFS deve stare un master techno?", "Per il club di solito tra −8 e −6 LUFS integrati. Il numero esatto dipende dal sottogenere, dall’etichetta e da quanto regge il brano prima che la cassa perda il colpo. Decido con le orecchie e controllo con i misuratori."),
              ("Serve un master diverso per Beatport e per Spotify?", "Di solito no: lo stesso master funziona ovunque e lo streaming lo abbassa da solo. Se l’uscita è pensata soprattutto per lo streaming posso preparare una versione più aperta, basta dirmelo all’inizio."),
              ("Come preparo il premaster?", "WAV alla frequenza del progetto, picchi intorno a −6 dBFS, nessun limiter sul bus. Se ti piace quello che fa il limiter, manda tutte e due le versioni. Aggiungi una o due reference e dimmi se il brano è da peak time o da warm up.")]),
    "pop": dict(
        path="/it/mix-mastering-pop-rnb", name="Pop e R&B", line="La voce davanti, vicina, intonata.",
        title="Mix e mastering pop e R&B, voce compresa | Angelo Pillon",
        description="Mix e mastering pop e R&B con l’intonazione compresa: la voce davanti, vicina, mai in lotta con la base. Cinque brani prima e dopo da ascoltare. Da $125.",
        h1="Mix e mastering per pop e R&B",
        lead="Nel pop tutto gira attorno alla voce: deve stare davanti, vicina, e non litigare mai con la base. Mandami le tracce: intono, mixo e masterizzo, e la canzone torna pronta per Spotify, radio e video.",
        listen_h="Cinque canzoni pop, prima e dopo.",
        listen_p="Pop, alt pop, gospel pop, latin pop e acustico, come sono arrivate e come sono uscite dallo studio. Passa da una versione all’altra mentre suonano: stesso punto, ognuna al suo volume.",
        sections=[
            ("La voce, prima a mano e poi con le macchine", [
                "Prima di comprimere muovo il volume frase per frase, a volte sillaba per sillaba. Così i compressori lavorano poco: uno morbido toglie 2-3 dB, uno più veloce ne prende altri 2-3 sui picchi. Tu senti solo una voce che resta lì.",
                "L’intonazione fa parte del mix, e anche il timing quando serve: nell’R&B una frase appoggiata 15 millisecondi dietro il beat cambia tutto."]),
            ("Presenza, aria, cori", [
                "La presenza sta tra 3 e 6 kHz: se è troppa la voce graffia, se è poca sparisce in macchina. L’aria sta sopra i 10-12 kHz, e la aggiungo solo quando le esse sono sotto controllo. Doppie, armonie e cori vanno ai lati e dietro, così il ritornello si apre senza alzare il volume."]),
            ("Strumenti veri e suoni programmati", [
                "Pianoforte, chitarre, archi, beat elettronici: dopo la voce ogni canzone ha il suo protagonista, e gli altri gli fanno posto. Ho studiato pianoforte al conservatorio e suono la chitarra: quando mixo uno strumento vero so come suona in una stanza."]),
        ],
        includes=["Mix completo dalle tue tracce, con il master compreso", "Intonazione, timing e de-essing delle voci", "Automazione del volume, frase per frase",
                  "Una prima versione con le note su cosa ho cambiato e perché", "Master in WAV per Spotify, Apple Music, radio e video"],
        need=["Un file WAV per ogni voce: principale, doppie, armonie, ad-lib", "Le voci senza effetti, più la versione con l’effetto se ci tieni", "BPM, tonalità e il testo, se lo hai", "Una o due canzoni che ti piacciono, come riferimento"],
        faqs=[("Quanto costa mixare e masterizzare una canzone?", "$125 fino a 10 stem, $185 fino a 30, $240 fino a 60 con revisioni illimitate. Il master e l’intonazione della voce sono compresi."),
              ("L’intonazione della voce è compresa?", "Sì. Lavoro nota per nota quando non si deve sentire, oppure come effetto se la canzone lo chiede. Mandami anche la voce senza effetti."),
              ("Come esporto le voci?", "Un file per ogni voce, in WAV, tutti dallo stesso punto, senza compressione né riverbero. Se c’è un effetto che ami, manda una versione con e una senza."),
              ("Puoi mixare una voce sopra una base stereo?", "Sì. Con gli stem della base il risultato è migliore, ma anche da un WAV stereo posso aprire uno spazio per la voce. Se hai solo un MP3, chiedi il WAV a chi ti ha dato la base.")]),
    "rap": dict(
        path="/it/mix-mastering-rap-trap", name="Rap e trap", line="Parole chiare sopra l’808.",
        title="Mix e mastering rap e trap online | Angelo Pillon",
        description="Mix e mastering rap e trap: parole che si capiscono dal telefono, un 808 che non le copre, Auto-Tune nella tonalità giusta. Da $125, intonazione compresa.",
        h1="Mix e mastering per rap e trap",
        lead="Parole che si capiscono anche dal telefono, un 808 che spinge senza coprirle, Auto-Tune nella tonalità giusta. Mandami voce e beat: il brano torna pronto per uscire.",
        listen_h="Melodic Rap, prima e dopo.",
        listen_p="Un brano come è arrivato e come è uscito dallo studio. Passa da una versione all’altra mentre suona: stesso punto, ognuna al suo volume.",
        sections=[
            ("Auto-Tune: effetto o correzione", [
                "È la prima cosa che ti chiedo, perché cambia tutto il resto. Come effetto decide la tonalità: con la scala sbagliata il plugin porta le note dove nel beat non esistono. Come correzione lavoro più piano, nota per nota quando serve.",
                "Se hai registrato con l’effetto in cuffia va benissimo. Mandami anche la voce pulita: se un punto salta, lo sistemo solo lì."]),
            ("La voce sopra l’808", [
                "La voce rap deve stare sempre allo stesso livello, sopra il beat. La comprimo in due passaggi, più deciso che nel pop, e aggiungo un po’ di armoniche perché regga sul telefono, dove le basse spariscono. Un 808 distorto riempie proprio la zona in cui la voce ha corpo: un EQ dinamico fa fare al beat un passo indietro solo mentre canti."]),
            ("Doppie, ad-lib, delay", [
                "Le doppie stanno 6-10 dB sotto la voce principale, strette nel tempo. Gli ad-lib sono un altro personaggio: filtrati, ai lati, con i loro effetti. Al posto di un riverbero lungo uso delay a tempo, perché nel rap ogni sillaba è ritmo.",
                "Vengo da lì: prima della techno ho prodotto hip hop e rap."]),
        ],
        includes=["Mix completo dalle tue tracce, con il master compreso", "Intonazione, timing e de-essing delle voci", "Doppie e ad-lib messi al loro posto uno per uno",
                  "Una prima versione con le note su cosa ho cambiato e perché", "Master in WAV per streaming e video"],
        need=["Voci in WAV, un file per parte: principale, doppie, ad-lib", "La voce pulita, più quella con Auto-Tune se lo usi", "Il beat in trackout se la licenza li prevede, oppure il WAV senza tag", "BPM, tonalità e una o due reference"],
        faqs=[("Quanto costa mixare un brano rap?", "$125 fino a 10 stem, con intonazione, de-essing e master compresi. Con più tracce separate sono $185 fino a 30 e $240 fino a 60."),
              ("Ho solo il beat in stereo. Si può fare lo stesso?", "Sì, con un WAV senza tag. Posso fare spazio alla voce con EQ dinamico e mid/side. Se la licenza prevede i trackout usali: è lì che comincia un mix vero."),
              ("Ti mando la voce con o senza Auto-Tune?", "Tutte e due. Quella processata mi dice il suono che vuoi, con quella pulita correggo un salto sbagliato senza toccare il resto."),
              ("Mixi rap anche in altre lingue?", "Sì. Parlo italiano, inglese, tedesco e spagnolo e lavoro con artisti di 66 paesi. Mandami anche il testo: mi aiuta a controllare che ogni parola arrivi.")]),
}

# ------------------------------------------------------------------ English
PAGES["en"] = {
    "afro": dict(
        path="/afro-house-mixing-mastering", name="Afro house and melodic house", line="Living percussion, deep low end.",
        title="Afro House Mixing and Mastering Online | Angelo Pillon",
        description="Afro house and melodic house mixed and mastered online: percussion with its attack, tight mono low end, warm vocals. Hear two before and afters. From $60.",
        h1="Afro house and melodic house mixing and mastering",
        lead="Percussion that breathes, low end that pushes without blooming, vocals that sit on top without biting. Send me the stems or the mix and the track comes back ready for the set and for streaming.",
        listen_h="Afro House and Melodic House, before and after.",
        listen_p="Two tracks as they came in and as they left the studio. Switch while they play: same spot, each at its own level.",
        sections=[
            ("Percussion comes first", [
                "Congas, shakers, djembes and toms are made of attacks. When the limiter flattens them, the track gets louder and less alive. So I take the peaks down earlier, with a light clipper or with tape, and leave the limiter 1 or 2 dB of work instead of 4 or 5.",
                "In the mix I do the same with space: every percussion part has its own distance and its own place in the stereo field, so you still hear the groove when they all play together."]),
            ("Kick and bass as one movement", [
                "In afro house the kick is soft and the bass plays along with it. I check that they are in tune with the track, keep everything below 120-150 Hz in mono and listen to how they add up, so the drop doesn’t bloom on a club system.",
                "In melodic house the sub has one owner at a time. If the bass holds it, it steps back 4-6 dB when the kick hits and comes back smoothly before the next one. A touch of saturation adds the harmonics that let you follow the line on a phone."]),
            ("Voices, kalimba, flutes: warm, never harsh", [
                "Voices, choirs, kalimba, marimba and flutes live between 1 and 5 kHz, the area a limiter turns sharp. A dynamic EQ keeps them soft in the loud passages and leaves them whole everywhere else. If the track has a vocal, tuning it is part of the mix.",
                "Reverb and delay build the depth: rhythm in front, melodies behind. That is what makes an afro house track feel big, more than its level."]),
        ],
        includes=["Full mix from your stems, with the master included", "Vocal tuning, when there is a vocal", "Low end checked in mono, percussion with its attack intact",
                  "A first version with notes on what I changed and why", "WAV master for Beatport, clubs and streaming"],
        need=["Stems in WAV, all exported from the same start point", "BPM and key of the track", "No limiter on the master bus", "An afro house track you love, as a reference"],
        faqs=[("How much does it cost to mix and master an afro house track?", "Mix and master starts at $125 for up to 10 stems, then $185 up to 30 and $240 up to 60 stems in the full analog chain, with unlimited revisions. If your mix is ready, mastering is $60 a track and $180 for an EP of four."),
              ("How loud should an afro house master be?", "For the club the drops usually sit between −8 and −6 LUFS short-term, with true peak at −0.3 or −0.2 dBTP. Streaming platforms turn the same master down by themselves, so one master is usually enough for both."),
              ("Can I send you the mix instead of the stems?", "Yes. If the mix works, I master it. If the percussion or the low end still needs work I tell you before I start: with stem mastering I can treat kick, bass, percussion, music and vocals one by one, for $100."),
              ("Do you also prepare extended versions and radio edits?", "You cut the versions, I finish them. Extended, radio edit, instrumental: tell me when you write, so I can include them in the quote and they all play at the same level.")]),
    "house": dict(
        path="/house-tech-house-mixing-mastering", name="House and tech house", line="Kick and bass that move together.",
        title="House & Tech House Mixing and Mastering | Angelo Pillon",
        description="House and tech house mixed and mastered online: kick and bass that move together, a dry, lively groove, drops that open up. Three before and afters. From $60.",
        h1="House and tech house mixing and mastering",
        lead="Kick and bass that move together, a groove that stays dry and alive, a drop that opens the floor. Send me the stems or the mix and the track comes back ready to sit next to the others in your set.",
        listen_h="House and Tech House, before and after.",
        listen_p="Three tracks as they came in and as they left the studio. Switch while they play: same spot, each at its own level.",
        sections=[
            ("The groove lives between kick and bass", [
                "In tech house the bass is half of the track. I let it step back 3-5 dB when the kick hits, with a release that follows the BPM: nobody hears the compression, you only hear a kick that gets through. When they clash only at the bottom, I duck that band alone and leave the harmonics of the bass untouched.",
                "Before any EQ I check the phase between the two. A few milliseconds decide how much weight you get, and no filter gives it back. Below 120 Hz everything stays in mono, so the track holds up on systems that sum the two channels."]),
            ("Hats, claps and chopped vocals", [
                "At club level, hats and claps get tiring fast. I work on them with a dynamic EQ between 6 and 10 kHz that only moves on the sharpest hits. Short vocals and chops sit up front and dry, with a delay in time instead of a long reverb: the rhythm stays clean."]),
            ("A drop that feels bigger", [
                "A drop sounds weak when what comes before it is already loud and wide. I work on the contrast with automation: less low end and less width in the build, then everything together on the first kick. Your arrangement stays as it is.",
                "At the end the bus goes through the analog chain: SSL Fusion for cohesion and depth, API 2500 for punch."]),
        ],
        includes=["Full mix from your stems, with the master included", "Kick and bass aligned in phase and in time", "Automation on builds and drops, without touching the arrangement",
                  "A first version with notes on what I changed and why", "WAV master for Beatport, clubs and streaming"],
        need=["Stems in WAV: kick, bass, drums, percussion, synths, vocals, effects", "BPM and key of the track", "No limiter on the master bus", "A track from your set, as a reference"],
        faqs=[("How much does it cost to master a house track?", "$60 for one track, $180 for an EP of four. If you want the mix as well, it starts at $125 for up to 10 stems, with the master included."),
              ("Will my track hold up next to the others in a set?", "That is why I ask for a reference. I listen to it at the same level as yours and bring low end, attack and loudness into that area without copying it. Club masters usually sit between −8 and −6 LUFS in the drops."),
              ("How many stems do I need for a tech house track?", "The ones you have. Kick, bass, drums, percussion, synths, vocals and effects on separate files are a good start: up to 10 stems the mix is $125, up to 30 it is $185."),
              ("Do you work with labels?", "Yes, over several releases too: the same sound from one track to the next, and clear timing before we start. For EPs and catalogues I prepare a custom quote.")]),
    "techno": dict(
        path="/techno-edm-mixing-mastering", name="Techno and EDM", line="The kick in front, the rumble under control.",
        title="Melodic Techno & Techno Mixing and Mastering | Angelo Pillon",
        description="Techno, melodic techno and EDM mixed and mastered online: a kick that lands, a rumble under control, highs that never hurt. Analog mastering from $60, 48 hours.",
        h1="Techno, melodic techno and EDM mixing and mastering",
        lead="A kick you feel in your chest, a rumble that fills without covering it, highs that shine without hurting. Send me the stems or the mix and the track comes back ready for the club, Beatport and streaming.",
        listen_h="EDM and Electronic, before and after.",
        listen_p="Three tracks as they came in and as they left the studio. Switch while they play: same spot, each at its own level.",
        sections=[
            ("The kick and the rumble", [
                "In techno the balance between kick and rumble is everything. If the rumble moves too little the kick gets muddy, if it moves too much the track pumps. I set the release to the BPM, let the hit through and keep everything below 100-120 Hz mono and clean.",
                "On a finished stereo mix I can still correct something between 40 and 80 Hz with a dynamic EQ. When the balance is really off I tell you, and ask for the stems."]),
            ("Melodic techno: the lead, the arps, the long breaks", [
                "Here the melody carries the track, but everything rests on the low end: at any moment the sub belongs to the kick or to the bass, never to both, and they are tuned to the key. On top, the lead sits in the centre and in front, while arps and pads open up to the sides without disappearing in mono.",
                "In the long breaks I leave air and depth. So when the kick comes back the track lifts because of the contrast, not because the limiter is pushing."]),
            ("EDM: the drop, the pump, the space", [
                "Sidechain does two jobs. One you should hear: pads and leads that duck and come back in time. The other you shouldn’t: 3-5 dB taken off the bass when the kick plays, and reverb tails that move aside when the lead comes in. I keep the two apart, so the drop is full and you still understand every part."]),
            ("Seven minutes at the same level", [
                "A club track has to hold from the intro to the outro, because the DJ mixes it in two different places. Slow compression on the bus, tape for density in the low end, a clipper on the shortest peaks and a limiter that does little. Club masters usually sit between −8 and −6 LUFS, with true peak at −0.3 or −0.2 dBTP.",
                "I have produced techno as well, so I know what happens in the project before the bounce."]),
        ],
        includes=["Full mix from your stems, with the master included", "Kick, rumble and sub checked in mono", "Level and energy held from intro to outro",
                  "A first version with notes on what I changed and why", "WAV master for Beatport, clubs and streaming"],
        need=["Stems in WAV, or the premaster with peaks around −6 dBFS", "No limiter or clipper on the master bus", "BPM, key and where it will be played: peak time or warm up", "One or two references from the label you are aiming for"],
        faqs=[("How much does techno mastering cost?", "$60 for one track in the analog chain, $180 for an EP of four tracks matched to each other. Mix and master together starts at $125."),
              ("How many LUFS should a techno master be?", "For the club usually between −8 and −6 LUFS integrated. The exact number depends on the subgenre, the label and how much the track can take before the kick loses its hit. I decide by ear and check with the meters."),
              ("Do I need a different master for Beatport and Spotify?", "Usually not: the same master works everywhere and streaming turns it down by itself. If the release is mainly for streaming I can prepare a more open version, just tell me at the start."),
              ("How should I prepare the premaster?", "WAV at the sample rate of the project, peaks around −6 dBFS, no limiter on the bus. If you like what the limiter does, send both versions. Add one or two references and tell me whether the track is for peak time or warm up.")]),
    "pop": dict(
        path="/pop-rnb-mixing-mastering", name="Pop and R&B", line="The voice in front, close, in tune.",
        title="Pop and R&B Mixing and Mastering Online | Angelo Pillon",
        description="Pop and R&B mixed and mastered online, vocal tuning included: the voice in front, close, never fighting the track. Five before and afters. From $125.",
        h1="Pop and R&B mixing and mastering",
        lead="In pop everything turns around the voice: it has to be in front, close, and never fight the track. Send me the stems: I tune, mix and master, and the song comes back ready for Spotify, radio and video.",
        listen_h="Five pop songs, before and after.",
        listen_p="Pop, alt pop, gospel pop, latin pop and acoustic, as they came in and as they left the studio. Switch while they play: same spot, each version at its own level.",
        sections=[
            ("The voice, first by hand, then through the machines", [
                "Before any compression I move the level phrase by phrase, sometimes syllable by syllable. That way the compressors do little: a soft one takes 2-3 dB, a faster one catches another 2-3 on the peaks. All you hear is a voice that stays there.",
                "Tuning is part of the mix, and so is timing when it is needed: in R&B a phrase that leans 15 milliseconds behind the beat changes everything."]),
            ("Presence, air, backing vocals", [
                "Presence lives between 3 and 6 kHz: too much and the voice scratches, too little and it disappears in the car. Air lives above 10-12 kHz, and I add it only once the esses are under control. Doubles, harmonies and backing vocals go to the sides and behind, so the chorus opens up without getting louder."]),
            ("Real instruments and programmed sounds", [
                "Piano, guitars, strings, electronic beats: after the voice every song has its own leading part, and the others make room for it. I studied piano at the conservatory and play guitar, so when I mix a real instrument I know how it sounds in a room."]),
        ],
        includes=["Full mix from your stems, with the master included", "Tuning, timing and de-essing of the vocals", "Level automation, phrase by phrase",
                  "A first version with notes on what I changed and why", "WAV master for Spotify, Apple Music, radio and video"],
        need=["One WAV file for each voice: lead, doubles, harmonies, ad-libs", "The vocals without effects, plus the version with the effect if you love it", "BPM, key and the lyrics if you have them", "One or two songs you like, as a reference"],
        faqs=[("How much does it cost to mix and master a song?", "$125 for up to 10 stems, $185 up to 30, $240 up to 60 with unlimited revisions. The master and the vocal tuning are included."),
              ("Is vocal tuning included?", "Yes. I work note by note when it has to be invisible, or as an effect when the song asks for it. Send me the vocal without effects too."),
              ("How should I export the vocals?", "One file for each voice, in WAV, all from the same start point, without compression or reverb. If there is an effect you love, send one version with it and one without."),
              ("Can you mix a vocal over a stereo beat?", "Yes. With the stems of the beat the result is better, but even from a stereo WAV I can open a space for the voice. If all you have is an MP3, ask for the WAV where you got the beat.")]),
    "rap": dict(
        path="/rap-hip-hop-mixing-mastering", name="Rap and hip hop", line="Clear words on top of the 808.",
        title="Rap & Hip Hop Mixing and Mastering Online | Angelo Pillon",
        description="Rap, trap and hip hop mixed and mastered online: words you understand on a phone, an 808 that doesn’t cover them, Auto-Tune in key. From $125, tuning included.",
        h1="Rap, trap and hip hop mixing and mastering",
        lead="Words you understand even on a phone, an 808 that pushes without covering them, Auto-Tune in the right key. Send me vocals and beat and the track comes back ready to release.",
        listen_h="Melodic Rap, before and after.",
        listen_p="One track as it came in and as it left the studio. Switch while it plays: same spot, each version at its own level.",
        sections=[
            ("Auto-Tune: effect or correction", [
                "It is the first thing I ask, because it changes everything else. As an effect, the key decides: with the wrong scale the plugin pulls the notes to places that don’t exist in the beat. As a correction I work slower, note by note when it is needed.",
                "If you recorded with the effect in your headphones, that’s fine. Send me the clean vocal as well: if one spot jumps, I fix it right there."]),
            ("The voice on top of the 808", [
                "A rap vocal has to stay at the same level all the time, on top of the beat. I compress it in two stages, firmer than in pop, and add some harmonics so it holds up on a phone, where the low end disappears. A distorted 808 fills exactly the area where the voice has its body: a dynamic EQ makes the beat step back only while you are rapping."]),
            ("Doubles, ad-libs, delays", [
                "Doubles sit 6-10 dB below the lead, tight in time. Ad-libs are another character: filtered, to the sides, with effects of their own. Instead of a long reverb I use delays in time, because in rap every syllable is rhythm.",
                "I come from there: before techno I produced hip hop and rap."]),
        ],
        includes=["Full mix from your stems, with the master included", "Tuning, timing and de-essing of the vocals", "Doubles and ad-libs placed and treated one by one",
                  "A first version with notes on what I changed and why", "WAV master for streaming and video"],
        need=["Vocals in WAV, one file per part: lead, doubles, ad-libs", "The clean vocal, plus the one with Auto-Tune if you use it", "The beat as trackouts if your licence includes them, or the untagged WAV", "BPM, key and one or two references"],
        faqs=[("How much does it cost to mix a rap song?", "$125 for up to 10 stems, with tuning, de-essing and the master included. With more separate tracks it is $185 up to 30 and $240 up to 60."),
              ("I only have the beat as a stereo file. Can you still mix it?", "Yes, with an untagged WAV. I can make room for the voice with dynamic EQ and mid/side processing. If your licence includes the trackouts, use them: that is where a real mix starts."),
              ("Should I send the vocal with or without Auto-Tune?", "Both. The processed one tells me the sound you want, the clean one lets me fix a wrong jump without touching the rest."),
              ("Do you mix rap in other languages?", "Yes. I speak English, Italian, German and Spanish and work with artists from 66 countries. Send me the lyrics too: they help me check that every word comes through.")]),
}

# ------------------------------------------------------------------ Deutsch
PAGES["de"] = {
    "afro": dict(
        path="/de/afro-house-mixing-mastering", name="Afro House und Melodic House", line="Lebendige Percussion, tiefer Bass.",
        title="Afro House Mixing und Mastering online | Angelo Pillon",
        description="Afro House und Melodic House online gemischt und gemastert: lebendige Percussion, kompakter Mono-Bass, warme Stimmen. Zwei Tracks vorher und nachher. Ab $60.",
        h1="Mixing und Mastering für Afro House und Melodic House",
        lead="Percussion, die atmet, Bass, der schiebt, ohne zu dröhnen, Stimmen, die oben sitzen, ohne zu stechen. Schick mir die Spuren oder den Mix, und der Track kommt fertig für dein Set und fürs Streaming zurück.",
        listen_h="Afro House und Melodic House, vorher und nachher.",
        listen_p="Zwei Tracks, wie sie ankamen und wie sie das Studio verlassen haben. Wechsle, während sie laufen: dieselbe Stelle, jede Version in ihrer eigenen Lautstärke.",
        sections=[
            ("Die Percussion kommt zuerst", [
                "Congas, Shaker, Djembes und Toms leben von ihrem Anschlag. Wenn der Limiter sie plattdrückt, wird der Track lauter und verliert Leben. Deshalb nehme ich die Spitzen vorher weg, mit einem leichten Clipper oder mit Band, und lasse dem Limiter 1 oder 2 dB Arbeit statt 4 oder 5.",
                "Im Mix mache ich dasselbe mit dem Raum: Jede Percussion bekommt ihre eigene Entfernung und ihren Platz im Stereobild. So hörst du den Groove auch dann, wenn alles gleichzeitig spielt."]),
            ("Kick und Bass als eine Bewegung", [
                "Im Afro House ist die Kick weich und der Bass spielt mit ihr zusammen. Ich prüfe, ob beide zur Tonart des Tracks passen, halte alles unter 120-150 Hz in Mono und höre, wie sie sich addieren, damit der Drop auf einer Clubanlage nicht dröhnt.",
                "Im Melodic House gehört der Subbass immer nur einem. Hat ihn der Bass, geht er beim Schlag der Kick um 4-6 dB zurück und kommt weich wieder, bevor der nächste kommt. Etwas Sättigung liefert die Obertöne, mit denen man der Linie auch am Handy folgen kann."]),
            ("Stimmen, Kalimba, Flöten: warm, nie scharf", [
                "Stimmen, Chöre, Kalimba, Marimba und Flöten leben zwischen 1 und 5 kHz, genau dort, wo ein Limiter scharf klingt. Ein dynamischer EQ hält sie in den lauten Passagen weich und lässt sie sonst, wie sie sind. Hat der Track Gesang, gehört das Vocal-Tuning zum Mix.",
                "Hall und Delay bauen die Tiefe: vorne der Rhythmus, dahinter die Melodien. Das lässt einen Afro-House-Track groß wirken, mehr als seine Lautheit."]),
        ],
        includes=["Kompletter Mix aus deinen Spuren, Master inklusive", "Vocal-Tuning, wenn es Gesang gibt", "Bass in Mono geprüft, Percussion mit vollem Anschlag",
                  "Eine erste Version mit Notizen, was ich geändert habe und warum", "WAV-Master für Beatport, Club und Streaming"],
        need=["Spuren in WAV, alle vom selben Startpunkt exportiert", "BPM und Tonart des Tracks", "Kein Limiter auf dem Masterbus", "Ein Afro-House-Track, den du liebst, als Referenz"],
        faqs=[("Was kosten Mixing und Mastering für einen Afro-House-Track?", "Mix und Master beginnen bei $125 für bis zu 10 Stems, bis 30 Stems sind es $185, bis 60 Stems in der kompletten Analogkette mit unbegrenzten Revisionen $240. Ist dein Mix schon fertig, kostet das Mastering $60 pro Track und $180 für eine EP mit vier Tracks."),
              ("Wie laut sollte ein Afro-House-Master sein?", "Für den Club liegen die Drops meist zwischen −8 und −6 LUFS Short-term, mit True Peak bei −0,3 oder −0,2 dBTP. Die Streaming-Plattformen drehen dasselbe Master von selbst leiser, deshalb reicht meist eines für beides."),
              ("Kann ich dir den Mix statt der Spuren schicken?", "Ja. Wenn der Mix funktioniert, mastere ich ihn. Brauchen Percussion oder Bass noch Arbeit, sage ich es dir vorher: Beim Stem-Mastering kann ich Kick, Bass, Percussion, Musik und Stimmen einzeln bearbeiten, für $100."),
              ("Machst du auch Extended-Versionen und Radio Edits?", "Den Schnitt machst du, den Feinschliff ich. Extended, Radio Edit, Instrumental: Sag es mir gleich beim Schreiben, dann nehme ich sie ins Angebot auf und alle laufen auf demselben Pegel.")]),
    "house": dict(
        path="/de/house-tech-house-mixing-mastering", name="House und Tech House", line="Kick und Bass in einer Bewegung.",
        title="House & Tech House: Mixing und Mastering | Angelo Pillon",
        description="House und Tech House online gemischt und gemastert: Kick und Bass aus einem Guss, trockener Groove, Drops, die aufgehen. Drei Tracks vorher und nachher. Ab $60.",
        h1="Mixing und Mastering für House und Tech House",
        lead="Kick und Bass, die sich zusammen bewegen, ein Groove, der trocken und lebendig bleibt, ein Drop, der den Floor öffnet. Schick mir die Spuren oder den Mix, und der Track kommt so zurück, dass er neben den anderen in deinem Set besteht.",
        listen_h="House und Tech House, vorher und nachher.",
        listen_p="Drei Tracks, wie sie ankamen und wie sie das Studio verlassen haben. Wechsle, während sie laufen: dieselbe Stelle, jede Version in ihrer eigenen Lautstärke.",
        sections=[
            ("Der Groove lebt zwischen Kick und Bass", [
                "Im Tech House ist der Bass der halbe Track. Ich lasse ihn um 3-5 dB zurückgehen, wenn die Kick kommt, mit einem Release, das den BPM folgt: Niemand hört die Kompression, man hört nur eine Kick, die durchkommt. Wird es nur ganz unten eng, senke ich allein dieses Band ab und lasse die Obertöne des Basses in Ruhe.",
                "Vor jedem EQ prüfe ich die Phase zwischen beiden. Ein paar Millisekunden entscheiden über Gewicht, das kein Filter zurückbringt. Unter 120 Hz bleibt alles in Mono, damit der Track auch auf Anlagen hält, die beide Kanäle summieren."]),
            ("Hi-Hats, Claps und geschnittene Vocals", [
                "In Clublautstärke ermüden Hi-Hats und Claps schnell. Ich bearbeite sie mit einem dynamischen EQ zwischen 6 und 10 kHz, der nur bei den schärfsten Schlägen eingreift. Kurze Vocals und Chops stehen vorne und trocken, mit einem Delay im Takt statt einem langen Hall: Der Rhythmus bleibt sauber."]),
            ("Ein Drop, der größer wirkt", [
                "Ein Drop klingt schwach, wenn der Teil davor schon laut und breit ist. Ich arbeite am Kontrast, mit Automation: weniger Bass und weniger Breite im Build-up, dann alles zusammen auf dem ersten Schlag. Dein Arrangement bleibt, wie es ist.",
                "Am Ende läuft der Bus durch die analoge Kette: SSL Fusion für Zusammenhalt und Tiefe, API 2500 für Punch."]),
        ],
        includes=["Kompletter Mix aus deinen Spuren, Master inklusive", "Kick und Bass in Phase und Timing aufeinander abgestimmt", "Automation in Build-ups und Drops, ohne dein Arrangement anzufassen",
                  "Eine erste Version mit Notizen, was ich geändert habe und warum", "WAV-Master für Beatport, Club und Streaming"],
        need=["Spuren in WAV: Kick, Bass, Drums, Percussion, Synths, Vocals, Effekte", "BPM und Tonart des Tracks", "Kein Limiter auf dem Masterbus", "Ein Track aus deinem Set als Referenz"],
        faqs=[("Was kostet das Mastering eines House-Tracks?", "$60 für einen Track, $180 für eine EP mit vier Tracks. Mit Mix geht es bei $125 für bis zu 10 Stems los, das Master ist dabei."),
              ("Besteht mein Track neben den anderen im Set?", "Genau deshalb frage ich nach einer Referenz. Ich höre sie in derselben Lautstärke wie deinen Track und bringe Bass, Attack und Lautheit in diesen Bereich, ohne sie zu kopieren. Club-Master liegen in den Drops meist zwischen −8 und −6 LUFS."),
              ("Wie viele Stems brauche ich für einen Tech-House-Track?", "Die, die du hast. Kick, Bass, Drums, Percussion, Synths, Vocals und Effekte auf getrennten Dateien sind ein guter Anfang: Bis 10 Stems kostet der Mix $125, bis 30 sind es $185."),
              ("Arbeitest du mit Labels?", "Ja, auch über mehrere Releases: derselbe Sound von Track zu Track und klare Termine, bevor wir anfangen. Für EPs und Kataloge mache ich dir ein individuelles Angebot.")]),
    "techno": dict(
        path="/de/techno-edm-mixing-mastering", name="Techno und EDM", line="Die Kick vorne, der Rumble unter Kontrolle.",
        title="Techno Mastering und Mixing, Melodic Techno | Angelo Pillon",
        description="Techno, Melodic Techno und EDM online mischen und mastern lassen: eine Kick, die trifft, ein Rumble unter Kontrolle. Analoges Mastering ab $60 in 48 Stunden.",
        h1="Mixing und Mastering für Techno, Melodic Techno und EDM",
        lead="Eine Kick, die du in der Brust spürst, ein Rumble, der füllt, ohne sie zuzudecken, Höhen, die glänzen, ohne wehzutun. Schick mir die Spuren oder den Mix, und der Track kommt fertig für Club, Beatport und Streaming zurück.",
        listen_h="EDM und Electronic, vorher und nachher.",
        listen_p="Drei Tracks, wie sie ankamen und wie sie das Studio verlassen haben. Wechsle, während sie laufen: dieselbe Stelle, jede Version in ihrer eigenen Lautstärke.",
        sections=[
            ("Kick und Rumble", [
                "Im Techno ist das Verhältnis von Kick und Rumble alles. Bewegt sich der Rumble zu wenig, verschwimmt die Kick, bewegt er sich zu viel, pumpt der Track. Ich stelle das Release auf die BPM ein, lasse den Schlag durch und halte alles unter 100-120 Hz in Mono und sauber.",
                "An einem fertigen Stereomix kann ich zwischen 40 und 80 Hz mit einem dynamischen EQ noch etwas korrigieren. Wenn das Verhältnis wirklich nicht stimmt, sage ich es dir und bitte um die Stems."]),
            ("Melodic Techno: Lead, Arps, lange Breaks", [
                "Hier trägt die Melodie den Track, aber alles steht auf dem Bass: In jedem Moment gehört der Sub der Kick oder dem Bass, nie beiden, und beide sind auf die Tonart gestimmt. Darüber sitzt das Lead vorne in der Mitte, Arps und Pads öffnen sich zu den Seiten, ohne in Mono zu verschwinden.",
                "In den langen Breaks lasse ich Luft und Tiefe. Wenn die Kick zurückkommt, hebt der Track ab, weil der Kontrast da ist, und nicht, weil der Limiter drückt."]),
            ("EDM: Drop, Pumpen, Raum", [
                "Sidechain macht zwei Jobs. Den einen soll man hören: Pads und Leads, die abtauchen und im Takt zurückkommen. Den anderen nicht: 3-5 dB weniger Bass, wenn die Kick spielt, und Hallfahnen, die Platz machen, wenn das Lead kommt. Ich halte beides getrennt, so ist der Drop voll und man versteht trotzdem jeden Part."]),
            ("Sieben Minuten auf einem Level", [
                "Ein Clubtrack muss vom Intro bis zum Outro halten, denn der DJ mischt ihn an zwei verschiedenen Stellen. Langsame Kompression auf dem Bus, Band für Dichte im Bass, ein Clipper auf den kürzesten Spitzen und ein Limiter, der wenig tut. Club-Master liegen meist zwischen −8 und −6 LUFS, mit True Peak bei −0,3 oder −0,2 dBTP.",
                "Techno habe ich auch selbst produziert, ich weiß also, was im Projekt vor dem Bounce passiert."]),
        ],
        includes=["Kompletter Mix aus deinen Spuren, Master inklusive", "Kick, Rumble und Sub in Mono geprüft", "Pegel und Energie vom Intro bis zum Outro",
                  "Eine erste Version mit Notizen, was ich geändert habe und warum", "WAV-Master für Beatport, Club und Streaming"],
        need=["Spuren in WAV oder das Premaster mit Spitzen um −6 dBFS", "Kein Limiter und kein Clipper auf dem Masterbus", "BPM, Tonart und wo der Track läuft: Peak Time oder Warm-up", "Eine oder zwei Referenzen vom Label, zu dem du willst"],
        faqs=[("Was kostet Techno-Mastering?", "$60 für einen Track in der analogen Kette, $180 für eine EP mit vier aufeinander abgestimmten Tracks. Mix und Master zusammen beginnen bei $125."),
              ("Wie viel LUFS sollte ein Techno-Master haben?", "Für den Club meist zwischen −8 und −6 LUFS integriert. Die genaue Zahl hängt vom Subgenre ab, vom Label und davon, wie viel der Track verträgt, bevor die Kick ihren Schlag verliert. Ich entscheide mit den Ohren und prüfe mit den Messgeräten."),
              ("Brauche ich für Beatport und Spotify verschiedene Master?", "Meist nicht: Dasselbe Master funktioniert überall, das Streaming dreht es von selbst leiser. Ist das Release vor allem fürs Streaming gedacht, kann ich eine offenere Version machen, sag es mir einfach am Anfang."),
              ("Wie bereite ich das Premaster vor?", "WAV in der Samplerate des Projekts, Spitzen um −6 dBFS, kein Limiter auf dem Bus. Wenn dir der Limiter gefällt, schick beide Versionen. Dazu eine oder zwei Referenzen und ob der Track für die Peak Time oder fürs Warm-up ist.")]),
    "pop": dict(
        path="/de/pop-rnb-mixing-mastering", name="Pop und R&B", line="Die Stimme vorne, nah, gestimmt.",
        title="Pop und R&B mischen und mastern lassen | Angelo Pillon",
        description="Pop und R&B online mischen und mastern lassen, Vocal-Tuning inklusive: die Stimme vorne und nah. Fünf Songs vorher und nachher. Ab $125.",
        h1="Mixing und Mastering für Pop und R&B",
        lead="Im Pop dreht sich alles um die Stimme: Sie muss vorne stehen, nah sein und darf nie mit dem Playback kämpfen. Schick mir die Spuren: Ich tune, mische und mastere, und der Song kommt fertig für Spotify, Radio und Video zurück.",
        listen_h="Fünf Popsongs, vorher und nachher.",
        listen_p="Pop, Alt Pop, Gospel Pop, Latin Pop und Acoustic, wie sie ankamen und wie sie das Studio verlassen haben. Wechsle, während sie laufen: dieselbe Stelle, jede Version in ihrer eigenen Lautstärke.",
        sections=[
            ("Die Stimme, erst von Hand, dann durch die Geräte", [
                "Vor jeder Kompression fahre ich den Pegel Phrase für Phrase, manchmal Silbe für Silbe. So müssen die Kompressoren wenig tun: Ein weicher nimmt 2-3 dB, ein schnellerer fängt bei den Spitzen noch einmal 2-3 ab. Du hörst nur eine Stimme, die dableibt.",
                "Das Tuning gehört zum Mix und das Timing auch, wenn es nötig ist: Im R&B ändert eine Phrase, die 15 Millisekunden hinter dem Beat liegt, alles."]),
            ("Präsenz, Luft, Chöre", [
                "Die Präsenz liegt zwischen 3 und 6 kHz: Bei zu viel kratzt die Stimme, bei zu wenig verschwindet sie im Auto. Die Luft liegt über 10-12 kHz, und ich gebe sie erst dazu, wenn die S-Laute im Griff sind. Doppelungen, Harmonien und Chöre kommen an die Seiten und nach hinten, so geht der Refrain auf, ohne lauter zu werden."]),
            ("Echte Instrumente und programmierte Sounds", [
                "Klavier, Gitarren, Streicher, elektronische Beats: Nach der Stimme hat jeder Song seine zweite Hauptrolle, und die anderen machen ihr Platz. Ich habe am Konservatorium Klavier studiert und spiele Gitarre. Wenn ich ein echtes Instrument mische, weiß ich, wie es im Raum klingt."]),
        ],
        includes=["Kompletter Mix aus deinen Spuren, Master inklusive", "Tuning, Timing und De-Essing der Stimmen", "Pegelautomation, Phrase für Phrase",
                  "Eine erste Version mit Notizen, was ich geändert habe und warum", "WAV-Master für Spotify, Apple Music, Radio und Video"],
        need=["Eine WAV-Datei pro Stimme: Lead, Doppelungen, Harmonien, Ad-libs", "Die Stimmen ohne Effekte, dazu die Version mit Effekt, wenn du ihn liebst", "BPM, Tonart und den Text, wenn du ihn hast", "Ein oder zwei Songs, die dir gefallen, als Referenz"],
        faqs=[("Was kostet es, einen Song mischen und mastern zu lassen?", "$125 für bis zu 10 Stems, $185 bis 30, $240 bis 60 mit unbegrenzten Revisionen. Master und Vocal-Tuning sind dabei."),
              ("Ist das Vocal-Tuning inklusive?", "Ja. Note für Note, wenn man es nicht hören soll, oder als Effekt, wenn der Song danach verlangt. Schick mir die Stimme auch ohne Effekte."),
              ("Wie exportiere ich die Stimmen?", "Eine Datei pro Stimme, in WAV, alle vom selben Startpunkt, ohne Kompression und ohne Hall. Wenn du einen Effekt liebst, schick eine Version mit und eine ohne."),
              ("Kannst du eine Stimme über einen Stereo-Beat mischen?", "Ja. Mit den Stems des Beats wird es besser, aber auch aus einem Stereo-WAV kann ich Platz für die Stimme schaffen. Wenn du nur ein MP3 hast, frag dort nach dem WAV, wo du den Beat herhast.")]),
    "rap": dict(
        path="/de/rap-hip-hop-mixing-mastering", name="Rap und Hip-Hop", line="Klare Worte über der 808.",
        title="Rap und Hip-Hop mischen und mastern lassen | Angelo Pillon",
        description="Rap, Trap und Hip-Hop online mischen und mastern lassen: Worte, die man am Handy versteht, eine 808, die sie nicht zudeckt. Ab $125, Vocal-Tuning inklusive.",
        h1="Mixing und Mastering für Rap, Trap und Hip-Hop",
        lead="Worte, die man auch am Handy versteht, eine 808, die schiebt, ohne sie zuzudecken, Auto-Tune in der richtigen Tonart. Schick mir Vocals und Beat, und der Track kommt releasefertig zurück.",
        listen_h="Melodic Rap, vorher und nachher.",
        listen_p="Ein Track, wie er ankam und wie er das Studio verlassen hat. Wechsle, während er läuft: dieselbe Stelle, jede Version in ihrer eigenen Lautstärke.",
        sections=[
            ("Auto-Tune: Effekt oder Korrektur", [
                "Das frage ich zuerst, denn davon hängt alles andere ab. Als Effekt entscheidet die Tonart: Mit der falschen Skala zieht das Plugin die Töne dorthin, wo es sie im Beat gar nicht gibt. Als Korrektur arbeite ich langsamer, wenn nötig Note für Note.",
                "Wenn du mit dem Effekt im Kopfhörer aufgenommen hast, ist das völlig in Ordnung. Schick mir auch die saubere Stimme: Springt eine Stelle, korrigiere ich nur dort."]),
            ("Die Stimme über der 808", [
                "Eine Rapstimme muss immer auf demselben Pegel bleiben, über dem Beat. Ich komprimiere sie in zwei Stufen, kräftiger als im Pop, und gebe ein paar Obertöne dazu, damit sie auch am Handy trägt, wo der Bass verschwindet. Eine verzerrte 808 füllt genau den Bereich, in dem die Stimme ihren Körper hat: Ein dynamischer EQ lässt den Beat nur dann einen Schritt zurückgehen, wenn du rappst."]),
            ("Doubles, Ad-libs, Delays", [
                "Doubles liegen 6-10 dB unter der Hauptstimme, eng im Timing. Ad-libs sind eine andere Figur: gefiltert, an den Seiten, mit eigenen Effekten. Statt langem Hall nehme ich Delays im Takt, denn im Rap ist jede Silbe Rhythmus.",
                "Da komme ich her: Vor dem Techno habe ich Hip-Hop und Rap produziert."]),
        ],
        includes=["Kompletter Mix aus deinen Spuren, Master inklusive", "Tuning, Timing und De-Essing der Vocals", "Doubles und Ad-libs einzeln platziert und bearbeitet",
                  "Eine erste Version mit Notizen, was ich geändert habe und warum", "WAV-Master für Streaming und Video"],
        need=["Vocals in WAV, eine Datei pro Part: Lead, Doubles, Ad-libs", "Die saubere Stimme, dazu die mit Auto-Tune, wenn du es benutzt", "Den Beat als Trackouts, wenn deine Lizenz sie enthält, sonst das WAV ohne Tag", "BPM, Tonart und eine oder zwei Referenzen"],
        faqs=[("Was kostet es, einen Rapsong mischen zu lassen?", "$125 für bis zu 10 Stems, mit Tuning, De-Essing und Master. Mit mehr getrennten Spuren sind es $185 bis 30 und $240 bis 60."),
              ("Ich habe den Beat nur als Stereodatei. Geht das?", "Ja, mit einem WAV ohne Tag. Mit dynamischem EQ und Mid/Side schaffe ich Platz für die Stimme. Wenn deine Lizenz die Trackouts enthält, nimm sie: Dort fängt ein richtiger Mix an."),
              ("Soll ich die Stimme mit oder ohne Auto-Tune schicken?", "Beides. Die bearbeitete zeigt mir den Sound, den du willst, mit der sauberen korrigiere ich einen falschen Sprung, ohne den Rest anzufassen."),
              ("Mischst du auch Deutschrap?", "Ja. Ich spreche Deutsch, Englisch, Italienisch und Spanisch und arbeite mit Künstlern aus 66 Ländern. Schick mir auch den Text: So prüfe ich, ob jedes Wort ankommt.")]),
}

# ------------------------------------------------------------------ Español
PAGES["es"] = {
    "afro": dict(
        path="/es/mezcla-mastering-afro-house", name="Afro house y melodic house", line="Percusión viva, graves profundos.",
        title="Mezcla y mastering afro house online | Angelo Pillon",
        description="Mezcla y mastering de afro house y melodic house: percusión viva, graves compactos en mono, voces cálidas. Escucha dos temas antes y después. Desde $60.",
        h1="Mezcla y mastering para afro house y melodic house",
        lead="Percusión que respira, graves que empujan sin hincharse, voces que quedan arriba sin pinchar. Envíame las pistas o la mezcla y el tema vuelve listo para tu set y para streaming.",
        listen_h="Afro House y Melodic House, antes y después.",
        listen_p="Dos temas tal como llegaron y tal como salieron del estudio. Cambia mientras suenan: el mismo punto, cada uno a su volumen.",
        sections=[
            ("La percusión va primero", [
                "Congas, shakers, djembés y toms están hechos de ataques. Si el limitador los aplasta, el tema suena más fuerte y menos vivo. Por eso bajo los picos antes, con un clipper ligero o con cinta, y al limitador le dejo 1 o 2 dB de trabajo en vez de 4 o 5.",
                "En la mezcla hago lo mismo con el espacio: cada percusión tiene su distancia y su lugar en el estéreo, así el groove se oye también cuando suenan todas juntas."]),
            ("Bombo y bajo, un solo movimiento", [
                "En el afro house el bombo es suave y el bajo toca con él. Compruebo que estén afinados con el tema, mantengo en mono todo lo que queda por debajo de 120-150 Hz y escucho cómo se suman, para que el drop no se hinche en un club.",
                "En el melodic house el subgrave tiene un solo dueño cada vez. Si lo lleva el bajo, retrocede 4-6 dB cuando entra el bombo y vuelve con suavidad antes del siguiente golpe. Un poco de saturación da los armónicos que dejan seguir la línea también en el móvil."]),
            ("Voces, kalimba, flautas: calor sin aspereza", [
                "Voces, coros, kalimba, marimba y flautas viven entre 1 y 5 kHz, la zona que un limitador vuelve cortante. Un EQ dinámico las mantiene suaves en los pasajes fuertes y las deja enteras en los demás. Si el tema tiene voz, la afinación forma parte de la mezcla.",
                "Reverb y delay construyen la profundidad: delante el ritmo, detrás las melodías. Eso es lo que hace grande un tema de afro house, más que el volumen."]),
        ],
        includes=["Mezcla completa a partir de tus pistas, con el master incluido", "Afinación de la voz, cuando la hay", "Graves comprobados en mono, percusión con el ataque intacto",
                  "Una primera versión con notas sobre qué he cambiado y por qué", "Master en WAV para Beatport, club y streaming"],
        need=["Pistas en WAV, exportadas todas desde el mismo punto", "BPM y tonalidad del tema", "Sin limitador en el bus master", "Un tema de afro house que te encante, como referencia"],
        faqs=[("¿Cuánto cuestan la mezcla y el mastering de un tema de afro house?", "Mezcla y master desde $125 hasta 10 stems, $185 hasta 30 y $240 hasta 60 stems en la cadena analógica completa, con revisiones ilimitadas. Si tu mezcla ya está lista, el mastering cuesta $60 por tema y $180 un EP de cuatro."),
              ("¿A qué volumen debe estar un master de afro house?", "Para el club los drops suelen estar entre −8 y −6 LUFS short-term, con el true peak a −0,3 o −0,2 dBTP. Las plataformas de streaming bajan solas ese mismo master, así que normalmente basta uno para los dos."),
              ("¿Puedo enviarte la mezcla en vez de las pistas?", "Sí. Si la mezcla funciona, la masterizo. Si la percusión o los graves aún necesitan trabajo te lo digo antes de empezar: con el stem mastering puedo tratar bombo, bajo, percusión, música y voces por separado, por $100."),
              ("¿Preparas también versiones extended y radio edit?", "El corte lo haces tú, el acabado yo. Extended, radio edit, instrumental: dímelo cuando me escribas, así las incluyo en el presupuesto y todas suenan al mismo nivel.")]),
    "house": dict(
        path="/es/mezcla-mastering-house-tech-house", name="House y tech house", line="Bombo y bajo que se mueven juntos.",
        title="Mezcla y mastering house y tech house | Angelo Pillon",
        description="Mezcla y mastering de house y tech house: bombo y bajo que se mueven juntos, un groove seco y vivo, drops que se abren. Tres temas antes y después. Desde $60.",
        h1="Mezcla y mastering para house y tech house",
        lead="Bombo y bajo que se mueven juntos, un groove que se mantiene seco y vivo, un drop que abre la pista. Envíame las pistas o la mezcla y el tema vuelve listo para sonar junto a los demás de tu set.",
        listen_h="House y Tech House, antes y después.",
        listen_p="Tres temas tal como llegaron y tal como salieron del estudio. Cambia mientras suenan: el mismo punto, cada uno a su volumen.",
        sections=[
            ("El groove vive entre el bombo y el bajo", [
                "En el tech house el bajo es medio tema. Lo hago retroceder 3-5 dB cuando entra el bombo, con un release que sigue los BPM: nadie oye la compresión, solo se oye un bombo que pasa. Si chocan únicamente en lo más grave, bajo solo esa banda y dejo intactos los armónicos del bajo.",
                "Antes de cualquier EQ compruebo la fase entre los dos. Unos pocos milisegundos deciden un peso que ningún filtro devuelve. Por debajo de 120 Hz todo queda en mono, así el tema aguanta también en equipos que suman los dos canales."]),
            ("Hi-hats, claps y voces cortadas", [
                "A volumen de club los hi-hats y los claps cansan pronto. Los trabajo con un EQ dinámico entre 6 y 10 kHz que actúa solo en los golpes más cortantes. Las voces cortas y los cortes van delante y secos, con un delay a tempo en vez de una reverb larga: el ritmo queda limpio."]),
            ("Un drop que se siente más grande", [
                "Un drop suena débil cuando lo de antes ya es fuerte y ancho. Trabajo el contraste con automatizaciones: menos graves y menos amplitud en la subida, y luego todo junto en el primer golpe. Tu arreglo no se toca.",
                "Al final el bus pasa por la cadena analógica: SSL Fusion para cohesión y profundidad, API 2500 para la pegada."]),
        ],
        includes=["Mezcla completa a partir de tus pistas, con el master incluido", "Bombo y bajo alineados en fase y en el tiempo", "Automatizaciones en subidas y drops, sin tocar el arreglo",
                  "Una primera versión con notas sobre qué he cambiado y por qué", "Master en WAV para Beatport, club y streaming"],
        need=["Pistas en WAV: bombo, bajo, batería, percusión, sintes, voces, efectos", "BPM y tonalidad del tema", "Sin limitador en el bus master", "Un tema de tu set, como referencia"],
        faqs=[("¿Cuánto cuesta el mastering de un tema de house?", "$60 un tema, $180 un EP de cuatro. Si quieres también la mezcla, desde $125 hasta 10 stems, con el master incluido."),
              ("¿Mi tema aguantará junto a los demás en el set?", "Por eso te pido una referencia. La escucho al mismo volumen que el tuyo y llevo graves, ataque y nivel a esa zona sin copiarla. Los masters de club suelen estar entre −8 y −6 LUFS en los drops."),
              ("¿Cuántos stems necesito para un tema de tech house?", "Los que tengas. Bombo, bajo, batería, percusión, sintes, voces y efectos por separado son un buen punto de partida: hasta 10 stems la mezcla cuesta $125, hasta 30 son $185."),
              ("¿Trabajas con sellos?", "Sí, también en varios lanzamientos: el mismo sonido de un tema a otro y plazos claros antes de empezar. Para EP y catálogos preparo una oferta a medida.")]),
    "techno": dict(
        path="/es/mezcla-mastering-techno-edm", name="Techno y EDM", line="El bombo delante, el rumble bajo control.",
        title="Mezcla y mastering techno y melodic techno | Angelo Pillon",
        description="Mezcla y mastering de techno, melodic techno y EDM: un bombo que llega, un rumble bajo control, agudos que no hieren. Mastering analógico desde $60 en 48 horas.",
        h1="Mezcla y mastering para techno, melodic techno y EDM",
        lead="Un bombo que se siente en el pecho, un rumble que llena sin taparlo, agudos que brillan sin herir. Envíame las pistas o la mezcla y el tema vuelve listo para el club, Beatport y streaming.",
        listen_h="EDM y Electronic, antes y después.",
        listen_p="Tres temas tal como llegaron y tal como salieron del estudio. Cambia mientras suenan: el mismo punto, cada uno a su volumen.",
        sections=[
            ("El bombo y el rumble", [
                "En el techno la relación entre bombo y rumble lo es todo. Si el rumble se mueve poco, el bombo se empasta; si se mueve demasiado, el tema bombea. Ajusto el release a los BPM, dejo pasar el golpe y mantengo en mono y limpio todo lo que queda por debajo de 100-120 Hz.",
                "En una mezcla estéreo ya cerrada todavía puedo corregir algo entre 40 y 80 Hz con un EQ dinámico. Si la relación está mal de verdad te lo digo, y te pido los stems."]),
            ("Melodic techno: el lead, los arpegios, los breaks largos", [
                "Aquí la melodía lleva el tema, pero todo se apoya en los graves: en cada momento el sub es del bombo o del bajo, nunca de los dos, y están afinados en la tonalidad del tema. Encima, el lead va en el centro y delante, mientras arpegios y pads se abren a los lados sin desaparecer en mono.",
                "En los breaks largos dejo aire y profundidad. Así, cuando vuelve el bombo, el tema sube porque hay contraste, no porque el limitador empuja."]),
            ("EDM: el drop, el bombeo, el espacio", [
                "El sidechain hace dos trabajos. Uno se tiene que oír: pads y leads que bajan y vuelven a tempo. El otro no: 3-5 dB que le quito al bajo cuando suena el bombo, y las colas de reverb que se apartan cuando llega el lead. Los mantengo separados, así el drop es lleno y se entiende cada parte."]),
            ("Siete minutos al mismo nivel", [
                "Un tema de club tiene que aguantar de la intro al outro, porque el DJ lo mezcla en dos puntos distintos. Compresión lenta en el bus, cinta para la densidad de los graves, un clipper en los picos más cortos y un limitador que trabaja poco. Los masters de club suelen estar entre −8 y −6 LUFS, con el true peak a −0,3 o −0,2 dBTP.",
                "El techno también lo he producido, así que sé lo que pasa en el proyecto antes del bounce."]),
        ],
        includes=["Mezcla completa a partir de tus pistas, con el master incluido", "Bombo, rumble y subgrave comprobados en mono", "Nivel y energía constantes de la intro al outro",
                  "Una primera versión con notas sobre qué he cambiado y por qué", "Master en WAV para Beatport, club y streaming"],
        need=["Pistas en WAV, o el premaster con picos alrededor de −6 dBFS", "Sin limitador ni clipper en el bus master", "BPM, tonalidad y dónde sonará: peak time o warm up", "Una o dos referencias del sello al que apuntas"],
        faqs=[("¿Cuánto cuesta el mastering de un tema de techno?", "$60 un tema en la cadena analógica, $180 un EP de cuatro temas igualados entre sí. Mezcla y master juntos, desde $125."),
              ("¿A cuántos LUFS debe estar un master de techno?", "Para el club normalmente entre −8 y −6 LUFS integrados. El número exacto depende del subgénero, del sello y de cuánto aguanta el tema antes de que el bombo pierda el golpe. Decido con los oídos y compruebo con los medidores."),
              ("¿Necesito un master distinto para Beatport y para Spotify?", "Normalmente no: el mismo master funciona en todas partes y el streaming lo baja solo. Si el lanzamiento es sobre todo para streaming puedo preparar una versión más abierta, solo dímelo al principio."),
              ("¿Cómo preparo el premaster?", "WAV a la frecuencia del proyecto, picos alrededor de −6 dBFS, sin limitador en el bus. Si te gusta lo que hace el limitador, envía las dos versiones. Añade una o dos referencias y dime si el tema es de peak time o de warm up.")]),
    "pop": dict(
        path="/es/mezcla-mastering-pop-rnb", name="Pop, R&B y pop latino", line="La voz delante, cerca, afinada.",
        title="Mezcla y mastering pop, R&B y pop latino | Angelo Pillon",
        description="Mezcla y mastering de pop, R&B y pop latino con afinación incluida: la voz delante, cerca, sin pelear con la base. Cinco temas antes y después. Desde $125.",
        h1="Mezcla y mastering para pop, R&B y pop latino",
        lead="En el pop todo gira alrededor de la voz: tiene que estar delante, cerca, y no pelear nunca con la base. Envíame las pistas: afino, mezclo y masterizo, y la canción vuelve lista para Spotify, radio y vídeo.",
        listen_h="Cinco canciones pop, antes y después.",
        listen_p="Pop, alt pop, gospel pop, latin pop y acústico, tal como llegaron y tal como salieron del estudio. Cambia mientras suenan: el mismo punto, cada versión a su volumen.",
        sections=[
            ("La voz, primero a mano y luego con las máquinas", [
                "Antes de comprimir muevo el volumen frase a frase, a veces sílaba a sílaba. Así los compresores trabajan poco: uno suave quita 2-3 dB, otro más rápido recoge 2-3 más en los picos. Tú solo oyes una voz que se queda ahí.",
                "La afinación forma parte de la mezcla, y el timing también cuando hace falta: en el R&B una frase apoyada 15 milisegundos detrás del beat lo cambia todo."]),
            ("Presencia, aire, coros", [
                "La presencia está entre 3 y 6 kHz: si sobra la voz araña, si falta desaparece en el coche. El aire está por encima de 10-12 kHz, y lo añado solo cuando las eses están bajo control. Dobles, armonías y coros van a los lados y detrás, así el estribillo se abre sin subir el volumen."]),
            ("Instrumentos reales y sonidos programados", [
                "Piano, guitarras, cuerdas, beats electrónicos: después de la voz cada canción tiene su protagonista, y los demás le hacen sitio. Estudié piano en el conservatorio y toco la guitarra, así que cuando mezclo un instrumento real sé cómo suena en una sala."]),
        ],
        includes=["Mezcla completa a partir de tus pistas, con el master incluido", "Afinación, timing y de-essing de las voces", "Automatización del volumen, frase a frase",
                  "Una primera versión con notas sobre qué he cambiado y por qué", "Master en WAV para Spotify, Apple Music, radio y vídeo"],
        need=["Un archivo WAV por voz: principal, dobles, armonías, ad-libs", "Las voces sin efectos, y también la versión con el efecto si te encanta", "BPM, tonalidad y la letra, si la tienes", "Una o dos canciones que te gusten, como referencia"],
        faqs=[("¿Cuánto cuesta mezclar y masterizar una canción?", "$125 hasta 10 stems, $185 hasta 30, $240 hasta 60 con revisiones ilimitadas. El master y la afinación de la voz están incluidos."),
              ("¿La afinación de la voz está incluida?", "Sí. Nota a nota cuando no se tiene que notar, o como efecto si la canción lo pide. Envíame también la voz sin efectos."),
              ("¿Cómo exporto las voces?", "Un archivo por voz, en WAV, todos desde el mismo punto, sin compresión ni reverb. Si hay un efecto que te encanta, envía una versión con él y otra sin él."),
              ("¿Puedes mezclar una voz sobre una base en estéreo?", "Sí. Con los stems de la base el resultado es mejor, pero también con un WAV estéreo puedo abrir un espacio para la voz. Si solo tienes un MP3, pide el WAV a quien te pasó la base.")]),
    "rap": dict(
        path="/es/mezcla-mastering-rap-trap-reggaeton", name="Rap, trap y reggaeton", line="Palabras claras por encima del 808.",
        title="Mezcla y mastering rap, trap y reggaeton | Angelo Pillon",
        description="Mezcla y mastering de rap, trap y reggaeton: letras que se entienden en el móvil, un 808 que no las tapa, Auto-Tune en su tonalidad. Desde $125, con afinación.",
        h1="Mezcla y mastering para rap, trap y reggaeton",
        lead="Palabras que se entienden hasta en el móvil, un 808 que empuja sin taparlas, Auto-Tune en la tonalidad correcta. Envíame voces y beat y el tema vuelve listo para publicar.",
        listen_h="Melodic Rap, antes y después.",
        listen_p="Un tema tal como llegó y tal como salió del estudio. Cambia mientras suena: el mismo punto, cada versión a su volumen.",
        sections=[
            ("Auto-Tune: efecto o corrección", [
                "Es lo primero que te pregunto, porque cambia todo lo demás. Como efecto manda la tonalidad: con la escala equivocada el plugin lleva las notas a sitios que en el beat no existen. Como corrección trabajo más despacio, nota a nota cuando hace falta.",
                "Si grabaste con el efecto en los cascos, perfecto. Envíame también la voz limpia: si un punto salta, lo arreglo solo ahí."]),
            ("La voz por encima del 808", [
                "La voz de rap tiene que estar siempre al mismo nivel, por encima del beat. La comprimo en dos pasos, con más decisión que en el pop, y le añado algunos armónicos para que aguante en el móvil, donde los graves desaparecen. Un 808 distorsionado llena justo la zona donde la voz tiene su cuerpo: un EQ dinámico hace que el beat dé un paso atrás solo mientras cantas."]),
            ("Reggaeton, dobles y ad-libs", [
                "En el reggaeton manda el dembow: bombo y caja marcan el paso y la voz va encima, seca y cerca. Los dobles van 6-10 dB por debajo de la principal, clavados en el tiempo. Los ad-libs son otro personaje: filtrados, a los lados, con sus propios efectos. En vez de una reverb larga uso delays a tempo, porque aquí cada sílaba es ritmo.",
                "Vengo de ahí: antes del techno produje hip hop y rap."]),
        ],
        includes=["Mezcla completa a partir de tus pistas, con el master incluido", "Afinación, timing y de-essing de las voces", "Dobles y ad-libs colocados y tratados uno por uno",
                  "Una primera versión con notas sobre qué he cambiado y por qué", "Master en WAV para streaming y vídeo"],
        need=["Voces en WAV, un archivo por parte: principal, dobles, ad-libs", "La voz limpia, y también la que lleva Auto-Tune si lo usas", "El beat en trackouts si tu licencia los incluye, o el WAV sin tag", "BPM, tonalidad y una o dos referencias"],
        faqs=[("¿Cuánto cuesta mezclar un tema de rap o reggaeton?", "$125 hasta 10 stems, con afinación, de-essing y master incluidos. Con más pistas separadas, $185 hasta 30 y $240 hasta 60."),
              ("Solo tengo el beat en estéreo. ¿Se puede?", "Sí, con un WAV sin tag. Puedo hacerle sitio a la voz con EQ dinámico y mid/side. Si tu licencia incluye los trackouts, úsalos: ahí empieza una mezcla de verdad."),
              ("¿Te envío la voz con Auto-Tune o sin él?", "Las dos. La procesada me dice el sonido que quieres; con la limpia corrijo un salto equivocado sin tocar lo demás."),
              ("¿Hablamos en español?", "Sí. Hablo español, italiano, inglés y alemán, y trabajo con artistas de 66 países. Envíame también la letra: me ayuda a comprobar que se entiende cada palabra.")]),
}


def tiles(lang, skip=None):
    """The five genres as cards: photograph, name, one line."""
    return [dict(key=k, href=PAGES[lang][k]["path"], name=PAGES[lang][k]["name"], line=PAGES[lang][k]["line"]) for k in ORDER if k != skip]


def more(lang, k):
    """The words of a link that goes to the page of a genre: "Mix e mastering afro house"."""
    return UI[lang]["more"].format(g=UI[lang]["short"][k])
