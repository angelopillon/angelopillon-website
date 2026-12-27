---
slug: noise-gate-come-usarlo
title: "Noise gate: come regolarlo su batteria, voce e chitarra"
seo_title: "Noise gate: come regolare soglia, hold e release"
description: "Soglia, attacco, hold, release e range spiegati con valori di partenza per cassa, rullante, tom, chitarra e voce. E quando il gate fa più danni che altro."
dek: "Un gate regolato bene non si sente. Uno regolato male taglia le code, mangia le parole e fa sembrare il batterista un robot."
date: 2026-12-27
category: tutorial
order: 13
---

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>Il gate chiude il canale quando il segnale scende sotto la soglia.</li>
<li>Il parametro che salva tutto è il range: ridurre di 10-15 dB suona meglio che chiudere del tutto.</li>
<li>Con i filtri sul sidechain il gate del rullante smette di aprirsi con il charleston.</li>
</ul></div>

Il gate è un cancello comandato dal volume. Se il suono supera la soglia, passa. Se scende sotto, il cancello si chiude. È nato per togliere il rientro dei microfoni sulla batteria, e lì resta insostituibile. Sulla voce, molto meno.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F55%2FDrawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half%252C_angled_%25282015-02-01_by_mikael_altemark%2529.jpg%2F1920px-Drawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half%252C_angled_%25282015-02-01_by_mikael_altemark%2529.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F55%2FDrawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half%252C_angled_%25282015-02-01_by_mikael_altemark%2529.jpg%2F1920px-Drawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half%252C_angled_%25282015-02-01_by_mikael_altemark%2529.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F55%2FDrawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half%252C_angled_%25282015-02-01_by_mikael_altemark%2529.jpg%2F1920px-Drawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half%252C_angled_%25282015-02-01_by_mikael_altemark%2529.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="933" alt="Noise gate Drawmer DS201 con manopole di soglia, attacco, hold e decay" loading="lazy" decoding="async"><figcaption>Il DS201 ha reso famosi i filtri sul comando del gate: apre solo per il suono che scegli tu. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Drawmer_DS201_Dual_Noise_Gate-Ducker_-_left_half,_angled_(2015-02-01_by_mikael_altemark).jpg" rel="noopener" target="_blank">mikael altemark</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener" target="_blank">CC BY 2.0</a>, via Wikimedia Commons</span></figcaption></figure>

## I controlli in ordine

1. **Soglia:** alzala finché il rientro sparisce, poi abbassala finché anche i colpi più deboli passano.
2. **Range:** di quanti dB abbassa quando è chiuso. Parti da −12 dB.
3. **Attacco:** veloce sui colpi, sotto 1 ms. Se senti un click, allungalo un po’.
4. **Hold:** quanto resta aperto dopo il colpo. Evita che il cancello sbatta.
5. **Release:** quanto ci mette a chiudersi. Deve seguire la coda dello strumento.

## Valori di partenza

| Sorgente | Range | Attacco | Hold | Release |
|---|---|---|---|---|
| Cassa | −15 dB | 0,1-0,5 ms | 50-80 ms | 100-150 ms |
| Rullante | −10 dB | 0,1-0,5 ms | 60-100 ms | 120-200 ms |
| Tom | −20 dB | 0,5-1 ms | 150-250 ms | 300-600 ms |
| Chitarra high gain | −30 dB | 1 ms | 20-50 ms | 50-150 ms |
| Voce | −6 dB | 2-5 ms | 100-200 ms | 200-300 ms |

## Il trucco dei filtri

Il gate del rullante si apre con il charleston? Usa i filtri del sidechain e fagli ascoltare solo la zona 150-500 Hz, dove il rullante c’è e il charleston no. Per i tom fai lo stesso sulla loro nota fondamentale. Il suono che esce resta intero: il filtro agisce solo sul comando.

## Gate o expander?

L’expander è un gate gentile: invece di chiudere, abbassa in proporzione. Con rapporto 2:1 è la scelta migliore su voce, chitarra acustica e su un rullante suonato con molte ghost note.

## Quando lasciarlo spento

- **Voce:** meglio tagliare i silenzi a mano, come spiego in [togliere il rumore di fondo](/it/articoli/togliere-rumore-di-fondo-voce).
- **Jazz e batterie molto dinamiche:** il rientro fa parte del suono.
- **Overhead:** mai. Sono la batteria.
- **Tom suonati quattro volte in tutto il brano:** taglia le clip, fai prima.

<blockquote class="pull">Il rientro non è sempre un nemico. Spesso è la colla che tiene insieme il kit.</blockquote>

## Domande frequenti

**Il gate va prima o dopo il compressore?** Prima. Il compressore alza il rumore tra un colpo e l’altro e rende la soglia più difficile da trovare.

**Perché il gate mi taglia la coda del rullante?** Hold e release sono troppo corti, o il range è troppo ampio. Porta il range a −10 dB e allunga il release.

**Il gate serve sulle batterie campionate?** Quasi mai, perché non c’è rientro. Per accorciare un campione usa l’inviluppo o un transient shaper.

<div class="callout"><p><strong>La tua batteria è piena di rientri?</strong> La pulisco colpo per colpo, senza farle perdere respiro, poi la porto nel mix.</p><a class="cta" href="/it/mix-e-mastering-online">Mix e mastering online</a></div>
