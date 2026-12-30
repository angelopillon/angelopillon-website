# -*- coding: utf-8 -*-
"""The words that move a visitor towards an order: the menu, the line that says who a service is for, the calls after a listening,
the form that shows its price while you fill it in, the offers inside the free tools and at the end of the articles.
Rule: only what is true and already on the price list. No urgency, no invented numbers."""

# ---------------------------------------------------------------- menu
NAV_PRICES = {"en": "Prices", "it": "Prezzi", "de": "Preise", "es": "Precios", "pt": "Preços", "zh": "价格", "ja": "料金"}
NAV_REVIEWS = {"en": "Reviews", "it": "Recensioni", "de": "Bewertungen", "es": "Reseñas", "pt": "Avaliações", "zh": "评价", "ja": "レビュー"}

# ---------------------------------------------------------------- home and service pages
# who: one line for each service, in the order of the price list (mastering, mix and master, stem mastering, feedback)
TX = {
    "it": dict(
        reply="Di solito rispondo entro poche ore, con prezzo e tempi.",
        now=("Adesso il\u00a0tuo.", "Mandami le tracce o il mix. Ti rispondo con prezzo e tempi."),
        want="Vuoi questo suono sul tuo brano?", like="Mi piace il suono di «{t}» in Prima e dopo.",
        sv_h2="Servizi e prezzi",
        who=["Il mix è pronto, manca l’ultimo passo.", "Hai le tracce e vuoi il disco finito.", "Il mix c’è quasi, ma voce o bassi vanno ancora sistemati.", "Mixi tu e vuoi sapere cosa trattiene il brano."],
        was="invece di {p}",
        unsure_s="Te lo dico io", unsure="Non sai quale ti serve?", unsure_p="Mandami quello che hai. Lo ascolto e te lo dico io.",
        ct_h2="Mandami il tuo brano.", ct_h2_mix="Mandami il tuo mix.", ct_intro="Lo ascolto e ti rispondo con prezzo e tempi, di solito entro poche ore.",
        tracks="Quanti brani?", less="Un brano in meno", more="Un brano in più", custom="Su misura", custom_t="Prezzo e tempi dopo l’ascolto", multi_t="Calendario da decidere insieme", save="Risparmi {p}",
        msg="Il brano (facoltativo)", send="Invia il brano", free="Non ti impegna a nulla: decidi dopo aver visto prezzo e tempi.",
        ok="Ricevuto. Ti rispondo a {mail}, di solito entro poche ore.",
        lb_intro="Un solo fonico per tutto il catalogo, così ogni uscita suona al livello della precedente. Tempi e prezzi chiari prima di iniziare.",
        lb_msg="Etichetta:\nBrani o uscite:\nGenere:\nDate di uscita:",
        steps=[("Mi mandi il brano", "Tracce o mix stereo con un link, e due righe su come deve suonare e dove uscirà. Un brano di riferimento aiuta."),
               ("Lo ascolto e ti rispondo", "Prezzo, tempi e quale lavoro serve davvero. Se qualcosa va sistemato prima di iniziare, te lo dico."),
               ("Ricevi la prima versione", "Il mastering in circa 48 ore, mix e master in 3-5 giorni. Con le note su cosa ho cambiato e perché."),
               ("Chiedi le modifiche", "Cambio quello che non ti torna. Quando è giusto ricevi i file finali per streaming, club e download.")],
        faq_which=("Quale servizio mi serve?", "Se il mix è finito, il mastering. Se hai le tracce separate, mix e master. Se il mix ti piace ma voce o bassi vanno ancora sistemati, lo stem mastering. Se mixi tu e vuoi un parere prima di uscire, il feedback sul mix. Nel dubbio mandami quello che hai: lo ascolto e te lo dico io."),
        faq_wrong=("E se la prima versione non mi convince?", "Mi scrivi cosa non torna e la cambio. Nel mastering sono comprese fino a 5 revisioni; nel pacchetto di mix e master fino a 60 stem sono illimitate. Di solito bastano uno o due giri."),
        offer_h="Il lavoro che faccio ogni giorno", rv_prev="Recensioni precedenti", rv_next="Altre recensioni", rv_all="Leggi le recensioni"),
    "en": dict(
        reply="I usually reply within a few hours, with price and timing.",
        now=("Now yours.", "Send me your stems or your mix. I reply with price and timing."),
        want="Want this sound on your track?", like="I like the sound of “{t}” in Before and after.",
        sv_h2="Services and prices",
        who=["The mix is done, the last step is missing.", "You have the stems and want the finished record.", "The mix is almost there, but the vocal or the low end still needs work.", "You mix it yourself and want to know what holds it back."],
        was="instead of {p}",
        unsure_s="I’ll tell you", unsure="Not sure which one you need?", unsure_p="Send me what you have. I listen and tell you.",
        ct_h2="Send me your track.", ct_h2_mix="Send me your mix.", ct_intro="I listen and reply with price and timing, usually within a few hours.",
        tracks="How many tracks?", less="One track less", more="One track more", custom="Custom", custom_t="Price and timing after I listen", multi_t="Schedule agreed together", save="You save {p}",
        msg="About the track (optional)", send="Send the track", free="No commitment: you decide once you have seen price and timing.",
        ok="Got it. I’ll reply to {mail}, usually within a few hours.",
        lb_intro="One engineer for the whole catalogue, so every release sounds at the level of the one before. Clear timing and pricing before we start.",
        lb_msg="Label:\nTracks or releases:\nGenre:\nRelease dates:",
        steps=[("You send the track", "Your stems or stereo mix with a link, and two lines on how it should sound and where it will be released. A reference track helps."),
               ("I listen and reply", "Price, timing and which job it really needs. If something should be fixed before we start, I tell you."),
               ("You get the first version", "Mastering in about 48 hours, mix and master in 3-5 days. With notes on what I changed and why."),
               ("You ask for changes", "I change what feels off. When it is right you get the final files for streaming, club and download.")],
        faq_which=("Which service do I need?", "If the mix is finished, mastering. If you have separate stems, mix and master. If you like the mix but the vocal or the low end still needs work, stem mastering. If you mix it yourself and want an opinion before release, mix feedback. When in doubt, send me what you have: I listen and tell you."),
        faq_wrong=("What if the first version isn’t right?", "You write what feels off and I change it. Mastering includes up to 5 revisions; in the mix and master package with up to 60 stems they are unlimited. One or two rounds are usually enough."),
        offer_h="The job I do every day", rv_prev="Previous reviews", rv_next="More reviews", rv_all="Read the reviews"),
    "de": dict(
        reply="Meist antworte ich innerhalb weniger Stunden, mit Preis und Zeitplan.",
        now=("Jetzt deiner.", "Schick mir deine Spuren oder deinen Mix. Ich antworte mit Preis und Zeitplan."),
        want="Willst du diesen Sound für deinen Track?", like="Mir gefällt der Sound von „{t}“ in Vorher und nachher.",
        sv_h2="Leistungen und Preise",
        who=["Der Mix steht, der letzte Schritt fehlt.", "Du hast die Spuren und willst die fertige Platte.", "Der Mix ist fast da, aber Stimme oder Bass brauchen noch Arbeit.", "Du mischst selbst und willst wissen, was den Track bremst."],
        was="statt {p}",
        unsure_s="Sage ich dir", unsure="Nicht sicher, was du brauchst?", unsure_p="Schick mir, was du hast. Ich höre rein und sage es dir.",
        ct_h2="Schick mir deinen Track.", ct_h2_mix="Schick mir deinen Mix.", ct_intro="Ich höre rein und antworte mit Preis und Zeitplan, meist innerhalb weniger Stunden.",
        tracks="Wie viele Tracks?", less="Ein Track weniger", more="Ein Track mehr", custom="Individuell", custom_t="Preis und Zeitplan nach dem Hören", multi_t="Zeitplan nach Absprache", save="Du sparst {p}",
        msg="Zum Track (optional)", send="Track senden", free="Unverbindlich: Du entscheidest, wenn du Preis und Zeitplan gesehen hast.",
        ok="Angekommen. Ich antworte an {mail}, meist innerhalb weniger Stunden.",
        lb_intro="Ein Engineer für den ganzen Katalog, damit jedes Release auf dem Niveau des vorigen klingt. Klare Zeiten und Preise, bevor wir anfangen.",
        lb_msg="Label:\nTracks oder Releases:\nGenre:\nRelease-Termine:",
        steps=[("Du schickst den Track", "Spuren oder Stereo-Mix per Link, dazu zwei Zeilen, wie er klingen und wo er erscheinen soll. Ein Referenztrack hilft."),
               ("Ich höre rein und antworte", "Preis, Zeitplan und welche Arbeit er wirklich braucht. Wenn vorher etwas korrigiert werden sollte, sage ich es dir."),
               ("Du bekommst die erste Version", "Das Mastering in etwa 48 Stunden, Mix und Master in 3-5 Tagen. Mit Notizen, was ich geändert habe und warum."),
               ("Du wünschst dir Änderungen", "Ich ändere, was nicht passt. Wenn es stimmt, bekommst du die finalen Dateien für Streaming, Club und Download.")],
        faq_which=("Welche Leistung brauche ich?", "Wenn der Mix fertig ist: Mastering. Wenn du einzelne Spuren hast: Mix und Master. Wenn dir der Mix gefällt, aber Stimme oder Bass noch Arbeit brauchen: Stem-Mastering. Wenn du selbst mischst und vor dem Release eine Meinung willst: Mix-Feedback. Im Zweifel schick mir, was du hast: Ich höre rein und sage es dir."),
        faq_wrong=("Was, wenn mir die erste Version nicht gefällt?", "Du schreibst mir, was nicht passt, und ich ändere es. Beim Mastering sind bis zu 5 Revisionen dabei; im Mix-und-Master-Paket mit bis zu 60 Stems sind sie unbegrenzt. Meist reichen ein oder zwei Runden."),
        offer_h="Die Arbeit, die ich jeden Tag mache", rv_prev="Vorherige Bewertungen", rv_next="Weitere Bewertungen", rv_all="Bewertungen lesen"),
    "es": dict(
        reply="Normalmente respondo en pocas horas, con precio y plazos.",
        now=("Ahora el\u00a0tuyo.", "Envíame tus pistas o tu mezcla. Te respondo con precio y plazos."),
        want="¿Quieres este sonido en tu tema?", like="Me gusta el sonido de «{t}» en Antes y después.",
        sv_h2="Servicios y precios",
        who=["La mezcla está lista, falta el último paso.", "Tienes las pistas y quieres el disco terminado.", "La mezcla casi está, pero la voz o los graves aún necesitan trabajo.", "Mezclas tú y quieres saber qué frena el tema."],
        was="en vez de {p}",
        unsure_s="Te lo digo yo", unsure="¿No sabes cuál necesitas?", unsure_p="Envíame lo que tengas. Lo escucho y te lo digo yo.",
        ct_h2="Envíame tu tema.", ct_h2_mix="Envíame tu mezcla.", ct_intro="Lo escucho y te respondo con precio y plazos, normalmente en pocas horas.",
        tracks="¿Cuántos temas?", less="Un tema menos", more="Un tema más", custom="A medida", custom_t="Precio y plazos después de escucharlo", multi_t="Calendario a decidir juntos", save="Ahorras {p}",
        msg="Sobre el tema (opcional)", send="Enviar el tema", free="Sin compromiso: decides después de ver precio y plazos.",
        ok="Recibido. Te respondo a {mail}, normalmente en pocas horas.",
        lb_intro="Un solo ingeniero para todo el catálogo, así cada lanzamiento suena al nivel del anterior. Plazos y precios claros antes de empezar.",
        lb_msg="Sello:\nTemas o lanzamientos:\nGénero:\nFechas de lanzamiento:",
        steps=[("Me envías el tema", "Tus pistas o la mezcla estéreo con un enlace, y dos líneas sobre cómo debe sonar y dónde saldrá. Una canción de referencia ayuda."),
               ("Lo escucho y te respondo", "Precio, plazos y qué trabajo necesita de verdad. Si hay que corregir algo antes de empezar, te lo digo."),
               ("Recibes la primera versión", "El mastering en unas 48 horas, mezcla y master en 3-5 días. Con notas sobre qué he cambiado y por qué."),
               ("Pides los cambios", "Cambio lo que no encaja. Cuando está bien recibes los archivos finales para streaming, club y descarga.")],
        faq_which=("¿Qué servicio necesito?", "Si la mezcla está terminada, el mastering. Si tienes las pistas separadas, mezcla y master. Si la mezcla te gusta pero la voz o los graves aún necesitan trabajo, el stem mastering. Si mezclas tú y quieres una opinión antes de publicar, el feedback de mezcla. En caso de duda, envíame lo que tengas: lo escucho y te lo digo yo."),
        faq_wrong=("¿Y si la primera versión no me convence?", "Me escribes qué no encaja y lo cambio. En mastering se incluyen hasta 5 revisiones; en el paquete de mezcla y master de hasta 60 stems son ilimitadas. Normalmente bastan una o dos rondas."),
        offer_h="El trabajo que hago cada día", rv_prev="Reseñas anteriores", rv_next="Más reseñas", rv_all="Leer las reseñas"),
}


def faqs(lang, old):
    """The questions of the home in the order in which they stop a buyer: which service, what if I don't like it, how long, how to send, how loud, where, the rest.
    `old` is the list of strings.py; the third one (how many revisions) is answered by the second question here."""
    t = TX[lang]
    send, time, _rev, loud, prod, book, langs = old
    return [t["faq_which"], t["faq_wrong"], time, send, loud, book, prod, langs]
