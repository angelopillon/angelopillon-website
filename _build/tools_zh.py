# -*- coding: utf-8 -*-
"""Free tools in Simplified Chinese: metadata, interface strings and hub. Same keys as the English data in tools.py."""

P = "/zh/tools/"
NOTES = ["C", "C♯", "D", "D♯", "E", "F", "F♯", "G", "G♯", "A", "A♯", "B"]
FLATS = ["C", "D♭", "D", "E♭", "E", "F", "G♭", "G", "A♭", "A", "B♭", "B"]

COMMON = dict(
    decoding="正在解码…", busy="正在分析… {p}%", done="已测量：{name}", error="无法读取这个文件。请试试 WAV、AIFF、FLAC 或 MP3。",
    notAudio="这不是音频文件。", copied="已复制", play="播放", pause="暂停", none="无", no="否", waiting="等待载入曲目",
    drop="把 WAV、AIFF、FLAC 或 MP3 拖到这里，或选择一个文件。分析在你的电脑上完成，不会上传任何内容。",
    choose="选择文件", privacy="本地运行，不上传任何内容。",
)
PLAT_NOTES = dict(pClub="不做响度标准化：按母带原样播放", pLimiter="被提升并进入 Spotify 的限制器", pNoUp="低于参考响度，不会被提升",
                  pCapped="只提升到峰值允许的程度", pDown="被调低", pOn="正好在参考响度")
CTA_TEXT = "想让一双受过训练的耳朵来听你的作品？混音和母带处理是我每天的工作。"

HUB = dict(
    eyebrow="录音棚里的工具，就在你的浏览器里",
    facts=[("15", "个工具"), ("0 MB", "上传量"), ("ITU-R BS.1770-4", "响度标准"), ("免费", "无需注册")],
    h1="免费音频工具",
    lead="十五个录音棚日常工作中用到的工具，重新做成了浏览器版本。音频只在你的电脑上处理，绝不上传。",
    title="免费在线音频工具：混音与母带处理 | Angelo Pillon",
    description="为制作人和工程师准备的免费浏览器工具：LUFS 响度表、调性与 BPM 检测、相位分析、A/B 对比播放器、延迟计算器、信号发生器、音箱测试、节拍器、分贝计算器、音符频率表等。",
)
HUB_OTHER = ("中文", "中文版工具")

META = {
    "meter": dict(
        mini="−14.0 LUFS", path=P + "lufs-meter", name="LUFS 响度表", h1="在线 LUFS 响度表",
        title="免费在线 LUFS 响度表：响度、真峰值、LRA | Angelo Pillon",
        description="在浏览器里测量综合、短期和瞬时 LUFS，过采样真峰值、LRA、调性和 BPM，并查看 Spotify、Apple Music 和 YouTube 会怎样播放你的母带。文件不会上传。",
        lead="完整的 ITU-R BS.1770-4 测量，外加调性、速度和各平台的播放预览。把母带拖进来即可，文件不会离开你的电脑。",
        short="综合、短期和瞬时响度，真峰值、响度范围、调性和速度。"),
    "keybpm": dict(
        mini="8A  124 BPM", path=P + "key-bpm-finder", name="调性与 BPM 检测", h1="歌曲调性与 BPM 检测",
        title="在线检测歌曲调性和 BPM，免费 | Angelo Pillon",
        description="免费在浏览器里从音频文件检测任何歌曲的调性、Camelot 编号和 BPM，附带可信度、关系大小调以及半速和倍速数值。",
        lead="拖入一首曲目，得到它的调性、Camelot 编号和速度。分析在你的电脑上完成，不会上传任何内容。",
        short="直接从文件得到任何曲目的调性、Camelot 编号和速度。"),
    "stereo": dict(
        mini="+0.82 相关", path=P + "stereo-phase-analyzer", name="立体声与相位分析器", h1="立体声与相位分析器",
        title="立体声与相位分析器：相关性与单声道兼容性 | Angelo Pillon",
        description="检查混音或母带的相位相关性、立体声宽度、左右平衡和单声道兼容性，既看整体也看各个频段，带实时矢量示波器和单声道开关。",
        lead="你的混音到底有多宽，在单声道下哪里会塌掉，低频对俱乐部音响系统是否安全。",
        short="相关性、Mid 与 Side 的比例和单声道兼容性，整体和分频段都有。"),
    "ab": dict(
        mini="B −1.6 dB", path=P + "ab-reference-player", name="A/B 参考对比播放器", h1="A/B 参考对比播放器",
        title="A/B 参考曲目对比播放器，自动匹配响度 | Angelo Pillon",
        description="在相同响度下把你的混音和参考曲目放在一起比较，并在两者之间即时切换。带盲听模式，在浏览器里运行。",
        lead="响的那一首听起来总是更好，所以只有在相同响度下比较才公平。载入两首曲目，无缝切换。",
        short="你的作品对比参考曲目，响度匹配，切换不中断。"),
    "delay": dict(
        mini="124 BPM 484 ms", path=P + "delay-reverb-calculator", name="延迟与混响计算器", h1="延迟与混响时间计算器",
        title="BPM 转毫秒：延迟与混响时间计算器，带 Tap Tempo | Angelo Pillon",
        description="把 BPM 换算成毫秒为单位的延迟时间，包含普通、附点和三连音音符，以及混响预延迟和衰减时间、压缩器释放时间和 Tap Tempo。",
        lead="输入速度，或者跟着音乐敲出来。所有数值都以毫秒表示，点一下就能复制。",
        short="敲出速度，得到毫秒为单位的延迟时间、预延迟和衰减时间。"),
    "streaming": dict(
        mini="Spotify −4.9 dB", path=P + "streaming-loudness-calculator", name="流媒体响度预览", h1="流媒体响度计算器",
        title="流媒体响度计算器：Spotify、Apple Music、YouTube | Angelo Pillon",
        description="输入综合 LUFS 和真峰值，或者直接测量文件，看看 Spotify、Apple Music、YouTube、Tidal、Amazon Music 和 Deezer 会把你的母带调高或调低多少。",
        lead="响度标准化决定了你的母带实际播放时有多响。这里显示每个平台施加的增益，以及峰值会变成什么样。",
        short="每个平台会把你的母带调低多少，峰值又会怎样。"),
    "camelot": dict(
        mini="8A 7A 9A 8B", path=P + "camelot-wheel", name="Camelot 调性轮盘", h1="交互式 Camelot 调性轮盘",
        title="交互式 Camelot 调性轮盘：和声混音必备 | Angelo Pillon",
        description="选择一个调性或 Camelot 编号，查看所有适合和声混音的兼容调性：相邻调、关系大小调、能量提升和升半音。",
        lead="在轮盘上选一个调性。兼容的调性会亮起来，并标出对应的走法。",
        short="从任意调性或 Camelot 编号出发，找出适合和声混音的兼容调性。"),
    "royalties": dict(
        mini="100k  $400", path=P + "streaming-royalties-calculator", name="流媒体版税计算器", h1="流媒体版税计算器",
        title="流媒体版税计算器：Spotify 每次播放付多少钱 | Angelo Pillon",
        description="估算你的播放量在 Spotify、Apple Music、YouTube Music、Amazon Music、Tidal 和 Deezer 上能带来多少收入，以及达到目标金额需要多少次播放。",
        lead="输入各平台的播放量，查看录音版税的估算值，包括发行商或唱片公司抽成之前和之后的数字。",
        short="你的播放量在各平台能赚多少，达到目标需要多少次播放。"),
    "tuning": dict(
        mini="F1 43.7 Hz", path=P + "kick-808-tuning", name="底鼓与 808 调音", h1="底鼓与 808 调音表",
        title="底鼓与 808 调音：按调性查音符频率表 | Angelo Pillon",
        description="查出你所用调性在 25 到 130 Hz 之间每个音的频率，把 Hz 换算成音名和音分，并播放参考音来给底鼓和 808 调音。",
        lead="选择曲目的调性。表格会显示根音、三音和五音在低音区的位置。",
        short="音名对应的频率，以及适合你调性的低频基音。"),
    "filesize": dict(
        mini="24/48  51.8 MB", path=P + "audio-file-size-calculator", name="音频文件大小计算器", h1="音频文件大小与比特率计算器",
        title="音频文件大小计算器：WAV、AIFF、FLAC、MP3 与比特率 | Angelo Pillon",
        description="根据采样率、位深、声道数和时长，计算 WAV、AIFF、FLAC、MP3 或 AAC 文件的大小和比特率，以及一定的存储空间能装下多长的音频。",
        lead="选择格式和时长：大小和比特率会随着你的输入实时更新，旁边还列出你最常交付的几种格式。",
        short="根据格式和时长计算 WAV、FLAC、MP3 和 AAC 文件的大小与比特率。"),
    "tone": dict(
        mini="440 Hz  A4", path=P + "tone-generator", name="音频信号发生器", h1="在线音频信号发生器",
        title="在线音频信号发生器：正弦波、扫频、粉红噪声与白噪声 | Angelo Pillon",
        description="免费的在线音调与频率发生器：20 Hz 到 20 kHz 的正弦波、三角波、方波和锯齿波，扫频，粉红噪声和白噪声，可选左右声道，并以 dBFS 设定电平。",
        lead="选择波形和频率，然后按播放。对应的音名、周期和波长会随着你的调整实时更新。",
        short="20 Hz 到 20 kHz 的正弦波、扫频和粉红噪声，电平可设，声道可选。"),
    "speakers": dict(
        mini="左 · 右 · 相位", path=P + "speaker-headphone-test", name="音箱与耳机测试", h1="音箱与耳机测试",
        title="音箱与耳机测试：左右声道、极性、低频下限 | Angelo Pillon",
        description="一分钟检查你的音箱或耳机：左右声道、极性、低频能下潜到多低、高频能延伸到多高，以及一次完整的 20 Hz 到 20 kHz 扫频。",
        lead="在相信一个混音之前，先检查一下你用来听它的设备。五个简短的测试，先从小音量开始。",
        short="左右声道、极性、低频和高频极限以及完整扫频，音箱和耳机都适用。"),
    "metronome": dict(
        mini="120 BPM  4/4", path=P + "online-metronome", name="节拍器", h1="带 Tap Tempo 的在线节拍器",
        title="免费在线节拍器：Tap Tempo、重音与细分 | Angelo Pillon",
        description="免费的在线节拍器，精确到采样点：30 到 300 BPM，Tap Tempo，每小节 1 到 12 拍，重音，八分音符、三连音和十六分音符细分。手机上也能用。",
        lead="设定速度，或者直接敲出来，然后按开始。节拍声由音频时钟调度，所以始终稳定。",
        short="30 到 300 BPM 的稳定节拍，带 Tap Tempo、重音和细分。"),
    "db": dict(
        mini="−6 dB = ×0.5", path=P + "db-calculator", name="分贝计算器", h1="音频分贝计算器",
        title="分贝计算器：dB 与比值换算、电平相加、dBu 与 dBV | Angelo Pillon",
        description="把分贝换算成振幅比和功率比，对 dB 电平求和，在 dBu、dBV 和伏特之间换算，并查看电平随距离衰减多少。免费，在浏览器里运行。",
        lead="四个小计算器，解决每次工作里都会遇到的分贝换算。在任意一个输入框里输入，其余的会跟着更新。",
        short="分贝与比值换算、电平相加、dBu、dBV 与伏特，以及电平随距离的变化。"),
    "notes": dict(
        mini="A4 440 Hz", path=P + "note-frequency-chart", name="音符频率表", h1="音符频率表与 Hz 转音名换算器",
        title="音符频率对照表：Hz 转音名与 MIDI 换算 | Angelo Pillon",
        description="从 C0 到 B8 每个音的频率，附 MIDI 编号、带音分的 Hz 转音名换算器，标准音可在 432 到 444 Hz 之间任意设定。点击任意一个音即可试听。",
        lead="所有音符和对应的频率，都在一张表里。把频率换算成最接近的音，或者把音名换算成赫兹。",
        short="从 C0 到 B8 每个音的频率，附 Hz 转音名换算器。"),
}

L = {}
L["meter"] = dict(
    target="目标", integrated="综合响度", stmax="短期最大值", mmax="瞬时最大值", tp="真峰值", sp="采样峰值", corr="相关性", tempo="速度", key="调性",
    width="宽度 (S/M)", duration="时长", loudest="最响处位于", plr="PLR",
    vQuiet="信号太小，无法计算带门限的综合响度。", vOn="综合响度正好落在你设定的 {t} LUFS 目标上。",
    vOver="比你设定的 {t} LUFS 目标高 {d} LU。", vUnder="比你设定的 {t} LUFS 目标低 {d} LU。",
    tpOver="真峰值 {tp} dBTP：有损编码后会削波。", tpEdge="真峰值 {tp} dBTP：已经贴近 −0.3 到 −0.2 dBTP 的上限。", tpOk="真峰值 {tp} dBTP：安全。",
    plrDense="非常密", plrLoud="偏密", plrBal="均衡", plrDyn="动态充足",
    cClip="削波", cClipYes="有 {n} 段采样达到满刻度", cTp="真峰值上限", cTpOver="高于 −0.1 dBTP：请降低限制器的输出上限",
    cTpEdge="在 −0.35 到 −0.1 dBTP 之间", cTpOk="低于 −0.35 dBTP", cPlr="峰值响度比", cPhase="相位", cPhaseBad="相关性为负：部分内容在单声道下会抵消",
    cPhaseWide="非常宽：请在单声道下检查", cPhaseOk="正常", cMono="双单声道", cMonoYes="左右声道完全相同", cDc="直流偏移",
    cFloor="最安静的段落", cLoud="最响的瞬间", cKey="调性估计", conf_High="可信度高", conf_Medium="可信度中等", conf_Low="可信度低",
    refDone="参考曲目已测量：{name}", needMain="请先测量你自己的曲目。", reportCopied="报告已复制", measuredWith="测量工具：",
    t_stream="流媒体 −14", t_apple="Apple −16", t_club="俱乐部 −9", t_custom="自定义", copy_report="复制报告",
    h_timeline="短期响度", h_wave="波形", h_platforms="各平台的播放效果", h_checks="检查项", h_compare="与参考曲目比较",
    th_platform="平台", th_ref="参考响度", th_gain="增益", th_peak="处理后峰值", th_note="说明", th_metric="指标", th_yours="你的曲目", th_refcol="参考曲目", th_diff="差值",
    drop_ref="拖入一首参考曲目，与你的作品比较。", tempo_unit="BPM",
)
L["keybpm"] = dict(
    key="调性", cam="Camelot", tempo="速度", rel="关系调", conf="可信度", maj="大调", min="小调",
    notes_maj=["C", "D♭", "D", "E♭", "E", "F", "F♯", "G", "A♭", "A", "B♭", "B"], notes_min=["C", "C♯", "D", "E♭", "E", "F", "F♯", "G", "G♯", "A", "B♭", "B"],
    halfdouble="半速 {h} · 倍速 {d}", compat="适合搭配", open_wheel="在 Camelot 轮盘上打开", open_delay="这个速度下的延迟时间",
    noTempo="没有稳定的律动", tooShort="不足 15 秒：太短，无法估算速度。", empty="拖入一首曲目，查看它的调性和速度。",
    conf_High="高", conf_Medium="中", conf_Low="低", copyAll="复制调性和 BPM", lowNote="可信度低：请对照贝斯线用耳朵确认调性。",
)
L["stereo"] = dict(
    r_corr="平均相关性", r_cmin="最低相关性", r_neg="低于零的时间", r_bal="左右平衡", r_width="宽度 (S/M)", r_mono="单声道合并损失",
    band0="超低频", band1="低频", band2="中低频", band3="中频", band4="临场感", band5="空气感", th_band="频段", th_corr="相关性", th_width="宽度", th_share="能量",
    h_bands="分频段", h_tl="相关性随时间的变化", h_scope="矢量示波器，最响的 8 秒", h_notes="这说明什么", h_live="试听",
    nMonoFile="文件是单声道或双单声道：没有立体声声像可以检查。",
    nLowWide="低频太宽：为了黑胶和俱乐部音响系统，200 Hz 以下应该接近单声道。",
    nNeg="曲目有 {p}% 的时间相关性为负：这些部分在单声道下会变小甚至消失。",
    nMonoLoss="合并为单声道后响度下降 {d} LU：超过了完全不相关素材应有的 3 LU。",
    nBal="{s}声道响 {d} dB。", left="左", right="右",
    nOk="立体声声场很健康：相关性良好，低频在单声道下安全，左右平衡居中。",
    m_stereo="立体声", m_mono="单声道", m_side="Side", live_corr="实时相关性",
)
L["ab"] = dict(
    a="A，你的曲目", b="B，参考曲目", empty="尚未载入曲目", applied="已匹配，增益 {g}", hidden="盲听中，已隐藏",
    ready="准备就绪。按播放，然后用 A、B 或 X 切换。", addOther="已载入。请再添加另一首曲目。", match="匹配响度", blind="盲听模式", reveal="揭晓",
    revealed="1 是 {one}，2 是 {two}。", keys="快捷键：空格播放和暂停，A 和 B 选择，X 切换。",
)
L["delay"] = dict(
    bpm="速度 (BPM)", tap="Tap Tempo", tapMore="继续敲", taps="已敲 {n} 次", half="减半", double="加倍", note="音符", straight="普通", dotted="附点", triplet="三连音",
    rate="LFO 频率", h_delay="延迟时间", h_reverb="混响", h_dyn="动态", pre="预延迟", decay="衰减时间", total="总计", range_from="从", range_to="到",
    rvTight="紧凑", rvSmall="小房间", rvMedium="中型厅堂", rvLarge="大型厅堂", dynComp="压缩器释放时间", dynSide="侧链闪避", dynGate="噪声门保持时间",
    copiedMs="已复制 {v}", click_copy="点击任意数值即可复制。", space_tap="按空格键也可以敲速度。",
)
L["tuning"] = dict(
    root_l="调性", mode_l="调式", minor="小调", major="大调", a4="标准音 A4 (Hz)", vol="参考音音量", note="音名", freq="频率", role="作用",
    root="根音", fifth="五音", third="三音", h_chart="这个调性里的低音", h_conv="Hz 转音名", hz="频率 (Hz)", inTune="音准正好", cents="音分",
    warn="参考音是超低频段的纯正弦波：请先把音量调低，尤其是用耳机的时候。",
)
L["streaming"] = dict(
    i="综合响度 (LUFS)", tp="真峰值 (dBTP)", th_platform="平台", th_ref="参考响度", th_gain="增益", th_out="实际播放响度", th_peak="处理后峰值", th_note="说明",
    sDown="在 Spotify 上，这版母带会比你做出来的低 {g} dB。", sUp="在 Spotify 上，这版母带大约可以被提升 {g} dB。", sOn="在 Spotify 上，这版母带会按你做出来的电平播放。",
    tpOver="真峰值高于 −0.1 dBTP：有损编码会造成削波。请降低限制器的输出上限。",
    tpEdge="真峰值已到边缘：用一款合格的真峰值限制器，−0.3 到 −0.2 dBTP 是安全的上限。",
    tpLow="真峰值远低于 −1 dBTP：还有电平没有用上。", tpOk="真峰值在安全范围内。", measure="或者测量一个文件",
)
L["camelot"] = dict(
    pick="调性", minor="小调", major="大调", th_code="编号", th_key="调性", th_move="走法", k_same="同一个调", k_adj="走一步：最稳妥的衔接",
    k_rel="关系大调或小调：换一种情绪", k_boost="向上两步：能量提升", k_semi="升半音：戏剧性的抬升",
)
L["royalties"] = dict(
    th_platform="平台", th_rate="每 1,000 次播放 ($)", th_streams="播放量", th_earn="估算", share="发行商或唱片公司的分成 (%)",
    single="这是单曲最近 12 个月的播放量（按 Spotify 的 1,000 次播放门槛计算）",
    total="总播放量", gross="版税总额", yours="你的部分", avg="每 1,000 次平均", perStream="每次播放", target="目标 ($)", needSpotify="只算 Spotify",
    needMix="按你的平台比例", streamsUnit="次播放", threshold="一首曲目 12 个月内在 Spotify 的播放量不足 1,000 次时，不会获得 Spotify 的录音版税。",
    reset="100,000 次播放的典型分布", clearBtn="清空", summary="{s} 次播放大约带来 {g} 的录音版税：扣除 {p}% 的分成后，你得到 {y}。",
    summaryAll="{s} 次播放大约带来 {g} 的录音版税。", h_target="达到目标需要多少播放量", h_table="各平台的播放量与单价",
)
L["filesize"] = dict(
    dec=".", fmt="格式", pcm="WAV / AIFF（未压缩）", flac="FLAC（无损）", mp3="MP3", aac="AAC / M4A", sr="采样率", bits="位深", f32="32 bit 浮点",
    ch="声道", mono="单声道", stereo="立体声", s51="5.1", s71="7.1", br="比特率", dur="时长", min="分", sec="秒", size="文件大小", bitrate="比特率", perMin="每分钟",
    win="Windows 显示为 {v}", flacRange="FLAC 通常在 {a} 到 {b} 之间，取决于素材。",
    over4="超过了标准 WAV 文件 4 GB 的上限：请使用 RF64 或 BWF64，或者把文件拆分。", h_cmp="同样时长在其他格式下的大小", th_fmt="格式", th_size="大小",
    th_br="比特率", h_fit="能装下多少", space="空间 (GB)", fits="这种格式可以存放 {m} 的音频。", cd="音频 CD：16 bit / 44.1 kHz 下 74 到 80 分钟，约 700 MB。", bit="bit",
)
L["tone"] = dict(
    wave="波形", sine="正弦波", triangle="三角波", square="方波", sawtooth="锯齿波", pink="粉红噪声", white="白噪声", freq="频率 (Hz)", level="电平",
    chan="声道", ch_l="左", ch_both="双声道", ch_r="右", presets="常用频率", stop="停止", oct_down="降一个八度", oct_up="升一个八度",
    r_note="最接近的音", r_period="周期", r_wave="在空气中的波长", inTune="音准正好", cents="音分", h_sweep="扫频", sw_from="起始 (Hz)", sw_to="结束 (Hz)",
    sw_dur="时长（秒）", sw_start="开始扫频", sw_stop="停止扫频", sw_now="扫频：当前 {f}",
    warn="请先从小音量开始，尤其是用耳机的时候。纯音和噪声在大音量下容易让人疲劳，过低或过高的频率还可能损坏音箱。",
    sw_idle="扫频按对数方式经过各个频率，所以每个八度用的时间相同。",
    noise_note="噪声没有音高：频率和扫频只对四种波形有效。", space="按空格键播放和停止。", notes=NOTES,
)
L["speakers"] = dict(
    dec=".", vol="测试音量", warn="先从小音量开始，再慢慢调大。一旦音箱出现杂音或失真，请立刻停止。",
    h_lr="1. 左右声道",
    lr_text="每个按钮会播放三段短促的粉红噪声。“左”应该只从左边的音箱或耳机单元发出，“右”只从右边发出，“双声道”则应该准确地出现在正中间。",
    left="左", both="双声道", right="右", h_pol="2. 极性",
    pol_text="同相时，噪声集中在正中间的一个点上，低频饱满。反相时，声音变得又宽又空，在音箱上低频还会变薄。如果情况正好相反，说明有一只音箱的正负极接反了。",
    in_phase="同相", out_phase="反相", h_bass="3. 低频能下潜到多低",
    bass_text="从 100 Hz 开始往下试。在不调大音量的情况下，你还能清楚听到的最低那个音，大致就是系统的下限。如果出现咔嗒声或拍打声，说明音箱已经超出了极限。",
    h_treble="4. 高频能延伸到多高",
    treble_text="从 8 kHz 开始往上试。声音在哪里消失，既取决于音箱，也取决于你的耳朵：听力的上限会随年龄下降，大多数成年人在 12 到 17 kHz 之间。",
    h_sweep="5. 完整扫频",
    sweep_text="用 20 秒以恒定电平从 20 Hz 扫到 20 kHz。留意突然变响的音、凹下去的地方，以及房间里的嗡嗡声和震动声。",
    sweep_start="播放扫频", sweep_name="扫频", stop="停止", now="{what}：当前 {f}", playing="正在播放：{what}", idle="没有声音在播放。",
)
L["metronome"] = dict(
    bpm="速度 (BPM)", start="开始", stop="停止", tap="Tap Tempo", tapMore="继续敲", taps="已敲 {n} 次", beats="每小节拍数", sub="细分", sub1="四分音符", sub2="八分音符",
    sub3="三连音", sub4="十六分音符", accent="第一拍加重音", vol="节拍音量", r_beat="一拍", r_bar="一小节", r_mark="速度术语",
    keys="空格键开始和停止，T 键敲速度。", slower="慢一点", faster="快一点",
)
L["db"] = dict(
    h_ratio="分贝与比值", db="分贝 (dB)", amp="振幅比 (×)", pow="功率比 (×)", ratio_out="振幅为 {a}%，功率为 {p}%。",
    h_sum="电平相加", sum_text="输入每个声源的电平，单位 dB。", src="声源 {n}", add="添加一个声源", remove="删除最后一个", sum_inc="不同的信号",
    sum_inc_note="互不相关：两件乐器、两个噪声源。", sum_coh="完全相同且同相的信号",
    sum_coh_note="同一个信号出现两次：复制的一条音轨，或者两只音箱播放单声道内容。", h_volt="dBu、dBV 与伏特", dbu="dBu", dbv="dBV", volt="伏特 (RMS)",
    pro="+4 dBu，专业线路电平", cons="−10 dBV，民用线路电平", h_dist="电平与距离", l1="第一个距离处的声压级 (dB SPL)", d1="第一个距离 (m)",
    d2="第二个距离 (m)", dist_out="{d} m 处为 {l} dB SPL：{c} dB。",
    dist_note="自由场中的点声源：距离每增加一倍，衰减 6 dB。房间里因为有反射，衰减会小一些。",
)
L["notes"] = dict(
    a4="标准音 A4 (Hz)", acc="变音记号", sharp="升号", flat="降号", vol="参考音音量", h_hz="Hz 转音名", hz="频率 (Hz)", h_note="音名转 Hz", note="音名",
    octave="八度", midi="MIDI 音符编号", inTune="音准正好", cents="音分", r_note="最接近的音", r_freq="频率", r_wave="在空气中的波长", exact="{n} 正好是 {f} Hz。",
    h_chart="从 C0 到 B8 的全部音符",
    chart_note="点击任意频率即可试听，并把它送到换算器里。八度按科学音高记谱法标注：中央 C 是 C4。",
    th_note="音名", sharps=NOTES, flats=FLATS,
)
