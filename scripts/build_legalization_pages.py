#!/usr/bin/env python3
"""
Builds the bilingual legalization guide (documents for countries that do NOT
accept apostilles) for serviciosquintana.com:

  legalization/index.html     (English)
  es/legalizacion/index.html  (Spanish)

To update: edit STEPS / COUNTRIES below, update CHECKED, then run
  python scripts/build_legalization_pages.py
Never edit the two generated pages by hand. Shared settings (site address,
legal notices) come from build_apostille_pages.py.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_apostille_pages as ap  # noqa: E402

ROOT = ap.ROOT
BASE = ap.BASE
esc = ap.esc
EN_PATH = "/legalization/"
ES_PATH = "/es/legalizacion/"
CHECKED = {"iso": "2026-12-25", "en": "December 25, 2026", "es": "25 de diciembre de 2026"}

LINKS = {
    "co_sos": "https://www.sos.state.co.us/pubs/apostilles/general.html",
    "dos": "https://travel.state.gov/content/travel/en/replace-certify-docs/authenticate-your-document.html",
}

# Each country: names, where to legalize, notes, official link.
COUNTRIES = [
    {
        "id": "cuba",
        "en": {"name": "Cuba", "where": "Consulate of Cuba (consular section of the Embassy of Cuba in Washington, D.C.). It serves the whole United States.",
               "notes": "Usually needs the Colorado certificate and the U.S. Department of State authentication first. A Spanish translation is commonly required, and the Cuban side may send the document to Cuba's foreign ministry before it's finished, so plan extra time."},
        "es": {"name": "Cuba", "where": "Consulado de Cuba (sección consular de la Embajada de Cuba en Washington, D.C.). Atiende a todo Estados Unidos.",
               "notes": "Por lo general necesita primero el certificado de Colorado y la autenticación del Departamento de Estado de EE. UU. Es común que pidan traducción al español, y el trámite cubano puede pasar por el Ministerio de Relaciones Exteriores de Cuba, así que calcule más tiempo."},
        "link": "https://misiones.cubaminrex.cu/en/usa/consular-services",
    },
    {
        "id": "guinea-ecuatorial",
        "en": {"name": "Equatorial Guinea", "where": "Embassy of Equatorial Guinea in Washington, D.C., or its Consulate General in Houston.",
               "notes": "U.S. documents must be legalized by the embassy or the Houston consulate to be valid there. Spanish is an official language, so ask whether a Spanish translation is needed."},
        "es": {"name": "Guinea Ecuatorial", "where": "Embajada de Guinea Ecuatorial en Washington, D.C., o su Consulado General en Houston.",
               "notes": "Los documentos de EE. UU. deben ser legalizados por la embajada o el consulado de Houston para que tengan validez allá. El español es idioma oficial, así que pregunte si necesitan traducción al español."},
        "link": "https://www.egembassydc.com/consular-services",
    },
    {
        "id": "haiti",
        "en": {"name": "Haiti", "where": "Embassy of Haiti in Washington, D.C., or a Haitian Consulate General.",
               "notes": "Haiti's consular service legalizes U.S. documents only after the U.S. Department of State has authenticated them. The usual order: Notary Public, Secretary of State, U.S. Department of State, then Haiti."},
        "es": {"name": "Haití", "where": "Embajada de Haití en Washington, D.C., o un Consulado General de Haití.",
               "notes": "El servicio consular de Haití solo legaliza documentos de EE. UU. que ya autenticó el Departamento de Estado de EE. UU. El orden normal: Notary Public, Secretaría de Estado, Departamento de Estado de EE. UU. y luego Haití."},
        "link": "https://www.haiti.org/authentication-of-u-s-documents/",
    },
    {
        "id": "egypt",
        "en": {"name": "Egypt", "where": "Embassy of Egypt in Washington, D.C., or the Egyptian consulate whose area covers you.",
               "notes": "Egypt asks for the Secretary of State authentication and then the U.S. Department of State before its own legalization, plus a copy of each original document."},
        "es": {"name": "Egipto", "where": "Embajada de Egipto en Washington, D.C., o el consulado egipcio que cubre su zona.",
               "notes": "Egipto pide la autenticación de la Secretaría de Estado y luego la del Departamento de Estado de EE. UU. antes de su propia legalización, además de una copia de cada documento original."},
        "link": "https://egyptembassy.net/consular-services/legalization/personal-legalization-procedure/",
    },
    {
        "id": "nigeria",
        "en": {"name": "Nigeria", "where": "Embassy of Nigeria in Washington, D.C. (consular section).",
               "notes": "State documents are authenticated by the Secretary of State first, then by the U.S. Department of State, and then the Embassy of Nigeria authenticates the Department of State seal."},
        "es": {"name": "Nigeria", "where": "Embajada de Nigeria en Washington, D.C. (sección consular).",
               "notes": "Los documentos estatales se autentican primero en la Secretaría de Estado, luego en el Departamento de Estado de EE. UU., y después la Embajada de Nigeria autentica el sello del Departamento de Estado."},
        "link": "https://travel.state.gov/content/travel/en/legal/Judicial-Assistance-Country-Information/Nigeria.html",
    },
    {
        "id": "uae",
        "en": {"name": "United Arab Emirates", "where": "UAE Embassy in Washington, D.C., or a UAE consulate (attestation).",
               "notes": "Personal documents must be attested by the U.S. Department of State before the UAE will attest them. Many UAE employers and agencies also need a final attestation from the UAE Ministry of Foreign Affairs. Business documents have extra rules."},
        "es": {"name": "Emiratos Árabes Unidos", "where": "Embajada de los EAU en Washington, D.C., o un consulado de los EAU (atestación).",
               "notes": "Los documentos personales deben ser atestados por el Departamento de Estado de EE. UU. antes de que los EAU los atesten. Muchos empleadores y oficinas en los EAU piden además una atestación final del Ministerio de Relaciones Exteriores de los EAU. Los documentos de empresa tienen reglas adicionales."},
        "link": "https://www.uae-embassy.org/visas-services/document-legalizations-authentication/general-information",
    },
    {
        "id": "qatar",
        "en": {"name": "Qatar", "where": "Embassy of Qatar in Washington, D.C., or a Qatari consulate.",
               "notes": "Usually needs the Secretary of State and U.S. Department of State steps first. After arrival, documents are often attested again by Qatar's Ministry of Foreign Affairs."},
        "es": {"name": "Catar", "where": "Embajada de Catar en Washington, D.C., o un consulado de Catar.",
               "notes": "Por lo general necesita primero la Secretaría de Estado y el Departamento de Estado de EE. UU. Al llegar, es común que el Ministerio de Relaciones Exteriores de Catar vuelva a atestar el documento."},
        "link": "https://www.mofa.gov.qa/en/consular-services/legalization",
    },
    {
        "id": "kenya",
        "en": {"name": "Kenya", "where": "Embassy of Kenya in Washington, D.C.",
               "notes": "Usually needs the Secretary of State and U.S. Department of State steps first. Some Kenyan offices also ask for authentication by Kenya's Ministry of Foreign Affairs."},
        "es": {"name": "Kenia", "where": "Embajada de Kenia en Washington, D.C.",
               "notes": "Por lo general necesita primero la Secretaría de Estado y el Departamento de Estado de EE. UU. Algunas oficinas de Kenia piden además la autenticación del Ministerio de Relaciones Exteriores de Kenia."},
        "link": "https://kenyaembassydc.org/",
    },
]

T = {
    "en": {
        "path": EN_PATH, "home": "/", "apostille": ap.EN_PATH,
        "other_label": "Español", "other_aria": "Ver esta página en español", "og_locale": "en_US",
        "title": "Legalizing Documents for Countries That Don't Accept Apostilles | Denver, Colorado",
        "desc": ("Step-by-step guide to authentication and embassy legalization for countries outside the Hague Apostille Convention, "
                 "like Cuba, Haiti, Egypt, Nigeria, the UAE, Qatar and Kenya. Bilingual help in Denver, in English or Spanish (se habla español)."),
        "nav_home": "Home", "nav_ap": "Apostille countries",
        "eyebrow": f"Legalization guide · Checked {CHECKED['en']} · English & Español",
        "crumb_home": "Home", "crumb_ap": "Countries that accept apostilles", "crumb_page": "Legalization",
        "h1": "Legalizing documents for countries that don't accept apostilles",
        "lead": ("If your country isn't part of the Hague Apostille Convention, an apostille won't be accepted. Instead, your document goes through a chain of "
                 "certifications, and each office confirms the one before it. It takes longer, but it follows the same basic steps every time. "
                 "I'm David Quintana, a bilingual Colorado Notary Public in Denver. Here's how the process works."),
        "check": "Not sure if your country accepts apostilles?",
        "check_link": "Check the list of 129 countries",
        "steps_h2": "The steps, in order",
        "steps": [
            ("Prepare the document",
             "A power of attorney, affidavit or letter is signed in front of a Colorado Notary Public. A birth, marriage or death certificate needs a certified copy from the Colorado office that issued it. The Colorado Secretary of State only accepts originals or certified copies issued by Colorado offices and Colorado notaries."),
            ("Colorado Secretary of State",
             "Colorado issues one certificate of authentication. For apostille countries it works as the apostille; for these countries it's the first government step. Always tell them the destination country."),
            ("U.S. Department of State",
             "The Office of Authentications adds a federal authentication certificate (form DS-4194). Most of the countries below require this step before their embassy will accept the document."),
            ("Embassy or consulate of the destination country",
             "The country's embassy or consulate in the United States legalizes the document. Each one sets its own forms, fees, copies and return-envelope rules."),
            ("Sometimes: a final step in that country",
             "Some countries, such as the United Arab Emirates and Qatar, also have their foreign ministry attest the document after it arrives."),
        ],
        "exceptions_h3": "Two exceptions",
        "exceptions": [
            "<strong>Federal documents</strong> (for example, an FBI background check) skip the Colorado step and start at the U.S. Department of State.",
            "<strong>Documents from another state</strong> start at that state's Secretary of State, not Colorado's.",
        ],
        "countries_h2": "Country notes",
        "countries_p": "The countries people ask about most. Requirements change, so always check the official link before you send anything.",
        "where": "Where", "notes": "Good to know", "official": "Official page",
        "tr_h2": "Translations",
        "tr_p": ("Many embassies require a translation into their official language, and some want it attached before the authentications. I prepare certified <strong>Spanish ↔ English</strong> translations only, here in the United States. Some countries don't accept a translation made in the U.S.: they require it to be done or certified by an official translator from that country, or to be translated there. Before you order a translation, ask the embassy or the office receiving your document which kind it accepts."),
        "time_h2": "How long it takes",
        "time_p": ("Plan for several weeks. Each office has its own processing time, and the document travels between them. "
                   "Start early if you have a deadline, like a wedding, a job start date or a court date."),
        "help_h2": "How I can help",
        "help_items": [
            "Notarize your document in English or Spanish, at your home, office or a Community Hub.",
            "Get the Colorado Secretary of State certificate.",
            "Check the current requirements for your destination country before anything is sent.",
            "Ship your packet with tracking to the next office.",
        ],
        "help_p": "Tell me the document and the country, and you'll get the full price in writing before we start.",
        "cta_call": "Call or text 303-500-4122",
        "faq_h2": "Frequently asked questions",
        "faq": [
            ("Can I use an apostille for a country that isn't in the Hague Convention?",
             "No. Countries outside the Hague Apostille Convention don't accept apostilles. They need authentication and legalization by their embassy or consulate instead."),
            ("What is the difference between an apostille and legalization?",
             "An apostille is one certificate that every Hague Convention country accepts. Legalization is a chain: the state authenticates the document, the U.S. Department of State usually authenticates the state, and then the destination country's embassy or consulate legalizes it."),
            ("Do I have to go to Washington, D.C.?",
             "Usually not. The U.S. Department of State and most embassies accept documents by mail, but each office sets its own rules, fees and return-envelope requirements."),
            ("How do I legalize a document for Cuba from Colorado?",
             "A Colorado document for Cuba is usually authenticated by the Colorado Secretary of State, then by the U.S. Department of State, and then legalized by the Consulate of Cuba in Washington, D.C. A Spanish translation is commonly required."),
            ("Can you handle the whole process?",
             "I notarize your document, get the Colorado certificate, check your destination country's current requirements, and ship your packet with tracking. You get the full price in writing before we start."),
        ],
        "src_h2": "Sources and disclaimer",
        "src_p": (f"Checked on {CHECKED['en']} against the Colorado Secretary of State, the U.S. Department of State and each country's official pages linked above. "
                  "Embassies change their rules, fees and processing times without notice, and the office receiving your document sets the final requirements. "
                  "This page is general information, not legal advice."),
        "src_co": "Colorado Secretary of State: apostilles and authentications",
        "src_dos": "U.S. Department of State: authenticate your document",
        "rights": "All Rights Reserved.",
        "skip": "Skip to main content", "navlabel": "Main navigation",
    },
    "es": {
        "path": ES_PATH, "home": "/es/", "apostille": ap.ES_PATH,
        "other_label": "English", "other_aria": "View this page in English", "og_locale": "es_US",
        "title": "Legalización de documentos para países que no aceptan la apostilla | Denver, Colorado",
        "desc": ("Guía paso a paso de la autenticación y la legalización consular para países fuera del Convenio de la Apostilla, "
                 "como Cuba, Haití, Egipto, Nigeria, los Emiratos Árabes Unidos, Catar y Kenia. Ayuda en Denver, en español o inglés, con David Quintana, Notary Public bilingüe."),
        "nav_home": "Inicio", "nav_ap": "Países con apostilla",
        "eyebrow": f"Guía de legalización · Revisada el {CHECKED['es']} · Español & English",
        "crumb_home": "Inicio", "crumb_ap": "Países que aceptan la apostilla", "crumb_page": "Legalización",
        "h1": "Legalización de documentos para países que no aceptan la apostilla",
        "lead": ("Si su país no forma parte del Convenio de la Apostilla de La Haya, no aceptará una apostilla. En su lugar, el documento pasa por una cadena de "
                 "certificaciones, y cada oficina confirma la anterior. Toma más tiempo, pero siempre sigue los mismos pasos básicos. "
                 "Soy David Quintana, Notary Public bilingüe comisionado en Colorado, en Denver. Así funciona el proceso."),
        "check": "¿No sabe si su país acepta la apostilla?",
        "check_link": "Vea la lista de 129 países",
        "steps_h2": "Los pasos, en orden",
        "steps": [
            ("Preparar el documento",
             "Un poder, una declaración jurada o una carta se firma ante un Notary Public de Colorado. Un acta de nacimiento, matrimonio o defunción necesita una copia certificada de la oficina de Colorado que la emitió. La Secretaría de Estado de Colorado solo acepta originales o copias certificadas emitidas por oficinas de Colorado y por Notary Publics de Colorado."),
            ("Secretaría de Estado de Colorado",
             "Colorado emite un solo certificado de autenticación. Para los países con apostilla funciona como apostilla; para estos países es el primer paso de gobierno. Siempre indique el país de destino."),
            ("Departamento de Estado de EE. UU.",
             "La Oficina de Autenticaciones agrega un certificado de autenticación federal (formulario DS-4194). La mayoría de los países de abajo exigen este paso antes de que su embajada acepte el documento."),
            ("Embajada o consulado del país de destino",
             "La embajada o el consulado del país en Estados Unidos legaliza el documento. Cada uno pone sus propios formularios, tarifas, copias y reglas para el sobre de regreso."),
            ("A veces: un último paso en ese país",
             "Algunos países, como los Emiratos Árabes Unidos y Catar, también hacen que su Ministerio de Relaciones Exteriores ateste el documento cuando llega."),
        ],
        "exceptions_h3": "Dos excepciones",
        "exceptions": [
            "<strong>Documentos federales</strong> (por ejemplo, una carta de antecedentes del FBI): no pasan por Colorado y empiezan en el Departamento de Estado de EE. UU.",
            "<strong>Documentos de otro estado</strong>: empiezan en la Secretaría de Estado de ese estado, no en la de Colorado.",
        ],
        "countries_h2": "Notas por país",
        "countries_p": "Los países por los que más preguntan. Los requisitos cambian, así que siempre revise el enlace oficial antes de mandar algo.",
        "where": "Dónde", "notes": "Bueno saber", "official": "Página oficial",
        "tr_h2": "Traducciones",
        "tr_p": ("Muchas embajadas exigen una traducción a su idioma oficial, y algunas la quieren adjunta antes de las autenticaciones. Yo preparo traducciones certificadas <strong>solo de español ↔ inglés</strong>, aquí en Estados Unidos. Algunos países no aceptan una traducción hecha en EE. UU.: exigen que la haga o la certifique un traductor oficial de ese país, o que se traduzca allá. Antes de pedir una traducción, pregunte a la embajada o a la oficina que va a recibir su documento qué tipo de traducción acepta."),
        "time_h2": "Cuánto tarda",
        "time_p": ("Calcule varias semanas. Cada oficina tiene su propio tiempo de trámite, y el documento viaja entre ellas. "
                   "Empiece con tiempo si tiene una fecha límite, como una boda, el inicio de un trabajo o una audiencia."),
        "help_h2": "Cómo le puedo ayudar",
        "help_items": [
            "Notarizo su documento en español o inglés, en su casa, su oficina o un Punto de Encuentro Comunitario.",
            "Tramito el certificado de la Secretaría de Estado de Colorado.",
            "Reviso los requisitos actuales de su país de destino antes de mandar nada.",
            "Mando su paquete por paquetería, con número de seguimiento, a la siguiente oficina.",
        ],
        "help_p": "Dígame qué documento es y a qué país va, y recibe el precio completo por escrito antes de empezar.",
        "cta_call": "Llame o escriba al 303-500-4122",
        "faq_h2": "Preguntas frecuentes",
        "faq": [
            ("¿Puedo usar una apostilla para un país que no está en el Convenio de La Haya?",
             "No. Los países fuera del Convenio de la Apostilla de La Haya no aceptan la apostilla. Necesitan autenticación y legalización en su embajada o consulado."),
            ("¿Cuál es la diferencia entre apostilla y legalización?",
             "La apostilla es un solo certificado que aceptan todos los países del Convenio de La Haya. La legalización es una cadena: el estado autentica el documento, el Departamento de Estado de EE. UU. por lo general autentica al estado, y luego la embajada o el consulado del país de destino lo legaliza."),
            ("¿Tengo que ir a Washington, D.C.?",
             "Por lo general no. El Departamento de Estado de EE. UU. y la mayoría de las embajadas aceptan documentos por correo, pero cada oficina pone sus propias reglas, tarifas y requisitos para el sobre de regreso."),
            ("¿Cómo legalizo un documento de Colorado para Cuba?",
             "Un documento de Colorado para Cuba por lo general se autentica en la Secretaría de Estado de Colorado, luego en el Departamento de Estado de EE. UU., y después lo legaliza el Consulado de Cuba en Washington, D.C. Es común que pidan traducción al español."),
            ("¿Puede hacer todo el trámite?",
             "Notarizo su documento, tramito el certificado de Colorado, reviso los requisitos actuales de su país de destino y mando su paquete con número de seguimiento. Recibe el precio completo por escrito antes de empezar."),
        ],
        "src_h2": "Fuentes y aviso",
        "src_p": (f"Revisado el {CHECKED['es']} con la Secretaría de Estado de Colorado, el Departamento de Estado de EE. UU. y las páginas oficiales de cada país enlazadas arriba. "
                  "Las embajadas cambian sus reglas, tarifas y tiempos sin aviso, y la oficina que recibe su documento fija los requisitos finales. "
                  "Esta página es información general, no asesoría legal."),
        "src_co": "Secretaría de Estado de Colorado: apostillas y autenticaciones (en inglés)",
        "src_dos": "Departamento de Estado de EE. UU.: autenticar su documento (en inglés)",
        "rights": "Todos los derechos reservados.",
        "skip": "Ir al contenido principal", "navlabel": "Navegación principal",
    },
}


def build(lang):
    t = T[lang]
    other = "es" if lang == "en" else "en"
    cite_head, cite_note, cite_html = ap.citations(lang, extra=[
        (f'{c[lang]["name"]}: {"official legalization page" if lang == "en" else "página oficial de legalización"}.', c["link"])
        for c in sorted(COUNTRIES, key=lambda c: ap.fold(c[lang]["name"]))])
    url = BASE + t["path"]
    countries = sorted(COUNTRIES, key=lambda c: ap.fold(c[lang]["name"]))

    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": t["title"], "description": t["desc"],
             "inLanguage": lang, "dateModified": CHECKED["iso"], "isPartOf": {"@id": BASE + "/#website"},
             "about": {"@id": BASE + "/#organization"}, "breadcrumb": {"@id": url + "#breadcrumb"}},
            {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": t["crumb_home"], "item": BASE + t["home"]},
                {"@type": "ListItem", "position": 2, "name": t["crumb_ap"], "item": BASE + t["apostille"]},
                {"@type": "ListItem", "position": 3, "name": t["crumb_page"], "item": url}]},
            {"@type": "HowTo", "@id": url + "#howto", "name": t["h1"], "inLanguage": lang,
             "step": [{"@type": "HowToStep", "position": i + 1, "name": s[0], "text": s[1]} for i, s in enumerate(t["steps"])]},
            {"@type": "FAQPage", "@id": url + "#faq", "inLanguage": lang, "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]},
        ],
    }

    steps_html = "\n".join(
        f'''                    <li class="lg-step"><span class="lg-num" aria-hidden="true">{i + 1}</span><div><h3>{esc(s[0])}</h3><p>{esc(s[1])}</p></div></li>'''
        for i, s in enumerate(t["steps"]))
    exc_html = "\n".join(f"                    <li>{x}</li>" for x in t["exceptions"])
    cards = "\n".join(
        f'''                    <article class="lg-card" id="{c["id"]}">
                        <h3><a href="{ap.page_href(c["en"]["name"], lang)}">{esc(c[lang]["name"])}</a></h3>
                        <p><strong>{t["where"]}:</strong> {esc(c[lang]["where"])}</p>
                        <p><strong>{t["notes"]}:</strong> {esc(c[lang]["notes"])}</p>
                        <p><a href="{c["link"]}" target="_blank" rel="noopener noreferrer">{t["official"]} <i class="fas fa-arrow-up-right-from-square" aria-hidden="true"></i></a></p>
                    </article>''' for c in countries)
    help_html = "\n".join(f'                    <li><i class="fas fa-check" aria-hidden="true"></i> {esc(x)}</li>' for x in t["help_items"])
    faq_html = "\n".join(
        f'''                <details class="faq-item">
                    <summary class="faq-question">{esc(q)}</summary>
                    <div class="faq-answer"><p>{esc(a)}</p></div>
                </details>''' for q, a in t["faq"])
    o = T[other]

    return f'''<!DOCTYPE html>
<!-- GENERATED by scripts/build_legalization_pages.py. Do not edit by hand. -->
<html lang="{lang}">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{esc(t["title"])}</title>
    <meta name="description" content="{esc(t["desc"])}">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
    <meta name="theme-color" content="#FFFDF9">
    <meta name="author" content="David Quintana — Servicios Quintana LLC">
    <link rel="canonical" href="{url}">
    <link rel="alternate" hreflang="en" href="{BASE + EN_PATH}">
    <link rel="alternate" hreflang="es" href="{BASE + ES_PATH}">
    <link rel="alternate" hreflang="x-default" href="{BASE + EN_PATH}">
    <meta name="geo.region" content="US-CO">
    <meta name="geo.placename" content="Denver, Colorado">
    <meta property="og:type" content="article">
    <meta property="og:locale" content="{t["og_locale"]}">
    <meta property="og:locale:alternate" content="{o["og_locale"]}">
    <meta property="og:site_name" content="Servicios Quintana LLC">
    <meta property="og:title" content="{esc(t["title"])}">
    <meta property="og:description" content="{esc(t["desc"])}">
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
        .ap-nav-links a.ap-call:hover {{ background: var(--accent-hover); color: var(--accent-ink); }}
        .lg-hero {{ padding: 3.5rem 0 2rem; }}
        .lg-hero h1 {{ font-size: clamp(1.9rem, 4.2vw, 2.8rem); line-height: 1.15; margin: 0.5rem 0 1rem; color: var(--heading); max-width: 900px; }}
        .lg-lead {{ font-size: 1.15rem; line-height: 1.65; color: var(--text-2); max-width: 780px; }}
        .lg-crumbs {{ font-size: 0.85rem; color: var(--muted); margin-bottom: 0.75rem; }}
        .lg-crumbs a {{ color: var(--muted); }}
        .lg-check {{ display: inline-block; margin-top: 0.5rem; padding: 0.8rem 1.1rem; border-left: 4px solid var(--accent); background: var(--surface); border-radius: var(--radius); color: var(--text-2); }}
        .lg-block {{ padding: 2.25rem 0; border-top: 1px solid var(--border); }}
        .lg-block h2 {{ font-size: clamp(1.5rem, 3vw, 1.9rem); color: var(--heading); margin: 0 0 0.75rem; }}
        .lg-block > .container > p {{ line-height: 1.65; color: var(--text-2); max-width: 800px; }}
        .lg-steps {{ list-style: none; padding: 0; margin: 1.25rem 0; display: grid; gap: 0.9rem; max-width: 860px; }}
        .lg-step {{ display: flex; gap: 1rem; align-items: flex-start; background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 1.1rem 1.25rem; box-shadow: var(--shadow); }}
        .lg-num {{ flex: none; width: 2.1rem; height: 2.1rem; border-radius: 999px; background: var(--accent); color: var(--accent-ink); font-weight: 700; display: grid; place-items: center; }}
        .lg-step h3 {{ font-size: 1.1rem; margin: 0.15rem 0 0.35rem; color: var(--heading); }}
        .lg-step p {{ margin: 0; line-height: 1.6; color: var(--text-2); }}
        .lg-block h3.lg-sub {{ font-size: 1.15rem; color: var(--heading); margin: 1.5rem 0 0.5rem; }}
        .lg-list {{ line-height: 1.65; color: var(--text-2); max-width: 820px; padding-left: 1.2rem; }}
        .lg-list li {{ margin-bottom: 0.5rem; }}
        .lg-grid {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1rem; margin-top: 1.25rem; }}
        .lg-card {{ background: var(--surface); border: 1px solid var(--border); border-top: 4px solid var(--accent); border-radius: var(--radius); box-shadow: var(--shadow); padding: 1.3rem 1.4rem; scroll-margin-top: 90px; }}
        .lg-card h3 {{ font-size: 1.25rem; margin: 0 0 0.6rem; color: var(--heading); }}
        .lg-card p {{ margin: 0 0 0.6rem; line-height: 1.6; color: var(--text-2); font-size: 0.97rem; }}
        .lg-card p:last-child {{ margin-bottom: 0; }}
        .lg-help {{ list-style: none; padding: 0; margin: 1rem 0; display: grid; gap: 0.5rem; max-width: 800px; }}
        .lg-help li {{ color: var(--text); line-height: 1.55; }}
        .lg-help .fas {{ color: var(--accent-text); margin-right: 0.4rem; }}
        .lg-cta {{ display: flex; flex-wrap: wrap; gap: 0.75rem; margin-top: 1rem; }}
        .lg-faq {{ display: grid; gap: 0.75rem; max-width: 860px; }}
        .lg-src {{ font-size: 0.925rem; }}
        .lg-asof {{ font-size: 0.9rem; color: var(--muted); }}
        .ap-cite {{ line-height: 1.6; color: var(--text-2); padding-left: 1.4rem; max-width: 900px; }}
        .ap-cite li {{ margin-bottom: 0.5rem; }}
        .lg-card h3 a {{ color: inherit; text-decoration: underline; text-decoration-color: var(--border-strong); text-underline-offset: 4px; }}
        .lg-card h3 a:hover {{ color: var(--accent-text); }}
        .ap-foot {{ padding: 2rem 0 3rem; font-size: 0.85rem; line-height: 1.6; color: var(--band-text); }}
        .ap-foot a, .ap-foot strong {{ color: inherit; }}
        .ap-foot a {{ text-decoration: underline; }}
        .ap-foot p {{ margin: 0 0 0.75rem; }}
        @media (max-width: 760px) {{
            .lg-grid {{ grid-template-columns: minmax(0, 1fr); }}
            .ap-nav-links .ap-hide-sm {{ display: none; }}
            .lg-cta .btn {{ width: 100%; justify-content: center; }}
        }}
    </style>
</head>
<body>
    <a href="#main-content" class="skip-link">{t["skip"]}</a>
    <nav class="navbar" aria-label="{t["navlabel"]}">
        <div class="container nav-container">
            <a href="{t["home"]}" class="logo">
                <img src="/sq-mark.png" alt="" class="logo-mark" width="62" height="32">
                Servicios Quintana <span class="llc">LLC</span>
            </a>
            <ul class="ap-nav-links" role="list">
                <li class="ap-hide-sm"><a href="{t["home"]}">{t["nav_home"]}</a></li>
                <li class="ap-hide-sm"><a href="{t["apostille"]}">{t["nav_ap"]}</a></li>
                <li><a href="{o["path"]}" hreflang="{other}" lang="{other}" aria-label="{esc(t["other_aria"])}">{t["other_label"]}</a></li>
                <li><a href="tel:+13035004122" class="ap-call"><i class="fas fa-phone" aria-hidden="true"></i> 303&#8209;500&#8209;4122</a></li>
            </ul>
            <button type="button" id="theme-toggle" class="theme-toggle" aria-label="Light / dark" title="Light / dark">
                <svg class="theme-icon-sun" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>
                <svg class="theme-icon-moon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>
            </button>
        </div>
    </nav>

    <main id="main-content">
        <header class="lg-hero">
            <div class="container">
                <p class="lg-crumbs"><a href="{t["home"]}">{t["crumb_home"]}</a> › <a href="{t["apostille"]}">{t["crumb_ap"]}</a> › {t["crumb_page"]}</p>
                <p class="eyebrow">{esc(t["eyebrow"])}</p>
                <h1>{esc(t["h1"])}</h1>
                <p class="lg-lead">{esc(t["lead"])}</p>
                <p class="lg-asof"><i class="fas fa-scale-balanced" aria-hidden="true"></i> {"Current as of" if lang == "en" else "Vigente al"} {CHECKED[lang]}. <a href="#lg-src">{"See sources" if lang == "en" else "Ver fuentes"}</a></p>
                <p class="lg-check">{t["check"]} <a href="{t["apostille"]}">{t["check_link"]}</a></p>
            </div>
        </header>

        <section class="lg-block" aria-labelledby="lg-steps">
            <div class="container">
                <h2 id="lg-steps">{t["steps_h2"]}</h2>
                <ol class="lg-steps">
{steps_html}
                </ol>
                <h3 class="lg-sub">{t["exceptions_h3"]}</h3>
                <ul class="lg-list">
{exc_html}
                </ul>
            </div>
        </section>

        <section class="lg-block" aria-labelledby="lg-countries">
            <div class="container">
                <h2 id="lg-countries">{t["countries_h2"]}</h2>
                <p>{t["countries_p"]}</p>
                <div class="lg-grid">
{cards}
                </div>
            </div>
        </section>

        <section class="lg-block" aria-labelledby="lg-tr">
            <div class="container">
                <h2 id="lg-tr">{t["tr_h2"]}</h2>
                <p>{t["tr_p"]}</p>
            </div>
        </section>

        <section class="lg-block" aria-labelledby="lg-time">
            <div class="container">
                <h2 id="lg-time">{t["time_h2"]}</h2>
                <p>{t["time_p"]}</p>
            </div>
        </section>

        <section class="lg-block" aria-labelledby="lg-help">
            <div class="container">
                <h2 id="lg-help">{t["help_h2"]}</h2>
                <ul class="lg-help">
{help_html}
                </ul>
                <p>{t["help_p"]}</p>
                <div class="lg-cta">
                    <a href="tel:+13035004122" class="btn btn-primary"><i class="fas fa-phone" aria-hidden="true"></i> {t["cta_call"]}</a>
                    <a href="{t["apostille"]}" class="btn btn-secondary">{t["check_link"]}</a>
                </div>
            </div>
        </section>

        <section class="lg-block" aria-labelledby="lg-faq">
            <div class="container">
                <h2 id="lg-faq">{t["faq_h2"]}</h2>
                <div class="lg-faq">
{faq_html}
                </div>
            </div>
        </section>

        <section class="lg-block lg-src" aria-labelledby="lg-src">
            <div class="container">
                <h2 id="lg-src">{cite_head}</h2>
                <p class="lg-asof">{esc(cite_note)}</p>
                {cite_html}
                <p>{t["src_p"]}</p>
            </div>
        </section>
    </main>

    <footer class="ap-foot">
        <div class="container">
            <p><strong>Servicios Quintana LLC</strong> · 5128 E Colfax Ave, Denver, CO 80220 · <a href="tel:+13035004122">303&#8209;500&#8209;4122</a> · <a href="mailto:admin@serviciosquintana.com">admin@serviciosquintana.com</a></p>
            <p>{ap.STATUTORY["en"]}</p>
            <p>{ap.STATUTORY["es"]}</p>
            <p>© {CHECKED["iso"][:4]} Servicios Quintana LLC. {t["rights"]}</p>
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


def main():
    for lang in ("en", "es"):
        out = ROOT / T[lang]["path"].strip("/") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(build(lang), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
