---
slug: mastering-techno
title: "Mastering techno: cassa, rumble e loudness da club"
seo_title: "Mastering techno: cassa, rumble e loudness"
description: "Come si masterizza un brano techno: cassa e rumble, sub in mono, transienti, alti, loudness da club e true peak, con gli errori che sento nei premaster."
dek: "Nella techno il mastering decide se la cassa ti colpisce nel petto o si perde nell’impianto del club. Ecco come lavoro, dal premaster alla versione per i DJ."
date: 2026-11-29
category: electronic
order: 0
---

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>Un master techno deve funzionare su un impianto da club e in cuffia: cassa, sub e alti sono le priorità.</li>
<li>Il rumble deve riempire senza coprire la cassa; il sub sotto i 100 Hz deve essere mono e stabile.</li>
<li>Loudness tipica tra −8 e −6 LUFS integrati, con il true peak a −0,3 dBTP e i transienti della cassa salvi.</li>
<li>Mandami un premaster senza limiter, con una reference dell’etichetta a cui punti.</li>
</ul></div>

La techno è uno dei generi che masterizzo di più, insieme a melodic, afro e deep house. È anche uno dei più spietati: un brano techno verrà ascoltato su impianti da club con subwoofer enormi, in cuffia da DJ, su Beatport, su Spotify. Ogni debolezza nei bassi, sull’impianto di un club diventa evidentissima.

Il lavoro del mastering qui è preciso: proteggere la cassa, controllare il sub, dare energia agli alti senza ferire e consegnare un master che i DJ possano mixare senza correzioni.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fb4%2FRote_Sonne_Nightclub_Munich_Dance_Floor.jpg%2F1920px-Rote_Sonne_Nightclub_Munich_Dance_Floor.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fb4%2FRote_Sonne_Nightclub_Munich_Dance_Floor.jpg%2F1920px-Rote_Sonne_Nightclub_Munich_Dance_Floor.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2Fb%2Fb4%2FRote_Sonne_Nightclub_Munich_Dance_Floor.jpg%2F1920px-Rote_Sonne_Nightclub_Munich_Dance_Floor.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Pista da ballo di un club techno con luci rosse e persone che ballano" width="1400" height="1050" loading="lazy" decoding="async"><figcaption>Un club techno di Monaco: il posto dove ogni decisione presa nei bassi si sente, letteralmente, nel petto. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Rote_Sonne_Nightclub_Munich_Dance_Floor.jpg" rel="noopener" target="_blank">viernullvier</a>, <a href="https://creativecommons.org/licenses/by-sa/2.0/" rel="noopener" target="_blank">CC BY-SA 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## Cosa deve fare un master techno

- **Una cassa che colpisce.** Il transiente deve arrivare intatto anche a volume alto.
- **Un rumble che riempie senza coprire.** Il basso riverberato o distorto tipico della techno deve respirare intorno alla cassa.
- **Un sub mono e stabile.** Sotto i 100 Hz l’impianto del club è spesso mono: tutto quello che è nei lati si perde o si cancella.
- **Alti che brillano senza ferire.** Hi-hat, ride e percussioni portano l’energia, ma a volume da club diventano facilmente taglienti.
- **Energia costante.** Un brano di sette minuti deve tenere il livello dall’inizio alla fine, perché il DJ lo mixa in due punti diversi.

## La cassa e il rumble

Nella techno il rapporto tra cassa e rumble è tutto. Il rumble di solito è compresso in sidechain dalla cassa: se nel premaster questo movimento è troppo debole, la cassa si impasta con il basso e perde punch; se è troppo forte, il brano pompa in modo innaturale.

In mastering su un file stereo posso intervenire con un EQ dinamico nella zona 40-80 Hz e con una compressione che rispetti l’attacco della cassa, ma i margini sono limitati. Quando il rapporto è proprio sbagliato, la soluzione migliore è lavorare con gli stem o chiedere una correzione nel mix. Come gestisco le basse nel mix lo racconto nell’articolo sulle [basse nella melodic techno](/it/articoli/basse-melodic-techno).

## Il sub: mono, pulito, accordato

- **Mono sotto i 100-120 Hz.** Con un [EQ mid/side](/it/articoli/eq-mid-side-mastering) tolgo i bassi dai lati: il sub diventa stabile e il master guadagna margine.
- **Niente infrasuoni.** Sotto i 25-30 Hz spesso c’è solo energia inutile che consuma headroom. Un passa-alto morbido lì libera spazio per la cassa.
- **Accordatura.** Una cassa accordata sulla tonalità del brano suona più grande sull’impianto. Va fatto nel mix: il tutorial su [kick e 808](/it/articoli/accordare-kick-808) spiega come.

## Transienti e loudness

Un master techno da club sta tipicamente tra −8 e −6 LUFS integrati. Arrivarci senza appiattire la cassa è il vero lavoro:

- **Compressione lenta sul bus.** Nella mia catena l’SSL Fusion e l’API 2500 incollano e danno profondità con un attacco che lascia passare il colpo.
- **Nastro.** Aggiunge densità ai bassi e arrotonda i picchi più duri, senza effetti collaterali udibili.
- **Clipper prima del limiter.** Taglia i picchi più brevi della cassa in modo quasi inudibile e lascia al limiter un lavoro più leggero.
- **True peak a −0,3 o −0,2 dBTP.** Abbastanza per restare al sicuro dalla codifica, senza buttare via volume come a −1 dBTP.

| Elemento | Problema tipico nel premaster | Cosa faccio in mastering |
|---|---|---|
| Cassa | transiente schiacciato da un limiter sul mix | chiedo il premaster senza limiter, poi proteggo l’attacco |
| Rumble | copre la cassa | EQ dinamico tra 40 e 80 Hz, oppure stem |
| Sub | largo, instabile in mono | mono sotto i 100-120 Hz |
| Hi-hat e percussioni | aspri tra 6 e 10 kHz | EQ dinamico sui picchi |
| Pad e atmosfere | fango tra 200 e 400 Hz | taglio morbido, compressione multibanda leggera |
| Livello | troppo dinamico o già schiacciato | loudness adatta al genere e all’etichetta |

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F2b%2FBob_Beaman_Nightclub_-_DJ_Booth.jpg%2F1920px-Bob_Beaman_Nightclub_-_DJ_Booth.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F2b%2FBob_Beaman_Nightclub_-_DJ_Booth.jpg%2F1920px-Bob_Beaman_Nightclub_-_DJ_Booth.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F2%2F2b%2FBob_Beaman_Nightclub_-_DJ_Booth.jpg%2F1920px-Bob_Beaman_Nightclub_-_DJ_Booth.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" alt="Consolle di un DJ in un club techno con giradischi e lettori CDJ" width="1400" height="649" loading="lazy" decoding="async"><figcaption>La consolle di un club: il master deve permettere al DJ di mixare il brano senza toccare l’EQ. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Bob_Beaman_Nightclub_-_DJ_Booth.jpg" rel="noopener" target="_blank">Arnold Jaeger Werner</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## Club e streaming: uno o due master?

Spesso un solo master funziona ovunque: lo stesso file va su Beatport, su Bandcamp e su Spotify, dove viene abbassato dalla normalizzazione. Quando l’uscita è pensata soprattutto per lo streaming, a volte preparo anche una versione meno limitata, che dopo la normalizzazione suona più aperta. Ne parlo nel dettaglio in [mastering per Beatport o per Spotify](/it/articoli/mastering-beatport-vs-spotify).

<blockquote class="pull">In club la cassa non si ascolta, si sente nel petto. Il mastering deve proteggerla.</blockquote>

## Cosa mandarmi

<div class="box"><span class="box__title">Il premaster techno ideale</span>
<ul>
<li>WAV alla frequenza del progetto, senza limiter né clipper sul bus del mix.</li>
<li>Picchi intorno a −6 dBFS, nessun clip.</li>
<li>Una o due reference dell’etichetta o del DJ a cui punti.</li>
<li>Note sul contesto: peak time, warm up, uscita in vinile o solo digitale.</li>
<li>Se il rapporto tra cassa e rumble è delicato, anche gli stem principali.</li>
</ul></div>

Se il mix ha già un limiter che ti piace, mandami entrambe le versioni. Il perché lo spiego in [gli errori nel premaster](/it/articoli/errori-premaster). Per capire quanto spingere il volume prima di mandarlo, leggi [come rendere un mix più forte senza schiacciarlo](/it/articoli/come-rendere-un-mix-piu-forte). Se ti serve anche il mix, la pagina è [mix e mastering techno ed EDM](/it/mix-mastering-techno-edm).

## Domande frequenti

**A quanti LUFS si masterizza la techno?** Per il club, di solito tra −8 e −6 LUFS integrati. Il numero esatto dipende dal sottogenere, dall’etichetta e da quanto il brano regge senza perdere la cassa.

**Il sub nella techno deve essere mono?** Sotto i 100-120 Hz sì: è più stabile sugli impianti da club e lascia più margine al master.

**Serve un master diverso per Beatport?** Non sempre. Spesso un master da club va bene anche in streaming; in alcuni casi preparo una seconda versione meno limitata per Spotify.

**Si può masterizzare la techno in cuffia?** Si può controllare, ma le decisioni sui bassi richiedono monitor e una stanza che riproducano bene il sub, e un riscontro su un impianto da club.

<div class="callout"><p><strong>Hai un brano techno pronto per l’etichetta?</strong> Mastering nella catena analogica, con cassa protetta, sub mono e loudness da club.</p><a class="cta" href="/it/mastering-online">Mastering online</a></div>
