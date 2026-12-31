# -*- coding: utf-8 -*-
"""Open Graph images (1200x630) and app icons, drawn with Pillow in the Rack style."""
import math
import os
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "_build" / ".cache"
BG, INK, INK2, VFD = (0, 0, 0), (245, 245, 247), (161, 161, 170), (124, 242, 220)
SPEC = [(77, 107, 255), (139, 77, 255), (255, 61, 165), (255, 106, 43), (255, 194, 75)]
CAPS = {"loudness": (255, 106, 43), "mastering": (255, 194, 75), "mixing": (139, 77, 255), "electronic": (34, 211, 238), "tutorial": (255, 61, 165), "news": (163, 230, 53), "music": (74, 222, 128)}


def spec(t):
    t = max(0.0, min(1.0, t)) * (len(SPEC) - 1)
    i = min(int(t), len(SPEC) - 2)
    f = t - i
    a, b = SPEC[i], SPEC[i + 1]
    return tuple(int(a[k] + (b[k] - a[k]) * f) for k in range(3))


def _glow(W, H, blobs):
    from PIL import ImageFilter
    layer = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(layer)
    for (cx, cy, r, col) in blobs:
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    return layer.filter(ImageFilter.GaussianBlur(radius=110))


def _static(src, name, axes):
    CACHE.mkdir(parents=True, exist_ok=True)
    out = CACHE / f"{name}.ttf"
    if not out.exists():
        f = TTFont(src)
        f.flavor = None
        inst = instancer.instantiateVariableFont(f, axes)
        inst.save(out)
    return str(out)


def fonts():
    mona = ROOT / "assets/fonts/mona-sans-vf.woff2"
    hubot = ROOT / "assets/fonts/hubot-sans-vf.woff2"
    return {
        "display": _static(mona, "mona-108-780", {"wdth": 108, "wght": 780}),
        "title": _static(mona, "mona-104-780", {"wdth": 104, "wght": 780}),
        "label": _static(mona, "mona-100-620", {"wdth": 100, "wght": 620}),
        "read": _static(hubot, "hubot-88-560", {"wdth": 88, "wght": 560}),
    }


def _wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# Chinese and Japanese titles need a font with those characters. The site ships none (pages use the system fonts),
# so the build looks for a bold Noto Sans CJK or a system equivalent, or the file named in OG_CJK_FONT.
CJK_FONTS = ["/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", "/usr/share/fonts/noto-cjk/NotoSansCJK-Bold.ttc",
             "/System/Library/Fonts/PingFang.ttc", "/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc", "C:/Windows/Fonts/msyhbd.ttc", "C:/Windows/Fonts/YuGothB.ttc"]
CJK_FACE = {"zh": (" SC", "PingFang SC", "YaHei"), "ja": (" JP", "Hiragino", "Yu Gothic")}
NO_LINE_START = "、。，．・：；！？）］｝」』】〉》ー々ぁぃぅぇぉっゃゅょァィゥェォッャュョ％"


def cjk_font(lang):
    """Path and face index of a bold font for Chinese or Japanese text, or None when this machine has none."""
    if lang not in CJK_FACE:
        return None
    for f in [os.environ.get("OG_CJK_FONT")] + CJK_FONTS:
        if not f or not Path(f).exists():
            continue
        if not f.lower().endswith(".ttc"):
            return f, 0
        from fontTools.ttLib import TTCollection
        names = [(x["name"].getDebugName(1) or "") for x in TTCollection(f, lazy=True).fonts]
        for i, n in enumerate(names):
            if any(tag.strip() and (n.endswith(tag) or tag.strip() in n) for tag in CJK_FACE[lang]):
                return f, i
        return f, 0
    return None


def _wrap_cjk(draw, text, font, width):
    """Chinese and Japanese break between any two characters; Latin words, numbers and katakana words stay whole."""
    lines, cur = [], ""
    for tok in re.findall(r"[!-\u024f]+|[\u30a1-\u30ff]+|\s+|.", text):
        if tok.isspace():
            cur += " " if cur else ""
            continue
        if not cur.strip() or draw.textlength((cur + tok).rstrip(), font=font) <= width or tok in NO_LINE_START:
            cur += tok
        else:
            lines.append(cur.rstrip())
            cur = tok
    if cur.strip():
        lines.append(cur.rstrip())
    return lines


# Share pictures, "Nero e oro" (December 2026): black, the title in the wide cut of the site, and on the right the object the page is about,
# taken from the same renders as the pages. Every picture is a palette PNG, so six hundred of them stay light.
ART = {"news": "stage/oro.webp", "music": "gear/keys-1400.webp", "loudness": "macro/feedback-1600.webp", "mastering": "macro/master-1600.webp", "mixing": "macro/mix-1600.webp",
       "electronic": "macro/stem-1600.webp", "tutorial": "macro/stem-1600.webp"}
GOLD, IVORY, SAND = (227, 203, 152), (246, 242, 234), (151, 145, 133)


def _tracked(d, xy, text, font, fill, track=0.0):
    """Text with tracking (a share of the size), kerning kept."""
    x, y = xy
    t = track * font.size
    for i, ch in enumerate(text):
        d.text((x, y), ch, font=font, fill=fill, anchor="ls")
        x += (font.getlength(text[i:i + 2]) - font.getlength(text[i + 1:i + 2]) if i + 1 < len(text) else font.getlength(ch)) + t
    return x


def _width(text, font, track=0.0):
    return font.getlength(text) + track * font.size * max(0, len(text) - 1)


def og_image(path, title, kicker="", cat=None, readout="angelopillon.com", lang=None, fallback=None, art=None):
    F = {"title": _static(ROOT / "assets/fonts/mona-sans-vf.woff2", "mona-118-500", {"wdth": 118, "wght": 500}), "text": _static(ROOT / "assets/fonts/mona-sans-vf.woff2", "mona-104-480", {"wdth": 104, "wght": 480}),
         "name": _static(ROOT / "assets/fonts/mona-sans-vf.woff2", "mona-112-580", {"wdth": 112, "wght": 580})}
    cjk = cjk_font(lang)
    if lang in CJK_FACE and not cjk and fallback:
        # no font for these characters here: the picture carries the English title instead of empty boxes
        title, kicker, readout = fallback
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), (0, 0, 0))
    src = art or ART.get(cat, "stage/oro.webp")
    pic = Image.open(ROOT / "assets/img" / src).convert("RGB")
    if src.startswith("stage/"):
        pw = 1240
        pic = pic.resize((pw, round(pic.height * pw / pic.width)), Image.LANCZOS)
        im.paste(pic, (925 - pw // 2, 300 - pic.height // 2))
    else:
        ph = 660
        pic = pic.resize((round(pic.width * ph / pic.height), ph), Image.LANCZOS)
        pic = pic.point([min(255, round(v * 1.08)) for v in range(256)] * 3)
        # the machine stays on the right, the words on the left: nothing is written over it
        im.paste(pic, (590 if any(k in src for k in ("/mix-", "/master-", "/feedback-")) else 556 if "/rap-" in src else W - pic.width + 40, -10))
    # the picture comes out of the dark
    fade = Image.new("L", (W, 1))
    x0, x1, k = (430, 640, 1.35) if src.startswith("stage/") else (600, 840, .95)
    fade.putdata([255 if x <= x0 else 0 if x >= x1 else round(255 * (1 - (x - x0) / (x1 - x0)) ** k) for x in range(W)])
    im.paste((0, 0, 0), (0, 0), fade.resize((W, H)))
    d = ImageDraw.Draw(im)
    import brand
    mw = brand.draw_mark(im, 70, 58, 34, GOLD)
    _tracked(d, (70 + mw + 16, 85), "Angelo Pillon", ImageFont.truetype(F["name"], 30), IVORY, -.03)
    tr = 0 if cjk else -.048
    box = 640 if src.startswith("stage/") else 536 if re.search(r"macro/(afro|house|techno|pop|rap|rock|blues|gospel)-", src) else 600   # the pictures of the genres fill their side
    def wrap(f, width):
        if cjk:
            return _wrap_cjk(d, title, f, width)
        out, cur = [], ""
        for w in title.split():
            t = (cur + " " + w).strip()
            if _width(t, f, tr) <= width or not cur:
                cur = t
            else:
                out.append(cur)
                cur = w
        return out + [cur]

    for size in range(88, 38, -2):
        f = ImageFont.truetype(cjk[0], int(size * .84), index=cjk[1]) if cjk else ImageFont.truetype(F["title"], size)
        lines = wrap(f, box)
        lh = size * (1.12 if cjk else 1.03)
        if len(lines) * lh <= 372 and max(_width(x, f, tr) for x in lines) <= box and len(lines) <= 6:
            break
    # the same number of lines, as even as they can be: no single word left alone on a line
    lo, hi = 0, box
    while hi - lo > 4:
        mid = (lo + hi) / 2
        even = wrap(f, mid)
        if len(even) <= len(lines) and max(_width(x, f, tr) for x in even) <= mid + 1:
            hi = mid
        else:
            lo = mid
    lines = wrap(f, hi)
    y = 132 + (400 - len(lines) * lh) / 2 + size * .76
    for i, ln in enumerate(lines):
        _tracked(d, (67, y + i * lh), ln, f, IVORY, tr)
    small = ImageFont.truetype(F["text"], 27)
    wide = lambda t: cjk and re.search(r"[\u3000-\u9fff\uff00-\uffef]", t)
    x = 70
    for t, c in ((kicker.replace(" · ", ", "), GOLD), (readout.replace(" · ", ", ").replace("angelopillon.com, ", ""), SAND)):
        if not t or t == "angelopillon.com":
            continue
        ft = ImageFont.truetype(cjk[0], 25, index=cjk[1]) if wide(t) else small
        x = _tracked(d, (x, 574), t, ft, c, -.012) + 26
    path.parent.mkdir(parents=True, exist_ok=True)
    pal = im.quantize(256, method=Image.Quantize.MEDIANCUT)   # Pillow dithers only against a given palette: without it the fades show steps
    im.quantize(palette=pal, dither=Image.Dither.FLOYDSTEINBERG).save(path, optimize=True)


def icons(out_dir):
    """App icons: AP monogram engraved on a chassis plate with the LED dot."""
    F = fonts()
    out_dir = Path(out_dir)

    def plate(size, maskable=False):
        im = Image.new("RGBA", (size, size), (0, 0, 0, 255))
        d = ImageDraw.Draw(im)
        if not maskable:
            im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
            d = ImageDraw.Draw(im)
            d.rounded_rectangle((0, 0, size - 1, size - 1), radius=int(size * 0.22), fill=(0, 0, 0, 255))
        s = 0.62 if maskable else 0.74
        f = ImageFont.truetype(F["display"], int(size * 0.44 * s / 0.74))
        tw = d.textlength("AP", font=f)
        bbox = d.textbbox((0, 0), "AP", font=f)
        th = bbox[3] - bbox[1]
        x = (size - tw) / 2
        yy = (size - th) / 2 - bbox[1] + size * 0.02
        d.text((x, yy), "AP", font=f, fill=INK)
        r = size * 0.05 * s / 0.74
        cx, cy = x + tw + r * 1.5, yy + bbox[1] + r
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=SPEC[2])
        return im
    plate(512).save(out_dir / "assets/img/icon-512.png", optimize=True)
    plate(192).save(out_dir / "assets/img/icon-192.png", optimize=True)
    plate(512, maskable=True).save(out_dir / "assets/img/icon-maskable-512.png", optimize=True)
    plate(180, maskable=True).convert("RGB").save(out_dir / "apple-touch-icon.png", optimize=True)
    fav = plate(64)
    fav.save(out_dir / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
