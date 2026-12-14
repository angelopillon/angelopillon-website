# -*- coding: utf-8 -*-
"""Free tools in Portuguese (Brazil): metadata, interface strings and hub. Same keys as the English data in tools.py."""

P = "/pt/ferramentas/"
NOTES = ["Dó", "Dó♯", "Ré", "Ré♯", "Mi", "Fá", "Fá♯", "Sol", "Sol♯", "Lá", "Lá♯", "Si"]
FLATS = ["Dó", "Ré♭", "Ré", "Mi♭", "Mi", "Fá", "Sol♭", "Sol", "Lá♭", "Lá", "Si♭", "Si"]

COMMON = dict(
    decoding="Decodificando…", busy="Analisando… {p}%", done="Medido: {name}", error="Não foi possível ler esse arquivo. Tente WAV, AIFF, FLAC ou MP3.",
    notAudio="Isso não é um arquivo de áudio.", copied="Copiado", play="Play", pause="Pausa", none="Nenhum", no="Não", waiting="Aguardando uma faixa",
    drop="Solte aqui um WAV, AIFF, FLAC ou MP3, ou escolha um arquivo. A análise roda no seu computador; nada é enviado.",
    choose="Escolher um arquivo", privacy="Roda localmente. Nada é enviado.",
)
PLAT_NOTES = dict(pClub="Sem normalização: toca como foi masterizada", pLimiter="Aumentada até o limiter do Spotify", pNoUp="Mais baixa que a referência, não é aumentada",
                  pCapped="Aumentada só até onde os picos permitem", pDown="Abaixada", pOn="Na referência")
CTA_TEXT = "Quer um ouvido treinado na sua faixa? Mixagem e masterização são o trabalho que eu faço todos os dias."

HUB = dict(
    eyebrow="Instrumentos de estúdio, no seu navegador",
    facts=[("15", "Ferramentas"), ("0 MB", "Enviados"), ("ITU-R BS.1770-4", "Padrão de loudness"), ("Grátis", "Sem cadastro")],
    h1="Ferramentas de áudio gratuitas",
    lead="Quinze ferramentas do dia a dia do estúdio, refeitas para rodar no navegador. Seu áudio é processado no seu computador e nunca é enviado.",
    title="Ferramentas de áudio gratuitas para mixagem e masterização | Angelo Pillon",
    description="Ferramentas gratuitas no navegador para produtores e engenheiros: medidor de LUFS, tom e BPM, analisador de fase, player A/B, delay, gerador de tons, teste de caixas de som, metrônomo, decibéis, tabela de notas e mais.",
)
HUB_OTHER = ("Português", "ferramentas em português")

META = {
    "meter": dict(
        mini="−14,0 LUFS", path=P + "medidor-lufs", name="Medidor de LUFS", h1="Medidor de LUFS online",
        title="Medidor de LUFS online grátis: loudness, true peak, LRA | Angelo Pillon",
        description="Meça LUFS integrado, short-term e momentary, true peak com oversampling, LRA, tom e BPM no navegador. Veja como o Spotify, o Apple Music e o YouTube vão tocar a sua master.",
        lead="A medição completa da ITU-R BS.1770-4, mais tom, andamento e uma prévia plataforma por plataforma. Solte a sua master; nada sai do seu computador.",
        short="Loudness integrado, short-term e momentary, true peak, range, tom e andamento."),
    "keybpm": dict(
        mini="8A  124 BPM", path=P + "descobrir-tom-bpm", name="Tom e BPM", h1="Detector de tom e BPM",
        title="Descobrir o tom e o BPM de uma música online, grátis | Angelo Pillon",
        description="Descubra o tom, o código Camelot e o BPM de qualquer música a partir de um arquivo de áudio, grátis e no navegador. Com nível de confiança, tom relativo e andamento pela metade ou em dobro.",
        lead="Solte uma faixa e veja o tom, o código Camelot e o andamento. A análise roda no seu computador; nada é enviado.",
        short="O tom, o código Camelot e o andamento de qualquer faixa, a partir do arquivo."),
    "stereo": dict(
        mini="+0,82 corr", path=P + "analisador-fase-estereo", name="Analisador de estéreo e fase", h1="Analisador de estéreo e fase",
        title="Analisador de estéreo e fase: correlação e compatibilidade mono | Angelo Pillon",
        description="Confira a correlação de fase, a largura estéreo, o balanço e a compatibilidade mono de uma mix ou master, no total e por banda de frequência, com vetorscópio ao vivo e botão de mono.",
        lead="O quanto a sua mix abre de verdade, onde ela desmonta em mono e se os graves estão seguros para um sistema de club.",
        short="Correlação, equilíbrio entre mid e side e compatibilidade mono, no total e por banda."),
    "ab": dict(
        mini="B −1,6 dB", path=P + "player-ab-referencia", name="Player A/B de referência", h1="Player A/B de referência",
        title="Player A/B com faixa de referência, no mesmo loudness | Angelo Pillon",
        description="Compare a sua mix com uma faixa de referência no mesmo loudness, trocando entre as duas na hora. Com modo às cegas. Roda no seu navegador.",
        lead="O que toca mais alto sempre parece melhor, então a comparação só é justa no mesmo loudness. Carregue duas faixas e troque sem intervalo.",
        short="Sua faixa contra uma referência, no mesmo loudness, com troca sem intervalo."),
    "delay": dict(
        mini="124 BPM 484 ms", path=P + "calculadora-delay-reverb", name="Calculadora de delay e reverb", h1="Calculadora de tempos de delay e reverb",
        title="BPM para ms: calculadora de delay e reverb com tap tempo | Angelo Pillon",
        description="Converta BPM em tempos de delay em milissegundos para figuras simples, pontuadas e tercinas, com pre-delay e decay do reverb, release do compressor e tap tempo.",
        lead="Digite o andamento ou marque com toques. Todos os valores estão em milissegundos e são copiados com um clique.",
        short="Marque o andamento e veja tempos de delay, pre-delay e decay em milissegundos."),
    "streaming": dict(
        mini="Spotify −4,9 dB", path=P + "calculadora-loudness-streaming", name="Loudness no streaming", h1="Calculadora de loudness no streaming",
        title="Loudness no streaming: calculadora para Spotify, Apple Music, YouTube | Angelo Pillon",
        description="Informe o LUFS integrado e o true peak, ou meça um arquivo, e veja quanto o Spotify, o Apple Music, o YouTube, o Tidal, o Amazon Music e o Deezer aumentam ou abaixam a sua master.",
        lead="A normalização decide em que volume a sua master toca de verdade. Aqui você vê o ganho que cada plataforma aplica e o que acontece com os picos.",
        short="Quanto cada plataforma abaixa a sua master e o que acontece com os picos."),
    "camelot": dict(
        mini="8A 7A 9A 8B", path=P + "roda-camelot", name="Roda de Camelot", h1="Roda de Camelot interativa",
        title="Roda de Camelot interativa para mixagem harmônica | Angelo Pillon",
        description="Escolha um tom ou um código Camelot e veja todos os tons compatíveis para a mixagem harmônica: vizinhos, relativo, aumento de energia e mudança de semitom.",
        lead="Escolha um tom na roda. Os compatíveis acendem, com o movimento que leva até cada um.",
        short="Tons compatíveis para a mixagem harmônica, a partir de qualquer tom ou código Camelot."),
    "royalties": dict(
        mini="100k  $400", path=P + "calculadora-royalties-streaming", name="Calculadora de royalties de streaming", h1="Calculadora de royalties de streaming",
        title="Calculadora de royalties: quanto o Spotify paga por stream | Angelo Pillon",
        description="Estime quanto os seus streams rendem no Spotify, Apple Music, YouTube Music, Amazon Music, Tidal e Deezer, e quantos streams você precisa para chegar a uma meta.",
        lead="Digite os seus streams por plataforma e veja uma estimativa dos royalties de gravação, antes e depois do que fica com a sua distribuidora ou gravadora.",
        short="Quanto os seus streams rendem em cada plataforma e quantos você precisa para uma meta."),
    "tuning": dict(
        mini="Fá1 43,7 Hz", path=P + "afinar-kick-808", name="Afinar kick e 808", h1="Tabela para afinar kick e 808",
        title="Afinar kick e 808: tabela de notas e frequências por tom | Angelo Pillon",
        description="Encontre as frequências de todas as notas do seu tom entre 25 e 130 Hz, converta Hz em notas e cents e toque tons de referência para afinar o kick e o 808.",
        lead="Escolha o tom da faixa. A tabela mostra onde ficam a tônica, a terça e a quinta no registro grave.",
        short="De notas para frequências, e as fundamentais graves que combinam com o seu tom."),
    "filesize": dict(
        mini="24/48  51,8 MB", path=P + "calculadora-tamanho-audio", name="Tamanho de arquivos de áudio", h1="Calculadora de tamanho e bitrate de arquivos de áudio",
        title="Tamanho de um arquivo de áudio: WAV, AIFF, FLAC, MP3 e bitrate | Angelo Pillon",
        description="Calcule o tamanho e o bitrate de um arquivo WAV, AIFF, FLAC, MP3 ou AAC a partir da taxa de amostragem, da profundidade de bits, dos canais e da duração, e quanto áudio cabe em um espaço.",
        lead="Escolha o formato e a duração: o tamanho e o bitrate se atualizam enquanto você digita, ao lado dos formatos que você mais vai entregar.",
        short="Tamanho e bitrate de arquivos WAV, FLAC, MP3 e AAC, a partir do formato e da duração."),
    "tone": dict(
        mini="440 Hz  Lá4", path=P + "gerador-de-tons", name="Gerador de tons", h1="Gerador de tons online",
        title="Gerador de tons online: senoidal, sweep, ruído rosa e branco | Angelo Pillon",
        description="Gerador de tons e frequências online e grátis: senoidal, triangular, quadrada e dente de serra de 20 Hz a 20 kHz, sweeps, ruído rosa e branco, por canal e em um nível fixo em dBFS.",
        lead="Escolha uma forma de onda e uma frequência e aperte play. A nota, o período e o comprimento de onda se atualizam conforme você mexe.",
        short="Senoidal, sweeps e ruído rosa de 20 Hz a 20 kHz, em um nível fixo e por canal."),
    "speakers": dict(
        mini="E · D · fase", path=P + "teste-caixas-fones", name="Teste de caixas de som e fones", h1="Teste de caixas de som e fones de ouvido",
        title="Teste de caixas de som e fones: esquerda/direita, polaridade | Angelo Pillon",
        description="Teste as suas caixas de som ou fones de ouvido em um minuto: canal esquerdo e direito, polaridade, até onde os graves descem, até onde os agudos chegam e um sweep completo de 20 Hz a 20 kHz.",
        lead="Antes de confiar em uma mix, confira em que você está ouvindo. Cinco testes curtos, começando com o volume baixo.",
        short="Esquerda e direita, polaridade, limites de graves e agudos e um sweep completo, para caixas de som e fones."),
    "metronome": dict(
        mini="120 BPM  4/4", path=P + "metronomo-online", name="Metrônomo", h1="Metrônomo online com tap tempo",
        title="Metrônomo online grátis: tap tempo, acentos e subdivisões | Angelo Pillon",
        description="Metrônomo online gratuito, com precisão de amostra: de 30 a 300 BPM, tap tempo, de 1 a 12 tempos por compasso, acentos, colcheias, tercinas e semicolcheias. Funciona também no celular.",
        lead="Ajuste o andamento, ou marque com toques, e aperte iniciar. O clique é agendado no relógio de áudio, por isso se mantém firme.",
        short="Um clique firme de 30 a 300 BPM, com tap tempo, acentos e subdivisões."),
    "db": dict(
        mini="−6 dB = ×0,5", path=P + "calculadora-decibeis", name="Calculadora de decibéis", h1="Calculadora de decibéis para áudio",
        title="Calculadora de decibéis: dB para razão, soma de níveis, dBu e dBV | Angelo Pillon",
        description="Converta decibéis em razões de amplitude e de potência, some níveis em dB, passe entre dBu, dBV e volts e veja quanto o nível cai com a distância. Grátis, no seu navegador.",
        lead="Quatro pequenas calculadoras para as contas com decibéis que aparecem em toda sessão. Digite em qualquer campo e os outros acompanham.",
        short="De decibéis para razões, soma de níveis, dBu, dBV e volts, e nível com a distância."),
    "notes": dict(
        mini="Lá4 440 Hz", path=P + "tabela-frequencias-notas", name="Tabela de frequências das notas", h1="Tabela de frequências das notas e conversor de Hz para nota",
        title="Frequência das notas musicais: tabela e conversor de Hz para nota | Angelo Pillon",
        description="A frequência de cada nota de Dó0 a Si8, com números MIDI, um conversor de Hz para nota com cents e qualquer afinação de referência de 432 a 444 Hz. Clique em uma nota para ouvir.",
        lead="Todas as notas com a sua frequência, em uma tabela. Converta uma frequência na nota mais próxima, ou uma nota em hertz.",
        short="A frequência de cada nota de Dó0 a Si8, com um conversor de Hz para nota."),
}

L = {}
L["meter"] = dict(
    target="Alvo", integrated="Integrado", stmax="Short-term máx.", mmax="Momentary máx.", tp="True peak", sp="Pico de amostra", corr="Correlação", tempo="Andamento", key="Tom",
    width="Largura (S/M)", duration="Duração", loudest="Ponto mais alto em", plr="PLR",
    vQuiet="Baixo demais para calcular um loudness integrado com gate.", vOn="O loudness integrado está no seu alvo de {t} LUFS.",
    vOver="{d} LU acima do seu alvo de {t} LUFS.", vUnder="{d} LU abaixo do seu alvo de {t} LUFS.",
    tpOver="Um true peak de {tp} dBTP vai clipar depois da codificação com perdas.", tpEdge="Um true peak de {tp} dBTP está no limite do teto de −0,3 a −0,2 dBTP.", tpOk="Um true peak de {tp} dBTP é seguro.",
    plrDense="muito denso", plrLoud="denso", plrBal="equilibrado", plrDyn="dinâmico",
    cClip="Clipping", cClipYes="{n} sequências de amostras em fundo de escala", cTp="Teto de true peak", cTpOver="Acima de −0,1 dBTP: abaixe o teto do limiter",
    cTpEdge="Entre −0,35 e −0,1 dBTP", cTpOk="Abaixo de −0,35 dBTP", cPlr="Pico em relação ao loudness", cPhase="Fase", cPhaseBad="Correlação negativa: partes se cancelam em mono",
    cPhaseWide="Muito aberto: confira em mono", cPhaseOk="Saudável", cMono="Dual mono", cMonoYes="Esquerda e direita são idênticas", cDc="Offset de DC",
    cFloor="Trechos mais baixos", cLoud="Momento mais alto", cKey="Tom estimado", conf_High="confiança alta", conf_Medium="confiança média", conf_Low="confiança baixa",
    refDone="Referência medida: {name}", needMain="Meça primeiro a sua própria faixa.", reportCopied="Relatório copiado", measuredWith="Medido com",
    t_stream="Streaming −14", t_apple="Apple −16", t_club="Club −9", t_custom="Personalizado", copy_report="Copiar relatório",
    h_timeline="Loudness short-term", h_wave="Forma de onda", h_platforms="Como as plataformas vão tocar", h_checks="Verificações", h_compare="Comparar com uma referência",
    th_platform="Plataforma", th_ref="Referência", th_gain="Ganho", th_peak="Pico depois", th_note="Nota", th_metric="Medida", th_yours="Sua faixa", th_refcol="Referência", th_diff="Diferença",
    drop_ref="Solte uma faixa de referência para comparar com a sua.", tempo_unit="BPM",
)
L["keybpm"] = dict(
    key="Tom", cam="Camelot", tempo="Andamento", rel="Tom relativo", conf="Confiança", maj="maior", min="menor",
    notes_maj=["Dó", "Ré♭", "Ré", "Mi♭", "Mi", "Fá", "Fá♯", "Sol", "Lá♭", "Lá", "Si♭", "Si"], notes_min=["Dó", "Dó♯", "Ré", "Mi♭", "Mi", "Fá", "Fá♯", "Sol", "Sol♯", "Lá", "Si♭", "Si"],
    halfdouble="Metade {h} · dobro {d}", compat="Mixa bem com", open_wheel="Abrir na roda de Camelot", open_delay="Tempos de delay neste andamento",
    noTempo="Sem pulso constante", tooShort="Menos de 15 segundos: curto demais para estimar o andamento.", empty="Solte uma faixa para ver o tom e o andamento.",
    conf_High="alta", conf_Medium="média", conf_Low="baixa", copyAll="Copiar tom e BPM", lowNote="Confiança baixa: confira o tom de ouvido sobre a linha de baixo.",
)
L["stereo"] = dict(
    r_corr="Correlação média", r_cmin="Correlação mínima", r_neg="Tempo abaixo de zero", r_bal="Balanço", r_width="Largura (S/M)", r_mono="Soma em mono",
    band0="Sub", band1="Graves", band2="Médios-graves", band3="Médios", band4="Presença", band5="Ar", th_band="Banda", th_corr="Correlação", th_width="Largura", th_share="Energia",
    h_bands="Por banda", h_tl="Correlação ao longo do tempo", h_scope="Vetorscópio, os 8 segundos mais altos", h_notes="O que significa", h_live="Ouvir",
    nMonoFile="O arquivo é mono ou dual mono: não há imagem estéreo para conferir.",
    nLowWide="Os graves estão abertos: abaixo de 200 Hz deveriam ser quase mono para vinil e sistemas de club.",
    nNeg="{p}% da faixa tem correlação negativa: essas partes perdem nível ou somem em mono.",
    nMonoLoss="Somada em mono, a faixa cai {d} LU: mais que os 3 LU de um material totalmente descorrelacionado.",
    nBal="O canal {s} está {d} dB mais alto.", left="esquerdo", right="direito",
    nOk="O campo estéreo está saudável: boa correlação, graves seguros em mono e balanço centralizado.",
    m_stereo="Estéreo", m_mono="Mono", m_side="Side", live_corr="Correlação ao vivo",
)
L["ab"] = dict(
    a="A, sua faixa", b="B, referência", empty="Nenhuma faixa carregada", applied="igualado com {g}", hidden="Oculto para a escuta às cegas",
    ready="Pronto. Aperte play e troque com A, B ou X.", addOther="Carregada. Adicione a outra faixa.", match="Igualar loudness", blind="Modo às cegas", reveal="Revelar",
    revealed="1 era {one}, 2 era {two}.", keys="Teclas: espaço toca e pausa, A e B escolhem, X troca.",
)
L["delay"] = dict(
    bpm="Andamento (BPM)", tap="Tap tempo", tapMore="Continue marcando", taps="{n} toques", half="Metade", double="Dobro", note="Figura", straight="Simples", dotted="Pontuada", triplet="Tercina",
    rate="Frequência do LFO", h_delay="Tempos de delay", h_reverb="Reverb", h_dyn="Dinâmica", pre="Pre-delay", decay="Decay", total="Total", range_from="De", range_to="Até",
    rvTight="Curto", rvSmall="Sala pequena", rvMedium="Sala média", rvLarge="Sala grande", dynComp="Release do compressor", dynSide="Ducking por sidechain", dynGate="Hold do gate",
    copiedMs="Copiado: {v}", click_copy="Clique em um valor para copiar.", space_tap="A barra de espaço também marca o andamento.",
)
L["tuning"] = dict(
    root_l="Tom", mode_l="Modo", minor="menor", major="maior", a4="Referência Lá4 (Hz)", vol="Volume do tom", note="Nota", freq="Frequência", role="Função",
    root="Tônica", fifth="Quinta", third="Terça", h_chart="Notas graves deste tom", h_conv="De Hz para nota", hz="Frequência (Hz)", inTune="afinada", cents="cents",
    warn="Os tons de referência são senoides puras na região do sub: comece com o volume baixo, principalmente em fones de ouvido.",
)
L["streaming"] = dict(
    i="Loudness integrado (LUFS)", tp="True peak (dBTP)", th_platform="Plataforma", th_ref="Referência", th_gain="Ganho", th_out="Toca em", th_peak="Pico depois", th_note="Nota",
    sDown="No Spotify esta master toca {g} dB mais baixo do que você fez.", sUp="No Spotify esta master pode ser aumentada em cerca de {g} dB.", sOn="No Spotify esta master toca no nível em que você fez.",
    tpOver="True peak acima de −0,1 dBTP: a codificação com perdas vai clipar. Abaixe o teto do limiter.",
    tpEdge="True peak no limite: de −0,3 a −0,2 dBTP com um bom limiter true peak é o teto seguro.",
    tpLow="True peak bem abaixo de −1 dBTP: sobrou nível sem usar.", tpOk="O true peak está em uma faixa segura.", measure="Ou meça um arquivo",
)
L["camelot"] = dict(
    pick="Tom", minor="menor", major="maior", th_code="Código", th_key="Tom", th_move="Movimento", k_same="Mesmo tom", k_adj="Um passo: a mixagem mais segura",
    k_rel="Relativo maior ou menor: mudança de clima", k_boost="Dois passos acima: aumento de energia", k_semi="Um semitom acima: subida dramática",
)
L["royalties"] = dict(
    th_platform="Plataforma", th_rate="Por 1.000 streams ($)", th_streams="Streams", th_earn="Estimativa", share="Parte da distribuidora ou gravadora (%)",
    single="Estes são os streams de uma única faixa nos últimos 12 meses (aplica o mínimo de 1.000 streams do Spotify)",
    total="Total de streams", gross="Royalties brutos", yours="Sua parte", avg="Média por 1.000", perStream="Por stream", target="Meta ($)", needSpotify="Só no Spotify",
    needMix="Com a sua divisão entre plataformas", streamsUnit="streams", threshold="Com menos de 1.000 streams em 12 meses, uma faixa não rende royalties de gravação no Spotify.",
    reset="Divisão típica de 100.000 streams", clearBtn="Limpar", summary="{s} streams rendem cerca de {g} em royalties de gravação: {y} para você depois de uma parte de {p}%.",
    summaryAll="{s} streams rendem cerca de {g} em royalties de gravação.", h_target="Quantos streams para uma meta", h_table="Streams e valores por plataforma",
)
L["filesize"] = dict(
    dec=",", fmt="Formato", pcm="WAV / AIFF (sem compressão)", flac="FLAC (sem perdas)", mp3="MP3", aac="AAC / M4A", sr="Taxa de amostragem", bits="Profundidade de bits", f32="32 bits float",
    ch="Canais", mono="Mono", stereo="Estéreo", s51="5.1", s71="7.1", br="Bitrate", dur="Duração", min="min", sec="s", size="Tamanho do arquivo", bitrate="Bitrate", perMin="Por minuto",
    win="O Windows mostra como {v}", flacRange="Um FLAC costuma ficar entre {a} e {b}, dependendo do material.",
    over4="Passa do limite de 4 GB de um arquivo WAV padrão: use RF64 ou BWF64, ou divida o arquivo.", h_cmp="A mesma duração em outros formatos", th_fmt="Formato", th_size="Tamanho",
    th_br="Bitrate", h_fit="Quanto cabe", space="Espaço (GB)", fits="{m} de áudio neste formato.", cd="CD de áudio: de 74 a 80 minutos em 16 bits / 44,1 kHz, cerca de 700 MB.", bit="bits",
)
L["tone"] = dict(
    wave="Forma de onda", sine="Senoidal", triangle="Triangular", square="Quadrada", sawtooth="Dente de serra", pink="Ruído rosa", white="Ruído branco", freq="Frequência (Hz)", level="Nível",
    chan="Canal", ch_l="Esquerdo", ch_both="Ambos", ch_r="Direito", presets="Frequências comuns", stop="Parar", oct_down="Uma oitava abaixo", oct_up="Uma oitava acima",
    r_note="Nota mais próxima", r_period="Período", r_wave="Comprimento de onda no ar", inTune="afinada", cents="cents", h_sweep="Sweep de frequência", sw_from="De (Hz)", sw_to="Até (Hz)",
    sw_dur="Duração (s)", sw_start="Iniciar sweep", sw_stop="Parar sweep", sw_now="Sweep: agora em {f}",
    warn="Comece com o volume baixo, principalmente em fones de ouvido. Tons puros e ruído cansam em nível alto, e frequências muito graves ou muito agudas podem danificar as caixas.",
    sw_idle="O sweep percorre as frequências de forma logarítmica, então cada oitava leva o mesmo tempo.",
    noise_note="Ruído não tem altura definida: a frequência e o sweep valem para as quatro formas de onda.", space="A barra de espaço toca e para.", notes=NOTES,
)
L["speakers"] = dict(
    dec=",", vol="Volume do teste", warn="Comece baixo e suba o volume devagar. Pare na hora se uma caixa vibrar ou distorcer.",
    h_lr="1. Esquerda e direita",
    lr_text="Cada botão toca três rajadas curtas de ruído rosa. Esquerda deve sair só da caixa ou do fone esquerdo, direita só do direito, e ambos de um ponto exatamente no meio.",
    left="Esquerda", both="Ambos", right="Direita", h_pol="2. Polaridade",
    pol_text="Em fase, o ruído fica em um ponto firme no centro, com os graves inteiros. Fora de fase ele fica aberto e oco, e em caixas os graves afinam. Se acontecer o contrário, uma das caixas está ligada com a polaridade invertida.",
    in_phase="Em fase", out_phase="Fora de fase", h_bass="3. Até onde os graves descem",
    bass_text="Comece em 100 Hz e vá descendo. O último tom que você ouve com clareza sem aumentar o volume é mais ou menos onde o seu sistema para. Um chacoalhar ou um ruído de batida indica que a caixa passou do limite.",
    h_treble="4. Até onde os agudos chegam",
    treble_text="Suba a partir de 8 kHz. O ponto em que o tom some depende das caixas e dos seus ouvidos: o limite superior da audição cai com a idade e, na maioria dos adultos, fica entre uns 12 e 17 kHz.",
    h_sweep="5. Sweep completo",
    sweep_text="Vinte segundos de 20 Hz a 20 kHz em nível constante. Preste atenção em notas que saltam, em buracos e em zumbidos e vibrações na sala.",
    sweep_start="Tocar o sweep", sweep_name="Sweep", stop="Parar", now="{what}: agora em {f}", playing="Tocando: {what}", idle="Nada está tocando.",
)
L["metronome"] = dict(
    bpm="Andamento (BPM)", start="Iniciar", stop="Parar", tap="Tap tempo", tapMore="Continue marcando", taps="{n} toques", beats="Tempos por compasso", sub="Subdivisão", sub1="Semínimas", sub2="Colcheias",
    sub3="Tercinas", sub4="Semicolcheias", accent="Acento no primeiro tempo", vol="Volume do clique", r_beat="Um tempo", r_bar="Um compasso", r_mark="Indicação de andamento",
    keys="A barra de espaço inicia e para. A tecla T marca o andamento.", slower="Mais lento", faster="Mais rápido",
)
L["db"] = dict(
    h_ratio="Decibéis e razões", db="Decibéis (dB)", amp="Razão de amplitude (×)", pow="Razão de potência (×)", ratio_out="amplitude em {a}%, potência em {p}%.",
    h_sum="Soma de níveis", sum_text="Digite o nível de cada fonte em dB.", src="Fonte {n}", add="Adicionar uma fonte", remove="Remover a última", sum_inc="Sinais diferentes",
    sum_inc_note="Não correlacionados: dois instrumentos, duas fontes de ruído.", sum_coh="Sinais idênticos em fase",
    sum_coh_note="O mesmo sinal duas vezes: uma faixa duplicada, as duas caixas tocando material mono.", h_volt="dBu, dBV e volts", dbu="dBu", dbv="dBV", volt="Volts RMS",
    pro="+4 dBu, nível de linha profissional", cons="−10 dBV, nível de linha doméstico", h_dist="Nível e distância", l1="Nível na primeira distância (dB SPL)", d1="Primeira distância (m)",
    d2="Segunda distância (m)", dist_out="{l} dB SPL a {d} m: {c} dB.",
    dist_note="Campo livre e fonte pontual: −6 dB cada vez que a distância dobra. Uma sala perde menos, por causa das reflexões.",
)
L["notes"] = dict(
    a4="Referência Lá4 (Hz)", acc="Acidentes", sharp="Sustenidos", flat="Bemóis", vol="Volume do tom", h_hz="De Hz para nota", hz="Frequência (Hz)", h_note="De nota para Hz", note="Nota",
    octave="Oitava", midi="Nota MIDI", inTune="afinada", cents="cents", r_note="Nota mais próxima", r_freq="Frequência", r_wave="Comprimento de onda no ar", exact="{n} é exatamente {f} Hz.",
    h_chart="Todas as notas de Dó0 a Si8",
    chart_note="Clique em uma frequência para ouvir e enviar ao conversor. As oitavas seguem a notação científica, a dos DAWs: o Dó central é Dó4, ou seja, C4.",
    th_note="Nota", sharps=NOTES, flats=FLATS,
)
