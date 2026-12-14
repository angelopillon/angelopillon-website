=== hub ===
## Por qué existen estas herramientas

Mido cosas todos los días: la sonoridad antes y después del mastering, la correlación de una mezcla muy abierta, el tiempo de un delay, la afinación de un bombo. Estas son las versiones de esas comprobaciones que quería poder dar a mis clientes: gratis, sin registro y sin subir a ningún sitio la música inédita de nadie.

## Cómo funcionan

Todas las herramientas funcionan en tu navegador. Los archivos de audio se decodifican y se analizan en tu ordenador con la Web Audio API y nunca se envían a un servidor. Las herramientas que producen sonido, el generador de tonos, la prueba de altavoces y el metrónomo, también lo sintetizan directamente en el navegador.

## Lo que no sustituyen

Un medidor te dice dónde está un tema, no si suena bien. Usa los números para comprobar lo que oyes y luego fíate de tus oídos. Cuando los números y tus oídos no coinciden y no sabes por qué, ese es exactamente el tipo de problema que resuelvo en mezcla y mastering.

=== meter ===
## Qué significan los números

- **Integrada** es la sonoridad de todo el tema, con una puerta para que el silencio y las intros suaves no la bajen. Es el número que usan las plataformas de streaming para fijar tu nivel de reproducción.
- **Short-term máx.** es el tramo de 3 segundos más fuerte, normalmente el drop o el estribillo. **Momentary máx.** son los 400 ms más fuertes.
- **True peak** (pico real) es el punto más alto de la forma de onda reconstruida, medido con sobremuestreo ×4 como indica la BS.1770. **Pico de muestra** es el valor de muestra más alto. Cuando el true peak marca más, la onda sobrepasa entre muestras.
- **LRA**, el rango de sonoridad, es la distancia entre las partes más suaves y las más fuertes: del percentil 10 al 95 de la sonoridad short-term, como en EBU Tech 3342.
- **Anchura (S/M)** compara la señal side con la mid. Cuanto más baja, más estrecha.
- **Tonalidad** y **tempo** son estimaciones, con un nivel de confianza para la tonalidad. Tómalas como punto de partida.

## Los objetivos son referencias, no metas

Los botones de objetivo (Streaming −14, Apple −16, Club −9 o un valor propio) solo fijan con qué se compara la lectura. Una plataforma de streaming reproduce a −14 un máster de −9 LUFS; no premia al máster que llega ahí por su cuenta. La tabla de plataformas muestra qué hace cada servicio con tu archivo: la ganancia que aplica, el nivel al que suena y dónde acaban los picos.

## Comprobaciones y comparación

Las comprobaciones avisan de clipping, offset de continua, problemas de fase y de mono, una relación pico-sonoridad inusual y un true peak por encima del techo. Yo masterizo con un techo de true peak de −0,3 a −0,2 dBTP y un limitador true peak; el porqué está en [How loud should your master be](/how-loud-should-your-master-be) (en inglés).

Suelta una referencia comercial en el panel de comparación para ver los dos temas lado a lado. Igualar la sonoridad short-term de tu drop con la de la referencia te dice más que igualar la integrada.

## Precisión y privacidad

El medidor decodifica tu archivo en el navegador, lo remuestrea a 48 kHz y aplica la ponderación K, la puerta y el sobremuestreo de true peak de la ITU-R BS.1770-4. Una senoidal estéreo de 997 Hz a −20 dBFS marca −20,0 LUFS, como debe ser. Tu audio nunca sale de tu ordenador.

=== stereo ===
## Qué mide

- **Correlación media y mínima:** cuánto se parecen los canales izquierdo y derecho, de +1 (mono) pasando por 0 (sin relación) hasta −1 (polaridad opuesta).
- **Tiempo bajo cero:** la parte del tema con correlación negativa. Esos momentos pierden nivel, o desaparecen, en mono.
- **Balance:** si un canal suena más fuerte que el otro.
- **Anchura (S/M):** la energía del side en relación con la del mid.
- **Suma a mono:** cuánto baja el tema al sumarlo a mono, en LU. Un material totalmente descorrelacionado pierde 3 LU; una pérdida mayor indica contenido fuera de fase.
- **Por bandas:** correlación, anchura y parte de la energía en seis bandas, del sub al aire.
- **Correlación en el tiempo** y un **vectorscopio** de los ocho segundos más fuertes, para encontrar exactamente dónde se rompe la imagen.

## Cómo leerlo

Una mezcla sana se mueve casi siempre entre +0,3 y +0,9. Las caídas breves hacia cero en las colas de reverb son normales. Por debajo de 200 Hz, la correlación debería mantenerse por encima de +0,7: los sistemas de club suman el sub a mono, y unos graves abiertos pierden fuerza justo en los sistemas donde más importan. El analizador avisa cuando hay correlación negativa en más del 5% del tema y cuando la pérdida en mono supera los 3,5 LU.

## Escucha lo que desaparece

Cambia entre **Estéreo**, **Mono** y **Side** mientras suena el tema. La señal side es exactamente lo que se cancela al sumar a mono: si ahí oyes el bombo, el bajo o la voz principal, algo está fuera de fase.

El análisis y la reproducción se hacen en tu navegador. No se sube nada.

=== ab ===
## Por qué importa igualar la sonoridad

Un tema que suena 1 dB más fuerte parece más lleno, más brillante y más emocionante, aunque no sea mejor. Comparar tu mezcla con una referencia masterizada sin igualar la sonoridad es la forma más habitual de tomar decisiones equivocadas. Este reproductor mide la sonoridad integrada de los dos temas y aplica la ganancia que los iguala antes de que los oigas.

## Cómo se usa

1. Carga tu tema como A y una referencia como B. Sirven WAV, AIFF, FLAC y MP3.
2. Deja activado **Igualar sonoridad**. La ganancia aplicada a cada tema aparece bajo su nombre.
3. Pulsa play y cambia con los botones o con el teclado: espacio reproduce y pausa, A y B eligen, X cambia. Los dos temas mantienen la misma posición, así que comparas el mismo momento.
4. Activa el **Modo a ciegas** para ocultar cuál es cuál. Escucha, decide y luego pulsa **Revelar**.

## En qué fijarte

Empieza por los graves: al mismo nivel, ¿tu bombo es tan claro y tu bajo tan sólido como los de la referencia? Luego la voz: ¿está igual de adelante? Luego los agudos: ¿la referencia es más suave, o más abierta? Una diferencia que sigues oyendo a igual sonoridad es una diferencia real.

Elige referencias recientes de tu género. Todo funciona en local; los archivos nunca se suben.

=== delay ===
## La tabla de delay

Cada fila es una figura a tu tempo, en milisegundos, en tres versiones: normal, con puntillo (una vez y media más larga) y tresillo (dos tercios). La última columna da el mismo valor como frecuencia en hercios, para LFO, trémolo y auto-pan. Haz clic en cualquier valor para copiarlo.

Los delays de negra se asientan con el groove. Las corcheas con puntillo crean ese patrón rodante de tantos discos de pop y de dance. Los tresillos se balancean contra una batería recta. En una voz, una corchea o una negra, filtrada para que solo se repitan los medios, no estorba a la frase siguiente.

## Reverb y dinámica

La tabla de reverb da un pre-delay y un decay para cuatro tamaños de sala, de modo que la cola termine en el tiempo en lugar de emborronar el golpe siguiente. Un pre-delay más largo mantiene la fuente cerca y le da espacio a la vez.

La tabla de dinámica propone rangos de release para compresores, ducking por sidechain y puertas, ligados al tempo. Un release que se recupera justo antes del siguiente tiempo hace que el compresor respire con el groove y no contra él.

## Tap tempo

Si no conoces los BPM, pulsa el botón grande, o la barra espaciadora, al ritmo del tema. Unos pocos toques dan una lectura estable. Usa mitad y doble para pasar entre sensaciones de half-time y double-time.

Estos valores son puntos de partida: un arreglo cargado suele pedir colas más cortas de lo que sugiere la aritmética.

=== tuning ===
## La tabla

Elige la tónica y el modo de tu tema. La tabla lista las notas graves de esa tonalidad, del sub profundo a los medios graves, con su frecuencia y su función: tónica, tercera o quinta. Son las alturas en las que puede asentarse el cuerpo de un bombo o un 808 sin pelearse con la armonía. Reproduce cualquiera para oírla contra tu tema, empezando con el volumen bajo: son senoidales puras.

## De Hz a nota

Escribe una frecuencia, por ejemplo la fundamental de tu bombo leída en un analizador de espectro, y el conversor muestra la nota más cercana y cuántos cents está alta o baja. Reafina el sample esa cantidad en tu sampler.

## Afinación de referencia y notación

El valor por defecto es La = 440 Hz. Si un proyecto se afinó a 432 o 442 Hz, cámbialo y todas las frecuencias se recalculan.

La tabla usa la notación científica, en la que el Do central es C4. Ableton, Logic, Pro Tools y Cubase suelen llamar C3 a esa nota, y FL Studio la llama C5. Si tu DAW muestra otro número de octava, fíate de la frecuencia.

=== streaming ===
## Cómo funciona el cálculo

Introduce la sonoridad integrada y el true peak de tu máster, o suelta el archivo y deja que la página lo mida. Para cada plataforma, la tabla muestra su nivel de referencia, la ganancia que aplica, el nivel al que suena tu tema y dónde queda el true peak después de esa ganancia.

- **Más fuerte que la referencia:** la plataforma baja el tema. No cambia nada más.
- **Más bajo que la referencia:** Spotify y Apple Music lo suben solo hasta donde permiten los picos; YouTube, Tidal, Amazon Music y Deezer no lo suben.
- **Spotify Loud**, a −11 LUFS, sube los temas más bajos contra un limitador que actúa a −1 dB.
- **Beatport y la reproducción en club** no aplican normalización: lo que entregas es lo que suena.

## De dónde salen los valores

Spotify documenta su normalización con detalle: −14 LUFS en Normal, el modo por defecto, −11 en Loud y −19 en Quiet, dejando 1 dB de margen de true peak cuando sube un tema. Sound Check de Apple Music trabaja a −16. Las cifras de YouTube, Tidal y Amazon Music (en torno a −14) y de Deezer (en torno a −15) proceden de documentación más breve y de mediciones. Son referencias fiables, y pueden cambiar con el tiempo.

## Qué hacer con ello

A un máster que se baja 5 dB no se le penaliza: suena al mismo nivel que todo lo demás, con la densidad que tenga. La pregunta útil no es cómo llegar a −14, sino cómo suena tu tema junto a los demás cuando todos suenan a −14. Para oírlo, compáralo con una referencia a igual sonoridad en el [reproductor A/B de referencia](/es/herramientas/reproductor-ab-referencia).

=== camelot ===
## Cómo funciona la rueda

El sistema Camelot da a cada tonalidad un código del 1 al 12, con A para las menores y B para las mayores. Los códigos vecinos comparten casi todas sus notas, así que mezclar entre ellos suena natural. Haz clic en una tonalidad de la rueda y se iluminan las compatibles, con el tipo de movimiento:

- **Mismo código:** la misma tonalidad, la mezcla más suave.
- **Un paso a cada lado**, por ejemplo de 8A a 7A o 9A: el cambio más seguro.
- **Mismo número, otra letra**, de 8A a 8B: la relativa mayor o menor, un cambio de carácter.
- **Dos pasos arriba:** una subida de energía que funciona durante unos compases.
- **Un semitono arriba:** una subida dramática, mejor en un breakdown.

## Averiguar la tonalidad de un tema

Si no conoces la tonalidad, el [detector de tonalidad y BPM](/es/herramientas/tonalidad-bpm) la estima a partir del archivo, con un nivel de confianza. La detección de tonalidad en música electrónica densa es buena, no perfecta: confírmala de oído sobre la línea de bajo.

## También para productores

La rueda no es solo para DJ. Componer en una tonalidad vecina a las que pinchan tus DJ favoritos hace que tu tema sea más fácil de mezclar, y la rueda ayuda a elegir la tonalidad de un remix o de un edit. Más en [The Camelot wheel and harmonic mixing](/camelot-wheel-harmonic-mixing) (en inglés).

=== keybpm ===
## Cómo funciona la detección

La página decodifica tu archivo en el navegador y lo analiza dos veces. Para la **tonalidad**, construye un perfil de croma, es decir, cuánta energía cae en cada una de las doce notas a lo largo de todo el tema, y lo compara con los perfiles de las 24 tonalidades mayores y menores. Gana la más parecida, y la distancia con la segunda se convierte en el nivel de confianza. Para el **tempo**, sigue los ataques del tema, los momentos en que la energía salta, y busca el periodo con el que se repiten con más regularidad.

## Hasta dónde fiarse

- **Confianza alta:** en la mayoría del pop, house, techno y hip-hop la tonalidad sale bien a la primera. Compruébala de todos modos sobre la línea de bajo.
- **Media o baja:** el tema cambia de tonalidad, se apoya en una escala modal o está hecho más de baterías y ruido que de notas. Toca la tónica en un teclado sobre el drop y fíate de tus oídos.
- **Tempo:** un beat de trap en half-time puede leerse como 70 o como 140 BPM, y las dos lecturas son correctas. Por eso se muestran los valores mitad y doble.

## Qué hacer con el resultado

El código Camelot te dice qué temas mezclan armónicamente con este: las tonalidades compatibles aparecen bajo el resultado y se abren en la [rueda de Camelot](/es/herramientas/rueda-camelot). El tempo se abre en la [calculadora de delay y reverb](/es/herramientas/calculadora-delay-reverb), para que los delays y las colas de reverb caigan en la rejilla. Si además necesitas sonoridad y true peak, el [medidor LUFS](/es/herramientas/medidor-lufs) los mide junto con la tonalidad y el tempo.

=== royalties ===
## De dónde salen las tarifas

Los valores por defecto son los pagos medios por 1.000 streams a artistas independientes en 2024, según el informe de economía de la música de Duetti: unos 8,80 $ en Amazon Music, 6,80 $ en Tidal, 6,20 $ en Apple Music, 4,80 $ en YouTube Music y Deezer, y 3,00 $ en Spotify. Son medias: tu tarifa real depende de dónde viven tus oyentes, de cuántos pagan una suscripción y del mes del año. Todas las tarifas de la tabla se pueden editar, así que puedes pegar las cifras de las liquidaciones de tu propia distribuidora.

## Qué incluye la estimación y qué no

- **Incluido:** los royalties de grabación, la parte que se paga por el máster y que te llega a través de tu distribuidora o tu sello.
- **Parte de la distribuidora o del sello:** una distribuidora de tarifa fija no se queda nada por stream, una de comisión suele quedarse entre el 10 y el 20%, y un sello se queda lo que diga tu contrato.
- **No incluido:** los derechos editoriales de autores y editores, que se pagan aparte a través de las entidades de gestión, y el coste de comprar o usar samples.
- **El mínimo de Spotify:** desde 2024 un tema necesita al menos 1.000 streams en 12 meses para generar royalties de grabación en Spotify. Con la casilla marcada, la calculadora lo aplica.

## Por qué el sonido sigue importando

El número de streams depende de cuántas veces vuelve la gente a escuchar el tema y de cuántas playlists lo conservan. Un máster que aguanta junto a los demás temas de una playlist, una vez que la normalización lo ha llevado todo al mismo nivel, es la parte de esa ecuación que controlas en el estudio. Más sobre cómo se reparte el dinero en [How much does Spotify pay per stream?](/how-much-does-spotify-pay-per-stream) (en inglés).

=== filesize ===
## Cómo se calcula el tamaño

Un archivo WAV o AIFF sin comprimir es pura aritmética: frecuencia de muestreo × profundidad de bits × canales da los bits por segundo, y la duración hace el resto. Tres minutos de audio estéreo a 24 bits y 48 kHz son 288.000 bytes por segundo, unos 51,8 MB. Los archivos MP3 y AAC tienen un bitrate fijo, así que su tamaño depende solo de ese bitrate y de la duración. FLAC no pierde calidad pero comprime, y cuánto depende de la música: los másteres densos y fuertes comprimen menos que las grabaciones acústicas suaves.

## MB o MiB

La calculadora muestra los tamaños en megabytes decimales, como los cuentan macOS y los fabricantes de discos. Windows divide entre 1.024 en lugar de entre 1.000 y muestra un número menor para el mismo archivo: los dos valores están en la página.

## Qué formato entregar

- **A un ingeniero de mezcla o de mastering:** WAV o AIFF a la frecuencia de muestreo de la sesión, a 24 bits o 32 bits flotante, nunca MP3. Cómo exportar bien las pistas está en [Export tracks for mixing and mastering](/export-tracks-for-mixing-and-mastering) (en inglés).
- **A una distribuidora:** normalmente WAV a 16 o 24 bits y 44,1 kHz o más, según sus especificaciones. La lista completa está en [Master delivery formats](/master-delivery-formats) (en inglés).
- **Más de 4 GB:** un archivo WAV estándar no puede pasar de 4 GB. Las grabaciones multipista largas a frecuencias de muestreo altas necesitan RF64 o BWF64.

=== tone ===
## Para qué sirve un generador de tonos en un estudio

Un tono puro es la señal de prueba más simple que existe, y justo por eso enseña cosas que la música esconde. Con una senoidal encuentras la frecuencia en la que tu sala retumba, el punto en el que un altavoz empieza a vibrar o la nota en la que cae una resonancia de una grabación. Pásala por un plugin de saturación y mira en un analizador qué armónicos añade.

## Formas de onda y ruido

- La **senoidal** contiene solo la fundamental: la señal para medir, afinar y comprobar un sistema de oído.
- La **triangular, la cuadrada y el diente de sierra** contienen armónicos, de la suave triangular al brillante diente de sierra. Son los ladrillos de la síntesis sustractiva.
- El **ruido rosa** tiene la misma energía en cada octava, así que suena equilibrado: la señal habitual para ajustar el nivel de los monitores y comparar altavoces.
- El **ruido blanco** tiene la misma energía en cada frecuencia y suena más brillante.

## El nivel

En las cuatro formas de onda, el nivel es el pico en dBFS. Una senoidal a −18 o −20 dBFS es el tono de referencia clásico para alinear equipos y convertidores. En el ruido es el nivel RMS, medido como en una senoidal: el ruido rosa a −20 dBFS es la señal estándar para calibrar tu nivel de escucha. El ruido tiene picos altos, así que su nivel no puede subirse hasta 0 dBFS.

## Barrido, periodo y longitud de onda

El barrido pasa de una frecuencia a la otra de forma logarítmica, así que cada octava dura lo mismo. Reprodúcelo bajito en tus monitores y fíjate en las notas que suben o casi desaparecen: ahí están los modos y las cancelaciones de tu sala. La longitud de onda ayuda a entenderlo: 100 Hz miden 3,43 m en el aire, y por eso las salas pequeñas reaccionan tanto en los graves. Qué hacer con la sala está en [Home studio acoustic treatment](/home-studio-acoustic-treatment) (en inglés).

=== speakers ===
## Por qué comprobar tu escucha

Cada decisión de mezcla depende de lo que te enseñan tus altavoces o tus auriculares. Unos canales cruzados, un altavoz conectado con la polaridad invertida o unos graves que se acaban en 60 Hz pueden pasar años sin que los notes mientras escuchas música, y aun así tuercen cada juicio. Las cinco pruebas llevan más o menos un minuto en total.

## Las cinco pruebas

1. **Izquierda y derecha:** ¿el ruido sale por el lado correcto? Los canales cruzados son más habituales de lo que parece, sobre todo después de mover el equipo o cambiar cables. Con Ambos, el ruido debe quedar exactamente en el centro: si se inclina hacia un lado, un canal suena más fuerte o no estás sentado en el centro.
2. **Polaridad:** con los dos altavoces conectados igual, el ruido es un punto sólido en el centro. Con uno invertido se vuelve difuso y difícil de situar, y los graves desaparecen. En auriculares, la señal fuera de fase suena ancha, como si estuviera fuera de la cabeza.
3. **Graves:** los tonos de 200 a 20 Hz muestran hasta dónde baja de verdad tu sistema. Muchos monitores pequeños se acaban hacia los 50 o 60 Hz: por debajo de eso mezclas a ciegas y necesitas un analizador o un segundo sistema.
4. **Agudos:** los tonos de 8 a 20 kHz muestran a la vez el límite superior del sistema y el de tu oído. Esto comprueba tu equipo; no es una prueba de audición.
5. **Barrido:** un recorrido uniforme por todas las frecuencias. Lo que aquí vibra, resuena o sube de golpe hace lo mismo con la música.

## Qué hacer con el resultado

Arregla primero lo que se puede arreglar: conecta bien los cables, pon los altavoces a la misma distancia, saca de la sala los objetos que vibran. Lo que quede tienes que conocerlo y tenerlo en cuenta al mezclar, por ejemplo con temas de referencia. Más en [Mixing on headphones](/mixing-on-headphones) y en [Why the same song sounds different in the car](/why-a-song-sounds-different-in-the-car) (en inglés).

=== metronome ===
## Por qué este metrónomo no se desvía

Muchos metrónomos online lanzan cada clic desde un temporizador del navegador, y ese temporizador tiembla cada vez que el ordenador tiene otra cosa que hacer. Aquí cada clic se programa por adelantado sobre el reloj de audio, el mismo que gobierna la reproducción. La distancia entre dos clics es por tanto exacta a la muestra, incluso con la página ocupada o en segundo plano.

## Compás, acento y subdivisión

Ajusta los tiempos por compás, de 1 a 12: 4 para un compás de 4/4, 3 para un vals, 6 para un 6/8 si cuentas las corcheas. El primer tiempo suena más agudo cuando el acento está activado. La subdivisión añade clics más suaves entre los tiempos: corcheas, tresillos o semicorcheas. Ayuda sobre todo en tempos lentos, donde el hueco entre dos tiempos es demasiado largo para sentirlo con seguridad.

## Tap tempo e indicaciones de tempo

Para averiguar el tempo de una canción, marca el ritmo en el botón de tap o con la tecla T. Bajo el número verás la indicación de tempo en italiano, de Largo a Presto pasando por Andante y Allegro, tal como aparece en las partituras.

## Para estudiar y para grabar

Practica despacio un pasaje difícil hasta que salga limpio y luego sube el tempo en pasos pequeños de 5 BPM. Al grabar, el clic compensa dos veces: una toma a tempo fijo se puede editar, combinar con otras tomas y mezclar después con delays sincronizados al tempo. Los tiempos correspondientes están en la [calculadora de delay y reverb](/es/herramientas/calculadora-delay-reverb).

=== db ===
## Los decibelios en una frase

Un decibelio no es un valor sino una relación en una escala logarítmica. Para tensiones y amplitudes, dB = 20 × log10 de la relación; para potencia, dB = 10 × log10. De ahí salen los números que conviene saberse de memoria: +6 dB duplica la amplitud, −6 dB la reduce a la mitad, +20 dB es un factor de 10. En potencia, +3 dB ya es el doble.

## Suma de niveles

Dos señales de 80 dB cada una nunca dan 160 dB. Si son distintas, sin correlación, como dos instrumentos, se suman sus potencias: 83 dB juntas. Si son idénticas y están en fase, por ejemplo la misma pista dos veces, se suman sus amplitudes: 86 dB juntas. Eso explica por qué un bus de mezcla se llena tan rápido, y por qué la misma pista duplicada suena 6 dB más fuerte y no solo 3.

## dBu, dBV y voltios

Los niveles analógicos tienen referencias fijas: 0 dBu son 0,775 V y 0 dBV es 1 V. Los equipos profesionales trabajan a +4 dBu (1,23 V) y los domésticos a −10 dBV (0,316 V). La diferencia entre ambos es de algo menos de 12 dB, y por eso un aparato doméstico llega demasiado bajo a una entrada profesional. Cómo mantener los niveles limpios dentro del DAW está en el [tutorial de gain staging](/gain-staging-in-your-daw) (en inglés).

## Nivel y distancia

En campo libre, una fuente puntual pierde 6 dB cada vez que se dobla la distancia. En una sala es menos, porque las reflexiones devuelven energía. La cifra sigue siendo una regla práctica útil, por ejemplo para estimar a qué nivel suena un monitor en la posición de escucha.

=== notes ===
## De dónde salen las frecuencias

En el temperamento igual, cada semitono es más alto que el anterior por el mismo factor: la raíz duodécima de 2, aproximadamente 1,0595. Doce semitonos hacen una octava, exactamente el doble de frecuencia. Todo parte de la afinación de referencia La4, normalmente 440 Hz. Para cualquier nota: frecuencia = referencia × 2 elevado a (distancia en semitonos ÷ 12).

## De Hz a nota y de nota a Hz

Escribe una frecuencia, por ejemplo una resonancia que has encontrado con un ecualizador, y verás la nota más cercana y a cuántos cents está. Un cent es la centésima parte de un semitono. En sentido contrario, el segundo panel da la frecuencia, la longitud de onda y el número MIDI de cualquier nota.

## Por qué ayuda al mezclar

Saber en qué nota cae una frecuencia permite ecualizar con más criterio. Una resonancia en la tónica de la tonalidad suele pertenecer a la música; una que cae entre dos notas casi siempre estorba. En el bombo y el 808, la nota decide si los graves sostienen el tema o se pelean con él: para eso está la herramienta para [afinar kick y 808](/es/herramientas/afinar-kick-808). Dónde se sitúa cada instrumento en el espectro está en el [instrument frequency chart](/instrument-frequency-chart-eq) (en inglés).

## Afinación de referencia y notación

440 Hz es el estándar. Algunas orquestas afinan a 442 o 443 Hz y algunas producciones a 432 Hz: cambia la referencia y toda la tabla se recalcula. La tabla usa la notación científica: el Do central es Do4 (C4) y la nota MIDI 60, aunque algunos DAW lo llaman C3.
