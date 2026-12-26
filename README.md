Servicios Quintana LLC
Trusted. Mobile. Bilingual. Servicios Quintana LLC is a Colorado-based professional services entity operating at the intersection of document authentication, government navigation, and digital strategy. I bridge the gap between community needs and regulatory compliance through my specialized brands.

🏛️ My Brands
Ayuda DMV
Administrative Support & Documentation
Specialized assistance for Spanish speakers navigating Colorado DMV requirements. I simplify bureaucracy for the community through expert document preparation and logistics.

Core Services: Title transfers, registration, license applications, and VIN verifications.

Compliance: Certified translations designed to meet the strict submission requirements of USCIS and the State of Colorado.

Quintana Notary & Signing
Mobile Document Authentication
Professional, mobile, and bilingual notary services for real estate closures, affidavits, and powers of attorney. I bring the office to your door across the Denver Metro area.

Compliance: All acts strictly adhere to C.R.S. Title 24, Article 21 with state-mandated fee caps.

David Quintana Dev
Digital Strategy & Web Development
High-performance web architecture for local businesses, specializing in bilingual accessibility and custom programming.

Portfolio Highlight: Digital strategy and development for Tienda SalvaDoreña.

⚖️ Statutory Disclosures & Compliance
Non-Attorney Disclosure

English: Important Notice: I am not an attorney licensed to practice law in the state of Colorado and I may not give legal advice or accept fees for legal advice. I am not an immigration consultant, nor am I an expert on immigration matters. If you suspect fraud, you may contact the Colorado attorney general’s office or the Colorado supreme court. Servicios Quintana LLC provides administrative, translation, and notarial services only.

Español: Aviso Importante: No soy abogado licenciado para ejercer el derecho en el estado de Colorado y no puedo dar asesoría legal ni aceptar honorarios por asesoría legal. No soy consultor de inmigración ni experto en asuntos de inmigración. Si sospecha de fraude, puede comunicarse con la oficina del Fiscal General de Colorado o con la Corte Suprema de Colorado. Servicios Quintana LLC solo ofrece servicios administrativos, de traducción y notariales.

Entity Information

Entity Structure: Servicios Quintana LLC is a registered entity in the State of Colorado.

Trade Names: "Ayuda DMV", "David Quintana Dev", and "Quintana Notary & Signing" are registered trade names (DBAs) of Servicios Quintana LLC.

Affiliation: I run an independent support service and are not affiliated with the Colorado DMV, USCIS, or any other government agency.

🛠️ Technology Stack
The projects in this repository utilize:

Frontend: HTML5, CSS3, Vanilla JavaScript (Language Manager Version 6.3).

Features: Dynamic bilingual translation, mobile-responsive menus, and automated SEO metadata management.

📬 Contact
Phone: (303) 500-4122

Email: placasfirmas.david@gmail.com

Headquarters: 5128 E Colfax Ave, Denver, CO 80220

© 2026 Servicios Quintana LLC. All Rights Reserved.

---

## Maintaining the site (English + Spanish pages)

The site has two real pages: English at `/` (`index.html`) and Spanish at `/es/` (`es/index.html`).

- Edit text in `main.js` (the `translations` object, `en` and `es`) and layout in `index.html`.
- `es/index.html` and the schema block in `index.html` are **generated**. After any change, run:

```
pip install beautifulsoup4        # one time
python scripts/build_pages.py
```

- Business facts for the schema (service areas, hours, profile links for `sameAs`) are at the top of `scripts/build_pages.py`; prices for the schema are in `scripts/offers.json`.

## Apostille country guide
`apostille-countries/index.html` (English) and `es/paises-apostilla/index.html` (Spanish) are **generated** from the country list in `scripts/build_apostille_pages.py`. To update them, check the official HCCH status table (https://www.hcch.net/en/instruments/conventions/status-table/?cid=41), edit the list and the `CHECKED` date in that script, then run:

```
python scripts/build_apostille_pages.py
```

## Legalization guide
`legalization/index.html` and `es/legalizacion/index.html` are **generated** by `scripts/build_legalization_pages.py` (steps and country notes are in that script). After editing it, run:

```
python scripts/build_legalization_pages.py
```

## Country answer pages
One page per country (`apostille-countries/<country>/` and `es/paises-apostilla/<país>/`) is **generated** by `scripts/build_country_pages.py`, which also refreshes the country block in `sitemap.xml`. Which countries get a page is set in `MEMBER_PAGES` / `NONMEMBER_PAGES` in `scripts/build_apostille_pages.py`. When you re-check the HCCH table, update `CHECKED` in each script and run all three:

```
python scripts/build_apostille_pages.py
python scripts/build_legalization_pages.py
python scripts/build_country_pages.py
```
