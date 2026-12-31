# -*- coding: utf-8 -*-
"""The reviews: where they are kept, which one goes on which page, and the texts of the reviews page in four languages.
They are real and public: they come from the Fiverr profile "angelopillon" (read on 16 November and on 30 December 2026) and are quoted word for word,
in the language in which they were written; a cut inside a quote is marked with "…".
To add one: a line in R, then its key in the list of the page where it should appear. The total is COUNT."""

COUNT, AVERAGE = "809", "4.9"   # read on 30 December 2026: 809 reviews, 4.9 on average, 5 for quality of delivery, 5 for communication

COUNTRY = {
    "it": dict(FR="Francia", PL="Polonia", HU="Ungheria", DE="Germania", US="Stati Uniti", PT="Portogallo", CA="Canada", GB="Regno Unito", SE="Svezia", IT="Italia", NL="Paesi Bassi", BE="Belgio", TR="Turchia",
               AE="Emirati Arabi Uniti", CH="Svizzera", AT="Austria", CO="Colombia", DK="Danimarca", AU="Australia", IE="Irlanda", AR="Argentina", IN="India", BR="Brasile", TW="Taiwan"),
    "en": dict(FR="France", PL="Poland", HU="Hungary", DE="Germany", US="United States", PT="Portugal", CA="Canada", GB="United Kingdom", SE="Sweden", IT="Italy", NL="Netherlands", BE="Belgium", TR="Turkey",
               AE="United Arab Emirates", CH="Switzerland", AT="Austria", CO="Colombia", DK="Denmark", AU="Australia", IE="Ireland", AR="Argentina", IN="India", BR="Brazil", TW="Taiwan"),
    "de": dict(FR="Frankreich", PL="Polen", HU="Ungarn", DE="Deutschland", US="USA", PT="Portugal", CA="Kanada", GB="Vereinigtes Königreich", SE="Schweden", IT="Italien", NL="Niederlande", BE="Belgien", TR="Türkei",
               AE="Vereinigte Arabische Emirate", CH="Schweiz", AT="Österreich", CO="Kolumbien", DK="Dänemark", AU="Australien", IE="Irland", AR="Argentinien", IN="Indien", BR="Brasilien", TW="Taiwan"),
    "es": dict(FR="Francia", PL="Polonia", HU="Hungría", DE="Alemania", US="Estados Unidos", PT="Portugal", CA="Canadá", GB="Reino Unido", SE="Suecia", IT="Italia", NL="Países Bajos", BE="Bélgica", TR="Turquía",
               AE="Emiratos Árabes Unidos", CH="Suiza", AT="Austria", CO="Colombia", DK="Dinamarca", AU="Australia", IE="Irlanda", AR="Argentina", IN="India", BR="Brasil", TW="Taiwán"),
}

# what the order was. Left empty when the review does not say it
JOB = {
    "": dict(it="", en="", de="", es=""),
    "mm": dict(it="mix e master", en="mix and master", de="Mix und Master", es="mezcla y master"),
    "ma": dict(it="mastering", en="mastering", de="Mastering", es="mastering"),
    "fb": dict(it="feedback sul mix", en="mix feedback", de="Mix-Feedback", es="feedback de mezcla"),
    "rep": dict(it="cliente abituale", en="repeat client", de="Stammkunde", es="cliente habitual"),
    "two": dict(it="secondo progetto", en="second project", de="zweites Projekt", es="segundo proyecto"),
    "three": dict(it="terzo progetto", en="third project", de="drittes Projekt", es="tercer proyecto"),
    "four": dict(it="quarto progetto", en="fourth project", de="viertes Projekt", es="cuarto proyecto"),
    "ep": dict(it="EP", en="EP", de="EP", es="EP"),
    "album": dict(it="album di 12 brani", en="12-track album", de="Album mit 12 Tracks", es="álbum de 12 temas"),
}


def Q(who, cc, job, text, lang="en"):
    return dict(who=who, cc=cc, job=job, text=text, lang=lang)


R = {
    "years20": Q("rodneyjerkins", "FR", "rep", "After 20 years in the music industry, I am always a little apprehensive when listening to the first mix of a track I have produced, but his work completely exceeded my expectations."),
    "crafted": Q("rodneyjerkins", "FR", "rep", "Every mix feels carefully crafted, balanced, powerful and musical. You can genuinely hear the time, passion and expertise behind every decision."),
    "blown": Q("rodneyjerkins", "FR", "rep", "Every time I work with him, I’m blown away by the quality of his mixing and mastering."),
    "better": Q("savank4", "NL", "", "i thought my version of the song couldnt be better.. but oh my god. what he did to the song..I couldnt believe it. he raised it to industry standard level and made the song even better than how I imagined it."),
    "drawer": Q("voicerose", "DE", "rep", "I had a song sitting in a drawer for a year because I wasn’t sure if it was good enough, but Angelo brought it to life brilliantly."),
    "traction": Q("crucialvalor", "US", "rep", "Since working with him I have been getting more traction on Spotify as-well as bookings. I don’t feel nervous anymore about the professionalism of my music when submitting."),
    "streams": Q("jeppehvass", "DK", "", "As an artist with many million streams. this guy delivers!!"),
    "wess14": Q("wess14", "US", "four", "Angelo is the most skilled engineer you can work with. Truly brings your song to life, and has such a deep understanding of mixing and mastering. This is my 4th time working with him!"),
    "refs": Q("wilkrr22", "US", "rep", "The musicality and overall polish he brought to this track is on another level — warm, powerful, balanced, and genuinely competitive with the artists I referenced."),
    "amazon": Q("wilkrr22", "US", "rep", "I’m very picky and detailed, and never once has he made me feel rushed, pushed, or pressured to get to the final results I’m looking and hoping for... If you’re a package, he’s Amazon. Delivers the right thing, on time, every time. And most times early."),
    "vocal": Q("victoriaalexx", "PL", "rep", "The mix has so much energy and everything feels well-balanced, with each instrument having its own space. The vocal sounds great and sits perfectly in the mix."),
    "deep3d": Q("alexandredio781", "CA", "", "The track now has so much more depth; it feels 3D et everything is beautifully balanced. I can tell he puts great care into every detail, and I truly appreciate it."),
    "fourth": Q("sierra22_", "CH", "mm", "Although the initial draft wasn’t quite what I had envisioned, Angelo quickly understood my feedback and brought the first revision remarkably close to my vision. By the fourth revision, it was absolutely perfect!"),
    "ear": Q("sierra22_", "CH", "mm", "Angelo has an exceptional ear for detail and knows how to interpret feedback and implement adjustments without going overboard."),
    "open": Q("jordi1994", "NL", "ma", "On delivery, Angelo wrote in detail what he used in the master and why. I really appreciate that. … The master sounds open, wide, and upfront as requested."),
    "levi": Q("levihorton", "CA", "ma", "He provided clear communication, understood the creative direction, and delivered masters with controlled low end, improved clarity, and strong translation."),
    "toth": Q("tothbertalan87", "HU", "rep", "Fantastic analog master! He really brought the track to life while preserving its character and groove."),
    "picky": Q("mattberg546", "CA", "mm", "He made sure he understood my needs deeply and worked hard to make sure the end product was aligned with my vision despite me being very picky."),
    "lowtee": Q("lowteeuk", "GB", "mm", "Have worked with a few producers on here and have definitely found my go-to sound engineer with Angelo. Nothing but fast responses, amazing communication and professionalism throughout."),
    "gsingh": Q("gsingh99x", "GB", "mm", "Amazing work Angelo knew exactly the sound I wanted and nothing was too much for him. I am 100% happy with the final mix and master!"),
    "cory": Q("corytyndall", "US", "two", "I’ve been doing music for 10+ years and worked with many great producers and I’m happy to add him to my lineup of creatives that I will continue to come back to."),
    "genres": Q("lj_galaxy", "AU", "rep", "Angelo is my go-to guy for any project, whether it is mixing lots of individual stems or mastering a dance remix - he has the ears for all genres and everything is always coming back even better than I expected it."),
    "science": Q("lj_galaxy", "AU", "rep", "Angelo is an incredibly scientific mix engineer - but also very emotionally intelligent and empathetic in his communications."),
    "wow": Q("michaelakuti", "DE", "rep", "The song turned out fantastic. It couldn’t have been done any better. Actually, the result is even better than I expected. It just blew me away."),
    "album": Q("jamezmonroe", "DE", "album", "This is the 12th song mastered by Angelo. With this one he finished the entire album. Everytime I was amazed by the final result."),
    "early": Q("channelonenews", "US", "rep", "Ahead of time delivery which is super important when your release on hard schedule."),
    "demoitis": Q("sharpjackson", "US", "", "Angelo was so patient with me as I worked through having demoitis on a song I’d been working on for months. He was so professional and polite and took amazing care of my song."),
    "newlife": Q("silviococo", "IT", "mm", "First time working with Angelo, and he somehow got my vision right away. He took what I had in mind and turned it into a mix and master that gave the track a completely new life."),
    "isabel": Q("isabelsantoro", "IT", "ep", "His technical expertise really stands out, and I especially appreciated how thoroughly he explained the decisions behind his mixing and mastering process. He’s also extremely helpful and always willing to listen and make adjustments."),
    "courz": Q("courzmusic", "DE", "ma", "He then did an incredible job mastering them. Whenever I asked for changes, he addressed them immediately and delivered the updated files within a day at the latest."),
    "check": Q("courzmusic", "DE", "fb", "Before the mastering process, I had him review my mixed techno tracks so I could make necessary adjustments beforehand. He then did an incredible job mastering them."),
    "jart": Q("jartligterink", "NL", "ep", "he was always patient and went above and beyond with delivering revisions, just to make sure I’d be 100% satisfied with the final result."),
    "euphor": Q("euphorofficial", "PT", "mm", "I am very happy with this mixing and mastering of my new release. It makes my melodic house track ready for streaming and club use."),
    "chrwin": Q("chrwin", "SE", "", "I’m aware about the limitations of the original source material. You delivered the best result possible."),
    "deeper": Q("dn_syncprep", "US", "rep", "The more he works with me and my music, the deeper his understanding is for the targeted outcomes I’m driving towards."),
    "econ": Q("econ6021", "US", "two", "Second time working with Angelo and the quality of his craft and attention to detail is second to none. Phenomenal engineer!"),
    "nuno": Q("nunobaro107", "PT", "three", "This is the third time I’ve worked with Angelo, and once again it has been an excellent experience. Clear communication, great attention to detail, and a strong sense of sound quality."),
    "eeny": Q("eenyoface", "US", "rep", "Great as always. Very quick, detailed, and high quality."),
    # the written feedback on a mix
    "enhance": Q("benjaminjesse", "NL", "fb", "I was honestly quite surprised with the level of detail that went into the review. It helped me to enhance the mix and really get more out of it. Recommended!"),
    "actionable": Q("automaciej", "IE", "fb", "Angelo’s review was kind, detailed, and actionable. It solved a number of problems for me: validated the parts that are fine, pointed out what the symptoms are, and suggested a number of things that will make things better."),
    "dylan": Q("dylan_drucker", "US", "fb", "Mix review is very detailed and has a lot of great information. Will be working with Angelo again!"),
    "trampe": Q("trampe13132", "NL", "fb", "Angelo overdelivered"),
    "ignacio": Q("ignacio979", "AR", "fb", "My mix was already quite good before sending it, but his review helped me identify which details to fine-tune to achieve a highly professional production quality that fully meets the current standards of the music and entertainment industry."),
    # by genre: they appear on the pages of genres.py
    "depth": Q("rodneyjerkins", "FR", "rep", "He gave the track depth, clarity, punch, and a professional finish while fully respecting its original identity."),
    "housepop": Q("dsing1", "US", "", "His attention to detail is top-tier, which was especially important for this house/pop track in particular."),
    "techno": Q("qaisalbawwab", "DE", "rep", "Would highly recommend for any techno/electronic music project for sure!"),
    "sits": Q("dassiomusic", "CH", "mm", "Very professional sound: clean, punchy, and well balanced. Vocals sit perfectly in the mix, with strong low end and clear instruments. The master translates great across all systems."),
    "indiepop": Q("ugodipiazza", "IT", "two", "This time the music was an indie electro pop italian song and Angelo made a perfect work."),
    "edits": Q("angela_sani", "CA", "", "Very detailed, and amazing at vocal edits!"),
    "lowend": Q("crucialvalor", "US", "rep", "He has been able to give my songs a fuller, clearer and more powerful low end."),
    "punchy": Q("nghi1991", "US", "", "The final mixes sound clean, punchy, and professional, while still keeping the character of the tracks."),
    "shows": Q("crucialvalor", "US", "rep", "he has taken all of my projects to the next level - which is helping me get booked for more and more shows!"),
    "rockel": Q("rob_buk", "GB", "mm", "Angelo has done an amazing job to mix and master my Rock/Electronic track. He has great attention to detail, clear communication and really knows how to transform a track sonically."),
    "synthrock": Q("ross_darcy09", "GB", "fb", "Highly recommend Angelo for all sorts of genres, especially since I sent him a more synth rock idea."),
    "drums": Q("eylijah", "TW", "", "The final result exceeded my expectations: the track has excellent loudness and clarity, the drums have a solid punch and definition, and the vocals sound rich and natural."),
    "band": Q("elvisjoe", "BR", "", "Angelo’s work is a big plus, his expertise and attention to detail transformed our raw recordings into polished tracks that truly captured the essence of our sound."),
    "warmth": Q("valeharris", "IT", "two", "the use of analog equipment adds depth and warmth to the sound that stands out from standard digital production."),
    "pianovoice": Q("ugodipiazza", "IT", "ma", "I needed mastering my song (piano and vocal) to add warmth and details. A very good job!"),
    "natural": Q("harleymarshall", "GB", "rep", "Great natural sounding master"),
    "bigtrack": Q("lj_galaxy", "AU", "rep", "Angelo did another fantastic mix and master job for me with a very big track with a lot of diverse orchestral elements that I could not balance in a mix. As always, the work that Angelo delivered sounded big, clear, balanced and wonderful, better than I could imagine."),
    # written in Italian
    "rdm": Q("rdmjolly", "IT", "mm", "Il mix era pulito, bilanciato e dinamico, con ogni elemento sonoro al posto giusto: voci definite, basse potenti ma controllate, e una spazialità che ha davvero valorizzato l’intera produzione.", "it"),
    "rdm_master": Q("rdmjolly", "IT", "mm", "Anche il mastering ha rispettato perfettamente le esigenze del brano, garantendo un volume competitivo senza sacrificare la qualità o la dinamica.", "it"),
    "miglior": Q("rdmjolly", "IT", "rep", "il miglior fonico", "it"),
    "moiozz": Q("moiozz", "IT", "", "Angelo ha perfettamente rispettato e compreso la mia idea di suono, migliorando il pezzo. Ottima comunicazione e consegna puntualissima!", "it"),
    "idea": Q("menegaus", "IT", "mm", "Ha dimostrato grande professionalità, attenzione ai dettagli e soprattutto una vera sensibilità nel capire e valorizzare l’idea musicale di partenza.", "it"),
    "disponibile": Q("menegaus", "IT", "mm", "Ho apprezzato molto anche la disponibilità e il modo di lavorare, sempre collaborativo e attento alle mie richieste.", "it"),
    "nicolo": Q("nicolo_scanavin", "IT", "", "Lavorare con Angelo è stato un vero piacere, sempre gentile, disponibile e davvero professionale, risultato finale fantastico.", "it"),
    "necordor": Q("necordor", "IT", "fb", "Ottima professionalità e competenza, con un feedback semplice e preciso mi ha aiutato a migliorare il modo in cui approccio i mix di anche ogni altro progetto", "it"),
    # written in German
    "rhis": Q("rhis07", "DE", "", "Bin immernoch Schockiert... ich mache seit Jahrem Musik, und habe mit vielen schon zusammengearbeitet, aber mein Song klang noch nie so Professionell, Analog, und Gut!", "de"),
    "song": Q("danielmautzde", "DE", "rep", "Angelo verbindet außergewöhnliche Musikalität mit enormer technischer Expertise und einem sehr feinen Gespür dafür, was ein Song wirklich braucht.", "de"),
    "druck": Q("danielmautzde", "DE", "rep", "Der Mix war druckvoll, transparent, modern und gleichzeitig sehr ausgewogen. Besonders beeindruckt hat mich, wie selbstverständlich technische Präzision und musikalisches Gefühl zusammenkommen.", "de"),
    "sorgfalt": Q("danielmautzde", "DE", "rep", "Angelo arbeitet extrem sorgfältig, professionell und zuverlässig, erklärt seine Entscheidungen nachvollziehbar und geht offen auf Feedback ein.", "de"),
    "gus": Q("car_gus", "DE", "ma", "Sein Master klingt transparent, ausbalanciert und druckvoll, ohne Verzerrung, Überbetonung und Artefakte. Genauso wie ich es haben wollte.", "de"),
    "deutsch": Q("car_gus", "DE", "ma", "Ich konnte mich mit ihm super auf Deutsch austauschen. Er bearbeitet den Mix individuell nach den Vorgaben des Kunden.", "de"),
    "ledas": Q("ledas_sound", "DE", "", "Sehr schnell und super ausführlich beschrieben was er macht und aus welchem Grund. Sehr gut auf die Bedürfnisse / Wünsche eingegangen.", "de"),
    "sven": Q("svenstoffel", "CH", "rep", "Hervorragender Job, Schnell und sehr gute Qualität. Ich arbeite schon länger mit ihm zusammen und bin mehr als zufrieden", "de"),
    # written in Spanish and in French
    "ganlor": Q("ganlor_music", "CO", "mm", "La mezcla tiene una claridad y profundidad brutales, y el máster final le dio ese empuje comercial competitivo que necesitaba para plataformas digitales.", "es"),
    "notas": Q("ganlor_music", "CO", "mm", "Además, la comunicación fue impecable, rápida y entendió mis notas de revisión al instante. Recomiendo este servicio al 100% y volveré a trabajar con él sin dudarlo.", "es"),
    "feld": Q("djfeld", "FR", "mm", "merci pour la rapidité la réactivité proffessionel je recommande ces un très bon travail bravo", "fr"),
}

# which one goes where. On the home the strip starts with what a visitor of that language can read without effort
HOME = {
    "en": ["years20", "better", "traction", "drawer", "vocal", "streams", "wess14", "ear", "genres", "open", "lowtee", "cory"],
    "it": ["rdm", "better", "moiozz", "years20", "traction", "idea", "drawer", "streams", "vocal", "wess14", "genres", "cory"],
    "de": ["rhis", "better", "song", "years20", "traction", "gus", "drawer", "streams", "vocal", "wess14", "genres", "cory"],
    "es": ["ganlor", "better", "years20", "traction", "drawer", "vocal", "streams", "wess14", "ear", "genres", "open", "cory"],
}
SERVICE = {
    "master": ["levi", "open", "toth", "courz"], "mix": ["drawer", "deep3d", "vocal", "refs"], "stem": ["genres", "ear", "isabel", "wow"], "feedback": ["enhance", "actionable", "check", "dylan"],
}
SERVICE_OWN = {"it": {"master": "rdm_master", "mix": "rdm", "stem": "idea", "feedback": "necordor"}, "de": {"master": "gus", "mix": "druck", "stem": "song", "feedback": "ledas"}, "es": {"master": "ganlor", "mix": "ganlor", "stem": "ganlor", "feedback": "ignacio"}}
# beside the form: how it is to work together, the last doubt before writing
NEAR = {"en": "picky", "it": "disponibile", "de": "deutsch", "es": "notas"}
NEAR_FEEDBACK = {"en": "trampe", "it": "trampe", "de": "trampe", "es": "trampe"}
LABELS = "early"

FEATURE = "years20"
GROUPS = [
    ("sound", ["better", "drawer", "streams", "deep3d", "rdm", "vocal", "druck", "refs", "ganlor", "toth", "rhis", "crafted", "gus", "newlife", "miglior", "euphor", "chrwin", "wow", "gsingh"]),
    ("method", ["picky", "fourth", "moiozz", "open", "demoitis", "actionable", "deutsch", "isabel", "check", "necordor", "enhance", "levi", "jart", "notas", "science", "disponibile", "sorgfalt", "nicolo"]),
    ("back", ["traction", "wess14", "amazon", "genres", "album", "blown", "sven", "cory", "early", "lowtee", "deeper", "econ", "nuno", "idea", "eeny", "feld"]),
]

PAGES = {
    "it": dict(
        path="/it/recensioni", crumb="Recensioni", title="Recensioni dei clienti | Angelo Pillon, mix e mastering",
        description="4,9 su 5 da oltre 800 recensioni: cosa dicono del mio mix e mastering artisti, produttori ed etichette di 66 paesi, parola per parola.",
        h1="Il mio suono, raccontato da chi lo ha ascoltato.",
        lead="{count} recensioni di artisti, produttori ed etichette. Qui ne trovi {n}, parola per parola, nella lingua in cui sono state scritte.",
        source="Tutte le altre sono pubbliche sul mio profilo",
        stats=[("{avg}", "Voto medio su {count} recensioni"), ("5,0", "Qualità del lavoro"), ("5,0", "Comunicazione"), ("66", "Paesi serviti")],
        groups=dict(sound=("Il suono", "Cosa sentono quando aprono il file."), method=("Il metodo", "Ascolto, spiegazioni, modifiche: come si lavora insieme."), back=("Chi torna", "La recensione che conta di più è il secondo ordine.")),
        want="Vuoi sentirlo sul tuo brano?", more="Leggi le altre {n}"),
    "en": dict(
        path="/reviews", crumb="Reviews", title="Client reviews | Angelo Pillon, mixing and mastering",
        description="4.9 out of 5 from more than 800 reviews: what artists, producers and labels in 66 countries say about my mixing and mastering, word for word.",
        h1="My sound, told by the people who heard it.",
        lead="{count} reviews from artists, producers and labels. Here are {n} of them, word for word, in the language they were written in.",
        source="All the others are public on my profile",
        stats=[("{avg}", "Average rating from {count} reviews"), ("5.0", "Quality of the work"), ("5.0", "Communication"), ("66", "Countries served")],
        groups=dict(sound=("The sound", "What they hear when they open the file."), method=("The method", "Listening, explaining, changing: what working together is like."), back=("Who comes back", "The review that counts most is the second order.")),
        want="Want to hear it on your track?", more="Read {n} more"),
    "de": dict(
        path="/de/bewertungen", crumb="Bewertungen", title="Kundenbewertungen | Angelo Pillon, Mixing und Mastering",
        description="4,9 von 5 aus über 800 Bewertungen: was Künstler, Produzenten und Labels aus 66 Ländern über mein Mixing und Mastering sagen, Wort für Wort.",
        h1="Mein Sound, erzählt von denen, die ihn gehört haben.",
        lead="{count} Bewertungen von Künstlern, Produzenten und Labels. Hier sind {n} davon, Wort für Wort, in der Sprache, in der sie geschrieben wurden.",
        source="Alle anderen sind öffentlich auf meinem Profil",
        stats=[("{avg}", "Durchschnitt aus {count} Bewertungen"), ("5,0", "Qualität der Arbeit"), ("5,0", "Kommunikation"), ("66", "Länder mit Kunden")],
        groups=dict(sound=("Der Sound", "Was sie hören, wenn sie die Datei öffnen."), method=("Die Arbeitsweise", "Zuhören, erklären, ändern: So läuft die Zusammenarbeit."), back=("Wer wiederkommt", "Die Bewertung, die am meisten zählt, ist der zweite Auftrag.")),
        want="Willst du ihn auf deinem Track hören?", more="{n} weitere lesen"),
    "es": dict(
        path="/es/resenas", crumb="Reseñas", title="Reseñas de clientes | Angelo Pillon, mezcla y mastering",
        description="4,9 de 5 en más de 800 reseñas: lo que dicen de mi mezcla y mastering artistas, productores y sellos de 66 países, palabra por palabra.",
        h1="Mi sonido, contado por quienes lo han escuchado.",
        lead="{count} reseñas de artistas, productores y sellos. Aquí tienes {n}, palabra por palabra, en el idioma en que se escribieron.",
        source="Todas las demás son públicas en mi perfil",
        stats=[("{avg}", "Media de {count} reseñas"), ("5,0", "Calidad del trabajo"), ("5,0", "Comunicación"), ("66", "Países atendidos")],
        groups=dict(sound=("El sonido", "Lo que oyen cuando abren el archivo."), method=("El método", "Escuchar, explicar, cambiar: así se trabaja conmigo."), back=("Quien vuelve", "La reseña que más cuenta es el segundo pedido.")),
        want="¿Quieres escucharlo en tu tema?", more="Leer {n} más"),
}


def card(key, lang):
    q = R[key]
    n = len(q["text"])
    return dict(q, key=key, where=COUNTRY[lang][q["cc"]], badge=JOB[q["job"]][lang], size="l" if n < 80 else "m" if n < 150 else "s")


def arrange(items, lang):
    """The reviews written in the language of the page go where the eye lands: at the head of the first column, then of the second one."""
    own = sorted((k for k in items if lang != "en" and R[k]["lang"] == lang), key=lambda k: len(R[k]["text"]))
    rest = [k for k in items if k not in own]
    for i, k in enumerate(own):
        rest.insert((len(items) + 1) // 2 * (i % 2) + i // 2 * 2, k)
    return rest


def page(lang):
    """Everything the reviews page needs."""
    p = dict(PAGES[lang])
    avg = AVERAGE if lang == "en" else AVERAGE.replace(".", ",")
    groups, n = [], 1
    for key, items in GROUPS:
        items = arrange(items, lang)
        n += len(items)
        groups.append(dict(id=key, h2=p["groups"][key][0], intro=p["groups"][key][1], quotes=[card(k, lang) for k in items]))
    fill = lambda t: t.format(count=COUNT, n=n, avg=avg)
    p.update(groups=groups, feature=card(FEATURE, lang), n=n, lead=fill(p["lead"]), stats=[(fill(v), fill(k)) for v, k in p["stats"]])
    return p


def check(path):
    """python3 reviews.py FILE.json : every quote must be, word for word, inside a public review of that client ([{reviewer_username, comment}])."""
    import json
    norm = lambda t: " ".join(t.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').split())
    real = {}
    for r in json.load(open(path)):
        real.setdefault(r["reviewer_username"], []).append(norm(r["comment"]))
    bad = 0
    for k, q in R.items():
        for piece in q["text"].split("…"):
            if not any(norm(piece) in t for t in real.get(q["who"], [])):
                bad += 1; print("NOT FOUND", k, q["who"], piece.strip()[:80])
    print(len(R), "quotes,", bad, "not found")


if __name__ == "__main__":
    import sys
    check(sys.argv[1])
