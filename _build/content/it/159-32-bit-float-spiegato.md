---
slug: 32-bit-float-spiegato
title: "32 bit float: cos’è, quando serve davvero e quando è inutile"
seo_title: "32 bit float: cos’è e quando serve davvero"
description: "Differenza tra 24 bit e 32 bit float: perché non clippa, quando usarlo per registrare, esportare e consegnare, e cosa non può salvare in nessun caso."
dek: "Il formato che «non distorce mai» distorce eccome, se il problema è arrivato prima di lui. Ecco cosa fa davvero."
date: 2026-12-27
category: mixing
order: 21
---

<div class="tldr"><span class="box__title">In breve</span>
<ul>
<li>In 32 bit float i valori sopra lo zero restano intatti: abbassi il volume e tornano puliti.</li>
<li>Serve soprattutto dentro la DAW e nello scambio di file tra mix e mastering.</li>
<li>Non salva un preamp o un microfono già in distorsione.</li>
</ul></div>

Un file a 24 bit ha una scala fissa: il punto più alto è 0 dBFS e quello che va oltre viene tagliato. Un file a 32 bit float usa una scala mobile, come la notazione scientifica: la precisione resta di 24 bit, ma il punto zero si può spostare dove serve. Il risultato è una dinamica teorica di oltre 1500 dB, più di qualsiasi suono esistente.

<figure class="fig-web"><img src="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F0%2F00%2FMix_Pre_3_Sound_Device.jpg%2F1920px-Mix_Pre_3_Sound_Device.jpg&amp;w=1400&amp;q=80" srcset="/.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F0%2F00%2FMix_Pre_3_Sound_Device.jpg%2F1920px-Mix_Pre_3_Sound_Device.jpg&amp;w=800&amp;q=80 800w, /.netlify/images?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F0%2F00%2FMix_Pre_3_Sound_Device.jpg%2F1920px-Mix_Pre_3_Sound_Device.jpg&amp;w=1400&amp;q=80 1400w" sizes="(max-width: 760px) 100vw, 760px" width="1400" height="933" alt="Registratore portatile Sound Devices MixPre-3 con le sue manopole" loading="lazy" decoding="async"><figcaption>Sui registratori da campo il 32 bit float è arrivato presto: lì il livello non lo puoi rifare. Nella serie MixPre lo ha portato la versione II. <span class="credit">Foto: <a href="https://commons.wikimedia.org/wiki/File:Mix_Pre_3_Sound_Device.jpg" rel="noopener" target="_blank">Jenkuh</a>, <a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener" target="_blank">CC0</a>, via Wikimedia Commons</span></figcaption></figure>

## 16, 24, 32 float

| Formato | Dinamica teorica | Oltre 0 dBFS | Uso tipico |
|---|---|---|---|
| 16 bit | 96 dB | taglia | CD, ascolto |
| 24 bit | 144 dB | taglia | registrazione, distribuzione |
| 32 bit float | oltre 1500 dB | conserva | elaborazione, scambio, registrazione sul campo |

## Dove fa la differenza

1. **Dentro la DAW.** Quasi tutte lavorano già in virgola mobile. Per questo un canale può andare in rosso senza danni, se poi abbassi il master. Diverso è il discorso per i plugin che emulano l’analogico, che ai livelli reagiscono: leggi [gain staging](/it/articoli/gain-staging-daw).
2. **Tra mix e mastering.** Se per sbaglio il mix supera lo zero di 2 dB, in 32 bit float lo recupero intero. A 24 bit quei picchi non ci sono più.
3. **Tra due programmi.** Esporti, lavori, reimporti, senza dover mettere il dither ogni volta.
4. **Sul campo.** I registratori con doppio convertitore catturano un sussurro e un urlo senza toccare il gain.

## Dove non cambia niente

- **In ascolto.** Nessuno sente la differenza tra un master a 24 bit e lo stesso a 32.
- **Con una scheda audio normale.** Se il convertitore è a 24 bit, registrare in 32 float crea solo file più grandi: il clip avviene prima, nel convertitore.
- **Sulla distorsione già registrata.** Un microfono o un preamp saturo restano saturi.

## Cosa mandare e cosa pubblicare

Per il mastering manda il 32 bit float, senza limiter e senza normalizzare. Per la distribuzione serve quasi sempre il 16 o il 24 bit, e quella conversione la fa chi masterizza, con il dither giusto. Il perché è in [dither spiegato](/it/articoli/dither-cos-e-quando-usarlo).

<blockquote class="pull">Il 32 bit float è una rete di sicurezza. Non è un modo per imparare a camminare sul filo.</blockquote>

## Domande frequenti

**Meglio registrare a 24 bit o a 32 bit float?** Con una scheda audio tradizionale 24 bit bastano: tieni i picchi intorno a −12 dBFS. Il 32 float conviene con registratori fatti apposta.

**Il 32 bit float suona meglio del 24?** No, suona uguale. È più comodo da elaborare e più tollerante agli errori di livello.

**Se il mio mix va in rosso in 32 float devo preoccuparmi?** Il file è salvo, ma abbassa comunque il master: chi lo apre in un programma che converte a 24 bit sentirebbe il clip.

<div class="callout"><p><strong>Vuoi mandarmi il mix senza rischiare niente?</strong> WAV a 32 bit float, frequenza del progetto, nessun limiter: al resto penso io.</p><a class="cta" href="/it/mastering-online">Mastering online</a></div>
