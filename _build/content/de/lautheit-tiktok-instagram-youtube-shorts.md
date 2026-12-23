---
slug: lautheit-tiktok-instagram-youtube-shorts
group: loudness-tiktok-instagram-youtube
title: "Wie laut sollte Musik für TikTok, Instagram Reels und YouTube Shorts sein?"
seo_title: "LUFS für TikTok, Instagram Reels und YouTube Shorts"
description: "TikTok und Instagram veröffentlichen keinen Lautheitswert, YouTube regelt zu laute Uploads herunter. So masterst du einen Song für kurze Videos und Handylautsprecher, ohne für jede App ein eigenes Master."
dek: "Die meisten hören deinen Song zuerst in einem 15-Sekunden-Clip über einen Handylautsprecher. Dort wird ein Master wirklich geprüft, und die Antwort ist kein spezieller Lautheitswert."
date: 2026-11-15
category: loudness
order: 45
---

<div class="tldr"><span class="box__title">Kurz gesagt</span>
<ul>
<li>TikTok und Instagram veröffentlichen keinen Lautheits-Zielwert und codieren das Audio verlustbehaftet neu; YouTube regelt Uploads herunter, die lauter als die Referenz sind.</li>
<li>Ein gut gemachtes Master genügt: dieselbe Datei wie fürs Streaming, mit True Peak zwischen −0,3 und −0,2 dBTP.</li>
<li>Wie ein Clip klingt, entscheidet die Übertragung auf Handylautsprechern: Mitten, Mono-Kompatibilität und ein Bass, der einen winzigen Lautsprecher überlebt.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F9f%2FWoman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg%2F1920px-Woman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg&amp;w=1400&amp;q=82" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F9f%2FWoman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg%2F1920px-Woman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg&amp;w=800&amp;q=82 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F9%2F9f%2FWoman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg%2F1920px-Woman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg&amp;w=1400&amp;q=82 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Person hört Musik auf dem Smartphone mit Ohrhörern" loading="lazy" decoding="async"><figcaption>Kurze Videos hört man am Handy, oft über den eingebauten Lautsprecher: Das ist der echte Test eines Masters. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Woman_using_smartphone_while_listening_to_music_in_a_fitness_setting_during_the_day.jpg" rel="noopener" target="_blank">Shixart1985</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

„Brauche ich für TikTok ein lauteres Master?“ ist eine der häufigsten Fragen von Artists, die einen Release bewerben. Die kurze Antwort lautet nein. Die lange erklärt, warum der Clip trotzdem schlechter klingt als nötig, und was wirklich hilft.

## Was die Plattformen machen

**YouTube**, Shorts eingeschlossen, normalisiert die Lautheit: Uploads, die lauter als die Referenz sind, werden leiser gemacht, leisere werden nicht angehoben. Du siehst es selbst unter „Statistiken für Interessierte“ in der Zeile zur Lautstärke des Inhalts.

**TikTok und Instagram** veröffentlichen keinen offiziellen Lautheits-Zielwert. Sicher ist, dass das Audio jedes Uploads verlustbehaftet neu codiert wird und dass die meisten am Handy hören, oft über den Lautsprecher. Ein extrem lautes, stark limitiertes Master gewinnt dort nichts: Verlustbehaftete Codierung hat noch weniger Platz für Spitzen, und ein platt gedrückter Track klingt neben einem dynamischen flach.

## Ein Master, das sich überträgt

Ich mache keine eigenen Master für Social-Apps und rate davon ab. Die Datei für Spotify und Apple Music ist auch für Clips die richtige, sofern sie sauber gemacht ist:

- **Sinnvolle Lautheit fürs Genre.** Dieselbe Überlegung wie in [wie laut ein Master sein sollte](/de/artikel/wie-laut-sollte-ein-master-sein).
- **True Peak zwischen −0,3 und −0,2 dBTP** mit einem guten True-Peak-Limiter. Das lässt dem Encoder genug Platz, ohne Pegel zu verschenken.
- **Ein Clip, der gut beginnt.** Wenn der Clip den Refrain nutzt, sorg dafür, dass er für sich steht, ohne den Aufbau, der ihn im ganzen Song einleitet.

## Der Handylautsprecher-Test

Ein Handylautsprecher gibt unter 150 bis 200 Hz fast nichts wieder und ist oft mono. Das ändert, was du prüfen musst:

- **Obertöne im Bass.** Ein Sub, der nur aus Grundton besteht, verschwindet. Etwas Sättigung mit Obertönen in den Mitten macht die Basslinie hörbar, auch wenn der Grundton fehlt.
- **Mono.** Alles Breite mit negativer Korrelation schrumpft oder löscht sich aus. Prüf das Master in Mono, wie ich in [Phase und Mono-Kompatibilität](/de/artikel/phase-und-mono-kompatibilitaet) erkläre.
- **Lautstärke des Gesangs.** Auf einem kleinen Lautsprecher ist die Stimme alles. Wenn du dich anstrengen musst, die Worte im Clip zu verstehen, ist der Gesang im Mix zu leise, nicht das Master.

Miss dein Master mit dem [LUFS-Meter](/loudness-meter) und sieh im [Streaming-Lautheitsrechner](/tools/streaming-loudness-calculator), wie jede Plattform es behandelt.

<blockquote class="pull">Ein Clip klingt am Handy gut, wenn sich der Mix überträgt, nicht wenn das Master lauter ist.</blockquote>

<div class="callout">Du bewirbst einen Release mit kurzen Videos? Ich mastere gleichzeitig für Streaming und Handylautsprecher. <a class="cta" href="/de/#contact">Schreib mir</a></div>

Ist nicht die Lautheit das Problem, sondern die Qualität, lies [warum Musik auf TikTok und Instagram schlecht klingt](/de/artikel/warum-musik-auf-tiktok-und-instagram-schlecht-klingt): Dort steht der Export Schritt für Schritt.

## Häufige Fragen

**Wie viele LUFS für TikTok?** TikTok veröffentlicht keinen Wert. Nutz dein Streaming-Master; extreme Lautheit bringt nach der Neucodierung keinen Vorteil.

**Brauche ich ein eigenes Master für Instagram Reels?** Nein. Ein Master, das sich am Handy gut überträgt, funktioniert überall.

**Warum klingt mein Song im Reel schlechter als auf Spotify?** Neucodierung, Handylautsprecher und oft ein Clip, der mitten in der Phrase beginnt. Prüf die Übertragung in Mono und am Handy, bevor du dem Master die Schuld gibst.
