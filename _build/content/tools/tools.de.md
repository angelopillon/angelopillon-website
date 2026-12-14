=== hub ===
## Warum es diese Tools gibt

Ich messe jeden Tag: die Lautheit vor und nach dem Mastering, die Korrelation eines sehr breiten Mixes, das Tempo eines Delays, die Tonhöhe einer Kick. Das hier sind dieselben Kontrollen in der Form, die ich meinen Kunden geben wollte: kostenlos, ohne Anmeldung und ohne unveröffentlichte Musik irgendwo hochzuladen.

## So funktionieren sie

Jedes Tool läuft in deinem Browser. Audiodateien werden auf deinem Computer mit der Web Audio API dekodiert und analysiert und nie an einen Server geschickt. Die Tools, die selbst Töne erzeugen, also Tongenerator, Lautsprechertest und Metronom, rechnen den Klang ebenfalls direkt im Browser.

## Was sie nicht ersetzen

Ein Meter sagt dir, wo ein Track steht, nicht ob er gut klingt. Nutz die Zahlen, um deine Ohren zu prüfen, und vertrau dann deinen Ohren. Wenn Zahlen und Ohren sich widersprechen und du nicht weißt warum, ist das genau die Art von Problem, die ich beim Mixing und Mastering löse.

Zum Vertiefen erklären die Artikel über [LUFS und Streaming 2026](/de/artikel/lufs-streaming-2026) und über den [True Peak](/de/artikel/true-peak-minus-1-dbtp) die wichtigsten Zahlen.

=== meter ===
## Was die Zahlen bedeuten

- **Integriert** ist die Lautheit des ganzen Tracks, mit einem Gating, damit Stille und leise Intros den Wert nicht nach unten ziehen. Mit dieser Zahl legen Streaming-Plattformen deinen Wiedergabepegel fest.
- **Short-Term max** ist der lauteste Abschnitt von 3 Sekunden, meist der Drop oder der Refrain. **Momentary max** sind die lautesten 400 ms.
- **True Peak** ist der höchste Punkt der rekonstruierten Wellenform, gemessen mit vierfachem Oversampling, wie es BS.1770 vorgibt. **Sample Peak** ist der höchste Samplewert. Liegt der True Peak höher, schwingt die Wellenform zwischen zwei Samples über.
- **LRA**, die Loudness Range, ist der Abstand zwischen den leiseren und den lauteren Teilen: vom 10. bis zum 95. Perzentil der Short-Term-Lautheit, wie in EBU Tech 3342.
- **Breite (S/M)** vergleicht das Seitensignal mit der Mitte. Je niedriger, desto schmaler.
- **Tonart** und **Tempo** sind Schätzungen, bei der Tonart mit einer Angabe zur Zuverlässigkeit. Nimm sie als Ausgangspunkt.

## Ziele sind Referenzen, keine Vorgaben

Die Ziel-Tasten (Streaming −14, Apple −16, Club −9 oder ein eigener Wert) legen nur fest, womit die Anzeige vergleicht. Eine Streaming-Plattform spielt einen Master mit −9 LUFS bei −14 ab; sie belohnt keinen Master, der von selbst dort landet. Die Plattform-Tabelle zeigt, was jeder Dienst mit deiner Datei macht: den Gain, den er anwendet, den Pegel, mit dem sie spielt, und wo die Peaks landen.

## Prüfungen und Vergleich

Die Prüfungen melden Clipping, DC-Offset, Phasen- und Mono-Probleme, ein ungewöhnliches Verhältnis von Peak zu Lautheit und einen True Peak über der Decke. Ich mastere mit einer True-Peak-Decke von −0,3 bis −0,2 dBTP und einem True-Peak-Limiter; warum, steht in [Wie laut sollte dein Master sein](/de/artikel/wie-laut-sollte-ein-master-sein).

Zieh eine kommerzielle Referenz in das Vergleichsfeld, um beide Tracks nebeneinander zu sehen. Die Short-Term-Lautheit deines Drops an die der Referenz anzugleichen sagt dir mehr als der Vergleich der integrierten Werte.

## Genauigkeit und Datenschutz

Das Meter dekodiert deine Datei im Browser, rechnet sie auf 48 kHz um und wendet K-Bewertung, Gating und True-Peak-Oversampling nach ITU-R BS.1770-4 an. Ein Stereo-Sinus mit 997 Hz bei −20 dBFS ergibt −20,0 LUFS, so wie es sein muss. Dein Audio verlässt nie deinen Computer.

=== stereo ===
## Was gemessen wird

- **Mittlere und niedrigste Korrelation:** wie ähnlich sich linker und rechter Kanal sind, von +1 (mono) über 0 (unabhängig) bis −1 (gegenphasig).
- **Zeit unter null:** der Anteil des Tracks mit negativer Korrelation. Diese Stellen verlieren in Mono Pegel oder verschwinden.
- **Balance:** ob ein Kanal lauter ist als der andere.
- **Breite (S/M):** die Energie des Seitensignals im Verhältnis zur Mitte.
- **Mono-Summe:** wie viel leiser der Track wird, wenn er zu Mono summiert wird, in LU. Völlig unkorreliertes Material verliert 3 LU; ein größerer Verlust bedeutet gegenphasige Anteile.
- **Pro Band:** Korrelation, Breite und Energieanteil in sechs Bändern, von Sub bis Air.
- **Korrelation über die Zeit** und ein **Vektorskop** der lautesten acht Sekunden, um genau zu finden, wo das Stereobild zerfällt.

## So liest du es

Ein gesunder Mix liegt meist zwischen etwa +0,3 und +0,9. Kurze Ausschläge Richtung null in Hallfahnen sind normal. Unter 200 Hz sollte die Korrelation über +0,7 bleiben: Clubanlagen summieren den Subbass zu Mono, und ein breiter Bass wird genau auf den Anlagen schwächer, auf denen es am meisten zählt. Der Analysator meldet negative Korrelation auf mehr als 5 % des Tracks und einen Mono-Verlust über 3,5 LU.

## Hör, was verschwindet

Wechsle zwischen **Stereo**, **Mono** und **Side**, während der Track läuft. Das Seitensignal ist genau das, was sich auslöscht, wenn der Track zu Mono summiert wird: Hörst du dort die Kick, den Bass oder die Lead-Stimme, ist etwas gegenphasig. Das ganze Verfahren steht im [Tutorial zu Phase und Monokompatibilität](/de/artikel/phase-und-mono-kompatibilitaet).

Analyse und Wiedergabe laufen in deinem Browser. Nichts wird hochgeladen.

=== ab ===
## Warum gleiche Lautheit zählt

Ein Track, der 1 dB lauter spielt, klingt voller, heller und spannender, auch wenn er nicht besser ist. Den eigenen Mix ohne Lautheitsabgleich mit einer gemasterten Referenz zu vergleichen ist der häufigste Weg zu falschen Entscheidungen. Dieser Player misst die integrierte Lautheit beider Tracks und wendet den Gain an, der sie gleich laut macht, bevor du sie hörst.

## So nutzt du ihn

1. Lade deinen Track als A und eine Referenz als B. WAV, AIFF, FLAC und MP3 funktionieren.
2. Lass **Lautheit angleichen** eingeschaltet. Der Gain, der auf jeden Track angewendet wird, steht unter seinem Namen.
3. Drück Play und wechsle mit den Tasten oder der Tastatur: Die Leertaste startet und pausiert, A und B wählen aus, X wechselt. Beide Tracks bleiben an derselben Position, du vergleichst also denselben Moment.
4. Schalte den **Blindmodus** ein, um zu verbergen, welcher welcher ist. Hör zu, entscheide dich und drück dann **Auflösen**.

## Worauf du hören solltest

Fang mit dem Bass an: Ist deine Kick bei gleichem Pegel so klar und dein Bass so fest wie in der Referenz? Dann die Stimme: Steht sie genauso weit vorne? Dann die Höhen: Ist die Referenz weicher oder offener? Ein Unterschied, den du bei gleicher Lautheit noch hörst, ist ein echter Unterschied.

Nimm aktuelle Referenzen aus deinem Genre; wie du sie auswählst, steht im Artikel über [Referenztracks](/de/artikel/referenztracks). Alles läuft lokal, die Dateien werden nie hochgeladen.

=== delay ===
## Die Delay-Tabelle

Jede Zeile ist ein Notenwert bei deinem Tempo, in Millisekunden, in drei Varianten: gerade, punktiert (anderthalbmal so lang) und triolisch (zwei Drittel). Die letzte Spalte gibt denselben Wert als Rate in Hertz an, für LFOs, Tremolo und Auto-Pan. Klick auf einen Wert, um ihn zu kopieren.

Viertel-Delays sitzen im Groove. Punktierte Achtel erzeugen das rollende Muster so vieler Pop- und Dance-Produktionen. Triolen swingen gegen gerade Drums. Auf einer Stimme bleibt ein Achtel oder ein Viertel, so gefiltert, dass sich nur die Mitten wiederholen, der nächsten Phrase aus dem Weg.

## Hall und Dynamik

Die Hall-Tabelle gibt ein Pre-Delay und ein Decay für vier Raumgrößen an, damit die Fahne auf dem Schlag endet, statt den nächsten Anschlag zu verschmieren. Ein längeres Pre-Delay hält die Quelle nah und gibt ihr trotzdem Raum.

Die Dynamik-Tabelle schlägt Release-Bereiche für Kompressoren, Sidechain-Ducking und Gates vor, passend zum Tempo. Ein Release, das sich kurz vor dem nächsten Schlag erholt, lässt den Kompressor mit dem Groove atmen statt gegen ihn.

## Tap Tempo

Wenn du die BPM nicht kennst, tippe die große Taste oder die Leertaste im Takt des Tracks. Ein paar Taps reichen für einen stabilen Wert. Mit Halb und Doppelt wechselst du zwischen Half-Time- und Double-Time-Gefühl.

Die Werte sind Ausgangspunkte: Ein dichtes Arrangement verlangt oft kürzere Fahnen, als die Rechnung vorschlägt. Mehr dazu in [Hall und Delay im Mix](/de/artikel/hall-und-delay-im-mix).

=== tuning ===
## Die Tabelle

Wähle Grundton und Tongeschlecht deines Tracks. Die Tabelle listet die tiefen Töne dieser Tonart auf, vom tiefen Sub bis zu den Tiefmitten, mit ihrer Frequenz und ihrer Rolle: Grundton, Terz oder Quinte. Das sind die Tonhöhen, auf denen der Körper einer Kick oder eine 808 liegen kann, ohne sich mit der Harmonie zu reiben. Du kannst jeden Ton anhören, um ihn gegen deinen Track zu prüfen. Fang dabei leise an: Es sind reine Sinustöne.

## Hz in Note

Gib eine Frequenz ein, zum Beispiel den Grundton deiner Kick, abgelesen an einem Spektrumanalysator, und der Umrechner zeigt die nächste Note und um wie viele Cent sie zu hoch oder zu tief ist. Stimm das Sample im Sampler um genau diesen Betrag nach.

## Kammerton und Schreibweise

Voreingestellt ist A = 440 Hz. Wurde ein Projekt auf 432 oder 442 Hz gestimmt, ändere den Wert und alle Frequenzen folgen.

Die Tabelle nutzt die wissenschaftliche Notation, in der das mittlere C C4 ist, mit den internationalen Tonnamen, die auch die DAWs zeigen: B ist das deutsche H, B♭ das deutsche B. Ableton, Logic, Pro Tools und Cubase nennen dieses C meist C3, FL Studio C5. Zeigt deine DAW eine andere Oktave, verlass dich auf die Frequenz. Das ganze Verfahren steht im [Tutorial zu Kick und 808](/de/artikel/kick-und-808-stimmen).

=== streaming ===
## So funktioniert die Rechnung

Gib die integrierte Lautheit und den True Peak deines Masters ein oder zieh die Datei auf die Seite und lass sie messen. Für jede Plattform zeigt die Tabelle den Referenzpegel, den angewendeten Gain, den Pegel, mit dem dein Track spielt, und wo der True Peak nach diesem Gain landet.

- **Lauter als die Referenz:** Die Plattform stellt den Track leiser. Sonst ändert sich nichts.
- **Leiser als die Referenz:** Spotify und Apple Music heben ihn nur so weit an, wie die Peaks es erlauben; YouTube, Tidal, Amazon Music und Deezer heben ihn nicht an.
- **Spotify Laut**, bei −11 LUFS, hebt leisere Tracks in einen Limiter, der bei −1 dB einsetzt.
- **Beatport und der Club** normalisieren nicht: Was du lieferst, wird gespielt.

## Woher die Werte kommen

Spotify dokumentiert seine Normalisierung genau: −14 LUFS bei Normal, der Voreinstellung, −11 bei Laut, −19 bei Leise, mit 1 dB True-Peak-Reserve, wenn ein Track angehoben wird. Apple Music arbeitet mit Sound Check bei −16. Die Werte für YouTube, Tidal und Amazon Music (um −14) und Deezer (um −15) stammen aus knapperen Dokumentationen und aus Messungen. Es sind verlässliche Referenzen, die sich mit der Zeit ändern können.

## Was du damit anfängst

Ein Master, der um 5 dB leiser gestellt wird, wird nicht bestraft: Er spielt mit demselben Pegel wie alles andere, mit der Dichte, die er eben hat. Die nützliche Frage ist nicht, wie du −14 triffst, sondern wie dein Track neben den anderen klingt, wenn alle bei −14 spielen. Um das zu hören, vergleich ihn bei gleicher Lautheit mit einer Referenz im [A/B-Referenzplayer](/de/tools/ab-referenz-player).

=== camelot ===
## So funktioniert das Rad

Das Camelot-System gibt jeder Tonart einen Code von 1 bis 12, mit A für Moll und B für Dur. Benachbarte Codes teilen fast alle Töne, deshalb klingt ein Übergang zwischen ihnen natürlich. Klick auf eine Tonart im Rad und die kompatiblen leuchten auf, mit der Art des Wechsels:

- **Gleicher Code:** dieselbe Tonart, der weichste Übergang.
- **Ein Schritt in eine Richtung**, zum Beispiel von 8A nach 7A oder 9A: der sicherste Wechsel.
- **Gleiche Zahl, anderer Buchstabe**, von 8A nach 8B: die Paralleltonart in Dur oder Moll, ein Stimmungswechsel.
- **Zwei Schritte nach oben:** ein Energy Boost, der über ein paar Takte funktioniert.
- **Einen Halbton nach oben:** ein dramatischer Sprung, am besten in einem Breakdown.

Die Tonarten stehen in der internationalen Schreibweise, wie in DJ-Software und DAWs: B ist das deutsche H, B♭ das deutsche B.

## Die Tonart eines Tracks finden

Wenn du die Tonart nicht kennst, schätzt der [Tonart- und BPM-Finder](/de/tools/tonart-bpm-finder) sie aus der Datei, mit einer Angabe zur Zuverlässigkeit. Die Tonarterkennung ist bei dichter elektronischer Musik gut, aber nicht perfekt: Bestätige sie nach Gehör an der Basslinie.

## Auch für Produzenten

Das Rad ist nicht nur für DJs. Wer in einer Tonart schreibt, die neben den Tonarten der eigenen Lieblings-DJs liegt, macht seinen Track leichter mixbar, und das Rad hilft bei der Wahl der Tonart für einen Remix oder einen Edit. Mehr dazu in [Das Camelot-Rad und harmonisches Mixen](/de/artikel/camelot-rad-harmonisches-mixen).

=== keybpm ===
## So funktioniert die Erkennung

Die Seite dekodiert deine Datei im Browser und analysiert sie zweimal. Für die **Tonart** bildet sie ein Chroma-Profil, also wie viel Energie über den ganzen Track auf jeden der zwölf Töne fällt, und vergleicht es mit den Profilen der 24 Dur- und Molltonarten. Die größte Übereinstimmung gewinnt, und der Abstand zur zweitbesten wird zur Angabe der Zuverlässigkeit. Für das **Tempo** folgt sie den Onsets des Tracks, den Momenten, in denen die Energie springt, und sucht die Periode, in der sie sich am regelmäßigsten wiederholen.

## Wie weit du dem Ergebnis trauen kannst

- **Hohe Zuverlässigkeit:** Bei den meisten Pop-, House-, Techno- und Hip-Hop-Tracks stimmt die Tonart auf Anhieb. Prüf sie trotzdem an der Basslinie.
- **Mittel oder gering:** Der Track wechselt die Tonart, steht in einer modalen Skala oder besteht mehr aus Drums und Geräusch als aus Tönen. Spiel den Grundton auf einem Keyboard über den Drop und vertrau deinen Ohren.
- **Tempo:** Ein Half-Time-Trap-Beat kann als 70 oder 140 BPM gelesen werden, und beides stimmt. Genau deshalb werden halbes und doppeltes Tempo angezeigt.

## Was du mit dem Ergebnis machst

Der Camelot-Code sagt dir, welche Tracks harmonisch zu diesem passen: Die kompatiblen Tonarten stehen unter dem Ergebnis und öffnen sich im [Camelot-Rad](/de/tools/camelot-rad). Das Tempo öffnet sich im [Delay- und Hallrechner](/de/tools/delay-hall-rechner), damit Delay-Würfe und Hallfahnen im Raster sitzen. Wenn du auch Lautheit und True Peak brauchst, misst das [LUFS-Meter](/de/tools/lufs-meter) sie zusammen mit Tonart und Tempo.

Die Tonarten stehen in der internationalen Schreibweise: B ist das deutsche H, B♭ das deutsche B.

=== royalties ===
## Woher die Sätze kommen

Die voreingestellten Werte sind die durchschnittlichen Auszahlungen pro 1.000 Streams an unabhängige Artists im Jahr 2024, aus dem Musikwirtschaftsbericht von Duetti: etwa 8,80 $ bei Amazon Music, 6,80 $ bei Tidal, 6,20 $ bei Apple Music, 4,80 $ bei YouTube Music und Deezer und 3,00 $ bei Spotify. Es sind Durchschnittswerte: Dein tatsächlicher Satz hängt davon ab, wo deine Hörer leben, wie viele von ihnen ein Abo bezahlen und in welchem Monat gestreamt wird. Jeder Satz in der Tabelle lässt sich ändern, du kannst also die Zahlen aus den Abrechnungen deines Vertriebs eintragen.

## Was die Schätzung enthält und was nicht

- **Enthalten:** die Einnahmen aus der Aufnahme, also der Anteil für das Master, der dich über deinen Vertrieb oder dein Label erreicht.
- **Anteil von Vertrieb oder Label:** Ein Vertrieb mit Pauschalpreis behält pro Stream nichts, ein Vertrieb mit Provision meist 10 bis 20 %, und ein Label das, was in deinem Vertrag steht.
- **Nicht enthalten:** die Urheberrechtsvergütung für Songwriter und Verlage, die getrennt über Verwertungsgesellschaften wie die GEMA ausgezahlt wird, und die Kosten für gekaufte oder lizenzierte Samples.
- **Spotifys Minimum:** Seit 2024 braucht ein Track mindestens 1.000 Streams in 12 Monaten, um bei Spotify Einnahmen aus der Aufnahme zu erzielen. Ist das Häkchen gesetzt, rechnet der Rechner damit.

## Warum der Klang trotzdem zählt

Die Zahl der Streams hängt davon ab, wie oft Menschen den Track wieder abspielen und wie viele Playlists ihn behalten. Ein Master, der neben den anderen Tracks einer Playlist besteht, sobald die Normalisierung alles auf denselben Pegel gebracht hat, ist der Teil dieser Gleichung, den du im Studio in der Hand hast. Mehr dazu, wie das Geld verteilt wird, in [Wie viel zahlt Spotify pro Stream?](/de/artikel/wie-viel-zahlt-spotify-pro-stream)

=== filesize ===
## So wird die Größe berechnet

Eine unkomprimierte WAV- oder AIFF-Datei ist einfache Arithmetik: Samplerate × Bittiefe × Kanäle ergibt die Bits pro Sekunde, und die Dauer erledigt den Rest. Drei Minuten Stereo-Audio mit 24 Bit und 48 kHz sind 288.000 Bytes pro Sekunde, etwa 51,8 MB. MP3- und AAC-Dateien haben eine feste Bitrate, ihre Größe hängt also nur von dieser Bitrate und der Länge ab. FLAC ist verlustfrei, aber komprimiert, und wie stark, hängt von der Musik ab: Dichte, laute Master lassen sich weniger komprimieren als leise akustische Aufnahmen.

## MB oder MiB

Der Rechner zeigt die Größen in dezimalen Megabyte, so wie macOS und Speicherhersteller zählen. Windows teilt durch 1.024 statt durch 1.000 und zeigt für dieselbe Datei eine kleinere Zahl: Beide Werte stehen auf der Seite.

## Welches Format du lieferst

- **An einen Mixing- oder Mastering-Engineer:** WAV oder AIFF in der Samplerate der Session, 24 Bit oder 32 Bit Float, nie MP3. Wie du Stems richtig exportierst, steht in [Spuren für Mixing und Mastering exportieren](/de/artikel/spuren-exportieren-fuer-mixing-und-mastering).
- **An einen Vertrieb:** meist WAV mit 16 oder 24 Bit und 44,1 kHz oder höher, nach dessen Vorgaben. Die ganze Liste steht in [Lieferformate für den Master](/de/artikel/master-lieferformate).
- **Über 4 GB:** Eine normale WAV-Datei kann nicht größer als 4 GB werden. Lange Mehrspuraufnahmen mit hohen Sampleraten brauchen RF64 oder BWF64.

=== tone ===
## Wofür ein Tongenerator im Studio gut ist

Ein reiner Ton ist das einfachste Testsignal, das es gibt, und genau deshalb zeigt er Dinge, die Musik verdeckt. Mit einem Sinus findest du die Frequenz, bei der dein Raum dröhnt, die Stelle, an der ein Lautsprecher zu scheppern beginnt, oder den Ton, auf dem eine Resonanz in einer Aufnahme sitzt. Schick ihn durch ein Sättigungs-Plugin und sieh im Analyzer, welche Obertöne es hinzufügt.

## Wellenformen und Rauschen

- **Sinus** enthält nur den Grundton: das Signal für Messungen, zum Stimmen und für Hörtests der Anlage.
- **Dreieck, Rechteck und Sägezahn** enthalten Obertöne, vom weichen Dreieck bis zum scharfen Sägezahn. Sie sind die Grundbausteine der subtraktiven Synthese.
- **Rosa Rauschen** hat in jeder Oktave gleich viel Energie und klingt deshalb ausgewogen: das übliche Signal, um Monitore einzupegeln und Lautsprecher zu vergleichen.
- **Weißes Rauschen** hat bei jeder Frequenz gleich viel Energie und klingt heller.

## Der Pegel

Bei den vier Wellenformen ist der Pegel der Spitzenwert in dBFS. Ein Sinus bei −18 oder −20 dBFS ist der klassische Referenzton, um Geräte und Wandler abzugleichen. Beim Rauschen ist es der RMS-Pegel, gemessen wie bei einem Sinus: Rosa Rauschen bei −20 dBFS ist das Standardsignal, um die Abhörlautstärke zu kalibrieren. Weil Rauschen hohe Spitzen hat, lässt sich sein Pegel nicht bis 0 dBFS aufdrehen.

## Sweep, Periode und Wellenlänge

Der Sweep fährt logarithmisch von einer Frequenz zur anderen, jede Oktave dauert also gleich lang. Spiel ihn leise über deine Monitore und achte auf Töne, die lauter werden oder fast verschwinden: Dort sitzen die Moden und Auslöschungen deines Raums. Die Wellenlänge hilft beim Einordnen: 100 Hz sind in Luft 3,43 m lang, deshalb reagieren kleine Räume im Bass so stark. Wie du den Raum danach behandelst, steht in [Raumakustik im Homestudio](/de/artikel/akustik-im-homestudio).

Die Noten stehen in der internationalen Schreibweise: B ist das deutsche H, B♭ das deutsche B.

=== speakers ===
## Warum du deine Abhöre prüfen solltest

Jede Mix-Entscheidung hängt davon ab, was deine Lautsprecher oder Kopfhörer dir zeigen. Vertauschte Kanäle, ein verpolter Lautsprecher oder ein Bass, der bei 60 Hz aufhört, fallen beim Musikhören oft jahrelang nicht auf, verfälschen aber jedes Urteil. Die fünf Tests dauern zusammen etwa eine Minute.

## Die fünf Tests

1. **Links und rechts:** Kommt das Rauschen von der richtigen Seite? Vertauschte Kanäle sind häufiger als gedacht, vor allem nach einem Umbau oder mit neuen Kabeln. Bei „Beide“ muss das Rauschen genau in der Mitte stehen: Wandert es zur Seite, ist ein Kanal lauter oder du sitzt nicht mittig.
2. **Polung:** Sind beide Lautsprecher gleich gepolt, steht das Rauschen als fester Punkt in der Mitte. Ist einer verpolt, klingt es diffus, lässt sich nicht orten, und der Bass fehlt. Über Kopfhörer klingt das gegenphasige Signal breit und wie außerhalb des Kopfes.
3. **Bass:** Die Töne von 200 bis 20 Hz zeigen, wie tief deine Anlage wirklich spielt. Viele kleine Monitore hören bei 50 bis 60 Hz auf: Darunter mischst du blind und brauchst einen Analyzer oder eine zweite Abhöre.
4. **Höhen:** Die Töne von 8 bis 20 kHz zeigen die obere Grenze von Anlage und Gehör zusammen. Dieser Test prüft deine Geräte, er ist kein Hörtest.
5. **Sweep:** Ein gleichmäßiger Lauf durch alle Frequenzen. Was dabei scheppert, mitschwingt oder plötzlich lauter wird, tut es auch bei Musik.

## Was du daraus machst

Stell zuerst ab, was sich abstellen lässt: Kabel richtig stecken, Lautsprecher im gleichen Abstand aufstellen, klappernde Gegenstände aus dem Raum nehmen. Was bleibt, musst du kennen und beim Mischen einrechnen, zum Beispiel mit Referenztracks. Mehr dazu in [Mischen mit Kopfhörern](/de/artikel/mischen-mit-kopfhoerern) und in [Warum derselbe Song im Auto anders klingt](/de/artikel/warum-ein-song-im-auto-anders-klingt).

=== metronome ===
## Warum dieses Metronom nicht wackelt

Viele Online-Metronome lösen jeden Klick mit einem Timer des Browsers aus, und der schwankt, sobald der Rechner etwas anderes zu tun hat. Hier wird jeder Klick im Voraus auf der Audio-Clock eingeplant, derselben Uhr, die auch die Wiedergabe steuert. Der Abstand zwischen zwei Klicks ist deshalb auf das Sample genau, auch wenn die Seite gerade beschäftigt ist oder im Hintergrund läuft.

## Takt, Betonung und Unterteilung

Stell die Schläge pro Takt ein, von 1 bis 12: 4 für einen 4/4-Takt, 3 für einen Walzer, 6 für einen 6/8-Takt, wenn du die Achtel zählst. Der erste Schlag bekommt einen höheren Ton, wenn die Betonung eingeschaltet ist. Die Unterteilung fügt leisere Klicks zwischen den Schlägen hinzu: Achtel, Triolen oder Sechzehntel. Sie hilft vor allem bei langsamen Tempi, wo der Abstand zwischen zwei Schlägen zu groß ist, um ihn sicher zu fühlen.

## Tap Tempo und Tempobezeichnungen

Wenn du das Tempo eines Songs suchst, tippe im Takt auf die Tap-Taste oder die Taste T. Unter der Zahl steht die italienische Tempobezeichnung, von Largo über Andante und Allegro bis Presto, wie sie in Noten steht.

## Beim Üben und beim Aufnehmen

Üb eine schwierige Stelle langsam, bis sie sauber sitzt, und steigere das Tempo dann in kleinen Schritten von 5 BPM. Bei einer Aufnahme lohnt sich der Klick doppelt: Ein Take im festen Tempo lässt sich schneiden, mit anderen Takes kombinieren und später mit tempo-synchronen Delays mischen. Die passenden Zeiten liefert der [Delay- und Hallrechner](/de/tools/delay-hall-rechner).

=== db ===
## Dezibel in einem Satz

Ein Dezibel ist kein Wert, sondern ein Verhältnis auf einer logarithmischen Skala. Bei Spannungen und Amplituden gilt dB = 20 × log10 des Verhältnisses, bei Leistungen dB = 10 × log10. Daraus folgen die Zahlen, die man im Kopf haben sollte: +6 dB verdoppeln die Amplitude, −6 dB halbieren sie, +20 dB sind der Faktor 10. Bei der Leistung verdoppeln schon +3 dB.

## Pegel addieren

Zwei Signale mit je 80 dB ergeben nie 160 dB. Sind sie verschieden, also unkorreliert wie zwei Instrumente, addieren sich ihre Leistungen: zusammen 83 dB. Sind sie identisch und in Phase, etwa dieselbe Spur zweimal, addieren sich ihre Amplituden: zusammen 86 dB. Das erklärt, warum ein Mix-Bus so schnell voll wird und warum dieselbe Spur doppelt um 6 dB lauter ist und nicht nur um 3.

## dBu, dBV und Volt

Analoge Pegel haben feste Bezugswerte: 0 dBu sind 0,775 V, 0 dBV ist 1 V. Studiogeräte arbeiten mit +4 dBu (1,23 V), Consumer-Geräte mit −10 dBV (0,316 V). Der Unterschied zwischen beiden beträgt knapp 12 dB: Das ist der Grund, warum ein Consumer-Gerät an einem Studioeingang zu leise ankommt. Wie du die Pegel in der DAW sauber hältst, steht im Tutorial zum [Gain Staging](/de/artikel/gain-staging-im-daw).

## Pegel und Entfernung

Im Freifeld verliert eine Punktquelle 6 dB bei jeder Verdopplung der Entfernung. In einem Raum ist es weniger, weil die Reflexionen Energie zurückbringen. Als Faustregel hilft der Wert trotzdem, etwa wenn du abschätzt, wie laut ein Monitor am Hörplatz ist.

=== notes ===
## Wie die Frequenzen entstehen

In der gleichstufigen Stimmung ist jeder Halbton um denselben Faktor höher als der vorige: die zwölfte Wurzel aus 2, etwa 1,0595. Zwölf Halbtöne ergeben eine Oktave, also genau die doppelte Frequenz. Ausgangspunkt ist der Kammerton A4, üblich sind 440 Hz. Für jede Note gilt: Frequenz = Kammerton × 2 hoch (Abstand in Halbtönen ÷ 12).

## Hz in Note und Note in Hz

Gib eine Frequenz ein, zum Beispiel eine Resonanz, die du im EQ gefunden hast, und du siehst die nächste Note und die Abweichung in Cent. Ein Cent ist ein Hundertstel eines Halbtons. Umgekehrt zeigt dir die zweite Seite Frequenz, Wellenlänge und MIDI-Nummer jeder Note.

## Wozu das beim Mischen gut ist

Wer weiß, auf welchem Ton eine Frequenz liegt, trifft bessere EQ-Entscheidungen. Eine Resonanz, die auf dem Grundton der Tonart sitzt, gehört oft zur Musik; eine, die dazwischen liegt, stört fast immer. Bei Kick und 808 entscheidet die Note, ob der Bass trägt oder gegen den Track arbeitet: Dafür gibt es das Tool [Kick und 808 stimmen](/de/tools/kick-808-stimmen). Wo die Instrumente im Spektrum liegen, zeigt der Artikel über die [Frequenzen der Instrumente](/de/artikel/frequenzen-der-instrumente-eq).

## Kammerton und Schreibweise

440 Hz ist der Standard. Manche Orchester stimmen auf 442 oder 443 Hz, manche Produktionen auf 432 Hz: Ändere den Kammerton und die ganze Tabelle rechnet neu. Die Tabelle nutzt die internationale Schreibweise, wie sie DAWs und Stimmgeräte zeigen: B ist das deutsche H, B♭ das deutsche B. Das mittlere C ist C4 und hat die MIDI-Nummer 60; manche DAWs nennen es C3.
