#!/usr/bin/env python3
"""
Builds one page per country answering "Does <country> accept apostilles?",
in English and Spanish, so people who search that exact question find us:

  apostille-countries/<country>/index.html
  es/paises-apostilla/<país>/index.html

Which countries get a page: MEMBER_PAGES and NONMEMBER_PAGES in
build_apostille_pages.py. Legalization details for non-members come from
build_legalization_pages.py. Also refreshes the country-page block in sitemap.xml.

Run after the other two scripts:
  python scripts/build_apostille_pages.py
  python scripts/build_legalization_pages.py
  python scripts/build_country_pages.py
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_apostille_pages as ap  # noqa: E402
import build_legalization_pages as lg  # noqa: E402

ROOT, BASE, esc = ap.ROOT, ap.BASE, ap.esc
CHECKED = ap.CHECKED
YEAR = CHECKED["iso"][:4]
ES_NAME = {c[0]: c[1] for c in ap.COUNTRIES}
ES_NAME.update(ap.NONMEMBER_PAGES)
LG_BY_EN = {c["en"]["name"]: c for c in lg.COUNTRIES}

EN_THE = {"Dominican Republic", "United Arab Emirates"}
ES_LOC = {"Dominican Republic": "la República Dominicana", "United Arab Emirates": "los Emiratos Árabes Unidos"}
TRANSLATOR = {
    "Mexico": {"en": " (in Mexico, a <em>perito traductor</em>)", "es": " (en México, un <em>perito traductor</em>)"},
    "Spain": {"en": " (in Spain, a <em>traductor jurado</em>, or sworn translator)", "es": " (en España, un <em>traductor jurado</em>)"},
}


def en_name(n, start=False):
    if n in EN_THE:
        return ("The " if start else "the ") + n
    return n


def es_loc(n):
    return ES_LOC.get(n, ES_NAME[n])


def cite_ids(html):
    i = 0

    def sub(m):
        nonlocal i
        i += 1
        return f'<li id="cite-{i}">'
    return re.sub(r"<li>", sub, html)


def ref(n):
    return f'<sup><a href="#cite-{n}">[{n}]</a></sup>'


def member_content(n, lang):
    date = ap.fmt_date(ap.MEMBER_PAGES[n], lang)
    asof = CHECKED[lang]
    tr_extra = TRANSLATOR.get(n, {}).get(lang, "")
    others = sorted([x for x in ap.MEMBER_PAGES if x != n], key=lambda x: ap.fold(x if lang == "en" else ES_NAME[x]))
    if lang == "en":
        N1, N = en_name(n, True), en_name(n)
        c = {
            "title": f"Does {N} Accept Apostilles? Yes ({YEAR}) | Colorado Apostille Help",
            "desc": (f"Yes. {N1} is part of the Hague Apostille Convention, in force there since {date}. How to apostille a Colorado "
                     f"document for {N}, with bilingual help in Denver. Current as of {asof}."),
            "h1": f"Does {N} accept apostilles?",
            "verdict": "Yes.",
            "answer": (f"{N1} is a party to the Hague Apostille Convention. The Convention has been in force for {N} since {date}{ref(2)}, "
                       f"so a U.S. apostille is accepted there without embassy legalization."),
            "asof": f"Current as of {asof}, per the official HCCH status table{ref(2)}.",
            "steps_h2": f"How to apostille a Colorado document for {N}",
            "steps": [
                ("Prepare the document", "A power of attorney, affidavit or letter is signed in front of a Colorado Notary Public. A birth, marriage or death certificate needs a certified copy from the Colorado office that issued it."),
                ("Colorado Secretary of State apostille", f"The Colorado Secretary of State issues the apostille{ref(3)}{ref(4)}. The request names the destination country: {N}."),
                (f"Send it to {N}", "Once it's apostilled, the document is ready to use. I can ship it with tracking."),
            ],
            "exc": (f"<strong>Federal documents</strong>, like an FBI background check, are apostilled by the U.S. Department of State instead{ref(5)}{ref(6)}. "
                    "<strong>Documents from another state</strong> are apostilled by that state."),
            "tr_h2": f"Do I need a translation for {N}?",
            "tr_p": (f"Usually, yes: documents in English generally need a Spanish translation to be used in {N}. I prepare certified "
                     f"<strong>Spanish ↔ English</strong> translations here in the United States. Some offices in {N} only accept a translation "
                     f"done or certified by an official translator from that country{tr_extra}, so confirm with the office receiving your document first."),
            "help_h2": f"Colorado apostilles for {N}, in English or Spanish",
            "help_p": ("I notarize your document, get the Colorado Secretary of State apostille, and ship it with tracking. "
                       "Apostille service from $85 plus the state fee, with the full price in writing before we start."),
            "others_h2": "Other Spanish-speaking countries",
            "others": [(x, x) for x in others],
            "faq": [
                (f"Does {N} accept apostilles?", f"Yes. {N1} is part of the Hague Apostille Convention, in force there since {date}. A U.S. apostille is accepted without embassy legalization (as of {asof})."),
                (f"How do I apostille a document from Colorado for {N}?", f"Have the document notarized by a Colorado Notary Public, or get a certified copy from the Colorado office that issued it, then request an apostille from the Colorado Secretary of State and name {N} as the destination country."),
                (f"Do I need a Spanish translation for {N}?", f"Usually. Some offices in {N} accept a certified translation made in the U.S., and others require an official translator from that country, so confirm with the office receiving your document."),
            ],
        }
    else:
        L = es_loc(n)
        c = {
            "title": f"¿Se acepta la apostilla en {L}? Sí ({YEAR}) | Apostillas en Colorado",
            "desc": (f"Sí. Este país forma parte del Convenio de la Apostilla de La Haya, vigente desde el {date}. Cómo apostillar un documento "
                     f"de Colorado para usarlo en {L}, con ayuda en español en Denver. Vigente al {asof}."),
            "h1": f"¿Se acepta la apostilla en {L}?",
            "verdict": "Sí.",
            "answer": (f"Este país forma parte del Convenio de la Apostilla de La Haya. El Convenio está vigente para este país desde el {date}{ref(2)}, "
                       f"así que en {L} se acepta una apostilla de Estados Unidos sin legalización consular."),
            "asof": f"Vigente al {asof}, según la tabla oficial de la HCCH{ref(2)}.",
            "steps_h2": f"Cómo apostillar un documento de Colorado para {L}",
            "steps": [
                ("Preparar el documento", "Un poder, una declaración jurada o una carta se firma ante un Notary Public de Colorado. Un acta de nacimiento, matrimonio o defunción necesita una copia certificada de la oficina de Colorado que la emitió."),
                ("Apostilla de la Secretaría de Estado de Colorado", f"La Secretaría de Estado de Colorado emite la apostilla{ref(3)}{ref(4)}. En la solicitud se indica el país de destino: {ES_NAME[n]}."),
                ("Mandarlo al país de destino", "Ya apostillado, el documento está listo para usarse. Yo puedo mandarlo por paquetería con número de seguimiento."),
            ],
            "exc": (f"<strong>Documentos federales</strong>, como una carta de antecedentes del FBI: los apostilla el Departamento de Estado de EE. UU.{ref(5)}{ref(6)} "
                    "<strong>Documentos de otro estado</strong>: los apostilla ese estado."),
            "tr_h2": f"¿Necesito traducción para {L}?",
            "tr_p": (f"Por lo general, sí: los documentos en inglés casi siempre necesitan traducción al español para usarse en {L}. Yo preparo "
                     f"traducciones certificadas <strong>solo de español ↔ inglés</strong>, aquí en Estados Unidos. Algunas oficinas en {L} solo aceptan "
                     f"una traducción hecha o certificada por un traductor oficial de ese país{tr_extra}, así que confirme primero con la oficina que va a recibir su documento."),
            "help_h2": f"Apostillas de Colorado para {L}, en español o inglés",
            "help_p": ("Notarizo su documento, tramito la apostilla de la Secretaría de Estado de Colorado y lo mando por paquetería con número de seguimiento. "
                       "Servicio de apostilla desde $85 más la tarifa del estado, con el precio completo por escrito antes de empezar."),
            "others_h2": "Otros países de habla hispana",
            "others": [(x, ES_NAME[x]) for x in others],
            "faq": [
                (f"¿Se acepta la apostilla en {L}?", f"Sí. Este país forma parte del Convenio de la Apostilla de La Haya, vigente desde el {date}. En {L} se acepta una apostilla de EE. UU. sin legalización consular (vigente al {asof})."),
                (f"¿Cómo apostillo un documento de Colorado para {L}?", f"Notarice el documento ante un Notary Public de Colorado, o pida una copia certificada a la oficina de Colorado que lo emitió, y luego solicite la apostilla a la Secretaría de Estado de Colorado indicando {ES_NAME[n]} como país de destino."),
                (f"¿Necesito traducción al español para {L}?", f"Por lo general, sí. Algunas oficinas en {L} aceptan una traducción certificada hecha en EE. UU., y otras exigen un traductor oficial de ese país, así que confirme con la oficina que va a recibir su documento."),
            ],
        }
    c["extra_cites"] = []
    return c


def nonmember_content(n, lang):
    info = LG_BY_EN[n]
    asof = CHECKED[lang]
    lt = lg.T[lang]
    others = sorted([x for x in ap.NONMEMBER_PAGES if x != n], key=lambda x: ap.fold(x if lang == "en" else ES_NAME[x]))
    spanish = n in ("Cuba", "Equatorial Guinea")
    if lang == "en":
        N1, N = en_name(n, True), en_name(n)
        c = {
            "title": f"Does {N} Accept Apostilles? No: How to Legalize Documents ({YEAR}) | Denver",
            "desc": (f"No. {N1} is not part of the Hague Apostille Convention, so documents need authentication and embassy legalization. "
                     f"Step-by-step for Colorado documents, with bilingual help in Denver. Current as of {asof}."),
            "h1": f"Does {N} accept apostilles?",
            "verdict": "No.",
            "answer": (f"{N1} is not a party to the Hague Apostille Convention and is not listed in the HCCH status table{ref(2)}. "
                       f"Documents for {N} need authentication and legalization instead of an apostille."),
            "asof": f"Current as of {asof}, per the official HCCH status table{ref(2)}.",
            "steps_h2": f"How to legalize a Colorado document for {N}",
            "where": info["en"]["where"], "notes": info["en"]["notes"],
            "tr_h2": "Translations",
            "tr_p": ((f"A Spanish translation is often required for {N}. " if spanish else "") + lt["tr_p"]),
            "help_h2": "How I can help",
            "help_p": "I notarize your document, get the Colorado Secretary of State certificate, check the current requirements for your destination, and ship your packet with tracking. You get the full price in writing before we start.",
            "others_h2": "Other countries that don't accept apostilles",
            "others": [(x, x) for x in others],
            "faq": [
                (f"Does {N} accept apostilles?", f"No. {N1} is not part of the Hague Apostille Convention (as of {asof}). Documents need authentication and legalization by its embassy or consulate."),
                (f"How do I legalize a Colorado document for {N}?", f"{info['en']['notes']} Where: {info['en']['where']}"),
            ],
        }
    else:
        L = es_loc(n)
        c = {
            "title": f"¿Se acepta la apostilla en {L}? No: cómo legalizar documentos ({YEAR}) | Denver",
            "desc": (f"No. Este país no forma parte del Convenio de la Apostilla de La Haya, así que los documentos necesitan autenticación y legalización consular. "
                     f"Paso a paso para documentos de Colorado, con ayuda en español en Denver. Vigente al {asof}."),
            "h1": f"¿Se acepta la apostilla en {L}?",
            "verdict": "No.",
            "answer": (f"Este país no forma parte del Convenio de la Apostilla de La Haya y no aparece en la tabla de estado de la HCCH{ref(2)}. "
                       f"Los documentos para {L} necesitan autenticación y legalización en lugar de apostilla."),
            "asof": f"Vigente al {asof}, según la tabla oficial de la HCCH{ref(2)}.",
            "steps_h2": f"Cómo legalizar un documento de Colorado para {L}",
            "where": info["es"]["where"], "notes": info["es"]["notes"],
            "tr_h2": "Traducciones",
            "tr_p": ((f"Para {L} es común que pidan traducción al español. " if spanish else "") + lt["tr_p"]),
            "help_h2": "Cómo le puedo ayudar",
            "help_p": "Notarizo su documento, tramito el certificado de la Secretaría de Estado de Colorado, reviso los requisitos actuales de su país de destino y mando su paquete por paquetería con número de seguimiento. Recibe el precio completo por escrito antes de empezar.",
            "others_h2": "Otros países que no aceptan la apostilla",
            "others": [(x, ES_NAME[x]) for x in others],
            "faq": [
                (f"¿Se acepta la apostilla en {L}?", f"No. Este país no forma parte del Convenio de la Apostilla de La Haya (vigente al {asof}). Los documentos necesitan autenticación y legalización en su embajada o consulado."),
                (f"¿Cómo legalizo un documento de Colorado para {L}?", f"{info['es']['notes']} Dónde: {info['es']['where']}"),
            ],
        }
    official = "Official page" if lang == "en" else "Página oficial"
    c["extra_cites"] = [((f"{ES_NAME[n] if lang == 'es' else n}: {official.lower()} {'for legalization' if lang == 'en' else 'de legalización'}."), info["link"])]
    c["steps"] = [(s[0], s[1]) for s in lt["steps"]]
    c["exc"] = " ".join(lt["exceptions"])
    return c


def page(n, lang, member):
    c = member_content(n, lang) if member else nonmember_content(n, lang)
    other = "es" if lang == "en" else "en"
    t_ap = ap.T[lang]
    href = ap.page_href(n, lang)
    href_o = ap.page_href(n, other)
    href_en, href_es = ap.page_href(n, "en"), ap.page_href(n, "es")
    url = BASE + href
    list_path = ap.EN_PATH if lang == "en" else ap.ES_PATH
    legal_path = lg.EN_PATH if lang == "en" else lg.ES_PATH
    home = "/" if lang == "en" else "/es/"
    shown = n if lang == "en" else ES_NAME[n]
    head, note, cites = ap.citations(lang, extra=c["extra_cites"])
    cites = cite_ids(cites)
    ui = {
        "en": {"home": "Home", "list": "Countries that accept apostilles", "nonlist": "Legalization", "call": "Call or text 303-500-4122",
               "all": "See all 129 countries", "guide": "Full legalization guide", "where": "Where", "notes": "Good to know",
               "faq": "Frequently asked questions", "eyebrow": f"Apostille guide · Current as of {CHECKED['en']} · English & Español",
               "other": "Español", "skip": "Skip to main content", "nav": "Main navigation", "rights": "All Rights Reserved.",
               "disc": "General information, not legal advice. The office receiving your document sets the final requirements."},
        "es": {"home": "Inicio", "list": "Países que aceptan la apostilla", "nonlist": "Legalización", "call": "Llame o escriba al 303-500-4122",
               "all": "Ver los 129 países", "guide": "Guía completa de legalización", "where": "Dónde", "notes": "Bueno saber",
               "faq": "Preguntas frecuentes", "eyebrow": f"Guía de apostillas · Vigente al {CHECKED['es']} · Español & English",
               "other": "English", "skip": "Ir al contenido principal", "nav": "Navegación principal", "rights": "Todos los derechos reservados.",
               "disc": "Información general, no asesoría legal. La oficina que recibe su documento fija los requisitos finales."},
    }[lang]

    crumbs = [(ui["home"], home), (ui["list"], list_path)]
    if not member:
        crumbs.append((ui["nonlist"], legal_path))
    crumbs.append((shown, href))
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": c["title"], "description": c["desc"], "inLanguage": lang,
             "dateModified": CHECKED["iso"], "isPartOf": {"@id": BASE + "/#website"}, "about": {"@id": BASE + "/#organization"},
             "breadcrumb": {"@id": url + "#breadcrumb"}},
            {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": nm, "item": BASE + h} for i, (nm, h) in enumerate(crumbs)]},
            {"@type": "FAQPage", "@id": url + "#faq", "inLanguage": lang, "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in c["faq"]]},
        ],
    }
    crumb_html = " › ".join(f'<a href="{h}">{esc(nm)}</a>' for nm, h in crumbs[:-1]) + f" › {esc(shown)}"
    steps = "\n".join(f'                    <li class="lg-step"><span class="lg-num" aria-hidden="true">{i + 1}</span><div><h3>{esc(s[0])}</h3><p>{s[1]}</p></div></li>'
                      for i, s in enumerate(c["steps"]))
    country_card = "" if member else f'''
                <div class="lg-card">
                    <p><strong>{ui["where"]}:</strong> {esc(c["where"])}</p>
                    <p><strong>{ui["notes"]}:</strong> {esc(c["notes"])}{ref(7)}</p>
                </div>'''
    others = "\n".join(f'                    <li><a href="{ap.page_href(x, lang)}">{esc(lbl)}</a></li>' for x, lbl in c["others"])
    faq = "\n".join(f'''                <details class="faq-item">
                    <summary class="faq-question">{esc(q)}</summary>
                    <div class="faq-answer"><p>{esc(re.sub(r"<[^>]+>", "", a))}</p></div>
                </details>''' for q, a in c["faq"])
    verdict_cls = "cp-yes" if member else "cp-no"
    second_btn = (f'<a href="{list_path}" class="btn btn-secondary">{ui["all"]}</a>' if member
                  else f'<a href="{legal_path}" class="btn btn-secondary">{ui["guide"]}</a>')

    return f'''<!DOCTYPE html>
<!-- GENERATED by scripts/build_country_pages.py. Do not edit by hand. -->
<html lang="{lang}">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{esc(c["title"])}</title>
    <meta name="description" content="{esc(c["desc"])}">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
    <meta name="theme-color" content="#FFFDF9">
    <meta name="author" content="David Quintana — Servicios Quintana LLC">
    <link rel="canonical" href="{url}">
    <link rel="alternate" hreflang="en" href="{BASE + href_en}">
    <link rel="alternate" hreflang="es" href="{BASE + href_es}">
    <link rel="alternate" hreflang="x-default" href="{BASE + href_en}">
    <meta name="geo.region" content="US-CO">
    <meta name="geo.placename" content="Denver, Colorado">
    <meta property="og:type" content="article">
    <meta property="og:locale" content="{'en_US' if lang == 'en' else 'es_US'}">
    <meta property="og:locale:alternate" content="{'es_US' if lang == 'en' else 'en_US'}">
    <meta property="og:site_name" content="Servicios Quintana LLC">
    <meta property="og:title" content="{esc(c["title"])}">
    <meta property="og:description" content="{esc(c["desc"])}">
    <meta property="og:url" content="{url}">
    <meta property="og:image" content="{BASE}/sq-logo-social.png">
    <meta name="twitter:card" content="summary_large_image">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&display=swap" rel="stylesheet">
    <script>
        (function () {{
            var t = null;
            try {{ t = localStorage.getItem('sqTheme'); }} catch (e) {{}}
            document.documentElement.setAttribute('data-theme', t === 'dark' ? 'dark' : 'light');
        }})();
    </script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link rel="stylesheet" href="/styles.css?v={CHECKED["iso"]}">
    <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
    </script>
    <style>
        .ap-nav-links {{ display: flex; align-items: center; gap: 0.25rem; list-style: none; margin: 0 0 0 auto; padding: 0; }}
        .ap-nav-links a {{ color: var(--text); text-decoration: none; font-weight: 500; font-size: 0.9rem; padding: 0.5rem 0.6rem; border-radius: var(--radius-sm); display: inline-block; white-space: nowrap; }}
        .ap-nav-links a:hover {{ color: var(--accent-text); background: var(--bg-alt); }}
        .ap-nav-links a.ap-call {{ background: var(--accent); color: var(--accent-ink); font-weight: 600; }}
        .cp-hero {{ padding: 3.25rem 0 1.75rem; }}
        .cp-hero h1 {{ font-size: clamp(1.9rem, 4.2vw, 2.7rem); line-height: 1.15; margin: 0.5rem 0 1.25rem; color: var(--heading); }}
        .cp-crumbs {{ font-size: 0.85rem; color: var(--muted); margin-bottom: 0.75rem; }}
        .cp-crumbs a {{ color: var(--muted); }}
        .cp-answer {{ display: flex; gap: 1.1rem; align-items: flex-start; background: var(--surface); border: 1px solid var(--border); border-left: 6px solid var(--accent); border-radius: var(--radius); box-shadow: var(--shadow); padding: 1.3rem 1.4rem; max-width: 860px; }}
        .cp-verdict {{ font-family: 'Source Serif 4', Georgia, serif; font-size: 2rem; font-weight: 700; line-height: 1; flex: none; }}
        .cp-yes .cp-verdict {{ color: #1f7a4d; }}
        .cp-no .cp-verdict {{ color: #b3261e; }}
        .cp-answer p {{ margin: 0; font-size: 1.1rem; line-height: 1.6; color: var(--text); }}
        .cp-asof {{ font-size: 0.9rem; color: var(--muted); margin: 0.9rem 0 1.25rem; }}
        .cp-asof .fas {{ color: var(--accent-text); margin-right: 0.3rem; }}
        sup a {{ text-decoration: none; font-size: 0.75em; color: var(--accent-text); }}
        .lg-block {{ padding: 2.1rem 0; border-top: 1px solid var(--border); }}
        .lg-block h2 {{ font-size: clamp(1.4rem, 3vw, 1.8rem); color: var(--heading); margin: 0 0 0.75rem; }}
        .lg-block > .container > p {{ line-height: 1.65; color: var(--text-2); max-width: 820px; }}
        .lg-steps {{ list-style: none; padding: 0; margin: 1.1rem 0; display: grid; gap: 0.8rem; max-width: 860px; }}
        .lg-step {{ display: flex; gap: 1rem; align-items: flex-start; background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 1rem 1.2rem; }}
        .lg-num {{ flex: none; width: 2rem; height: 2rem; border-radius: 999px; background: var(--accent); color: var(--accent-ink); font-weight: 700; display: grid; place-items: center; }}
        .lg-step h3 {{ font-size: 1.05rem; margin: 0.1rem 0 0.3rem; color: var(--heading); }}
        .lg-step p {{ margin: 0; line-height: 1.6; color: var(--text-2); }}
        .lg-card {{ background: var(--surface); border: 1px solid var(--border); border-top: 4px solid var(--accent); border-radius: var(--radius); padding: 1.2rem 1.3rem; max-width: 860px; margin-top: 1rem; }}
        .lg-card p {{ margin: 0 0 0.6rem; line-height: 1.6; color: var(--text-2); }}
        .lg-card p:last-child {{ margin: 0; }}
        .cp-exc {{ font-size: 0.95rem; line-height: 1.6; color: var(--text-2); max-width: 860px; }}
        .ap-chips {{ display: flex; flex-wrap: wrap; gap: 0.5rem; list-style: none; padding: 0; margin: 1rem 0; }}
        .ap-chips li a {{ display: inline-block; padding: 0.45rem 0.85rem; border: 1px solid var(--border); border-radius: 999px; background: var(--surface); font-weight: 600; font-size: 0.95rem; color: var(--heading); text-decoration: none; }}
        .ap-chips li a:hover {{ border-color: var(--accent); color: var(--accent-text); }}
        .lg-cta {{ display: flex; flex-wrap: wrap; gap: 0.75rem; margin-top: 1rem; }}
        .lg-faq {{ display: grid; gap: 0.75rem; max-width: 860px; }}
        .ap-cite {{ line-height: 1.6; color: var(--text-2); padding-left: 1.4rem; max-width: 900px; font-size: 0.925rem; }}
        .ap-cite li {{ margin-bottom: 0.5rem; scroll-margin-top: 90px; }}
        .ap-cite li:target {{ background: var(--bg-alt); }}
        .ap-foot {{ padding: 2rem 0 3rem; font-size: 0.85rem; line-height: 1.6; color: var(--band-text); }}
        .ap-foot a, .ap-foot strong {{ color: inherit; }}
        .ap-foot a {{ text-decoration: underline; }}
        .ap-foot p {{ margin: 0 0 0.75rem; }}
        @media (max-width: 760px) {{
            .ap-nav-links .ap-hide-sm {{ display: none; }}
            .lg-cta .btn {{ width: 100%; justify-content: center; }}
            .cp-answer {{ flex-direction: column; gap: 0.5rem; }}
        }}
    </style>
</head>
<body>
    <a href="#main-content" class="skip-link">{ui["skip"]}</a>
    <nav class="navbar" aria-label="{ui["nav"]}">
        <div class="container nav-container">
            <a href="{home}" class="logo">
                <img src="/sq-mark.png" alt="" class="logo-mark" width="62" height="32">
                Servicios Quintana <span class="llc">LLC</span>
            </a>
            <ul class="ap-nav-links" role="list">
                <li class="ap-hide-sm"><a href="{home}">{ui["home"]}</a></li>
                <li class="ap-hide-sm"><a href="{list_path}">{ui["list"]}</a></li>
                <li><a href="{href_o}" hreflang="{other}" lang="{other}">{ui["other"]}</a></li>
                <li><a href="tel:+13035004122" class="ap-call"><i class="fas fa-phone" aria-hidden="true"></i> 303&#8209;500&#8209;4122</a></li>
            </ul>
            <button type="button" id="theme-toggle" class="theme-toggle" aria-label="Light / dark" title="Light / dark">
                <svg class="theme-icon-sun" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>
                <svg class="theme-icon-moon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>
            </button>
        </div>
    </nav>

    <main id="main-content">
        <header class="cp-hero">
            <div class="container">
                <p class="cp-crumbs">{crumb_html}</p>
                <p class="eyebrow">{esc(ui["eyebrow"])}</p>
                <h1>{esc(c["h1"])}</h1>
                <div class="cp-answer {verdict_cls}">
                    <span class="cp-verdict">{c["verdict"]}</span>
                    <p>{c["answer"]}</p>
                </div>
                <p class="cp-asof"><i class="fas fa-scale-balanced" aria-hidden="true"></i> {c["asof"]}</p>
                <div class="lg-cta">
                    <a href="tel:+13035004122" class="btn btn-primary"><i class="fas fa-phone" aria-hidden="true"></i> {ui["call"]}</a>
                    {second_btn}
                </div>
            </div>
        </header>

        <section class="lg-block" aria-labelledby="cp-steps">
            <div class="container">
                <h2 id="cp-steps">{esc(c["steps_h2"])}</h2>
                <ol class="lg-steps">
{steps}
                </ol>
                <p class="cp-exc">{c["exc"]}</p>{country_card}
            </div>
        </section>

        <section class="lg-block" aria-labelledby="cp-tr">
            <div class="container">
                <h2 id="cp-tr">{esc(c["tr_h2"])}</h2>
                <p>{c["tr_p"]}</p>
            </div>
        </section>

        <section class="lg-block" aria-labelledby="cp-help">
            <div class="container">
                <h2 id="cp-help">{esc(c["help_h2"])}</h2>
                <p>{esc(c["help_p"])}</p>
                <div class="lg-cta">
                    <a href="tel:+13035004122" class="btn btn-primary"><i class="fas fa-phone" aria-hidden="true"></i> {ui["call"]}</a>
                    <a href="{home}#document-shipping" class="btn btn-secondary">{t_ap["cta_prices"]}</a>
                </div>
            </div>
        </section>

        <section class="lg-block" aria-labelledby="cp-faq">
            <div class="container">
                <h2 id="cp-faq">{ui["faq"]}</h2>
                <div class="lg-faq">
{faq}
                </div>
            </div>
        </section>

        <section class="lg-block" aria-labelledby="cp-others">
            <div class="container">
                <h2 id="cp-others">{esc(c["others_h2"])}</h2>
                <ul class="ap-chips">
{others}
                </ul>
            </div>
        </section>

        <section class="lg-block" aria-labelledby="cp-src">
            <div class="container">
                <h2 id="cp-src">{head}</h2>
                <p class="cp-asof">{esc(note)}</p>
                {cites}
                <p class="cp-exc">{ui["disc"]}</p>
            </div>
        </section>
    </main>

    <footer class="ap-foot">
        <div class="container">
            <p><strong>Servicios Quintana LLC</strong> · 5128 E Colfax Ave, Denver, CO 80220 · <a href="tel:+13035004122">303&#8209;500&#8209;4122</a> · <a href="mailto:admin@serviciosquintana.com">admin@serviciosquintana.com</a></p>
            <p>{ap.STATUTORY["en"]}</p>
            <p>{ap.STATUTORY["es"]}</p>
            <p>© {YEAR} Servicios Quintana LLC. {ui["rights"]}</p>
        </div>
    </footer>

    <script>
    (function () {{
        var btn = document.getElementById('theme-toggle');
        if (btn) btn.addEventListener('click', function () {{
            var next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
            document.documentElement.setAttribute('data-theme', next);
            try {{ localStorage.setItem('sqTheme', next); }} catch (e) {{}}
        }});
        try {{ localStorage.setItem('sqLang', '{lang}'); }} catch (e) {{}}
    }})();
    </script>
</body>
</html>
'''


def update_sitemap(urls):
    sm = ROOT / "sitemap.xml"
    s = sm.read_text(encoding="utf-8")
    start, end = "  <!-- COUNTRY-PAGES:START (generated by scripts/build_country_pages.py) -->\n", "  <!-- COUNTRY-PAGES:END -->\n"
    block = start
    for en_u, es_u in urls:
        for loc in (en_u, es_u):
            block += (f"  <url>\n    <loc>{BASE}{loc}</loc>\n    <lastmod>{CHECKED['iso']}</lastmod>\n"
                      f'    <xhtml:link rel="alternate" hreflang="en" href="{BASE}{en_u}"/>\n'
                      f'    <xhtml:link rel="alternate" hreflang="es" href="{BASE}{es_u}"/>\n'
                      f'    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}{en_u}"/>\n  </url>\n')
    block += end
    if start in s:
        s = s[:s.index(start)] + block + s[s.index(end) + len(end):]
    else:
        s = s.replace("</urlset>", block + "</urlset>")
    sm.write_text(s, encoding="utf-8")


def main():
    urls, count = [], 0
    for n in list(ap.MEMBER_PAGES) + list(ap.NONMEMBER_PAGES):
        member = n in ap.MEMBER_PAGES
        for lang in ("en", "es"):
            out = ROOT / ap.page_href(n, lang).strip("/") / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(page(n, lang, member), encoding="utf-8")
            count += 1
        urls.append((ap.page_href(n, "en"), ap.page_href(n, "es")))
    update_sitemap(urls)
    print(f"wrote {count} country pages; sitemap updated")


if __name__ == "__main__":
    main()
