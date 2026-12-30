# -*- coding: utf-8 -*-
"""The offers inside the free tools and at the end of the articles: one service at a time, the one that answers what the reader is doing right there.
PITCH: for each service, the question and the answer (articles in it, en, de; tools in seven languages).
CASES: what the meter, the stereo analyser and the A/B player say about the track that has just been measured, and which service follows from it.
The conditions are in assets/js/tools/*.js. Nothing here promises a result: it says what the numbers mean and what I would do."""
import re

CTA = {"it": "Invia un brano", "en": "Send a track", "de": "Track senden", "es": "Envía un tema", "pt": "Envie uma faixa", "zh": "发送歌曲", "ja": "曲を送る"}
CTA_THIS = {"it": "Mandami questo brano", "en": "Send me this track", "de": "Diesen Track schicken", "es": "Envíame este tema", "pt": "Enviar esta faixa", "zh": "把这首歌发给我", "ja": "この曲を送る"}
CTA_PROD = {"it": "Raccontami il brano", "en": "Tell me about the track", "de": "Erzähl mir vom Track"}
# the words of the link to the page of the service: they say what is behind it, to people and to search engines
MORE_SVC = {
    "it": dict(mix="Mix e mastering online: come funziona", master="Mastering online: come funziona", stem="Stem mastering: come funziona", feedback="Feedback sul mix: come funziona"),
    "en": dict(mix="How online mixing and mastering works", master="How online mastering works", stem="How stem mastering works", feedback="How mix feedback works"),
    "de": dict(mix="Mixing und Mastering online: so läuft es ab", master="Online-Mastering: so läuft es ab", stem="Stem-Mastering: so läuft es ab", feedback="Mix-Feedback: so läuft es ab"),
    "es": dict(mix="Mezcla y mastering online: cómo funciona", master="Mastering online: cómo funciona", stem="Stem mastering: cómo funciona", feedback="Feedback de mezcla: cómo funciona"),
}
MORE = {"it": "Come funziona", "en": "How it works", "de": "So läuft es ab", "es": "Cómo funciona", "pt": "Como funciona", "zh": "了解流程", "ja": "進め方を見る"}

# price and time in the languages that exist only for the tools (the others take them from the price list)
SUMS = {
    "pt": dict(master=("A partir de $60", "48 horas"), mix=("A partir de $125", "3 a 5 dias"), stem=("$100", "48 a 72 horas"), feedback=("A partir de $45", "48 horas")),
    "zh": dict(master=("$60 起", "48 小时"), mix=("$125 起", "3 至 5 天"), stem=("$100", "48 至 72 小时"), feedback=("$45 起", "48 小时")),
    "ja": dict(master=("$60 から", "48 時間"), mix=("$125 から", "3〜5 日"), stem=("$100", "48〜72 時間"), feedback=("$45 から", "48 時間")),
}

PITCH = {
    "it": dict(
        master=("Hai un mix pronto?", "Te lo masterizzo nella catena analogica: forte quanto serve, ancora vivo, a posto su streaming e club."),
        mix=("Hai le tracce di un brano?", "Lo porto io dalle tracce al master finito: voce davanti, bassi a fuoco, profondità e volume."),
        stem=("Il mix c’è quasi?", "Con gli stem sistemo voce e bassi senza rifare tutto, poi chiudo il master."),
        feedback=("Stai mixando da solo?", "Ascolto il brano e ti mando un report scritto: cosa funziona, cosa correggere e in che ordine.")),
    "en": dict(
        master=("Is your mix ready?", "I master it through the analog chain: as loud as it needs to be, still alive, right on streaming and in clubs."),
        mix=("Got the stems of a track?", "I take it from the stems to the finished master: vocal up front, focused low end, depth and level."),
        stem=("Is the mix almost there?", "With the stems I fix the vocal and the low end without starting over, then I finish the master."),
        feedback=("Mixing it yourself?", "I listen to the track and send you a written report: what works, what to fix and in which order.")),
    "de": dict(
        master=("Ist dein Mix fertig?", "Ich mastere ihn in der analogen Kette: so laut wie nötig, noch lebendig, stimmig im Streaming und im Club."),
        mix=("Hast du die Spuren eines Tracks?", "Ich bringe ihn von den Spuren zum fertigen Master: Stimme vorne, fokussierter Bass, Tiefe und Lautheit."),
        stem=("Ist der Mix fast da?", "Mit den Stems korrigiere ich Stimme und Bass, ohne von vorn anzufangen, dann mache ich das Master fertig."),
        feedback=("Mischst du selbst?", "Ich höre den Track und schicke dir einen schriftlichen Report: was funktioniert, was du korrigierst und in welcher Reihenfolge.")),
    "es": dict(
        master=("¿Tienes la mezcla lista?", "La masterizo en la cadena analógica: con el volumen que necesita, todavía viva, bien en streaming y en club."),
        mix=("¿Tienes las pistas de un tema?", "Lo llevo de las pistas al master terminado: voz al frente, graves definidos, profundidad y volumen."),
        stem=("¿La mezcla casi está?", "Con los stems corrijo la voz y los graves sin rehacerlo todo, y después cierro el master."),
        feedback=("¿Mezclas tú?", "Escucho el tema y te envío un informe escrito: qué funciona, qué corregir y en qué orden.")),
    "pt": dict(
        master=("Sua mix está pronta?", "Eu masterizo na cadeia analógica: no volume certo, ainda viva, boa no streaming e na pista."),
        mix=("Tem os stems de uma música?", "Eu levo dos stems ao master final: voz na frente, graves definidos, profundidade e volume."),
        stem=("A mix está quase lá?", "Com os stems eu corrijo a voz e os graves sem refazer tudo, e depois fecho o master."),
        feedback=("Você mesmo mixa?", "Eu ouço a faixa e envio um relatório escrito: o que funciona, o que corrigir e em que ordem.")),
    "zh": dict(
        master=("混音已经做好了？", "我用模拟处理链做母带：响度恰到好处，仍有生命力，流媒体和俱乐部都合适。"),
        mix=("手上有分轨？", "我把它从分轨做到最终母带：人声靠前，低频清晰，有纵深，也有响度。"),
        stem=("混音差不多了？", "用分组轨道我可以修正人声和低频，不用推倒重来，然后完成母带。"),
        feedback=("你自己混音？", "我听完后给你一份书面报告：哪些可行，哪些要改，先改什么。")),
    "ja": dict(
        master=("ミックスはできていますか？", "アナログチェーンでマスタリングします。必要なだけ大きく、生き生きとしたまま、配信でもクラブでも鳴る音に。"),
        mix=("曲のステムはありますか？", "ステムから完成マスターまで仕上げます。前に出るボーカル、締まった低域、奥行きと音量。"),
        stem=("ミックスはあと少し？", "ステムがあれば、最初からやり直さずにボーカルと低域を直し、そのままマスターを仕上げます。"),
        feedback=("自分でミックスしていますか？", "曲を聴いて、良い点、直す点、その順番を書いたレポートを送ります。")),
}

# which service closes each tool page
TOOL_SERVICE = dict(meter="master", streaming="master", stereo="feedback", ab="feedback", filesize="master", royalties="master", tone="feedback", speakers="feedback")

# after a measurement: (service, title, text). {I} {TP} {PLR} {C} come from the track
CASES = {
    "it": dict(
        raw=("master", "Sembra un mix ancora da masterizzare.", "È a {I} LUFS con i picchi a {TP} dBTP: c’è tutto lo spazio per lavorarlo. Mandamelo così com’è, senza limiter."),
        clip=("master", "Qui i picchi vanno in distorsione.", "True peak a {TP} dBTP. Se hai ancora il mix senza limiter mandami quello: il volume lo porto io, senza tagliare i colpi."),
        flat=("master", "Forte, ma schiacciato.", "Tra picchi e volume medio restano {PLR} dB: le piattaforme lo abbassano e l’attacco non torna. Dal mix senza limiter ci arrivo tenendo i colpi."),
        phase=("feedback", "In mono una parte del suono sparisce.", "La correlazione scende a {C}: sul telefono e nei club in mono il brano perde corpo. Va corretto nel mix, prima del master. Ti dico io dove."),
        ok=("feedback", "I numeri tornano. E il suono?", "Volume e picchi sono a posto. Quello che un misuratore non sente lo ascolto io: equilibrio, voce, bassi, spazio. Ti mando un report scritto."),
        low=("stem", "Le basse sono troppo larghe.", "Sotto i 200 Hz i due canali non vanno insieme: nei club la cassa perde forza. Con gli stem la rimetto al centro senza toccare il resto."),
        fine=("master", "La fase è a posto.", "Il passo che manca è il master: volume, dinamica e timbro per streaming e club."),
        ab=("feedback", "Senti la distanza dalla reference?", "Mandami tutti e due i file: ti dico cosa li separa e da dove partire."),
        n_meter="Dal misuratore LUFS: {name}, {I} LUFS, {TP} dBTP, PLR {PLR}, correlazione {C}.", n_stereo="Dall’analizzatore stereo: {name}, correlazione {C}, in mono {D} LU.", n_ab="Dal confronto A/B: {a} e {b}."),
    "en": dict(
        raw=("master", "This looks like a mix that still needs mastering.", "It sits at {I} LUFS with peaks at {TP} dBTP: there is all the room I need. Send it as it is, without a limiter."),
        clip=("master", "The peaks are distorting here.", "True peak at {TP} dBTP. If you still have the mix without a limiter, send me that one: I bring up the level without shaving the hits."),
        flat=("master", "Loud, but flattened.", "Only {PLR} dB are left between peaks and average level: platforms turn it down and the attack doesn’t come back. From the mix without a limiter I get there and keep the hits."),
        phase=("feedback", "Part of the sound disappears in mono.", "Correlation drops to {C}: on a phone or in a mono club the track loses body. It has to be fixed in the mix, before mastering. I tell you where."),
        ok=("feedback", "The numbers add up. And the sound?", "Level and peaks are fine. What a meter can’t hear, I listen to: balance, vocal, low end, space. I send you a written report."),
        low=("stem", "The low end is too wide.", "Below 200 Hz the two channels don’t move together: in a club the kick loses weight. With the stems I bring it back to the centre without touching the rest."),
        fine=("master", "The phase is fine.", "The step that is left is the master: level, dynamics and tone for streaming and clubs."),
        ab=("feedback", "Can you hear the distance from the reference?", "Send me both files: I tell you what separates them and where to start."),
        n_meter="From the LUFS meter: {name}, {I} LUFS, {TP} dBTP, PLR {PLR}, correlation {C}.", n_stereo="From the stereo analyzer: {name}, correlation {C}, {D} LU in mono.", n_ab="From the A/B tool: {a} and {b}."),
    "de": dict(
        raw=("master", "Das sieht nach einem Mix aus, der noch gemastert werden muss.", "Er liegt bei {I} LUFS mit Spitzen bei {TP} dBTP: genug Raum zum Arbeiten. Schick ihn mir so, wie er ist, ohne Limiter."),
        clip=("master", "Hier verzerren die Spitzen.", "True Peak bei {TP} dBTP. Wenn du den Mix noch ohne Limiter hast, schick mir den: Die Lautheit hole ich, ohne die Schläge zu kappen."),
        flat=("master", "Laut, aber platt.", "Zwischen Spitzen und mittlerem Pegel bleiben {PLR} dB: Die Plattformen drehen ihn leiser und der Attack kommt nicht zurück. Aus dem Mix ohne Limiter komme ich dahin und behalte die Schläge."),
        phase=("feedback", "In Mono verschwindet ein Teil des Klangs.", "Die Korrelation fällt auf {C}: Am Handy und im Mono-Club verliert der Track Körper. Das gehört in den Mix, vor dem Mastering. Ich sage dir, wo."),
        ok=("feedback", "Die Zahlen stimmen. Und der Klang?", "Lautheit und Spitzen sind in Ordnung. Was ein Messgerät nicht hört, höre ich: Balance, Stimme, Bass, Raum. Du bekommst einen schriftlichen Report."),
        low=("stem", "Der Bass ist zu breit.", "Unter 200 Hz laufen die beiden Kanäle nicht zusammen: Im Club verliert die Kick Kraft. Mit den Stems hole ich sie zurück in die Mitte, ohne den Rest anzufassen."),
        fine=("master", "Die Phase stimmt.", "Was noch fehlt, ist das Master: Lautheit, Dynamik und Klangfarbe für Streaming und Club."),
        ab=("feedback", "Hörst du den Abstand zur Referenz?", "Schick mir beide Dateien: Ich sage dir, was sie trennt und wo man anfängt."),
        n_meter="Aus dem LUFS-Meter: {name}, {I} LUFS, {TP} dBTP, PLR {PLR}, Korrelation {C}.", n_stereo="Aus dem Stereo-Analyzer: {name}, Korrelation {C}, in Mono {D} LU.", n_ab="Aus dem A/B-Vergleich: {a} und {b}."),
    "es": dict(
        raw=("master", "Parece una mezcla que aún necesita mastering.", "Está a {I} LUFS con picos a {TP} dBTP: hay todo el espacio para trabajarla. Envíamela tal cual, sin limitador."),
        clip=("master", "Aquí los picos distorsionan.", "True peak a {TP} dBTP. Si aún tienes la mezcla sin limitador, envíame esa: el volumen lo subo yo, sin recortar los golpes."),
        flat=("master", "Fuerte, pero aplastado.", "Entre los picos y el volumen medio quedan {PLR} dB: las plataformas lo bajan y el ataque no vuelve. Desde la mezcla sin limitador llego ahí conservando los golpes."),
        phase=("feedback", "En mono desaparece una parte del sonido.", "La correlación baja a {C}: en el móvil o en un club en mono el tema pierde cuerpo. Hay que corregirlo en la mezcla, antes del mastering. Te digo dónde."),
        ok=("feedback", "Los números cuadran. ¿Y el sonido?", "El volumen y los picos están bien. Lo que un medidor no oye lo escucho yo: equilibrio, voz, graves, espacio. Te envío un informe escrito."),
        low=("stem", "Los graves son demasiado anchos.", "Por debajo de 200 Hz los dos canales no van juntos: en el club el bombo pierde fuerza. Con los stems lo devuelvo al centro sin tocar lo demás."),
        fine=("master", "La fase está bien.", "El paso que falta es el master: volumen, dinámica y timbre para streaming y club."),
        ab=("feedback", "¿Oyes la distancia con la referencia?", "Envíame los dos archivos: te digo qué los separa y por dónde empezar."),
        n_meter="Del medidor LUFS: {name}, {I} LUFS, {TP} dBTP, PLR {PLR}, correlación {C}.", n_stereo="Del analizador estéreo: {name}, correlación {C}, {D} LU en mono.", n_ab="De la comparación A/B: {a} y {b}."),
    "pt": dict(
        raw=("master", "Parece uma mix que ainda precisa de masterização.", "Está em {I} LUFS com picos em {TP} dBTP: há espaço de sobra para trabalhar. Envie como está, sem limiter."),
        clip=("master", "Aqui os picos estão distorcendo.", "True peak em {TP} dBTP. Se você ainda tem a mix sem limiter, envie essa: eu chego ao volume sem cortar os ataques."),
        flat=("master", "Alto, mas achatado.", "Entre os picos e o volume médio sobram {PLR} dB: as plataformas abaixam e o ataque não volta. A partir da mix sem limiter eu chego lá mantendo os ataques."),
        phase=("feedback", "Em mono, parte do som desaparece.", "A correlação cai para {C}: no celular ou em um clube em mono a faixa perde corpo. Isso se corrige na mix, antes da masterização. Eu digo onde."),
        ok=("feedback", "Os números batem. E o som?", "Volume e picos estão certos. O que um medidor não ouve, eu ouço: equilíbrio, voz, graves, espaço. Envio um relatório escrito."),
        low=("stem", "Os graves estão largos demais.", "Abaixo de 200 Hz os dois canais não andam juntos: no clube o bumbo perde força. Com os stems eu trago de volta ao centro sem mexer no resto."),
        fine=("master", "A fase está certa.", "O passo que falta é o master: volume, dinâmica e timbre para streaming e clube."),
        ab=("feedback", "Dá para ouvir a distância da referência?", "Envie os dois arquivos: eu digo o que os separa e por onde começar."),
        n_meter="Do medidor LUFS: {name}, {I} LUFS, {TP} dBTP, PLR {PLR}, correlação {C}.", n_stereo="Do analisador estéreo: {name}, correlação {C}, {D} LU em mono.", n_ab="Da comparação A/B: {a} e {b}."),
    "zh": dict(
        raw=("master", "这看起来是还没做母带的混音。", "响度 {I} LUFS，峰值 {TP} dBTP，留有充足的处理空间。请原样发给我，不要加限制器。"),
        clip=("master", "这里的峰值已经失真。", "真峰值 {TP} dBTP。如果你还有没加限制器的混音，请发那一版：响度由我来做，不削掉冲击力。"),
        flat=("master", "够响，但被压扁了。", "峰值与平均响度之间只剩 {PLR} dB：平台会把它调低，冲击力却回不来。从没加限制器的混音开始，我能做到同样的响度并保住冲击力。"),
        phase=("feedback", "单声道下，一部分声音会消失。", "相关度降到 {C}：在手机上或单声道的俱乐部里，歌曲会变单薄。要在混音里解决，母带之前。我告诉你问题在哪里。"),
        ok=("feedback", "数字没问题。那声音呢？", "响度和峰值都合适。仪表听不到的，我来听：平衡、人声、低频、空间。我会给你一份书面报告。"),
        low=("stem", "低频太宽了。", "200 Hz 以下左右声道不同步：在俱乐部里底鼓会没有力量。有分组轨道，我就能把它拉回中间，不动其他部分。"),
        fine=("master", "相位没有问题。", "还差母带这一步：为流媒体和俱乐部做好响度、动态和音色。"),
        ab=("feedback", "听得出和参考曲的差距吗？", "把两个文件都发给我：我告诉你差在哪里，从哪里开始改。"),
        n_meter="LUFS 测量结果：{name}，{I} LUFS，{TP} dBTP，PLR {PLR}，相关度 {C}。", n_stereo="立体声分析结果：{name}，相关度 {C}，单声道 {D} LU。", n_ab="A/B 对比：{a} 和 {b}。"),
    "ja": dict(
        raw=("master", "まだマスタリング前のミックスのようです。", "{I} LUFS、ピークは {TP} dBTP。作業の余裕は十分です。リミッターなしで、そのまま送ってください。"),
        clip=("master", "ピークが歪んでいます。", "トゥルーピークは {TP} dBTP。リミッターなしのミックスが残っていれば、そちらを送ってください。アタックを削らずに音量を上げます。"),
        flat=("master", "大きいけれど、潰れています。", "ピークと平均の差は {PLR} dB だけです。配信側で音量は下げられ、アタックは戻りません。リミッターなしのミックスからなら、アタックを残したまま仕上げられます。"),
        phase=("feedback", "モノラルでは音の一部が消えます。", "相関が {C} まで下がります。スマホやモノラルのクラブでは音がやせます。マスタリングの前に、ミックスで直す必要があります。どこを直すかお伝えします。"),
        ok=("feedback", "数字は合っています。音はどうでしょう？", "音量とピークは問題ありません。メーターには聞こえないところを私が聴きます。バランス、ボーカル、低域、空間。レポートにして送ります。"),
        low=("stem", "低域が広がりすぎています。", "200 Hz より下で左右がそろっていません。クラブではキックの力が抜けます。ステムがあれば、ほかを触らずに中央へ戻せます。"),
        fine=("master", "位相は問題ありません。", "残るのはマスターです。配信とクラブに向けて、音量、ダイナミクス、音色を整えます。"),
        ab=("feedback", "リファレンスとの差が聞こえますか？", "両方のファイルを送ってください。何が違うのか、どこから手をつけるかをお伝えします。"),
        n_meter="LUFS メーターの結果：{name}、{I} LUFS、{TP} dBTP、PLR {PLR}、相関 {C}。", n_stereo="ステレオアナライザーの結果：{name}、相関 {C}、モノラルで {D} LU。", n_ab="A/B 比較：{a} と {b}。"),
}

# ---------------------------------------------------------------- the articles
# Every article already has its own call, written for that subject. It becomes an offer with a photograph and a price: here is how the service is recognised.
FIX = {"differenza-mix-mastering": "mix", "ruota-camelot-mix-armonico": "master", "psp-classicqlite-eq-gratis": "mix", "psp-stereoenhancer2": "mix", "fase-compatibilita-mono": "mix", "logic-pro-tools-ableton-mix-2026": "mix",
       "automazione-nel-mix": "mix", "autotune-advanced": "mix", "compressione-verso-l-alto": "mix", "perche-una-canzone-suona-diversa-in-macchina": "mix", "audio-spaziale-dolby-atmos-musica": "mix",
       "imac-m6-vs-mac-mini-studio": "mix", "logic-pro-13-novita": "mix", "musica-ai-streaming-tidal-youtube": "mix", "quance-vs-soothe3": "mix", "meldaproduction-18": "feedback", "izotope-photon-separazione-stem": "master",
       "traccia-dj-friendly": "mix"}
PAGE = (("prod", r"produzione-musicale|musikproduktion|music-production"), ("stem", r"stem-mastering"), ("feedback", r"feedback"), ("mix", r"mix-e-mastering-online|mixing-engineer"), ("master", r"mastering-online|mastering-engineer"))
WORDS = (("feedback", r"\$45|feedback|report|second[oa] ascolto|ti dico dove|ti dico cosa"), ("stem", r"stem mastering|\$100"), ("mix", r"\$125|mix e master|mixo e masterizzo|mandami le tracce"), ("master", r"\$60|master"))
MIXING = re.compile(r"attack-release|allargare-stereo|rawl|transient")


def call_service(group, href, text):
    """Which service a call speaks about: the page it links to, or its own words (in the Italian version, which exists for every article)."""
    if group in FIX:
        return FIX[group]
    for k, pat in PAGE:
        if re.search(pat, href):
            return k
    for k, pat in WORDS:
        if re.search(pat, text.lower()):
            return k
    return "feedback" if MIXING.search(group) else "mix"
