=== hub ===
## Por que estas ferramentas existem

Eu faço medições todos os dias: o loudness antes e depois da masterização, a correlação de uma mix bem aberta, o tempo de um delay, a afinação de um kick. Estas são as versões dessas verificações que eu queria poder entregar aos clientes: grátis, sem cadastro e sem enviar a música inédita de ninguém para lugar nenhum.

## Como funcionam

Todas as ferramentas rodam no seu navegador. Os arquivos de áudio são decodificados e analisados no seu computador com a Web Audio API e nunca são enviados a um servidor. As ferramentas que produzem som, o gerador de tons, o teste de caixas de som e o metrônomo, também o sintetizam direto no navegador.

## O que elas não substituem

Um medidor diz onde uma faixa está, não se ela soa bem. Use os números para conferir o que você ouve e depois confie nos seus ouvidos. Quando os números e os ouvidos discordam e você não sabe por quê, esse é exatamente o tipo de problema que eu resolvo em mixagem e masterização.

=== meter ===
## O que os números significam

- **Integrado** é o loudness da faixa inteira, com um gate para que o silêncio e as intros suaves não puxem o valor para baixo. É o número que as plataformas de streaming usam para definir o seu nível de reprodução.
- **Short-term máx.** é o trecho de 3 segundos mais alto, em geral o drop ou o refrão. **Momentary máx.** são os 400 ms mais altos.
- **True peak** (pico real) é o ponto mais alto da forma de onda reconstruída, medido com oversampling de 4×, como a BS.1770 especifica. **Pico de amostra** é o valor de amostra mais alto. Quando o true peak marca mais, a onda passa do limite entre as amostras.
- **LRA**, a faixa de loudness, é a distância entre as partes mais baixas e as mais altas: do percentil 10 ao 95 do loudness short-term, como na EBU Tech 3342.
- **Largura (S/M)** compara o sinal side com o mid. Quanto menor, mais estreito.
- **Tom** e **andamento** são estimativas, com um nível de confiança para o tom. Trate como ponto de partida.

## Alvos são referências, não metas

Os botões de alvo (Streaming −14, Apple −16, Club −9 ou um valor seu) só definem com o que a leitura é comparada. Uma plataforma de streaming toca em −14 uma master de −9 LUFS; ela não premia a master que chega lá sozinha. A tabela de plataformas mostra o que cada serviço faz com o seu arquivo: o ganho que aplica, o nível em que toca e onde os picos vão parar.

## Verificações e comparação

As verificações apontam clipping, offset de DC, problemas de fase e de mono, uma relação pico/loudness fora do comum e um true peak acima do teto. Eu masterizo com um teto de true peak de −0,3 a −0,2 dBTP e um limiter true peak; o porquê está em [How loud should your master be](/how-loud-should-your-master-be) (em inglês).

Solte uma referência comercial no painel de comparação para ver as duas faixas lado a lado. Igualar o loudness short-term do seu drop ao da referência diz mais do que igualar o integrado.

## Precisão e privacidade

O medidor decodifica o seu arquivo no navegador, reamostra para 48 kHz e aplica a ponderação K, o gate e o oversampling de true peak da ITU-R BS.1770-4. Uma senoide estéreo de 997 Hz em −20 dBFS marca −20,0 LUFS, como deve ser. Seu áudio nunca sai do seu computador.

=== stereo ===
## O que ele mede

- **Correlação média e mínima:** o quanto os canais esquerdo e direito se parecem, de +1 (mono), passando por 0 (sem relação), até −1 (polaridade oposta).
- **Tempo abaixo de zero:** a parte da faixa com correlação negativa. Esses momentos perdem nível, ou somem, em mono.
- **Balanço:** se um canal está mais alto que o outro.
- **Largura (S/M):** a energia do side em relação à do mid.
- **Soma em mono:** quanto a faixa fica mais baixa quando somada em mono, em LU. Um material totalmente descorrelacionado perde 3 LU; uma perda maior indica conteúdo fora de fase.
- **Por banda:** correlação, largura e parcela da energia em seis bandas, do sub ao ar.
- **Correlação ao longo do tempo** e um **vetorscópio** dos oito segundos mais altos, para achar exatamente onde a imagem desmonta.

## Como ler

Uma mix saudável fica quase sempre entre +0,3 e +0,9. Quedas curtas em direção a zero nas caudas de reverb são normais. Abaixo de 200 Hz, a correlação deveria ficar acima de +0,7: os sistemas de club somam o sub em mono, e graves abertos perdem força justamente nos sistemas onde mais importam. O analisador avisa quando há correlação negativa em mais de 5% da faixa e quando a perda em mono passa de 3,5 LU.

## Ouça o que desaparece

Troque entre **Estéreo**, **Mono** e **Side** enquanto a faixa toca. O sinal side é exatamente o que se cancela quando a faixa é somada em mono: se você ouve ali o kick, o baixo ou a voz principal, alguma coisa está fora de fase.

A análise e a reprodução acontecem no seu navegador. Nada é enviado.

=== ab ===
## Por que igualar o loudness importa

Uma faixa que toca 1 dB mais alto parece mais cheia, mais brilhante e mais empolgante, mesmo quando não é melhor. Comparar a sua mix com uma referência masterizada sem igualar o loudness é o jeito mais comum de tomar decisões erradas. Este player mede o loudness integrado das duas faixas e aplica o ganho que as iguala antes de você ouvir.

## Como usar

1. Carregue a sua faixa como A e uma referência como B. WAV, AIFF, FLAC e MP3 funcionam.
2. Deixe **Igualar loudness** ligado. O ganho aplicado a cada faixa aparece embaixo do nome.
3. Aperte play e troque com os botões ou com o teclado: espaço toca e pausa, A e B escolhem, X troca. As duas faixas mantêm a mesma posição, então você compara o mesmo momento.
4. Ligue o **Modo às cegas** para esconder qual é qual. Ouça, decida e só então aperte **Revelar**.

## No que prestar atenção

Comece pelos graves: no mesmo nível, o seu kick está tão claro e o seu baixo tão firme quanto os da referência? Depois a voz: ela fica na frente do mesmo jeito? Depois os agudos: a referência é mais macia, ou mais aberta? Uma diferença que você continua ouvindo no mesmo loudness é uma diferença real.

Escolha referências recentes do seu gênero. Tudo roda localmente; os arquivos nunca são enviados.

=== delay ===
## A tabela de delay

Cada linha é uma figura no seu andamento, em milissegundos, em três versões: simples, pontuada (uma vez e meia mais longa) e tercina (dois terços). A última coluna dá o mesmo valor como frequência em hertz, para LFOs, tremolo e auto-pan. Clique em qualquer valor para copiar.

Delays de semínima assentam com o groove. Colcheias pontuadas criam aquele padrão rolante de tantos discos de pop e de dance. Tercinas balançam contra uma bateria reta. Em uma voz, uma colcheia ou uma semínima, filtrada para que só os médios se repitam, não atrapalha a frase seguinte.

## Reverb e dinâmica

A tabela de reverb dá um pre-delay e um decay para quatro tamanhos de sala, para que a cauda termine no tempo em vez de borrar a batida seguinte. Um pre-delay mais longo mantém a fonte perto e ao mesmo tempo dá espaço a ela.

A tabela de dinâmica sugere faixas de release para compressores, ducking por sidechain e gates, amarradas ao andamento. Um release que se recupera logo antes do tempo seguinte faz o compressor respirar com o groove, e não contra ele.

## Tap tempo

Se você não sabe o BPM, toque no botão grande, ou na barra de espaço, junto com a faixa. Alguns toques já dão uma leitura estável. Use metade e dobro para passar entre sensações de half-time e double-time.

Estes valores são pontos de partida: um arranjo cheio costuma pedir caudas mais curtas do que a aritmética sugere.

=== tuning ===
## A tabela

Escolha a tônica e o modo da sua faixa. A tabela lista as notas graves desse tom, do sub profundo aos médios-graves, com a frequência e a função de cada uma: tônica, terça ou quinta. São as alturas em que o corpo de um kick ou um 808 pode ficar sem brigar com a harmonia. Toque qualquer uma para ouvir contra a sua faixa, começando com o volume baixo: são senoides puras.

## De Hz para nota

Digite uma frequência, por exemplo a fundamental do seu kick lida em um analisador de espectro, e o conversor mostra a nota mais próxima e quantos cents ela está acima ou abaixo. Reafine o sample nessa quantidade no seu sampler.

## Afinação de referência e notação

O padrão é Lá = 440 Hz. Se um projeto foi afinado em 432 ou 442 Hz, mude o valor e todas as frequências acompanham.

A tabela usa a notação científica, em que o Dó central é C4. Ableton, Logic, Pro Tools e Cubase costumam chamar essa nota de C3, e o FL Studio chama de C5. Se o seu DAW mostra outro número de oitava, confie na frequência.

=== streaming ===
## Como o cálculo funciona

Informe o loudness integrado e o true peak da sua master, ou solte o arquivo e deixe a página medir. Para cada plataforma, a tabela mostra o nível de referência, o ganho aplicado, o nível em que a sua faixa toca e onde o true peak vai parar depois desse ganho.

- **Mais alta que a referência:** a plataforma abaixa a faixa. Nada mais muda.
- **Mais baixa que a referência:** o Spotify e o Apple Music aumentam só até onde os picos permitem; o YouTube, o Tidal, o Amazon Music e o Deezer não aumentam.
- **Spotify Loud**, em −11 LUFS, aumenta as faixas mais baixas contra um limiter que atua em −1 dB.
- **Beatport e a reprodução em club** não aplicam normalização: o que você entrega é o que toca.

## De onde vêm os valores

O Spotify documenta a sua normalização em detalhes: −14 LUFS em Normal, o padrão, −11 em Loud e −19 em Quiet, mantendo 1 dB de folga de true peak quando aumenta uma faixa. O Sound Check do Apple Music trabalha em −16. Os números do YouTube, do Tidal e do Amazon Music (em torno de −14) e do Deezer (em torno de −15) vêm de documentação mais curta e de medições. São referências confiáveis, e podem mudar com o tempo.

## O que fazer com isso

Uma master que é abaixada em 5 dB não é punida: ela toca no mesmo nível de todo o resto, com a densidade que tiver. A pergunta útil não é como chegar a −14, e sim como a sua faixa soa ao lado das outras quando todas tocam em −14. Para ouvir isso, compare com uma referência no mesmo loudness no [player A/B de referência](/pt/ferramentas/player-ab-referencia).

=== camelot ===
## Como a roda funciona

O sistema Camelot dá a cada tom um código de 1 a 12, com A para os menores e B para os maiores. Códigos vizinhos compartilham quase todas as notas, então a mixagem entre eles soa natural. Clique em um tom na roda e os compatíveis acendem, com o tipo de movimento:

- **Mesmo código:** o mesmo tom, a mixagem mais suave.
- **Um passo para cada lado**, por exemplo de 8A para 7A ou 9A: a mudança mais segura.
- **Mesmo número, outra letra**, de 8A para 8B: o relativo maior ou menor, uma mudança de clima.
- **Dois passos acima:** um aumento de energia que funciona por alguns compassos.
- **Um semitom acima:** uma subida dramática, melhor em um breakdown.

## Descobrir o tom de uma faixa

Se você não sabe o tom, o [detector de tom e BPM](/pt/ferramentas/descobrir-tom-bpm) estima a partir do arquivo, com um nível de confiança. A detecção de tom em música eletrônica densa é boa, não perfeita: confirme de ouvido sobre a linha de baixo.

## Para produtores também

A roda não é só para DJs. Compor em um tom vizinho aos tons que os seus DJs favoritos tocam deixa a sua faixa mais fácil de mixar, e a roda ajuda a escolher o tom de um remix ou de um edit. Mais em [The Camelot wheel and harmonic mixing](/camelot-wheel-harmonic-mixing) (em inglês).

=== keybpm ===
## Como a detecção funciona

A página decodifica o seu arquivo no navegador e o analisa duas vezes. Para o **tom**, ela monta um perfil de croma, ou seja, quanta energia cai em cada uma das doze notas ao longo da faixa inteira, e compara com os perfis dos 24 tons maiores e menores. O mais parecido vence, e a distância para o segundo colocado vira o nível de confiança. Para o **andamento**, ela acompanha os ataques da faixa, os momentos em que a energia salta, e encontra o período em que eles se repetem com mais regularidade.

## Até onde confiar

- **Confiança alta:** na maior parte do pop, house, techno e hip-hop o tom sai certo de primeira. Confira mesmo assim sobre a linha de baixo.
- **Média ou baixa:** a faixa muda de tom, usa uma escala modal ou é feita mais de bateria e ruído do que de notas. Toque a tônica em um teclado sobre o drop e confie nos seus ouvidos.
- **Andamento:** um beat de trap em half-time pode ser lido como 70 ou 140 BPM, e as duas leituras estão certas. É por isso que os valores de metade e dobro aparecem.

## O que fazer com o resultado

O código Camelot diz quais faixas mixam harmonicamente com esta: os tons compatíveis aparecem embaixo do resultado e abrem na [roda de Camelot](/pt/ferramentas/roda-camelot). O andamento abre na [calculadora de delay e reverb](/pt/ferramentas/calculadora-delay-reverb), para que os delays e as caudas de reverb caiam na grade. Se você também precisa de loudness e true peak, o [medidor de LUFS](/pt/ferramentas/medidor-lufs) mede os dois junto com o tom e o andamento.

=== royalties ===
## De onde vêm os valores

Os valores padrão são os pagamentos médios por 1.000 streams a artistas independentes em 2024, segundo o relatório de economia da música da Duetti: cerca de US$ 8,80 no Amazon Music, US$ 6,80 no Tidal, US$ 6,20 no Apple Music, US$ 4,80 no YouTube Music e no Deezer, e US$ 3,00 no Spotify. São médias: o seu valor real depende de onde os seus ouvintes moram, de quantos pagam assinatura e do mês do ano. Todos os valores da tabela podem ser editados, então você pode colar os números dos relatórios da sua própria distribuidora.

## O que a estimativa inclui, e o que não inclui

- **Incluído:** os royalties de gravação, a parte paga pela master, que chega até você pela distribuidora ou pela gravadora.
- **Parte da distribuidora ou gravadora:** uma distribuidora de taxa fixa não fica com nada por stream, uma de comissão costuma ficar com 10 a 20%, e uma gravadora fica com o que o seu contrato disser.
- **Não incluído:** os direitos autorais de compositores e editoras, pagos à parte pelas sociedades de gestão coletiva, e o custo de comprar ou usar samples.
- **O mínimo do Spotify:** desde 2024 uma faixa precisa de pelo menos 1.000 streams em 12 meses para render royalties de gravação no Spotify. Com a caixa marcada, a calculadora aplica essa regra.

## Por que o som continua importando

O número de streams depende de quantas vezes as pessoas voltam a ouvir a faixa e de quantas playlists a mantêm. Uma master que se sustenta ao lado das outras faixas de uma playlist, depois que a normalização deixou tudo no mesmo nível, é a parte dessa equação que você controla no estúdio. Mais sobre como o dinheiro é dividido em [How much does Spotify pay per stream?](/how-much-does-spotify-pay-per-stream) (em inglês).

=== filesize ===
## Como o tamanho é calculado

Um arquivo WAV ou AIFF sem compressão é pura aritmética: taxa de amostragem × profundidade de bits × canais dá os bits por segundo, e a duração faz o resto. Três minutos de áudio estéreo em 24 bits e 48 kHz são 288.000 bytes por segundo, cerca de 51,8 MB. Arquivos MP3 e AAC têm bitrate fixo, então o tamanho depende só desse bitrate e da duração. O FLAC não perde qualidade, mas comprime, e o quanto depende da música: masters densas e altas comprimem menos que gravações acústicas suaves.

## MB ou MiB

A calculadora mostra os tamanhos em megabytes decimais, como o macOS e os fabricantes de armazenamento contam. O Windows divide por 1.024 em vez de 1.000 e mostra um número menor para o mesmo arquivo: os dois valores estão na página.

## Que formato entregar

- **Para um engenheiro de mixagem ou de masterização:** WAV ou AIFF na taxa de amostragem da sessão, em 24 bits ou 32 bits float, nunca MP3. Como exportar as faixas do jeito certo está em [Export tracks for mixing and mastering](/export-tracks-for-mixing-and-mastering) (em inglês).
- **Para uma distribuidora:** em geral WAV em 16 ou 24 bits e 44,1 kHz ou mais, seguindo as especificações dela. A lista completa está em [Master delivery formats](/master-delivery-formats) (em inglês).
- **Mais de 4 GB:** um arquivo WAV padrão não passa de 4 GB. Gravações multipista longas em taxas de amostragem altas precisam de RF64 ou BWF64.

=== tone ===
## Para que serve um gerador de tons em um estúdio

Um tom puro é o sinal de teste mais simples que existe, e é exatamente por isso que ele mostra coisas que a música esconde. Com uma senoide você encontra a frequência em que a sua sala ressoa, o ponto em que uma caixa começa a vibrar ou a nota em que cai uma ressonância de uma gravação. Passe o tom por um plugin de saturação e veja em um analisador quais harmônicos ele acrescenta.

## Formas de onda e ruído

- A **senoidal** contém só a fundamental: o sinal para medir, afinar e conferir um sistema de ouvido.
- A **triangular, a quadrada e a dente de serra** contêm harmônicos, da suave triangular à brilhante dente de serra. São os blocos de construção da síntese subtrativa.
- O **ruído rosa** tem a mesma energia em cada oitava, por isso soa equilibrado: o sinal usual para ajustar o nível dos monitores e comparar caixas.
- O **ruído branco** tem a mesma energia em cada frequência e soa mais brilhante.

## O nível

Nas quatro formas de onda, o nível é o pico em dBFS. Uma senoide em −18 ou −20 dBFS é o tom de referência clássico para alinhar equipamentos e conversores. No ruído é o nível RMS, medido como em uma senoide: ruído rosa em −20 dBFS é o sinal padrão para calibrar o seu nível de monitoração. O ruído tem picos altos, então o nível dele não pode ser levado até 0 dBFS.

## Sweep, período e comprimento de onda

O sweep vai de uma frequência à outra de forma logarítmica, então cada oitava leva o mesmo tempo. Toque baixinho nos seus monitores e repare nas notas que ficam mais altas ou quase somem: é ali que estão os modos e os cancelamentos da sua sala. O comprimento de onda ajuda a entender: 100 Hz têm 3,43 m no ar, e é por isso que salas pequenas reagem tanto nos graves. O que fazer com a sala está em [Home studio acoustic treatment](/home-studio-acoustic-treatment) (em inglês).

=== speakers ===
## Por que conferir a sua monitoração

Toda decisão de mixagem depende do que as suas caixas ou os seus fones mostram. Canais trocados, uma caixa ligada com a polaridade invertida ou graves que param em 60 Hz podem passar anos despercebidos enquanto você ouve música, e ainda assim distorcem cada julgamento. Os cinco testes levam mais ou menos um minuto no total.

## Os cinco testes

1. **Esquerda e direita:** o ruído sai do lado certo? Canais trocados são mais comuns do que parece, principalmente depois de mudar o setup de lugar ou trocar cabos. Com Ambos, o ruído deve ficar exatamente no meio: se ele pende para um lado, um canal está mais alto ou você não está sentado no centro.
2. **Polaridade:** com as duas caixas ligadas do mesmo jeito, o ruído é um ponto firme no meio. Com uma invertida ele fica difuso e difícil de localizar, e os graves somem. Em fones, o sinal fora de fase soa aberto, como se estivesse fora da cabeça.
3. **Graves:** os tons de 200 a 20 Hz mostram até onde o seu sistema desce de verdade. Muitos monitores pequenos param perto de 50 ou 60 Hz: abaixo disso você mixa no escuro e precisa de um analisador ou de um segundo sistema.
4. **Agudos:** os tons de 8 a 20 kHz mostram ao mesmo tempo o limite superior do sistema e o da sua audição. Isto confere o seu equipamento; não é um teste de audição.
5. **Sweep:** uma passagem uniforme por todas as frequências. O que vibra, ressoa ou de repente fica mais alto aqui faz o mesmo com a música.

## O que fazer com o resultado

Primeiro conserte o que dá para consertar: ligue os cabos do jeito certo, deixe as caixas à mesma distância, tire da sala os objetos que vibram. O que sobrar você precisa conhecer e levar em conta ao mixar, por exemplo com faixas de referência. Mais em [Mixing on headphones](/mixing-on-headphones) e em [Why the same song sounds different in the car](/why-a-song-sounds-different-in-the-car) (em inglês).

=== metronome ===
## Por que este metrônomo não sai do tempo

Muitos metrônomos online disparam cada clique a partir de um temporizador do navegador, e esse temporizador oscila sempre que o computador tem outra coisa para fazer. Aqui cada clique é agendado com antecedência no relógio de áudio, o mesmo que comanda a reprodução. O intervalo entre dois cliques é, portanto, exato até a amostra, mesmo com a página ocupada ou em segundo plano.

## Compasso, acento e subdivisão

Ajuste os tempos por compasso, de 1 a 12: 4 para um compasso 4/4, 3 para uma valsa, 6 para um 6/8 se você contar as colcheias. O primeiro tempo ganha uma altura mais aguda quando o acento está ligado. A subdivisão acrescenta cliques mais baixos entre os tempos: colcheias, tercinas ou semicolcheias. Ajuda mais em andamentos lentos, em que o intervalo entre dois tempos é longo demais para sentir com segurança.

## Tap tempo e indicações de andamento

Para descobrir o andamento de uma música, marque o ritmo no botão de tap ou na tecla T. Embaixo do número você vê a indicação de andamento em italiano, de Largo a Presto, passando por Andante e Allegro, como aparece nas partituras.

## Para estudar e para gravar

Estude uma passagem difícil devagar até sair limpa e depois suba o andamento em passos pequenos de 5 BPM. Na gravação, o clique compensa duas vezes: um take em andamento fixo pode ser editado, combinado com outros takes e depois mixado com delays sincronizados ao andamento. Os tempos correspondentes estão na [calculadora de delay e reverb](/pt/ferramentas/calculadora-delay-reverb).

=== db ===
## Decibéis em uma frase

Um decibel não é um valor, e sim uma razão em uma escala logarítmica. Para tensões e amplitudes, dB = 20 × log10 da razão; para potência, dB = 10 × log10. Daí saem os números que vale saber de cor: +6 dB dobra a amplitude, −6 dB a reduz à metade, +20 dB é um fator de 10. Em potência, +3 dB já é o dobro.

## Soma de níveis

Dois sinais de 80 dB cada nunca dão 160 dB. Se são diferentes, sem correlação, como dois instrumentos, as potências se somam: 83 dB juntos. Se são idênticos e estão em fase, por exemplo a mesma faixa duas vezes, as amplitudes se somam: 86 dB juntos. Isso explica por que um mix bus enche tão rápido, e por que a mesma faixa duplicada fica 6 dB mais alta, e não só 3.

## dBu, dBV e volts

Níveis analógicos têm referências fixas: 0 dBu são 0,775 V e 0 dBV é 1 V. Equipamentos profissionais trabalham em +4 dBu (1,23 V) e os domésticos em −10 dBV (0,316 V). A diferença entre os dois é de pouco menos de 12 dB, e é por isso que um aparelho doméstico chega baixo demais a uma entrada profissional. Como manter os níveis limpos dentro do DAW está no [tutorial de gain staging](/gain-staging-in-your-daw) (em inglês).

## Nível e distância

Em campo livre, uma fonte pontual perde 6 dB cada vez que a distância dobra. Em uma sala é menos, porque as reflexões devolvem energia. O número continua sendo uma regra prática útil, por exemplo para estimar o nível de um monitor na posição de escuta.

=== notes ===
## De onde vêm as frequências

No temperamento igual, cada semitom é mais agudo que o anterior pelo mesmo fator: a raiz décima segunda de 2, cerca de 1,0595. Doze semitons fazem uma oitava, exatamente o dobro da frequência. Tudo parte da afinação de referência Lá4, normalmente 440 Hz. Para qualquer nota: frequência = referência × 2 elevado a (distância em semitons ÷ 12).

## De Hz para nota e de nota para Hz

Digite uma frequência, por exemplo uma ressonância que você achou com um equalizador, e veja a nota mais próxima e a quantos cents ela está. Um cent é um centésimo de semitom. No sentido contrário, o segundo painel dá a frequência, o comprimento de onda e o número MIDI de qualquer nota.

## Por que ajuda na mixagem

Saber em que nota uma frequência cai leva a decisões melhores de equalização. Uma ressonância na tônica do tom muitas vezes pertence à música; uma que cai entre duas notas quase sempre atrapalha. No kick e no 808, a nota decide se os graves sustentam a faixa ou brigam com ela: é para isso que serve a ferramenta para [afinar kick e 808](/pt/ferramentas/afinar-kick-808). Onde cada instrumento fica no espectro está no [instrument frequency chart](/instrument-frequency-chart-eq) (em inglês).

## Afinação de referência e notação

440 Hz é o padrão. Algumas orquestras afinam em 442 ou 443 Hz e algumas produções em 432 Hz: mude a referência e a tabela inteira é recalculada. A tabela usa a notação científica: o Dó central é Dó4 (C4) e a nota MIDI 60, embora alguns DAWs o chamem de C3.
