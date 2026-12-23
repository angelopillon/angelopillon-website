---
slug: latenza-scheda-audio-buffer
title: "Latenza della scheda audio: tabella dei buffer, quanti ms si sentono e come ridurla"
seo_title: "Latenza scheda audio: tabella buffer in ms e come ridurla"
description: "Quanti millisecondi vale un buffer da 64, 128 o 512 campioni? La tabella a 44,1, 48 e 96 kHz, quanta latenza si sente cantando o suonando e come ridurla."
dek: "Canti e ti senti in ritardo, oppure la DAW gracchia. È lo stesso cursore, spostato dalla parte sbagliata. Ecco i numeri e cosa impostare quando registri e quando mixi."
date: 2026-12-23
category: tutorial
tutorial: true
howto:
  time: PT15M
  tools: ["Scheda audio con il suo driver", "DAW", "Cavo per il test di loopback"]
order: 69
---

<div class="howto-meta"><span><b>Tempo</b>15 minuti</span><span><b>Livello</b>Base</span><span><b>Serve</b>La tua scheda audio, la DAW, il driver aggiornato</span></div>

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>Latenza di un buffer = campioni ÷ frequenza. 128 campioni a 48 kHz sono 2,7 ms, che diventano almeno 5,3 tra andata e ritorno.</li>
<li>Per registrare usa 64 o 128 campioni. Per mixare 512 o 1024: la latenza lì non ti serve bassa.</li>
<li>Chi canta in cuffia è il più sensibile. Se senti il ritardo, attiva il monitoraggio diretto della scheda.</li>
<li>Clic e interruzioni vogliono dire buffer troppo basso per il lavoro che la CPU sta facendo.</li>
</ul></div>

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F58%2FFocusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_%2528by_Matt_Vanacoro%2529.jpg%2F1920px-Focusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_%2528by_Matt_Vanacoro%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F58%2FFocusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_%2528by_Matt_Vanacoro%2529.jpg%2F1920px-Focusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_%2528by_Matt_Vanacoro%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F58%2FFocusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_%2528by_Matt_Vanacoro%2529.jpg%2F1920px-Focusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_%2528by_Matt_Vanacoro%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="933" alt="Interfaccia audio USB Focusrite Forte accanto a una tastiera" loading="lazy" decoding="async"><figcaption>Tutto quello che senti in cuffia mentre registri passa due volte da qui: in entrata e in uscita. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Focusrite_Forte_2x4_USB_audio_interface_-_2014_NAMM_Show_(by_Matt_Vanacoro).jpg" rel="noopener" target="_blank">Matt Vanacoro</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

La latenza è il tempo che passa tra quando canti o suoni e quando ti senti in cuffia. Il computer non lavora campione per campione: li raccoglie a gruppi, il buffer, li elabora e li rimanda fuori. Più il gruppo è grande, più il computer lavora tranquillo e più aspetti.

## La tabella: quanti millisecondi vale il tuo buffer

<!--grid-->

| Buffer | 44,1 kHz | 48 kHz | 96 kHz | Andata e ritorno a 48 kHz | Come stare a |
|---|---|---|---|---|---|
| **32** | 0,7 ms | 0,7 ms | 0,3 ms | 1,3 ms | 0,5 m |
| **64** | 1,5 ms | 1,3 ms | 0,7 ms | 2,7 ms | 0,9 m |
| **128** | 2,9 ms | 2,7 ms | 1,3 ms | 5,3 ms | 1,8 m |
| **256** | 5,8 ms | 5,3 ms | 2,7 ms | 10,7 ms | 3,7 m |
| **512** | 11,6 ms | 10,7 ms | 5,3 ms | 21,3 ms | 7,3 m |
| **1024** | 23,2 ms | 21,3 ms | 10,7 ms | 42,7 ms | 14,6 m |
| **2048** | 46,4 ms | 42,7 ms | 21,3 ms | 85,3 ms | 29,3 m |

Le prime tre colonne sono il ritardo di un solo buffer. Nella realtà ne attraversi almeno due, uno in ingresso e uno in uscita: è la colonna «andata e ritorno». A questo si aggiungono i convertitori e un margine di sicurezza del driver, di solito tra 1 e 3 ms.

L’ultima colonna traduce il numero in qualcosa che conosci: il suono in aria percorre circa 34 centimetri per millisecondo. Suonare la chitarra con 10,7 ms di latenza è come stare a meno di quattro metri dall’amplificatore. Nessuno, su un palco, lo chiama ritardo.

## Quanta latenza è troppa?

Dipende da cosa fai e da come ti ascolti. Uno studio presentato alla Audio Engineering Society da Lester e Boley ha trovato che la latenza accettabile va da 42 ms a meno di 1,4 ms, secondo lo strumento e il monitoraggio, e che con le casse si tollera più ritardo che con gli auricolari. Questi sono i valori pratici che consiglio:

| Cosa fai | Resta sotto | Perché |
|---|---|---|
| Cantare in cuffia | 5 ms, o monitoraggio diretto | la voce ti arriva subito dalle ossa della testa e si somma a quella in ritardo |
| Batteria, percussioni, finger drumming | 6-8 ms | l’attacco è tutto |
| Chitarra o basso con amp sim | 10 ms | come stare a tre metri dall’ampli |
| Tastiere e synth MIDI | 10-12 ms | gli attacchi morbidi perdonano |
| Mixare e fare editing | non importa | stai ascoltando, non suonando |

## Come ridurla, passo per passo

<ol class="steps-list">
<li><div><h3>Usa il driver giusto</h3><p>Su Windows scegli il driver ASIO del produttore, non quello generico. Su Mac ci pensa Core Audio. È il passaggio che fa più differenza, più della porta USB o Thunderbolt.</p></div></li>
<li><div><h3>Abbassa il buffer solo mentre registri</h3><p>Parti da 128 campioni. Se il computer regge, scendi a 64. Se senti clic, risali. Finita la ripresa, torna a 512 o 1024.</p></div></li>
<li><div><h3>Attiva la modalità a bassa latenza</h3><p>Limiter con look-ahead, EQ a fase lineare, de-noiser e riverberi a convoluzione aggiungono ritardo che il buffer non mostra. Quasi ogni DAW ha una modalità che li sospende mentre registri: usala, oppure disattivali a mano.</p></div></li>
<li><div><h3>Passa al monitoraggio diretto</h3><p>Molte schede mandano il microfono in cuffia senza passare dal computer: latenza quasi zero. Le interfacce con DSP fanno lo stesso con compressore e riverbero inseriti. Io lavoro con una UA Apollo, che fa esattamente questo: chi canta si sente con un suono già bello e senza ritardo.</p></div></li>
<li><div><h3>Congela le tracce pesanti</h3><p>Synth e catene di plugin complesse occupano la CPU. Congelale o esportale in audio prima di abbassare il buffer.</p></div></li>
<li><div><h3>Misura la latenza vera</h3><p>Collega un’uscita a un ingresso con un cavo, manda un clic e registralo su un’altra traccia. La distanza tra i due è il ritardo che la DAW non sta compensando. Se è più di qualche campione, correggilo nelle impostazioni audio.</p></div></li>
</ol>

<blockquote class="pull">Buffer basso quando suoni, buffer alto quando mixi. È l’unica regola da ricordare.</blockquote>

## La latenza rovina la registrazione?

No, di norma. La DAW sa quanto ritardo introduce la scheda e sposta indietro la traccia registrata, così resta a tempo. Il problema è solo quello che senti mentre suoni, che però cambia come suoni: chi si ascolta in ritardo tende a rallentare.

Se le tracce risultano sempre in ritardo rispetto al clic, il driver sta comunicando un valore sbagliato. Il test con il cavo te lo dice in un minuto.

## Conviene lavorare a 96 kHz per avere meno latenza?

A parità di buffer il ritardo si dimezza, ma il computer deve elaborare il doppio dei campioni, quindi spesso ti costringe a un buffer più grande. Il guadagno è piccolo e i file raddoppiano. Scegli la frequenza per altri motivi: li trovi in [44,1, 48 o 96 kHz](/it/articoli/frequenza-di-campionamento-44-48-96-khz).

## Domande frequenti

**Che buffer devo usare per registrare la voce?** 64 o 128 campioni a 48 kHz, oppure monitoraggio diretto della scheda con un buffer qualsiasi. La seconda strada è quella più comoda per chi canta.

**Che buffer per mixare?** 512 o 1024 campioni. La CPU respira e puoi usare più plugin. L’audio esportato è identico, qualunque sia il buffer.

**Perché sento clic e scrocchi?** Il computer non fa in tempo a riempire il buffer. Alzalo, congela le tracce pesanti, chiudi gli altri programmi e collega la scheda direttamente al computer, senza hub.

**Thunderbolt ha meno latenza di USB?** Può averne meno, ma conta soprattutto la qualità del driver. Una buona scheda USB batte una scheda Thunderbolt con un driver mediocre.

<div class="callout"><p><strong>Hai registrato in casa e vuoi che suoni come un disco?</strong> Mandami le tracce: le pulisco, le allineo e le porto a mix e master.</p><a class="cta" href="/it/mix-e-mastering-online">Mix e mastering online</a></div>

## Fonti

- [Lester e Boley, The Effects of Latency on Live Sound Monitoring, AES 123](https://aes2.org/publications/elibrary-page/?id=14256)
- [ProSoundWeb, la latenza messa in contesto](https://www.prosoundweb.com/a-matter-of-timing-clarifying-latency-and-putting-it-into-context/)
