# -*- coding: utf-8 -*-
"""Tool pages: metadata and interface strings.

English, Italian and German live in this file. Spanish, Portuguese, Chinese and Japanese each have a module of their own,
tools_<lang>.py, with the same data: META (per tool), L (interface strings per tool), COMMON, PLAT_NOTES, HUB, HUB_OTHER, CTA_TEXT."""

import os
# TOOL_LANGS is a development switch: it limits the build to some of the languages kept in their own modules
EXTRA_LANGS = tuple(os.environ.get("TOOL_LANGS", "es pt zh ja").split())
LANGS = ("en", "it", "de") + EXTRA_LANGS
HUB_PATH = {"en": "/tools/", "it": "/it/strumenti/", "de": "/de/tools/", "es": "/es/herramientas/", "pt": "/pt/ferramentas/", "zh": "/zh/tools/", "ja": "/ja/tools/"}

COMMON = {
    "en": dict(decoding="Decoding…", busy="Analyzing… {p}%", done="Measured: {name}", error="That file could not be read. Try WAV, AIFF, FLAC or MP3.", notAudio="That is not an audio file.",
               copied="Copied", play="Play", pause="Pause", none="None", no="No", waiting="Waiting for a track", drop="Drop a WAV, AIFF, FLAC or MP3 here, or choose a file. Analysis runs on your computer; nothing is uploaded.",
               choose="Choose a file", privacy="Runs locally. Nothing is uploaded."),
    "it": dict(decoding="Decodifico…", busy="Analizzo… {p}%", done="Misurato: {name}", error="Il file non si legge. Prova con WAV, AIFF, FLAC o MP3.", notAudio="Questo non è un file audio.",
               copied="Copiato", play="Play", pause="Pausa", none="Nessuno", no="No", waiting="In attesa di un brano", drop="Trascina qui un WAV, AIFF, FLAC o MP3, oppure scegli un file. L’analisi avviene sul tuo computer: non viene caricato nulla.",
               choose="Scegli un file", privacy="Gira in locale. Non viene caricato nulla."),
    "de": dict(decoding="Dekodiere…", busy="Analysiere… {p}%", done="Gemessen: {name}", error="Die Datei lässt sich nicht lesen. Versuch es mit WAV, AIFF, FLAC oder MP3.", notAudio="Das ist keine Audiodatei.",
               copied="Kopiert", play="Play", pause="Pause", none="Nicht vorhanden", no="Nein", waiting="Warte auf einen Track", drop="Zieh eine WAV-, AIFF-, FLAC- oder MP3-Datei hierher oder wähle eine Datei. Die Analyse läuft auf deinem Computer; nichts wird hochgeladen.",
               choose="Datei wählen", privacy="Läuft lokal. Nichts wird hochgeladen."),
}

PLAT_NOTES = {
    "en": dict(pClub="No normalization: plays as mastered", pLimiter="Raised into Spotify’s limiter", pNoUp="Quieter than the reference, not raised", pCapped="Raised only as far as the peaks allow", pDown="Turned down", pOn="At the reference"),
    "it": dict(pClub="Nessuna normalizzazione: suona come masterizzato", pLimiter="Alzato fino al limiter di Spotify", pNoUp="Più basso del riferimento, non viene alzato", pCapped="Alzato solo quanto permettono i picchi", pDown="Abbassato", pOn="Al riferimento"),
    "de": dict(pClub="Keine Normalisierung: spielt wie gemastert", pLimiter="In Spotifys Limiter angehoben", pNoUp="Leiser als die Referenz, wird nicht angehoben", pCapped="Nur so weit angehoben, wie die Peaks erlauben", pDown="Leiser gestellt", pOn="Auf Referenzpegel"),
}

TOOLS = [
    dict(id="meter", js="meter.js", mini={"en": "−14.0 LUFS", "it": "−14,0 LUFS"},
         path={"en": "/loudness-meter", "it": "/it/strumenti/misuratore-lufs"},
         name={"en": "LUFS meter", "it": "Misuratore LUFS"},
         h1={"en": "Online LUFS meter", "it": "Misuratore LUFS online"},
         title={"en": "Free online LUFS and true peak meter, no upload | Angelo Pillon", "it": "Misuratore LUFS online gratuito: loudness, true peak, LRA | Angelo Pillon"},
         description={"en": "Free online LUFS meter: integrated, short-term and momentary loudness, true peak, LRA, key and BPM. Runs in your browser, nothing is uploaded.",
                      "it": "Misura LUFS integrati, short-term e momentary, true peak sovracampionato, LRA, tonalità e BPM nel browser. Scopri come Spotify, Apple Music e YouTube riprodurranno il tuo master."},
         lead={"en": "The full ITU-R BS.1770-4 measurement, plus key, tempo and a platform-by-platform preview. Drop your master; nothing leaves your computer.",
               "it": "La misura completa ITU-R BS.1770-4, più tonalità, BPM e un’anteprima piattaforma per piattaforma. Trascina il master: nulla lascia il tuo computer."},
         short={"en": "Integrated, short-term and momentary loudness, true peak, range, key and tempo.", "it": "Loudness integrata, short-term e momentary, true peak, range, tonalità e BPM."}),
    dict(id="keybpm", js="keybpm.js", mini={"en": "8A  124 BPM", "it": "8A  124 BPM"},
         path={"en": "/tools/key-bpm-finder", "it": "/it/strumenti/trova-tonalita-bpm"},
         name={"en": "Key and BPM finder", "it": "Trova tonalità e BPM"},
         h1={"en": "Key and BPM finder", "it": "Trova tonalità e BPM di un brano"},
         title={"en": "Key and BPM finder: detect the key and tempo of a song | Angelo Pillon", "it": "Trova tonalità e BPM di una canzone online, gratis | Angelo Pillon"},
         description={"en": "Find the key, Camelot code and BPM of any song from an audio file, free and in your browser. With confidence level, relative key and half or double tempo.",
                      "it": "Trova tonalità, codice Camelot e BPM di qualsiasi brano da un file audio, gratis e nel browser. Con affidabilità, relativa e tempo dimezzato o doppio."},
         lead={"en": "Drop a track and get its key, its Camelot code and its tempo. The analysis runs on your computer; nothing is uploaded.",
               "it": "Trascina un brano e ottieni tonalità, codice Camelot e BPM. L’analisi avviene sul tuo computer: non viene caricato nulla."},
         short={"en": "The key, Camelot code and tempo of any track, from the file.", "it": "Tonalità, codice Camelot e BPM di qualsiasi brano, dal file."}),
    dict(id="stereo", js="stereo.js", mini={"en": "+0.82 corr", "it": "+0,82 corr"},
         path={"en": "/tools/stereo-phase-analyzer", "it": "/it/strumenti/analizzatore-fase-stereo"},
         name={"en": "Stereo and phase analyzer", "it": "Analizzatore di fase e stereo"},
         h1={"en": "Stereo and phase analyzer", "it": "Analizzatore di fase e stereo"},
         title={"en": "Stereo and phase analyzer: correlation, mono compatibility | Angelo Pillon", "it": "Analizzatore di fase e stereo: correlazione e compatibilità mono | Angelo Pillon"},
         description={"en": "Check phase correlation, stereo width, balance and mono compatibility of a mix or master, overall and per frequency band, with a live vectorscope and mono switch.",
                      "it": "Controlla correlazione di fase, ampiezza stereo, bilanciamento e compatibilità mono di un mix o di un master, in totale e per banda, con vettorscopio live e ascolto in mono."},
         lead={"en": "How wide your mix really is, where it falls apart in mono, and whether the low end is safe for a club system.",
               "it": "Quanto è davvero largo il tuo mix, dove si sfalda in mono e se le basse sono sicure su un impianto da club."},
         short={"en": "Correlation, mid and side balance, and mono compatibility, overall and per band.", "it": "Correlazione, bilanciamento mid e side e compatibilità mono, in totale e per banda."}),
    dict(id="ab", js="ab.js", mini={"en": "B −1.6 dB", "it": "B −1,6 dB"},
         path={"en": "/tools/ab-reference-player", "it": "/it/strumenti/confronto-ab-reference"},
         name={"en": "A/B reference player", "it": "Confronto A/B con reference"},
         h1={"en": "A/B reference player", "it": "Confronto A/B con una reference"},
         title={"en": "A/B reference track player, loudness-matched | Angelo Pillon", "it": "Confronto A/B con una traccia di riferimento, a pari loudness | Angelo Pillon"},
         description={"en": "Compare your mix with a reference track at the same loudness, switching instantly between them. Blind mode included. Runs in your browser.",
                      "it": "Confronta il tuo mix con una traccia di riferimento alla stessa loudness, passando dall’una all’altra senza pause. Con modalità alla cieca. Gira nel browser."},
         lead={"en": "Louder always sounds better, so the comparison is only fair at equal loudness. Load two tracks and switch without a gap.",
               "it": "Più forte sembra sempre meglio: il confronto è onesto solo a pari loudness. Carica due brani e passa dall’uno all’altro senza pause."},
         short={"en": "Your track against a reference, loudness-matched, switched without a gap.", "it": "Il tuo brano contro una reference, a pari loudness, senza pause nel cambio."}),
    dict(id="delay", js="delay.js", mini={"en": "124 BPM 484 ms", "it": "124 BPM 484 ms"},
         path={"en": "/tools/delay-reverb-calculator", "it": "/it/strumenti/calcolatore-delay-riverbero"},
         name={"en": "Delay and reverb calculator", "it": "Calcolatore delay e riverbero"},
         h1={"en": "Delay and reverb time calculator", "it": "Calcolatore dei tempi di delay e riverbero"},
         title={"en": "BPM to ms delay and reverb calculator with tap tempo | Angelo Pillon", "it": "Calcolatore BPM in ms per delay e riverbero, con tap tempo | Angelo Pillon"},
         description={"en": "Convert BPM to delay times in milliseconds for straight, dotted and triplet notes, with reverb pre-delay and decay, compressor release and a tap tempo.",
                      "it": "Converti i BPM in tempi di delay in millisecondi per note normali, puntate e terzinate, con pre-delay e decadimento del riverbero, release del compressore e tap tempo."},
         lead={"en": "Type the tempo or tap it. Every value is in milliseconds and copies with one click.", "it": "Scrivi il tempo o battilo. Ogni valore è in millisecondi e si copia con un clic."},
         short={"en": "Tap the tempo and get delay times, pre-delay and decay in milliseconds.", "it": "Batti il tempo e ottieni delay, pre-delay e decadimento in millisecondi."}),
    dict(id="streaming", js="streaming.js", mini={"en": "Spotify −4.9 dB", "it": "Spotify −4,9 dB"},
         path={"en": "/tools/streaming-loudness-calculator", "it": "/it/strumenti/calcolatore-loudness-streaming"},
         name={"en": "Streaming loudness preview", "it": "Anteprima loudness streaming"},
         h1={"en": "Streaming loudness calculator", "it": "Calcolatore della loudness in streaming"},
         title={"en": "Streaming loudness calculator: Spotify, Apple Music, YouTube | Angelo Pillon", "it": "Calcolatore loudness streaming: Spotify, Apple Music, YouTube | Angelo Pillon"},
         description={"en": "Enter integrated LUFS and true peak, or measure a file, and see how much Spotify, Apple Music, YouTube, Tidal, Amazon Music and Deezer turn your master up or down.",
                      "it": "Inserisci LUFS integrati e true peak, o misura un file, e scopri di quanto Spotify, Apple Music, YouTube, Tidal, Amazon Music e Deezer alzano o abbassano il tuo master."},
         lead={"en": "Normalization decides how loud your master actually plays. This shows the gain each platform applies and what happens to the peaks.",
               "it": "La normalizzazione decide quanto forte suona davvero il tuo master. Qui vedi il guadagno che applica ogni piattaforma e cosa succede ai picchi."},
         short={"en": "How much each platform turns your master down, and what happens to the peaks.", "it": "Di quanto ogni piattaforma abbassa il tuo master, e cosa succede ai picchi."}),
    dict(id="camelot", js="camelot.js", mini={"en": "8A 7A 9A 8B", "it": "8A 7A 9A 8B"},
         path={"en": "/tools/camelot-wheel", "it": "/it/strumenti/ruota-camelot"},
         name={"en": "Camelot wheel", "it": "Ruota di Camelot"},
         h1={"en": "Interactive Camelot wheel", "it": "Ruota di Camelot interattiva"},
         title={"en": "Interactive Camelot wheel for harmonic mixing | Angelo Pillon", "it": "Ruota di Camelot interattiva per il mixaggio armonico | Angelo Pillon"},
         description={"en": "Pick a key or a Camelot code and see every compatible key for harmonic mixing: adjacent, relative, energy boost and semitone change.",
                      "it": "Scegli una tonalità o un codice Camelot e vedi tutte le tonalità compatibili per il mixaggio armonico: adiacenti, relative, energy boost e cambio di semitono."},
         lead={"en": "Choose a key on the wheel. Compatible keys light up, with the move that gets you there.", "it": "Scegli una tonalità sulla ruota. Si accendono quelle compatibili, con il tipo di passaggio."},
         short={"en": "Compatible keys for harmonic mixing, from any key or Camelot code.", "it": "Tonalità compatibili per il mixaggio armonico, da qualsiasi tonalità o codice Camelot."}),
    dict(id="royalties", js="royalties.js", mini={"en": "100k  $400", "it": "100k  $400"},
         path={"en": "/tools/streaming-royalties-calculator", "it": "/it/strumenti/calcolatore-guadagni-streaming"},
         name={"en": "Streaming royalties calculator", "it": "Calcolatore guadagni streaming"},
         h1={"en": "Streaming royalties calculator", "it": "Calcolatore dei guadagni dello streaming"},
         title={"en": "Streaming royalties calculator: Spotify, Apple Music, YouTube pay per stream | Angelo Pillon", "it": "Quanto si guadagna con lo streaming: calcolatore Spotify, Apple Music, YouTube | Angelo Pillon"},
         description={"en": "Estimate what your streams earn on Spotify, Apple Music, YouTube Music, Amazon Music, Tidal and Deezer, and how many streams you need to reach a target.",
                      "it": "Stima quanto rendono i tuoi stream su Spotify, Apple Music, YouTube Music, Amazon Music, Tidal e Deezer, e quanti stream servono per arrivare a una cifra."},
         lead={"en": "Type your streams per platform and see an estimate of the recording royalties, before and after what your distributor or label keeps.",
               "it": "Inserisci gli stream per piattaforma e vedi una stima dei diritti sulla registrazione, prima e dopo la quota di distributore o etichetta."},
         short={"en": "What your streams earn on each platform, and how many you need for a target.", "it": "Quanto rendono i tuoi stream su ogni piattaforma, e quanti ne servono per una cifra."}),
    dict(id="tuning", js="tuning.js", mini={"en": "F1 43.7 Hz", "it": "Fa1 43,7 Hz"},
         path={"en": "/tools/kick-808-tuning", "it": "/it/strumenti/accordatura-kick-808"},
         name={"en": "Kick and 808 tuning", "it": "Accordatura di kick e 808"},
         h1={"en": "Kick and 808 tuning chart", "it": "Tabella per accordare kick e 808"},
         title={"en": "Kick and 808 tuning: note to frequency chart by key | Angelo Pillon", "it": "Accordare kick e 808: tabella note e frequenze per tonalità | Angelo Pillon"},
         description={"en": "Find the frequencies of every note in your key between 25 and 130 Hz, convert Hz to notes and cents, and play reference tones to tune your kick and 808.",
                      "it": "Trova le frequenze di ogni nota della tua tonalità tra 25 e 130 Hz, converti gli Hz in note e cent e ascolta toni di riferimento per accordare kick e 808."},
         lead={"en": "Pick the key of the track. The chart shows where the root, third and fifth sit in the low register.", "it": "Scegli la tonalità del brano. La tabella mostra dove cadono fondamentale, terza e quinta nel registro basso."},
         short={"en": "Notes to frequencies, and the low fundamentals that fit your key.", "it": "Note in frequenze, e le fondamentali basse adatte alla tua tonalità."}),
    dict(id="filesize", js="filesize.js", mini={"en": "24/48  51.8 MB", "it": "24/48  51,8 MB"},
         path={"en": "/tools/audio-file-size-calculator", "it": "/it/strumenti/calcolatore-dimensione-file-audio"},
         name={"en": "Audio file size calculator", "it": "Calcolatore dimensione file audio"},
         h1={"en": "Audio file size and bitrate calculator", "it": "Calcolatore di dimensione e bitrate dei file audio"},
         title={"en": "Audio file size calculator: WAV, AIFF, FLAC, MP3 and bitrate | Angelo Pillon", "it": "Calcolatore dimensione file audio: WAV, AIFF, FLAC, MP3 e bitrate | Angelo Pillon"},
         description={"en": "Work out the size and bitrate of a WAV, AIFF, FLAC, MP3 or AAC file from sample rate, bit depth, channels and duration, and how much audio fits in a given space.",
                      "it": "Calcola dimensione e bitrate di un file WAV, AIFF, FLAC, MP3 o AAC da frequenza di campionamento, bit, canali e durata, e quanto audio entra in un certo spazio."},
         lead={"en": "Pick the format and the length: the size and the bitrate update as you type, next to the formats you are most likely to deliver.",
               "it": "Scegli formato e durata: dimensione e bitrate si aggiornano mentre scrivi, accanto ai formati che consegnerai più spesso."},
         short={"en": "Size and bitrate of WAV, FLAC, MP3 and AAC files, from format and length.", "it": "Dimensione e bitrate di file WAV, FLAC, MP3 e AAC, da formato e durata."}),
    dict(id="tone", js="tone.js", mini={"en": "440 Hz  A4", "it": "440 Hz  La4", "de": "440 Hz  A4"},
         path={"en": "/tools/tone-generator", "it": "/it/strumenti/generatore-di-toni", "de": "/de/tools/tongenerator"},
         name={"en": "Tone generator", "it": "Generatore di toni", "de": "Tongenerator"},
         h1={"en": "Online tone generator", "it": "Generatore di toni online", "de": "Tongenerator online"},
         title={"en": "Online tone generator: sine wave, sweep, pink and white noise | Angelo Pillon", "it": "Generatore di toni online: sinusoide, sweep e rumore rosa | Angelo Pillon",
                "de": "Tongenerator online: Sinus, Sweep, rosa und weißes Rauschen | Angelo Pillon"},
         description={"en": "Free online tone and frequency generator: sine, triangle, square and sawtooth from 20 Hz to 20 kHz, sweeps, pink and white noise, per channel, at a set level in dBFS.",
                      "it": "Generatore di toni e frequenze online, gratuito: sinusoide, triangolare, quadra e dente di sega da 20 Hz a 20 kHz, sweep, rumore rosa e bianco, per canale e a un livello preciso.",
                      "de": "Kostenloser Ton- und Frequenzgenerator online: Sinus, Dreieck, Rechteck und Sägezahn von 20 Hz bis 20 kHz, Sweeps, rosa und weißes Rauschen, pro Kanal und mit festem Pegel."},
         lead={"en": "Pick a waveform and a frequency and press play. The note, the period and the wavelength update as you move.",
               "it": "Scegli forma d’onda e frequenza e premi play. Nota, periodo e lunghezza d’onda si aggiornano mentre ti sposti.",
               "de": "Wähle Wellenform und Frequenz und drück Play. Note, Periode und Wellenlänge aktualisieren sich, während du die Frequenz änderst."},
         short={"en": "Sine, sweeps and pink noise from 20 Hz to 20 kHz, at a set level and per channel.", "it": "Sinusoide, sweep e rumore rosa da 20 Hz a 20 kHz, a un livello preciso e per canale.",
                "de": "Sinus, Sweeps und rosa Rauschen von 20 Hz bis 20 kHz, mit festem Pegel und pro Kanal."}),
    dict(id="speakers", js="speakers.js", mini={"en": "L · R · phase", "it": "SX · DX · fase", "de": "L · R · Phase"},
         path={"en": "/tools/speaker-headphone-test", "it": "/it/strumenti/test-casse-cuffie", "de": "/de/tools/lautsprecher-kopfhoerer-test"},
         name={"en": "Speaker and headphone test", "it": "Test di casse e cuffie", "de": "Lautsprecher- und Kopfhörertest"},
         h1={"en": "Speaker and headphone test", "it": "Test audio per casse e cuffie", "de": "Lautsprecher- und Kopfhörertest"},
         title={"en": "Speaker and headphone test: left/right, polarity, bass | Angelo Pillon", "it": "Test casse e cuffie online: destra/sinistra, polarità, bassi | Angelo Pillon",
                "de": "Lautsprecher- und Kopfhörertest: links/rechts, Polung, Bass | Angelo Pillon"},
         description={"en": "Check your speakers or headphones in a minute: left and right channels, polarity, how low the bass goes, how high the treble reaches, and a full 20 Hz to 20 kHz sweep.",
                      "it": "Controlla casse o cuffie in un minuto: canale sinistro e destro, polarità, fin dove scendono i bassi, fin dove arrivano gli alti e uno sweep completo da 20 Hz a 20 kHz.",
                      "de": "Prüfe Lautsprecher oder Kopfhörer in einer Minute: linker und rechter Kanal, Polung, wie tief der Bass reicht, wie hoch die Höhen gehen, und ein Sweep von 20 Hz bis 20 kHz."},
         lead={"en": "Before you trust a mix, check what you are listening on. Five short tests, with the volume low to start.",
               "it": "Prima di fidarti di un mix, controlla su cosa stai ascoltando. Cinque test brevi, partendo con il volume basso.",
               "de": "Bevor du einem Mix traust, prüf, worauf du hörst. Fünf kurze Tests, am Anfang mit leiser Lautstärke."},
         short={"en": "Left and right, polarity, bass and treble limits and a full sweep, for speakers and headphones.", "it": "Sinistra e destra, polarità, limiti di bassi e alti e uno sweep completo, per casse e cuffie.",
                "de": "Links und rechts, Polung, Grenzen von Bass und Höhen und ein voller Sweep, für Lautsprecher und Kopfhörer."}),
    dict(id="metronome", js="metronome.js", mini={"en": "120 BPM  4/4", "it": "120 BPM  4/4", "de": "120 BPM  4/4"},
         path={"en": "/tools/online-metronome", "it": "/it/strumenti/metronomo-online", "de": "/de/tools/metronom-online"},
         name={"en": "Metronome", "it": "Metronomo", "de": "Metronom"},
         h1={"en": "Online metronome with tap tempo", "it": "Metronomo online con tap tempo", "de": "Online-Metronom mit Tap Tempo"},
         title={"en": "Online metronome, free: tap tempo, accents and subdivisions | Angelo Pillon", "it": "Metronomo online gratis: tap tempo, accenti e suddivisioni | Angelo Pillon",
                "de": "Metronom online, kostenlos: Tap Tempo, Akzente, Triolen | Angelo Pillon"},
         description={"en": "A free online metronome with sample-accurate timing: 30 to 300 BPM, tap tempo, 1 to 12 beats per bar, accents, eighths, triplets and sixteenths. Works on a phone too.",
                      "it": "Metronomo online gratuito, preciso al campione: da 30 a 300 BPM, tap tempo, da 1 a 12 battiti per misura, accenti, ottavi, terzine e sedicesimi. Funziona anche da telefono.",
                      "de": "Kostenloses Online-Metronom mit samplegenauem Timing: 30 bis 300 BPM, Tap Tempo, 1 bis 12 Schläge pro Takt, Akzente, Achtel, Triolen und Sechzehntel. Läuft auch auf dem Handy."},
         lead={"en": "Set the tempo, or tap it, and press start. The click is scheduled on the audio clock, so it stays steady.",
               "it": "Imposta il tempo, o battilo, e premi start. Il click è programmato sul clock audio, quindi resta stabile.",
               "de": "Stell das Tempo ein oder tippe es und drück Start. Der Klick läuft über die Audio-Clock und bleibt deshalb stabil."},
         short={"en": "A steady click from 30 to 300 BPM, with tap tempo, accents and subdivisions.", "it": "Un click stabile da 30 a 300 BPM, con tap tempo, accenti e suddivisioni.",
                "de": "Ein stabiler Klick von 30 bis 300 BPM, mit Tap Tempo, Akzenten und Unterteilungen."}),
    dict(id="db", js="db.js", mini={"en": "−6 dB = ×0.5", "it": "−6 dB = ×0,5", "de": "−6 dB = ×0,5"},
         path={"en": "/tools/db-calculator", "it": "/it/strumenti/calcolatore-decibel", "de": "/de/tools/dezibel-rechner"},
         name={"en": "dB calculator", "it": "Calcolatore di decibel", "de": "Dezibel-Rechner"},
         h1={"en": "dB calculator for audio", "it": "Calcolatore di decibel per l’audio", "de": "Dezibel-Rechner für Audio"},
         title={"en": "dB calculator: decibels to ratio, adding levels, dBu and dBV | Angelo Pillon", "it": "Calcolatore decibel: rapporti, somma di livelli, dBu e dBV | Angelo Pillon",
                "de": "Dezibel-Rechner: dB in Faktor, Pegel addieren, dBu und dBV | Angelo Pillon"},
         description={"en": "Convert decibels to amplitude and power ratios, add levels in dB, convert between dBu, dBV and volts, and see how level drops with distance. Free, in your browser.",
                      "it": "Converti i decibel in rapporti di ampiezza e di potenza, somma livelli in dB, passa tra dBu, dBV e volt e calcola quanto scende il livello con la distanza. Gratis, nel browser.",
                      "de": "Rechne Dezibel in Amplituden- und Leistungsverhältnisse um, addiere Pegel in dB, wandle zwischen dBu, dBV und Volt und berechne den Pegelabfall mit der Entfernung. Kostenlos im Browser."},
         lead={"en": "Four small calculators for the decibel maths that comes up in every session. Type in any field and the others follow.",
               "it": "Quattro piccoli calcolatori per i conti in decibel che capitano in ogni sessione. Scrivi in un campo e gli altri seguono.",
               "de": "Vier kleine Rechner für die Dezibel-Mathematik, die in jeder Session vorkommt. Tipp in ein Feld und die anderen folgen."},
         short={"en": "Decibels to ratios, adding levels, dBu, dBV and volts, and level over distance.", "it": "Decibel e rapporti, somma di livelli, dBu, dBV e volt, e livello con la distanza.",
                "de": "Dezibel und Faktoren, Pegel addieren, dBu, dBV und Volt sowie Pegel über Entfernung."}),
    dict(id="notes", js="notes.js", mini={"en": "A4 440 Hz", "it": "La4 440 Hz", "de": "A4 440 Hz"},
         path={"en": "/tools/note-frequency-chart", "it": "/it/strumenti/tabella-frequenze-note", "de": "/de/tools/noten-frequenz-tabelle"},
         name={"en": "Note frequency chart", "it": "Tabella frequenze delle note", "de": "Noten-Frequenz-Tabelle"},
         h1={"en": "Note frequency chart and Hz to note converter", "it": "Tabella delle frequenze delle note, da Hz a nota", "de": "Frequenztabelle der Noten, Hz in Note umrechnen"},
         title={"en": "Note frequency chart: Hz to note and MIDI converter | Angelo Pillon", "it": "Tabella frequenze delle note: convertitore da Hz a nota e MIDI | Angelo Pillon",
                "de": "Frequenztabelle der Noten: Hz in Note und MIDI umrechnen | Angelo Pillon"},
         description={"en": "The frequency of every note from C0 to B8, with MIDI numbers, an Hz to note converter with cents, and any tuning reference from 432 to 444 Hz. Click a note to hear it.",
                      "it": "La frequenza di ogni nota da Do0 a Si8, con i numeri MIDI, un convertitore da Hz a nota con i cent e qualsiasi diapason di riferimento da 432 a 444 Hz. Clicca una nota per ascoltarla.",
                      "de": "Die Frequenz jeder Note von C0 bis H8 (international B8), mit MIDI-Nummern, einem Umrechner von Hz in Note mit Cent und jedem Kammerton von 432 bis 444 Hz. Klick auf eine Note, um sie zu hören."},
         lead={"en": "Every note and its frequency, in one table. Convert a frequency to the nearest note, or a note to hertz.",
               "it": "Tutte le note con la loro frequenza, in una tabella. Converti una frequenza nella nota più vicina, o una nota in hertz.",
               "de": "Jede Note mit ihrer Frequenz, in einer Tabelle. Rechne eine Frequenz in die nächste Note um oder eine Note in Hertz."},
         short={"en": "The frequency of every note from C0 to B8, with an Hz to note converter.", "it": "La frequenza di ogni nota da Do0 a Si8, con un convertitore da Hz a nota.",
                "de": "Die Frequenz jeder Note von C0 bis B8, mit einem Umrechner von Hz in Note."}),
]

# German versions of the first ten tools (December 2026). Note names stay international, as DAWs and DJ software show them.
DE = {
    "meter": dict(mini="−14,0 LUFS", path="/de/tools/lufs-meter", name="LUFS-Meter", h1="LUFS-Meter online",
                  title="LUFS-Meter online, kostenlos: Lautheit, True Peak, LRA | Angelo Pillon",
                  description="Miss integrierte, Short-Term- und Momentary-LUFS, True Peak mit Oversampling, LRA, Tonart und Tempo direkt im Browser. Sieh, wie Spotify, Apple Music und YouTube deinen Master abspielen.",
                  lead="Die vollständige Messung nach ITU-R BS.1770-4, dazu Tonart, Tempo und eine Vorschau für jede Plattform. Zieh deinen Master hierher: Nichts verlässt deinen Computer.",
                  short="Integrierte, Short-Term- und Momentary-Lautheit, True Peak, Range, Tonart und Tempo."),
    "keybpm": dict(mini="8A  124 BPM", path="/de/tools/tonart-bpm-finder", name="Tonart- und BPM-Finder", h1="Tonart und BPM eines Songs ermitteln",
                   title="Tonart und BPM eines Songs ermitteln, online und kostenlos | Angelo Pillon",
                   description="Finde Tonart, Camelot-Code und BPM jedes Songs aus einer Audiodatei, kostenlos und im Browser. Mit Zuverlässigkeit, Paralleltonart und halbem oder doppeltem Tempo.",
                   lead="Zieh einen Track hierher und du bekommst Tonart, Camelot-Code und Tempo. Die Analyse läuft auf deinem Computer; nichts wird hochgeladen.",
                   short="Tonart, Camelot-Code und Tempo jedes Tracks, direkt aus der Datei."),
    "stereo": dict(mini="+0,82 Korr.", path="/de/tools/stereo-phasen-analysator", name="Stereo- und Phasenanalysator", h1="Stereo- und Phasenanalysator",
                   title="Stereo- und Phasenanalysator: Korrelation, Monokompatibilität | Angelo Pillon",
                   description="Prüfe Phasenkorrelation, Stereobreite, Balance und Monokompatibilität eines Mixes oder Masters, insgesamt und pro Frequenzband, mit Live-Vektorskop und Mono-Schalter.",
                   lead="Wie breit dein Mix wirklich ist, wo er in Mono zerfällt und ob der Bass für eine Clubanlage sicher ist.",
                   short="Korrelation, Verhältnis von Mitte und Seite und Monokompatibilität, insgesamt und pro Band."),
    "ab": dict(mini="B −1,6 dB", path="/de/tools/ab-referenz-player", name="A/B-Referenzplayer", h1="A/B-Vergleich mit einem Referenztrack",
               title="A/B-Referenzplayer: Vergleich bei gleicher Lautheit | Angelo Pillon",
               description="Vergleiche deinen Mix mit einem Referenztrack bei gleicher Lautheit und wechsle ohne Pause zwischen beiden. Mit Blindmodus. Läuft in deinem Browser.",
               lead="Lauter klingt immer besser, deshalb ist ein Vergleich nur bei gleicher Lautheit fair. Lade zwei Tracks und wechsle ohne Lücke.",
               short="Dein Track gegen eine Referenz, bei gleicher Lautheit, ohne Lücke umgeschaltet."),
    "delay": dict(mini="124 BPM 484 ms", path="/de/tools/delay-hall-rechner", name="Delay- und Hallrechner", h1="Delay- und Hallzeiten berechnen",
                  title="BPM in ms umrechnen: Delay- und Hallrechner mit Tap Tempo | Angelo Pillon",
                  description="Rechne BPM in Delay-Zeiten in Millisekunden um, für gerade, punktierte und triolische Noten, mit Pre-Delay und Decay für den Hall, Kompressor-Release und Tap Tempo.",
                  lead="Gib das Tempo ein oder tippe es. Jeder Wert steht in Millisekunden da und lässt sich mit einem Klick kopieren.",
                  short="Tempo tippen und Delay-Zeiten, Pre-Delay und Decay in Millisekunden erhalten."),
    "streaming": dict(mini="Spotify −4,9 dB", path="/de/tools/streaming-lautheit-rechner", name="Streaming-Lautheitsrechner", h1="Lautheitsrechner für Streaming",
                      title="Streaming-Lautheitsrechner: Spotify, Apple Music, YouTube | Angelo Pillon",
                      description="Gib integrierte LUFS und True Peak ein oder miss eine Datei und sieh, um wie viel Spotify, Apple Music, YouTube, Tidal, Amazon Music und Deezer deinen Master lauter oder leiser stellen.",
                      lead="Die Normalisierung entscheidet, wie laut dein Master wirklich spielt. Hier siehst du den Gain jeder Plattform und was mit den Peaks passiert.",
                      short="Um wie viel jede Plattform deinen Master leiser stellt und was mit den Peaks passiert."),
    "camelot": dict(mini="8A 7A 9A 8B", path="/de/tools/camelot-rad", name="Camelot-Rad", h1="Interaktives Camelot-Rad",
                    title="Camelot-Rad (Camelot Wheel) interaktiv: harmonisches Mixen | Angelo Pillon",
                    description="Wähle eine Tonart oder einen Camelot-Code und sieh alle kompatiblen Tonarten für harmonisches Mixen: benachbart, parallel, Energy Boost und Halbtonwechsel.",
                    lead="Wähle eine Tonart auf dem Rad. Die kompatiblen leuchten auf, mit der Art des Wechsels.",
                    short="Kompatible Tonarten für harmonisches Mixen, aus jeder Tonart oder jedem Camelot-Code."),
    "royalties": dict(mini="100k  $400", path="/de/tools/streaming-einnahmen-rechner", name="Streaming-Einnahmen-Rechner", h1="Rechner für Streaming-Einnahmen",
                      title="Streaming-Einnahmen-Rechner: Was zahlt Spotify pro Stream? | Angelo Pillon",
                      description="Schätze, was deine Streams bei Spotify, Apple Music, YouTube Music, Amazon Music, Tidal und Deezer einbringen und wie viele Streams du für einen Zielbetrag brauchst.",
                      lead="Trag deine Streams pro Plattform ein und sieh eine Schätzung der Einnahmen aus der Aufnahme, vor und nach dem Anteil von Vertrieb oder Label.",
                      short="Was deine Streams auf jeder Plattform einbringen und wie viele du für einen Zielbetrag brauchst."),
    "tuning": dict(mini="F1 43,7 Hz", path="/de/tools/kick-808-stimmen", name="Kick und 808 stimmen", h1="Kick und 808 stimmen: Noten und Frequenzen",
                   title="Kick und 808 stimmen: Noten und Frequenzen pro Tonart | Angelo Pillon",
                   description="Finde die Frequenzen aller Töne deiner Tonart zwischen 25 und 130 Hz, rechne Hz in Noten und Cent um und höre Referenztöne, um Kick und 808 zu stimmen.",
                   lead="Wähle die Tonart des Tracks. Die Tabelle zeigt, wo Grundton, Terz und Quinte im tiefen Register liegen.",
                   short="Noten in Frequenzen und die tiefen Grundtöne, die zu deiner Tonart passen."),
    "filesize": dict(mini="24/48  51,8 MB", path="/de/tools/audio-dateigroesse-rechner", name="Audio-Dateigrößen-Rechner", h1="Dateigröße und Bitrate von Audiodateien berechnen",
                     title="Audio-Dateigröße berechnen: WAV, AIFF, FLAC, MP3 und Bitrate | Angelo Pillon",
                     description="Berechne Größe und Bitrate einer WAV-, AIFF-, FLAC-, MP3- oder AAC-Datei aus Samplerate, Bittiefe, Kanälen und Dauer, und wie viel Audio auf einen bestimmten Speicherplatz passt.",
                     lead="Wähle Format und Länge: Größe und Bitrate aktualisieren sich beim Tippen, neben den Formaten, die du am häufigsten lieferst.",
                     short="Größe und Bitrate von WAV-, FLAC-, MP3- und AAC-Dateien, aus Format und Länge."),
}
for _t in TOOLS:
    for _k, _v in DE.get(_t["id"], {}).items():
        _t[_k]["de"] = _v

# The five tools that make or calculate rather than measure a track close with a line of their own before the contact button
CTA_OWN = ("tone", "speakers", "metronome", "db", "notes")
CTA_TEXT = {
    "en": "Want a trained pair of ears on your track? Mixing and mastering is the job I do every day.",
    "it": "Vuoi un orecchio allenato sul tuo brano? Mix e mastering sono il lavoro che faccio ogni giorno.",
    "de": "Du willst geschulte Ohren für deinen Track? Mixing und Mastering sind meine tägliche Arbeit.",
}

# Tools shown under each tool page, closest in use first
RELATED = {
    "meter": ["streaming", "ab", "stereo"], "keybpm": ["camelot", "delay", "tuning"], "stereo": ["meter", "ab", "speakers"], "ab": ["meter", "stereo", "streaming"],
    "delay": ["metronome", "keybpm", "notes"], "streaming": ["meter", "royalties", "ab"], "camelot": ["keybpm", "tuning", "notes"], "royalties": ["streaming", "filesize", "meter"],
    "tuning": ["notes", "tone", "keybpm"], "filesize": ["royalties", "meter", "streaming"], "tone": ["speakers", "notes", "tuning"], "speakers": ["tone", "stereo", "ab"],
    "metronome": ["delay", "keybpm", "notes"], "db": ["meter", "tone", "streaming"], "notes": ["tuning", "tone", "camelot"],
}

L = {"en": {}, "it": {}, "de": {}}
L["en"]["meter"] = dict(
    target="Target", integrated="Integrated", stmax="Short-term max", mmax="Momentary max", tp="True peak", sp="Sample peak", corr="Correlation", tempo="Tempo", key="Key",
    width="Width (S/M)", duration="Duration", loudest="Loudest at", plr="PLR",
    vQuiet="Too quiet to gate an integrated loudness.", vOn="Integrated loudness is on your {t} LUFS target.", vOver="{d} LU louder than your {t} LUFS target.", vUnder="{d} LU quieter than your {t} LUFS target.",
    tpOver="True peak {tp} dBTP will clip after lossy encoding.", tpEdge="True peak {tp} dBTP is at the edge of the −0.3 to −0.2 dBTP ceiling.", tpOk="True peak {tp} dBTP is safe.",
    plrDense="very dense", plrLoud="dense", plrBal="balanced", plrDyn="dynamic",
    cClip="Clipping", cClipYes="{n} runs of samples at full scale", cTp="True peak ceiling", cTpOver="Above −0.1 dBTP: lower the limiter ceiling", cTpEdge="Between −0.35 and −0.1 dBTP", cTpOk="Below −0.35 dBTP",
    cPlr="Peak to loudness", cPhase="Phase", cPhaseBad="Negative correlation: parts cancel in mono", cPhaseWide="Very wide: check in mono", cPhaseOk="Healthy",
    cMono="Dual mono", cMonoYes="Left and right are identical", cDc="DC offset", cFloor="Quietest passages", cLoud="Loudest moment", cKey="Key estimate",
    conf_High="high confidence", conf_Medium="medium confidence", conf_Low="low confidence",
    refDone="Reference measured: {name}", needMain="Measure your own track first.", reportCopied="Report copied", measuredWith="Measured with",
    t_stream="Streaming −14", t_apple="Apple −16", t_club="Club −9", t_custom="Custom", copy_report="Copy report",
    h_timeline="Short-term loudness", h_wave="Waveform", h_platforms="How platforms will play it", h_checks="Checks", h_compare="Compare with a reference",
    th_platform="Platform", th_ref="Reference", th_gain="Gain", th_peak="Peak after", th_note="Note", th_metric="Measure", th_yours="Your track", th_refcol="Reference", th_diff="Difference",
    drop_ref="Drop a reference track to compare it with yours.", tempo_unit="BPM",
)
L["it"]["meter"] = dict(
    target="Target", integrated="Integrato", stmax="Short-term max", mmax="Momentary max", tp="True peak", sp="Picco campione", corr="Correlazione", tempo="Tempo", key="Tonalità",
    width="Ampiezza (S/M)", duration="Durata", loudest="Punto più forte", plr="PLR",
    vQuiet="Troppo basso per calcolare una loudness integrata.", vOn="La loudness integrata è sul tuo target di {t} LUFS.", vOver="{d} LU più forte del tuo target di {t} LUFS.", vUnder="{d} LU più basso del tuo target di {t} LUFS.",
    tpOver="Un true peak di {tp} dBTP andrà in clipping dopo la codifica.", tpEdge="Un true peak di {tp} dBTP è al limite del tetto −0,3/−0,2 dBTP.", tpOk="True peak {tp} dBTP: sicuro.",
    plrDense="molto denso", plrLoud="denso", plrBal="equilibrato", plrDyn="dinamico",
    cClip="Clipping", cClipYes="{n} gruppi di campioni a fondo scala", cTp="Tetto di true peak", cTpOver="Sopra −0,1 dBTP: abbassa il ceiling del limiter", cTpEdge="Tra −0,35 e −0,1 dBTP", cTpOk="Sotto −0,35 dBTP",
    cPlr="Picco su loudness", cPhase="Fase", cPhaseBad="Correlazione negativa: in mono alcune parti si cancellano", cPhaseWide="Molto largo: controlla in mono", cPhaseOk="Sana",
    cMono="Dual mono", cMonoYes="Sinistro e destro sono identici", cDc="Offset DC", cFloor="Passaggi più bassi", cLoud="Momento più forte", cKey="Stima della tonalità",
    conf_High="affidabilità alta", conf_Medium="affidabilità media", conf_Low="affidabilità bassa",
    refDone="Reference misurata: {name}", needMain="Prima misura il tuo brano.", reportCopied="Report copiato", measuredWith="Misurato con",
    t_stream="Streaming −14", t_apple="Apple −16", t_club="Club −9", t_custom="Altro", copy_report="Copia il report",
    h_timeline="Loudness short-term", h_wave="Forma d’onda", h_platforms="Come lo riprodurranno le piattaforme", h_checks="Controlli", h_compare="Confronta con una reference",
    th_platform="Piattaforma", th_ref="Riferimento", th_gain="Guadagno", th_peak="Picco dopo", th_note="Nota", th_metric="Misura", th_yours="Il tuo brano", th_refcol="Reference", th_diff="Differenza",
    drop_ref="Trascina un brano di riferimento per confrontarlo con il tuo.", tempo_unit="BPM",
)
L["en"]["stereo"] = dict(
    r_corr="Average correlation", r_cmin="Lowest correlation", r_neg="Time below zero", r_bal="Balance", r_width="Width (S/M)", r_mono="Mono fold-down",
    band0="Sub", band1="Bass", band2="Low mids", band3="Mids", band4="Presence", band5="Air",
    th_band="Band", th_corr="Correlation", th_width="Width", th_share="Energy", h_bands="Per band", h_tl="Correlation over time", h_scope="Vectorscope, loudest 8 seconds", h_notes="What it means", h_live="Listen",
    nMonoFile="The file is mono or dual mono: there is no stereo image to check.", nLowWide="The low end is wide: below 200 Hz it should be close to mono for vinyl and club systems.",
    nNeg="{p}% of the track has negative correlation: those parts lose level or disappear in mono.", nMonoLoss="Summed to mono the track drops {d} LU: more than the 3 LU of fully uncorrelated material.",
    nBal="The {s} channel is {d} dB louder.", left="left", right="right", nOk="The stereo field is healthy: good correlation, a mono-safe low end and a centred balance.",
    m_stereo="Stereo", m_mono="Mono", m_side="Side", live_corr="Live correlation",
)
L["it"]["stereo"] = dict(
    r_corr="Correlazione media", r_cmin="Correlazione minima", r_neg="Tempo sotto lo zero", r_bal="Bilanciamento", r_width="Ampiezza (S/M)", r_mono="Somma in mono",
    band0="Sub", band1="Bassi", band2="Medio-bassi", band3="Medi", band4="Presenza", band5="Aria",
    th_band="Banda", th_corr="Correlazione", th_width="Ampiezza", th_share="Energia", h_bands="Per banda", h_tl="Correlazione nel tempo", h_scope="Vettorscopio, gli 8 secondi più forti", h_notes="Cosa significa", h_live="Ascolta",
    nMonoFile="Il file è mono o dual mono: non c’è un’immagine stereo da controllare.", nLowWide="Le basse sono larghe: sotto i 200 Hz dovrebbero essere quasi mono, per vinile e impianti da club.",
    nNeg="Il {p}% del brano ha correlazione negativa: quelle parti perdono livello o spariscono in mono.", nMonoLoss="Sommato in mono il brano perde {d} LU: più dei 3 LU di un materiale del tutto scorrelato.",
    nBal="Il canale {s} è più forte di {d} dB.", left="sinistro", right="destro", nOk="Il campo stereo è sano: buona correlazione, basse sicure in mono e bilanciamento al centro.",
    m_stereo="Stereo", m_mono="Mono", m_side="Side", live_corr="Correlazione live",
)
L["en"]["ab"] = dict(
    a="A, your track", b="B, reference", empty="No track loaded", applied="matched by {g}", hidden="Hidden for blind listening", ready="Ready. Press play, then switch with A, B or X.",
    addOther="Loaded. Add the other track.", match="Match loudness", blind="Blind mode", reveal="Reveal", revealed="1 was {one}, 2 was {two}.",
    keys="Keys: space plays and pauses, A and B select, X switches.",
)
L["it"]["ab"] = dict(
    a="A, il tuo brano", b="B, la reference", empty="Nessun brano caricato", applied="allineato di {g}", hidden="Nascosto per l’ascolto alla cieca", ready="Pronto. Premi play e cambia con A, B o X.",
    addOther="Caricato. Aggiungi l’altro brano.", match="Pari loudness", blind="Alla cieca", reveal="Svela", revealed="1 era {one}, 2 era {two}.",
    keys="Tasti: spazio avvia e ferma, A e B selezionano, X scambia.",
)
L["en"]["delay"] = dict(
    bpm="Tempo (BPM)", tap="Tap tempo", tapMore="Keep tapping", taps="{n} taps", half="Half", double="Double", note="Note", straight="Straight", dotted="Dotted", triplet="Triplet", rate="LFO rate",
    h_delay="Delay times", h_reverb="Reverb", h_dyn="Dynamics", pre="Pre-delay", decay="Decay", total="Total", range_from="From", range_to="To",
    rvTight="Tight", rvSmall="Small room", rvMedium="Medium hall", rvLarge="Large hall", dynComp="Compressor release", dynSide="Sidechain duck", dynGate="Gate hold",
    copiedMs="Copied {v}", click_copy="Click a value to copy it.", space_tap="Space bar also taps.",
)
L["it"]["delay"] = dict(
    bpm="Tempo (BPM)", tap="Tap tempo", tapMore="Continua a battere", taps="{n} battute", half="Metà", double="Doppio", note="Nota", straight="Normale", dotted="Puntata", triplet="Terzina", rate="Velocità LFO",
    h_delay="Tempi di delay", h_reverb="Riverbero", h_dyn="Dinamica", pre="Pre-delay", decay="Decadimento", total="Totale", range_from="Da", range_to="A",
    rvTight="Stretto", rvSmall="Stanza piccola", rvMedium="Sala media", rvLarge="Sala grande", dynComp="Release del compressore", dynSide="Ducking del sidechain", dynGate="Hold del gate",
    copiedMs="Copiato {v}", click_copy="Fai clic su un valore per copiarlo.", space_tap="Anche la barra spaziatrice batte il tempo.",
)
L["en"]["tuning"] = dict(
    root_l="Key", mode_l="Mode", minor="minor", major="major", a4="A4 reference (Hz)", vol="Tone volume", note="Note", freq="Frequency", role="Role",
    root="Root", fifth="Fifth", third="Third", play="Play", h_chart="Low notes in this key", h_conv="Hz to note", hz="Frequency (Hz)", inTune="in tune", cents="cents",
    warn="Reference tones are pure sines in the sub range: start with the volume low, especially on headphones.",
)
L["it"]["tuning"] = dict(
    root_l="Tonalità", mode_l="Modo", minor="minore", major="maggiore", a4="Riferimento La4 (Hz)", vol="Volume del tono", note="Nota", freq="Frequenza", role="Ruolo",
    root="Fondamentale", fifth="Quinta", third="Terza", play="Ascolta", h_chart="Note basse in questa tonalità", h_conv="Da Hz a nota", hz="Frequenza (Hz)", inTune="intonata", cents="cent",
    warn="I toni di riferimento sono sinusoidi pure nella zona sub: parti con il volume basso, soprattutto in cuffia.",
)
L["en"]["streaming"] = dict(
    i="Integrated loudness (LUFS)", tp="True peak (dBTP)", th_platform="Platform", th_ref="Reference", th_gain="Gain", th_out="Plays at", th_peak="Peak after", th_note="Note",
    sDown="On Spotify this master plays {g} dB quieter than you made it.", sUp="On Spotify this master can be raised by about {g} dB.", sOn="On Spotify this master plays at the level you made it.",
    tpOver="True peak above −0.1 dBTP: lossy encoding will clip. Lower the limiter ceiling.", tpEdge="True peak at the edge: −0.3 to −0.2 dBTP from a proper true peak limiter is the safe ceiling.",
    tpLow="True peak well below −1 dBTP: there is level left on the table.", tpOk="True peak is in a safe range.", measure="Or measure a file",
)
L["it"]["streaming"] = dict(
    i="Loudness integrata (LUFS)", tp="True peak (dBTP)", th_platform="Piattaforma", th_ref="Riferimento", th_gain="Guadagno", th_out="Suona a", th_peak="Picco dopo", th_note="Nota",
    sDown="Su Spotify questo master suona {g} dB più basso di come l’hai fatto.", sUp="Su Spotify questo master può essere alzato di circa {g} dB.", sOn="Su Spotify questo master suona al livello a cui l’hai fatto.",
    tpOver="True peak sopra −0,1 dBTP: la codifica lossy andrà in clipping. Abbassa il ceiling del limiter.", tpEdge="True peak al limite: −0,3/−0,2 dBTP con un buon limiter true peak è il tetto sicuro.",
    tpLow="True peak molto sotto −1 dBTP: stai lasciando livello sul tavolo.", tpOk="Il true peak è in una zona sicura.", measure="Oppure misura un file",
)
L["en"]["camelot"] = dict(
    pick="Key", minor="minor", major="major", th_code="Code", th_key="Key", th_move="Move",
    k_same="Same key", k_adj="One step: the safest mix", k_rel="Relative major or minor: change of mood", k_boost="Two steps up: energy boost", k_semi="Up a semitone: dramatic lift",
)
L["it"]["camelot"] = dict(
    pick="Tonalità", minor="minore", major="maggiore", th_code="Codice", th_key="Tonalità", th_move="Passaggio",
    k_same="Stessa tonalità", k_adj="Un passo: il mix più sicuro", k_rel="Relativa maggiore o minore: cambio d’atmosfera", k_boost="Due passi in su: energy boost", k_semi="Un semitono in su: salto drammatico",
)
L["en"]["keybpm"] = dict(
    key="Key", cam="Camelot", tempo="Tempo", rel="Relative key", conf="Confidence", maj="major", min="minor",
    notes_maj=["C", "D♭", "D", "E♭", "E", "F", "F♯", "G", "A♭", "A", "B♭", "B"], notes_min=["C", "C♯", "D", "E♭", "E", "F", "F♯", "G", "G♯", "A", "B♭", "B"],
    halfdouble="Half time {h} · double time {d}", compat="Mixes well with", open_wheel="Open on the Camelot wheel", open_delay="Delay times at this tempo",
    noTempo="No steady pulse", tooShort="Under 15 seconds: too short to estimate the tempo.", empty="Drop a track to see its key and tempo.",
    conf_High="high", conf_Medium="medium", conf_Low="low", copyAll="Copy key and BPM", lowNote="Low confidence: check the key by ear against the bass line.",
)
L["it"]["keybpm"] = dict(
    key="Tonalità", cam="Camelot", tempo="Tempo", rel="Relativa", conf="Affidabilità", maj="maggiore", min="minore",
    notes_maj=["Do", "Re♭", "Re", "Mi♭", "Mi", "Fa", "Fa♯", "Sol", "La♭", "La", "Si♭", "Si"], notes_min=["Do", "Do♯", "Re", "Mi♭", "Mi", "Fa", "Fa♯", "Sol", "Sol♯", "La", "Si♭", "Si"],
    halfdouble="Metà {h} · doppio {d}", compat="Si mixa bene con", open_wheel="Apri sulla ruota di Camelot", open_delay="Tempi di delay a questo BPM",
    noTempo="Nessun battito stabile", tooShort="Meno di 15 secondi: troppo corto per stimare il tempo.", empty="Trascina un brano per vedere tonalità e BPM.",
    conf_High="alta", conf_Medium="media", conf_Low="bassa", copyAll="Copia tonalità e BPM", lowNote="Affidabilità bassa: verifica la tonalità a orecchio sul basso.",
)
L["en"]["royalties"] = dict(
    th_platform="Platform", th_rate="Per 1,000 streams ($)", th_streams="Streams", th_earn="Estimate",
    share="Distributor or label share (%)", single="These are the streams of one track in the last 12 months (applies Spotify’s 1,000-stream minimum)",
    total="Total streams", gross="Gross royalties", yours="Your share", avg="Average per 1,000", perStream="Per stream",
    target="Target ($)", needSpotify="On Spotify alone", needMix="With your platform mix", streamsUnit="streams",
    threshold="Under 1,000 Spotify streams in 12 months a track earns no recording royalties on Spotify.", reset="Typical split for 100,000 streams", clearBtn="Clear",
    summary="{s} streams earn about {g} in recording royalties: {y} for you after a {p}% share.", summaryAll="{s} streams earn about {g} in recording royalties.",
    h_target="How many streams for a target", h_table="Streams and rates by platform",
)
L["it"]["royalties"] = dict(
    th_platform="Piattaforma", th_rate="Ogni 1.000 stream ($)", th_streams="Stream", th_earn="Stima",
    share="Quota di distributore o etichetta (%)", single="Sono gli stream di un solo brano negli ultimi 12 mesi (applica il minimo di 1.000 stream di Spotify)",
    total="Stream totali", gross="Diritti lordi", yours="La tua parte", avg="Media ogni 1.000", perStream="Per stream",
    target="Obiettivo ($)", needSpotify="Solo su Spotify", needMix="Con il tuo mix di piattaforme", streamsUnit="stream",
    threshold="Sotto i 1.000 stream in 12 mesi un brano non riceve diritti sulla registrazione da Spotify.", reset="Ripartizione tipica di 100.000 stream", clearBtn="Azzera",
    summary="{s} stream rendono circa {g} di diritti sulla registrazione: {y} per te dopo una quota del {p}%.", summaryAll="{s} stream rendono circa {g} di diritti sulla registrazione.",
    h_target="Quanti stream per arrivare a una cifra", h_table="Stream e tariffe per piattaforma",
)
L["en"]["filesize"] = dict(
    dec=".", fmt="Format", pcm="WAV / AIFF (uncompressed)", flac="FLAC (lossless)", mp3="MP3", aac="AAC / M4A", sr="Sample rate", bits="Bit depth", f32="32-bit float",
    ch="Channels", mono="Mono", stereo="Stereo", s51="5.1", s71="7.1", br="Bitrate", dur="Duration", min="min", sec="s",
    size="File size", bitrate="Bitrate", perMin="Per minute", win="Shown by Windows as {v}", flacRange="FLAC usually lands between {a} and {b}, depending on the material.",
    over4="Over the 4 GB limit of a standard WAV file: use RF64 or BWF64, or split the file.", h_cmp="The same length in other formats", th_fmt="Format", th_size="Size", th_br="Bitrate",
    h_fit="How much fits", space="Space (GB)", fits="{m} of audio in this format.", cd="Audio CD: 74 to 80 minutes at 16-bit / 44.1 kHz, about 700 MB.",
)
L["it"]["filesize"] = dict(
    dec=",", fmt="Formato", pcm="WAV / AIFF (non compresso)", flac="FLAC (lossless)", mp3="MP3", aac="AAC / M4A", sr="Frequenza di campionamento", bits="Risoluzione", f32="32 bit float",
    ch="Canali", mono="Mono", stereo="Stereo", s51="5.1", s71="7.1", br="Bitrate", dur="Durata", min="min", sec="s",
    size="Dimensione del file", bitrate="Bitrate", perMin="Al minuto", win="Windows lo mostra come {v}", flacRange="Un FLAC di solito sta tra {a} e {b}, a seconda del materiale.",
    over4="Oltre il limite di 4 GB di un WAV standard: usa RF64 o BWF64, o dividi il file.", h_cmp="La stessa durata in altri formati", th_fmt="Formato", th_size="Dimensione", th_br="Bitrate",
    h_fit="Quanto ci sta", space="Spazio (GB)", fits="{m} di audio in questo formato.", cd="CD audio: da 74 a 80 minuti a 16 bit / 44,1 kHz, circa 700 MB.",
)
# ---------------------------------------------------------------- German interface strings for the first ten tools
L["de"]["meter"] = dict(
    target="Ziel", integrated="Integriert", stmax="Short-Term max", mmax="Momentary max", tp="True Peak", sp="Sample Peak", corr="Korrelation", tempo="Tempo", key="Tonart",
    width="Breite (S/M)", duration="Dauer", loudest="Lauteste Stelle", plr="PLR",
    vQuiet="Zu leise, um eine integrierte Lautheit zu berechnen.", vOn="Die integrierte Lautheit liegt auf deinem Ziel von {t} LUFS.", vOver="{d} LU lauter als dein Ziel von {t} LUFS.", vUnder="{d} LU leiser als dein Ziel von {t} LUFS.",
    tpOver="Ein True Peak von {tp} dBTP clippt nach dem verlustbehafteten Encoding.", tpEdge="Ein True Peak von {tp} dBTP liegt an der Grenze der Decke von −0,3 bis −0,2 dBTP.", tpOk="True Peak {tp} dBTP: sicher.",
    plrDense="sehr dicht", plrLoud="dicht", plrBal="ausgewogen", plrDyn="dynamisch",
    cClip="Clipping", cClipYes="{n} Folgen von Samples auf Vollaussteuerung", cTp="True-Peak-Decke", cTpOver="Über −0,1 dBTP: Ceiling des Limiters senken", cTpEdge="Zwischen −0,35 und −0,1 dBTP", cTpOk="Unter −0,35 dBTP",
    cPlr="Peak zu Lautheit", cPhase="Phase", cPhaseBad="Negative Korrelation: Teile löschen sich in Mono aus", cPhaseWide="Sehr breit: in Mono prüfen", cPhaseOk="Gesund",
    cMono="Dual Mono", cMonoYes="Links und rechts sind identisch", cDc="DC-Offset", cFloor="Leiseste Passagen", cLoud="Lautester Moment", cKey="Geschätzte Tonart",
    conf_High="hohe Zuverlässigkeit", conf_Medium="mittlere Zuverlässigkeit", conf_Low="geringe Zuverlässigkeit",
    refDone="Referenz gemessen: {name}", needMain="Miss zuerst deinen eigenen Track.", reportCopied="Bericht kopiert", measuredWith="Gemessen mit",
    t_stream="Streaming −14", t_apple="Apple −16", t_club="Club −9", t_custom="Eigener Wert", copy_report="Bericht kopieren",
    h_timeline="Short-Term-Lautheit", h_wave="Wellenform", h_platforms="So spielen es die Plattformen ab", h_checks="Prüfungen", h_compare="Mit einer Referenz vergleichen",
    th_platform="Plattform", th_ref="Referenz", th_gain="Gain", th_peak="Peak danach", th_note="Hinweis", th_metric="Messwert", th_yours="Dein Track", th_refcol="Referenz", th_diff="Differenz",
    drop_ref="Zieh einen Referenztrack hierher, um ihn mit deinem zu vergleichen.", tempo_unit="BPM",
)
L["de"]["stereo"] = dict(
    r_corr="Mittlere Korrelation", r_cmin="Niedrigste Korrelation", r_neg="Zeit unter null", r_bal="Balance", r_width="Breite (S/M)", r_mono="Mono-Summe",
    band0="Sub", band1="Bass", band2="Tiefmitten", band3="Mitten", band4="Präsenz", band5="Air",
    th_band="Band", th_corr="Korrelation", th_width="Breite", th_share="Energie", h_bands="Pro Band", h_tl="Korrelation über die Zeit", h_scope="Vektorskop, die lautesten 8 Sekunden", h_notes="Was das bedeutet", h_live="Anhören",
    nMonoFile="Die Datei ist Mono oder Dual Mono: Es gibt kein Stereobild zu prüfen.", nLowWide="Der Bass ist breit: Unter 200 Hz sollte er fast mono sein, für Vinyl und Clubanlagen.",
    nNeg="{p}% des Tracks haben eine negative Korrelation: Diese Stellen verlieren in Mono Pegel oder verschwinden.", nMonoLoss="In Mono summiert verliert der Track {d} LU: mehr als die 3 LU von völlig unkorreliertem Material.",
    nBal="Der {s} Kanal ist {d} dB lauter.", left="linke", right="rechte", nOk="Das Stereofeld ist gesund: gute Korrelation, ein monosicherer Bass und eine zentrierte Balance.",
    m_stereo="Stereo", m_mono="Mono", m_side="Side", live_corr="Live-Korrelation",
)
L["de"]["ab"] = dict(
    a="A, dein Track", b="B, die Referenz", empty="Kein Track geladen", applied="angeglichen um {g}", hidden="Für den Blindtest verborgen", ready="Bereit. Drück Play und wechsle mit A, B oder X.",
    addOther="Geladen. Füge den anderen Track hinzu.", match="Lautheit angleichen", blind="Blindmodus", reveal="Auflösen", revealed="1 war {one}, 2 war {two}.",
    keys="Tasten: Die Leertaste startet und pausiert, A und B wählen aus, X wechselt.",
)
L["de"]["delay"] = dict(
    bpm="Tempo (BPM)", tap="Tap Tempo", tapMore="Weiter tippen", taps="{n} Taps", half="Halb", double="Doppelt", note="Note", straight="Gerade", dotted="Punktiert", triplet="Triole", rate="LFO-Rate",
    h_delay="Delay-Zeiten", h_reverb="Hall", h_dyn="Dynamik", pre="Pre-Delay", decay="Decay", total="Gesamt", range_from="Von", range_to="Bis",
    rvTight="Kurz", rvSmall="Kleiner Raum", rvMedium="Mittlerer Saal", rvLarge="Großer Saal", dynComp="Kompressor-Release", dynSide="Sidechain-Ducking", dynGate="Gate-Hold",
    copiedMs="{v} kopiert", click_copy="Klick auf einen Wert, um ihn zu kopieren.", space_tap="Auch die Leertaste tippt das Tempo.",
)
L["de"]["tuning"] = dict(
    root_l="Tonart", mode_l="Tongeschlecht", minor="Moll", major="Dur", a4="Kammerton A4 (Hz)", vol="Lautstärke des Tons", note="Note", freq="Frequenz", role="Rolle",
    root="Grundton", fifth="Quinte", third="Terz", play="Anhören", h_chart="Tiefe Töne in dieser Tonart", h_conv="Hz in Note", hz="Frequenz (Hz)", inTune="gestimmt", cents="Cent",
    warn="Die Referenztöne sind reine Sinustöne im Subbereich: Fang leise an, besonders über Kopfhörer.",
)
L["de"]["streaming"] = dict(
    i="Integrierte Lautheit (LUFS)", tp="True Peak (dBTP)", th_platform="Plattform", th_ref="Referenz", th_gain="Gain", th_out="Spielt mit", th_peak="Peak danach", th_note="Hinweis",
    sDown="Auf Spotify spielt dieser Master {g} dB leiser, als du ihn gemacht hast.", sUp="Auf Spotify kann dieser Master um etwa {g} dB angehoben werden.", sOn="Auf Spotify spielt dieser Master mit dem Pegel, mit dem du ihn gemacht hast.",
    tpOver="True Peak über −0,1 dBTP: Verlustbehaftetes Encoding wird clippen. Senk das Ceiling des Limiters.", tpEdge="True Peak an der Grenze: −0,3 bis −0,2 dBTP mit einem guten True-Peak-Limiter sind die sichere Decke.",
    tpLow="True Peak deutlich unter −1 dBTP: Du verschenkst Pegel.", tpOk="Der True Peak liegt in einem sicheren Bereich.", measure="Oder miss eine Datei",
)
L["de"]["camelot"] = dict(
    pick="Tonart", minor="Moll", major="Dur", th_code="Code", th_key="Tonart", th_move="Wechsel",
    k_same="Gleiche Tonart", k_adj="Ein Schritt: der sicherste Übergang", k_rel="Paralleltonart in Dur oder Moll: Stimmungswechsel", k_boost="Zwei Schritte nach oben: Energy Boost", k_semi="Einen Halbton nach oben: dramatischer Sprung",
)
L["de"]["keybpm"] = dict(
    key="Tonart", cam="Camelot", tempo="Tempo", rel="Paralleltonart", conf="Zuverlässigkeit", maj="Dur", min="Moll",
    notes_maj=["C", "D♭", "D", "E♭", "E", "F", "F♯", "G", "A♭", "A", "B♭", "B"], notes_min=["C", "C♯", "D", "E♭", "E", "F", "F♯", "G", "G♯", "A", "B♭", "B"],
    halfdouble="Halbes Tempo {h} · doppeltes Tempo {d}", compat="Passt harmonisch zu", open_wheel="Im Camelot-Rad öffnen", open_delay="Delay-Zeiten bei diesem Tempo",
    noTempo="Kein stabiler Puls", tooShort="Unter 15 Sekunden: zu kurz, um das Tempo zu schätzen.", empty="Zieh einen Track hierher, um Tonart und Tempo zu sehen.",
    conf_High="hoch", conf_Medium="mittel", conf_Low="gering", copyAll="Tonart und BPM kopieren", lowNote="Geringe Zuverlässigkeit: Prüf die Tonart nach Gehör an der Basslinie.",
)
L["de"]["royalties"] = dict(
    th_platform="Plattform", th_rate="Pro 1.000 Streams ($)", th_streams="Streams", th_earn="Schätzung",
    share="Anteil von Vertrieb oder Label (%)", single="Das sind die Streams eines einzelnen Tracks in den letzten 12 Monaten (wendet Spotifys Minimum von 1.000 Streams an)",
    total="Streams gesamt", gross="Einnahmen brutto", yours="Dein Anteil", avg="Schnitt pro 1.000", perStream="Pro Stream",
    target="Ziel ($)", needSpotify="Nur auf Spotify", needMix="Mit deinem Plattform-Mix", streamsUnit="Streams",
    threshold="Unter 1.000 Spotify-Streams in 12 Monaten bringt ein Track bei Spotify keine Einnahmen aus der Aufnahme.", reset="Typische Verteilung von 100.000 Streams", clearBtn="Leeren",
    summary="{s} Streams bringen etwa {g} an Einnahmen aus der Aufnahme: {y} für dich nach einem Anteil von {p} %.", summaryAll="{s} Streams bringen etwa {g} an Einnahmen aus der Aufnahme.",
    h_target="Wie viele Streams für einen Zielbetrag", h_table="Streams und Sätze pro Plattform",
)
L["de"]["filesize"] = dict(
    dec=",", fmt="Format", pcm="WAV / AIFF (unkomprimiert)", flac="FLAC (verlustfrei)", mp3="MP3", aac="AAC / M4A", sr="Samplerate", bits="Bittiefe", f32="32 Bit Float",
    ch="Kanäle", mono="Mono", stereo="Stereo", s51="5.1", s71="7.1", br="Bitrate", dur="Dauer", min="Min.", sec="s",
    size="Dateigröße", bitrate="Bitrate", perMin="Pro Minute", win="Windows zeigt das als {v} an", flacRange="FLAC landet je nach Material meist zwischen {a} und {b}.",
    over4="Über der 4-GB-Grenze einer normalen WAV-Datei: Nutze RF64 oder BWF64 oder teile die Datei.", h_cmp="Dieselbe Länge in anderen Formaten", th_fmt="Format", th_size="Größe", th_br="Bitrate",
    h_fit="Wie viel passt drauf", space="Speicherplatz (GB)", fits="{m} Audio in diesem Format.", cd="Audio-CD: 74 bis 80 Minuten bei 16 Bit / 44,1 kHz, etwa 700 MB.",
)
L["en"]["filesize"]["bit"] = "bit"
L["it"]["filesize"]["bit"] = "bit"
L["de"]["filesize"]["bit"] = "Bit"

# ---------------------------------------------------------------- tone generator, speaker test, metronome, dB calculator, note chart (December 2026)
NOTES_EN = ["C", "C♯", "D", "D♯", "E", "F", "F♯", "G", "G♯", "A", "A♯", "B"]
FLATS_EN = ["C", "D♭", "D", "E♭", "E", "F", "G♭", "G", "A♭", "A", "B♭", "B"]
NOTES_IT = ["Do", "Do♯", "Re", "Re♯", "Mi", "Fa", "Fa♯", "Sol", "Sol♯", "La", "La♯", "Si"]
FLATS_IT = ["Do", "Re♭", "Re", "Mi♭", "Mi", "Fa", "Sol♭", "Sol", "La♭", "La", "Si♭", "Si"]

L["en"]["tone"] = dict(
    wave="Waveform", sine="Sine", triangle="Triangle", square="Square", sawtooth="Sawtooth", pink="Pink noise", white="White noise",
    freq="Frequency (Hz)", level="Level", chan="Channel", ch_l="Left", ch_both="Both", ch_r="Right", presets="Common frequencies",
    play="Play", stop="Stop", oct_down="One octave down", oct_up="One octave up",
    r_note="Nearest note", r_period="Period", r_wave="Wavelength in air", inTune="in tune", cents="cents",
    h_sweep="Frequency sweep", sw_from="From (Hz)", sw_to="To (Hz)", sw_dur="Duration (s)", sw_start="Start sweep", sw_stop="Stop sweep", sw_now="Sweep: now at {f}",
    warn="Start with the volume low, above all on headphones. Pure tones and noise are tiring at high level, and very low or very high frequencies can damage speakers.",
    sw_idle="The sweep moves through the frequencies logarithmically, so every octave takes the same time.", noise_note="Noise has no pitch: frequency and sweep apply to the four waveforms.",
    space="Space bar plays and stops.", notes=NOTES_EN,
)
L["it"]["tone"] = dict(
    wave="Forma d’onda", sine="Sinusoide", triangle="Triangolare", square="Quadra", sawtooth="Dente di sega", pink="Rumore rosa", white="Rumore bianco",
    freq="Frequenza (Hz)", level="Livello", chan="Canale", ch_l="Sinistro", ch_both="Entrambi", ch_r="Destro", presets="Frequenze comuni",
    play="Play", stop="Stop", oct_down="Un’ottava sotto", oct_up="Un’ottava sopra",
    r_note="Nota più vicina", r_period="Periodo", r_wave="Lunghezza d’onda in aria", inTune="intonata", cents="cent",
    h_sweep="Sweep di frequenza", sw_from="Da (Hz)", sw_to="A (Hz)", sw_dur="Durata (s)", sw_start="Avvia lo sweep", sw_stop="Ferma lo sweep", sw_now="Sweep: ora a {f}",
    warn="Parti con il volume basso, soprattutto in cuffia. Toni puri e rumore affaticano ad alto volume, e le frequenze molto basse o molto alte possono danneggiare gli altoparlanti.",
    sw_idle="Lo sweep attraversa le frequenze in modo logaritmico: ogni ottava dura lo stesso tempo.", noise_note="Il rumore non ha un’altezza: frequenza e sweep valgono per le quattro forme d’onda.",
    space="La barra spaziatrice avvia e ferma.", notes=NOTES_IT,
)
L["de"]["tone"] = dict(
    wave="Wellenform", sine="Sinus", triangle="Dreieck", square="Rechteck", sawtooth="Sägezahn", pink="Rosa Rauschen", white="Weißes Rauschen",
    freq="Frequenz (Hz)", level="Pegel", chan="Kanal", ch_l="Links", ch_both="Beide", ch_r="Rechts", presets="Häufige Frequenzen",
    play="Play", stop="Stopp", oct_down="Eine Oktave tiefer", oct_up="Eine Oktave höher",
    r_note="Nächste Note", r_period="Periode", r_wave="Wellenlänge in Luft", inTune="gestimmt", cents="Cent",
    h_sweep="Frequenz-Sweep", sw_from="Von (Hz)", sw_to="Bis (Hz)", sw_dur="Dauer (s)", sw_start="Sweep starten", sw_stop="Sweep stoppen", sw_now="Sweep: jetzt bei {f}",
    warn="Fang leise an, vor allem über Kopfhörer. Reine Töne und Rauschen ermüden bei hohem Pegel, und sehr tiefe oder sehr hohe Frequenzen können Lautsprecher beschädigen.",
    sw_idle="Der Sweep läuft logarithmisch durch die Frequenzen: Jede Oktave dauert gleich lang.", noise_note="Rauschen hat keine Tonhöhe: Frequenz und Sweep gelten für die vier Wellenformen.",
    space="Die Leertaste startet und stoppt.", notes=NOTES_EN,
)
L["en"]["speakers"] = dict(
    dec=".",
    vol="Test volume", warn="Start low and bring the volume up slowly. Stop at once if a speaker rattles or distorts.",
    h_lr="1. Left and right", lr_text="Each button plays three short bursts of pink noise. Left should come only from the left speaker or earcup, right only from the right, and both from a point exactly in the middle.",
    left="Left", both="Both", right="Right",
    h_pol="2. Polarity", pol_text="In phase, the noise sits in a tight spot in the centre, with full bass. Out of phase it turns wide and hollow, and on speakers the bass thins out. If it is the other way round, one speaker is wired backwards.",
    in_phase="In phase", out_phase="Out of phase",
    h_bass="3. How low the bass goes", bass_text="Start from 100 Hz and go down. The last tone you hear clearly without turning up is roughly where your system stops. A rattle or a flapping noise means the speaker is past its limit.",
    h_treble="4. How high the treble reaches", treble_text="Go up from 8 kHz. Where the tone disappears depends on the speakers and on your ears: the upper limit of hearing drops with age, and for most adults it lies between about 12 and 17 kHz.",
    h_sweep="5. Full sweep", sweep_text="Twenty seconds from 20 Hz to 20 kHz at a constant level. Listen for notes that jump out, for dips, and for buzzes and rattles in the room.",
    sweep_start="Play the sweep", sweep_name="Sweep", stop="Stop", now="{what}: now at {f}", playing="Playing: {what}", idle="Nothing is playing.",
)
L["it"]["speakers"] = dict(
    dec=",",
    vol="Volume del test", warn="Parti basso e alza il volume piano. Fermati subito se un altoparlante vibra o distorce.",
    h_lr="1. Sinistra e destra", lr_text="Ogni pulsante suona tre brevi raffiche di rumore rosa. Sinistra deve uscire solo dalla cassa o dal padiglione sinistro, destra solo dal destro, ed entrambi da un punto esattamente al centro.",
    left="Sinistra", both="Entrambi", right="Destra",
    h_pol="2. Polarità", pol_text="In fase, il rumore sta in un punto stretto al centro, con i bassi pieni. In controfase diventa largo e vuoto, e sulle casse i bassi si assottigliano. Se succede il contrario, una cassa è collegata al rovescio.",
    in_phase="In fase", out_phase="In controfase",
    h_bass="3. Fin dove scendono i bassi", bass_text="Parti da 100 Hz e scendi. L’ultimo tono che senti con chiarezza senza alzare il volume è più o meno dove si ferma il tuo impianto. Una vibrazione o uno sbattimento indicano che l’altoparlante è oltre il suo limite.",
    h_treble="4. Fin dove arrivano gli alti", treble_text="Sali da 8 kHz. Il punto in cui il tono sparisce dipende dalle casse e dalle tue orecchie: il limite superiore dell’udito scende con l’età, e per la maggior parte degli adulti sta tra 12 e 17 kHz circa.",
    h_sweep="5. Sweep completo", sweep_text="Venti secondi da 20 Hz a 20 kHz a livello costante. Ascolta le note che saltano fuori, i buchi, i ronzii e le vibrazioni nella stanza.",
    sweep_start="Avvia lo sweep", sweep_name="Sweep", stop="Stop", now="{what}: ora a {f}", playing="In riproduzione: {what}", idle="Nessun suono in riproduzione.",
)
L["de"]["speakers"] = dict(
    dec=",",
    vol="Testlautstärke", warn="Fang leise an und dreh langsam auf. Hör sofort auf, wenn ein Lautsprecher scheppert oder verzerrt.",
    h_lr="1. Links und rechts", lr_text="Jede Taste spielt drei kurze Stöße rosa Rauschen. Links darf nur aus dem linken Lautsprecher oder der linken Hörmuschel kommen, rechts nur aus dem rechten, und beide aus einem Punkt genau in der Mitte.",
    left="Links", both="Beide", right="Rechts",
    h_pol="2. Polung", pol_text="In Phase sitzt das Rauschen als enger Punkt in der Mitte, mit vollem Bass. Gegenphasig wird es breit und hohl, und über Lautsprecher dünnt der Bass aus. Ist es umgekehrt, ist ein Lautsprecher verpolt angeschlossen.",
    in_phase="In Phase", out_phase="Gegenphasig",
    h_bass="3. Wie tief der Bass reicht", bass_text="Fang bei 100 Hz an und geh nach unten. Der letzte Ton, den du deutlich hörst, ohne lauter zu drehen, zeigt ungefähr, wo deine Anlage aufhört. Ein Scheppern oder Flattern heißt, dass der Lautsprecher über seiner Grenze ist.",
    h_treble="4. Wie hoch die Höhen reichen", treble_text="Geh von 8 kHz nach oben. Wo der Ton verschwindet, hängt von den Lautsprechern und von deinen Ohren ab: Die obere Hörgrenze sinkt mit dem Alter und liegt bei den meisten Erwachsenen zwischen etwa 12 und 17 kHz.",
    h_sweep="5. Voller Sweep", sweep_text="Zwanzig Sekunden von 20 Hz bis 20 kHz bei konstantem Pegel. Achte auf Töne, die herausspringen, auf Löcher und auf Brummen und Scheppern im Raum.",
    sweep_start="Sweep abspielen", sweep_name="Sweep", stop="Stopp", now="{what}: jetzt bei {f}", playing="Läuft: {what}", idle="Es läuft nichts.",
)
L["en"]["metronome"] = dict(
    bpm="Tempo (BPM)", start="Start", stop="Stop", tap="Tap tempo", tapMore="Keep tapping", taps="{n} taps",
    beats="Beats per bar", sub="Subdivision", sub1="Quarter notes", sub2="Eighths", sub3="Triplets", sub4="Sixteenths",
    accent="Accent on the first beat", vol="Click volume", r_beat="One beat", r_bar="One bar", r_mark="Tempo marking",
    keys="Space bar starts and stops. T taps the tempo.", slower="Slower", faster="Faster",
)
L["it"]["metronome"] = dict(
    bpm="Tempo (BPM)", start="Start", stop="Stop", tap="Tap tempo", tapMore="Continua a battere", taps="{n} battute",
    beats="Battiti per misura", sub="Suddivisione", sub1="Quarti", sub2="Ottavi", sub3="Terzine", sub4="Sedicesimi",
    accent="Accento sul primo battito", vol="Volume del click", r_beat="Un battito", r_bar="Una misura", r_mark="Indicazione di tempo",
    keys="La barra spaziatrice avvia e ferma. T batte il tempo.", slower="Più lento", faster="Più veloce",
)
L["de"]["metronome"] = dict(
    bpm="Tempo (BPM)", start="Start", stop="Stopp", tap="Tap Tempo", tapMore="Weiter tippen", taps="{n} Taps",
    beats="Schläge pro Takt", sub="Unterteilung", sub1="Viertel", sub2="Achtel", sub3="Triolen", sub4="Sechzehntel",
    accent="Betonung auf dem ersten Schlag", vol="Klick-Lautstärke", r_beat="Ein Schlag", r_bar="Ein Takt", r_mark="Tempobezeichnung",
    keys="Die Leertaste startet und stoppt. T tippt das Tempo.", slower="Langsamer", faster="Schneller",
)
L["en"]["db"] = dict(
    h_ratio="Decibels and ratios", db="Decibels (dB)", amp="Amplitude ratio (×)", pow="Power ratio (×)", ratio_out="amplitude at {a}%, power at {p}%.",
    h_sum="Adding levels", sum_text="Type the level of each source in dB.", src="Source {n}", add="Add a source", remove="Remove the last one",
    sum_inc="Different signals", sum_inc_note="Uncorrelated: two instruments, two noise sources.", sum_coh="Identical signals in phase", sum_coh_note="The same signal twice: a duplicated track, both speakers playing mono content.",
    h_volt="dBu, dBV and volts", dbu="dBu", dbv="dBV", volt="Volts RMS", pro="+4 dBu, pro line level", cons="−10 dBV, consumer line level",
    h_dist="Level and distance", l1="Level at the first distance (dB SPL)", d1="First distance (m)", d2="Second distance (m)", dist_out="{l} dB SPL at {d} m: {c} dB.",
    dist_note="Free field and a point source: −6 dB each time the distance doubles. A room loses less, because of its reflections.",
)
L["it"]["db"] = dict(
    h_ratio="Decibel e rapporti", db="Decibel (dB)", amp="Rapporto di ampiezza (×)", pow="Rapporto di potenza (×)", ratio_out="ampiezza al {a}%, potenza al {p}%.",
    h_sum="Somma di livelli", sum_text="Scrivi il livello di ogni sorgente in dB.", src="Sorgente {n}", add="Aggiungi una sorgente", remove="Togli l’ultima",
    sum_inc="Segnali diversi", sum_inc_note="Non correlati: due strumenti, due sorgenti di rumore.", sum_coh="Segnali identici in fase", sum_coh_note="Lo stesso segnale due volte: una traccia duplicata, le due casse su un contenuto mono.",
    h_volt="dBu, dBV e volt", dbu="dBu", dbv="dBV", volt="Volt RMS", pro="+4 dBu, linea professionale", cons="−10 dBV, linea consumer",
    h_dist="Livello e distanza", l1="Livello alla prima distanza (dB SPL)", d1="Prima distanza (m)", d2="Seconda distanza (m)", dist_out="{l} dB SPL a {d} m: {c} dB.",
    dist_note="Campo libero e sorgente puntiforme: −6 dB a ogni raddoppio della distanza. In una stanza si perde meno, per via delle riflessioni.",
)
L["de"]["db"] = dict(
    h_ratio="Dezibel und Faktoren", db="Dezibel (dB)", amp="Amplitudenverhältnis (×)", pow="Leistungsverhältnis (×)", ratio_out="Amplitude bei {a} %, Leistung bei {p} %.",
    h_sum="Pegel addieren", sum_text="Trag den Pegel jeder Quelle in dB ein.", src="Quelle {n}", add="Quelle hinzufügen", remove="Letzte entfernen",
    sum_inc="Verschiedene Signale", sum_inc_note="Unkorreliert: zwei Instrumente, zwei Rauschquellen.", sum_coh="Identische Signale in Phase", sum_coh_note="Zweimal dasselbe Signal: eine duplizierte Spur, beide Lautsprecher bei Mono-Material.",
    h_volt="dBu, dBV und Volt", dbu="dBu", dbv="dBV", volt="Volt RMS", pro="+4 dBu, Studiopegel", cons="−10 dBV, Consumer-Pegel",
    h_dist="Pegel und Entfernung", l1="Pegel in der ersten Entfernung (dB SPL)", d1="Erste Entfernung (m)", d2="Zweite Entfernung (m)", dist_out="{l} dB SPL in {d} m: {c} dB.",
    dist_note="Freifeld und Punktquelle: −6 dB bei jeder Verdopplung der Entfernung. In einem Raum ist der Verlust wegen der Reflexionen geringer.",
)
L["en"]["notes"] = dict(
    a4="A4 reference (Hz)", acc="Accidentals", sharp="Sharps", flat="Flats", vol="Tone volume",
    h_hz="Hz to note", hz="Frequency (Hz)", h_note="Note to Hz", note="Note", octave="Octave", midi="MIDI note",
    inTune="in tune", cents="cents", r_note="Nearest note", r_freq="Frequency", r_wave="Wavelength in air", exact="{n} is exactly {f} Hz.",
    h_chart="All notes from C0 to B8", chart_note="Click a frequency to hear it and send it to the converter. Octaves follow scientific pitch notation: middle C is C4.",
    th_note="Note", sharps=NOTES_EN, flats=FLATS_EN,
)
L["it"]["notes"] = dict(
    a4="Riferimento La4 (Hz)", acc="Alterazioni", sharp="Diesis", flat="Bemolli", vol="Volume del tono",
    h_hz="Da Hz a nota", hz="Frequenza (Hz)", h_note="Da nota a Hz", note="Nota", octave="Ottava", midi="Nota MIDI",
    inTune="intonata", cents="cent", r_note="Nota più vicina", r_freq="Frequenza", r_wave="Lunghezza d’onda in aria", exact="{n} è esattamente {f} Hz.",
    h_chart="Tutte le note da Do0 a Si8", chart_note="Clicca una frequenza per ascoltarla e mandarla al convertitore. Le ottave seguono la notazione scientifica, quella dei DAW: il Do centrale è Do4, cioè C4.",
    th_note="Nota", sharps=NOTES_IT, flats=FLATS_IT,
)
L["de"]["notes"] = dict(
    a4="Kammerton A4 (Hz)", acc="Vorzeichen", sharp="Kreuze", flat="Bes", vol="Lautstärke des Tons",
    h_hz="Hz in Note", hz="Frequenz (Hz)", h_note="Note in Hz", note="Note", octave="Oktave", midi="MIDI-Note",
    inTune="gestimmt", cents="Cent", r_note="Nächste Note", r_freq="Frequenz", r_wave="Wellenlänge in Luft", exact="{n} liegt genau bei {f} Hz.",
    h_chart="Alle Noten von C0 bis B8", chart_note="Klick auf eine Frequenz, um sie zu hören und in den Umrechner zu übernehmen. Die Schreibweise ist international, wie in DAWs: B ist das deutsche H, B♭ das deutsche B. Das mittlere C ist C4.",
    th_note="Note", sharps=NOTES_EN, flats=FLATS_EN,
)

# The languages kept in their own modules join the same structures here.
# In a Japanese heading or tool name, HINT marks the places where the line may break: the page turns it into <wbr> and breaks nowhere else,
# so a long word in katakana is never cut in half. The mark is removed everywhere else (titles, structured data, share images).
HINT = "¦"
import importlib
_X = {_l: importlib.import_module("tools_" + _l) for _l in EXTRA_LANGS}
for _l, _m in _X.items():
    COMMON[_l], PLAT_NOTES[_l], CTA_TEXT[_l] = _m.COMMON, _m.PLAT_NOTES, _m.CTA_TEXT
    L[_l] = {_k: dict(_v) for _k, _v in _m.L.items()}
    for _t in TOOLS:
        for _k, _v in _m.META[_t["id"]].items():
            if HINT in _v:
                _t.setdefault(_k + "_hint", {})[_l] = _v
                _v = _v.replace(HINT, "")
            _t[_k][_l] = _v

_PATHS = {t["id"]: t["path"] for t in TOOLS}
for lang in LANGS:
    L[lang]["keybpm"].update(wheel_href=_PATHS["camelot"][lang], delay_href=_PATHS["delay"][lang])
    for k in L[lang]:
        L[lang][k] = dict(COMMON[lang], **PLAT_NOTES[lang], **L[lang][k])

HUB = {
    "en": dict(eyebrow="Studio instruments, in your browser", facts=[("15", "Tools"), ("0 MB", "Uploaded"), ("ITU-R BS.1770-4", "Loudness standard"), ("Free", "No sign-up")], h1="Free audio tools", lead="Fifteen tools from everyday studio work, rebuilt to run in your browser. Your audio is processed on your computer and never uploaded.",
               title="Free audio tools for mixing and mastering | Angelo Pillon", description="Free browser tools for producers and engineers: LUFS meter, key and BPM finder, phase analyzer, A/B player, delay calculator, tone generator, speaker test, metronome, dB calculator, note chart and more."),
    "it": dict(eyebrow="Gli strumenti dello studio, nel tuo browser", facts=[("15", "Strumenti"), ("0 MB", "Caricati"), ("ITU-R BS.1770-4", "Standard di loudness"), ("Gratis", "Senza registrazione")], h1="Strumenti audio gratuiti", lead="Quindici strumenti del lavoro di ogni giorno in studio, rifatti per girare nel browser. L’audio viene elaborato sul tuo computer e non viene mai caricato.",
               title="Strumenti audio gratuiti per mix e mastering | Angelo Pillon", description="Strumenti gratuiti nel browser per produttori e fonici: misuratore LUFS, tonalità e BPM, analizzatore di fase, confronto A/B, delay, generatore di toni, test casse, metronomo, calcolatore di decibel, tabella delle note e altro."),
    "de": dict(eyebrow="Studiowerkzeuge, direkt im Browser", facts=[("15", "Tools"), ("0 MB", "Hochgeladen"), ("ITU-R BS.1770-4", "Lautheitsstandard"), ("Kostenlos", "Ohne Anmeldung")], h1="Kostenlose Audio-Tools", lead="Fünfzehn Tools aus dem Studioalltag, neu gebaut für den Browser. Dein Audio wird auf deinem Computer verarbeitet und nie hochgeladen.",
               title="Kostenlose Audio-Tools für Mixing und Mastering | Angelo Pillon", description="Kostenlose Browser-Tools für Produzenten und Engineers: LUFS-Meter, Tonart und BPM, Phasenanalyse, A/B-Player, Delay-Rechner, Tongenerator, Lautsprechertest, Metronom, Dezibel-Rechner, Notentabelle und mehr."),
}
# Hubs in the other languages, linked under each hub
HUB_OTHER = {"en": ("English", "tools in English"), "it": ("Italiano", "strumenti in italiano"), "de": ("Deutsch", "Tools auf Deutsch")}
for _l, _m in _X.items():
    HUB[_l], HUB_OTHER[_l] = dict(_m.HUB), _m.HUB_OTHER
    if HINT in HUB[_l]["h1"]:
        HUB[_l]["h1_hint"] = HUB[_l]["h1"]
        HUB[_l]["h1"] = HUB[_l]["h1"].replace(HINT, "")
