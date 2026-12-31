#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Static site generator for angelopillon.com.

    python3 _build/build.py                  # production build into the repository root
    python3 _build/build.py --preview --out DIR   # self-contained preview (relative links, no analytics)
"""
import datetime
import hashlib
import html as H
import unicodedata
import json
import math
import os
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import quote

import markdown
import yaml
from bs4 import BeautifulSoup, Comment
from jinja2 import Environment, FileSystemLoader
from markupsafe import Markup, escape
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import og  # noqa: E402
import strings as S  # noqa: E402
import tools as TL  # noqa: E402
import tool_faces as TF  # noqa: E402
import services as SV  # noqa: E402
import brand  # noqa: E402
import about as AB  # noqa: E402
import production as PD  # noqa: E402
import home_text as HT  # noqa: E402
import sell_text as SX  # noqa: E402
import reviews as RV  # noqa: E402
import pitch_text as PT  # noqa: E402
import genres as GN  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
B = ROOT / "_build"
CFG = json.loads((B / "config.json").read_text())
# Which articles Google may index. Everything else on the site is always open to Google; an article is open
# only if its address is in "show". The others stay online for readers and for every other search engine
# (see _build/google.json and _build/google_release.py).
GOOGLE = json.loads((B / "google.json").read_text())
GOOGLE_SHOW = set(GOOGLE["show"])
SITE = CFG["site"]
PREVIEW = "--preview" in sys.argv
OUT = Path(sys.argv[sys.argv.index("--out") + 1]).resolve() if "--out" in sys.argv else ROOT
TODAY = datetime.date.today().isoformat()


def stamp():
    """The ?v= on styles, scripts and shared pictures. It follows their contents: when none of them changes, the
    pages stay byte for byte the same and visitors keep the copies they already have. Files written by the build
    itself (home.js, motion.js, globe.js, assets/css) are left out, because their sources are counted here."""
    made = {"home.js", "motion.js", "globe.js"}
    files = [p for p in (B / "css").rglob("*.css")]
    files += [p for p in (B / "js").rglob("*") if p.is_file() and "node_modules" not in p.parts]
    files += [p for p in (ROOT / "assets/js").rglob("*.js") if p.name not in made]
    files += [ROOT / "assets/img/globe-poster.webp", ROOT / "assets/img/platforms/icons.svg"]
    h = hashlib.sha256()
    for p in sorted(files):
        h.update(p.relative_to(ROOT).as_posix().encode() + b"\0" + p.read_bytes() + b"\0")
    return h.hexdigest()[:10]


V = stamp()
SKIP_OG = "--no-og" in sys.argv

env = Environment(loader=FileSystemLoader(str(B / "templates")), autoescape=True, trim_blocks=False, lstrip_blocks=False)


def nb(text):
    """Keeps short hyphenated words (passa-alto, radio-edit, LA-2A) on one line in large titles. The text itself does not change."""
    return Markup(re.sub(r"[^\s<>&;]+(?:-[^\s<>&;]+)+", lambda m: f'<span class="nb">{m.group(0)}</span>' if len(m.group(0)) <= 15 else m.group(0), str(escape(text))))


env.filters["nb"] = nb
env.filters["lufs"] = lambda v, lang="en": "" if v is None else (f"{v:.1f}".replace("-", "\u2212").replace(".", "," if lang != "en" else "."))
env.globals["preview"] = PREVIEW
env.globals["brand_mark"] = Markup(brand.mark_svg(cls="brand__mark"))
PAGES = []


# ---------------------------------------------------------------- helpers
def file_for(path):
    p = path.split("#")[0].split("?")[0]
    if p.endswith("/"):
        return p.lstrip("/") + "index.html"
    if re.search(r"\.[a-z0-9]+$", p):
        return p.lstrip("/")
    return p.lstrip("/") + ".html"


def slugify(t):
    t = t.lower()
    t = re.sub(r"[àáâä]", "a", t); t = re.sub(r"[èéêë]", "e", t); t = re.sub(r"[ìíîï]", "i", t); t = re.sub(r"[òóôö]", "o", t); t = re.sub(r"[ùúûü]", "u", t)
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    return t[:64] or "s"


def ld(obj):
    return Markup(json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))


ADS = CFG.get("adsense") or {}
ADS_DEMO = os.environ.get("AP_ADS_DEMO") == "1"


def ads_on():
    """AdSense is live only with a publisher id, and never in previews."""
    return bool(ADS.get("client")) and not PREVIEW


def ads_paused():
    """Ads switched off for a while: "paused": true under "adsense" in config.json. Only the ad spaces and the ad script
    leave the pages. The publisher id, ads.txt and Google's consent message stay, because analytics waits for that
    message, so setting it back to false brings the ads back as they were."""
    return bool(ADS.get("paused"))


def ads_live():
    """Ad units on the pages: needs the publisher id and at least one ad unit, and ads not paused."""
    return ads_on() and not ads_paused() and bool(ADS.get("slot_after_tool") or ADS.get("slot_end"))


def ad_unit(slot_key, label):
    """One labelled ad space for the tool pages and the articles. Empty unless AdSense is configured (or AP_ADS_DEMO=1 for screenshots)."""
    if ads_live() and ADS.get(slot_key):
        ins = (f'<ins class="adsbygoogle" style="display:block" data-ad-client="{H.escape(ADS["client"])}" data-ad-slot="{H.escape(ADS[slot_key])}" '
               f'data-ad-format="auto" data-full-width-responsive="true"></ins><script>(adsbygoogle=window.adsbygoogle||[]).push({{}});</script>')
    elif ADS_DEMO:
        ins = '<div class="adbox__demo">AdSense 728 × 90 / responsive</div>'
    else:
        return Markup("")
    return Markup(f'<aside class="adbox" aria-label="{H.escape(label)}"><span class="adbox__label">{H.escape(label)}</span>{ins}</aside>')


SKIP_AD_HEADS = {"domande frequenti", "frequently asked questions", "häufige fragen", "faq", "fonti", "sources", "quellen"}


TOOL_LINKS = {
    "lufs-explained": ["meter", "streaming"], "lufs-streaming-2026": ["streaming", "meter"], "how-loud-should-your-master-be": ["meter", "streaming"],
    "true-peak-1-dbtp": ["meter"], "limiter-mastering": ["meter"], "come-rendere-un-mix-piu-forte": ["meter", "ab"], "perche-il-volume-cambia-tra-le-canzoni": ["streaming"],
    "nugen-vislm-3": ["meter"], "beatport-vs-spotify-mastering": ["streaming"], "errori-premaster": ["meter", "filesize"], "gain-staging-daw": ["meter", "db"],
    "fase-compatibilita-mono": ["stereo", "speakers"], "profondita-mix": ["stereo"], "eq-mid-side-mastering": ["stereo"], "low-end-melodic-techno-mixing": ["tuning", "stereo"],
    "mixare-in-cuffia": ["ab", "speakers"], "tracce-di-riferimento": ["ab"], "ozone-12-vs-fonico-mastering": ["ab", "meter"], "perche-una-canzone-suona-diversa-in-macchina": ["ab", "speakers"],
    "riverbero-delay-spazio-mix": ["delay"], "sidechain-compression-edm": ["delay"], "compressione-voce": ["delay", "db"], "compressione-bus-mix": ["delay", "db"], "mixing-vocals-pop-rnb": ["delay"],
    "accordare-kick-808": ["tuning", "keybpm"], "frequenze-degli-strumenti-eq": ["notes", "tone"], "camelot-wheel-harmonic-mixing": ["keybpm", "camelot"],
    "mastering-techno": ["meter", "keybpm"], "mastering-afro-house": ["meter"], "mastering-album-ep": ["meter"], "mastering-analogico": ["meter"], "hybrid-vs-itb-mastering": ["meter"],
    "apple-digital-masters-explained": ["meter"], "quanto-paga-spotify-per-stream": ["royalties"], "come-pubblicare-la-prima-canzone-su-spotify": ["royalties", "filesize"],
    "come-mandare-una-demo-a-un-etichetta": ["keybpm"], "formati-consegna-master": ["filesize"], "musica-lossless-spotify-apple-music-tidal": ["filesize"],
    "esportare-tracce-mix-mastering": ["filesize", "keybpm"], "stem-preparation-guide": ["filesize", "keybpm"], "cuffie-bluetooth-qualita-audio-codec": ["speakers", "filesize"],
    "vinile-suona-meglio-dello-streaming": ["streaming"], "mix-e-mastering-online-come-funziona": ["filesize"], "voce-rap-trap-autotune": ["keybpm", "notes"],
    "autotune-advanced": ["keybpm", "notes"], "intonare-la-voce-con-melodyne": ["keybpm", "notes"],
    "loudness-tiktok-instagram-youtube": ["meter", "streaming"], "frequenza-campionamento-44-48-96": ["filesize"], "dither-quando-usarlo": ["filesize", "meter"],
    "clipper-vs-limiter": ["meter", "ab"], "attack-release-compressore": ["delay"], "traccia-dj-friendly": ["keybpm", "camelot"],
    "allargare-stereo-senza-problemi-fase": ["stereo", "speakers"], "transient-shaper": ["ab"], "automazione-nel-mix": ["delay"], "multibanda-vs-eq-dinamico": ["meter"],
    "compressione-verso-l-alto": ["meter"], "psp-stereoenhancer2": ["stereo"], "rawl-mixsphere": ["stereo"], "spotify-wrapped-2026-artisti": ["royalties"],
    "izotope-photon-separazione-stem": ["filesize"], "ableton-live-13-novita": ["keybpm"],
    "trattamento-acustico-home-studio": ["tone", "speakers"], "arc-on-ear-vs-soundid-reference": ["speakers", "ab"], "budget-home-studio": ["speakers", "meter"],
    "audio-spaziale-dolby-atmos-musica": ["speakers", "stereo"], "eq-sottrattiva": ["notes", "tone"], "saturazione-mix-master": ["tone", "ab"],
    "come-registrare-la-voce-a-casa": ["metronome", "meter"], "come-nasce-una-canzone-dalla-demo-al-master": ["metronome", "keybpm"],
    "come-mixare-la-batteria": ["tuning", "delay"], "mixare-chitarre-elettriche-distorte": ["delay", "notes"], "differenza-mix-mastering": ["meter", "ab"],
    "ua-volt-gen-2-volt-max": ["db"], "audient-horizon": ["db"],
    "trucco-pultec-basse-frequenze": ["tone", "tuning"], "la-2a-vs-1176-voce": ["delay", "db"], "catena-vocale-ordine-plugin": ["delay", "notes"],
    "mixare-cori-armonie-ad-lib": ["delay", "stereo"], "a-che-volume-mixare": ["db", "speakers"], "catena-mastering-ordine": ["meter", "ab"],
    "musica-ai-streaming-tidal-youtube": ["royalties"], "acon-mix-mastering-suite-2": ["meter"], "migliori-plugin-mix-mastering-2026": ["ab"],
    "come-far-suonare-meglio-una-canzone-suno": ["meter", "ab"], "mixare-la-voce-su-un-beat": ["keybpm", "delay"], "headroom-per-il-mastering": ["meter", "db"],
    "latenza-scheda-audio-buffer": ["metronome"], "tabella-bpm-millisecondi-delay": ["delay", "keybpm"], "cassa-e-basso-nel-mix": ["tuning", "stereo"],
    "perche-il-mix-suona-impastato": ["ab", "speakers"], "mix-suona-diverso-dopo-esportazione": ["ab", "meter"], "perche-la-voce-registrata-suona-diversa": ["speakers"],
    "perche-spotify-suona-piu-forte-di-apple-music": ["streaming", "meter"], "perche-la-musica-suona-male-su-tiktok-e-instagram": ["stereo", "meter"],
    "soundcloud-formato-lufs-qualita-audio": ["meter", "filesize"], "registrare-la-chitarra-elettrica-senza-ampli": ["metronome", "delay"],
    "cuffie-aperte-o-chiuse-per-mixare": ["speakers", "ab"], "posizionare-le-casse-monitor": ["tone", "speakers"], "codice-isrc": ["royalties"],
    "riverbero-sulla-voce-impostazioni": ["delay", "keybpm"], "mastering-per-vinile": ["stereo", "meter"],
    "filtro-passa-alto-frequenze": ["tone", "notes"], "togliere-rumore-di-fondo-voce": ["db"], "come-mixare-il-basso-elettrico": ["notes", "speakers"], "come-mixare-il-pianoforte": ["stereo", "notes"], "come-mixare-la-chitarra-acustica": ["stereo"], "mixare-synth-lead-e-pad": ["stereo", "delay"], "panning-nel-mix": ["stereo", "speakers"], "quanto-forte-la-voce-nel-mix": ["ab", "meter"], "raddoppiare-la-voce": ["stereo", "delay"], "effetto-telefono-sulla-voce": ["delay"], "send-o-insert": ["delay"], "quanto-tempo-ci-vuole-per-mixare-un-brano": ["filesize"], "noise-gate-come-usarlo": ["db"], "tipi-di-compressore-vca-fet-opto-vari-mu": ["db"], "rumble-techno-come-farlo": ["tuning", "stereo"], "bpm-generi-musica-elettronica": ["metronome", "keybpm"], "perche-il-drop-suona-debole": ["ab", "meter"], "loudness-war-spiegata": ["meter", "streaming"], "cosa-significa-remastered": ["ab"], "wav-aiff-flac-mp3-differenze": ["filesize"], "32-bit-float-spiegato": ["filesize", "db"], "microfono-dinamico-o-condensatore": ["db"], "serve-un-preamp-esterno": ["db"], "casse-monitor-5-7-o-8-pollici": ["speakers", "tone"], "subwoofer-in-home-studio": ["tone", "speakers"], "phantom-power-48v": ["db"], "cavi-bilanciati-xlr-trs": ["db"], "ronzio-chitarra-elettrica": ["tone"], "come-diventare-fonico": ["ab", "speakers"], "note-di-revisione-mix": ["ab"],
}
# Articles suggested under each tool, on top of the ones that already send readers to it (most relevant first)
TOOL_GUIDES = {
    "meter": ["lufs-explained", "how-loud-should-your-master-be", "true-peak-1-dbtp"], "keybpm": ["camelot-wheel-harmonic-mixing", "accordare-kick-808", "traccia-dj-friendly"],
    "stereo": ["fase-compatibilita-mono", "allargare-stereo-senza-problemi-fase", "cassa-e-basso-nel-mix"], "ab": ["tracce-di-riferimento", "mixare-in-cuffia", "come-rendere-un-mix-piu-forte"],
    "delay": ["tabella-bpm-millisecondi-delay", "riverbero-sulla-voce-impostazioni", "riverbero-delay-spazio-mix"], "streaming": ["lufs-streaming-2026", "perche-spotify-suona-piu-forte-di-apple-music", "perche-il-volume-cambia-tra-le-canzoni"],
    "camelot": ["camelot-wheel-harmonic-mixing", "traccia-dj-friendly", "come-mandare-una-demo-a-un-etichetta"], "royalties": ["quanto-paga-spotify-per-stream", "come-pubblicare-la-prima-canzone-su-spotify", "spotify-wrapped-2026-artisti"],
    "tuning": ["accordare-kick-808", "low-end-melodic-techno-mixing", "frequenze-degli-strumenti-eq"], "filesize": ["formati-consegna-master", "frequenza-campionamento-44-48-96", "esportare-tracce-mix-mastering"],
    "tone": ["frequenze-degli-strumenti-eq", "trattamento-acustico-home-studio", "saturazione-mix-master"], "speakers": ["posizionare-le-casse-monitor", "cuffie-aperte-o-chiuse-per-mixare", "mixare-in-cuffia"],
    "metronome": ["latenza-scheda-audio-buffer", "come-registrare-la-voce-a-casa", "registrare-la-chitarra-elettrica-senza-ampli"], "db": ["gain-staging-daw", "lufs-explained", "compressione-bus-mix"],
    "notes": ["frequenze-degli-strumenti-eq", "accordare-kick-808", "intonare-la-voce-con-melodyne"],
}
TOOL_BOX = {
    "en": dict(one="Free tool", many="Free tools", open="Open the tool"),
    "it": dict(one="Strumento gratuito", many="Strumenti gratuiti", open="Apri lo strumento"),
    "de": dict(one="Kostenloses Tool", many="Kostenlose Tools", open="Tool öffnen"),
}


AFF = {k: v for k, v in (CFG.get("affiliates") or {}).items() if v.get("id")}
AFF_NOTE = {
    "en": "Some links in this article are affiliate links: if you buy through them I may earn a small commission, at no extra cost to you. It never decides what I recommend.",
    "it": "Alcuni link di questo articolo sono link di affiliazione: se acquisti tramite questi potrei ricevere una piccola commissione, senza costi in più per te. Non decide mai cosa consiglio.",
    "de": "Einige Links in diesem Artikel sind Affiliate-Links: Wenn du darüber kaufst, erhalte ich eventuell eine kleine Provision, ohne Mehrkosten für dich. Sie entscheidet nie, was ich empfehle.",
}


def affiliate_links(soup, lang):
    """Adds the affiliate id to links to the configured shops, marks them sponsored and appends the disclosure. Inactive until an id is set in config.json."""
    if not AFF:
        return
    found = False
    for a in soup.find_all("a", href=True):
        href = a["href"]
        m = re.match(r"https?://(?:www\.)?([^/]+)", href)
        if not m:
            continue
        host = m.group(1).lower()
        dom = next((d for d in AFF if host == d or host.endswith("." + d)), None)
        if not dom:
            continue
        q = AFF[dom]["query"].replace("{id}", quote(AFF[dom]["id"], safe=""))
        a["href"] = href + ("&" if "?" in href else "?") + q
        a["rel"] = "sponsored noopener"
        found = True
    if found:
        note = soup.new_tag("p")
        note["class"] = "disclaimer"
        note.string = AFF_NOTE.get(lang, AFF_NOTE["en"])
        soup.append(note)


TOOL_BY_PATH = {}
for _t in TL.TOOLS:
    for _p in _t["path"].values():
        TOOL_BY_PATH[_p] = _t["path"]
for _p in TL.HUB_PATH.values():
    TOOL_BY_PATH[_p] = TOOL_BY_PATH[_p.rstrip("/")] = TL.HUB_PATH
TOOL_HREF = re.compile(r"^(?:https://angelopillon\.com)?(/[^?#]*)(.*)$")


def localize_tool_links(soup, lang):
    """A link to a tool written with another language's address opens the tool in the article's own language (German articles used to send readers to the English tools)."""
    if lang not in TL.LANGS:
        return
    for a in soup.find_all("a", href=True):
        m = TOOL_HREF.match(a["href"])
        if m and m.group(1) in TOOL_BY_PATH:
            a["href"] = TOOL_BY_PATH[m.group(1)][lang] + m.group(2)


def tool_box(group, lang):
    """A short box in the article that sends the reader to the free tools that go with it."""
    ids = TOOL_LINKS.get(group) or []
    if not ids:
        return ""
    tl = lang if lang in TL.LANGS else "en"
    by_id = {t["id"]: t for t in TL.TOOLS}
    box = TOOL_BOX.get(lang, TOOL_BOX["en"])
    arrow = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h9M8.5 4.5 12 8l-3.5 3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    cards = []
    for i in ids[:2]:
        t = by_id.get(i)
        if not t:
            continue
        cards.append(f'<a class="art-tool__card" href="{t["path"][tl]}"><span class="art-tool__face" aria-hidden="true">{TF.face(i, tl)}</span>'
                     f'<span class="art-tool__body"><span class="art-tool__name">{H.escape(t["name"][tl])}</span><span class="art-tool__text">{H.escape(t["short"][tl])}</span>'
                     f'<span class="art-tool__go">{H.escape(box["open"])}{arrow}</span></span></a>')
    if not cards:
        return ""
    kicker = box["one"] if len(cards) == 1 else box["many"]
    return f'<aside class="art-tool" aria-label="{H.escape(kicker)}"><span class="art-tool__kicker">{H.escape(kicker)}</span>{"".join(cards)}</aside>'


def article_body_with_ad(soup, label, box=""):
    """Article HTML with one ad space before the content h2 closest to the middle of the text, and never later than the third one,
    so that long articles show it while people are still reading (never before FAQ or sources),
    and the tool box before the second content h2 (or the third, when the second already has the ad)."""
    html = str(soup)
    ad = str(ad_unit("slot_after_tool", label))
    heads = [h for h in soup.find_all("h2") if h.get("id") and h.get_text(" ", strip=True).lower() not in SKIP_AD_HEADS]
    marks = {}
    if ad and len(heads) >= 3:
        marks[min(2, len(heads) // 2)] = ad
    if box:
        idx = 1 if 1 not in marks else 2
        if len(heads) > idx and idx not in marks:
            marks[idx] = box
        else:
            all_heads = [h for h in soup.find_all("h2") if h.get("id")]
            tail = [h for h in all_heads if h.get_text(" ", strip=True).lower() in SKIP_AD_HEADS]
            if tail:
                marks[("tail", tail[0]["id"])] = box
            else:
                html = html + box
    for k, piece in sorted(marks.items(), key=lambda kv: -1 if isinstance(kv[0], tuple) else kv[0], reverse=True):
        hid = k[1] if isinstance(k, tuple) else heads[k]["id"]
        mark = f'<h2 id="{hid}"'
        i = html.find(mark)
        if i > 0:
            html = html[:i] + piece + html[i:]
    return html


# The button that stays in the header of a phone once the page has moved: short enough to sit between the name and the menu.
CTA_SHORT = {"en": "Send a track", "it": "Invia un brano", "de": "Track senden", "es": "Envía un tema", "pt": "Enviar faixa"}

# What moves a visitor towards an order, on the home and on the service pages.
SELL = {
    "en": dict(start="Start", reply="I usually reply within a few hours.", next_h="What happens next",
               next=["I reply with the price and timing for your track.", "You send your stems or mix with a link: WeTransfer, Google Drive or Dropbox.", "You get the first version and ask for the changes you need."]),
    "it": dict(start="Inizia", reply="Di solito rispondo entro poche ore.", next_h="Cosa succede dopo",
               next=["Ti rispondo con prezzo e tempi per il tuo brano.", "Mi mandi tracce o mix con un link: WeTransfer, Google Drive o Dropbox.", "Ricevi la prima versione e chiedi le modifiche che servono."]),
    "de": dict(start="Starten", reply="Meist antworte ich innerhalb weniger Stunden.", next_h="So geht es weiter",
               next=["Ich antworte mit Preis und Zeitplan für deinen Track.", "Du schickst mir Spuren oder Mix per Link: WeTransfer, Google Drive oder Dropbox.", "Du bekommst die erste Version und sagst mir, was du noch ändern möchtest."]),
    "es": dict(start="Empezar", reply="Normalmente respondo en pocas horas.", next_h="Qué pasa después",
               next=["Te respondo con precio y plazos para tu tema.", "Me envías las pistas o la mezcla con un enlace: WeTransfer, Google Drive o Dropbox.", "Recibes la primera versión y pides los cambios que necesites."]),
}

# On the page that sells a written report the three lines after the form talk about the report, not about a first version.
NEXT_FEEDBACK = {
    "en": ["I reply with the price and timing for your track.", "You send your mix with a link: WeTransfer, Google Drive or Dropbox.", "You get the PDF report, with the fixes in order of priority."],
    "it": ["Ti rispondo con prezzo e tempi per il tuo brano.", "Mi mandi il mix con un link: WeTransfer, Google Drive o Dropbox.", "Ricevi il report in PDF, con le correzioni in ordine di priorità."],
    "de": ["Ich antworte mit Preis und Zeitplan für deinen Track.", "Du schickst mir deinen Mix per Link: WeTransfer, Google Drive oder Dropbox.", "Du bekommst den PDF-Report mit den Korrekturen nach Priorität."],
    "es": ["Te respondo con precio y plazos para tu tema.", "Me envías tu mezcla con un enlace: WeTransfer, Google Drive o Dropbox.", "Recibes el informe en PDF, con las correcciones por orden de prioridad."],
}

# A mix feedback is a written report, not a mix: its four steps say what happens to the file that is sent, in the words of that page.
FEEDBACK_STEPS = {
    "en": [("Send your mix", "Your stereo mix in WAV, one or two reference tracks and the points you are unsure about."),
           ("Listening", "On a calibrated analog system: low end, mids, vocal, stereo image, phase and dynamics, from studio monitors to a phone."),
           ("Report", "A PDF with the verdict first, then the fixes in order of priority and notes with timestamps."),
           ("The next step", "If the mix is ready, it goes to mastering. If it is not, you know what to fix and why.")],
    "it": [("Mandami il mix", "Il mix stereo in WAV, uno o due brani di riferimento e i punti su cui hai dubbi."),
           ("Ascolto", "Su un sistema analogico calibrato: basse, medie, voce, immagine stereo, fase e dinamica, dai monitor da studio al telefono."),
           ("Report", "Un PDF che parte dal verdetto, con le correzioni in ordine di priorità e le note con i minutaggi."),
           ("Il passo successivo", "Se il mix è pronto si va al mastering. Se non lo è, sai cosa sistemare e perché.")],
    "de": [("Schick mir deinen Mix", "Dein Stereomix als WAV, ein oder zwei Referenztracks und die Punkte, bei denen du unsicher bist."),
           ("Hören", "Auf einem kalibrierten analogen System: Bass, Mitten, Stimme, Stereobild, Phase und Dynamik, von den Studiomonitoren bis zum Handy."),
           ("Report", "Ein PDF, das mit dem Urteil beginnt, mit den Korrekturen nach Priorität und Notizen mit Zeitstempeln."),
           ("Der nächste Schritt", "Ist der Mix bereit, geht er ins Mastering. Wenn nicht, weißt du, was du änderst und warum.")],
    "es": [("Envíame tu mezcla", "Tu mezcla estéreo en WAV, una o dos canciones de referencia y los puntos en los que tienes dudas."),
           ("Escucha", "En un sistema analógico calibrado: graves, medios, voz, imagen estéreo, fase y dinámica, de los monitores de estudio al móvil."),
           ("Informe", "Un PDF que empieza por el veredicto, con las correcciones por prioridad y notas con minuto y segundo."),
           ("El siguiente paso", "Si la mezcla está lista, pasa al mastering. Si no, sabes qué corregir y por qué.")],
}

# the services in the order of the price list, by key
SV_KEYS = sorted(SV.SVC_INDEX, key=SV.SVC_INDEX.get)


def form_strings(lang):
    """The texts of the contact form, with the production option before the last one. The same on the home and on the service pages."""
    s = dict(S.HOME[lang])
    pd = PD.PRODUCTION[lang]
    t = s["t"] = SX.TX[lang]
    # the services with their list price, then the two answers that have no price yet
    s["picks"] = [dict(label=sv["name"], k=SV_KEYS[i], p=sv["p"], pack=sv.get("pack"), price=sv["price"], time=sv["time"]) for i, sv in enumerate(s["services"])]
    s["picks"] += [dict(label=pd["form_option"], short=pd["form_option"].split(" / ")[0], k="prod", price=t["custom"], time=t["custom_t"]), dict(label=s["f_options"][-1], k="any", price=t["unsure_s"], time=t["custom_t"])]
    return s


def with_offers(lang, services):
    """The price list as the page shows it: who each service is for, and what a pack of tracks saves against single ones."""
    out = []
    for i, sv in enumerate(services):
        sv = dict(sv, who=SX.TX[lang]["who"][i])
        if sv.get("pack"):
            n, price = (int(x) for x in sv["pack"].split(":"))
            sv["pack_price"], sv["pack_was"] = f"${price}", SX.TX[lang]["was"].format(p=f"${sv['p'] * n}")
        out.append(sv)
    return out


def form_action(lang):
    # the English home answers "/" with a language redirect, so its form posts to a page that never redirects
    return S.HOMES[lang] if S.HOMES[lang] != "/" else "/about.html"


def ui_for(lang):
    # a language that exists only for the tools borrows the home, service and production pages of another one
    site = S.SITE_LANG.get(lang, lang)
    u = dict(S.UI[lang])
    u["home"] = S.HOMES[lang]
    u["nav"] = [dict(key=k, label=l, href=h) for k, l, h in S.NAV[lang] if k != "contact"]   # the way to the form is the button of the header
    u["nav"][0]["label"] = SX.NAV_PRICES[lang]
    pd = PD.PRODUCTION[site]
    pd_nav, pd_footer = S.PROD_LABEL.get(lang, (pd["nav"], pd["footer"]))
    u["reviews_href"] = RV.PAGES[site]["path"]
    u["nav"][1:1] = [dict(key="reviews", label=SX.NAV_REVIEWS[lang], href=u["reviews_href"]), dict(key="production", label=pd_nav, href=pd["path"])]
    u["contact_href"] = S.HOMES[lang] + "#contact"
    u["cta_short"] = CTA_SHORT.get(lang) or u["cta"]
    u["about_href"] = AB.ABOUT.get(site, AB.ABOUT["en"])["path"]
    u.update(S.PREF_SRC.get(lang, S.PREF_SRC["en"]))
    u["privacy_href"] = S.PRIVACY_HREF[lang]
    u["feed_href"] = S.FEEDS[lang]
    tl = lang if lang in TL.LANGS else S.CONTENT_LANG[lang]
    u["tools_href"] = TL.HUB_PATH[tl]
    u["meter_href"] = TL.TOOLS[0]["path"][tl]
    u["ft_cols"] = [dict(title=t, links=[dict(label=l, href=h, ext=h.startswith("http")) for l, h in items]) for t, items in S.FOOTER[lang]]
    # the service column of the footer points at the service pages, in the order of the price list
    by_index = {SV.SVC_INDEX[k]: SV.PAGES[site][k]["path"] for k in SV.ORDER}
    for i, link in enumerate(u["ft_cols"][0]["links"]):
        link["href"] = by_index.get(i, link["href"])
    u["ft_cols"][0]["links"].append(dict(label=pd_footer, href=pd["path"], ext=False))
    u["ft_cols"][1]["links"].insert(1, dict(label=SX.NAV_REVIEWS[lang], href=u["reviews_href"], ext=False))
    u["ft_cols"][1]["links"].insert(0, dict(label=next(l for k, l, h in S.NAV[lang] if k == "contact"), href=u["contact_href"], ext=False))
    if CFG.get("instagram"):
        u["ft_cols"][-1]["links"].insert(0, dict(label="Instagram", href=CFG["instagram"], ext=True))
    if lang in GN.PAGES:
        u["ft_cols"].insert(1, dict(title=GN.UI[lang]["label"], links=[dict(label=g["name"], href=g["href"], ext=False) for g in GN.tiles(lang)]))
    u["svc_links"] = [dict(x, name=SV.LINK[site][x["key"]]) for x in service_links(site)]
    return u


def genre_links(text, lang):
    """[words](afro) in a text becomes a link to the page of that genre, [words](prod) to the production page."""
    if "](" not in text:
        return text
    return Markup(re.sub(r"\[([^\]]+)\]\((\w+)\)", lambda m: f'<a href="{(PD.PRODUCTION[lang] if m[2] == "prod" else GN.PAGES[lang][m[2]])["path"]}">{m[1]}</a>', str(escape(text))))


def service_links(lang):
    """Name, address and price of every service page in one language, in the order they are sold."""
    out = []
    for k in SV.ORDER:
        p = SV.PAGES[lang][k]
        card = S.HOME[lang]["services"][SV.SVC_INDEX[k]]
        out.append(dict(key=k, name=p["name"], href=p["path"], price=card["price"], desc=card["desc"], time=card["time"]))
    return out


def add_page(**kw):
    kw.setdefault("og_type", "website")
    kw.setdefault("jsonld", [])
    kw.setdefault("scripts", [])
    kw.setdefault("body_class", "")
    kw.setdefault("nav_current", None)
    kw.setdefault("progress", False)
    kw.setdefault("alt_key", None)
    kw.setdefault("lastmod", TODAY)
    kw.setdefault("noindex", False)
    kw.setdefault("google_hidden", False)
    kw.setdefault("ads", False)
    kw.setdefault("og_title", kw["title"].split(" | ")[0])
    kw.setdefault("css", ["core.css", "reading.css"])
    PAGES.append(kw)


def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + h} for i, (n, h) in enumerate(items)]}


PERSON = {"@type": "Person", "@id": SITE + "/#angelo", "name": "Angelo Pillon", "givenName": "Angelo", "familyName": "Pillon",
          "jobTitle": "Sound engineer, mix and mastering engineer", "url": SITE + "/",
          "sameAs": [CFG["fiverr"], "https://pro.fiverr.com/freelancers/angelopillon", CFG["soundbetter"]] + ([CFG["instagram"]] if CFG.get("instagram") else []), "image": SITE + "/assets/img/angelo-240.jpg",
          "knowsAbout": ["Audio mixing", "Audio mastering", "Stem mastering", "Analog mastering", "Loudness (LUFS)", "Apple Digital Masters"],
          "alumniOf": {"@type": "CollegeOrUniversity", "name": "Conservatorio di Musica Benedetto Marcello di Venezia", "url": "https://www.conservatoriovenezia.net",
                       "sameAs": "https://en.wikipedia.org/wiki/Conservatorio_di_Musica_Benedetto_Marcello_di_Venezia"},
          "hasCredential": {"@type": "EducationalOccupationalCredential", "name": "Apple Digital Masters", "credentialCategory": "certification",
                            "recognizedBy": {"@type": "Organization", "name": "Apple"}},
          "hasOccupation": [{"@type": "Occupation", "name": n} for n in ("Sound engineer", "Mixing engineer", "Mastering engineer")],
          "workLocation": [{"@type": "Place", "name": "Milano", "address": {"@type": "PostalAddress", "addressLocality": "Milano", "addressCountry": "IT"}},
                           {"@type": "Place", "name": "Friuli", "address": {"@type": "PostalAddress", "addressRegion": "Friuli-Venezia Giulia", "addressCountry": "IT"}}],
          "knowsLanguage": ["it", "en", "de", "es"],
          "address": {"@type": "PostalAddress", "addressLocality": "Milano", "addressCountry": "IT"}, "worksFor": {"@id": SITE + "/#service"}}

# The business as every page names it: same @id as the full description on the home, so search engines join the pages.
# No aggregateRating here: Google's rules exclude ratings collected on other sites and ratings of a business on its own pages. The 4.9 stays where people read it.
STUDIO = {"@type": "ProfessionalService", "@id": SITE + "/#service", "name": "Angelo Pillon, mixing and mastering", "url": SITE + "/", "image": SITE + "/assets/img/studio-1-1400.jpg",
          "address": {"@type": "PostalAddress", "addressLocality": "Milano", "addressCountry": "IT"}, "founder": {"@id": SITE + "/#angelo"}}


# ---------------------------------------------------------------- articles
def add_ids(soup):
    toc, seen = [], set()
    for h in soup.find_all("h2"):
        if not h.get("id"):
            base = slugify(h.get_text(" ", strip=True)); sid = base; n = 2
            while sid in seen:
                sid = f"{base}-{n}"; n += 1
            h["id"] = sid
        seen.add(h["id"])
        toc.append(dict(id=h["id"], text=h.get_text(" ", strip=True)))
    for h in soup.find_all("h3"):
        if not h.get("id"):
            h["id"] = slugify(h.get_text(" ", strip=True))
    return toc


def stack_tables(soup):
    """Tables with four or more columns get class t-stack and a data-label on every cell:
    on phones the CSS shows each row as a card instead of a table that scrolls sideways.
    Reference charts full of numbers (preceded by the comment <!--grid--> in the Markdown) keep their grid and get class t-grid."""
    for tb in soup.find_all("table"):
        prev = next((s for s in tb.previous_siblings if isinstance(s, Comment) or str(s).strip()), None)
        if isinstance(prev, Comment) and prev.strip() == "grid":
            prev.extract()
            tb["class"] = list(dict.fromkeys((tb.get("class") or []) + ["t-grid"]))
            continue
        heads = [th.get_text(" ", strip=True) for th in tb.select("thead th")] or [th.get_text(" ", strip=True) for th in tb.find_all("tr")[0].find_all(["th", "td"])]
        if len(heads) < 4:
            continue
        tb["class"] = list(dict.fromkeys((tb.get("class") or []) + ["t-stack"]))
        for tr in tb.select("tbody tr") or tb.find_all("tr")[1:]:
            for i, td in enumerate(tr.find_all("td")):
                if i < len(heads) and heads[i]:
                    td["data-label"] = heads[i]


FAQ_HEADS = {"domande frequenti", "frequently asked questions", "häufige fragen", "faq"}


def faq_pairs(soup):
    """Question and answer pairs from an article's FAQ section, for FAQPage structured data.
    The section is the h2 named like FAQ_HEADS; each question is a paragraph that opens with a bold question, or an h3."""
    pairs = []
    for h in soup.find_all("h2"):
        if h.get_text(" ", strip=True).lower() not in FAQ_HEADS:
            continue
        for sib in h.find_next_siblings():
            if sib.name == "h2":
                break
            if sib.name == "h3":
                q = sib.get_text(" ", strip=True)
                ans = []
                for nxt in sib.find_next_siblings():
                    if nxt.name in ("h2", "h3", "aside"):   # an offer is not part of the answer
                        break
                    ans.append(nxt.get_text(" ", strip=True))
                if q and ans:
                    pairs.append((q, " ".join(ans)))
            elif sib.name == "p":
                first = next((c for c in sib.contents if not (isinstance(c, str) and not c.strip())), None)
                if getattr(first, "name", None) == "strong":
                    q = first.get_text(" ", strip=True)
                    full = sib.get_text(" ", strip=True)
                    ans = full[len(q):].strip() if full.startswith(q) else full
                    if q.endswith("?") and ans:
                        pairs.append((q, ans))
    return pairs


ART_LANGS = ("it", "en", "de")
ART_BASE = {"en": "/", "it": "/it/articoli/", "de": "/de/artikel/"}
HUBS = {"en": ("/articles", "Articles"), "it": ("/it/articoli/", "Articoli"), "de": ("/de/artikel/", "Artikel")}


def load_articles():
    arts = []
    meta = json.loads((B / "content/en/_articles.json").read_text())
    for m in meta:
        body = (B / f"content/en/{m['slug']}.html").read_text()
        soup = BeautifulSoup(body, "html.parser")
        for em in soup.select("em.serif-i"):
            em.unwrap()
        for sp in soup.select(".tldr .mono"):
            sp["class"] = ["box__title"]
        for a in soup.select("a.cta"):
            a["class"] = ["cta"]
        arts.append(dict(lang="en", slug=m["slug"], group=m["slug"], path="/" + m["slug"], title=m["title"], h1=m["h1"], description=m["description"], dek=m["dek"],
                         date=m["date"], updated=m.get("updated"), cat=m["category"].lower(), minutes=m["minutes"], soup=soup, tutorial=False, howto=None, order=0))
    md = markdown.Markdown(extensions=["extra", "sane_lists", "smarty"], extension_configs={"smarty": {"smart_angled_quotes": True}})
    for lang, f in [(lg, f) for lg in ("it", "en", "de") for f in sorted((B / f"content/{lg}").glob("*.md"))]:
        raw = f.read_text()
        fm, body = raw.split("\n---\n", 1) if raw.startswith("---") else ("", raw)
        meta = yaml.safe_load(fm.lstrip("-\n")) if fm else {}
        md.reset()
        html = md.convert(body).replace("<table>", '<table tabindex="0">')
        html = html.replace("&laquo;", "«").replace("&raquo;", "»")
        soup = BeautifulSoup(html, "html.parser")
        words = len(soup.get_text(" ").split())
        arts.append(dict(lang=lang, slug=meta["slug"], group=meta.get("group") or meta["slug"], path=ART_BASE[lang] + meta["slug"], title=meta["title"], seo_title=meta.get("seo_title"), h1=meta.get("h1", meta["title"]), description=meta["description"],
                         dek=meta["dek"], date=str(meta["date"]), updated=str(meta["updated"]) if meta.get("updated") else None, cat=meta["category"], minutes=meta.get("minutes") or max(3, round(words / 210)),
                         soup=soup, tutorial=bool(meta.get("tutorial")), howto=meta.get("howto"), order=int(meta.get("order", 0))))
    for a in arts:
        affiliate_links(a["soup"], a["lang"])
        localize_tool_links(a["soup"], a["lang"])
        stack_tables(a["soup"])
        a["toc"] = add_ids(a["soup"])
        a["cat_label"] = S.CATS[a["cat"]][a["lang"]]
        a["date_label"] = S.date_label(a["date"], a["lang"])
        a["text"] = a["soup"].get_text(" ", strip=True)
    return arts


STOP_WORDS = set("""about after also because been before between could does doing each every from have into itself just like made make more most much need only other
over same should some than that their them then there these they this those through very want were what when where which while will with without your
alla alle anche ancora avere come con cosa così dalla dalle degli della delle dentro dopo dove essere fare gli hanno invece loro meno molto nella nelle nello nostro
ogni perché però più poco poi prima puoi qualche quale quando quanto quasi quella quelle quello questa queste questi questo quindi sempre senza senti serve sono sopra
sotto stesso sulla sulle tanto tutte tutti tutto usare viene vuoi aber alle allem allen aller alles also anders auch beim bleibt dabei damit dann dass dein deine deinen
deiner denn dich diese diesem diesen dieser dieses doch dort durch eine einem einen einer eines einfach etwas fast gibt habe haben hast hier ihre immer jede jeden jeder
kann kannst keine keinen können macht mehr meist muss nach nicht nichts noch nur oder ohne schon sehr sein seine sich sind soll sonst über unter viel vier vom von wann
warum weil wenig weniger wenn werden wie wird wirklich wirst zwei zwischen""".split())


def related_articles(L):
    """The three articles closest in subject to each one (tf-idf on title, headings and text), instead of simply the newest ones.
    A small penalty spreads the links over the whole archive and every article gets at least two of them. Returns {path: [articles]}."""
    def words(s):
        return [w for w in re.findall(r"[^\W\d_][\w'’-]{3,}", s.lower()) if w not in STOP_WORDS]
    tf, df = [], {}
    for a in L:
        c = {}
        for weight, text in ((6, a["title"]), (2, " ".join(h.get_text(" ") for h in a["soup"].find_all("h2"))), (1, a["text"])):
            for w in words(text):
                c[w] = c.get(w, 0) + weight
        tf.append(c)
        for w in c:
            df[w] = df.get(w, 0) + 1
    vecs = []
    for c in tf:
        v = {w: (1 + math.log(n)) * math.log(len(L) / df[w]) for w, n in c.items() if 1 < df[w] < len(L) * .5}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1
        vecs.append({w: x / norm for w, x in v.items()})
    def sim(i, j):
        a, b = (vecs[i], vecs[j]) if len(vecs[i]) < len(vecs[j]) else (vecs[j], vecs[i])
        return sum(x * b.get(w, 0) for w, x in a.items()) + (.02 if L[i]["cat"] == L[j]["cat"] else 0)
    n = len(L)
    score = [[sim(i, j) if i != j else -1 for j in range(n)] for i in range(n)]
    picks, into = {}, [0] * n
    for i in sorted(range(n), key=lambda i: L[i]["path"]):
        picks[i] = []
        for _ in range(min(3, n - 1)):
            j = max((j for j in range(n) if j != i and j not in picks[i]), key=lambda j: (score[i][j] - .012 * into[j], L[j]["path"]))
            picks[i].append(j)
            into[j] += 1
    for j in range(n):  # articles that nobody picked replace the most linked choice of their closest neighbours
        for i in sorted((i for i in range(n) if i != j and j not in picks[i]), key=lambda i: -score[i][j]):
            if into[j] >= 2:
                break
            worst = max(picks[i], key=lambda k: into[k])
            if into[worst] > 3:
                picks[i][picks[i].index(worst)] = j
                into[worst] -= 1
                into[j] += 1
    return {L[i]["path"]: [L[j] for j in sorted(js, key=lambda j: -score[i][j])] for i, js in picks.items()}


def article_pages(arts):
    offer_cards(arts)
    by_group = {}
    for x in arts:
        by_group.setdefault(x["group"], {})[x["lang"]] = x
    for lang in ART_LANGS:
        L = sorted([a for a in arts if a["lang"] == lang], key=lambda a: (a["date"], -a["order"]), reverse=True)
        ui = ui_for(lang)
        hub_path, hub_label = HUBS[lang]
        close = related_articles(L)
        for i, a in enumerate(L):
            related = close[a["path"]]
            for r in related:
                r.setdefault("href", r["path"])
            prev = L[i - 1] if i > 0 else None
            nxt = L[i + 1] if i + 1 < len(L) else None
            crumbs = [dict(label=ui["home_label"], href=S.HOMES[lang]), dict(label=hub_label, href=hub_path), dict(label=a["cat_label"], href=None)]
            tpl = env.get_template("article.html")
            lang_note = None
            vers = by_group[a["group"]]
            translations = [dict(code=l, name=S.LANG_NAMES[l], href=vers[l]["path"], current=(l == lang)) for l in ART_LANGS if l in vers]
            main = tpl.render(pitch=pitch_offer(lang, "mix") if a["offer"] else None, translations=translations, tr_label=S.ART_TR_LABEL[lang], a=dict(a, updated_label=S.date_label(a["updated"], lang) if a.get("updated") else None), ui=ui, crumbs=crumbs, toc=a["toc"], body=Markup(article_body_with_ad(a["soup"], ui["ad_label"], tool_box(a["group"], lang))), ad_end=ad_unit("slot_end", ui["ad_label"]),
                              related=[read_card(r) for r in related],
                              prev=dict(href=prev["path"], title=prev["title"]) if prev else None, next=dict(href=nxt["path"], title=nxt["title"]) if nxt else None,
                              share_text=quote(a["title"] + " " + SITE + a["path"], safe=""), share_url=quote(SITE + a["path"], safe=""), share_title=quote(a["title"], safe=""),
                              lang_note=lang_note)
            jl = [{"@context": "https://schema.org", "@type": "NewsArticle" if a["cat"] == "news" else "BlogPosting", "headline": a["title"], "description": a["description"], "inLanguage": lang,
                   "datePublished": a["date"], "dateModified": a.get("updated") or a["date"], "author": dict(PERSON, url=SITE + ui["about_href"]), "publisher": PERSON,
                   "mainEntityOfPage": SITE + a["path"], "image": SITE + f"/assets/og/{lang}-{a['slug']}.png", "articleSection": a["cat_label"], "wordCount": len(a["text"].split())},
                  crumbs_ld([(ui["home_label"], S.HOMES[lang]), (hub_label, hub_path), (a["title"], a["path"])])]
            if a["tutorial"]:
                steps = []
                for li in a["soup"].select("ol.steps-list > li"):
                    nm = li.find(["h3", "strong"])
                    name = nm.get_text(" ", strip=True) if nm else li.get_text(" ", strip=True)[:80]
                    txt = li.get_text(" ", strip=True)
                    steps.append({"@type": "HowToStep", "name": name, "text": txt[:500]})
                if steps:
                    h = {"@context": "https://schema.org", "@type": "HowTo", "name": a["h1"], "description": a["description"], "inLanguage": lang, "step": steps}
                    if a.get("howto") and a["howto"].get("time"):
                        h["totalTime"] = a["howto"]["time"]
                    if a.get("howto") and a["howto"].get("tools"):
                        h["tool"] = [{"@type": "HowToTool", "name": t} for t in a["howto"]["tools"]]
                    jl.append(h)
            qa = faq_pairs(a["soup"])
            if len(qa) >= 2:
                jl.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
                           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in qa]})
            st = a.get("seo_title") or a["title"]
            page_title = st + " | Angelo Pillon" if len(st) <= 54 else st
            add_page(path=a["path"], lang=lang, title=page_title, description=a["description"], main=main, og_type="article", alt_key="art:" + a["group"], css=["core.css", "reading.css"], ads=True,
                     og_image=f"/assets/og/{lang}-{a['slug']}.png", og_title=a["title"], jsonld=jl, nav_current="articles", progress=True, lastmod=a.get("updated") or a["date"],
                     og_args=dict(title=a["title"], kicker=a["cat_label"] + (" · Tutorial" if a["tutorial"] and a["cat"] != "tutorial" else ""), cat=a["cat"], readout="angelopillon.com" + (" · " + str(a["minutes"]) + " min")),
                     feed=dict(lang=lang, title=a["title"], description=a["description"], date=a["date"], path=a["path"], cat=a["cat"]),
                     google_hidden=a["path"] not in GOOGLE_SHOW, art_group=a["group"])
        # hub
        h = dict(
            en=dict(crumb="Articles", h1="Studio journal", lead="Practical, opinionated articles on mixing, mastering and loudness: the same principles I apply to every track that comes through the studio. You will also find step-by-step tutorials, comparisons and news from the audio world.",
                    more="Show more", search="Search articles", count_tpl="{n} articles", filter="Filter by topic", all="All", empty="No article matches. Try another word.",
                    other="Leggi anche in italiano:", other_label="articoli in italiano", other_href="/it/articoli/", other_lang="it",
                    title="Mixing and mastering articles | Angelo Pillon", description="Articles on mixing, mastering and loudness: LUFS, true peak, low end, vocals, stems and streaming, from a working mixing and mastering engineer."),
            it=dict(crumb="Articoli", h1="Diario di studio", lead="Articoli pratici, con un punto di vista, su mix, mastering e loudness: gli stessi principi che applico a ogni brano che passa dallo studio. Ci trovi anche tutorial passo passo, confronti e notizie dal mondo dell’audio.",
                    more="Mostra altri", search="Cerca negli articoli", count_tpl="{n} articoli", filter="Filtra per argomento", all="Tutti", empty="Nessun articolo corrisponde. Prova un’altra parola.",
                    other="Also in English:", other_label="articles in English", other_href="/articles", other_lang="en",
                    title="Articoli su mix, mastering e loudness | Angelo Pillon", description="Articoli e tutorial in italiano su mix, mastering e loudness: LUFS, true peak, gain staging, voce, stem, fase e streaming, da un fonico di mix e mastering."),
            de=dict(crumb="Artikel", h1="Studio-Journal", lead="Praxisnahe Artikel mit klarer Haltung zu Mixing, Mastering und Lautheit: dieselben Prinzipien, die ich bei jedem Track im Studio anwende. Dazu Schritt-für-Schritt-Tutorials, Vergleiche und Neuigkeiten aus der Audiowelt.",
                    more="Mehr anzeigen", search="Artikel durchsuchen", count_tpl="{n} Artikel", filter="Nach Thema filtern", all="Alle", empty="Kein Artikel passt. Versuch es mit einem anderen Wort.",
                    title="Artikel über Mixing, Mastering und Lautheit | Angelo Pillon", description="Artikel und Tutorials auf Deutsch über Mixing, Mastering und Lautheit: LUFS, True Peak, Gain Staging, Vocals, Stems, Phase und Streaming, von einem Mixing- und Mastering-Engineer."),
        )[lang]
        h["lang_label"] = {"en": "Article language", "it": "Lingua degli articoli", "de": "Sprache der Artikel"}[lang]
        hub_langs = [dict(code=l, name=S.LANG_NAMES[l], href=HUBS[l][0], current=(l == lang), count=sum(1 for x in arts if x["lang"] == l)) for l in ART_LANGS]
        cats_present = []
        for c in ["news", "music", "loudness", "mastering", "mixing", "electronic", "tutorial"]:
            if any(x["cat"] == c or (c == "tutorial" and x["tutorial"]) for x in L):
                cats_present.append(dict(id=c, label=S.CATS[c][lang]))
        posts = [dict(href=x["path"], title=x["title"], dek=x["dek"], cat=x["cat"], cat_label=x["cat_label"], date=x["date"], date_label=x["date_label"],
                      img=hub_img(x), cover=post_cover(x), minutes=x["minutes"],
                      cats=" ".join(sorted({x["cat"]} | ({"tutorial"} if x["tutorial"] else set()))), search=(x["title"] + " " + x["dek"] + " " + x["description"] + " " + x["cat_label"]).lower()) for x in L]
        main = env.get_template("hub.html").render(ui=ui, h=h, cats=cats_present, posts=posts, hub_langs=hub_langs)
        jl = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": h["h1"], "description": h["description"], "inLanguage": lang, "url": SITE + hub_path,
               "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + x["path"], "name": x["title"]} for i, x in enumerate(L)]}},
              crumbs_ld([(ui["home_label"], S.HOMES[lang]), (h["crumb"], hub_path)])]
        add_page(path=hub_path, lang=lang, title=h["title"], description=h["description"], main=main, alt_key="hub-articles", nav_current="articles", css=["core.css", "reading.css"],
                 og_image=f"/assets/og/{lang}-articles.png", jsonld=jl, og_args=dict(title=h["h1"] + {"en": ": mixing, mastering, loudness", "it": ": mix, mastering, loudness", "de": ": Mixing, Mastering, Lautheit"}[lang], kicker=h["crumb"]))


# ---------------------------------------------------------------- tools
def md_text(t):
    return markdown.markdown(t, extensions=["extra", "sane_lists", "smarty"]).replace("<table>", '<table tabindex="0">').replace("&laquo;", "«").replace("&raquo;", "»")


def md_file(p):
    if not p.exists():
        return ""
    return md_text(p.read_text())


_SECTIONS = {}


def tool_section(lang, key):
    """content/tools/tools.<lang>.md holds one section per tool, each opened by a line '=== id ==='."""
    if lang not in _SECTIONS:
        f = B / f"content/tools/tools.{lang}.md"
        parts, cur = {}, None
        for line in (f.read_text().splitlines() if f.exists() else []):
            m = re.match(r"^===\s*([a-z0-9-]+)\s*===\s*$", line)
            if m:
                cur = m.group(1); parts[cur] = []
            elif cur:
                parts[cur].append(line)
        _SECTIONS[lang] = {k: md_text("\n".join(v).strip() + "\n") for k, v in parts.items()}
    return _SECTIONS[lang].get(key, "")


def hinted(text):
    """A heading whose data marks where the line may break (Japanese, see tools.HINT): the marks become <wbr>."""
    return Markup("<wbr>".join(str(escape(part)) for part in text.split(TL.HINT)))


def tool_list(lang):
    return [dict(href=t["path"][lang], name=t["name"][lang], name_html=hinted(t.get("name_hint", {}).get(lang) or t["name"][lang]), short=t["short"][lang], mini=t["mini"][lang], id=t["id"],
                 face=Markup(TF.face(t["id"], lang))) for t in TL.TOOLS]


def tool_seo(lang):
    f = B / f"content/tools/seo.{lang}.yaml"
    return yaml.safe_load(f.read_text()) if f.exists() else {}


def tool_guides(tool_id, lang, arts_by_group):
    """Up to three articles to read next to a tool: the ones picked by hand first, then the articles whose own tool box points at it."""
    groups = list(TOOL_GUIDES.get(tool_id, [])) + [g for g, ids in TOOL_LINKS.items() if ids and ids[0] == tool_id] + [g for g, ids in TOOL_LINKS.items() if tool_id in ids]
    out, seen = [], set()
    for g in groups:
        # languages without articles of their own show the English guides (the heading of the section says so)
        a = arts_by_group.get(g, {}).get(lang if lang in ART_LANGS else "en")
        if a and g not in seen:
            seen.add(g)
            out.append(read_card(a))
    return out[:3]


DSP_TOOLS = ("meter", "stereo", "ab", "streaming", "keybpm")


LIVE_PITCH = ("meter", "stereo", "ab")   # the tools that measure a track and can say what it needs


def tool_pages(arts):
    arts_by_group = {}
    for x in arts:
        arts_by_group.setdefault(x["group"], {})[x["lang"]] = x
    for lang in TL.LANGS:
        ui = ui_for(lang)
        SEO = tool_seo(lang)
        cards = {c["id"]: c for c in tool_list(lang)}
        for t in TL.TOOLS:
            L = TL.L[lang][t["id"]]
            if t["id"] == "meter":  # the key it reads is written with the notes of the page's language, as in the key finder
                L = {**{k: TL.L[lang]["keybpm"][k] for k in ("maj", "min", "notes_maj", "notes_min")}, **L}
            ts = SEO.get(t["id"], {})
            seo = dict(steps_h=SEO.get("steps_h"), faq_h=SEO.get("faq_h"), steps=ts.get("steps", []), faq=ts.get("faq", []))
            if t["id"] in LIVE_PITCH:
                L = dict(L, pitch=PT.CASES[lang])
            live = [pitch_offer(lang, k) for k in SV.ORDER]
            frag = env.get_template(f"tools/{t['id']}.html").render(L=L, live=live, offer=live[0])
            explain = tool_section(lang, t["id"])
            others = [cards[i] for i in TL.RELATED[t["id"]]]
            main = env.get_template("tool.html").render(ui=ui, t=dict(name=t["name"][lang], h1=t["h1"][lang], h1_html=hinted(t.get("h1_hint", {}).get(lang) or t["h1"][lang]), lead=t["lead"][lang]), pitch=pitch_offer(lang, PT.TOOL_SERVICE.get(t["id"], "mix")), ui_html=Markup(frag), explain=Markup(explain),
                                                       seo=seo, ad_after=ad_unit("slot_after_tool", ui["ad_label"]), ad_end=ad_unit("slot_end", ui["ad_label"]),
                                                       others=others, guides=tool_guides(t["id"], lang, arts_by_group), i18n_json=Markup(json.dumps(L, ensure_ascii=False).replace("</", "<\\/")))
            jl = [{"@context": "https://schema.org", "@type": "WebApplication", "name": t["h1"][lang], "description": t["description"][lang], "url": SITE + t["path"][lang], "inLanguage": lang,
                   "applicationCategory": "MultimediaApplication", "operatingSystem": "Any (web browser)", "isAccessibleForFree": True,
                   "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "author": PERSON,
                   "browserRequirements": "Requires a modern browser with the Web Audio API", "screenshot": f"{SITE}/assets/og/{lang}-tool-{t['id']}.png",
                   "featureList": [x[0] for x in seo["steps"]]},
                  crumbs_ld([(ui["home_label"], S.HOMES[lang]), (ui["tools_label"], ui["tools_href"]), (t["name"][lang], t["path"][lang])])]
            if seo["faq"]:
                jl.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
                           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in seo["faq"]]})
            if seo["steps"]:
                jl.append({"@context": "https://schema.org", "@type": "HowTo", "name": seo["steps_h"] + ": " + t["name"][lang], "inLanguage": lang, "tool": {"@type": "HowToTool", "name": t["h1"][lang]},
                           "step": [{"@type": "HowToStep", "position": i + 1, "name": a, "text": b} for i, (a, b) in enumerate(seo["steps"])]})
            scripts = ["/assets/js/tools/common.js", f"/assets/js/tools/{t['js']}"]
            if t["id"] in DSP_TOOLS:
                scripts.insert(1, "/assets/js/dsp.js")
            add_page(path=t["path"][lang], lang=lang, title=t["title"][lang], description=t["description"][lang], main=main, alt_key="tool-" + t["id"], nav_current="tools", css=["core.css", "tools.css"], ads=True,
                     scripts=scripts, jsonld=jl, og_image=f"/assets/og/{lang}-tool-{t['id']}.png", og_title=t["h1"][lang],
                     og_args=dict(title=t["h1"][lang], kicker=ui["tools_label"], readout=t["mini"][lang], lang=lang, fallback=(t["h1"]["en"], "Tools", t["mini"]["en"])))
        h = TL.HUB[lang]
        hub_path = TL.HUB_PATH[lang]
        body = tool_section(lang, "hub")
        other_hubs = [dict(name=TL.HUB_OTHER[l][0], label=TL.HUB_OTHER[l][1], href=TL.HUB_PATH[l], lang=l) for l in TL.LANGS if l != lang]
        main = env.get_template("tools_hub.html").render(ui=ui, pitch=pitch_offer(lang, "feedback"), h=dict(h, body=Markup(body), h1_html=hinted(h.get("h1_hint") or h["h1"])), tools=tool_list(lang), other_hubs=other_hubs)
        jl = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": h["h1"], "description": h["description"], "inLanguage": lang, "url": SITE + hub_path,
               "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + t["path"][lang], "name": t["name"][lang]} for i, t in enumerate(TL.TOOLS)]}},
              crumbs_ld([(ui["home_label"], S.HOMES[lang]), (ui["tools_label"], hub_path)])]
        add_page(path=hub_path, lang=lang, title=h["title"], description=h["description"], main=main, alt_key="hub-tools", nav_current="tools", css=["core.css", "tools.css"], jsonld=jl,
                 og_image=f"/assets/og/{lang}-tools.png", og_args=dict(title=h["h1"], kicker=ui["tools_label"], readout="−14.0 LUFS  −0.3 dBTP", lang=lang, fallback=(TL.HUB["en"]["h1"], "Tools", "−14.0 LUFS  −0.3 dBTP")))


# ---------------------------------------------------------------- home
SVG_ICONS = {
    "fiverr": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M13.5 8.2h-1.1c-.9 0-1.4.5-1.4 1.4v.6H9.6v1.6H11V17h1.8v-5.2h2.1V17h1.8v-6.8h-3.9v-.4c0-.3.2-.5.5-.5h.2z" fill="currentColor"/></svg>',
    "soundbetter": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M7 13v-2M10 16V8M13 14v-4M16 17V7" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
    "whatsapp": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.6.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.8-1.4a.5.5 0 0 0 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.7-1.2 2.2 2.2 0 0 0 .2-1.2c-.1-.1-.3-.2-.5-.3z"/></svg>',
    "telegram": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.9 4.3 18.7 19.4c-.2 1-.9 1.3-1.7.8l-4.8-3.5-2.3 2.2c-.3.3-.5.5-1 .5l.3-4.9 9-8.1c.4-.3-.1-.5-.6-.2L6.4 13.2l-4.7-1.5c-1-.3-1-1 .2-1.5l18.4-7.1c.9-.3 1.6.2 1.6 1.2z"/></svg>',
}


def channels_html(lang):
    out = []
    if CFG.get("whatsapp"):
        out.append(f'<a href="https://wa.me/{CFG["whatsapp"]}" rel="noopener" target="_blank">{SVG_ICONS["whatsapp"]}<span>WhatsApp</span></a>')
    if CFG.get("telegram"):
        out.append(f'<a href="https://t.me/{CFG["telegram"]}" rel="noopener" target="_blank">{SVG_ICONS["telegram"]}<span>Telegram</span></a>')
    label = {"en": "Also on", "it": "Anche su", "de": "Auch auf", "es": "También en"}[lang]
    out.append(f'<a href="{CFG["fiverr"]}" rel="noopener" target="_blank">{SVG_ICONS["fiverr"]}<span>{label} Fiverr</span></a>')
    out.append(f'<a href="{CFG["soundbetter"]}" rel="noopener" target="_blank">{SVG_ICONS["soundbetter"]}<span>{label} SoundBetter</span></a>')
    return Markup("".join(out))


def float_html():
    out = []
    if CFG.get("whatsapp"):
        out.append(f'<a href="https://wa.me/{CFG["whatsapp"]}" rel="noopener" target="_blank" aria-label="WhatsApp">{SVG_ICONS["whatsapp"]}</a>')
    if CFG.get("telegram"):
        out.append(f'<a href="https://t.me/{CFG["telegram"]}" rel="noopener" target="_blank" aria-label="Telegram">{SVG_ICONS["telegram"]}</a>')
    return Markup("".join(out)) if out else None


def hub_img(a):
    """First real photo of an article, resized for a hub card; None when the article has no picture."""
    im = a["soup"].select_one("figure.fig-web img, figure.fig-plugin img") or a["soup"].find("img")
    if not im or not im.get("src"):
        return None
    src = im["src"]
    if src.startswith("/.netlify/images"):
        src = re.sub(r"([?&](?:amp;)?)w=\d+", r"\1w=720", src)
    fig = im.find_parent("figure")
    cls = fig.get("class", []) if fig else []
    photo = "fig-web" in cls or "fig-plugin--wide" in cls or "fig-plugin--strip" in cls
    return dict(src=src, alt=im.get("alt", ""), contain=not photo)


def read_card(a):
    """An article as a small card with its own picture: keep reading, service pages, guides of a tool."""
    img = hub_img(a)
    return dict(href=a["path"], title=a["title"], cat=a["cat"], cat_label=a["cat_label"], minutes=a["minutes"], img=img, cover=None if img else post_cover(a))


def post_cover(a):
    """Cover for an article card: an original level trace drawn from the article's slug, so every card has its own."""
    import math
    import random
    rnd = random.Random(a["group"])
    n, w, h = 46, 320, 180
    bursts = [(rnd.uniform(.06, .94), rnd.uniform(.05, .2), rnd.uniform(.45, 1)) for _ in range(rnd.randint(2, 4))]
    vals = []
    for i in range(n):
        x = i / (n - 1)
        v = .1 + sum(a * math.exp(-((x - c) / wd) ** 2) for c, wd, a in bursts)
        vals.append(v * rnd.uniform(.72, 1.12))
    top = max(vals)
    vals = [max(.05, v / top) for v in vals]
    hot = set(sorted(range(n), key=lambda i: vals[i], reverse=True)[:4])
    bars = []
    for i, v in enumerate(vals):
        bh = round(v * 118, 1)
        bars.append(f'<rect x="{round(18 + i * (w - 36) / n, 1)}" y="{round(h / 2 - bh / 2, 1)}" width="3.4" height="{bh}" rx="1.7"{" class=\"is-hot\"" if i in hot else ""}/>')
    return Markup(f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" role="presentation"><line x1="0" y1="{h / 2 - 59}" x2="{w}" y2="{h / 2 - 59}"/>{"".join(bars)}</svg>')


HOME_PROOF = {
    "en": [("4.9", "st_rating"), ("66", "Countries served"), ("1,200+", "st_tracks"), ("15+", "st_years")],
    "it": [("4,9", "st_rating"), ("66", "Paesi serviti"), ("1.200+", "st_tracks"), ("15+", "st_years")],
    "de": [("4,9", "st_rating"), ("66", "Länder mit Kunden"), ("1.200+", "st_tracks"), ("15+", "st_years")],
    "es": [("4,9", "st_rating"), ("66", "Países atendidos"), ("1.200+", "st_tracks"), ("15+", "st_years")],
}


AB_DIR = "assets/audio/prima-dopo"
AB_TEXT = {
    "en": dict(lufs="LUFS", lufs_note="integrated loudness of the file", h2="Before and after.", lead="Tracks as they arrived and as they left the studio. Press play and switch between the two while the music runs: same spot, each at its own level.", pick="Choose a track", spotify="The full playlist is on Spotify.", before="Before", after="After", version="Version", play="Play", pause="Pause", seek="Position", match="Matched loudness", loading="Loading…", error="This track cannot be played right now.",
               note="Same track, same spot: switch between before and after while it plays.", tracks="Before and after tracks",
               service=dict(mix_master="Mix and master", mastering="Mastering", stem="Stem mastering")),
    "it": dict(lufs="LUFS", lufs_note="loudness integrata del file", h2="Prima e dopo.", lead="I brani come sono arrivati e come sono usciti dallo studio. Premi play e passa da uno all’altro mentre la musica scorre: stesso punto, ognuno al suo volume.", pick="Scegli un brano", spotify="La playlist completa è su Spotify.", before="Prima", after="Dopo", version="Versione", play="Riproduci", pause="Pausa", seek="Posizione", match="Stesso volume", loading="Carico…", error="Questo brano ora non si può riprodurre.",
               note="Stesso brano, stesso punto: passa da prima a dopo mentre suona.", tracks="Brani prima e dopo",
               service=dict(mix_master="Mix e master", mastering="Mastering", stem="Stem mastering")),
    "de": dict(lufs="LUFS", lufs_note="integrierte Lautheit der Datei", h2="Vorher und nachher.", lead="Tracks, wie sie ins Studio kamen und wie sie es verlassen haben. Drück auf Play und wechsle, während die Musik läuft: dieselbe Stelle, jede Version in ihrer eigenen Lautstärke.", pick="Track wählen", spotify="Die ganze Playlist gibt es auf Spotify.", before="Vorher", after="Nachher", version="Version", play="Abspielen", pause="Pause", seek="Position", match="Gleiche Lautstärke", loading="Lädt…", error="Dieser Track lässt sich gerade nicht abspielen.",
               note="Derselbe Track, dieselbe Stelle: Wechsle beim Hören zwischen vorher und nachher.", tracks="Tracks vorher und nachher",
               service=dict(mix_master="Mix und Master", mastering="Mastering", stem="Stem-Mastering")),
    "es": dict(lufs="LUFS", lufs_note="sonoridad integrada del archivo", h2="Antes y después.", lead="Los temas tal como llegaron y tal como salieron del estudio. Dale al play y cambia de uno a otro mientras suena: el mismo punto, cada uno a su volumen.", pick="Elige un tema", spotify="La playlist completa está en Spotify.", before="Antes", after="Después", version="Versión", play="Reproducir", pause="Pausa", seek="Posición", match="Mismo volumen", loading="Cargando…", error="Este tema no se puede reproducir ahora.",
               note="El mismo tema, el mismo punto: cambia entre antes y después mientras suena.", tracks="Temas antes y después",
               service=dict(mix_master="Mezcla y master", mastering="Mastering", stem="Stem mastering")),
}


AB_CACHE = B / ".ab_cache.json"


def ab_analyse(path):
    """Loudness (LUFS), length and level along the track (480 steps, thousandths of full scale) for one file, cached on name, size and date."""
    import subprocess
    import numpy as np
    st = path.stat()
    key = f"{path.name}:{st.st_size}:{int(st.st_mtime)}"
    cache = json.loads(AB_CACHE.read_text()) if AB_CACHE.exists() else {}
    if "rms" in cache.get(key, {}):
        return cache[key]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", "8000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32)
    n = 480
    step = max(1, len(x) // n)
    rms = np.sqrt((x[: step * n].reshape(n, step) ** 2).mean(1))
    lufs = None
    log = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[0-9.]+) LUFS", log)
    if m:
        lufs = float(m[-1])
    out = dict(rms=[int(round(float(v) * 1000)) for v in rms], lufs=lufs, dur=round(len(x) / 8000, 2))
    cache = {k: v for k, v in cache.items() if not k.startswith(path.name + ":")}
    cache[key] = out
    AB_CACHE.write_text(json.dumps(cache))
    return out


def ab_waves(before, after):
    """The two waveforms of a pair, on the same scale: the loudest moment of the two is the full height.
    So the louder version is taller, as you hear it, and a loud master still shows its movement instead of a flat block."""
    import base64
    top = max(max(before), max(after)) or 1
    return [base64.b64encode(bytes(int(round((v / top) ** 0.8 * 255)) for v in x)).decode() for x in (before, after)]


def ab_items():
    f = B / "prima_dopo.yaml"
    return (yaml.safe_load(f.read_text()) or {}).get("tracks") or [] if f.exists() else []


def ab_tracks():
    """Before/after pairs listed in _build/prima_dopo.yaml. An empty list keeps the Spotify playlist on the home."""
    out = []
    for t in ab_items():
        for k in ("title", "before", "after"):
            if not t.get(k):
                sys.exit(f"prima_dopo.yaml: manca '{k}' in {t}")
        for k in ("before", "after"):
            if not (ROOT / AB_DIR / t[k]).exists():
                sys.exit(f"prima_dopo.yaml: file non trovato: {AB_DIR}/{t[k]}")
        if t.get("service", "mix_master") not in AB_TEXT["en"]["service"]:
            sys.exit(f"prima_dopo.yaml: service non valido in {t['title']}")
        fb, fa = ab_analyse(ROOT / AB_DIR / t["before"]), ab_analyse(ROOT / AB_DIR / t["after"])
        dur, (env_b, env_a) = min(fb["dur"], fa["dur"]), ab_waves(fb["rms"], fa["rms"])
        out.append(dict(title=t["title"], artist=t.get("artist", ""), genre=t.get("genre", ""), service=t.get("service", "mix_master"),
                        before=f"/{AB_DIR}/{quote(t['before'])}", after=f"/{AB_DIR}/{quote(t['after'])}",
                        env_b=env_b, env_a=env_a, lufs_b=fb["lufs"], lufs_a=fa["lufs"], dur=dur, dur_txt=f"{int(dur) // 60}:{int(dur) % 60:02d}"))
    return out


HOME_V3 = {
    "en": dict(
        home_city="Milan", kicker="Mix and mastering engineer · Milan", drag_hint="Drag the globe to spin it.", countries_label="Countries I have worked for",
        h1="Release-ready.", h1a="Your track,", h1b="mixed and mastered.", id_role="Apple Digital Masters certified",
        lead="Hybrid analog studio in Milan. Send your stems or your mix and get back a record that is balanced, deep and ready for Spotify, the club and radio.",
        cta1="Send a track", adm_label="Certified engineer", pf_label="Masters ready for every platform", adm_more="What it means", manifesto_label="How I work", end_label="Platforms and Instagram", dsp_label="Where your music is released", dsp_more="And on", dsp_and="and", ig_cta="Follow on Instagram",
        ig_text="The vocal chains behind well-known records, sound seen up close and short explanations of mixing and mastering.",
        manifesto="A track comes in as a mix and leaves as a record. Balanced, as loud as it should be, the same on headphones, in a club and in the car. I work on it myself from start to finish, with a real analog chain and fifteen years of listening.",
        lb_h2="Built for labels.", lb_intro="One engineer for the whole catalogue. Clear timing and pricing before we start.",
        lb_facts=[("48 hours", "to master a single"), ("3-5 days", "to mix and master from the stems"), ("Custom", "quote and schedule for EPs, albums and catalogues"), ("4 languages", "English, Italian, German and Spanish")],
        lb_cta="Ask for a catalogue quote"),
    "it": dict(
        home_city="Milano", kicker="Ingegnere del suono e fonico · Milano", drag_hint="Trascina il globo per farlo girare.", countries_label="Paesi per cui ho lavorato",
        h1="Pronto per l’uscita.", h1a="Il tuo brano,", h1b="mixato e masterizzato.", id_role="Certificato Apple Digital Masters",
        lead="Studio ibrido analogico a Milano. Mandami le tracce o il mix: ti torna un disco bilanciato, profondo e pronto per Spotify, club e radio.",
        cta1="Invia un brano", adm_label="Fonico certificato", pf_label="Master pronti per tutte le piattaforme", adm_more="Cosa significa", manifesto_label="Come lavoro", end_label="Piattaforme e Instagram", dsp_label="Dove esce la tua musica", dsp_more="E anche su", dsp_and="e", ig_cta="Seguimi su Instagram",
        ig_text="Le catene vocali dei dischi famosi, il suono visto da vicino e brevi spiegazioni di mix e mastering.",
        manifesto="Un brano entra come mix ed esce come disco. Bilanciato, forte quanto deve esserlo, uguale in cuffia, in club e in macchina. Lo lavoro io dall’inizio alla fine, con una catena analogica vera e quindici anni di ascolto.",
        lb_h2="Fatto per le etichette.", lb_intro="Un solo fonico per tutto il catalogo. Tempi e prezzi chiari prima di iniziare.",
        lb_facts=[("48 ore", "per il mastering di un singolo"), ("3-5 giorni", "per mix e master dalle tracce"), ("Su misura", "offerta e calendario per EP, album e cataloghi"), ("4 lingue", "italiano, inglese, tedesco e spagnolo")],
        lb_cta="Chiedi un’offerta per il catalogo"),
    "de": dict(
        home_city="Mailand", kicker="Mixing- und Mastering-Engineer · Mailand", drag_hint="Zieh den Globus, um ihn zu drehen.", countries_label="Länder, für die ich gearbeitet habe",
        h1="Bereit für den Release.", h1a="Dein Track,", h1b="gemischt und gemastert.", id_role="Apple Digital Masters zertifiziert",
        lead="Hybrides Analogstudio in Mailand. Schick mir deine Spuren oder deinen Mix und du bekommst eine Platte zurück, die ausgewogen, tief und bereit für Spotify, Club und Radio ist.",
        cta1="Track senden", adm_label="Zertifizierter Engineer", pf_label="Master bereit für jede Plattform", adm_more="Was das bedeutet", manifesto_label="So arbeite ich", end_label="Plattformen und Instagram", dsp_label="Wo deine Musik erscheint", dsp_more="Und auf", dsp_and="und", ig_cta="Auf Instagram folgen",
        ig_text="Die Vocal Chains bekannter Platten, Klang aus der Nähe und kurze Erklärungen zu Mixing und Mastering.",
        manifesto="Ein Track kommt als Mix und geht als Platte. Ausgewogen, so laut wie er sein soll, gleich auf Kopfhörern, im Club und im Auto. Ich bearbeite ihn selbst von Anfang bis Ende, mit einer echten Analogkette und fünfzehn Jahren Hörerfahrung.",
        lb_h2="Gemacht für Labels.", lb_intro="Ein Engineer für den ganzen Katalog. Klare Zeiten und Preise, bevor wir anfangen.",
        lb_facts=[("48 Stunden", "für das Mastering einer Single"), ("3-5 Tage", "für Mix und Master aus den Spuren"), ("Individuell", "Angebot und Zeitplan für EPs, Alben und Kataloge"), ("4 Sprachen", "Deutsch, Englisch, Italienisch und Spanisch")],
        lb_cta="Angebot für den Katalog anfragen"),
    "es": dict(
        home_city="Milán", kicker="Ingeniero de mezcla y mastering · Milán", drag_hint="Arrastra el globo para girarlo.", countries_label="Países para los que he trabajado",
        h1="Listo para publicar.", h1a="Tu tema,", h1b="mezclado y masterizado.", id_role="Certificado Apple Digital Masters",
        lead="Estudio híbrido analógico en Milán. Envíame tus pistas o tu mezcla y te devuelvo un disco equilibrado, profundo y listo para Spotify, el club y la radio.",
        cta1="Envía un tema", adm_label="Ingeniero certificado", pf_label="Masters listos para todas las plataformas", adm_more="Qué significa", manifesto_label="Cómo trabajo", end_label="Plataformas e Instagram", dsp_label="Dónde se publica tu música", dsp_more="Y también en", dsp_and="y", ig_cta="Seguir en Instagram",
        ig_text="Las cadenas vocales de discos conocidos, el sonido visto de cerca y explicaciones breves de mezcla y mastering.",
        manifesto="Un tema entra como mezcla y sale como disco. Equilibrado, tan fuerte como debe ser, igual en auriculares, en el club y en el coche. Lo trabajo yo de principio a fin, con una cadena analógica real y quince años de escucha.",
        lb_h2="Hecho para sellos.", lb_intro="Un solo ingeniero para todo el catálogo. Plazos y precios claros antes de empezar.",
        lb_facts=[("48 horas", "para masterizar un single"), ("3-5 días", "para mezcla y master desde las pistas"), ("A medida", "presupuesto y calendario para EP, álbumes y catálogos"), ("4 idiomas", "español, inglés, italiano y alemán")],
        lb_cta="Pide un presupuesto para el catálogo"),
}


# Where the masters go. Names only, set in the site's own type: no third-party logos.
# Every store and streaming service a master is released on, in the order they are shown. The first eight are the band under the hero; the whole list closes the home.
# A service shows its official logo as soon as the file is in assets/img/platforms/, named by the slug below (.svg, .png or .webp) and used exactly as the service
# supplies it. Until then its name is set in type: the logos are trademarks and are never redrawn here.
DSPS = [("Spotify", "spotify"), ("Apple Music", "apple-music"), ("YouTube Music", "youtube-music"), ("Tidal", "tidal"), ("Deezer", "deezer"), ("Beatport", "beatport"),
        ("SoundCloud", "soundcloud"), ("Bandcamp", "bandcamp"), ("Traxsource", "traxsource"), ("Pandora", "pandora"), ("Audiomack", "audiomack"), ("Amazon Music", "amazon-music"),
        ("Qobuz", "qobuz"), ("Juno Download", "juno-download"), ("Anghami", "anghami"), ("Boomplay", "boomplay"), ("JioSaavn", "jiosaavn"), ("KKBOX", "kkbox")]
DSP_DIR = "assets/img/platforms"
# One-colour marks, one .svg per slug in the icons folder: shown before the name, in the colour of the page. Those in the repository come from
# Simple Icons 16.41 (CC0); the marks themselves belong to their owners. The build gathers them into one file, so the page asks for them once.
DSP_ICONS = DSP_DIR + "/icons"
DSP_SPRITE = DSP_DIR + "/icons.svg"
_DSP_MARKS = None


def dsp_marks():
    global _DSP_MARKS
    if _DSP_MARKS is None:
        syms = []
        for f in sorted((ROOT / DSP_ICONS).glob("*.svg")):
            s = f.read_text()
            vb = re.search(r'viewBox\s*=\s*"([^"]+)"', s)
            inner = re.sub(r"<title>.*?</title>", "", re.search(r"<svg[^>]*>(.*)</svg>", s, re.S).group(1), flags=re.S).strip()
            syms.append(f'<symbol id="{f.stem}" viewBox="{vb.group(1) if vb else "0 0 24 24"}">{inner}</symbol>')
        if syms:
            (ROOT / DSP_SPRITE).write_text('<svg xmlns="http://www.w3.org/2000/svg">' + "".join(syms) + "</svg>\n")
        _DSP_MARKS = {f.stem for f in (ROOT / DSP_ICONS).glob("*.svg")}
    return _DSP_MARKS


def _logo_size(path):
    """Width and height of a logo file, so the page keeps its place before the image loads."""
    try:
        if path.suffix == ".svg":
            head = path.read_text(errors="ignore")[:6000]
            m = re.search(r'viewBox\s*=\s*["\']\s*[-\d.eE]+[\s,]+[-\d.eE]+[\s,]+([\d.eE]+)[\s,]+([\d.eE]+)', head)
            if not m:
                w, h = (re.search(r'<svg[^>]*?\s%s\s*=\s*["\']([\d.]+)' % k, head) for k in ("width", "height"))
                m = w and h and re.match(r"(.+) (.+)", f"{w.group(1)} {h.group(1)}")
            return (float(m.group(1)), float(m.group(2))) if m else None
        from PIL import Image
        with Image.open(path) as im:
            return tuple(float(x) for x in im.size)
    except Exception:
        return None


def dsp_list():
    """The services with, for those whose file is there, the logo and the height it is shown at: a wide wordmark is set lower than a square mark so they carry the same weight."""
    out = []
    for name, slug in DSPS:
        f = next((ROOT / DSP_DIR / f"{slug}.{ext}" for ext in ("svg", "png", "webp") if (ROOT / DSP_DIR / f"{slug}.{ext}").exists()), None)
        d = dict(name=name, slug=slug, logo=None, icon=slug in dsp_marks())
        if f:
            size = _logo_size(f)
            ratio = size[0] / size[1] if size and size[1] else 4.0
            d.update(logo=f"/{DSP_DIR}/{f.name}", w=round(size[0]) if size else None, h=round(size[1]) if size else None, lh=round(min(34.0, max(18.0, (2704.0 / ratio) ** 0.5)), 1))
        out.append(d)
    return out


def countries(lang):
    """The client countries of the globe as (code, name), in alphabetical order: the globe lights each one up in this list."""
    codes = [c[0] for c in json.loads((B / "js" / "globe-cities.json").read_text())["cities"]]
    try:
        from babel import Locale
        terr = Locale(lang).territories
        names = [(c, terr.get(c, c)) for c in codes]
    except Exception:
        names = [(c, c) for c in codes]
    key = lambda x: "".join(ch for ch in unicodedata.normalize("NFD", x[1].lower()) if not unicodedata.combining(ch))
    return sorted(names, key=key)


def listen_text(lang):
    """Texts of the before/after section. The sentence counts the tracks, and the list takes the columns that leave the fewest gaps."""
    t, n = HT.LISTEN[lang], len(ab_items())
    return dict(t, lead=t["lead"].format(n=HT.number(lang, n)), cols=min((5, 4), key=lambda c: -n % c), playlist=S.SPOTIFY_PLAYLIST)


def home_pages(arts):
    ab = ab_tracks()
    for lang in S.LANGS:
        s = form_strings(lang); s["units"] = S.UNITS[lang]
        t = s["t"]
        s.update(steps=t["steps"], sv_h2=t["sv_h2"], faqs=SX.faqs(lang, s["faqs"]))
        pd = PD.PRODUCTION[lang]
        ui = ui_for(lang)
        cl = S.CONTENT_LANG[lang]
        pool = sorted([a for a in arts if a["lang"] == S.ARTICLE_LANG[lang]], key=lambda a: (a["date"], -a["order"]), reverse=True)
        posts = [a for a in pool if a["cat"] == "news"][:2] + [a for a in pool if a["cat"] != "news"][:3]
        proof = [(v, S.COSMOS[lang].get(k, k)) for v, k in HOME_PROOF[lang]]
        posts = [dict(href=a["path"], title=a["title"], cat=a["cat"], img=hub_img(a), cover=post_cover(a), dek=a["dek"], cat_label=S.CATS[a["cat"]][lang] if lang in S.CATS[a["cat"]] else a["cat_label"], date=a["date"], date_label=S.date_label(a["date"], lang)) for a in posts]
        by_index = {SV.SVC_INDEX[x["key"]]: x["href"] for x in service_links(lang)}
        s["services"] = [dict(sv, href=by_index[i]) for i, sv in enumerate(with_offers(lang, s["services"]))]
        s["sv_more"] = SV.UI[lang]["details"]
        adm = next((a for a in pool if "apple-digital-masters" in a["path"]), None)
        o = HT.OPEN[lang]
        lt = listen_text(lang)
        open_json = Markup(json.dumps(dict(track=HT.OPEN_TRACK, raw=o["raw"], steps=o["steps"], done=o["done"], now=t["now"], again=o["again"], play=o["play"], note=o["note"],
                                           playLabel=o["play"], pause=AB_TEXT[lang]["pause"], error=AB_TEXT[lang]["error"]), ensure_ascii=False).replace("</", "<\\/"))
        main = env.get_template("home.html").render(o=o, lt=lt, open_json=open_json, dsps=dsp_list(), instagram=CFG.get("instagram"), ig_handle=(CFG.get("instagram") or "").rstrip("/").rsplit("/", 1)[-1],
                                                     ui=ui, adm_href=adm["path"] if adm else None, asset_v=V,
                                                     s=s, c=S.COSMOS[lang], lang=lang, reviews=[RV.card(x, lang) for x in RV.HOME[lang]], tools=tool_list(lang if lang in TL.LANGS else cl), posts=posts, channels=channels_html(lang),
                                                     meter_href=ui["meter_href"], tools_href=ui["tools_href"], privacy_href=ui["privacy_href"], form_action=form_action(lang), sell=SELL[lang],
                                                     codes=S.CLIENT_CODES, genres=GN.tiles(lang), gu=GN.UI[lang], label_quote=RV.card(RV.LABELS, lang), playlist=S.SPOTIFY_PLAYLIST, proof=proof, ab=ab, abt=AB_TEXT[lang], v=HOME_V3[lang], near=RV.card(RV.NEAR[lang], lang), countries=countries(lang), about=AB.ABOUT[lang],
                                                     prod=pd)
        org = {"@context": "https://schema.org", "@type": "ProfessionalService", "@id": SITE + "/#service", "name": "Angelo Pillon, mixing and mastering",
               "description": s["description"], "url": SITE + S.HOMES[lang], "image": SITE + "/assets/img/studio-1-1400.jpg", "logo": SITE + "/assets/img/icon-512.png",
               "address": {"@type": "PostalAddress", "addressLocality": "Milano", "addressCountry": "IT"}, "areaServed": "Worldwide", "knowsLanguage": ["en", "it", "de", "es"],
               "founder": PERSON, "sameAs": [CFG["fiverr"], CFG["soundbetter"]] + ([CFG["instagram"]] if CFG.get("instagram") else []), **({"vatID": "IT" + CFG["piva"]} if CFG.get("piva") else {}),
               "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": sv["name"]}, "priceSpecification": {"@type": "PriceSpecification", "minPrice": sv["p"], "priceCurrency": "USD"}} for sv in s["services"]]}
        faq = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faqs"]]}
        site = {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "name": "Angelo Pillon", "alternateName": "angelopillon.com", "url": SITE + "/", "inLanguage": lang, "publisher": {"@id": SITE + "/#angelo"}}
        add_page(path=S.HOMES[lang], lang=lang, title=s["title"], description=s["description"], main=Markup(main), alt_key="home", jsonld=[org, faq, site],
                 scripts=["/assets/js/home.js"], css=["core.css", "pages.css"], og_image=f"/assets/og/{lang}-home.png", og_title=s["title"],
                 og_args=dict(title=o["h1a"] + " " + o["h1b"], kicker={"en": "Mixing and mastering", "it": "Mix e mastering", "de": "Mixing und Mastering", "es": "Mezcla y mastering"}[lang], readout=""),
                 body_class="is-home", contact_here=True)


def about_pages():
    """Chi sono / About: the path from the conservatory to the studio in Milan."""
    for lang in S.LANGS:
        a = AB.ABOUT[lang]
        main = env.get_template("about.html").render(ui=ui_for(lang), cta=HT.OPEN[lang]["cta"], tx=SX.TX[lang], a=a, lang=lang, contact_href=S.HOMES[lang] + "#contact", services_href=S.HOMES[lang] + "#services")
        person = dict(PERSON, description=a["faqs"][0][1], image=SITE + "/assets/img/angelo-ritratto-800.jpg",
                      knowsAbout=PERSON["knowsAbout"] + ["Phase and mono compatibility", "Stereo imaging", "Piano", "Rock guitar", "Blues guitar", "Live performance",
                                                         "Music production", "Hip hop production", "Techno production", "Sound engineering", "Session guitar recording"])
        page = {"@context": "https://schema.org", "@type": ["AboutPage", "ProfilePage"], "name": a["title"], "description": a["description"], "url": SITE + a["path"],
                "inLanguage": lang, "mainEntity": person}
        faq = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
               "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in a["faqs"]]}
        jl = [page, faq, crumbs_ld([(a["home"], S.HOMES[lang]), (a["crumb"], a["path"])])]
        add_page(path=a["path"], lang=lang, title=a["title"] + " | Angelo Pillon" if "Angelo Pillon" not in a["title"] else a["title"], description=a["description"], main=Markup(main),
                 alt_key="about", nav_current="about", jsonld=jl, og_image="/assets/og/about-ritratto.jpg", og_title=a["h1"] + " " + a["h1b"], body_class="is-about", css=["core.css", "pages.css"])


def production_pages():
    """Produzione e arrangiamento: production built around real guitars, with the instruments and the tech specs."""
    for lang in S.LANGS:
        p = PD.PRODUCTION[lang]
        main = env.get_template("production.html").render(p=p, lang=lang, contact_href=S.HOMES[lang] + "?s=prod#contact", services_href=S.HOMES[lang] + "#services")
        svc = {"@context": "https://schema.org", "@type": "Service", "name": p["crumb"], "serviceType": "Music production and arrangement", "description": p["description"],
               "url": SITE + p["path"], "inLanguage": lang, "areaServed": "Worldwide",
               "provider": STUDIO,
               "hasOfferCatalog": {"@type": "OfferCatalog", "name": p["crumb"],
                                   "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": t, "description": d}} for t, d in p["sv"]]}}
        jl = [svc, crumbs_ld([(p["home"], S.HOMES[lang]), (p["crumb"], p["path"])])]
        add_page(path=p["path"], lang=lang, title=p["title"], description=p["description"], main=Markup(main), alt_key="production", nav_current="production",
                 jsonld=jl, og_image="/assets/og/produzione-chitarra.jpg", og_title=p["h1"] + " " + p["h1b"], body_class="is-production", css=["core.css", "pages.css"])


def production_og():
    """Share image of the production page: the guitar photo of Chi sono, cropped to 1200 x 630."""
    dest = ROOT / "assets/og/produzione-chitarra.jpg"
    if dest.exists() and "--force-og" not in sys.argv:
        return
    im = Image.open(ROOT / "assets/img/foto/chitarra-1600.jpg").convert("RGB")
    w, h = im.size
    ch = round(w * 630 / 1200)
    top = max(0, (h - ch) // 2)
    im.crop((0, top, w, top + ch)).resize((1200, 630), Image.LANCZOS).save(dest, "JPEG", quality=84, optimize=True, progressive=True)


# ---------------------------------------------------------------- service pages
def service_pages(arts):
    ab = ab_tracks()
    for lang in S.LANGS:
        ui = ui_for(lang)
        u = SV.UI[lang]
        home = S.HOME[lang]
        proof = [(v, S.COSMOS[lang].get(k, k)) for v, k in HOME_PROOF[lang]]
        pool = [a for a in arts if a["lang"] == S.ARTICLE_LANG[lang]]
        links = service_links(lang)
        for k in SV.ORDER:
            p = SV.PAGES[lang][k]
            card = with_offers(lang, home["services"])[SV.SVC_INDEX[k]]
            tx = SX.TX[lang]
            wanted = SV.RELATED[k]
            related = sorted([a for a in pool if a["group"] in wanted or a["slug"] in wanted], key=lambda a: min(wanted.index(x) for x in (a["group"], a["slug"]) if x in wanted))[:4]
            related = [read_card(a) for a in related]
            # the before/after pairs are mixes and masters: they are not shown on the page that sells a written report
            player = ab if k != "feedback" else None
            shown = dict(p, sections=[(h, [genre_links(t, lang) for t in ps]) for h, ps in p["sections"]])
            main = env.get_template("service.html").render(ui=ui, u=u, p=shown, card=card, key=k, cta=HT.OPEN[lang]["cta"], lt=listen_text(lang), photo_alt=home["e_alt2" if k in ("mix", "feedback") else "e_alt"], proof=proof, steps=FEEDBACK_STEPS[lang] if k == "feedback" else tx["steps"], others=[o for o in links if o["key"] != k],
                                                          related=related, ct_h2=tx["ct_h2_mix" if k in ("master", "feedback") else "ct_h2"], ct_intro=tx["ct_intro"], tx=tx, near=RV.card((RV.NEAR_FEEDBACK if k == "feedback" else RV.NEAR)[lang], lang), lang=lang, ab=player, abt=AB_TEXT[lang], quotes=[RV.card(x, lang) for x in ([RV.SERVICE_OWN[lang][k]] if lang in RV.SERVICE_OWN else []) + RV.SERVICE[k]],
                                                          rv_h2=home["rv_h2"], rv_intro=home["rv_intro"], sell=dict(SELL[lang], next=NEXT_FEEDBACK[lang]) if k == "feedback" else SELL[lang], fs=form_strings(lang), form_action=form_action(lang), channels=channels_html(lang),
                                                          genres=GN.tiles(lang) if k in ("mix", "master") else None, gu=dict(GN.UI[lang], others=GN.UI[lang]["h2"].rstrip(".")))
            prices = [card["p"]] + [int(re.sub(r"[^0-9]", "", pr)) for _, pr in card["tiers"]]
            svc = {"@context": "https://schema.org", "@type": "Service", "name": p["h1"], "serviceType": p["name"], "description": p["description"], "url": SITE + p["path"],
                   "inLanguage": lang, "areaServed": "Worldwide", "provider": STUDIO,
                   "offers": {"@type": "AggregateOffer", "priceCurrency": "USD", "lowPrice": str(min(prices)), "highPrice": str(max(prices)), "offerCount": str(max(1, len(card["tiers"])))}}
            faq = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faqs"]]}
            add_page(path=p["path"], lang=lang, title=p["title"], description=p["description"], main=main, alt_key="svc-" + k, nav_current="services", body_class="is-service", css=["core.css", "pages.css"],
                     scripts=(["/assets/js/home.js"] if player else []), contact_here=True,
                     jsonld=[svc, faq, crumbs_ld([(ui["home_label"], S.HOMES[lang]), (p["name"], p["path"])])],
                     og_image=f"/assets/og/{lang}-svc-{k}.png", og_title=p["h1"], og_args=dict(title=p["h1"], kicker=card["price"], readout=card["time"], art=f"macro/{k}-1600.webp"))


# ---------------------------------------------------------------- genre pages
def genre_pages(arts):
    """One page for each genre and language: the same shop as a service page, with the tracks, the way of working and the questions of that music."""
    ab = {t["title"]: t for t in ab_tracks()}
    for lang in S.LANGS:
        ui, u, tx, gu, home = ui_for(lang), SV.UI[lang], SX.TX[lang], GN.UI[lang], S.HOME[lang]
        offers = with_offers(lang, home["services"])
        mix, master = offers[SV.SVC_INDEX["mix"]], offers[SV.SVC_INDEX["master"]]
        # the price list of a genre page says both things: the full mix, and the master alone for who has the mix already
        card = dict(mix, tiers=mix["tiers"] + [(label, price) for label, (_, price) in zip(gu["solo"], master["tiers"])], pack_price=master["pack_price"], pack_was=master["pack_was"])
        proof = [(v, S.COSMOS[lang].get(k, k)) for v, k in HOME_PROOF[lang]]
        pool = [a for a in arts if a["lang"] == S.ARTICLE_LANG[lang]]
        for k in GN.ORDER:
            p = GN.PAGES[lang][k]
            tracks = [ab[t] for t in GN.TRACKS[k]]   # none yet: the page goes without the player
            lt = dict(listen_text(lang), h2=p["listen_h"], lead=p["listen_p"], cols=len(tracks), more=gu["all"]) if tracks else None
            shown = dict(p, sections=[(h, [genre_links(t, lang) for t in ps]) for h, ps in p["sections"]])
            wanted = GN.RELATED[k]
            related = sorted([a for a in pool if a["group"] in wanted or a["slug"] in wanted], key=lambda a: min(wanted.index(x) for x in (a["group"], a["slug"]) if x in wanted))[:4]
            keys = list(GN.QUOTES[k])
            own = GN.OWN.get(lang, {}).get(k)
            if own:
                keys.insert(1, own)
            main = env.get_template("service.html").render(ui=ui, u=dict(u, other_h=gu["services"]), p=shown, card=card, key=k, cta=HT.OPEN[lang]["cta"], lt=lt, photo_alt=home["e_alt"], proof=proof, steps=tx["steps"], others=service_links(lang),
                                                          related=[read_card(a) for a in related], ct_h2=tx["ct_h2"], ct_intro=tx["ct_intro"], tx=tx, near=RV.card(RV.NEAR[lang], lang), lang=lang, ab=tracks, abt=AB_TEXT[lang], quotes=[RV.card(x, lang) for x in keys],
                                                          rv_h2=home["rv_h2"], rv_intro=home["rv_intro"], sell=SELL[lang], fs=form_strings(lang), form_action=form_action(lang), channels=channels_html(lang), genres=GN.tiles(lang, k), rest=gu["rest"], gu=gu)
            prices = [int(re.sub(r"[^0-9]", "", pr)) for _, pr in card["tiers"]]
            svc = {"@context": "https://schema.org", "@type": "Service", "name": p["h1"], "serviceType": "Mixing and mastering", "category": GN.PAGES["en"][k]["name"], "description": p["description"], "url": SITE + p["path"], "inLanguage": lang, "areaServed": "Worldwide", "provider": STUDIO,
                   "offers": {"@type": "AggregateOffer", "priceCurrency": "USD", "lowPrice": str(min(prices)), "highPrice": str(max(prices)), "offerCount": str(len(card["tiers"]))}}
            faq = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faqs"]]}
            add_page(path=p["path"], lang=lang, title=p["title"], description=p["description"], main=main, alt_key="gen-" + k, nav_current="services", body_class="is-service", css=["core.css", "pages.css"], scripts=(["/assets/js/home.js"] if tracks else []), contact_here=True,
                     jsonld=[svc, faq, crumbs_ld([(ui["home_label"], S.HOMES[lang]), (p["name"], p["path"])])],
                     og_image=f"/assets/og/{lang}-gen-{k}.png", og_title=p["h1"], og_args=dict(title=p["h1"], kicker=card["price"], readout=card["time"], art=f"macro/{k}-1600.webp"))


# ---------------------------------------------------------------- legal + 404
def legal_pages():
    for lang, path, crumb, h1 in (("en", "/privacy-policy", "Privacy", "Privacy and cookie policy"), ("it", "/it/privacy", "Privacy", "Privacy e cookie policy")):
        src = (B / f"content/legal/privacy.{lang}.md").read_text()
        if ads_live():
            ads_md = (B / f"content/legal/ads.{lang}.md").read_text()
            src = src.replace("\n## 8. ", "\n" + ads_md + "\n## 8. ", 1)
            src = src.replace("Le funzioni pubblicitarie non sono attive e i dati non vengono usati per mostrarti annunci.", "Le funzioni pubblicitarie di Analytics non sono attive: questi dati statistici non vengono usati per mostrarti annunci.")
            src = src.replace("Advertising features are not enabled, and the data is not used to show you ads.", "Analytics advertising features are not enabled: these statistics are not used to show you ads.")
            src = src.replace("Google for analytics if you accept them,", "Google for analytics if you accept them and for the ads on the tools and articles,")
            src = src.replace("Netlify, Inc. per l’hosting e il modulo di contatto, Google per le statistiche se le accetti,", "Netlify, Inc. per l’hosting e il modulo di contatto, Google per le statistiche se le accetti e per gli annunci sugli strumenti e negli articoli,")
        tmp = B / f".privacy.{lang}.tmp.md"
        tmp.write_text(src)
        body = md_file(tmp)
        tmp.unlink()
        soup = BeautifulSoup(str(body), "html.parser")
        stack_tables(soup)
        main = env.get_template("page.html").render(ui=ui_for(lang), p=dict(crumb=crumb, h1=h1, lead=None, body=Markup(str(soup))))
        add_page(path=path, lang=lang, title=h1 + " | Angelo Pillon", description={"en": "How angelopillon.com handles personal data, cookies and the browser tools, under the GDPR.", "it": "Come angelopillon.com tratta dati personali, cookie e strumenti nel browser, secondo il GDPR."}[lang],
                 main=main, alt_key="privacy", css=["core.css", "reading.css"], og_image=f"/assets/og/{lang}-home.png")
    ui = ui_for("en")
    nf = Markup("""<section class="lost">
  <picture><source type="image/avif" srcset="/assets/img/stage/nero.avif"><img src="/assets/img/stage/nero.webp" alt="" width="1600" height="880" decoding="async"></picture>
  <div class="wrap">
    <h1>Nothing on this channel.</h1>
    <p class="lead">The page you asked for is not here. It may have moved when the site was rebuilt. <span lang="it">La pagina che cercavi non è qui.</span></p>
    <p class="btn-row"><a class="btn" href="/">Home</a><a class="btn btn--ghost" href="/articles">Articles</a><a class="btn btn--ghost" href="/tools/">Tools</a><a class="btn btn--ghost" href="/it/" lang="it">Italiano</a></p>
  </div>
</section>""")
    add_page(path="/404.html", lang="en", title="Page not found | Angelo Pillon", description="This page does not exist.", main=nf, noindex=True, og_image="/assets/og/en-home.png", sitemap=False, css=["core.css", "reading.css"])


# ---------------------------------------------------------------- reviews + story (Italian draft first)
def pitch_offer(lang, k):
    """One service as it is offered inside a tool or at the end of an article: question, answer, price, time, address."""
    site = S.SITE_LANG.get(lang, lang)
    card = S.HOME[site]["services"][SV.SVC_INDEX[k]]
    price, time = PT.SUMS[lang][k] if lang in PT.SUMS else (card["price"], card["time"])
    title, text = PT.PITCH[lang][k]
    href = SV.PAGES[site][k]["path"]
    return dict(k=k, title=title, text=text, price=price, time=time, href=href, go=href + "#contact", cta=PT.CTA[lang], cta_this=PT.CTA_THIS[lang], more=PT.MORE_SVC.get(lang, {}).get(k) or PT.MORE[lang])


def offer_cards(arts):
    """The call written inside each article becomes an offer: its own words, the photograph, the price and the time of the service, and the form with that service already chosen."""
    draw = env.get_template("_sell.html").module.pitch
    calls = {id(a): [c for c in a["soup"].select("div.callout") if c.select_one("a.cta")] for a in arts}
    service = {}
    for a in arts:
        if a["lang"] == "it" and calls[id(a)]:
            c = calls[id(a)][0]
            service[a["group"]] = PT.call_service(a["group"], c.select_one("a.cta")["href"], c.get_text(" ", strip=True))
    for a in arts:
        lang, k = a["lang"], service.get(a["group"], "mix")
        a["offer"] = not calls[id(a)]
        for c in calls[id(a)]:
            if k == "prod":
                pd = PD.PRODUCTION[lang]
                o = dict(k=k, price=SX.TX[lang]["custom"], time=SX.TX[lang]["custom_t"], href=pd["path"], go=S.HOMES[lang] + "?s=prod#contact", cta=PT.CTA_PROD[lang], more=PT.MORE[lang], text="")
            else:
                o = pitch_offer(lang, k)
            link = c.select_one("a.cta").extract()
            genre = GN.ARTICLES.get(a["group"])
            if genre and k in ("mix", "master"):
                o.update(href=GN.PAGES[lang][genre]["path"], more=GN.more(lang, genre), pic=genre)   # the way out of an article on a genre is the page of that genre
            elif "#" not in link["href"]:
                o["more"] = link.get_text(" ", strip=True)   # a link to the page of the service keeps its own words
            strong = c.find(["strong", "b"])
            if strong:
                o["title"] = strong.extract().get_text(" ", strip=True)
                rest = (c.find("p") or c).decode_contents().strip()
            else:
                m = re.match(r"(.+?[?!.])(?:\s+(.*))?$", " ".join(c.get_text(" ", strip=True).split()), re.S)
                o["title"], rest = m[1], m[2] or ""
            o["title"] = re.sub(r"[:.]$", "", o["title"]) if o["title"][-1] == ":" else o["title"]
            o["text"] = Markup(rest) if rest else o["text"]
            c.replace_with(BeautifulSoup(str(draw(o)), "html.parser"))

def reviews_pages():
    for lang in RV.PAGES:
        p, ui, tx = RV.page(lang), ui_for(lang), SX.TX[lang]
        main = env.get_template("reviews.html").render(ui=ui, p=p, tx=tx, lang=lang, cta=HT.OPEN[lang]["cta"], hear=SV.UI[lang]["cta2"], profile=CFG["fiverr"], sell=SELL[lang], fs=form_strings(lang), form_action=form_action(lang), channels=channels_html(lang))
        add_page(path=p["path"], lang=lang, title=p["title"], description=p["description"], main=main, alt_key="reviews", nav_current="reviews", contact_here=True,
                 jsonld=[crumbs_ld([(ui["home_label"], S.HOMES[lang]), (p["crumb"], p["path"])])], og_image=f"/assets/og/{lang}-home.png", og_title=p["h1"], css=["core.css", "pages.css"])


# ---------------------------------------------------------------- render
def lang_links(page, groups):
    out = []
    g = groups.get(page["alt_key"]) if page["alt_key"] else None
    # the languages that exist only for some pages are listed only where the page exists in them
    codes = list(S.LANGS) + [c for c in S.SITE_LANG if c == page["lang"] or any(p["lang"] == c for p in g or [])]
    for code in codes:
        href = None
        if g:
            for p in g:
                if p["lang"] == code:
                    href = p["path"]
        if code == page["lang"] and page["path"] != "/404.html":
            href = page["path"]
        out.append(dict(code=code, name=S.LANG_NAMES[code], href=href or S.HOMES[code]))
    return out


def rel_link(from_file, target):
    if PREVIEW is False:
        return target
    t, frag = (target.split("#", 1) + [""])[:2]
    q = ""
    if "?" in t:
        t, q = t.split("?", 1); q = "?" + q
    tf = file_for(t) if t else from_file
    rel = os.path.relpath(tf, os.path.dirname(from_file) or ".")
    return rel + q + ("#" + frag if frag else "")


ATTR = re.compile(r'(\s(?:href|src|action|data-meter|content))="(/[^"/][^"]*|/)"')


A_ABS = re.compile(r'(<a\b[^>]*?\shref=")https://angelopillon\.com(/[^"]*)"')


def finalize(html, page_file):
    # links inside the site become root-relative; canonical, hreflang and og:url stay absolute
    html = A_ABS.sub(lambda m: m.group(1) + m.group(2) + '"', html)
    if PREVIEW:
        html = ATTR.sub(lambda m: f'{m.group(1)}="{rel_link(page_file, m.group(2))}"' if not m.group(2).startswith("//") and not (m.group(1).strip() == "content") else m.group(0), html)
        html = re.sub(r'srcset="([^"]+)"', lambda m: 'srcset="' + ", ".join(rel_link(page_file, u.strip().split(" ")[0]) + (" " + u.strip().split(" ")[1] if " " in u.strip() else "") for u in m.group(1).split(",")) + '"', html)
    return html


def render_all():
    groups = {}
    for p in PAGES:
        if p["alt_key"]:
            groups.setdefault(p["alt_key"], []).append(p)
    base = env.get_template("base.html")
    for p in PAGES:
        ui = ui_for(p["lang"])
        alts = []
        g = groups.get(p["alt_key"]) if p["alt_key"] else None
        if g and len(g) > 1:
            for q in g:
                alts.append(dict(hreflang=q["lang"], href=SITE + q["path"]))
            en = [q for q in g if q["lang"] == "en"]
            if en:
                alts.append(dict(hreflang="x-default", href=SITE + en[0]["path"]))
        scripts = Markup("".join(f'<script src="{s}?v={V}" defer></script>\n' for s in p["scripts"]))
        canonical = SITE + (p["path"] if p["path"] != "/404.html" else "/404")
        html = base.render(lang=p["lang"], ui=ui, title=p["title"], description=p["description"], canonical=canonical, alternates=alts, og_type=p["og_type"],
                           og_title=p["og_title"], og_image=SITE + p["og_image"], main=Markup(p["main"]), jsonld=[ld(j) for j in p["jsonld"]], body_class=p["body_class"],
                           nav_current=p["nav_current"], lang_links=lang_links(p, groups), progress=p["progress"], v=V, year=TODAY[:4], piva=CFG.get("piva"),
                           ga=None if PREVIEW else CFG.get("ga4"), sw=not PREVIEW, gsc=None if PREVIEW else CFG.get("search_console"), adsense=ADS.get("client") if ads_on() else None, page_ads=p["ads"] and ads_live(), scripts=scripts, contact_float=float_html(), noindex=p["noindex"], google_hidden=p["google_hidden"], contact_here=p.get("contact_here", False), css=p["css"], preload=p.get("preload"))
        f = file_for(p["path"])
        dest = OUT / f
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(finalize(html, f))


# ---------------------------------------------------------------- feeds, sitemap, misc
def write_feeds():
    for lang, path, title, home in (("en", "feed.xml", "Angelo Pillon, studio journal", "/articles"), ("it", "it/feed.xml", "Angelo Pillon, articoli in italiano", "/it/articoli/"),
                                    ("de", "de/feed.xml", "Angelo Pillon, Studio-Journal", "/de/artikel/")):
        items = sorted([p for p in PAGES if p.get("feed") and p["feed"]["lang"] == lang], key=lambda p: p["feed"]["date"], reverse=True)
        out = ['<?xml version="1.0" encoding="UTF-8"?>', '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>',
               f"<title>{H.escape(title)}</title><link>{SITE}{home}</link><description>{H.escape(title)}</description><language>{lang}</language>",
               f'<atom:link href="{SITE}/{path}" rel="self" type="application/rss+xml"/>']
        for p in items:
            d = datetime.datetime.strptime(p["feed"]["date"], "%Y-%m-%d").strftime("%a, %d %b %Y 09:00:00 +0100")
            out.append(f"<item><title>{H.escape(p['feed']['title'])}</title><link>{SITE}{p['path']}</link><guid>{SITE}{p['path']}</guid><pubDate>{d}</pubDate><description>{H.escape(p['feed']['description'])}</description></item>")
        out.append("</channel></rss>")
        (OUT / path).parent.mkdir(parents=True, exist_ok=True)
        (OUT / path).write_text("\n".join(out))


def write_news_sitemap():
    """news-sitemap.xml for Google News. Google wants only articles from the last two days, and a static file
    would keep old ones until the next deploy, so a Netlify edge function serves it and filters by date on
    every request. This writes that function with the list of news articles baked in."""
    items = sorted([dict(loc=SITE + p["path"], lang=p["feed"]["lang"], title=p["feed"]["title"], date=p["feed"]["date"])
                    for p in PAGES if p.get("feed") and p["feed"].get("cat") == "news" and not p["google_hidden"]], key=lambda x: x["date"], reverse=True)[:300]
    js = """// Generated by _build/build.py (write_news_sitemap). Do not edit by hand.
// Serves /news-sitemap.xml with the news articles published in the last two days (Europe/Rome dates).
const SITE_NAME = "Angelo Pillon";
const ARTICLES = %s;
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;").replace(/'/g, "&apos;");

export default async () => {
  const now = Date.now();
  const fresh = ARTICLES.filter((a) => {
    const age = now - Date.parse(a.date + "T00:00:00+01:00");
    return age >= 0 && age < 3 * 24 * 3600 * 1000;
  });
  const urls = fresh.map((a) => "<url><loc>" + esc(a.loc) + "</loc><news:news><news:publication><news:name>" + SITE_NAME +
    "</news:name><news:language>" + a.lang + "</news:language></news:publication><news:publication_date>" + a.date +
    "</news:publication_date><news:title>" + esc(a.title) + "</news:title></news:news></url>");
  const xml = '<?xml version="1.0" encoding="UTF-8"?>\\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" ' +
    'xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">\\n' + urls.join("\\n") + (urls.length ? "\\n" : "") + "</urlset>\\n";
  return new Response(xml, { headers: { "content-type": "application/xml; charset=utf-8", "cache-control": "public, max-age=900" } });
};

export const config = { path: "/news-sitemap.xml" };
""" % json.dumps(items, ensure_ascii=False, indent=1)
    d = OUT / "netlify" / "edge-functions"
    d.mkdir(parents=True, exist_ok=True)
    (d / "news-sitemap.js").write_text(js)


def write_llms():
    """llms.txt: a plain summary for AI assistants and answer engines, built from the same facts as the About page."""
    a = AB.ABOUT["en"]
    lines = ["# Angelo Pillon", "", "> " + a["faqs"][0][1], "",
             "Angelo Pillon is an Italian sound engineer (in Italian: ingegnere del suono e fonico) who mixes and masters music online for artists, producers and labels worldwide.", "",
             "## Key facts", ""]
    lines += [f"- {k}: {v}" for k, v in a["spec"]]
    lines += ["- Sound: modern but full of life, loud and energetic, never dull or mechanical; roundness and melody come first",
              "- Technical focus: phase and mono compatibility, stereo imaging, depth and three-dimensionality, loudness and true peak, translation on every system",
              "- Genres: all of them. Techno, house, deep, melodic and afro house, EDM, pop, R&B, hip hop, rap, rock, indie, blues, soul, gospel and worship, then funk, jazz, metal, country, folk, reggae, latin, ambient, film music", "",
              "## About (one page per language)", ""]
    lines += [f"- [{AB.ABOUT[l]['title']}]({SITE}{AB.ABOUT[l]['path']})" for l in S.LANGS]
    lines += ["", "## Services", ""]
    for l in S.LANGS:
        lines += [f"- [{SV.PAGES[l][k]['name']} ({l})]({SITE}{SV.PAGES[l][k]['path']})" for k in SV.ORDER]
    lines += ["", "## Mixing and mastering by genre (most pages have before and after examples)", ""]
    for l in S.LANGS:
        lines += [f"- [{GN.PAGES[l][k]['h1']}]({SITE}{GN.PAGES[l][k]['path']}): {GN.PAGES[l][k]['description']}" for k in GN.ORDER]
    lines += ["", "## Free audio tools (run in the browser, nothing is uploaded)", ""]
    for l in TL.LANGS:
        lines += [f"- [{t['h1'][l]}]({SITE}{t['path'][l]}): {t['short'][l]}" for t in TL.TOOLS]
    for lang, head in (("en", "## Articles and guides (English)"), ("it", "## Articoli e guide (italiano)"), ("de", "## Artikel und Leitfäden (Deutsch)")):
        items = sorted([p for p in PAGES if p.get("feed") and p["feed"]["lang"] == lang], key=lambda p: p["feed"]["date"], reverse=True)
        if items:
            lines += ["", head, ""]
            lines += [f"- [{p['feed']['title']}]({SITE}{p['path']}): {p['feed']['description']}" for p in items]
    lines += ["", "## Contact", "", f"- Website: {SITE}/ (contact form on every home page)", f"- SoundBetter: {CFG['soundbetter']}", ""]
    (OUT / "llms.txt").write_text("\n".join(lines), encoding="utf-8")


def write_sitemap():
    """sitemap.xml lists what Google may index: it is the one named in robots.txt and sent to Search Console.
    sitemap-all.xml lists every page, the articles hidden from Google included: it is the one sent to Bing."""
    groups = {}
    for p in PAGES:
        if p["alt_key"]:
            groups.setdefault(p["alt_key"], []).append(p)

    def urlset(pages):
        out = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
        for p in pages:
            out.append("  <url>")
            out.append(f"    <loc>{SITE}{p['path']}</loc>")
            out.append(f"    <lastmod>{p['lastmod']}</lastmod>")
            g = groups.get(p["alt_key"]) if p["alt_key"] else None
            if g and len(g) > 1:
                for q in g:
                    out.append(f'    <xhtml:link rel="alternate" hreflang="{q["lang"]}" href="{SITE}{q["path"]}"/>')
                en = [q for q in g if q["lang"] == "en"]
                if en:
                    out.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{en[0]["path"]}"/>')
            out.append("  </url>")
        out.append("</urlset>")
        return "\n".join(out) + "\n"

    listed = [p for p in PAGES if p.get("sitemap") is not False and not p["noindex"]]
    (OUT / "sitemap.xml").write_text(urlset([p for p in listed if not p["google_hidden"]]))
    (OUT / "sitemap-all.xml").write_text(urlset(listed))
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /_build/\nDisallow: /netlify/\n\nSitemap: {SITE}/sitemap.xml\nSitemap: {SITE}/news-sitemap.xml\n")


def check_google():
    """The list in google.json must match the articles that exist: a renamed or removed article would otherwise
    stay hidden (or listed) without anyone noticing."""
    arts = [p for p in PAGES if p.get("art_group")]
    paths = {p["path"] for p in arts}
    known = {p["art_group"] for p in arts}
    stale = sorted(GOOGLE_SHOW - paths)
    if stale:
        sys.exit("google.json: 'show' lists addresses that are not articles: " + ", ".join(stale[:8]))
    lost = [g for g in GOOGLE.get("queue", []) if g not in known]
    if lost:
        sys.exit("google.json: 'queue' lists articles that do not exist: " + ", ".join(lost[:8]))
    hidden = [p for p in arts if p["google_hidden"]]
    waiting = {p["art_group"] for p in hidden}
    unqueued = sorted(waiting - set(GOOGLE.get("queue", [])))
    print(f"Google: {len(arts) - len(hidden)} article pages open, {len(hidden)} hidden ({len(waiting)} articles waiting, {len(unqueued)} not in the queue)")
    if unqueued:
        print("  not in the queue: " + ", ".join(unqueued[:12]) + (" ..." if len(unqueued) > 12 else ""))


def write_manifest_sw():
    man = {"name": "Angelo Pillon, mixing and mastering", "short_name": "A. Pillon", "description": "Mixing and mastering in Milan, with free audio tools that work offline.",
           "start_url": "/?source=pwa", "scope": "/", "display": "standalone", "background_color": "#000000", "theme_color": "#000000", "lang": "en",
           "icons": [{"src": "/assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"},
                     {"src": "/assets/img/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}],
           "shortcuts": [{"name": "LUFS meter", "url": "/loudness-meter"}, {"name": "Misuratore LUFS", "url": "/it/strumenti/misuratore-lufs"}, {"name": "Tools", "url": "/tools/"}]}
    (OUT / "manifest.webmanifest").write_text(json.dumps(man, ensure_ascii=False, indent=1))
    sw = """/* angelopillon.com: the service worker is retired (November 2026).
   It served cached CSS and JS after a redesign, so pages could mix old and new files.
   This version deletes every cache, unregisters itself and reloads open tabs once. */
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", e => e.waitUntil((async () => {
  const ks = await caches.keys();
  await Promise.all(ks.map(k => caches.delete(k)));
  await self.registration.unregister();
  const cs = await self.clients.matchAll({ type: "window" });
  cs.forEach(c => { try { c.navigate(c.url); } catch (err) {} });
})()));
"""
    if PREVIEW:
        return
    (OUT / "sw.js").write_text(sw)
    off = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>Offline | Angelo Pillon</title><link rel="stylesheet" href="/assets/css/core.css?v={V}"><link rel="stylesheet" href="/assets/css/reading.css?v={V}"></head>
<body><main class="lost"><div class="wrap"><h1>You are offline.</h1><p class="lead">The tools you opened before still work offline. <span lang="it">Sei offline: gli strumenti già aperti funzionano anche senza rete.</span></p>
<p class="btn-row"><a class="btn" href="/loudness-meter">LUFS meter</a><a class="btn btn--ghost" href="/tools/">Tools</a><a class="btn btn--ghost" href="/it/strumenti/">Strumenti</a></p></div></main></body></html>"""
    (OUT / "offline.html").write_text(off)


def write_ads_txt():
    f = ROOT / "ads.txt"
    if ads_on() and OUT == ROOT:
        pub = ADS["client"].replace("ca-", "")
        f.write_text(f"google.com, {pub}, DIRECT, f08c47fec0942fa0\n")
    elif f.exists() and OUT == ROOT:
        f.unlink()


def write_verify():
    """Files the other search engines ask for at the site root: Bing Webmaster Tools ownership (BingSiteAuth.xml)
    and the IndexNow key (Bing, DuckDuckGo, Yandex and the others that read IndexNow). Both are public by design."""
    if PREVIEW:
        return
    if CFG.get("bing_verify"):
        (OUT / "BingSiteAuth.xml").write_text(f'<?xml version="1.0"?>\n<users>\n\t<user>{CFG["bing_verify"]}</user>\n</users>\n')
    if CFG.get("indexnow_key"):
        (OUT / (CFG["indexnow_key"] + ".txt")).write_text(CFG["indexnow_key"])


def write_netlify():
    if PREVIEW:
        return
    toml = """# Netlify configuration for angelopillon.com (static, no build step)
[build]
  publish = "."

[images]
  remote_images = ["https://upload\\\\.wikimedia\\\\.org/.*", "https://nugenaudio\\\\.com/.*", "https://www\\\\.pspaudioware\\\\.com/.*", "https://cms\\\\.acondigital\\\\.com/.*", "https://media\\\\.wavescdn\\\\.com/.*", "https://static\\\\.musikhack\\\\.com/.*", "https://www\\\\.mixonline\\\\.com/.*", "https://cms\\\\.manley\\\\.com/.*", "https://codwaves\\\\.com/.*", "https://oeksound\\\\.com/.*", "https://www\\\\.uaudio\\\\.com/.*", "https://ikmultimedia\\\\.com/.*", "https://s1\\\\.files\\\\.sonarworks\\\\.com/.*", "https://cdn\\\\.gearnews\\\\.com/.*", "https://raw\\\\.githubusercontent\\\\.com/.*", "https://izotope\\\\.com/.*", "https://www\\\\.apple\\\\.com/.*", "https://edge\\\\.sitecorecloud\\\\.io/.*", "https://cdn\\\\.builder\\\\.io/.*", "https://audient\\\\.com/.*", "https://www\\\\.fabfilter\\\\.com/.*", "https://assets\\\\.celemony\\\\.com/.*", "https://cdn\\\\.shopify\\\\.com/s/files/1/0659/3966/9171/.*", "https://beta-ableton\\\\.imgix\\\\.net/.*", "https://www\\\\.meldaproduction\\\\.com/.*", "https://dstylesounds\\\\.com/.*", "https://swivel-audio\\\\.com/.*", "https://valhalladsp\\\\.com/.*", "https://newgoataudio\\\\.com/.*", "https://nolvra\\\\.com/.*", "https://13x\\\\.audio/.*", "https://images\\\\.ctfassets\\\\.net/lnhrh9gqejzl/.*"]

[[headers]]
  for = "/*"
  [headers.values]
    X-Content-Type-Options = "nosniff"
    Referrer-Policy = "strict-origin-when-cross-origin"
    X-Frame-Options = "SAMEORIGIN"
    Permissions-Policy = "camera=(), microphone=(), geolocation=()"

[[headers]]
  for = "/assets/fonts/*"
  [headers.values]
    Cache-Control = "public, max-age=31536000, immutable"
    Access-Control-Allow-Origin = "*"

[[headers]]
  for = "/assets/*"
  [headers.values]
    Cache-Control = "public, max-age=604800"

[[headers]]
  for = "/sw.js"
  [headers.values]
    Cache-Control = "no-cache"

[[headers]]
  for = "/manifest.webmanifest"
  [headers.values]
    Content-Type = "application/manifest+json"

# The technical address angelopillon-website.netlify.app serves a full copy of the site. Everything that lands
# there goes to the real domain, so search engines see one site only. Deploy previews live on other host names
# (deploy-preview-N--angelopillon-website.netlify.app) and are not touched.
[[redirects]]
  from = "https://angelopillon-website.netlify.app/*"
  to = "https://angelopillon.com/:splat"
  status = 301
  force = true

[[redirects]]
  from = "/_build/*"
  to = "/404.html"
  status = 404
  force = true

# The English home sends visitors to their own language. Browser language first, then Italy by country.
# Picking a language in the menu sets the nf_lang / nf_country cookies, which Netlify reads before the browser.
[[redirects]]
  from = "/"
  to = "/it/"
  status = 302
  force = true
  conditions = {Language = ["it"]}

[[redirects]]
  from = "/"
  to = "/de/"
  status = 302
  force = true
  conditions = {Language = ["de"]}

[[redirects]]
  from = "/"
  to = "/es/"
  status = 302
  force = true
  conditions = {Language = ["es"]}

[[redirects]]
  from = "/"
  to = "/it/"
  status = 302
  force = true
  conditions = {Country = ["IT", "SM", "VA"]}

[[redirects]]
  from = "/it/articoli"
  to = "/it/articoli/"
  status = 301

[[redirects]]
  from = "/de/artikel"
  to = "/de/artikel/"
  status = 301

[[redirects]]
  from = "/it/strumenti"
  to = "/it/strumenti/"
  status = 301

[[redirects]]
  from = "/tools"
  to = "/tools/"
  status = 301

[[redirects]]
  from = "/de/tools"
  to = "/de/tools/"
  status = 301
"""
    for l in TL.EXTRA_LANGS:
        hub = TL.HUB_PATH[l]
        toml += f'\n[[redirects]]\n  from = "{hub.rstrip("/")}"\n  to = "{hub}"\n  status = 301\n'
    # Portuguese, Chinese and Japanese exist only for the tools: the bare language address opens their tools page
    for l in S.SITE_LANG:
        toml += f'\n[[redirects]]\n  from = "/{l}"\n  to = "{TL.HUB_PATH[l]}"\n  status = 302\n'
    (OUT / "netlify.toml").write_text(toml)


def images():
    img = ROOT / "assets/img"
    img.mkdir(parents=True, exist_ok=True)
    for name in ("studio-1", "studio-2"):
        src = ROOT / f"{name}.jpg"
        if not src.exists():
            src = ROOT / f"assets/img/{name}-1400.jpg"
        im = Image.open(src).convert("RGB")
        for w in (900, 1400, im.width):
            h = round(im.height * w / im.width)
            r = im if w == im.width else im.resize((w, h), Image.LANCZOS)
            tag = "full" if w == im.width else str(w)
            r.save(img / f"{name}-{tag}.webp", "WEBP", quality=82, method=6)
            if w == 1400:
                r.save(img / f"{name}-1400.jpg", "JPEG", quality=82, optimize=True, progressive=True)
    # author portrait: the whole head with some shoulders, from the photo where the face is most visible
    im = Image.open(ROOT / "studio-1.jpg" if (ROOT / "studio-1.jpg").exists() else img / "studio-1-1400.jpg").convert("RGB")
    W, Hh = im.size
    side = int(Hh * 0.6)
    cx = int(W * 0.64)
    box = (cx - side // 2, 0, cx - side // 2 + side, side)
    im.crop(box).resize((240, 240), Image.LANCZOS).save(img / "angelo-240.jpg", "JPEG", quality=86, optimize=True, progressive=True)
    old = img / "angelo-160.jpg"
    if old.exists():
        old.unlink()


def og_images():
    for p in PAGES:
        a = p.get("og_args")
        if not a:
            continue
        dest = ROOT / p["og_image"].lstrip("/")
        if dest.exists() and "--force-og" not in sys.argv:
            continue
        og.og_image(dest, **a)


def copy_assets():
    if OUT == ROOT:
        return
    for d in ("assets",):
        if (OUT / d).exists():
            shutil.rmtree(OUT / d)
        shutil.copytree(ROOT / d, OUT / d)
    for f in ("favicon.ico", "favicon.svg", "apple-touch-icon.png"):
        if (ROOT / f).exists():
            shutil.copy(ROOT / f, OUT / f)


def favicon_svg():
    svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#000"/><text x="29" y="43" text-anchor="middle" font-family="Arial Black, Arial, sans-serif" font-weight="900" font-size="28" fill="#F5F5F7" letter-spacing="-1">AP</text><circle cx="53" cy="24" r="3.4" fill="#FF3DA5"/></svg>'
    (ROOT / "favicon.svg").write_text(svg)


def bundle_js():
    """Rebuilds the scripts (motion, home, globe) and the stylesheets (core, pages, reading, tools) with esbuild when the node toolchain is installed."""
    import subprocess
    if (B / "js/node_modules").exists() and "--no-js" not in sys.argv:
        subprocess.run(["node", "bundle.mjs"], cwd=str(B / "js"), check=True, capture_output=True)


def main():
    bundle_js()
    arts = load_articles()
    home_pages(arts)
    service_pages(arts)
    genre_pages(arts)
    about_pages()
    production_pages()
    article_pages(arts)
    tool_pages(arts)
    legal_pages()
    reviews_pages()
    OUT.mkdir(parents=True, exist_ok=True)
    images()
    production_og()
    brand.icons(ROOT)
    if not SKIP_OG:
        og_images()
    copy_assets()
    check_google()
    render_all()
    write_feeds()
    write_sitemap()
    write_news_sitemap()
    write_llms()
    write_manifest_sw()
    write_netlify()
    write_verify()
    write_ads_txt()
    print(f"{len(PAGES)} pages -> {OUT}")


if __name__ == "__main__":
    main()
