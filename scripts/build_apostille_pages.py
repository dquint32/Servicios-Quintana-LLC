#!/usr/bin/env python3
"""
Builds the bilingual apostille knowledge pages for serviciosquintana.com:

  apostille-countries/index.html   (English)
  es/paises-apostilla/index.html   (Spanish)

Both come from the COUNTRIES list below, so to update the pages:
  1. Check the official HCCH status table:
     https://www.hcch.net/en/instruments/conventions/status-table/?cid=41
  2. Add, remove or change countries below and update CHECKED.
  3. Run:  python scripts/build_apostille_pages.py
Never edit the two generated pages by hand.
"""
import html
import json
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://serviciosquintana.com"
EN_PATH = "/apostille-countries/"
ES_PATH = "/es/paises-apostilla/"
HCCH_URL = "https://www.hcch.net/en/instruments/conventions/status-table/?cid=41"

CHECKED = {"iso": "2026-12-25", "en": "December 25, 2026", "es": "25 de diciembre de 2026"}

# (English name, Spanish name, Spanish-speaking?, note key or None)
# The United States is a party too, but it is left out: these pages are for
# documents leaving the US.
COUNTRIES = [
    ("Albania", "Albania", False, None),
    ("Algeria", "Argelia", False, "new_2026_07"),
    ("Andorra", "Andorra", False, None),
    ("Antigua and Barbuda", "Antigua y Barbuda", False, None),
    ("Argentina", "Argentina", True, None),
    ("Armenia", "Armenia", False, None),
    ("Australia", "Australia", False, None),
    ("Austria", "Austria", False, None),
    ("Azerbaijan", "Azerbaiyán", False, None),
    ("Bahamas", "Bahamas", False, None),
    ("Bahrain", "Baréin", False, None),
    ("Bangladesh", "Bangladés", False, None),
    ("Barbados", "Barbados", False, None),
    ("Belarus", "Bielorrusia", False, None),
    ("Belgium", "Bélgica", False, None),
    ("Belize", "Belice", False, None),
    ("Bolivia", "Bolivia", True, None),
    ("Bosnia and Herzegovina", "Bosnia y Herzegovina", False, None),
    ("Botswana", "Botsuana", False, None),
    ("Brazil", "Brasil", False, None),
    ("Brunei", "Brunéi", False, None),
    ("Bulgaria", "Bulgaria", False, None),
    ("Burundi", "Burundi", False, None),
    ("Cabo Verde", "Cabo Verde", False, None),
    ("Canada", "Canadá", False, None),
    ("Chile", "Chile", True, None),
    ("China (including Hong Kong and Macao)", "China (incluye Hong Kong y Macao)", False, None),
    ("Colombia", "Colombia", True, None),
    ("Cook Islands", "Islas Cook", False, None),
    ("Costa Rica", "Costa Rica", True, None),
    ("Croatia", "Croacia", False, None),
    ("Cyprus", "Chipre", False, None),
    ("Czechia", "Chequia", False, None),
    ("Denmark", "Dinamarca", False, None),
    ("Dominica", "Dominica", False, None),
    ("Dominican Republic", "República Dominicana", True, None),
    ("Ecuador", "Ecuador", True, None),
    ("El Salvador", "El Salvador", True, None),
    ("Estonia", "Estonia", False, None),
    ("Eswatini", "Esuatini", False, None),
    ("Fiji", "Fiyi", False, None),
    ("Finland", "Finlandia", False, None),
    ("France", "Francia", False, None),
    ("Georgia", "Georgia", False, None),
    ("Germany", "Alemania", False, None),
    ("Greece", "Grecia", False, None),
    ("Grenada", "Granada", False, None),
    ("Guatemala", "Guatemala", True, None),
    ("Guyana", "Guyana", False, None),
    ("Honduras", "Honduras", True, None),
    ("Hungary", "Hungría", False, None),
    ("Iceland", "Islandia", False, None),
    ("India", "India", False, None),
    ("Indonesia", "Indonesia", False, None),
    ("Ireland", "Irlanda", False, None),
    ("Israel", "Israel", False, None),
    ("Italy", "Italia", False, None),
    ("Jamaica", "Jamaica", False, None),
    ("Japan", "Japón", False, None),
    ("Kazakhstan", "Kazajistán", False, None),
    ("Kosovo", "Kosovo", False, None),
    ("Kyrgyzstan", "Kirguistán", False, None),
    ("Latvia", "Letonia", False, None),
    ("Lesotho", "Lesoto", False, None),
    ("Liberia", "Liberia", False, None),
    ("Liechtenstein", "Liechtenstein", False, None),
    ("Lithuania", "Lituania", False, None),
    ("Luxembourg", "Luxemburgo", False, None),
    ("Malawi", "Malaui", False, None),
    ("Malta", "Malta", False, None),
    ("Marshall Islands", "Islas Marshall", False, None),
    ("Mauritius", "Mauricio", False, None),
    ("Mexico", "México", True, None),
    ("Monaco", "Mónaco", False, None),
    ("Mongolia", "Mongolia", False, None),
    ("Montenegro", "Montenegro", False, None),
    ("Morocco", "Marruecos", False, None),
    ("Namibia", "Namibia", False, None),
    ("Netherlands (including Aruba, Curaçao and Sint Maarten)", "Países Bajos (incluye Aruba, Curazao y San Martín)", False, None),
    ("New Zealand", "Nueva Zelanda", False, None),
    ("Nicaragua", "Nicaragua", True, None),
    ("Niue", "Niue", False, None),
    ("North Macedonia", "Macedonia del Norte", False, None),
    ("Norway", "Noruega", False, None),
    ("Oman", "Omán", False, None),
    ("Pakistan", "Pakistán", False, None),
    ("Palau", "Palaos", False, None),
    ("Panama", "Panamá", True, None),
    ("Paraguay", "Paraguay", True, None),
    ("Peru", "Perú", True, None),
    ("Philippines", "Filipinas", False, None),
    ("Poland", "Polonia", False, None),
    ("Portugal", "Portugal", False, None),
    ("South Korea", "Corea del Sur", False, None),
    ("Moldova", "Moldavia", False, None),
    ("Romania", "Rumania", False, None),
    ("Russia", "Rusia", False, None),
    ("Rwanda", "Ruanda", False, None),
    ("Saint Kitts and Nevis", "San Cristóbal y Nieves", False, None),
    ("Saint Lucia", "Santa Lucía", False, None),
    ("Saint Vincent and the Grenadines", "San Vicente y las Granadinas", False, None),
    ("Samoa", "Samoa", False, None),
    ("San Marino", "San Marino", False, None),
    ("Sao Tome and Principe", "Santo Tomé y Príncipe", False, None),
    ("Saudi Arabia", "Arabia Saudita", False, None),
    ("Senegal", "Senegal", False, None),
    ("Serbia", "Serbia", False, None),
    ("Seychelles", "Seychelles", False, None),
    ("Singapore", "Singapur", False, None),
    ("Slovakia", "Eslovaquia", False, None),
    ("Slovenia", "Eslovenia", False, None),
    ("South Africa", "Sudáfrica", False, None),
    ("Spain", "España", True, None),
    ("Suriname", "Surinam", False, None),
    ("Sweden", "Suecia", False, None),
    ("Switzerland", "Suiza", False, None),
    ("Tajikistan", "Tayikistán", False, None),
    ("Thailand", "Tailandia", False, "from_2027_02"),
    ("Tonga", "Tonga", False, None),
    ("Trinidad and Tobago", "Trinidad y Tobago", False, None),
    ("Tunisia", "Túnez", False, None),
    ("Türkiye (Turkey)", "Turquía", False, None),
    ("Ukraine", "Ucrania", False, None),
    ("United Kingdom", "Reino Unido", False, None),
    ("Uruguay", "Uruguay", True, None),
    ("Uzbekistan", "Uzbekistán", False, None),
    ("Vanuatu", "Vanuatu", False, None),
    ("Venezuela", "Venezuela", True, None),
    ("Vietnam", "Vietnam", False, "new_2026_09"),
]

TERRITORIES = {
    "en": ["Hong Kong", "Macao", "Aruba", "Curaçao", "Sint Maarten", "Bermuda", "Cayman Islands",
           "British Virgin Islands", "Turks and Caicos Islands", "Anguilla", "Montserrat", "Gibraltar",
           "Isle of Man", "Jersey", "Guernsey", "Faroe Islands"],
    "es": ["Hong Kong", "Macao", "Aruba", "Curazao", "San Martín (parte neerlandesa)", "Bermudas",
           "Islas Caimán", "Islas Vírgenes Británicas", "Islas Turcas y Caicos", "Anguila", "Montserrat",
           "Gibraltar", "Isla de Man", "Jersey", "Guernsey", "Islas Feroe"],
}

NOT_MEMBERS = {
    "en": ["Cuba", "Equatorial Guinea", "Haiti", "Egypt", "Nigeria", "United Arab Emirates", "Qatar", "Kenya"],
    "es": ["Cuba", "Guinea Ecuatorial", "Haití", "Egipto", "Nigeria", "Emiratos Árabes Unidos", "Catar", "Kenia"],
}

NOTES = {
    "new_2026_07": {"en": "New: since July 9, 2026", "es": "Nuevo: desde el 9 de julio de 2026"},
    "new_2026_09": {"en": "New: since September 11, 2026", "es": "Nuevo: desde el 11 de septiembre de 2026"},
    "from_2027_02": {"en": "Starts February 28, 2027. Until then, legalization is still needed.",
                     "es": "Empieza el 28 de febrero de 2027. Hasta entonces se sigue necesitando legalización."},
}

N = len(COUNTRIES)


def slugify(name):
    s = fold(name).replace("&", "and")
    out, prev = [], "-"
    for ch in s:
        if ch.isalnum():
            out.append(ch); prev = ch
        elif prev != "-":
            out.append("-"); prev = "-"
    return "".join(out).strip("-")


# Countries that get their own "Does X accept apostilles?" page.
# Members: date the Convention entered into force for that country (HCCH status table).
MEMBER_PAGES = {
    "Argentina": "1988-02-18", "Bolivia": "2018-05-07", "Chile": "2016-08-30", "Colombia": "2001-01-30",
    "Costa Rica": "2011-12-14", "Dominican Republic": "2009-08-30", "Ecuador": "2005-04-02",
    "El Salvador": "1996-05-31", "Guatemala": "2017-09-18", "Honduras": "2004-09-30", "Mexico": "1995-08-14",
    "Nicaragua": "2013-05-14", "Panama": "1991-08-04", "Paraguay": "2014-08-30", "Peru": "2010-09-30",
    "Spain": "1978-09-25", "Uruguay": "2012-10-14", "Venezuela": "1999-03-16",
}
US_EIF = "1981-10-15"
# Non-members that get a page (English name -> Spanish name); details live in build_legalization_pages.py
NONMEMBER_PAGES = {
    "Cuba": "Cuba", "Equatorial Guinea": "Guinea Ecuatorial", "Haiti": "Haití", "Egypt": "Egipto",
    "Nigeria": "Nigeria", "United Arab Emirates": "Emiratos Árabes Unidos", "Qatar": "Catar", "Kenya": "Kenia",
}
_ES_BY_EN = {c[0]: c[1] for c in COUNTRIES}
_ES_BY_EN.update(NONMEMBER_PAGES)


def page_href(en_name, lang):
    """URL of a country's own page, or None if it has none."""
    if en_name not in MEMBER_PAGES and en_name not in NONMEMBER_PAGES:
        return None
    if lang == "en":
        return EN_PATH + slugify(en_name) + "/"
    return ES_PATH + slugify(_ES_BY_EN[en_name]) + "/"


MONTHS_ES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre",
             "octubre", "noviembre", "diciembre"]
MONTHS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
             "October", "November", "December"]


def fmt_date(iso, lang):
    y, m, d = (int(x) for x in iso.split("-"))
    if lang == "en":
        return f"{MONTHS_EN[m - 1]} {d}, {y}"
    return f"{d} de {MONTHS_ES[m - 1]} de {y}"


ECFR_131 = "https://www.ecfr.gov/current/title-22/chapter-I/subchapter-N/part-131"
CO_SOS_URL = "https://www.sos.state.co.us/pubs/apostilles/general.html"
CRS_534_URL = "https://leg.colorado.gov/sites/default/files/images/olls/crs2024-title-24.pdf"
DOS_URL = "https://travel.state.gov/content/travel/en/replace-certify-docs/authenticate-your-document.html"


def citations(lang, extra=None, include_dos=True):
    """Numbered legal citations, with the date they were checked. extra = [(text, url)]"""
    d = fmt_date(CHECKED["iso"], lang)
    if lang == "en":
        items = [
            ("Convention of 5 October 1961 Abolishing the Requirement of Legalisation for Foreign Public Documents "
             "(Hague Apostille Convention), 33 U.S.T. 883, 527 U.N.T.S. 189; in force for the United States since "
             f"{fmt_date(US_EIF, 'en')}.", None),
            (f"Hague Conference on Private International Law (HCCH), Status Table of the Apostille Convention, checked {d}.", HCCH_URL),
            ("Colo. Rev. Stat. § 24-21-534 (the Colorado Secretary of State may issue certificates or apostilles for notarial acts).", CRS_534_URL),
            ("Colorado Secretary of State, Apostilles and Authentications: one combined certificate of authentication since April 2, 2018.", CO_SOS_URL),
        ]
        if include_dos:
            items += [("22 C.F.R. Part 131 (U.S. Department of State certificates of authentication).", ECFR_131),
                      ("U.S. Department of State, Office of Authentications.", DOS_URL)]
        head, note = "Sources", f"Information current as of {d}. Laws, fees and country rules can change; I confirm your destination's requirements before processing."
    else:
        items = [
            ("Convenio del 5 de octubre de 1961 que suprime el requisito de legalización de los documentos públicos extranjeros "
             "(Convenio de la Apostilla de La Haya), 33 U.S.T. 883, 527 U.N.T.S. 189; vigente para Estados Unidos desde el "
             f"{fmt_date(US_EIF, 'es')}.", None),
            (f"Conferencia de La Haya de Derecho Internacional Privado (HCCH), Tabla de estado del Convenio de la Apostilla, revisada el {d}.", HCCH_URL),
            ("Colo. Rev. Stat. § 24-21-534 (la Secretaría de Estado de Colorado puede emitir certificados o apostillas para actos notariales).", CRS_534_URL),
            ("Secretaría de Estado de Colorado, Apostillas y autenticaciones: un solo certificado de autenticación desde el 2 de abril de 2018.", CO_SOS_URL),
        ]
        if include_dos:
            items += [("22 C.F.R. Parte 131 (certificados de autenticación del Departamento de Estado de EE. UU.).", ECFR_131),
                      ("Departamento de Estado de EE. UU., Oficina de Autenticaciones.", DOS_URL)]
        head, note = "Fuentes", f"Información vigente al {d}. Las leyes, tarifas y reglas de cada país pueden cambiar; confirmo los requisitos de su país de destino antes de empezar el trámite."
    items += list(extra or [])
    lis = "\n".join(
        f'                    <li>{esc(txt)}' + (f' <a href="{u}" target="_blank" rel="noopener noreferrer">{u.split("//")[1].split("/")[0]}</a>' if u else "") + "</li>"
        for txt, u in items)
    return head, note, f'<ol class="ap-cite">\n{lis}\n                </ol>'

T = {
    "en": {
        "lang": "en",
        "path": EN_PATH,
        "home": "/",
        "other_label": "Español",
        "other_aria": "Ver esta página en español",
        "title": f"Which Countries Accept Apostilles? Full {CHECKED['iso'][:4]} List | Denver, Colorado",
        "desc": (f"Check if your country accepts apostilles: all {N} countries in the Hague Apostille Convention, "
                 "with Spanish-speaking countries first. Bilingual Colorado apostille help in Denver, in English or Spanish (se habla español), from "
                 "David Quintana, Notary Public."),
        "og_locale": "en_US",
        "nav_home": "Home",
        "nav_call": "Call or text",
        "eyebrow": f"Apostille guide · Checked {CHECKED['en']} · English & Español",
        "h1": "Which countries accept apostilles?",
        "lead": (f"{N} countries accept an apostille from the United States, under the Hague Apostille Convention. "
                 "Find yours below. If it's on the list, an apostille is all your document needs to be accepted there. "
                 "I'm David Quintana, a bilingual Colorado Notary Public in Denver, and I handle apostilles for every country on this list."),
        "qa_h": "The quick answer",
        "qa_yes_h": "Your country is on the list",
        "qa_yes_p": "You need an apostille. For Colorado documents, it comes from the Colorado Secretary of State, and no embassy visit is needed.",
        "qa_no_h": "Your country is not on the list",
        "qa_no_p": "You usually need a certificate of authentication plus legalization by that country's embassy or consulate. <a href=\"/legalization/\">See the legalization steps</a>.",
        "qa_me_h": "Either way, start with one call",
        "qa_me_p": "Tell me the document and the country. I'll tell you exactly what it needs and give you the full price in writing first.",
        "cta_call": "Call or text 303-500-4122",
        "cta_prices": "See prices &amp; shipping",
        "es_h2": "Spanish-speaking countries",
        "es_p": "These countries all accept apostilles, so no consulate visit is needed:",
        "es_no": "<strong>Not on the list:</strong> Cuba and Equatorial Guinea. Documents for these countries need consular legalization instead. <a href=\"/legalization/\">How legalization works</a>.",
        "list_h2": f"All {N} countries that accept apostilles",
        "search_label": "Search for your country",
        "search_ph": "Type a country, for example Mexico",
        "search_none": "Not found. Check the spelling, or your country may not accept apostilles. Call or text me and I'll confirm what it requires.",
        "search_count": "{n} of {total} countries",
        "ans_yes": "Yes. {name} accepts apostilles.",
        "ans_more": "See what you need for {name}",
        "asof": f"Current as of {CHECKED['en']}, per the official HCCH status table.",
        "asof_link": "See sources",
        "terr_h2": "Territories that also accept apostilles",
        "terr_p": "These places accept apostilles through the country they belong to:",
        "not_h2": "Common countries that don't accept apostilles",
        "not_p": "These countries are not part of the Convention, so documents going there need authentication and embassy or consulate legalization instead of an apostille:",
        "not_more": "<a href=\"/legalization/\"><strong>See the step-by-step legalization guide, with notes for each of these countries</strong></a>. The list of countries that don't accept apostilles is longer than this. If yours isn't in the search above, ask me.",
        "who_h2": "Who issues the apostille for your document?",
        "who_items": [
            "<strong>Signed in front of a Colorado notary, or issued by Colorado</strong> (powers of attorney, affidavits, Colorado birth, marriage, or death certificates, Colorado court records): the <strong>Colorado Secretary of State</strong>. This is what I handle.",
            "<strong>Issued by a federal agency</strong> (for example, an FBI background check): the <strong>U.S. Department of State</strong>.",
            "<strong>Issued by another state</strong>: that state's Secretary of State. Ask me about the steps.",
        ],
        "tr_h2": "Translations",
        "tr_p": ("Many countries ask for a translation along with the apostille. I prepare certified <strong>Spanish ↔ English</strong> translations only, here in the United States. Some countries don't accept a translation made in the U.S.: they require it to be done or certified by an official translator from that country, such as a <em>perito traductor</em> in Mexico or a <em>traductor jurado</em> (sworn translator) in Spain, or to be translated there. Before you order a translation, confirm with the office that will receive your document which kind it accepts."),
        "faq_h2": "Frequently asked questions",
        "faq": [
            ("What is an apostille?",
             "An apostille is a certificate that confirms the signature, seal, and authority on a public document, so another country in the Hague Apostille Convention accepts it without embassy legalization."),
            ("Does Mexico accept apostilles from the United States?",
             "Yes. Mexico is part of the Hague Apostille Convention, along with Guatemala, El Salvador, Honduras, Nicaragua, Costa Rica, Panama, Colombia, Venezuela, Ecuador, Peru, Bolivia, Chile, Argentina, Paraguay, Uruguay, the Dominican Republic, and Spain."),
            ("Does Cuba accept apostilles?",
             "No. Cuba is not part of the Hague Apostille Convention, so documents for Cuba need consular legalization instead of an apostille."),
            ("Can I get a Colorado apostille for a power of attorney going abroad?",
             "Yes. A power of attorney signed in front of a Colorado notary is apostilled by the Colorado Secretary of State. I can notarize it, handle the apostille, and ship it to the destination country with tracking."),
            ("How much does an apostille cost in Denver?",
             "My apostille service starts at $85, plus the Colorado Secretary of State fee. You get the full price in writing before we meet. International shipping is available."),
        ],
        "src_h2": "Source and disclaimer",
        "src_p": (f"Country list checked against the official status table of the Hague Conference on Private International Law (HCCH) on {CHECKED['en']}. "
                  "Countries join over time, and in rare cases one country objects to another's membership, so I confirm your destination before processing. "
                  "Requirements are set by the office receiving your document. This page is general information, not legal advice."),
        "src_link": "View the official HCCH status table",
        "back": "Back to all services",
        "rights": "All Rights Reserved.",
        "crumb_home": "Home",
        "crumb_page": "Countries that accept apostilles",
        "tag_es": "Spanish-speaking",
    },
    "es": {
        "lang": "es",
        "path": ES_PATH,
        "home": "/es/",
        "other_label": "English",
        "other_aria": "View this page in English",
        "title": f"¿Qué países aceptan la apostilla? Lista completa {CHECKED['iso'][:4]} | Denver, Colorado",
        "desc": (f"Vea si su país acepta la apostilla: los {N} países del Convenio de la Apostilla de La Haya, "
                 "con los países de habla hispana primero. Apostillas de Colorado en Denver, en español o inglés, con David Quintana, Notary Public bilingüe."),
        "og_locale": "es_US",
        "nav_home": "Inicio",
        "nav_call": "Llame o escriba",
        "eyebrow": f"Guía de apostillas · Revisada el {CHECKED['es']} · Español & English",
        "h1": "¿Qué países aceptan la apostilla?",
        "lead": (f"{N} países aceptan una apostilla de Estados Unidos, gracias al Convenio de la Apostilla de La Haya. "
                 "Busque el suyo abajo. Si está en la lista, la apostilla es todo lo que su documento necesita para ser aceptado allá. "
                 "Soy David Quintana, Notary Public bilingüe comisionado en Colorado, en Denver, y tramito apostillas para todos los países de esta lista."),
        "qa_h": "La respuesta rápida",
        "qa_yes_h": "Su país está en la lista",
        "qa_yes_p": "Necesita una apostilla. Para documentos de Colorado, la emite la Secretaría de Estado de Colorado, sin pasar por el consulado.",
        "qa_no_h": "Su país no está en la lista",
        "qa_no_p": "Por lo general necesita un certificado de autenticación y la legalización del consulado o la embajada de ese país. <a href=\"/es/legalizacion/\">Vea los pasos de la legalización</a>.",
        "qa_me_h": "En cualquier caso, empiece con una llamada",
        "qa_me_p": "Dígame qué documento es y a qué país va. Le digo exactamente lo que necesita y le doy el precio completo por escrito antes de empezar.",
        "cta_call": "Llame o escriba al 303-500-4122",
        "cta_prices": "Ver precios y paquetería",
        "es_h2": "Países de habla hispana",
        "es_p": "Todos estos países aceptan la apostilla, así que no necesita ir al consulado:",
        "es_no": "<strong>No están en la lista:</strong> Cuba y Guinea Ecuatorial. Los documentos para estos países necesitan legalización consular en lugar de apostilla. <a href=\"/es/legalizacion/\">Cómo funciona la legalización</a>.",
        "list_h2": f"Los {N} países que aceptan la apostilla",
        "search_label": "Busque su país",
        "search_ph": "Escriba un país, por ejemplo México",
        "search_none": "No se encontró. Revise cómo lo escribió, o puede que su país no acepte la apostilla. Llámeme o escríbame y le confirmo qué necesita.",
        "search_count": "{n} de {total} países",
        "ans_yes": "Sí. {name} acepta la apostilla.",
        "ans_more": "Vea lo que necesita para {name}",
        "asof": f"Vigente al {CHECKED['es']}, según la tabla oficial de la HCCH.",
        "asof_link": "Ver fuentes",
        "terr_h2": "Territorios que también aceptan la apostilla",
        "terr_p": "Estos lugares aceptan la apostilla a través del país al que pertenecen:",
        "not_h2": "Países comunes que no aceptan la apostilla",
        "not_p": "Estos países no forman parte del Convenio, así que los documentos que van allá necesitan autenticación y legalización en su embajada o consulado, en lugar de apostilla:",
        "not_more": "<a href=\"/es/legalizacion/\"><strong>Vea la guía paso a paso de la legalización, con notas para cada uno de estos países</strong></a>. Hay más países que no aceptan la apostilla. Si el suyo no aparece en el buscador de arriba, pregúnteme.",
        "who_h2": "¿Quién emite la apostilla de su documento?",
        "who_items": [
            "<strong>Firmado ante un Notary Public de Colorado, o emitido por Colorado</strong> (poderes, declaraciones juradas, actas de nacimiento, matrimonio o defunción de Colorado, documentos de cortes de Colorado): la <strong>Secretaría de Estado de Colorado</strong>. Esto es lo que yo tramito.",
            "<strong>Emitido por una agencia federal</strong> (por ejemplo, una carta de antecedentes del FBI): el <strong>Departamento de Estado de EE. UU.</strong>",
            "<strong>Emitido por otro estado</strong>: la Secretaría de Estado de ese estado. Pregúnteme por los pasos.",
        ],
        "tr_h2": "Traducciones",
        "tr_p": ("Muchos países piden una traducción junto con la apostilla. Yo preparo traducciones certificadas <strong>solo de español ↔ inglés</strong>, aquí en Estados Unidos. Algunos países no aceptan una traducción hecha en EE. UU.: exigen que la haga o la certifique un traductor oficial de ese país, por ejemplo un <em>perito traductor</em> en México o un <em>traductor jurado</em> en España, o que se traduzca allá. Antes de pedir una traducción, confirme con la oficina que va a recibir su documento qué tipo de traducción acepta."),
        "faq_h2": "Preguntas frecuentes",
        "faq": [
            ("¿Qué es una apostilla?",
             "La apostilla es un certificado que confirma la firma, el sello y la autoridad de un documento público, para que otro país del Convenio de la Apostilla de La Haya lo acepte sin legalización consular."),
            ("¿México acepta apostillas de Estados Unidos?",
             "Sí. México forma parte del Convenio de la Apostilla de La Haya, igual que Guatemala, El Salvador, Honduras, Nicaragua, Costa Rica, Panamá, Colombia, Venezuela, Ecuador, Perú, Bolivia, Chile, Argentina, Paraguay, Uruguay, República Dominicana y España."),
            ("¿Cuba acepta la apostilla?",
             "No. Cuba no forma parte del Convenio de la Apostilla de La Haya, así que los documentos para Cuba necesitan legalización consular en lugar de apostilla."),
            ("¿Puedo apostillar en Colorado un poder notarial para usarlo en otro país?",
             "Sí. Un poder firmado ante un Notary Public de Colorado se apostilla en la Secretaría de Estado de Colorado. Yo puedo notarizarlo, tramitar la apostilla y mandarlo por paquetería al país de destino con número de seguimiento."),
            ("¿Cuánto cuesta una apostilla en Denver?",
             "Mi servicio de apostilla empieza en $85, más la tarifa de la Secretaría de Estado de Colorado. Recibe el precio completo por escrito antes de la cita. También ofrezco paquetería internacional."),
        ],
        "src_h2": "Fuente y aviso",
        "src_p": (f"Lista de países revisada con la tabla oficial de la Conferencia de La Haya de Derecho Internacional Privado (HCCH) el {CHECKED['es']}. "
                  "Con el tiempo se suman países, y en casos raros un país se opone a la adhesión de otro, así que confirmo su país de destino antes de empezar el trámite. "
                  "Los requisitos los fija la oficina que recibe su documento. Esta página es información general, no asesoría legal."),
        "src_link": "Ver la tabla oficial de la HCCH (en inglés)",
        "back": "Ver todos los servicios",
        "rights": "Todos los derechos reservados.",
        "crumb_home": "Inicio",
        "crumb_page": "Países que aceptan la apostilla",
        "tag_es": "Habla hispana",
    },
}

STATUTORY = {
    "en": ("<strong>Important Notice:</strong> I am not an attorney licensed to practice law in the state of Colorado and I may not give legal advice "
           "or accept fees for legal advice. I am not an immigration consultant, nor am I an expert on immigration matters. If you suspect fraud, "
           "you may contact the Colorado attorney general's office or the Colorado supreme court."),
    "es": ("<strong>Aviso Importante:</strong> No soy abogado licenciado para ejercer el derecho en el estado de Colorado y no puedo dar asesoría legal "
           "ni aceptar honorarios por asesoría legal. No soy consultor de inmigración ni experto en asuntos de inmigración. Si sospecha de fraude, "
           "puede comunicarse con la oficina del Fiscal General de Colorado o con la Corte Suprema de Colorado."),
}


def fold(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def esc(s):
    return html.escape(s, quote=True)


def strip_tags(s):
    import re
    return re.sub(r"<[^>]+>", "", s).replace("&amp;", "&")


def build(lang):
    t = T[lang]
    other = "es" if lang == "en" else "en"
    name_i = 0 if lang == "en" else 1
    sort_key = lambda c: fold(c[name_i])
    countries = sorted(COUNTRIES, key=sort_key)
    spanish = sorted([c for c in COUNTRIES if c[2]], key=sort_key)

    def li(c):
        note = NOTES[c[3]][lang] if c[3] else ""
        search = esc(fold(c[0] + " " + c[1]))
        cls = "ap-item" + (" ap-item--soon" if c[3] == "from_2027_02" else "")
        note_html = f' <span class="ap-note">{esc(note)}</span>' if note else ""
        href = page_href(c[0], lang)
        label = f'<a href="{href}">{esc(c[name_i])}</a>' if href else esc(c[name_i])
        data_h = f' data-h="{href}"' if href else ""
        return f'<li class="{cls}" data-s="{search}" data-n="{esc(c[name_i])}"{data_h}><i class="fas fa-check" aria-hidden="true"></i> <span>{label}</span>{note_html}</li>'

    cite_head, cite_note, cite_html = citations(lang)
    url = BASE + t["path"]
    faq_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "@id": url + "#webpage",
                "url": url,
                "name": t["title"],
                "description": t["desc"],
                "inLanguage": lang,
                "dateModified": CHECKED["iso"],
                "isPartOf": {"@id": BASE + "/#website"},
                "about": {"@id": BASE + "/#organization"},
                "breadcrumb": {"@id": url + "#breadcrumb"},
            },
            {
                "@type": "BreadcrumbList",
                "@id": url + "#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": t["crumb_home"], "item": BASE + t["home"]},
                    {"@type": "ListItem", "position": 2, "name": t["crumb_page"], "item": url},
                ],
            },
            {
                "@type": "FAQPage",
                "@id": url + "#faq",
                "inLanguage": lang,
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in t["faq"]
                ],
            },
            {
                "@type": "Service",
                "@id": url + "#service",
                "name": "Colorado Apostille Service" if lang == "en" else "Trámite de Apostilla en Colorado",
                "serviceType": "Apostille",
                "provider": {"@id": BASE + "/#organization"},
                "areaServed": {"@type": "State", "name": "Colorado"},
                "availableLanguage": ["English", "Spanish"],
                "offers": {"@type": "Offer", "price": "85", "priceCurrency": "USD",
                           "description": "Starting price, plus the Colorado Secretary of State fee" if lang == "en"
                           else "Precio inicial, más la tarifa de la Secretaría de Estado de Colorado"},
            },
        ],
    }

    faq_html = "\n".join(
        f'''                <details class="faq-item">
                    <summary class="faq-question">{esc(q)}</summary>
                    <div class="faq-answer"><p>{esc(a)}</p></div>
                </details>''' for q, a in t["faq"])

    who_html = "\n".join(f"                    <li>{x}</li>" for x in t["who_items"])
    chips = lambda items: "\n".join(f'                    <li>{esc(x)}</li>' for x in items)

    def link_chips(pairs):
        out = []
        for en_name, shown in pairs:
            h = page_href(en_name, lang)
            out.append(f'                    <li><a href="{h}">{esc(shown)}</a></li>' if h else f'                    <li>{esc(shown)}</li>')
        return "\n".join(out)

    other_t = T[other]
    page = f'''<!DOCTYPE html>
<!-- GENERATED by scripts/build_apostille_pages.py. Do not edit by hand. -->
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
    <meta property="og:locale:alternate" content="{T[other]["og_locale"]}">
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
{json.dumps(faq_ld, ensure_ascii=False, indent=2)}
    </script>
    <style>
        .ap-nav-links {{ display: flex; align-items: center; gap: 0.25rem; list-style: none; margin: 0 0 0 auto; padding: 0; }}
        .ap-nav-links a {{ color: var(--text); text-decoration: none; font-weight: 500; font-size: 0.9rem; padding: 0.5rem 0.6rem; border-radius: var(--radius-sm); display: inline-block; white-space: nowrap; }}
        .ap-nav-links a:hover {{ color: var(--accent-text); background: var(--bg-alt); }}
        .ap-nav-links a.ap-call {{ background: var(--accent); color: var(--accent-ink); font-weight: 600; }}
        .ap-nav-links a.ap-call:hover {{ background: var(--accent-hover); color: var(--accent-ink); }}
        .ap-vh {{ position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; border: 0; }}
        .ap-hero {{ padding: 3.5rem 0 2rem; }}
        .ap-hero h1 {{ font-size: clamp(2rem, 4.5vw, 3rem); line-height: 1.15; margin: 0.5rem 0 1rem; color: var(--heading); }}
        .ap-lead {{ font-size: 1.15rem; line-height: 1.65; color: var(--text-2); max-width: 760px; }}
        .ap-crumbs {{ font-size: 0.85rem; color: var(--muted); margin-bottom: 0.75rem; }}
        .ap-crumbs a {{ color: var(--muted); }}
        .ap-qa {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 1rem; margin: 2rem 0 1.5rem; }}
        .ap-qa > div {{ background: var(--surface); border: 1px solid var(--border); border-top: 4px solid var(--accent); border-radius: var(--radius); box-shadow: var(--shadow); padding: 1.4rem; }}
        .ap-qa h3 {{ font-size: 1.1rem; margin: 0 0 0.5rem; color: var(--heading); }}
        .ap-qa p {{ margin: 0; line-height: 1.6; color: var(--text-2); }}
        .ap-qa .fas {{ color: var(--accent); margin-right: 0.35rem; }}
        .ap-cta {{ display: flex; flex-wrap: wrap; gap: 0.75rem; }}
        .ap-block {{ padding: 2.25rem 0; border-top: 1px solid var(--border); }}
        .ap-block h2 {{ font-size: clamp(1.5rem, 3vw, 1.9rem); color: var(--heading); margin: 0 0 0.75rem; }}
        .ap-block > .container > p {{ line-height: 1.65; color: var(--text-2); max-width: 800px; }}
        .ap-chips {{ display: flex; flex-wrap: wrap; gap: 0.5rem; list-style: none; padding: 0; margin: 1rem 0; }}
        .ap-chips li {{ padding: 0.45rem 0.85rem; border: 1px solid var(--border); border-radius: 999px; background: var(--surface); font-weight: 600; font-size: 0.95rem; color: var(--heading); }}
        .ap-chips--yes li::before {{ content: "\\2713  "; color: var(--accent-text); }}
        .ap-chips--no li {{ font-weight: 500; color: var(--text-2); }}
        .ap-callout {{ padding: 0.9rem 1.1rem; border-left: 4px solid var(--accent); background: var(--surface); border-radius: var(--radius); line-height: 1.6; color: var(--text-2); max-width: 800px; }}
        .ap-search {{ display: flex; flex-direction: column; gap: 0.4rem; max-width: 480px; margin: 1rem 0 0.4rem; }}
        .ap-search label {{ font-weight: 600; color: var(--heading); }}
        .ap-search input {{ font: inherit; font-size: 1.05rem; padding: 0.8rem 1rem; border: 2px solid var(--border); border-radius: var(--radius); background: var(--surface); color: var(--text); }}
        .ap-search input:focus {{ outline: none; border-color: var(--accent); }}
        .ap-count {{ font-size: 0.875rem; color: var(--muted); margin: 0 0 0.75rem; }}
        .ap-list {{ list-style: none; padding: 0; margin: 0; columns: 3 220px; column-gap: 2rem; }}
        .ap-item {{ break-inside: avoid; padding: 0.4rem 0; border-bottom: 1px solid var(--border); line-height: 1.45; color: var(--text); }}
        .ap-item .fas {{ color: var(--accent-text); font-size: 0.8rem; margin-right: 0.3rem; }}
        .ap-item--soon .fas {{ color: var(--muted); }}
        .ap-note {{ display: block; font-size: 0.8rem; color: var(--muted); margin-left: 1.25rem; }}
        .ap-none {{ display: none; }}
        .ap-who {{ line-height: 1.65; color: var(--text-2); max-width: 820px; padding-left: 1.2rem; }}
        .ap-who li {{ margin-bottom: 0.6rem; }}
        .ap-faq {{ display: grid; gap: 0.75rem; max-width: 860px; }}
        .ap-src {{ font-size: 0.925rem; }}
        .ap-asof {{ font-size: 0.9rem; color: var(--muted); margin: 0 0 1rem; }}
        .ap-asof .fas {{ color: var(--accent-text); margin-right: 0.3rem; }}
        .ap-cite {{ line-height: 1.6; color: var(--text-2); padding-left: 1.4rem; max-width: 900px; }}
        .ap-cite li {{ margin-bottom: 0.5rem; }}
        .ap-answer {{ font-size: 1.1rem; font-weight: 600; color: var(--heading); padding: 0.9rem 1.1rem; border-left: 4px solid var(--accent); background: var(--surface); border-radius: var(--radius); max-width: 800px; margin: 0 0 1rem; }}
        .ap-answer a {{ font-weight: 500; margin-left: 0.4rem; }}
        .ap-list a {{ color: inherit; text-decoration: underline; text-decoration-color: var(--border-strong); text-underline-offset: 3px; }}
        .ap-list a:hover {{ color: var(--accent-text); }}
        .ap-chips a {{ color: inherit; text-decoration: none; }}
        .ap-chips a:hover {{ color: var(--accent-text); }}
        .ap-foot {{ padding: 2rem 0 3rem; font-size: 0.85rem; line-height: 1.6; color: var(--band-text); }}
        .ap-foot a, .ap-foot strong {{ color: inherit; }}
        .ap-foot a {{ text-decoration: underline; }}
        .ap-foot p {{ margin: 0 0 0.75rem; }}
        @media (max-width: 760px) {{
            .ap-qa {{ grid-template-columns: minmax(0, 1fr); }}
            .ap-nav-links .ap-hide-sm {{ display: none; }}
            .ap-cta .btn {{ width: 100%; justify-content: center; }}
        }}
    </style>
</head>
<body>
    <a href="#main-content" class="skip-link">{"Skip to main content" if lang == "en" else "Ir al contenido principal"}</a>
    <nav class="navbar" aria-label="{"Main navigation" if lang == "en" else "Navegación principal"}">
        <div class="container nav-container">
            <a href="{t["home"]}" class="logo">
                <img src="/sq-mark.png" alt="" class="logo-mark" width="62" height="32">
                Servicios Quintana <span class="llc">LLC</span>
            </a>
            <ul class="ap-nav-links" role="list">
                <li class="ap-hide-sm"><a href="{t["home"]}">{t["nav_home"]}</a></li>
                <li><a href="{other_t["path"]}" hreflang="{other}" lang="{other}" aria-label="{esc(t["other_aria"])}">{t["other_label"]}</a></li>
                <li><a href="tel:+13035004122" class="ap-call"><i class="fas fa-phone" aria-hidden="true"></i> 303&#8209;500&#8209;4122</a></li>
            </ul>
            <button type="button" id="theme-toggle" class="theme-toggle" aria-label="Light / dark" title="Light / dark">
                <svg class="theme-icon-sun" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>
                <svg class="theme-icon-moon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>
            </button>
        </div>
    </nav>

    <main id="main-content">
        <header class="ap-hero">
            <div class="container">
                <p class="ap-crumbs"><a href="{t["home"]}">{t["crumb_home"]}</a> › {t["crumb_page"]}</p>
                <p class="eyebrow">{esc(t["eyebrow"])}</p>
                <h1>{esc(t["h1"])}</h1>
                <p class="ap-lead">{esc(t["lead"])}</p>
                <h2 class="ap-vh">{t["qa_h"]}</h2>
                <div class="ap-qa">
                    <div><h3><i class="fas fa-circle-check" aria-hidden="true"></i>{t["qa_yes_h"]}</h3><p>{t["qa_yes_p"]}</p></div>
                    <div><h3><i class="fas fa-building-columns" aria-hidden="true"></i>{t["qa_no_h"]}</h3><p>{t["qa_no_p"]}</p></div>
                    <div><h3><i class="fas fa-phone" aria-hidden="true"></i>{t["qa_me_h"]}</h3><p>{t["qa_me_p"]}</p></div>
                </div>
                <p class="ap-asof"><i class="fas fa-scale-balanced" aria-hidden="true"></i> {t["asof"]} <a href="#ap-src">{t["asof_link"]}</a></p>
                <div class="ap-cta">
                    <a href="tel:+13035004122" class="btn btn-primary"><i class="fas fa-phone" aria-hidden="true"></i> {t["cta_call"]}</a>
                    <a href="{t["home"]}#document-shipping" class="btn btn-secondary">{t["cta_prices"]}</a>
                </div>
            </div>
        </header>

        <section class="ap-block" aria-labelledby="ap-es">
            <div class="container">
                <h2 id="ap-es">{t["es_h2"]}</h2>
                <p>{t["es_p"]}</p>
                <ul class="ap-chips ap-chips--yes">
{link_chips([(c[0], c[name_i]) for c in spanish])}
                </ul>
                <p class="ap-callout">{t["es_no"]}</p>
            </div>
        </section>

        <section class="ap-block" aria-labelledby="ap-all">
            <div class="container">
                <h2 id="ap-all">{t["list_h2"]}</h2>
                <div class="ap-search">
                    <label for="ap-q">{t["search_label"]}</label>
                    <input id="ap-q" type="search" placeholder="{esc(t["search_ph"])}" autocomplete="off" aria-describedby="ap-count">
                </div>
                <p class="ap-count" id="ap-count" aria-live="polite">{t["search_count"].format(n=N, total=N)}</p>
                <p class="ap-answer" id="ap-ans" role="status" hidden></p>
                <p class="ap-callout ap-none" id="ap-none">{t["search_none"]}</p>
                <ul class="ap-list" id="ap-list">
{chr(10).join("                    " + li(c) for c in countries)}
                </ul>
            </div>
        </section>

        <section class="ap-block" aria-labelledby="ap-terr">
            <div class="container">
                <h2 id="ap-terr">{t["terr_h2"]}</h2>
                <p>{t["terr_p"]}</p>
                <ul class="ap-chips ap-chips--yes">
{chips(TERRITORIES[lang])}
                </ul>
            </div>
        </section>

        <section class="ap-block" aria-labelledby="ap-not">
            <div class="container">
                <h2 id="ap-not">{t["not_h2"]}</h2>
                <p>{t["not_p"]}</p>
                <ul class="ap-chips ap-chips--no">
{link_chips(list(zip(NOT_MEMBERS["en"], NOT_MEMBERS[lang])))}
                </ul>
                <p>{t["not_more"]}</p>
            </div>
        </section>

        <section class="ap-block" aria-labelledby="ap-who">
            <div class="container">
                <h2 id="ap-who">{t["who_h2"]}</h2>
                <ul class="ap-who">
{who_html}
                </ul>
            </div>
        </section>

        <section class="ap-block" aria-labelledby="ap-tr">
            <div class="container">
                <h2 id="ap-tr">{t["tr_h2"]}</h2>
                <p>{t["tr_p"]}</p>
            </div>
        </section>

        <section class="ap-block" aria-labelledby="ap-faq">
            <div class="container">
                <h2 id="ap-faq">{t["faq_h2"]}</h2>
                <div class="ap-faq">
{faq_html}
                </div>
            </div>
        </section>

        <section class="ap-block ap-src" aria-labelledby="ap-src">
            <div class="container">
                <h2 id="ap-src">{cite_head}</h2>
                <p class="ap-asof">{cite_note}</p>
                {cite_html}
                <p>{t["src_p"]}</p>
                <div class="ap-cta">
                    <a href="tel:+13035004122" class="btn btn-primary"><i class="fas fa-phone" aria-hidden="true"></i> {t["cta_call"]}</a>
                    <a href="{t["home"]}" class="btn btn-secondary">{t["back"]}</a>
                </div>
            </div>
        </section>
    </main>

    <footer class="ap-foot">
        <div class="container">
            <p><strong>Servicios Quintana LLC</strong> · 5128 E Colfax Ave, Denver, CO 80220 · <a href="tel:+13035004122">303&#8209;500&#8209;4122</a> · <a href="mailto:admin@serviciosquintana.com">admin@serviciosquintana.com</a></p>
            <p>{STATUTORY["en"]}</p>
            <p>{STATUTORY["es"]}</p>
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
        var q = document.getElementById('ap-q'), items = document.querySelectorAll('#ap-list li'),
            count = document.getElementById('ap-count'), none = document.getElementById('ap-none'),
            tpl = {json.dumps(t["search_count"], ensure_ascii=False)}, total = items.length,
            ans = document.getElementById('ap-ans'), yesTpl = {json.dumps(t["ans_yes"], ensure_ascii=False)},
            moreTpl = {json.dumps(t["ans_more"], ensure_ascii=False)};
        var fold = function (s) {{ return s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g, ''); }};
        var run = function (push) {{
            var raw = q.value.trim(), v = fold(raw), n = 0, last = null;
            items.forEach(function (li) {{
                var show = !v || li.getAttribute('data-s').indexOf(v) !== -1;
                li.style.display = show ? '' : 'none';
                if (show) {{ n++; last = li; }}
            }});
            count.textContent = tpl.replace('{{n}}', n).replace('{{total}}', total);
            none.style.display = (v && !n) ? 'block' : 'none';
            if (v && n === 1) {{
                var name = last.getAttribute('data-n'), h = last.getAttribute('data-h');
                ans.textContent = yesTpl.replace('{{name}}', name);
                if (h) {{ var a = document.createElement('a'); a.href = h; a.textContent = moreTpl.replace('{{name}}', name) + ' →'; ans.appendChild(a); }}
                ans.hidden = false;
            }} else {{ ans.hidden = true; }}
            if (push && window.history && history.replaceState) {{
                var u = new URL(location.href);
                if (raw) u.searchParams.set('q', raw); else u.searchParams.delete('q');
                history.replaceState(null, '', u.pathname + u.search + u.hash);
            }}
        }};
        if (q) {{
            q.addEventListener('input', function () {{ run(true); }});
            try {{ var start = new URLSearchParams(location.search).get('q'); if (start) {{ q.value = start; run(false); }} }} catch (e) {{}}
        }}
        try {{ localStorage.setItem('sqLang', '{lang}'); }} catch (e) {{}}
    }})();
    </script>
</body>
</html>
'''
    return page


def main():
    for lang in ("en", "es"):
        out = ROOT / T[lang]["path"].strip("/") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(build(lang), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))
    print(f"{N} countries")


if __name__ == "__main__":
    main()
