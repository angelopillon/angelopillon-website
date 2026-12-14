# -*- coding: utf-8 -*-
"""Free tools in Japanese: metadata, interface strings and hub. Same keys as the English data in tools.py."""

P = "/ja/tools/"
NOTES = ["C", "C♯", "D", "D♯", "E", "F", "F♯", "G", "G♯", "A", "A♯", "B"]
FLATS = ["C", "D♭", "D", "E♭", "E", "F", "G♭", "G", "A♭", "A", "B♭", "B"]

COMMON = dict(
    decoding="デコード中…", busy="解析中… {p}%", done="測定完了：{name}", error="このファイルは読み込めませんでした。WAV、AIFF、FLAC、MP3 でお試しください。",
    notAudio="オーディオファイルではありません。", copied="コピーしました", play="再生", pause="一時停止", none="なし", no="いいえ", waiting="曲の読み込み待ち",
    drop="WAV、AIFF、FLAC、MP3 をここにドロップするか、ファイルを選択してください。解析はお使いのパソコン上で行われ、何もアップロードされません。",
    choose="ファイルを選択", privacy="ローカルで動作。何もアップロードされません。",
)
PLAT_NOTES = dict(pClub="ノーマライズなし：マスターのまま再生", pLimiter="持ち上げられ、Spotify のリミッターにかかる", pNoUp="基準より小さいが、持ち上げられない",
                  pCapped="ピークが許す範囲までしか持ち上げられない", pDown="下げられる", pOn="基準どおり")
CTA_TEXT = "あなたの曲を、経験を積んだ耳で聴いてほしいですか。ミキシングとマスタリングは、私が毎日している仕事です。"

HUB = dict(
    eyebrow="スタジオの道具を、ブラウザで",
    facts=[("15", "ツール"), ("0 MB", "アップロード"), ("ITU-R BS.1770-4", "ラウドネス規格"), ("無料", "登録不要")],
    h1="無料¦オーディオ¦ツール",
    lead="スタジオで毎日使っている 15 の道具を、ブラウザで動くように作り直しました。音声はお使いのパソコン上で処理され、アップロードされることはありません。",
    title="無料オーディオツール：ミキシングとマスタリングのために | Angelo Pillon",
    description="プロデューサーとエンジニアのための無料ブラウザツール。LUFS メーター、キー・BPM 検出、位相アナライザー、A/B プレーヤー、ディレイ計算、トーンジェネレーター、スピーカーテスト、メトロノーム、dB 計算、音名と周波数の対応表など。",
)
HUB_OTHER = ("日本語", "日本語のツール")

META = {
    "meter": dict(
        mini="−14.0 LUFS", path=P + "lufs-meter", name="LUFS メーター", h1="オンライン LUFS メーター",
        title="無料オンライン LUFS メーター：ラウドネス、トゥルーピーク、LRA | Angelo Pillon",
        description="インテグレーテッド、ショートターム、モーメンタリーの LUFS、オーバーサンプリングしたトゥルーピーク、LRA、キー、BPM をブラウザで測定。Spotify、Apple Music、YouTube でマスターがどう再生されるかも確認できます。",
        lead="ITU-R BS.1770-4 に沿った測定に、キー、テンポ、配信サービスごとのプレビューを加えました。マスターをドロップするだけで、ファイルがパソコンの外に出ることはありません。",
        short="インテグレーテッド、ショートターム、モーメンタリーのラウドネス、トゥルーピーク、レンジ、キー、テンポ。"),
    "keybpm": dict(
        mini="8A  124 BPM", path=P + "key-bpm-finder", name="キー・BPM 検出", h1="曲の¦キーと BPM を¦調べる",
        title="曲のキーと BPM を調べる無料オンラインツール | Angelo Pillon",
        description="オーディオファイルから曲のキー、キャメロットコード、BPM をブラウザで無料で検出。信頼度、平行調、半分と倍のテンポも表示します。",
        lead="曲をドロップすると、キー、キャメロットコード、テンポが分かります。解析はお使いのパソコン上で行われ、何もアップロードされません。",
        short="どんな曲でも、ファイルからキー、キャメロットコード、テンポを検出。"),
    "stereo": dict(
        mini="+0.82 相関", path=P + "stereo-phase-analyzer", name="ステレオ・¦位相¦アナライザー", h1="ステレオ・¦位相¦アナライザー",
        title="ステレオ・位相アナライザー：相関とモノラル互換性 | Angelo Pillon",
        description="ミックスやマスターの位相相関、ステレオ幅、左右バランス、モノラル互換性を、全体と帯域ごとに確認。リアルタイムのベクトルスコープとモノラル切り替え付き。",
        lead="ミックスが実際にどれだけ広いのか、モノラルでどこが崩れるのか、低域はクラブのシステムで安全か。",
        short="相関、Mid と Side のバランス、モノラル互換性を、全体と帯域ごとに。"),
    "ab": dict(
        mini="B −1.6 dB", path=P + "ab-reference-player", name="A/B リファレンス¦プレーヤー", h1="A/B リファレンス¦プレーヤー",
        title="A/B リファレンス比較プレーヤー、ラウドネスを自動で一致 | Angelo Pillon",
        description="自分のミックスをリファレンス曲と同じラウドネスで比較し、瞬時に切り替えられます。ブラインドモード付き。ブラウザで動作します。",
        lead="音が大きいほうがいつも良く聴こえるので、比較が公平になるのは同じラウドネスのときだけです。2 曲を読み込んで、途切れずに切り替えましょう。",
        short="自分の曲とリファレンスを、ラウドネスを揃えて途切れずに切り替え。"),
    "delay": dict(
        mini="124 BPM 484 ms", path=P + "delay-reverb-calculator", name="ディレイ・¦リバーブ¦計算機", h1="ディレイ・¦リバーブタイム¦計算機",
        title="BPM から ms へ：ディレイ・リバーブタイム計算機（タップテンポ付き） | Angelo Pillon",
        description="BPM をミリ秒のディレイタイムに変換。通常、付点、3 連符の音符に対応し、リバーブのプリディレイとディケイ、コンプレッサーのリリース、タップテンポも備えています。",
        lead="テンポを入力するか、タップで合わせてください。値はすべてミリ秒で表示され、クリックひとつでコピーできます。",
        short="テンポをタップして、ディレイタイム、プリディレイ、ディケイをミリ秒で。"),
    "streaming": dict(
        mini="Spotify −4.9 dB", path=P + "streaming-loudness-calculator", name="配信ラウドネスの¦プレビュー", h1="配信¦ラウドネス¦計算機",
        title="配信ラウドネス計算機：Spotify、Apple Music、YouTube | Angelo Pillon",
        description="インテグレーテッド LUFS とトゥルーピークを入力するか、ファイルを測定して、Spotify、Apple Music、YouTube、Tidal、Amazon Music、Deezer がマスターをどれだけ上げ下げするかを確認できます。",
        lead="マスターが実際にどの音量で再生されるかは、ノーマライズで決まります。各サービスがかけるゲインと、ピークがどうなるかを表示します。",
        short="各サービスがマスターをどれだけ下げるか、ピークがどうなるか。"),
    "camelot": dict(
        mini="8A 7A 9A 8B", path=P + "camelot-wheel", name="キャメロット¦ホイール", h1="インタラクティブな¦キャメロット¦ホイール",
        title="キャメロットホイール：ハーモニックミキシング用の対応表 | Angelo Pillon",
        description="キーかキャメロットコードを選ぶと、ハーモニックミキシングで相性の良いキーがすべて分かります。隣のキー、平行調、エナジーブースト、半音上げ。",
        lead="ホイールでキーを選んでください。相性の良いキーが点灯し、そこへの移り方も表示されます。",
        short="どのキーやキャメロットコードからでも、ハーモニックミキシングで相性の良いキーを表示。"),
    "royalties": dict(
        mini="100k  $400", path=P + "streaming-royalties-calculator", name="ストリーミング¦収益計算機", h1="ストリーミング¦収益計算機",
        title="ストリーミング収益計算機：Spotify は 1 再生いくら払うのか | Angelo Pillon",
        description="Spotify、Apple Music、YouTube Music、Amazon Music、Tidal、Deezer での再生回数からおおよその収益を計算し、目標金額に必要な再生回数も分かります。",
        lead="サービスごとの再生回数を入力すると、原盤ロイヤリティの目安が、ディストリビューターやレーベルの取り分を引く前と後で表示されます。",
        short="再生回数が各サービスでいくらになるか、目標に必要な回数はどれくらいか。"),
    "tuning": dict(
        mini="F1 43.7 Hz", path=P + "kick-808-tuning", name="キックと 808 の¦チューニング", h1="キックと 808 の¦チューニング表",
        title="キックと 808 のチューニング：キー別の音名と周波数の表 | Angelo Pillon",
        description="曲のキーに含まれる音の周波数を 25〜130 Hz の範囲で表示。Hz を音名とセントに変換し、基準音を鳴らしてキックと 808 をチューニングできます。",
        lead="曲のキーを選んでください。ルート、3 度、5 度が低音域のどこにあるかを表で示します。",
        short="音名から周波数へ。キーに合う低域の基音が分かります。"),
    "filesize": dict(
        mini="24/48  51.8 MB", path=P + "audio-file-size-calculator", name="オーディオファイル¦サイズ計算機", h1="オーディオファイルの¦サイズと¦ビットレートの¦計算機",
        title="オーディオファイルサイズ計算機：WAV、AIFF、FLAC、MP3 とビットレート | Angelo Pillon",
        description="サンプルレート、ビット深度、チャンネル数、長さから、WAV、AIFF、FLAC、MP3、AAC ファイルのサイズとビットレートを計算。決まった容量にどれだけの音声が入るかも分かります。",
        lead="フォーマットと長さを選ぶと、入力に合わせてサイズとビットレートが更新され、よく納品するフォーマットも並べて表示されます。",
        short="フォーマットと長さから、WAV、FLAC、MP3、AAC ファイルのサイズとビットレートを計算。"),
    "tone": dict(
        mini="440 Hz  A4", path=P + "tone-generator", name="トーン¦ジェネレーター", h1="オンライン トーン¦ジェネレーター",
        title="オンライン トーンジェネレーター：サイン波、スイープ、ピンクノイズ | Angelo Pillon",
        description="無料のオンライン トーン・周波数ジェネレーター。20 Hz〜20 kHz のサイン波、三角波、矩形波、ノコギリ波、スイープ、ピンクノイズとホワイトノイズを、チャンネルを選んで dBFS 指定のレベルで再生できます。",
        lead="波形と周波数を選んで再生を押してください。音名、周期、波長が、操作に合わせて更新されます。",
        short="20 Hz〜20 kHz のサイン波、スイープ、ピンクノイズを、レベルとチャンネルを指定して。"),
    "speakers": dict(
        mini="L · R · 位相", path=P + "speaker-headphone-test", name="スピーカー・¦ヘッドホン¦テスト", h1="スピーカー・¦ヘッドホン¦テスト",
        title="スピーカー・ヘッドホンテスト：左右、極性、低音の下限 | Angelo Pillon",
        description="スピーカーやヘッドホンを 1 分でチェック。左右のチャンネル、極性、低音がどこまで出るか、高音がどこまで伸びるか、そして 20 Hz〜20 kHz のフルスイープ。",
        lead="ミックスを信用する前に、それを聴いている機材を確かめましょう。短いテストが 5 つ。まずは小さな音量から始めてください。",
        short="左右、極性、低音と高音の限界、フルスイープ。スピーカーにもヘッドホンにも。"),
    "metronome": dict(
        mini="120 BPM  4/4", path=P + "online-metronome", name="メトロノーム", h1="タップテンポ付き¦オンライン¦メトロノーム",
        title="無料オンラインメトロノーム：タップテンポ、アクセント、分割 | Angelo Pillon",
        description="サンプル単位で正確な無料のオンラインメトロノーム。30〜300 BPM、タップテンポ、1 小節 1〜12 拍、アクセント、8 分音符、3 連符、16 分音符。スマートフォンでも使えます。",
        lead="テンポを設定するか、タップで合わせて、スタートを押してください。クリックはオーディオクロックに合わせて鳴らすので、安定しています。",
        short="30〜300 BPM の安定したクリック。タップテンポ、アクセント、分割付き。"),
    "db": dict(
        mini="−6 dB = ×0.5", path=P + "db-calculator", name="dB 計算機", h1="オーディオの¦ための dB 計算機",
        title="dB 計算機：デシベルと比率、レベルの加算、dBu と dBV | Angelo Pillon",
        description="デシベルを振幅比と電力比に変換し、dB のレベルを足し合わせ、dBu、dBV、ボルトを相互に変換し、距離によるレベルの低下も計算。無料で、ブラウザで動作します。",
        lead="セッションのたびに出てくるデシベルの計算のための、小さな計算機が 4 つ。どれかの欄に入力すると、ほかの欄も連動します。",
        short="デシベルと比率、レベルの加算、dBu・dBV・ボルト、距離とレベル。"),
    "notes": dict(
        mini="A4 440 Hz", path=P + "note-frequency-chart", name="音名と¦周波数の¦対応表", h1="音名と¦周波数の¦対応表、¦Hz から¦音名への¦変換",
        title="音名と周波数の対応表：Hz から音名・MIDI への変換 | Angelo Pillon",
        description="C0 から B8 までのすべての音の周波数を、MIDI ノート番号付きで掲載。セント表示付きの Hz→音名変換と、432〜444 Hz の基準ピッチに対応。音をクリックすると聴けます。",
        lead="すべての音とその周波数を、ひとつの表に。周波数をいちばん近い音名に、あるいは音名をヘルツに変換できます。",
        short="C0 から B8 までのすべての音の周波数と、Hz から音名への変換。"),
}

L = {}
L["meter"] = dict(
    target="ターゲット", integrated="インテグレーテッド", stmax="ショートターム最大", mmax="モーメンタリー最大", tp="トゥルーピーク", sp="サンプルピーク", corr="相関", tempo="テンポ", key="キー",
    width="ステレオ幅 (S/M)", duration="長さ", loudest="最大の位置", plr="PLR",
    vQuiet="音が小さすぎて、ゲート付きのインテグレーテッドラウドネスを計算できません。", vOn="インテグレーテッドラウドネスは、ターゲットの {t} LUFS どおりです。",
    vOver="ターゲットの {t} LUFS より {d} LU 大きいです。", vUnder="ターゲットの {t} LUFS より {d} LU 小さいです。",
    tpOver="トゥルーピーク {tp} dBTP：非可逆エンコード後にクリップします。", tpEdge="トゥルーピーク {tp} dBTP：−0.3〜−0.2 dBTP のシーリングぎりぎりです。", tpOk="トゥルーピーク {tp} dBTP：安全です。",
    plrDense="非常に密", plrLoud="密", plrBal="バランス良好", plrDyn="ダイナミック",
    cClip="クリッピング", cClipYes="フルスケールのサンプルが {n} か所で連続", cTp="トゥルーピークのシーリング", cTpOver="−0.1 dBTP を超過：リミッターのシーリングを下げてください",
    cTpEdge="−0.35〜−0.1 dBTP の間", cTpOk="−0.35 dBTP 未満", cPlr="ピーク対ラウドネス", cPhase="位相", cPhaseBad="相関がマイナス：モノラルで打ち消される部分があります",
    cPhaseWide="非常に広い：モノラルで確認してください", cPhaseOk="問題なし", cMono="デュアルモノ", cMonoYes="左右がまったく同じです", cDc="DC オフセット",
    cFloor="最も静かな部分", cLoud="最も大きい瞬間", cKey="キーの推定", conf_High="信頼度：高", conf_Medium="信頼度：中", conf_Low="信頼度：低",
    refDone="リファレンスを測定しました：{name}", needMain="先に自分の曲を測定してください。", reportCopied="レポートをコピーしました", measuredWith="測定ツール：",
    t_stream="配信 −14", t_apple="Apple −16", t_club="クラブ −9", t_custom="カスタム", copy_report="レポートをコピー",
    h_timeline="ショートタームラウドネス", h_wave="波形", h_platforms="各サービスでの再生", h_checks="チェック項目", h_compare="リファレンスと比較",
    th_platform="サービス", th_ref="基準", th_gain="ゲイン", th_peak="処理後のピーク", th_note="メモ", th_metric="項目", th_yours="自分の曲", th_refcol="リファレンス", th_diff="差",
    drop_ref="リファレンス曲をドロップして、自分の曲と比較します。", tempo_unit="BPM",
)
L["keybpm"] = dict(
    key="キー", cam="キャメロット", tempo="テンポ", rel="平行調", conf="信頼度", maj="メジャー", min="マイナー",
    notes_maj=["C", "D♭", "D", "E♭", "E", "F", "F♯", "G", "A♭", "A", "B♭", "B"], notes_min=["C", "C♯", "D", "E♭", "E", "F", "F♯", "G", "G♯", "A", "B♭", "B"],
    halfdouble="半分 {h} · 倍 {d}", compat="相性の良いキー", open_wheel="キャメロットホイールで開く", open_delay="このテンポのディレイタイム",
    noTempo="安定した拍がありません", tooShort="15 秒未満：短すぎてテンポを推定できません。", empty="曲をドロップすると、キーとテンポが表示されます。",
    conf_High="高", conf_Medium="中", conf_Low="低", copyAll="キーと BPM をコピー", lowNote="信頼度が低めです。ベースラインに合わせて、耳でキーを確認してください。",
)
L["stereo"] = dict(
    r_corr="平均相関", r_cmin="最小相関", r_neg="ゼロ未満の時間", r_bal="左右バランス", r_width="ステレオ幅 (S/M)", r_mono="モノラル化での損失",
    band0="サブ", band1="低域", band2="中低域", band3="中域", band4="プレゼンス", band5="エア", th_band="帯域", th_corr="相関", th_width="幅", th_share="エネルギー",
    h_bands="帯域ごと", h_tl="相関の時間変化", h_scope="ベクトルスコープ（最も音の大きい 8 秒）", h_notes="読み取れること", h_live="聴いて確認",
    nMonoFile="ファイルがモノラルかデュアルモノです。確認するステレオイメージがありません。",
    nLowWide="低域が広がっています。レコードやクラブのシステムのために、200 Hz 以下はほぼモノラルにしておくべきです。",
    nNeg="曲の {p}% で相関がマイナスです。その部分はモノラルでレベルが下がるか、消えてしまいます。",
    nMonoLoss="モノラルにまとめると {d} LU 下がります。完全に無相関な素材の 3 LU を超えています。",
    nBal="{s}チャンネルが {d} dB 大きいです。", left="左", right="右",
    nOk="ステレオイメージは健全です。相関は良好で、低域はモノラルでも安全、バランスも中央にあります。",
    m_stereo="ステレオ", m_mono="モノラル", m_side="Side", live_corr="リアルタイム相関",
)
L["ab"] = dict(
    a="A：自分の曲", b="B：リファレンス", empty="曲が読み込まれていません", applied="{g} で一致", hidden="ブラインド試聴のため非表示",
    ready="準備完了。再生を押して、A、B、X で切り替えます。", addOther="読み込みました。もう 1 曲を追加してください。", match="ラウドネスを揃える", blind="ブラインドモード", reveal="答えを見る",
    revealed="1 は {one}、2 は {two} でした。", keys="キー操作：スペースで再生と一時停止、A と B で選択、X で切り替え。",
)
L["delay"] = dict(
    bpm="テンポ (BPM)", tap="タップテンポ", tapMore="続けてタップ", taps="{n} 回タップ", half="半分", double="倍", note="音符", straight="通常", dotted="付点", triplet="3 連符",
    rate="LFO レート", h_delay="ディレイタイム", h_reverb="リバーブ", h_dyn="ダイナミクス", pre="プリディレイ", decay="ディケイ", total="合計", range_from="から", range_to="まで",
    rvTight="タイト", rvSmall="小さな部屋", rvMedium="中ホール", rvLarge="大ホール", dynComp="コンプレッサーのリリース", dynSide="サイドチェインのダッキング", dynGate="ゲートのホールド",
    copiedMs="{v} をコピーしました", click_copy="値をクリックするとコピーできます。", space_tap="スペースキーでもタップできます。",
)
L["tuning"] = dict(
    root_l="キー", mode_l="モード", minor="マイナー", major="メジャー", a4="基準ピッチ A4 (Hz)", vol="トーンの音量", note="音名", freq="周波数", role="役割",
    root="ルート", fifth="5 度", third="3 度", h_chart="このキーの低い音", h_conv="Hz から音名へ", hz="周波数 (Hz)", inTune="ぴったり", cents="セント",
    warn="基準音はサブ帯域の純粋なサイン波です。特にヘッドホンでは、小さな音量から始めてください。",
)
L["streaming"] = dict(
    i="インテグレーテッドラウドネス (LUFS)", tp="トゥルーピーク (dBTP)", th_platform="サービス", th_ref="基準", th_gain="ゲイン", th_out="再生レベル", th_peak="処理後のピーク", th_note="メモ",
    sDown="Spotify では、このマスターは作ったときより {g} dB 小さく再生されます。", sUp="Spotify では、このマスターは約 {g} dB 持ち上げられる可能性があります。", sOn="Spotify では、このマスターは作ったときのレベルのまま再生されます。",
    tpOver="トゥルーピークが −0.1 dBTP を超えています。非可逆エンコードでクリップします。リミッターのシーリングを下げてください。",
    tpEdge="トゥルーピークがぎりぎりです。きちんとしたトゥルーピークリミッターなら、−0.3〜−0.2 dBTP が安全なシーリングです。",
    tpLow="トゥルーピークが −1 dBTP を大きく下回っています。まだレベルに余裕があります。", tpOk="トゥルーピークは安全な範囲です。", measure="またはファイルを測定",
)
L["camelot"] = dict(
    pick="キー", minor="マイナー", major="メジャー", th_code="コード", th_key="キー", th_move="移り方", k_same="同じキー", k_adj="1 つ隣：最も安全なミックス",
    k_rel="平行調のメジャーまたはマイナー：雰囲気を変える", k_boost="2 つ上：エナジーブースト", k_semi="半音上：ドラマチックに持ち上げる",
)
L["royalties"] = dict(
    th_platform="サービス", th_rate="1,000 再生あたり ($)", th_streams="再生回数", th_earn="目安", share="ディストリビューターまたはレーベルの取り分 (%)",
    single="1 曲の直近 12 か月の再生回数です（Spotify の 1,000 再生の下限を適用）",
    total="合計再生回数", gross="ロイヤリティ総額", yours="あなたの取り分", avg="1,000 再生あたりの平均", perStream="1 再生あたり", target="目標 ($)", needSpotify="Spotify だけの場合",
    needMix="あなたのサービス配分の場合", streamsUnit="再生", threshold="12 か月の Spotify での再生が 1,000 回未満の曲には、Spotify の原盤ロイヤリティが発生しません。",
    reset="100,000 再生の典型的な配分", clearBtn="クリア", summary="{s} 再生で、原盤ロイヤリティは約 {g}。取り分 {p}% を引いたあなたの分は {y} です。",
    summaryAll="{s} 再生で、原盤ロイヤリティは約 {g} です。", h_target="目標に必要な再生回数", h_table="サービスごとの再生回数と単価",
)
L["filesize"] = dict(
    dec=".", fmt="フォーマット", pcm="WAV / AIFF（非圧縮）", flac="FLAC（ロスレス）", mp3="MP3", aac="AAC / M4A", sr="サンプルレート", bits="ビット深度", f32="32 bit フロート",
    ch="チャンネル", mono="モノラル", stereo="ステレオ", s51="5.1", s71="7.1", br="ビットレート", dur="長さ", min="分", sec="秒", size="ファイルサイズ", bitrate="ビットレート", perMin="1 分あたり",
    win="Windows での表示は {v}", flacRange="FLAC は素材によって、おおむね {a} から {b} の間になります。",
    over4="標準の WAV ファイルの上限 4 GB を超えています。RF64 か BWF64 を使うか、ファイルを分割してください。", h_cmp="同じ長さを別のフォーマットにした場合", th_fmt="フォーマット", th_size="サイズ",
    th_br="ビットレート", h_fit="どれだけ入るか", space="容量 (GB)", fits="このフォーマットで {m} の音声が入ります。", cd="音楽 CD：16 bit / 44.1 kHz で 74〜80 分、約 700 MB。", bit="bit",
)
L["tone"] = dict(
    wave="波形", sine="サイン波", triangle="三角波", square="矩形波", sawtooth="ノコギリ波", pink="ピンクノイズ", white="ホワイトノイズ", freq="周波数 (Hz)", level="レベル",
    chan="チャンネル", ch_l="左", ch_both="両方", ch_r="右", presets="よく使う周波数", stop="停止", oct_down="1 オクターブ下", oct_up="1 オクターブ上",
    r_note="いちばん近い音", r_period="周期", r_wave="空気中の波長", inTune="ぴったり", cents="セント", h_sweep="周波数スイープ", sw_from="開始 (Hz)", sw_to="終了 (Hz)",
    sw_dur="長さ（秒）", sw_start="スイープ開始", sw_stop="スイープ停止", sw_now="スイープ：現在 {f}",
    warn="特にヘッドホンでは、小さな音量から始めてください。純音やノイズは大きな音量だと耳が疲れますし、極端に低い音や高い音はスピーカーを傷めることがあります。",
    sw_idle="スイープは周波数を対数的に移動するので、どのオクターブにも同じ時間がかかります。",
    noise_note="ノイズには音程がありません。周波数とスイープは 4 つの波形に対して働きます。", space="スペースキーで再生と停止。", notes=NOTES,
)
L["speakers"] = dict(
    dec=".", vol="テスト音量", warn="小さな音量から始めて、ゆっくり上げてください。スピーカーがビビったり歪んだりしたら、すぐに止めてください。",
    h_lr="1. 左と右",
    lr_text="どのボタンも、短いピンクノイズを 3 回鳴らします。「左」は左のスピーカーまたはイヤーカップからだけ、「右」は右からだけ、「両方」はちょうど真ん中の一点から聴こえるはずです。",
    left="左", both="両方", right="右", h_pol="2. 極性",
    pol_text="正相では、ノイズは中央の一点にまとまり、低音もしっかり出ます。逆相にすると、広がって空洞のような音になり、スピーカーでは低音が痩せます。これが逆になっている場合は、片方のスピーカーが逆向きに接続されています。",
    in_phase="正相", out_phase="逆相", h_bass="3. 低音がどこまで出るか",
    bass_text="100 Hz から下げていきます。音量を上げずにはっきり聴こえる最後のトーンが、そのシステムのおおよその下限です。ビリビリ、バタバタという音がしたら、スピーカーが限界を超えています。",
    h_treble="4. 高音がどこまで伸びるか",
    treble_text="8 kHz から上げていきます。トーンが聴こえなくなる場所は、スピーカーと耳の両方で決まります。聴こえる上限は年齢とともに下がり、多くの大人では 12〜17 kHz あたりです。",
    h_sweep="5. フルスイープ",
    sweep_text="20 Hz から 20 kHz まで、一定のレベルで 20 秒。飛び出して聴こえる音、へこむ場所、部屋の中のビビりや共振に耳を傾けてください。",
    sweep_start="スイープを再生", sweep_name="スイープ", stop="停止", now="{what}：現在 {f}", playing="再生中：{what}", idle="何も再生していません。",
)
L["metronome"] = dict(
    bpm="テンポ (BPM)", start="スタート", stop="ストップ", tap="タップテンポ", tapMore="続けてタップ", taps="{n} 回タップ", beats="1 小節の拍数", sub="分割", sub1="4 分音符", sub2="8 分音符",
    sub3="3 連符", sub4="16 分音符", accent="1 拍目にアクセント", vol="クリックの音量", r_beat="1 拍", r_bar="1 小節", r_mark="速度記号",
    keys="スペースキーでスタートとストップ、T キーでテンポをタップ。", slower="遅く", faster="速く",
)
L["db"] = dict(
    h_ratio="デシベルと比率", db="デシベル (dB)", amp="振幅比 (×)", pow="電力比 (×)", ratio_out="振幅は {a}%、電力は {p}% です。",
    h_sum="レベルの加算", sum_text="各音源のレベルを dB で入力してください。", src="音源 {n}", add="音源を追加", remove="最後の音源を削除", sum_inc="異なる信号",
    sum_inc_note="無相関：2 つの楽器、2 つのノイズ源など。", sum_coh="同じ信号（同相）",
    sum_coh_note="同じ信号が 2 つ：複製したトラックや、モノラル素材を鳴らす左右のスピーカー。", h_volt="dBu、dBV、ボルト", dbu="dBu", dbv="dBV", volt="ボルト (RMS)",
    pro="+4 dBu：業務用ラインレベル", cons="−10 dBV：民生用ラインレベル", h_dist="レベルと距離", l1="1 つ目の距離でのレベル (dB SPL)", d1="1 つ目の距離 (m)",
    d2="2 つ目の距離 (m)", dist_out="{d} m で {l} dB SPL：{c} dB。",
    dist_note="自由音場の点音源では、距離が 2 倍になるたびに −6 dB。部屋の中では反射があるため、減り方はもっと小さくなります。",
)
L["notes"] = dict(
    a4="基準ピッチ A4 (Hz)", acc="変化記号", sharp="シャープ", flat="フラット", vol="トーンの音量", h_hz="Hz から音名へ", hz="周波数 (Hz)", h_note="音名から Hz へ", note="音名",
    octave="オクターブ", midi="MIDI ノート", inTune="ぴったり", cents="セント", r_note="いちばん近い音", r_freq="周波数", r_wave="空気中の波長", exact="{n} はちょうど {f} Hz です。",
    h_chart="C0 から B8 までのすべての音",
    chart_note="周波数をクリックすると、その音が鳴り、変換欄に送られます。オクターブは国際式の表記で、中央の C が C4 です。",
    th_note="音名", sharps=NOTES, flats=FLATS,
)
