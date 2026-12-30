# -*- coding: utf-8 -*-
"""Texts that belong to the December 2026 home ("Nero e oro"): the opening that mixes a track while it plays,
the before/after section, the small player. Everything else on the home comes from strings.py, services.py and build.py."""

# The opening. "steps" follow the four bars of the mark, left to right.
OPEN = {
    "it": dict(
        h1a="Il tuo brano,", h1b="mixato e masterizzato.",
        lead="Sono Angelo Pillon, ingegnere del suono e fonico a Milano. Mandami le tracce o il mix: ti torna un disco bilanciato, profondo e pronto per Spotify, club e radio.",
        cta="Invia un brano", cta2="Vedi i prezzi", job="Mix e mastering, Milano",
        play="Ascolta un brano mentre viene mixato", note="Ogni barra porta una parte dal mix ricevuto al master finito.",
        parts=["Basse", "Corpo", "Ampiezza", "Aria"], parts_label="Parti del brano: accese vengono dal master finito",
        raw=("È arrivato così.", "Il brano come è arrivato in studio."),
        steps=[("Basse.", "Cassa e basso."), ("Corpo.", "Tutto il centro del brano."), ("Ampiezza.", "Quello che vive ai lati."), ("Aria.", "Le frequenze più alte.")],
        done=("Stesso brano.", "Finito.", "Il master come è uscito dallo studio."), again="Riascolta",
        mixed="Un po’ prima, un po’ dopo.", mixed_note="Accendi le altre barre per sentire il brano finito."),
    "en": dict(
        h1a="Your track,", h1b="mixed and mastered.",
        lead="I’m Angelo Pillon, a mix and mastering engineer in Milan. Send me your stems or your mix and you get back a record that is balanced, deep and ready for Spotify, the club and radio.",
        cta="Send a track", cta2="See the prices", job="Mixing and mastering, Milan",
        play="Hear a track while it gets mixed", note="Each bar takes one part from the mix I received to the finished master.",
        parts=["Low end", "Body", "Width", "Air"], parts_label="Parts of the track: the lit ones come from the finished master",
        raw=("It came in like this.", "The track as it reached the studio."),
        steps=[("Low end.", "Kick and bass."), ("Body.", "The whole center of the track."), ("Width.", "What lives at the sides."), ("Air.", "The highest frequencies.")],
        done=("Same track.", "Finished.", "The master as it left the studio."), again="Play it again",
        mixed="Half before, half after.", mixed_note="Light the other bars to hear the finished track."),
    "de": dict(
        h1a="Dein Track,", h1b="gemischt und gemastert.",
        lead="Ich bin Angelo Pillon, Mixing- und Mastering-Engineer in Mailand. Schick mir deine Spuren oder deinen Mix und du bekommst eine Platte zurück: ausgewogen, tief und bereit für Spotify, Club und Radio.",
        cta="Track senden", cta2="Preise ansehen", job="Mixing und Mastering, Mailand",
        play="Hör zu, wie ein Track gemischt wird", note="Jeder Balken bringt einen Teil vom gelieferten Mix zum fertigen Master.",
        parts=["Bass", "Körper", "Breite", "Luft"], parts_label="Teile des Tracks: die leuchtenden kommen aus dem fertigen Master",
        raw=("So kam er an.", "Der Track, wie er im Studio ankam."),
        steps=[("Bass.", "Kick und Bass."), ("Körper.", "Die ganze Mitte des Tracks."), ("Breite.", "Was an den Seiten liegt."), ("Luft.", "Die höchsten Frequenzen.")],
        done=("Derselbe Track.", "Fertig.", "Der Master, wie er das Studio verlassen hat."), again="Noch einmal hören",
        mixed="Halb vorher, halb nachher.", mixed_note="Schalte die anderen Balken ein, um den fertigen Track zu hören."),
    "es": dict(
        h1a="Tu tema,", h1b="mezclado y masterizado.",
        lead="Soy Angelo Pillon, ingeniero de mezcla y mastering en Milán. Envíame tus pistas o tu mezcla y te devuelvo un disco equilibrado, profundo y listo para Spotify, el club y la radio.",
        cta="Envía un tema", cta2="Ver los precios", job="Mezcla y mastering, Milán",
        play="Escucha un tema mientras se mezcla", note="Cada barra lleva una parte de la mezcla recibida al master terminado.",
        parts=["Graves", "Cuerpo", "Amplitud", "Aire"], parts_label="Partes del tema: las encendidas vienen del master terminado",
        raw=("Llegó así.", "El tema tal como llegó al estudio."),
        steps=[("Graves.", "Bombo y bajo."), ("Cuerpo.", "Todo el centro del tema."), ("Amplitud.", "Lo que vive a los lados."), ("Aire.", "Las frecuencias más altas.")],
        done=("El mismo tema.", "Terminado.", "El master tal como salió del estudio."), again="Escúchalo otra vez",
        mixed="Mitad antes, mitad después.", mixed_note="Enciende las otras barras para oír el tema terminado."),
}

# The opening track (assets/audio/prima-dopo/apertura-*.mp3): an excerpt of "House" cut on the bar, 125 bpm.
# Seconds from the first beat, and which bars are gold from that moment on. The last step falls on the drop of the song.
BAR = 1.92
OPEN_TRACK = dict(
    title="House", before="/assets/audio/prima-dopo/apertura-prima.mp3", after="/assets/audio/prima-dopo/apertura-dopo.mp3", dur=32.7, delta=13.0,
    steps=[dict(at=0, mask=[0, 0, 0, 0]), dict(at=2 * BAR, mask=[1, 0, 0, 0]), dict(at=3 * BAR, mask=[1, 1, 0, 0]), dict(at=5 * BAR, mask=[1, 1, 1, 0]),
           dict(at=6 * BAR, mask=[1, 1, 1, 1], soft=True), dict(at=7 * BAR, mask=[1, 1, 1, 1], drop=BAR / 8)])

# The number in the sentence follows the list in _build/prima_dopo.yaml: add a track there and the text is right by itself.
NUMBERS = {
    "it": "zero uno due tre quattro cinque sei sette otto nove dieci undici dodici tredici quattordici quindici sedici diciassette diciotto diciannove venti ventuno ventidue ventitré ventiquattro",
    "en": "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty twenty-one twenty-two twenty-three twenty-four",
    "de": "null ein zwei drei vier fünf sechs sieben acht neun zehn elf zwölf dreizehn vierzehn fünfzehn sechzehn siebzehn achtzehn neunzehn zwanzig einundzwanzig zweiundzwanzig dreiundzwanzig vierundzwanzig",
    "es": "cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete dieciocho diecinueve veinte veintiuno veintidós veintitrés veinticuatro",
}


def number(lang, n):
    """14 -> Quattordici, Fourteen, Vierzehn, Catorce. Above 24 the figure."""
    w = NUMBERS[lang].split()
    return w[n].capitalize() if n < len(w) else str(n)


LISTEN = {
    "it": dict(h2="Prima e dopo.", lead="{n} brani come sono arrivati e come sono usciti dallo studio. Passa da uno all’altro mentre suonano: stesso punto, ognuno al suo volume.",
               pick="Scegli un brano", all="La playlist completa è su", spotify="Spotify", mini="Player", close="Chiudi il player", chain_play="Fai suonare la catena", chain_stop="Ferma"),
    "en": dict(h2="Before and after.", lead="{n} tracks as they came in and as they left the studio. Switch while they play: same spot, each at its own level.",
               pick="Choose a track", all="The full playlist is on", spotify="Spotify", mini="Player", close="Close the player", chain_play="Play a track through the chain", chain_stop="Stop"),
    "de": dict(h2="Vorher und nachher.", lead="{n} Tracks, wie sie ankamen und wie sie das Studio verlassen haben. Wechsle, während sie laufen: dieselbe Stelle, jede Version in ihrer eigenen Lautstärke.",
               pick="Track wählen", all="Die ganze Playlist gibt es auf", spotify="Spotify", mini="Player", close="Player schließen", chain_play="Einen Track durch die Kette spielen", chain_stop="Stopp"),
    "es": dict(h2="Antes y después.", lead="{n} temas tal como llegaron y tal como salieron del estudio. Cambia mientras suenan: el mismo punto, cada uno a su volumen.",
               pick="Elige un tema", all="La playlist completa está en", spotify="Spotify", mini="Reproductor", close="Cerrar el reproductor", chain_play="Haz sonar un tema por la cadena", chain_stop="Parar"),
}
