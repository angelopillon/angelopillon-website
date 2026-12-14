# -*- coding: utf-8 -*-
"""Instrument faces for the tool cards: one static SVG per tool, drawn like a watch dial.
Thin silver lines on black, one champagne accent. Nothing moves by itself; the cards only react on hover."""
import math
import random

GOLD = "#D4B26A"
INK = "#F5F5F7"
L1 = "rgba(255,255,255,.08)"
L2 = "rgba(255,255,255,.16)"
L3 = "rgba(255,255,255,.34)"
T2 = "#A1A1A6"
T3 = "#6E6E73"

W, H = 360, 200


def _svg(body, label):
    return (f'<svg class="tface" viewBox="0 0 {W} {H}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg" '
            f'font-family="-apple-system, BlinkMacSystemFont, \'SF Pro Text\', \'Helvetica Neue\', sans-serif">{body}</svg>')


COMMA = ("it", "de", "es", "pt")   # languages that write decimals with a comma
SOLFEGE = {"it": ["Do", "Re", "Mi", "Fa", "Sol", "La", "Si"], "es": ["Do", "Re", "Mi", "Fa", "Sol", "La", "Si"], "pt": ["Dó", "Ré", "Mi", "Fá", "Sol", "Lá", "Si"]}


def _n(v, lang, d=1):
    s = f"{v:.{d}f}".replace("-", "−")
    return s.replace(".", ",") if lang in COMMA else s


def _w(lang, en, it, de, es=None, pt=None):
    """One short label in the language of the page. Chinese and Japanese cards keep the English labels."""
    return {"it": it, "de": de, "es": es or en, "pt": pt or en}.get(lang, en)


def meter(lang):
    cx, cy, r = 180, 168, 126
    lo, hi = -30.0, 0.0
    ang = lambda v: math.radians(180 + (v - lo) / (hi - lo) * 180)
    pt = lambda v, rr: (cx + rr * math.cos(ang(v)), cy + rr * math.sin(ang(v)))
    out = []
    # target zone, streaming to club
    a0, a1 = pt(-16, r + 8), pt(-9, r + 8)
    out.append(f'<path class="tf-glow" d="M{a0[0]:.1f} {a0[1]:.1f} A{r+8} {r+8} 0 0 1 {a1[0]:.1f} {a1[1]:.1f}" fill="none" stroke="{GOLD}" stroke-opacity=".55" stroke-width="2.4" stroke-linecap="round"/>')
    for i in range(0, 61):
        v = lo + i * 0.5
        major = i % 12 == 0
        mid = i % 4 == 0
        r0 = r - (13 if major else 8 if mid else 4)
        x0, y0 = pt(v, r0); x1, y1 = pt(v, r)
        out.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{L3 if major else L2}" stroke-width="{1.3 if major else .8}"/>')
        if major:
            tx, ty = pt(v, r - 26)
            out.append(f'<text x="{tx:.1f}" y="{ty + 3.5:.1f}" text-anchor="middle" font-size="10" fill="{T3}">{_n(v, lang, 0) if v else "0"}</text>')
    # pointer on the bezel, like the hand of a dial: it never crosses the readout
    px0, py0 = pt(-14, r - 30); px1, py1 = pt(-14, r + 4)
    out.append(f'<g class="tf-needle" style="transform-origin:{cx}px {cy}px"><line x1="{px0:.1f}" y1="{py0:.1f}" x2="{px1:.1f}" y2="{py1:.1f}" stroke="{GOLD}" stroke-width="2.4" stroke-linecap="round"/>'
               f'<circle cx="{px0:.1f}" cy="{py0:.1f}" r="2.6" fill="{GOLD}"/></g>')
    out.append(f'<text x="{cx}" y="{cy - 22}" text-anchor="middle" font-size="36" font-weight="300" letter-spacing="-1" fill="{INK}">{_n(-14.0, lang)}</text>')
    out.append(f'<text x="{cx}" y="{cy - 4}" text-anchor="middle" font-size="9.5" letter-spacing="1.6" fill="{T2}">LUFS · INT</text>')
    return _svg("".join(out), "LUFS meter")


def stereo(lang):
    cx, cy, s = 180, 92, 74
    out = [f'<path d="M{cx} {cy - s} L{cx + s} {cy} L{cx} {cy + s} L{cx - s} {cy} Z" fill="none" stroke="{L2}" stroke-width="1"/>',
           f'<line x1="{cx}" y1="{cy - s - 6}" x2="{cx}" y2="{cy + s + 6}" stroke="{L1}"/>',
           f'<line x1="{cx - s - 6}" y1="{cy}" x2="{cx + s + 6}" y2="{cy}" stroke="{L1}"/>',
           f'<line x1="{cx - s/2}" y1="{cy - s/2}" x2="{cx + s/2}" y2="{cy + s/2}" stroke="{L1}"/>',
           f'<line x1="{cx + s/2}" y1="{cy - s/2}" x2="{cx - s/2}" y2="{cy + s/2}" stroke="{L1}"/>']
    for t, x, y in (("M", cx, cy - s - 10), ("L", cx - s/2 - 10, cy - s/2 - 4), ("R", cx + s/2 + 10, cy - s/2 - 4)):
        out.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="9.5" letter-spacing="1" fill="{T3}">{t}</text>')
    rnd = random.Random(7)
    dots = []
    for _ in range(420):
        m = rnd.gauss(0, 0.34); sd = rnd.gauss(0, 0.09)
        x = cx + sd * s; y = cy - m * s
        if abs(x - cx) + abs(y - cy) < s - 2:
            dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r=".9"/>')
    out.append(f'<g class="tf-glow" fill="{INK}" fill-opacity=".55">{"".join(dots)}</g>')
    # correlation bar
    y = 184; x0, x1 = 90, 270
    out.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{L2}" stroke-width="2" stroke-linecap="round"/>')
    for v in (-1, 0, 1):
        x = x0 + (v + 1) / 2 * (x1 - x0)
        out.append(f'<line x1="{x}" y1="{y - 4}" x2="{x}" y2="{y + 4}" stroke="{L3}"/>')
    xm = x0 + (0.82 + 1) / 2 * (x1 - x0)
    out.append(f'<line x1="{(x0 + x1)/2}" y1="{y}" x2="{xm:.1f}" y2="{y}" stroke="{GOLD}" stroke-width="2" stroke-linecap="round"/>')
    out.append(f'<circle cx="{xm:.1f}" cy="{y}" r="3.6" fill="{GOLD}"/>')
    out.append(f'<text x="{x0 - 10}" y="{y + 3.5}" text-anchor="end" font-size="9.5" fill="{T3}">−1</text><text x="{x1 + 10}" y="{y + 3.5}" font-size="9.5" fill="{T3}">+1</text>')
    out.append(f'<text x="{cx + s + 24}" y="{cy + 4}" font-size="22" font-weight="300" fill="{INK}">{_n(0.82, lang, 2).replace("0,", "+0,").replace("0.", "+0.")}</text>')
    out.append(f'<text x="{cx + s + 24}" y="{cy + 20}" font-size="9" letter-spacing="1.4" fill="{T2}">{_w(lang, "CORR", "CORR", "KORR")}</text>')
    return _svg("".join(out), "Stereo and phase analyzer")


def _wave(x0, y, w, amp, seed, n=58):
    rnd = random.Random(seed)
    bw = w / n
    out = []
    for i in range(n):
        env = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(i / n * math.pi * 3.2 + seed)) ** 1.4
        h = max(2, amp * env * (0.55 + 0.45 * rnd.random()))
        out.append(f'<rect x="{x0 + i * bw:.1f}" y="{y - h/2:.1f}" width="{bw * .55:.1f}" height="{h:.1f}" rx="1"/>')
    return "".join(out)


def ab(lang):
    out = [f'<text x="40" y="62" font-size="11" font-weight="600" fill="{T3}">A</text>',
           f'<g fill="{L3}">{_wave(58, 58, 262, 44, 2)}</g>',
           f'<text x="40" y="130" font-size="11" font-weight="600" fill="{GOLD}">B</text>',
           f'<g class="tf-glow" fill="{INK}" fill-opacity=".85">{_wave(58, 126, 262, 50, 5)}</g>',
           f'<line x1="200" y1="22" x2="200" y2="160" stroke="{GOLD}" stroke-width="1.2"/>',
           f'<circle cx="200" cy="22" r="3" fill="{GOLD}"/>']
    # segmented switch
    out.append(f'<rect x="122" y="168" width="116" height="24" rx="12" fill="none" stroke="{L2}"/>')
    out.append(f'<rect x="181" y="171" width="54" height="18" rx="9" fill="{GOLD}"/>')
    out.append(f'<text x="151" y="184" text-anchor="middle" font-size="10.5" fill="{T2}">A</text>')
    out.append(f'<text x="208" y="184" text-anchor="middle" font-size="10.5" font-weight="600" fill="#0B0B0C">B {_n(-1.6, lang)}</text>')
    return _svg("".join(out), "A/B reference player")


def delay(lang):
    x0, x1, base = 34, 326, 150
    beat = (x1 - x0) / 4
    out = []
    for i in range(17):
        x = x0 + i * beat / 4
        strong = i % 4 == 0
        out.append(f'<line x1="{x:.1f}" y1="{base + 6}" x2="{x:.1f}" y2="{base + (16 if strong else 10)}" stroke="{L3 if strong else L2}"/>')
        if strong and i < 16:
            out.append(f'<text x="{x + 4:.1f}" y="{base + 26}" font-size="9" fill="{T3}">{i // 4 + 1}</text>')
    out.append(f'<line x1="{x0}" y1="{base}" x2="{x1}" y2="{base}" stroke="{L2}"/>')
    step = beat * 0.75  # dotted eighth
    for k in range(6):
        x = x0 + 6 + k * step
        if x > x1 - 4:
            break
        h = 104 * (0.62 ** k)
        col = GOLD if k == 0 else INK
        op = 1 if k == 0 else 0.75 - k * 0.1
        out.append(f'<rect class="{"tf-glow" if k else ""}" x="{x - 3:.1f}" y="{base - h:.1f}" width="6" height="{h:.1f}" rx="3" fill="{col}" fill-opacity="{op:.2f}"/>')
        if k:
            out.append(f'<path d="M{x - step + 9:.1f} {base - 104 * 0.62 ** (k - 1) - 6:.1f} Q{x - step / 2:.1f} {base - 104 * 0.62 ** (k - 1) - 22:.1f} {x - 4:.1f} {base - h - 6:.1f}" fill="none" stroke="{L2}" stroke-dasharray="2 3"/>')
    out.append(f'<text x="{x1}" y="40" text-anchor="end" font-size="26" font-weight="300" fill="{INK}">484 ms</text>')
    out.append(f'<text x="{x1}" y="57" text-anchor="end" font-size="9" letter-spacing="1.4" fill="{T2}">124 BPM · 1/4</text>')
    out.append(f'<text x="{x1}" y="74" text-anchor="end" font-size="9" letter-spacing="1.4" fill="{T3}">{_w(lang, "DOTTED 1/8", "PUNTATA 1/8", "PUNKTIERT 1/8", es="1/8 CON PUNTILLO", pt="1/8 PONTUADA")} · 363 ms</text>')
    return _svg("".join(out), "Delay calculator")


def tuning(lang):
    out = []
    # sine across, one long low cycle with a smaller overtone
    pts = []
    for i in range(0, 293):
        x = 34 + i
        y = 90 - 28 * math.sin(i / 292 * math.pi * 4) * math.exp(-i / 520)
        pts.append(f"{x:.1f},{y:.1f}")
    out.append(f'<line x1="34" y1="90" x2="326" y2="90" stroke="{L1}"/>')
    out.append(f'<polyline class="tf-glow" points="{" ".join(pts)}" fill="none" stroke="{INK}" stroke-opacity=".85" stroke-width="1.6"/>')
    # one octave of keys, C1 to B1, F lit
    kx, ky, kw, kh = 54, 126, 252 / 7, 58
    names = SOLFEGE.get(lang, ["C", "D", "E", "F", "G", "A", "B"])
    for i in range(7):
        x = kx + i * kw
        lit = i == 3
        out.append(f'<rect x="{x + 1:.1f}" y="{ky}" width="{kw - 2:.1f}" height="{kh}" rx="4" fill="{GOLD if lit else "#1D1D1F"}" stroke="{L2 if not lit else GOLD}"/>')
        out.append(f'<text x="{x + kw/2:.1f}" y="{ky + kh - 9}" text-anchor="middle" font-size="9" fill="{"#0B0B0C" if lit else T3}">{names[i]}1</text>')
    for i in (0, 1, 3, 4, 5):
        x = kx + (i + 1) * kw - kw * 0.3
        out.append(f'<rect x="{x:.1f}" y="{ky}" width="{kw * .6:.1f}" height="{kh * .56:.1f}" rx="3" fill="#000" stroke="{L2}"/>')
    out.append(f'<text x="326" y="30" text-anchor="end" font-size="24" font-weight="300" fill="{INK}">{_n(43.7, lang)} Hz</text>')
    out.append(f'<text x="326" y="46" text-anchor="end" font-size="9" letter-spacing="1.4" fill="{T2}">{_w(lang, "F1 · ROOT", "FA1 · FONDAMENTALE", "F1 · GRUNDTON", es="FA1 · FUNDAMENTAL", pt="FÁ1 · FUNDAMENTAL")}</text>')
    return _svg("".join(out), "Kick and 808 tuning")


def streaming(lang):
    rows = [("Spotify", -4.9), ("Apple Music", -6.9), ("YouTube", -4.9), ("Tidal", -4.9), ("Amazon", -4.9), ("Deezer", -5.9)]
    x0, zero, y0, step = 30, 300, 26, 25
    scale = 22
    out = [f'<line x1="{zero}" y1="{y0 - 14}" x2="{zero}" y2="{y0 + step * 6 - 6}" stroke="{L3}"/>',
           f'<text x="{zero}" y="{y0 + step * 6 + 8}" text-anchor="middle" font-size="9" fill="{T3}">0 dB</text>']
    for k in (-2, -4, -6, -8):
        x = zero + k * scale / 2 * 1
        out.append(f'<line x1="{x}" y1="{y0 - 14}" x2="{x}" y2="{y0 + step * 6 - 6}" stroke="{L1}" stroke-dasharray="2 4"/>')
    for i, (n, g) in enumerate(rows):
        y = y0 + i * step
        w = -g * scale / 2
        col = GOLD if i == 0 else INK
        op = 1 if i == 0 else .62
        out.append(f'<text x="{x0}" y="{y + 4}" font-size="11" fill="{INK if i == 0 else T2}">{n}</text>')
        out.append(f'<rect class="{"" if i == 0 else "tf-glow"}" x="{zero - w:.1f}" y="{y - 5}" width="{w:.1f}" height="10" rx="5" fill="{col}" fill-opacity="{op}"/>')
        out.append(f'<text x="{zero - w - 8:.1f}" y="{y + 4}" text-anchor="end" font-size="10" fill="{GOLD if i == 0 else T3}">{_n(g, lang)}</text>')
    return _svg("".join(out), "Streaming loudness preview")


def camelot(lang):
    cx, cy = 180, 100
    ro, rm, ri = 92, 64, 38
    lit = {("A", 8): GOLD, ("A", 7): INK, ("A", 9): INK, ("B", 8): INK}

    def seg(r0, r1, i):
        a0 = math.radians(-90 - 15 + i * 30 + 1.2); a1 = math.radians(-90 + 15 + i * 30 - 1.2)
        p = lambda r, a: (cx + r * math.cos(a), cy + r * math.sin(a))
        (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p(r1, a0), p(r1, a1), p(r0, a1), p(r0, a0)
        return f"M{x0:.1f} {y0:.1f} A{r1} {r1} 0 0 1 {x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f} A{r0} {r0} 0 0 0 {x3:.1f} {y3:.1f}Z"

    out = []
    for ring, (r0, r1) in (("B", (rm, ro)), ("A", (ri, rm - 2))):
        for i in range(12):
            num = i + 1
            c = lit.get((ring, num))
            fill = c if c else "#1D1D1F"
            op = 1 if c == GOLD else (.22 if c else 1)
            out.append(f'<path class="{"tf-glow" if c == INK else ""}" d="{seg(r0, r1, (num - 1) % 12)}" fill="{fill}" fill-opacity="{op}" stroke="{L1}"/>')
            a = math.radians(-90 + (num - 1) * 30)
            rr = (r0 + r1) / 2
            tc = "#0B0B0C" if c == GOLD else (INK if c else T3)
            out.append(f'<text x="{cx + rr * math.cos(a):.1f}" y="{cy + rr * math.sin(a) + 3.5:.1f}" text-anchor="middle" font-size="{9.5 if ring == "B" else 8.5}" font-weight="{600 if c else 400}" fill="{tc}">{num}{ring}</text>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{ri - 4}" fill="#000" stroke="{L2}"/>')
    out.append(f'<text x="{cx}" y="{cy + 2}" text-anchor="middle" font-size="14" font-weight="500" fill="{GOLD}">8A</text>')
    out.append(f'<text x="{cx}" y="{cy + 15}" text-anchor="middle" font-size="7.5" letter-spacing="1" fill="{T2}">{_w(lang, "A MIN", "LA MIN", "A-MOLL", es="LA MENOR", pt="LÁ MENOR")}</text>')
    return _svg("".join(out), "Camelot wheel")


def keybpm(lang):
    cx, cy, ro, ri = 104, 100, 78, 52
    out = []
    for i in range(12):
        a0 = math.radians(-90 - 15 + i * 30 + 2); a1 = math.radians(-90 + 15 + i * 30 - 2)
        lit = i == 7  # 8A at the eight o'clock... position of code 8
        p = lambda r, a: (cx + r * math.cos(a), cy + r * math.sin(a))
        (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p(ro, a0), p(ro, a1), p(ri, a1), p(ri, a0)
        out.append(f'<path class="{"" if lit else "tf-glow"}" d="M{x0:.1f} {y0:.1f} A{ro} {ro} 0 0 1 {x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f} A{ri} {ri} 0 0 0 {x3:.1f} {y3:.1f}Z" '
                   f'fill="{GOLD if lit else "#1D1D1F"}" fill-opacity="{1 if lit else 1}" stroke="{L1}"/>')
        a = math.radians(-90 + i * 30); rr = (ro + ri) / 2
        out.append(f'<text x="{cx + rr * math.cos(a):.1f}" y="{cy + rr * math.sin(a) + 3.2:.1f}" text-anchor="middle" font-size="8.5" font-weight="{600 if lit else 400}" fill="{"#0B0B0C" if lit else T3}">{i + 1}A</text>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{ri - 6}" fill="#000" stroke="{L2}"/>')
    out.append(f'<text x="{cx}" y="{cy + 3}" text-anchor="middle" font-size="17" font-weight="500" fill="{GOLD}">8A</text>')
    out.append(f'<text x="{cx}" y="{cy + 17}" text-anchor="middle" font-size="7.5" letter-spacing="1" fill="{T2}">{_w(lang, "A MIN", "LA MIN", "A-MOLL", es="LA MENOR", pt="LÁ MENOR")}</text>')
    x0 = 214
    out.append(f'<text x="{x0}" y="92" font-size="44" font-weight="300" letter-spacing="-1" fill="{INK}">{_n(124.0, lang)}</text>')
    out.append(f'<text x="{x0 + 2}" y="112" font-size="9.5" letter-spacing="1.6" fill="{T2}">BPM</text>')
    for k in range(4):
        out.append(f'<circle class="{"" if k == 0 else "tf-glow"}" cx="{x0 + 8 + k * 28}" cy="140" r="{5 if k == 0 else 4}" fill="{GOLD if k == 0 else INK}" fill-opacity="{1 if k == 0 else .45}"/>')
    out.append(f'<line x1="{x0}" y1="158" x2="{x0 + 100}" y2="158" stroke="{L2}"/>')
    return _svg("".join(out), "Key and BPM finder")


def royalties(lang):
    rows = [("Amazon Music", 8.8), ("Tidal", 6.8), ("Apple Music", 6.2), ("YouTube Music", 4.8), ("Deezer", 4.8), ("Spotify", 3.0)]
    x0, bar0, y0, step, scale = 30, 132, 34, 22, 15.5
    out = []
    for i, (n, v) in enumerate(rows):
        y = y0 + i * step
        top = i == 0
        out.append(f'<text x="{x0}" y="{y + 4}" font-size="10.5" fill="{INK if n == "Spotify" else T2}">{n}</text>')
        out.append(f'<rect class="{"" if n == "Spotify" else "tf-glow"}" x="{bar0}" y="{y - 4.5}" width="{v * scale:.1f}" height="9" rx="4.5" fill="{GOLD if n == "Spotify" else INK}" fill-opacity="{1 if n == "Spotify" else .5}"/>')
        out.append(f'<text x="{bar0 + v * scale + 8:.1f}" y="{y + 3.5}" font-size="9.5" fill="{GOLD if n == "Spotify" else T3}">${_n(v, lang, 2)}</text>')
    out.append(f'<text x="{x0}" y="184" font-size="9" letter-spacing="1.4" fill="{T3}">{_w(lang, "PER 1,000 STREAMS", "PER 1.000 STREAM", "PRO 1.000 STREAMS", es="POR 1.000 STREAMS", pt="POR 1.000 STREAMS")}</text>')
    return _svg("".join(out), "Streaming royalties calculator")


def filesize(lang):
    rows = [("WAV 32f/48", 69.1), ("WAV 24/48", 51.8), ("WAV 16/44.1", 31.8), ("FLAC 24/48", 31.0), ("MP3 320", 7.2), ("AAC 256", 5.8)]
    x0, bar0, y0, step, scale = 30, 126, 32, 23, 2.3
    out = []
    for i, (n, mb) in enumerate(rows):
        y = y0 + i * step
        hi = n == "WAV 24/48"
        label = n.replace("44.1", "44,1") if lang in COMMA else n
        out.append(f'<text x="{x0}" y="{y + 4}" font-size="10.5" fill="{INK if hi else T2}">{label}</text>')
        out.append(f'<rect class="{"" if hi else "tf-glow"}" x="{bar0}" y="{y - 4.5}" width="{mb * scale:.1f}" height="9" rx="4.5" fill="{GOLD if hi else INK}" fill-opacity="{1 if hi else .45}"/>')
        out.append(f'<text x="{bar0 + mb * scale + 8:.1f}" y="{y + 3.5}" font-size="9.5" fill="{GOLD if hi else T3}">{_n(mb, lang)} MB</text>')
    out.append(f'<text x="{x0}" y="184" font-size="9" letter-spacing="1.4" fill="{T3}">{"STEREO · 3:00" }</text>')
    return _svg("".join(out), "Audio file size calculator")


def tone(lang):
    x0, x1, mid, amp = 34, 326, 96, 34
    out = [f'<line x1="{x0}" y1="{mid}" x2="{x1}" y2="{mid}" stroke="{L1}"/>']
    cycles = 3.5
    pts = [f"{x0 + i:.1f},{mid - amp * math.sin(i / (x1 - x0) * math.pi * 2 * cycles):.1f}" for i in range(0, x1 - x0 + 1)]
    out.append(f'<polyline class="tf-glow" points="{" ".join(pts)}" fill="none" stroke="{INK}" stroke-opacity=".85" stroke-width="1.6"/>')
    # one period, marked in gold under the first cycle
    per = (x1 - x0) / cycles
    out.append(f'<path d="M{x0} {mid + amp + 12} v6 h{per:.1f} v-6" fill="none" stroke="{GOLD}" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>')
    out.append(f'<text x="{x0 + per / 2:.1f}" y="{mid + amp + 31}" text-anchor="middle" font-size="9" letter-spacing="1" fill="{GOLD}">{_n(2.27, lang, 2)} ms</text>')
    out.append(f'<circle cx="{x0 + per / 4:.1f}" cy="{mid - amp}" r="3.2" fill="{GOLD}"/>')
    # frequency scale, logarithmic, 20 Hz to 20 kHz
    y = 176
    fx = lambda f: x0 + math.log10(f / 20) / 3 * (x1 - x0)
    out.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{L2}"/>')
    for f, lab in ((20, "20"), (100, "100"), (1000, "1k"), (10000, "10k"), (20000, "20k")):
        out.append(f'<line x1="{fx(f):.1f}" y1="{y - 4}" x2="{fx(f):.1f}" y2="{y + 4}" stroke="{L3}"/>')
        out.append(f'<text x="{fx(f):.1f}" y="{y + 16}" text-anchor="middle" font-size="9" fill="{T3}">{lab}</text>')
    for f in (30, 40, 50, 60, 70, 80, 90, 200, 300, 400, 500, 600, 700, 800, 900, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000):
        out.append(f'<line x1="{fx(f):.1f}" y1="{y - 2}" x2="{fx(f):.1f}" y2="{y + 2}" stroke="{L1}"/>')
    out.append(f'<circle cx="{fx(440):.1f}" cy="{y}" r="3.6" fill="{GOLD}"/>')
    out.append(f'<text x="{x1}" y="30" text-anchor="end" font-size="26" font-weight="300" fill="{INK}">440 Hz</text>')
    out.append(f'<text x="{x1}" y="46" text-anchor="end" font-size="9" letter-spacing="1.4" fill="{T2}">{_w(lang, "A4 · SINE", "LA4 · SINUSOIDE", "A4 · SINUS", es="LA4 · SENOIDAL", pt="LÁ4 · SENOIDAL")}</text>')
    return _svg("".join(out), "Tone generator")


def speakers(lang):
    out = []

    def cab(x, lit):
        col = GOLD if lit else L3
        o = [f'<rect x="{x}" y="34" width="68" height="118" rx="10" fill="#0E0E10" stroke="{L2}"/>',
             f'<circle cx="{x + 34}" cy="66" r="9" fill="none" stroke="{col}" stroke-width="1.2"/>', f'<circle cx="{x + 34}" cy="66" r="2.4" fill="{col}"/>',
             f'<circle cx="{x + 34}" cy="114" r="23" fill="none" stroke="{col}" stroke-width="1.4"/>', f'<circle cx="{x + 34}" cy="114" r="13" fill="none" stroke="{L2}"/>',
             f'<circle cx="{x + 34}" cy="114" r="4" fill="{col}"/>']
        return "".join(o)

    out.append(cab(40, True))
    out.append(cab(252, False))
    # sound leaving the left speaker towards the listener; the right one is quiet
    for i, r in enumerate((16, 30, 44)):
        a0, a1 = math.radians(-38), math.radians(38)
        cx, cy = 116, 94
        p0 = (cx + r * math.cos(a0), cy + r * math.sin(a0)); p1 = (cx + r * math.cos(a1), cy + r * math.sin(a1))
        out.append(f'<path class="tf-glow" d="M{p0[0]:.1f} {p0[1]:.1f} A{r} {r} 0 0 1 {p1[0]:.1f} {p1[1]:.1f}" fill="none" stroke="{GOLD}" stroke-opacity="{.95 - i * .28:.2f}" stroke-width="1.6" stroke-linecap="round"/>')
        cx2 = 244
        q0 = (cx2 - r * math.cos(a0), cy + r * math.sin(a0)); q1 = (cx2 - r * math.cos(a1), cy + r * math.sin(a1))
        out.append(f'<path d="M{q0[0]:.1f} {q0[1]:.1f} A{r} {r} 0 0 0 {q1[0]:.1f} {q1[1]:.1f}" fill="none" stroke="{L1}" stroke-width="1.4" stroke-linecap="round"/>')
    out.append(f'<line x1="180" y1="52" x2="180" y2="136" stroke="{L1}" stroke-dasharray="2 4"/>')
    out.append(f'<text x="74" y="176" text-anchor="middle" font-size="12" font-weight="600" fill="{GOLD}">L</text>')
    out.append(f'<text x="286" y="176" text-anchor="middle" font-size="12" font-weight="600" fill="{T3}">R</text>')
    out.append(f'<text x="180" y="176" text-anchor="middle" font-size="9" letter-spacing="1.4" fill="{T2}">{_w(lang, "LEFT · RIGHT · PHASE", "SINISTRA · DESTRA · FASE", "LINKS · RECHTS · PHASE", es="IZQUIERDA · DERECHA · FASE", pt="ESQUERDA · DIREITA · FASE")}</text>')
    return _svg("".join(out), "Speaker and headphone test")


def metronome(lang):
    # the body of a mechanical metronome, with the pendulum leaning and the weight in gold
    bx, top, base = 96, 26, 172
    out = [f'<path d="M{bx - 22} {top} L{bx + 22} {top} L{bx + 50} {base} L{bx - 50} {base} Z" fill="#0E0E10" stroke="{L2}" stroke-linejoin="round"/>',
           f'<line x1="{bx - 44}" y1="{base - 22}" x2="{bx + 44}" y2="{base - 22}" stroke="{L1}"/>']
    for i in range(9):
        y = top + 16 + i * 12
        w = 5 if i % 2 == 0 else 3
        out.append(f'<line x1="{bx - w}" y1="{y}" x2="{bx + w}" y2="{y}" stroke="{L2}"/>')
    px, py = bx, base - 22
    out.append(f'<g class="tf-pend" style="transform-origin:{px}px {py}px"><line x1="{px}" y1="{py}" x2="{px}" y2="{top + 4}" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>'
               f'<rect x="{px - 8}" y="{top + 34}" width="16" height="13" rx="3" fill="{GOLD}"/></g>')
    out.append(f'<circle cx="{px}" cy="{py}" r="3" fill="{INK}"/>')
    x0 = 196
    out.append(f'<text x="{x0}" y="88" font-size="46" font-weight="300" letter-spacing="-1" fill="{INK}">120</text>')
    out.append(f'<text x="{x0 + 2}" y="108" font-size="9.5" letter-spacing="1.6" fill="{T2}">BPM · 4/4</text>')
    for k in range(4):
        h = 30 if k == 0 else 18
        out.append(f'<rect class="{"" if k == 0 else "tf-glow"}" x="{x0 + 2 + k * 30}" y="{160 - h}" width="8" height="{h}" rx="4" fill="{GOLD if k == 0 else INK}" fill-opacity="{1 if k == 0 else .5}"/>')
    out.append(f'<line x1="{x0}" y1="166" x2="{x0 + 104}" y2="166" stroke="{L2}"/>')
    return _svg("".join(out), "Metronome")


def db(lang):
    x0, x1 = 34, 326
    out = [f'<text x="{x0}" y="44" font-size="30" font-weight="300" letter-spacing="-.5" fill="{INK}">{_n(-6.0, lang)} dB</text>',
           f'<text x="{x1}" y="44" text-anchor="end" font-size="13" fill="{T2}">× {_n(0.5, lang, 2)}</text>',
           f'<text x="{x1}" y="60" text-anchor="end" font-size="9" letter-spacing="1.4" fill="{T3}">{_w(lang, "AMPLITUDE", "AMPIEZZA", "AMPLITUDE", es="AMPLITUD")}</text>']
    # the reference level and the level 6 dB below it: half the amplitude
    out.append(f'<rect class="tf-glow" x="{x0}" y="78" width="{x1 - x0}" height="10" rx="5" fill="{INK}" fill-opacity=".42"/>')
    out.append(f'<rect x="{x0}" y="98" width="{(x1 - x0) / 2:.1f}" height="10" rx="5" fill="{GOLD}"/>')
    # dB scale
    y = 150
    sx = lambda v: x0 + (v + 60) / 60 * (x1 - x0)
    out.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{L2}"/>')
    for v in range(-60, 1, 3):
        major = v % 12 == 0
        out.append(f'<line x1="{sx(v):.1f}" y1="{y - (7 if major else 3)}" x2="{sx(v):.1f}" y2="{y}" stroke="{L3 if major else L2}"/>')
        if major:
            out.append(f'<text x="{sx(v):.1f}" y="{y + 16}" text-anchor="middle" font-size="9" fill="{T3}">{_n(v, lang, 0) if v else "0"}</text>')
    out.append(f'<path d="M{sx(-6):.1f} {y - 10} l-4.5 -8 h9 Z" fill="{GOLD}"/>')
    return _svg("".join(out), "dB calculator")


def notes(lang):
    # four octaves of the chart, one cell per note, A4 in gold
    names = [""] * 12
    for pos, name in zip((0, 2, 4, 5, 7, 9, 11), SOLFEGE.get(lang, ["C", "D", "E", "F", "G", "A", "B"])):
        names[pos] = name
    x0, y0, cw, ch, gap = 34, 30, 20.5, 20, 4
    out = []
    for c, nm in enumerate(names):
        if nm:
            out.append(f'<text x="{x0 + c * (cw + gap) + cw / 2:.1f}" y="{y0 - 8}" text-anchor="middle" font-size="8.5" fill="{T3}">{nm}</text>')
    for r, octv in enumerate((5, 4, 3, 2)):
        y = y0 + r * (ch + gap)
        out.append(f'<text x="{x0 - 8}" y="{y + ch / 2 + 3:.1f}" text-anchor="end" font-size="8.5" fill="{T3}">{octv}</text>')
        for c in range(12):
            x = x0 + c * (cw + gap)
            gold = octv == 4 and c == 9
            near = (octv == 4 or c == 9) and not gold
            fill = GOLD if gold else (INK if near else "#1D1D1F")
            op = 1 if gold else (.2 if near else 1)
            out.append(f'<rect class="{"tf-glow" if near else ""}" x="{x:.1f}" y="{y}" width="{cw}" height="{ch}" rx="5" fill="{fill}" fill-opacity="{op}" stroke="{L1}"/>')
    out.append(f'<text x="{x0}" y="166" font-size="24" font-weight="300" fill="{INK}">{_n(440.0, lang)} Hz</text>')
    out.append(f'<text x="{x0}" y="183" font-size="9" letter-spacing="1.4" fill="{T2}">{_w(lang, "A4", "LA4", "A4", es="LA4", pt="LÁ4")} · MIDI 69</text>')
    out.append(f'<text x="326" y="183" text-anchor="end" font-size="9" letter-spacing="1.4" fill="{T3}">{_w(lang, "C0 TO B8", "DO0 – SI8", "C0 BIS B8", es="DO0 – SI8", pt="DÓ0 – SI8")}</text>')
    return _svg("".join(out), "Note frequency chart")


FACES = dict(meter=meter, stereo=stereo, ab=ab, delay=delay, tuning=tuning, streaming=streaming, camelot=camelot, keybpm=keybpm, royalties=royalties, filesize=filesize,
             tone=tone, speakers=speakers, metronome=metronome, db=db, notes=notes)


def face(tool_id, lang):
    return FACES[tool_id](lang if lang in ("it", "de", "es", "pt") else "en")
