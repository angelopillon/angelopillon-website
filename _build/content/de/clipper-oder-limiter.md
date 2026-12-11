---
slug: clipper-oder-limiter
group: clipper-vs-limiter
title: "Clipper oder Limiter? Lautheit, ohne den Punch zu töten"
seo_title: "Clipper vs. Limiter im Mixing und Mastering"
description: "Ein Clipper kappt Spitzen sofort und erzeugt Obertöne, ein Limiter regelt sie mit Attack und Release herunter. Wie sie klingen, wo sie hingehören und wie man sie kombiniert, damit ein lautes Master noch Druck hat."
dek: "Clipper sind wieder in Mode, und das nicht zufällig. Richtig eingesetzt, wird ein Master lauter ohne das Pumpen eines überfahrenen Limiters. Falsch eingesetzt, wird ein Mix zu Gebrutzel."
date: 2026-11-07
category: mastering
order: 48
---

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>Ein Clipper schneidet jedes Sample über dem Threshold sofort ab, ohne Attack und Release: Der Punch bleibt, aber es entsteht harmonische Verzerrung.</li>
<li>Ein Limiter senkt den Pegel mit Lookahead und Release-Zeit: Er ist sauberer, pumpt aber, wenn man ihn hart fährt, und macht Transienten weicher.</li>
<li>Das Beste aus beidem: Ein Clipper rasiert die kürzesten Spitzen um ein bis zwei Dezibel, danach erledigt ein True-Peak-Limiter den Rest mit einer Obergrenze zwischen −0,3 und −0,2 dBTP.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fb1%2FAvalon_Design_AD2055_Equalizer%252C_AD2044_Opto-Compressor%252C_Neve_33609J_Stereo_Limiter_Compressor%252C_Avex_Honolulu_Studios.jpg%2F1920px-Avalon_Design_AD2055_Equalizer%252C_AD2044_Opto-Compressor%252C_Neve_33609J_Stereo_Limiter_Compressor%252C_Avex_Honolulu_Studios.jpg&amp;w=1400&amp;q=82" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fb1%2FAvalon_Design_AD2055_Equalizer%252C_AD2044_Opto-Compressor%252C_Neve_33609J_Stereo_Limiter_Compressor%252C_Avex_Honolulu_Studios.jpg%2F1920px-Avalon_Design_AD2055_Equalizer%252C_AD2044_Opto-Compressor%252C_Neve_33609J_Stereo_Limiter_Compressor%252C_Avex_Honolulu_Studios.jpg&amp;w=800&amp;q=82 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fb1%2FAvalon_Design_AD2055_Equalizer%252C_AD2044_Opto-Compressor%252C_Neve_33609J_Stereo_Limiter_Compressor%252C_Avex_Honolulu_Studios.jpg%2F1920px-Avalon_Design_AD2055_Equalizer%252C_AD2044_Opto-Compressor%252C_Neve_33609J_Stereo_Limiter_Compressor%252C_Avex_Honolulu_Studios.jpg&amp;w=1400&amp;q=82 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Rack mit einem Avalon-Equalizer, einem Opto-Kompressor und einem Neve-33609-Limiter-Kompressor" loading="lazy" decoding="async"><figcaption>Hardware-Limiter wie der Neve 33609 reagieren mit einer Release-Zeit, ein Clipper nicht. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Avalon_Design_AD2055_Equalizer,_AD2044_Opto-Compressor,_Neve_33609J_Stereo_Limiter_Compressor,_Avex_Honolulu_Studios.jpg" rel="noopener" target="_blank">Justin De La Ornellas</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

Drums sind am schwersten laut zu bekommen. Ein Snare-Schlag ist eine Spitze, die wenige Millisekunden dauert und sehr wenig Energie trägt, aber sie legt die Obergrenze für alles andere fest. Wie man mit diesen Spitzen umgeht, entscheidet, ob ein lautes Master noch Druck hat oder nur dicht klingt.

## Was ein Clipper macht

Ein Clipper ist der einfachste Dynamikprozessor: Alles über dem Threshold wird abgeschnitten. Es gibt kein Attack und kein Release, die Pegelreduktion passiert auf dem Sample und ist beim nächsten wieder weg. Die Wellenform der Snare behält ihre Form, nur die Spitze fehlt.

Der Preis ist Verzerrung. Wird die Spitze einer Wellenform abgeschnitten, entstehen neue Obertöne. Bei sehr kurzen Spitzen hört man sie nicht als Verzerrung, sondern als etwas mehr Biss. Bei längeren Klängen wie Bass, Gesang oder gehaltenen Synths hört man sie sofort als Gebrutzel.

**Hartes Clipping** schneidet flach ab; **weiches Clipping** rundet die Kante und klingt glatter. Gute Clipper nutzen Oversampling, damit die neuen Obertöne nicht als Aliasing zurückfallen.

## Was ein Limiter macht

Ein Limiter ist ein sehr schneller Kompressor mit unendlicher Ratio. Er sieht Spitzen per Lookahead kommen, senkt das ganze Signal kurz davor ab und lässt es mit einer Release-Zeit wieder ansteigen. Er verzerrt viel weniger, kann aber pumpen, wenn er viel arbeitet, und er macht Transienten weicher, weil er den Anschlag der Snare zusammen mit allem anderen absenkt.

## Wie man sie kombiniert

Die Reihenfolge, die für mich im Mastering funktioniert:

1. **Zuerst der Clipper, behutsam.** Ein bis zwei Dezibel Reduktion, nur auf den schnellsten Spitzen. Wenn du ihn auf Gesang oder Bass arbeiten hörst, nimm zurück.
2. **Zuletzt der True-Peak-Limiter.** Höchstens ein paar Dezibel, mit der Obergrenze zwischen **−0,3 und −0,2 dBTP**. Der Clipper kann Spitzen zwischen den Samples erzeugen, und der True-Peak-Limiter fängt sie ab, wie ich in [True Peak und der Mythos −1 dBTP](/de/artikel/true-peak-minus-1-dbtp) erkläre.
3. **Bei gleicher Lautheit vergleichen.** Lauter klingt immer besser. Gleich die Pegel an, bevor du urteilst, etwa im [A/B-Referenzplayer](/tools/ab-reference-player).

Im Mix erledigt ein Clipper auf dem Drum-Bus oder auf einzelnen Drum-Schlägen dieselbe Aufgabe früher und lässt dem Master weniger Arbeit.

## Wann man nicht clippt

Akustische Musik, Jazz, Klassik und alles, wo die Dynamik der Punkt ist: Hier ist der Limiter allein, leicht eingesetzt, die richtige Wahl. Und nie einen Clipper auf den Master eines Mixes, den du ins Mastering schickst; lass die Spitzen um −6 dBFS, wie ich in [Limiter im Mastering](/de/artikel/limiter-im-mastering) erkläre.

<blockquote class="pull">Der Clipper nimmt die spitzesten Spitzen, der Limiter hält die Decke. Keiner der beiden darf je der Sound werden.</blockquote>

<div class="callout">Du willst ein Master, das laut ist und trotzdem Druck hat? Genau an dieser Balance arbeite ich. <a class="cta" href="/de/#contact">Schreib mir</a></div>

## Häufige Fragen

**Ist Clipping schlecht?** Digitale Übersteuerung am Ausgang ist schlecht. Ein bewusst eingesetzter Clipper, ein bis zwei Dezibel auf kurzen Spitzen, ist ein Standardwerkzeug.

**Clipper vor oder nach dem Limiter?** Davor. Der Limiter mit True-Peak-Obergrenze muss der letzte Prozessor in der Kette sein.

**Wie viel Clipping ist zu viel?** Wenn man es auf gehaltenen Klängen wie Gesang und Bass hört, ist es zu viel.
