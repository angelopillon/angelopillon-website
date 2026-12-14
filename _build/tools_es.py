# -*- coding: utf-8 -*-
"""Free tools in Spanish: metadata, interface strings and hub. Same keys as the English data in tools.py."""

P = "/es/herramientas/"
NOTES = ["Do", "Do♯", "Re", "Re♯", "Mi", "Fa", "Fa♯", "Sol", "Sol♯", "La", "La♯", "Si"]
FLATS = ["Do", "Re♭", "Re", "Mi♭", "Mi", "Fa", "Sol♭", "Sol", "La♭", "La", "Si♭", "Si"]

COMMON = dict(
    decoding="Decodificando…", busy="Analizando… {p}%", done="Medido: {name}", error="No se ha podido leer ese archivo. Prueba con WAV, AIFF, FLAC o MP3.",
    notAudio="Eso no es un archivo de audio.", copied="Copiado", play="Play", pause="Pausa", none="Ninguno", no="No", waiting="Esperando un tema",
    drop="Suelta aquí un WAV, AIFF, FLAC o MP3, o elige un archivo. El análisis se hace en tu ordenador; no se sube nada.",
    choose="Elegir un archivo", privacy="Funciona en local. No se sube nada.",
)
PLAT_NOTES = dict(pClub="Sin normalización: suena tal como se masterizó", pLimiter="Subido hasta el limitador de Spotify", pNoUp="Más bajo que la referencia, no se sube",
                  pCapped="Subido solo hasta donde permiten los picos", pDown="Bajado", pOn="En la referencia")
CTA_TEXT = "¿Quieres un oído entrenado en tu tema? La mezcla y el mastering son el trabajo que hago cada día."

HUB = dict(
    eyebrow="Instrumentos de estudio, en tu navegador",
    facts=[("15", "Herramientas"), ("0 MB", "Subidos"), ("ITU-R BS.1770-4", "Estándar de sonoridad"), ("Gratis", "Sin registro")],
    h1="Herramientas de audio gratuitas",
    lead="Quince herramientas del trabajo diario en el estudio, rehechas para funcionar en tu navegador. Tu audio se procesa en tu ordenador y nunca se sube.",
    title="Herramientas de audio gratuitas para mezcla y mastering | Angelo Pillon",
    description="Herramientas gratuitas en el navegador para productores e ingenieros: medidor LUFS, tonalidad y BPM, analizador de fase, reproductor A/B, delay, generador de tonos, prueba de altavoces, metrónomo, decibelios, tabla de notas y más.",
)
HUB_OTHER = ("Español", "herramientas en español")

META = {
    "meter": dict(
        mini="−14,0 LUFS", path=P + "medidor-lufs", name="Medidor LUFS", h1="Medidor LUFS online",
        title="Medidor LUFS online gratis: sonoridad, true peak, LRA | Angelo Pillon",
        description="Mide LUFS integrados, short-term y momentary, true peak con sobremuestreo, LRA, tonalidad y BPM en el navegador. Mira cómo sonará tu máster en Spotify, Apple Music y YouTube.",
        lead="La medición completa ITU-R BS.1770-4, más tonalidad, tempo y una vista previa plataforma por plataforma. Suelta tu máster; nada sale de tu ordenador.",
        short="Sonoridad integrada, short-term y momentary, true peak, rango, tonalidad y tempo."),
    "keybpm": dict(
        mini="8A  124 BPM", path=P + "tonalidad-bpm", name="Tonalidad y BPM", h1="Detector de tonalidad y BPM",
        title="Tonalidad y BPM de una canción: detector online gratis | Angelo Pillon",
        description="Averigua la tonalidad, el código Camelot y los BPM de cualquier canción a partir de un archivo de audio, gratis y en el navegador. Con nivel de confianza, relativa y tempo mitad o doble.",
        lead="Suelta un tema y obtén su tonalidad, su código Camelot y su tempo. El análisis se hace en tu ordenador; no se sube nada.",
        short="La tonalidad, el código Camelot y el tempo de cualquier tema, a partir del archivo."),
    "stereo": dict(
        mini="+0,82 corr", path=P + "analizador-fase-estereo", name="Analizador estéreo y de fase", h1="Analizador estéreo y de fase",
        title="Analizador estéreo y de fase: correlación y compatibilidad mono | Angelo Pillon",
        description="Comprueba la correlación de fase, la anchura estéreo, el balance y la compatibilidad mono de una mezcla o un máster, en conjunto y por bandas, con vectorscopio en vivo y botón de mono.",
        lead="Cuánto abre de verdad tu mezcla, dónde se desmorona en mono y si los graves son seguros para un sistema de club.",
        short="Correlación, equilibrio entre mid y side y compatibilidad mono, en conjunto y por bandas."),
    "ab": dict(
        mini="B −1,6 dB", path=P + "reproductor-ab-referencia", name="Reproductor A/B de referencia", h1="Reproductor A/B de referencia",
        title="Reproductor A/B con tema de referencia, a igual sonoridad | Angelo Pillon",
        description="Compara tu mezcla con un tema de referencia a la misma sonoridad y cambia de uno a otro al instante. Incluye modo a ciegas. Funciona en tu navegador.",
        lead="Lo que suena más fuerte siempre parece mejor, así que la comparación solo es justa a igual sonoridad. Carga dos temas y cambia sin cortes.",
        short="Tu tema frente a una referencia, a igual sonoridad y sin cortes al cambiar."),
    "delay": dict(
        mini="124 BPM 484 ms", path=P + "calculadora-delay-reverb", name="Calculadora de delay y reverb", h1="Calculadora de tiempos de delay y reverb",
        title="BPM a ms: calculadora de delay y reverb con tap tempo | Angelo Pillon",
        description="Convierte BPM en tiempos de delay en milisegundos para figuras normales, con puntillo y tresillos, con pre-delay y decay de reverb, release de compresor y tap tempo.",
        lead="Escribe el tempo o márcalo con toques. Todos los valores están en milisegundos y se copian con un clic.",
        short="Marca el tempo y obtén tiempos de delay, pre-delay y decay en milisegundos."),
    "streaming": dict(
        mini="Spotify −4,9 dB", path=P + "calculadora-sonoridad-streaming", name="Sonoridad en streaming", h1="Calculadora de sonoridad en streaming",
        title="Sonoridad en streaming: calculadora para Spotify, Apple Music, YouTube | Angelo Pillon",
        description="Introduce los LUFS integrados y el true peak, o mide un archivo, y mira cuánto suben o bajan tu máster Spotify, Apple Music, YouTube, Tidal, Amazon Music y Deezer.",
        lead="La normalización decide a qué volumen suena de verdad tu máster. Aquí ves la ganancia que aplica cada plataforma y qué pasa con los picos.",
        short="Cuánto baja tu máster cada plataforma y qué pasa con los picos."),
    "camelot": dict(
        mini="8A 7A 9A 8B", path=P + "rueda-camelot", name="Rueda de Camelot", h1="Rueda de Camelot interactiva",
        title="Rueda de Camelot interactiva para mezcla armónica | Angelo Pillon",
        description="Elige una tonalidad o un código Camelot y mira todas las tonalidades compatibles para la mezcla armónica: adyacentes, relativa, subida de energía y cambio de semitono.",
        lead="Elige una tonalidad en la rueda. Las compatibles se iluminan, con el movimiento que te lleva a cada una.",
        short="Tonalidades compatibles para la mezcla armónica, desde cualquier tonalidad o código Camelot."),
    "royalties": dict(
        mini="100k  $400", path=P + "calculadora-royalties-streaming", name="Calculadora de royalties de streaming", h1="Calculadora de royalties de streaming",
        title="Calculadora de royalties: cuánto paga Spotify por stream | Angelo Pillon",
        description="Calcula cuánto generan tus streams en Spotify, Apple Music, YouTube Music, Amazon Music, Tidal y Deezer, y cuántas reproducciones necesitas para llegar a una cifra.",
        lead="Escribe tus streams por plataforma y verás una estimación de los royalties de grabación, antes y después de lo que se queda tu distribuidora o tu sello.",
        short="Lo que generan tus streams en cada plataforma y cuántos necesitas para una cifra."),
    "tuning": dict(
        mini="Fa1 43,7 Hz", path=P + "afinar-kick-808", name="Afinar kick y 808", h1="Tabla para afinar kick y 808",
        title="Afinar kick y 808: tabla de notas y frecuencias por tonalidad | Angelo Pillon",
        description="Encuentra las frecuencias de todas las notas de tu tonalidad entre 25 y 130 Hz, convierte Hz en notas y cents y reproduce tonos de referencia para afinar el bombo y el 808.",
        lead="Elige la tonalidad del tema. La tabla muestra dónde caen la tónica, la tercera y la quinta en el registro grave.",
        short="De notas a frecuencias, y las fundamentales graves que encajan con tu tonalidad."),
    "filesize": dict(
        mini="24/48  51,8 MB", path=P + "calculadora-tamano-audio", name="Tamaño de archivos de audio", h1="Calculadora de tamaño y bitrate de archivos de audio",
        title="Tamaño de un archivo de audio: WAV, AIFF, FLAC, MP3 y bitrate | Angelo Pillon",
        description="Calcula el tamaño y el bitrate de un archivo WAV, AIFF, FLAC, MP3 o AAC a partir de la frecuencia de muestreo, la profundidad de bits, los canales y la duración, y cuánto audio cabe en un espacio dado.",
        lead="Elige el formato y la duración: el tamaño y el bitrate se actualizan mientras escribes, junto a los formatos que más vas a entregar.",
        short="Tamaño y bitrate de archivos WAV, FLAC, MP3 y AAC, según formato y duración."),
    "tone": dict(
        mini="440 Hz  La4", path=P + "generador-de-tonos", name="Generador de tonos", h1="Generador de tonos online",
        title="Generador de tonos online: senoidal, barrido, ruido rosa y blanco | Angelo Pillon",
        description="Generador de tonos y frecuencias online y gratis: senoidal, triangular, cuadrada y diente de sierra de 20 Hz a 20 kHz, barridos, ruido rosa y blanco, por canal y a un nivel fijo en dBFS.",
        lead="Elige una forma de onda y una frecuencia y pulsa play. La nota, el periodo y la longitud de onda se actualizan al moverte.",
        short="Senoidal, barridos y ruido rosa de 20 Hz a 20 kHz, a un nivel fijo y por canal."),
    "speakers": dict(
        mini="I · D · fase", path=P + "prueba-altavoces-auriculares", name="Prueba de altavoces y auriculares", h1="Prueba de altavoces y auriculares",
        title="Prueba de altavoces y auriculares: izquierda/derecha, polaridad | Angelo Pillon",
        description="Comprueba tus altavoces o auriculares en un minuto: canal izquierdo y derecho, polaridad, hasta dónde bajan los graves, hasta dónde llegan los agudos y un barrido completo de 20 Hz a 20 kHz.",
        lead="Antes de fiarte de una mezcla, comprueba con qué la escuchas. Cinco pruebas cortas, empezando con el volumen bajo.",
        short="Izquierda y derecha, polaridad, límites de graves y agudos y un barrido completo, para altavoces y auriculares."),
    "metronome": dict(
        mini="120 BPM  4/4", path=P + "metronomo-online", name="Metrónomo", h1="Metrónomo online con tap tempo",
        title="Metrónomo online gratis: tap tempo, acentos y subdivisiones | Angelo Pillon",
        description="Metrónomo online gratuito, preciso a la muestra: de 30 a 300 BPM, tap tempo, de 1 a 12 tiempos por compás, acentos, corcheas, tresillos y semicorcheas. Funciona también en el móvil.",
        lead="Ajusta el tempo, o márcalo con toques, y pulsa iniciar. El clic se programa sobre el reloj de audio, así que se mantiene estable.",
        short="Un clic estable de 30 a 300 BPM, con tap tempo, acentos y subdivisiones."),
    "db": dict(
        mini="−6 dB = ×0,5", path=P + "calculadora-decibelios", name="Calculadora de decibelios", h1="Calculadora de decibelios para audio",
        title="Calculadora de decibelios: dB a relación, suma de niveles, dBu y dBV | Angelo Pillon",
        description="Convierte decibelios en relaciones de amplitud y de potencia, suma niveles en dB, pasa entre dBu, dBV y voltios y calcula cuánto cae el nivel con la distancia. Gratis, en tu navegador.",
        lead="Cuatro pequeñas calculadoras para las cuentas con decibelios que salen en cada sesión. Escribe en cualquier campo y los demás se actualizan.",
        short="De decibelios a relaciones, suma de niveles, dBu, dBV y voltios, y nivel con la distancia."),
    "notes": dict(
        mini="La4 440 Hz", path=P + "tabla-frecuencias-notas", name="Tabla de frecuencias de las notas", h1="Tabla de frecuencias de las notas y conversor de Hz a nota",
        title="Frecuencias de las notas musicales: tabla y conversor de Hz a nota | Angelo Pillon",
        description="La frecuencia de cada nota de Do0 a Si8, con números MIDI, un conversor de Hz a nota con cents y cualquier afinación de referencia de 432 a 444 Hz. Haz clic en una nota para oírla.",
        lead="Todas las notas con su frecuencia, en una tabla. Convierte una frecuencia en la nota más cercana, o una nota en hercios.",
        short="La frecuencia de cada nota de Do0 a Si8, con un conversor de Hz a nota."),
}

L = {}
L["meter"] = dict(
    target="Objetivo", integrated="Integrada", stmax="Short-term máx.", mmax="Momentary máx.", tp="True peak", sp="Pico de muestra", corr="Correlación", tempo="Tempo", key="Tonalidad",
    width="Anchura (S/M)", duration="Duración", loudest="Punto más fuerte en", plr="PLR",
    vQuiet="Demasiado bajo para calcular una sonoridad integrada con puerta.", vOn="La sonoridad integrada está en tu objetivo de {t} LUFS.",
    vOver="{d} LU por encima de tu objetivo de {t} LUFS.", vUnder="{d} LU por debajo de tu objetivo de {t} LUFS.",
    tpOver="Con un true peak de {tp} dBTP habrá clipping tras la codificación con pérdida.", tpEdge="Un true peak de {tp} dBTP está en el límite del techo de −0,3 a −0,2 dBTP.", tpOk="Un true peak de {tp} dBTP es seguro.",
    plrDense="muy denso", plrLoud="denso", plrBal="equilibrado", plrDyn="dinámico",
    cClip="Clipping", cClipYes="{n} tramos de muestras a fondo de escala", cTp="Techo de true peak", cTpOver="Por encima de −0,1 dBTP: baja el techo del limitador",
    cTpEdge="Entre −0,35 y −0,1 dBTP", cTpOk="Por debajo de −0,35 dBTP", cPlr="Pico frente a sonoridad", cPhase="Fase", cPhaseBad="Correlación negativa: hay partes que se cancelan en mono",
    cPhaseWide="Muy ancho: compruébalo en mono", cPhaseOk="Correcta", cMono="Doble mono", cMonoYes="Izquierda y derecha son idénticas", cDc="Offset de continua (DC)",
    cFloor="Pasajes más bajos", cLoud="Momento más fuerte", cKey="Tonalidad estimada", conf_High="confianza alta", conf_Medium="confianza media", conf_Low="confianza baja",
    refDone="Referencia medida: {name}", needMain="Mide primero tu propio tema.", reportCopied="Informe copiado", measuredWith="Medido con",
    t_stream="Streaming −14", t_apple="Apple −16", t_club="Club −9", t_custom="Personalizado", copy_report="Copiar informe",
    h_timeline="Sonoridad short-term", h_wave="Forma de onda", h_platforms="Cómo sonará en las plataformas", h_checks="Comprobaciones", h_compare="Comparar con una referencia",
    th_platform="Plataforma", th_ref="Referencia", th_gain="Ganancia", th_peak="Pico después", th_note="Nota", th_metric="Medida", th_yours="Tu tema", th_refcol="Referencia", th_diff="Diferencia",
    drop_ref="Suelta un tema de referencia para compararlo con el tuyo.", tempo_unit="BPM",
)
L["keybpm"] = dict(
    key="Tonalidad", cam="Camelot", tempo="Tempo", rel="Relativa", conf="Confianza", maj="mayor", min="menor",
    notes_maj=["Do", "Re♭", "Re", "Mi♭", "Mi", "Fa", "Fa♯", "Sol", "La♭", "La", "Si♭", "Si"], notes_min=["Do", "Do♯", "Re", "Mi♭", "Mi", "Fa", "Fa♯", "Sol", "Sol♯", "La", "Si♭", "Si"],
    halfdouble="Mitad {h} · doble {d}", compat="Mezcla bien con", open_wheel="Abrir en la rueda de Camelot", open_delay="Tiempos de delay a este tempo",
    noTempo="Sin pulso estable", tooShort="Menos de 15 segundos: demasiado corto para estimar el tempo.", empty="Suelta un tema para ver su tonalidad y su tempo.",
    conf_High="alta", conf_Medium="media", conf_Low="baja", copyAll="Copiar tonalidad y BPM", lowNote="Confianza baja: comprueba la tonalidad de oído sobre la línea de bajo.",
)
L["stereo"] = dict(
    r_corr="Correlación media", r_cmin="Correlación mínima", r_neg="Tiempo bajo cero", r_bal="Balance", r_width="Anchura (S/M)", r_mono="Suma a mono",
    band0="Sub", band1="Graves", band2="Medios graves", band3="Medios", band4="Presencia", band5="Aire", th_band="Banda", th_corr="Correlación", th_width="Anchura", th_share="Energía",
    h_bands="Por bandas", h_tl="Correlación en el tiempo", h_scope="Vectorscopio, los 8 segundos más fuertes", h_notes="Qué significa", h_live="Escuchar",
    nMonoFile="El archivo es mono o doble mono: no hay imagen estéreo que comprobar.",
    nLowWide="Los graves están abiertos: por debajo de 200 Hz deberían ser casi mono para vinilo y sistemas de club.",
    nNeg="El {p}% del tema tiene correlación negativa: esas partes pierden nivel o desaparecen en mono.",
    nMonoLoss="Sumado a mono, el tema cae {d} LU: más que los 3 LU de un material totalmente descorrelacionado.",
    nBal="El canal {s} suena {d} dB más fuerte.", left="izquierdo", right="derecho",
    nOk="El campo estéreo está sano: buena correlación, graves seguros en mono y balance centrado.",
    m_stereo="Estéreo", m_mono="Mono", m_side="Side", live_corr="Correlación en vivo",
)
L["ab"] = dict(
    a="A, tu tema", b="B, referencia", empty="Ningún tema cargado", applied="igualado con {g}", hidden="Oculto para la escucha a ciegas",
    ready="Listo. Pulsa play y cambia con A, B o X.", addOther="Cargado. Añade el otro tema.", match="Igualar sonoridad", blind="Modo a ciegas", reveal="Revelar",
    revealed="El 1 era {one}, el 2 era {two}.", keys="Teclas: espacio reproduce y pausa, A y B eligen, X cambia.",
)
L["delay"] = dict(
    bpm="Tempo (BPM)", tap="Tap tempo", tapMore="Sigue marcando", taps="{n} toques", half="Mitad", double="Doble", note="Figura", straight="Normal", dotted="Con puntillo", triplet="Tresillo",
    rate="Frecuencia de LFO", h_delay="Tiempos de delay", h_reverb="Reverb", h_dyn="Dinámica", pre="Pre-delay", decay="Decay", total="Total", range_from="Desde", range_to="Hasta",
    rvTight="Corta", rvSmall="Sala pequeña", rvMedium="Sala mediana", rvLarge="Sala grande", dynComp="Release del compresor", dynSide="Ducking por sidechain", dynGate="Hold de la puerta",
    copiedMs="Copiado: {v}", click_copy="Haz clic en un valor para copiarlo.", space_tap="La barra espaciadora también marca el tempo.",
)
L["tuning"] = dict(
    root_l="Tonalidad", mode_l="Modo", minor="menor", major="mayor", a4="Referencia La4 (Hz)", vol="Volumen del tono", note="Nota", freq="Frecuencia", role="Función",
    root="Tónica", fifth="Quinta", third="Tercera", h_chart="Notas graves de esta tonalidad", h_conv="De Hz a nota", hz="Frecuencia (Hz)", inTune="afinada", cents="cents",
    warn="Los tonos de referencia son senoidales puras en el rango sub: empieza con el volumen bajo, sobre todo con auriculares.",
)
L["streaming"] = dict(
    i="Sonoridad integrada (LUFS)", tp="True peak (dBTP)", th_platform="Plataforma", th_ref="Referencia", th_gain="Ganancia", th_out="Suena a", th_peak="Pico después", th_note="Nota",
    sDown="En Spotify este máster suena {g} dB más bajo de como lo hiciste.", sUp="En Spotify este máster puede subirse unos {g} dB.", sOn="En Spotify este máster suena al nivel al que lo hiciste.",
    tpOver="True peak por encima de −0,1 dBTP: la codificación con pérdida producirá clipping. Baja el techo del limitador.",
    tpEdge="True peak en el límite: de −0,3 a −0,2 dBTP con un buen limitador true peak es el techo seguro.",
    tpLow="True peak muy por debajo de −1 dBTP: queda nivel sin aprovechar.", tpOk="El true peak está en un rango seguro.", measure="O mide un archivo",
)
L["camelot"] = dict(
    pick="Tonalidad", minor="menor", major="mayor", th_code="Código", th_key="Tonalidad", th_move="Movimiento", k_same="Misma tonalidad", k_adj="Un paso: la mezcla más segura",
    k_rel="Relativa mayor o menor: cambio de carácter", k_boost="Dos pasos arriba: subida de energía", k_semi="Un semitono arriba: subida dramática",
)
L["royalties"] = dict(
    th_platform="Plataforma", th_rate="Por 1.000 streams ($)", th_streams="Streams", th_earn="Estimación", share="Parte de la distribuidora o del sello (%)",
    single="Son los streams de un solo tema en los últimos 12 meses (aplica el mínimo de 1.000 streams de Spotify)",
    total="Streams totales", gross="Royalties brutos", yours="Tu parte", avg="Media por 1.000", perStream="Por stream", target="Objetivo ($)", needSpotify="Solo en Spotify",
    needMix="Con tu reparto de plataformas", streamsUnit="streams", threshold="Con menos de 1.000 streams en 12 meses, un tema no genera royalties de grabación en Spotify.",
    reset="Reparto típico de 100.000 streams", clearBtn="Borrar", summary="{s} streams generan unos {g} en royalties de grabación: {y} para ti tras una parte del {p}%.",
    summaryAll="{s} streams generan unos {g} en royalties de grabación.", h_target="Cuántos streams para una cifra", h_table="Streams y tarifas por plataforma",
)
L["filesize"] = dict(
    dec=",", fmt="Formato", pcm="WAV / AIFF (sin comprimir)", flac="FLAC (sin pérdida)", mp3="MP3", aac="AAC / M4A", sr="Frecuencia de muestreo", bits="Profundidad de bits", f32="32 bits flotante",
    ch="Canales", mono="Mono", stereo="Estéreo", s51="5.1", s71="7.1", br="Bitrate", dur="Duración", min="min", sec="s", size="Tamaño del archivo", bitrate="Bitrate", perMin="Por minuto",
    win="Windows lo muestra como {v}", flacRange="Un FLAC suele quedar entre {a} y {b}, según el material.",
    over4="Supera el límite de 4 GB de un archivo WAV estándar: usa RF64 o BWF64, o divide el archivo.", h_cmp="La misma duración en otros formatos", th_fmt="Formato", th_size="Tamaño",
    th_br="Bitrate", h_fit="Cuánto cabe", space="Espacio (GB)", fits="{m} de audio en este formato.", cd="CD de audio: de 74 a 80 minutos a 16 bits / 44,1 kHz, unos 700 MB.", bit="bits",
)
L["tone"] = dict(
    wave="Forma de onda", sine="Senoidal", triangle="Triangular", square="Cuadrada", sawtooth="Diente de sierra", pink="Ruido rosa", white="Ruido blanco", freq="Frecuencia (Hz)", level="Nivel",
    chan="Canal", ch_l="Izquierdo", ch_both="Ambos", ch_r="Derecho", presets="Frecuencias habituales", stop="Parar", oct_down="Una octava abajo", oct_up="Una octava arriba",
    r_note="Nota más cercana", r_period="Periodo", r_wave="Longitud de onda en el aire", inTune="afinada", cents="cents", h_sweep="Barrido de frecuencias", sw_from="Desde (Hz)", sw_to="Hasta (Hz)",
    sw_dur="Duración (s)", sw_start="Iniciar barrido", sw_stop="Parar barrido", sw_now="Barrido: ahora en {f}",
    warn="Empieza con el volumen bajo, sobre todo con auriculares. Los tonos puros y el ruido cansan a nivel alto, y las frecuencias muy graves o muy agudas pueden dañar los altavoces.",
    sw_idle="El barrido recorre las frecuencias de forma logarítmica, así que cada octava dura lo mismo.",
    noise_note="El ruido no tiene altura: la frecuencia y el barrido se aplican a las cuatro formas de onda.", space="La barra espaciadora reproduce y para.", notes=NOTES,
)
L["speakers"] = dict(
    dec=",", vol="Volumen de la prueba", warn="Empieza bajo y sube el volumen poco a poco. Para enseguida si un altavoz vibra o distorsiona.",
    h_lr="1. Izquierda y derecha",
    lr_text="Cada botón reproduce tres ráfagas cortas de ruido rosa. Izquierda debe salir solo del altavoz o del auricular izquierdo, derecha solo del derecho, y ambos de un punto exactamente en el centro.",
    left="Izquierda", both="Ambos", right="Derecha", h_pol="2. Polaridad",
    pol_text="En fase, el ruido se queda en un punto compacto en el centro, con todos los graves. Fuera de fase se vuelve ancho y hueco, y en altavoces los graves adelgazan. Si ocurre al revés, uno de los altavoces está conectado con la polaridad invertida.",
    in_phase="En fase", out_phase="Fuera de fase", h_bass="3. Hasta dónde bajan los graves",
    bass_text="Empieza en 100 Hz y ve bajando. El último tono que oigas con claridad sin subir el volumen marca más o menos dónde se acaba tu sistema. Un traqueteo o un ruido de aleteo indica que el altavoz ha pasado su límite.",
    h_treble="4. Hasta dónde llegan los agudos",
    treble_text="Sube desde 8 kHz. El punto donde el tono desaparece depende de los altavoces y de tus oídos: el límite superior del oído baja con la edad, y en la mayoría de los adultos está entre unos 12 y 17 kHz.",
    h_sweep="5. Barrido completo",
    sweep_text="Veinte segundos de 20 Hz a 20 kHz a nivel constante. Fíjate en las notas que sobresalen, en los huecos y en los zumbidos y vibraciones de la sala.",
    sweep_start="Reproducir el barrido", sweep_name="Barrido", stop="Parar", now="{what}: ahora en {f}", playing="Sonando: {what}", idle="No suena nada.",
)
L["metronome"] = dict(
    bpm="Tempo (BPM)", start="Iniciar", stop="Parar", tap="Tap tempo", tapMore="Sigue marcando", taps="{n} toques", beats="Tiempos por compás", sub="Subdivisión", sub1="Negras", sub2="Corcheas",
    sub3="Tresillos", sub4="Semicorcheas", accent="Acento en el primer tiempo", vol="Volumen del clic", r_beat="Un tiempo", r_bar="Un compás", r_mark="Indicación de tempo",
    keys="La barra espaciadora inicia y para. La T marca el tempo.", slower="Más lento", faster="Más rápido",
)
L["db"] = dict(
    h_ratio="Decibelios y relaciones", db="Decibelios (dB)", amp="Relación de amplitud (×)", pow="Relación de potencia (×)", ratio_out="amplitud al {a}%, potencia al {p}%.",
    h_sum="Suma de niveles", sum_text="Escribe el nivel de cada fuente en dB.", src="Fuente {n}", add="Añadir una fuente", remove="Quitar la última", sum_inc="Señales distintas",
    sum_inc_note="No correlacionadas: dos instrumentos, dos fuentes de ruido.", sum_coh="Señales idénticas en fase",
    sum_coh_note="La misma señal dos veces: una pista duplicada, los dos altavoces con material mono.", h_volt="dBu, dBV y voltios", dbu="dBu", dbv="dBV", volt="Voltios RMS",
    pro="+4 dBu, nivel de línea profesional", cons="−10 dBV, nivel de línea doméstico", h_dist="Nivel y distancia", l1="Nivel a la primera distancia (dB SPL)", d1="Primera distancia (m)",
    d2="Segunda distancia (m)", dist_out="{l} dB SPL a {d} m: {c} dB.",
    dist_note="Campo libre y fuente puntual: −6 dB cada vez que se dobla la distancia. Una sala pierde menos, por sus reflexiones.",
)
L["notes"] = dict(
    a4="Referencia La4 (Hz)", acc="Alteraciones", sharp="Sostenidos", flat="Bemoles", vol="Volumen del tono", h_hz="De Hz a nota", hz="Frecuencia (Hz)", h_note="De nota a Hz", note="Nota",
    octave="Octava", midi="Nota MIDI", inTune="afinada", cents="cents", r_note="Nota más cercana", r_freq="Frecuencia", r_wave="Longitud de onda en el aire", exact="{n} son exactamente {f} Hz.",
    h_chart="Todas las notas de Do0 a Si8",
    chart_note="Haz clic en una frecuencia para oírla y enviarla al conversor. Las octavas siguen la notación científica, la de los DAW: el Do central es Do4, es decir, C4.",
    th_note="Nota", sharps=NOTES, flats=FLATS,
)
