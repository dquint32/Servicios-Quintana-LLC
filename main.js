/**
 * SERVICIOS QUINTANA LLC — main.js
 * Bilingual toggle, light/dark, mobile nav, hub picker, FAQ and small interactions.
 * Version: 2026-11 — Warm, human-first layout: how it works, everyday services,
 * shipping help, Community Hubs, business section kept separate.
 */

/* ══════════════════════════════════════════════════════════
   TRANSLATIONS
══════════════════════════════════════════════════════════ */
const translations = {
    en: {
        // ── PAGE (title + description; the /es/ page has these baked in) ──
        meta_title: "Bilingual Notary, Apostille &amp; Translation in Denver | Se Habla Espa\u00f1ol",
        meta_desc:  "Bilingual (English/Spanish) mobile notary, apostilles, DMV help, certified Spanish–English translation and package shipping in Denver. Se habla español. Your price in writing first.",

        // ── NAV ──
        skip_link:    "Skip to main content",
        nav_services: "Services",
        nav_shipping: "Shipping",
        nav_hubs:     "Community Hubs",
        nav_business: "For Businesses",
        nav_about:    "About",
        nav_faq:      "FAQ",
        nav_contact:  "Contact",

        // ── HERO ──
        hero_eyebrow:      "Denver Metro · By appointment · English &amp; Español",
        hero_h1:           "Notary, DMV paperwork and certified translations in Denver, handled by one person you can call directly.",
        hero_sub:          "I'm David Quintana, a commissioned Colorado Notary Public. I help families and local businesses get their paperwork done right. I come to you, or I meet you at a Community Hub, and you get the full price in writing before your appointment.",
        hero_cta_call:     "Call or text 303-500-4122",
        hero_cta_services: "See services &amp; prices",
        btn_hablamos:      "¿Prefiere español? Cambiar idioma",
        promise_1:         "Full price in writing first",
        promise_2:         "Commissioned &amp; insured",
        promise_3:         "Fully bilingual",
        promise_4:         "$10 notarizations at Community Hubs",
        profile_role:      "Owner &amp; sole operator",
        profile_quote:     "“The person you message is the person who shows up. No call center, no hand-offs.”",
        profile_status:    "Call or text me directly",

        // ── HOW IT WORKS ──
        how_h2:  "How it works",
        how_sub: "Three simple steps, and no surprises along the way.",
        how_1_h: "Tell me what you need",
        how_1_p: "Call or text 303-500-4122, or email admin@serviciosquintana.com. English or Spanish, whichever is easier for you.",
        how_2_h: "Get your price in writing",
        how_2_p: "Before anything is booked, you get an exact quote in writing. No hidden fees.",
        how_3_h: "Meet where it's easy",
        how_3_p: "I come to your home or office, or I meet you at a Community Hub. Appointments only, so I'm ready when you arrive.",

        // ── EVERYDAY SERVICES ──
        services_h2:   "Help for individuals and families",
        services_sub:  "Everyday paperwork, explained clearly and done right. Each service has its own page with full details.",
        services_also: "Sending a package to family abroad? See International Shipping Help",

        notary_h3:    "Mobile notary &amp; signings",
        notary_intro: "I come to your home or office, or meet you at a Community Hub, to notarize your documents in English or Spanish.",
        notary_s1:    "Standard notarizations: acknowledgments, oaths and affirmations, copy certifications",
        notary_s2:    "Apostilles through the Colorado Secretary of State, for all 129 countries that accept them. <a href=\"/apostille-countries/\">See which countries accept apostilles</a>",
        notary_s3:    "Loan signings for refinances, purchases and HELOCs",
        notary_s4:    "Airport notary at DIA: $95 flat with parking included, plus $10 per signature",
        notary_s5:    "U.S. passport help: I prepare DS-11/DS-82 forms and go with you to the post office or clerk's office",
        notary_s6: "Notarized or apostilled documents shipped worldwide: flat rates from $25, tracking included. <a href=\"#document-shipping\">See shipping prices</a>",
        notary_price: "Notarizations <strong>$10–$15</strong> per act. Any travel fee is quoted in writing before your appointment.",
        notary_cta:   "Notary &amp; passport services",

        dmv_h3:    "Colorado DMV help",
        dmv_intro: "If the DMV feels confusing, I'll prepare the paperwork and, when needed, go in person for you.",
        dmv_s1:    "Forms for address changes, private-party title transfers and bills of sale",
        dmv_s2:    "In-person DMV visits as your authorized proxy",
        dmv_s3:    "Out-of-state title transfers: I coordinate with owners, dealerships and lienholders",
        dmv_s4:    "Same-day rush for urgent paperwork and DMV submissions",
        dmv_price: "Government forms are free. I charge only for typing and my time, quoted in writing.",
        dmv_cta:   "DMV services",

        trans_brand: "Certified Translation",
        trans_h3:    "Spanish ↔ English translation",
        trans_intro: "Word-for-word translations with a signed Certificate of Accuracy, prepared for USCIS, the Colorado DMV, schools and state agencies.",
        trans_s1:    "Documents for USCIS (translation only)",
        trans_s2:    "Colorado DMV title and registration documents",
        trans_s3:    "School and university records",
        trans_s4:    "State agency and government paperwork",
        trans_price: "Rush turnaround available. Your quote comes in writing first.",
        trans_cta:   "Get a translation quote",

        // ── INTERNATIONAL SHIPPING HELP ──
        ship_h2:             "International Shipping Help",
        ship_sub:            "I handle your package for you, within the US or abroad: clothes, gifts and personal items to El Salvador, Guatemala, Honduras, Venezuela and anywhere else. The box and packing materials are yours and aren't included: you bring the box open, I check what goes in, you confirm the contents, and I seal it. Then I fill out the customs forms, compare carriers for the best label price, and send you a tracking link you can follow.",
        ship_body:           "Prefer to do it yourself? My free guide walks you through every step.",
        ship_guide_cta:      "Download the free guide (PDF)",
        ship_guide_alt:      "Guía en español (PDF)",
        ship_contact_call:   "Call or text",
        ship_contact_office: "Office:",
        ship_contact_appt: "All services are by appointment only. Call or text to schedule; no walk-ins.",
        ship_prices_h3:      "Prices",
        ship_col_service:    "Service",
        ship_col_price:      "Price",
        ship_p1:             "Free quote",
        ship_p2:             "DIY with my free guide",
        ship_p3:             "Label printing",
        ship_p3_price:       "$0.25/page B&amp;W, $1.00/page color",
        ship_p4:             "Assisted label (I help you buy your own label on your account)",
        ship_p5:             "Shipping Label Service (I buy &amp; print the label)",
        ship_p5_price:       "$15 + postage",
        ship_p6:             "Package drop-off at USPS, UPS, or FedEx (bring the box open; I check it and seal it)",
        ship_p6_price:       "$20 (+$5 per extra package)",
        ship_p8: "Domestic Shipping Full Service (I do everything &amp; drop it off)",
        ship_p8_price: "$25 + postage",
        ship_p7:             "International Shipping Full Service (I do everything, customs forms &amp; drop it off)",
        ship_p7_price:       "$35 + postage",
        ship_supplies: "<strong>Packing supplies:</strong> Bring your own box, tape and packing materials. They aren't included, and I don't sell them at this time.",
        ship_postage_note:   "Postage is charged at my exact cost. I show you the receipt.",
        ship_offer: "<strong>$5 off for coming back:</strong> returning clients get $5 off their next shipment, plus $5 off for each new client they refer to me. Applies to any service of $15 or more (Shipping Label Service, Package Drop-Off, or Full Service). It comes off my fee, never the postage.",
        ship_know_h4: "Before you ship",
        ship_know_0: "<strong>All services are by appointment only.</strong> Call or text 303&#8209;500&#8209;4122 to schedule; no walk-ins.",
        ship_know_1: "Bring the box open, packed with your own materials. I check what goes in, you confirm what's inside, then I seal it.",
        ship_know_2: "I can't ship batteries, medicine, food, liquids, perfumes, aerosols, alcohol, cash, or anything the destination country prohibits.",
        ship_know_3: "I check each country's rules before shipping.",
        ship_quote_h4: "For an exact quote, send me:",
        ship_quote_1: "<strong>What's inside</strong> (for example: clothes, shoes, gifts).",
        ship_quote_2: "<strong>The weight, with everything inside.</strong> With a bathroom scale: weigh yourself alone, then weigh yourself holding the box, and subtract (160 lb − 148 lb = 12 lb).",
        ship_quote_3: "<strong>The size:</strong> length × width × height in inches, measured on the closed box and rounded up. Use a tape measure or ruler (Dollar Tree sells them), the iPhone's built-in Measure app, or a free ruler or AR measuring app on Android. Carriers charge by box size, not just weight.",
        ship_quote_4: "<strong>About how much the contents are worth.</strong>",
        ship_quote_5: "<strong>The destination country and city.</strong>",
        ship_quote_note: "Before I buy the label, I also need the recipient's full name, phone number, full address with a landmark, and ID number (for example, Cédula in Venezuela).",
        dship_h3:             "Document Shipping for Notarized &amp; Apostilled Papers",
        dship_sub:            "Powers of attorney, apostilles, and other signed originals, shipped anywhere in the world through DHL, FedEx, or UPS with full tracking. One flat rate per packet, quoted up front. Packaging, customs paperwork, and tracking are always included, so there are no surprise fees.",
        dship_rates_h4:       "Flat shipping rates",
        dship_r1:             "Domestic Priority (2–3 business days)",
        dship_r2:             "Domestic Overnight",
        dship_r3:             "International (any country)",
        dship_r3_price:       "$25 handling fee + label at exact cost",
        dship_rates_note:     "Per packet, handling included. This flat rate is separate from the care-package service above, where postage is charged at cost.",
        dship_why:            "<strong>Why not ship it yourself?</strong> Walk-in international courier rates often run $150 or more for a single envelope. I handle it for you: I pack your documents in document-safe packaging, fill out the customs forms correctly, compare carriers for the best rate, and send you a tracking link. That saves you a trip and the risk of delays.",
        dship_addons_h4:      "Shipping add-ons",
        dship_a1:             "Express Priority (fastest available international service)",
        dship_a2:             "Heavy or bound packet (over ~60 pages, bound originals, or multiple apostilles)",
        dship_a3:             "Declared value coverage",
        dship_a3_price:       "Quoted per shipment",
        dship_courier_h4:     "Courier service (Denver Metro)",
        dship_c1:             "Standard courier (document pickup or delivery, errands only)",
        dship_c2:             "Same-day rush courier",
        dship_c3:             "After-hours or weekend",
        dship_c4:             "Outside Denver Metro",
        dship_c4_price:       "Quoted by distance",
        dship_apostille_note: "Apostille processing at the Colorado Secretary of State is a separate service, from $85: I review your documents and certificates, submit the request, and bring the apostille back.",
        dship_fine:           "Rates apply to standard document packets. Delivery times are carrier estimates and not guaranteed. Customs duties or fees charged by the destination country, if any, are the recipient's responsibility. Shipping and courier fees are separate from notarial fees.",

        // ── COMMUNITY HUBS ──
        hubs_h2:           "Save at a Community Hub",
        hubs_sub:          "Meet me at a public place in your neighborhood, by appointment, and pay less.",
        hub_rate_tag:      "Community rate",
        hub_rate_unit:     "per notarial act",
        hub_cmp_max:       "Colorado maximum",
        hub_cmp_travel:    "Travel fee",
        hubs_callout_body: "A real discount, offered voluntarily below the Colorado maximum, with <strong>no travel fee</strong>.",
        hub_tienda_sub:    "East Colfax, Denver",
        hub_msu_sub:       "Auraria Library, downtown",
        hub_dpl:           "Denver Public Library",
        hub_dpl_sub:       "Any branch in Denver",
        hub_panel_label:   "Selected location",
        hub_book:          "Book a hub visit",
        hub_directions:    "Directions",
        hub_desc_tienda:   "Neighborhood market on East Colfax. Tell me a time and I'll meet you there — just bring your unsigned document and a valid photo ID.",
        hub_desc_msu:      "Auraria Library on the downtown Auraria Campus — convenient for students, faculty, and anyone working near downtown.",
        hub_desc_dpl:      "Any Denver Public Library branch. Pick the one closest to you and I'll meet you there by appointment.",
        hub_note:          "These are public places where I meet clients by appointment; I am not affiliated with or endorsed by them.",

        // ── FOR BUSINESSES ──
        biz_kicker: "For businesses &amp; professionals",
        biz_h2:     "Support for firms and local businesses",
        biz_sub:    "Separate from my everyday client work. Each service has its own site with full details and pricing.",

        b2b_h3:    "Notary support for law firms, title companies &amp; employers",
        b2b_intro: "Subcontracted notary work for title companies, law firms, employers and fellow notaries, priced in writing and invoiced to your firm.",
        b2b_s1:    "<strong>Aurora ICE facility visits:</strong> I visit detained clients as your cleared legal proxy. $150 per visit (travel, clearance, first hour on site), $25 per 30 min after; nothing paid before the visit.",
        b2b_s2:    "<strong>Title &amp; real estate signings:</strong> one package up to 30 pages for $125, with printing, encrypted scanbacks and the FedEx/UPS drop.",
        b2b_s3:    "<strong>Apostille runs:</strong> $85 mail-in or $115 pickup, up to 3 documents; State fees at cost.",
        b2b_s4:    "<strong>Witnesses, recordings &amp; I-9:</strong> independent witness $35&ndash;$50, county recording $35&ndash;$75, I-9 authorized representative $40&ndash;$55.",
        b2b_cta:   "Business services",

        dev_h3:             "Bilingual websites for local businesses",
        dev_intro:          "I design and build fast, accessible websites in English and Spanish, from scratch. No templates.",
        dev_s1:             "<strong>Custom websites:</strong> from simple landing pages to full business and online-store sites.",
        dev_s2:             "<strong>Bilingual by design:</strong> reach more customers with a site that works just as well in Spanish as in English.",
        dev_s3:             "<strong>Tools for clinics:</strong> secure patient intake forms and FHIR-ready data, backed by my Health Informatics degree.",
        dev_s4:             "<strong>Ongoing care:</strong> hosting setup, domains, security updates and SEO basics.",
        dev_portfolio_note: "Portfolio includes work for Tienda Salvadoreña.",
        dev_cta:            "Portfolio &amp; pricing",

        // ── ABOUT ──
        about_h2:         "Who you'll be working with",
        about_p1:         "Servicios Quintana LLC is just me, David Quintana. There's no call center and no team passing you along. The person you message is the person who shows up, prepares your forms, or builds your site.",
        about_p2:         "I'm a commissioned Colorado Notary Public, a native bilingual Spanish–English translator, and a Health Informatics (B.S.) graduate of Metropolitan State University of Denver. I'm also a graduate student at Colorado State University Global, working toward a Graduate Certificate in Information Systems Auditing (started November 2026, expected completion late 2027).",
        about_p3:         "What guides my work is simple: language barriers and complicated paperwork should never keep someone from moving forward.",
        about_trust_h3:   "What you can count on",
        about_photo_role: "Notary · DMV · Translation · Web",
        trust_1:          "<strong>Fully bilingual:</strong> native-level English and Spanish, so no interpreter is needed.",
        trust_2:          "<strong>Transparent pricing:</strong> no hidden fees. Every cost is disclosed and agreed in writing before your appointment.",
        trust_3:          "<strong>Community first:</strong> discounted notarizations at Community Hubs across Denver.",
        trust_5:          "<strong>Commissioned &amp; insured:</strong> I'm a Notary Public commissioned in Colorado (ID 20254044224). Servicios Quintana LLC is insured through The Hartford, with general liability, data breach coverage, and professional liability (errors &amp; omissions) for my notary, translation and web development work. Certificate of insurance available on request.",
        trust_4:          "<strong>Locally owned:</strong> serving the Denver Metro area since 2026.",

        // ── FAQ ──
        // ── WEDDING OFFICIANT REFERRAL ──
        wed_kicker: "Personal recommendation",
        wed_h2: "Getting married? Meet Gonzalo Rosas, the minister who officiated my wedding.",
        wed_intro: "Gonzalo Rosas is my friend, a fellow notary I work with, and an ordained wedding minister. He takes the time to know you first, so your ceremony sounds like the two of you.",
        wed_more: "See what he offers",
        wed_s1: "<strong>Your story:</strong> he asks how you met and where you both come from",
        wed_s2: "<strong>Personal words:</strong> a warm ceremony written about you as a couple",
        wed_s3: "<strong>Your beliefs:</strong> a prayer if you want one, or none at all",
        wed_s4: "<strong>Your language:</strong> English, Spanish, or both in one ceremony",
        wed_s5: "<strong>Every couple:</strong> all couples are welcome, including LGBTQ+ couples",
        wed_s6: "<strong>Texas and Colorado:</strong> he has officiated weddings in both states",
        wed_quote: "“Our families still talk about how beautiful his words were. My family speaks English and Spanish, so he did our ceremony in both.”",
        wed_quote_by: "David Quintana",
        wed_cta: "<a class=\"btn wedding-btn\" href=\"sms:+19565281086?&amp;body=Hi%20Gonzalo%2C%20David%20Quintana%20referred%20us.%20We%27re%20getting%20married%20and%20would%20like%20to%20ask%20about%20our%20ceremony.\"><i class=\"fas fa-comment-dots\" aria-hidden=\"true\"></i> Text Gonzalo</a><a class=\"btn wedding-btn-alt\" href=\"tel:+19565281086\"><i class=\"fas fa-phone\" aria-hidden=\"true\"></i> Call (956) 528-1086</a>",
        wed_note: "This is a referral. He works independently, and wedding ceremonies are not a Servicios Quintana service. You contact, plan, book and pay directly with him.",
        a11y_wed_list: "What he offers",

        faq_h2: "Common questions",
        faq_sub: "Straight answers about areas, languages, pricing and what I can and can't do.",
        faq_q1: "What areas do you serve?",
        faq_a1: "I primarily serve the Denver Metro area of Colorado: Denver, Aurora, Lakewood, Englewood, Commerce City, Westminster and nearby areas. Mobile notary services extend beyond this area for an additional travel fee. I also meet clients by appointment at Community Hubs (Tienda Salvadoreña, MSU Denver's Auraria Library, and any Denver Public Library branch), where notarization is $10 per act with no travel charge. These are public places where I meet clients; I am not affiliated with or endorsed by them.",
        faq_q2: "Do you offer services in Spanish?",
        faq_a2: "Yes — all services are fully bilingual in English and Spanish. I have native-level fluency in both languages and can assist with bilingual consultations, certified translations, and bilingual accompaniment to government appointments.",
        faq_q3: "What notary services are available?",
        faq_a3: "Quintana Notary &amp; Signing offers standard notarizations (acknowledgments, oaths, copy certifications), apostille processing for international documents via the Colorado Secretary of State, loan signing packages, I-9 employment verification, and U.S. passport concierge services.",
        faq_q4: "Can you help with out-of-state vehicle title transfers?",
        faq_a4: "Yes. Through the Ayuda DMV brand, I handle out-of-state title transfers, in-person DMV proxy services, and document preparation for private-party title transfers and bills of sale in Colorado.",
        faq_q5: "Are you an attorney? Can you give legal advice?",
        faq_a5: "No. I am not an attorney licensed to practice law in the state of Colorado and I may not give legal advice or accept fees for legal advice. I am not an immigration consultant, nor am I an expert on immigration matters. If you suspect fraud, you may contact the Colorado attorney general’s office or the Colorado supreme court. I provide administrative, notarial, translation, and clerical services only. (C.R.S. § 24-21-525)",
        faq_q6: "What payment methods do you accept?",
        faq_a6: "I accept Cash, Venmo, Zelle, bank transfer (ACH), and Credit/Debit Card. Credit card payments have a 2% processing surcharge; debit cards have none; there is no surcharge for cash, Venmo, Zelle, or bank transfer. Notice required by Colorado: To cover the cost of processing a credit or charge card transaction, and pursuant to section 5-2-212, Colorado Revised Statutes, a seller or lessor may impose a processing surcharge in an amount not to exceed 2% of the total payment made for goods or services purchased or leased by use of a credit or charge card. A seller or lessor shall not impose a processing surcharge on payments made by use of cash, a check, or a debit card or redemption of a gift card. Payment is required upfront to confirm appointments (ICE facility visits are paid after the visit). Cancel or reschedule with 24+ hours' notice and what you paid stays as credit on your account (it doesn't expire); with less notice or a no-show, I keep the deposit shown on your invoice and the rest is credit; if I cancel, you get a full refund. You will always receive an exact quote in writing before your appointment is confirmed.",
        faq_q7: "Can you ship my package for me?",
        faq_a7: "Yes, within the US or abroad. The Domestic Shipping Full Service is $25 + postage, and the International Shipping Full Service is $35 + postage. The box and packing materials are yours and aren't included: you bring the box open, I check what goes in, you confirm the contents, and I seal it. Then I fill out the customs forms (for international shipments), compare carriers for the best label price, buy and print the label, drop it off, and send you a tracking link. Postage is charged at my exact cost. By appointment only.",
        faq_q8: "What do I need to bring?",
        faq_a8: "Your items in an open box (I need to see what goes in, and you confirm what's inside), plus the recipient's full name, phone number, full address with a landmark, and their ID number (for example, DUI in El Salvador, DPI in Guatemala, DNI in Honduras, Cédula in Venezuela). For an exact quote before you come, send me the weight with everything inside (with a bathroom scale, weigh yourself alone, then weigh yourself holding the box, and subtract: 160 lb − 148 lb = 12 lb) and the size of the closed box: length × width × height in inches, rounded up. Carriers charge by box size, not just weight.",
        faq_q9: "Do you pay customs taxes?",
        faq_a9: "No. Each country sets its own taxes, and the recipient may pay them on delivery. I am not responsible for customs holds, taxes, or delivery times set by the carrier and the destination country.",
        faq_q10: "Can you ship my notarized or apostilled documents abroad?",
        faq_a10: "Yes. Document shipping within the US is a flat $25 per packet. Abroad, it's a $25 handling fee per packet plus the label at exact cost, to any country, with packaging, customs forms, and tracking included. Express service and Denver Metro courier errands are also available. Apostille processing is priced separately, from $85. See the Document Shipping prices in the Shipping section.",
        guides_h2: "Free apostille guides",
        guides_sub: "Find out what your document needs before you pay anyone. In English and Spanish.",
        guide1_h3: "Which countries accept apostilles?",
        guide1_p: "All 129 countries, with Spanish-speaking countries first and a search box to find yours.",
        guide1_cta: "<a class=\"btn btn-primary btn-card\" href=\"/apostille-countries/\">See the country list <i class=\"fas fa-arrow-right\" aria-hidden=\"true\"></i></a>",
        guide2_h3: "Country not on the list? Legalization steps",
        guide2_p: "Step by step for countries that don't accept apostilles, with notes for Cuba, Haiti, Egypt, Nigeria, the UAE, Qatar, Kenya and more.",
        guide2_cta: "<a class=\"btn btn-secondary btn-card\" href=\"/legalization/\">See the legalization guide <i class=\"fas fa-arrow-right\" aria-hidden=\"true\"></i></a>",
        footer_guides_h: "Free Guides",
        footer_guide1: "<a href=\"/apostille-countries/\"><i class=\"fas fa-earth-americas\" aria-hidden=\"true\"></i> Countries that accept apostilles</a>",
        footer_guide2: "<a href=\"/legalization/\"><i class=\"fas fa-building-columns\" aria-hidden=\"true\"></i> Legalization guide</a>",
        faq_q11: "Does my country accept apostilles?",
        faq_a11: "Check the free list of the 129 countries that accept apostilles: <a href=\"/apostille-countries/\">Countries that accept apostilles</a>. If your country isn't on it, your document needs legalization instead: <a href=\"/legalization/\">see the legalization steps</a>. Call or text me and I'll confirm what your document needs.",

        // ── CONTACT ──
        contact_h2:     "Tell me what you need",
        contact_p:      "Call, text or email, in English or Spanish. Appointments only, and you'll have your full price in writing before your appointment.",
        contact_office: "Office: 5128 E Colfax Ave, Denver, CO 80220 (by appointment)",

        // ── FOOTER ──
        footer_tagline:       "Bilingual services · Community focused · Colorado owned",
        footer_hq_h5:         "Corporate HQ &amp; Registered Agent",
        footer_contact_h5:    "Contact",
        footer_brands_nav_h5: "My Brands",
        footer_insured:       "<strong>Commissioned &amp; Insured.</strong> Colorado notary commission ID 20254044224 · Insured through The Hartford: general liability, data breach, and professional liability (errors &amp; omissions) for notary, translation and web work · Certificate of insurance on request.",
        footer_statutory_en:  "<strong>Important Notice:</strong> I am not an attorney licensed to practice law in the state of Colorado and I may not give legal advice or accept fees for legal advice. I am not an immigration consultant, nor am I an expert on immigration matters. If you suspect fraud, you may contact the Colorado attorney general’s office or the Colorado supreme court. I provide administrative, translation, and notarial services only. (C.R.S. § 24-21-525)",
        footer_statutory_es:  "<strong>Aviso Importante:</strong> No soy abogado licenciado para ejercer el derecho en el estado de Colorado y no puedo dar asesoría legal ni aceptar honorarios por asesoría legal. No soy consultor de inmigración ni experto en asuntos de inmigración. Si sospecha de fraude, puede comunicarse con la oficina del Fiscal General de Colorado o con la Corte Suprema de Colorado. Solo ofrezco servicios administrativos, de traducción y notariales. (C.R.S. § 24-21-525)",

        footer_rights: "All Rights Reserved.",
        footer_tradenames: "\"Quintana Notary &amp; Signing,\" \"Quintana Notary Support (B2B),\" \"Ayuda DMV,\" and \"David Quintana Dev\" are registered trade names operated under Servicios Quintana LLC, a Colorado Limited Liability Company. Not affiliated with any government agency.",

        // ── SCREEN-READER LABELS & IMAGE DESCRIPTIONS ──
        a11y_legal:       "Legal disclosure",
        a11y_mainnav:     "Main navigation",
        a11y_home:        "Servicios Quintana LLC — Home",
        a11y_menu:        "Open navigation menu",
        a11y_promises:    "What you can count on",
        a11y_about:       "About David Quintana",
        a11y_call_david:  "Call or text David at 303-500-4122",
        a11y_notary_list: "Notary services",
        a11y_notary_link: "Notary and passport services — Quintana Notary &amp; Signing website",
        a11y_dmv_list:    "DMV services",
        a11y_dmv_link:    "DMV services — Ayuda DMV website",
        a11y_trans_list:  "Documents I translate",
        a11y_trans_link:  "Get a certified translation quote",
        a11y_rate_cmp:    "Rate comparison",
        a11y_hub_choose:  "Choose a Community Hub",
        a11y_biz_list:    "Business services",
        a11y_biz_link:    "Business services — Quintana Notary Support website",
        a11y_dev_list:    "Web development services",
        a11y_dev_link:    "Web portfolio and pricing — David Quintana Dev website",
        a11y_call_sq:     "Call or text Servicios Quintana LLC at 303-500-4122",
        a11y_footer:      "Servicios Quintana LLC — Contact and Legal Information",
        a11y_call_footer: "Call Servicios Quintana LLC at 303-500-4122",
        a11y_email:       "Email Servicios Quintana LLC",
        a11y_brands:      "Brand websites",
        a11y_v_notary:    "Visit Quintana Notary and Signing website",
        a11y_v_dmv:       "Visit Ayuda DMV website",
        a11y_v_b2b:       "Visit Quintana Notary Support business services",
        a11y_v_dev:       "Visit David Quintana Dev website",
        a11y_statutory:   "Statutory Legal Disclaimer",
        a11y_legalinfo:   "Legal Information",
        a11y_top:         "Back to top of page",
        alt_hero:         "David Quintana, owner of Servicios Quintana LLC",
        alt_about:        "David Quintana, owner of Servicios Quintana LLC, smiling in glasses and a navy patterned shirt",
        alt_logo:         "Servicios Quintana LLC — Multiservicios · Community · Innovation · Trust",

        // ── MISC ──
        lang_btn:    "Español",
        back_to_top: "Back to Top"
    },

    es: {
        // ── PAGE ──
        meta_title: "Notary Public en Español, Apostillas y DMV en Denver | Servicios Quintana",
        meta_desc:  "Servicios notariales en español e inglés en Denver: Notary Public móvil, apostillas, ayuda con el DMV, traducción certificada y paquetería internacional. Precio por escrito antes de la cita.",

        // ── NAV ──
        skip_link:    "Saltar al contenido principal",
        nav_services: "Servicios",
        nav_shipping: "Paquetería",
        nav_hubs:     "Puntos de Encuentro",
        nav_business: "Para Empresas",
        nav_about:    "Sobre mí",
        nav_faq:      "Preguntas",
        nav_contact:  "Contacto",

        // ── HERO ──
        hero_eyebrow:      "Área de Denver · Con cita previa · Español &amp; English",
        hero_h1:           "Servicios notariales, trámites del DMV y traducciones certificadas en Denver, con una sola persona a quien puede llamar directamente.",
        hero_sub:          "Soy David Quintana, Notary Public comisionado en Colorado. Ayudo a familias y negocios locales a hacer sus trámites correctamente. Voy a donde usted esté, o me reúno con usted en un Punto de Encuentro Comunitario, y recibe el precio completo por escrito antes de la cita.",
        hero_cta_call:     "Llame o escriba al 303-500-4122",
        hero_cta_services: "Ver servicios y precios",
        btn_hablamos:      "Prefer English? Switch language",
        promise_1:         "Precio completo por escrito primero",
        promise_2:         "Comisionado y asegurado",
        promise_3:         "Totalmente bilingüe",
        promise_4:         "Notarizaciones de $10 en Puntos de Encuentro Comunitarios",
        profile_role:      "Dueño y único operador",
        profile_quote:     "“La persona a quien le escribe es la misma que llega. Sin centro de llamadas, sin intermediarios.”",
        profile_status:    "Llámeme o escríbame directamente",

        // ── HOW IT WORKS ──
        how_h2:  "Cómo funciona",
        how_sub: "Tres pasos sencillos y sin sorpresas en el camino.",
        how_1_h: "Dígame qué necesita",
        how_1_p: "Llame o escriba al 303-500-4122, o mande un correo a admin@serviciosquintana.com. En español o en inglés, como le sea más fácil.",
        how_2_h: "Reciba su precio por escrito",
        how_2_p: "Antes de agendar la cita, usted recibe una cotización exacta por escrito. Sin cargos ocultos.",
        how_3_h: "Lo atiendo donde le quede mejor",
        how_3_p: "Voy a su casa u oficina, o me reúno con usted en un Punto de Encuentro Comunitario. Solo con cita previa, así estoy listo cuando usted llegue.",

        // ── EVERYDAY SERVICES ──
        services_h2:   "Ayuda para personas y familias",
        services_sub:  "Trámites del día a día, explicados con claridad y hechos correctamente. Cada servicio tiene su propia página con todos los detalles.",
        services_also: "¿Va a mandar un paquete a su familia en otro país? Vea Paquetería Internacional",

        notary_h3:    "Servicios notariales móviles y firmas",
        notary_intro: "Voy a su casa u oficina, o me reúno con usted en un Punto de Encuentro Comunitario, para notarizar sus documentos en español o en inglés.",
        notary_s1:    "Notarizaciones estándar: reconocimientos de firma, juramentos y afirmaciones, certificación de copias",
        notary_s2:    "Apostillas a través de la Secretaría de Estado de Colorado, para los 129 países que las aceptan. <a href=\"/es/paises-apostilla/\">Vea qué países aceptan la apostilla</a>",
        notary_s3:    "Firmas de préstamos hipotecarios: refinanciamientos, compras de vivienda y líneas de crédito HELOC",
        notary_s4:    "Servicio notarial en el aeropuerto (DIA): tarifa fija de $95 con estacionamiento incluido, más $10 por firma",
        notary_s5:    "Ayuda con pasaportes de EE. UU.: preparo los formularios DS-11/DS-82 y lo acompaño a la oficina de correos o a la oficina del secretario del condado",
        notary_s6: "Paquetería internacional para documentos notariados o apostillados: tarifas desde $25, con número de seguimiento. <a href=\"#document-shipping\">Ver tarifas de paquetería</a>",
        notary_price: "Notarizaciones de <strong>$10–$15</strong> por acto. Cualquier tarifa de desplazamiento se cotiza por escrito antes de la cita.",
        notary_cta:   "Notarizaciones y pasaportes",

        dmv_h3:    "Ayuda con el DMV de Colorado",
        dmv_intro: "Si el DMV le parece complicado, yo preparo los documentos y, cuando hace falta, voy en persona por usted.",
        dmv_s1:    "Formularios para cambios de dirección, transferencias de título entre particulares y contratos de compraventa (bill of sale)",
        dmv_s2:    "Visitas en persona al DMV como su representante autorizado",
        dmv_s3:    "Transferencias de título de otros estados: coordino con los dueños, los concesionarios y los acreedores prendarios (lienholders)",
        dmv_s4:    "Servicio urgente el mismo día para trámites y entregas de documentos en el DMV",
        dmv_price: "Los formularios del gobierno son gratuitos. Solo cobro por llenarlos y por mi tiempo, con el precio por escrito.",
        dmv_cta:   "Servicios del DMV",

        trans_brand: "Traducción Certificada",
        trans_h3:    "Traducción español ↔ inglés",
        trans_intro: "Traducciones palabra por palabra con un Certificado de Exactitud firmado, preparadas para USCIS, el DMV de Colorado, escuelas y agencias estatales.",
        trans_s1:    "Documentos para USCIS (solo traducción)",
        trans_s2:    "Documentos de título y registro del DMV de Colorado",
        trans_s3:    "Documentos escolares y universitarios",
        trans_s4:    "Trámites de agencias estatales y del gobierno",
        trans_price: "Entrega urgente disponible. Primero recibe su cotización por escrito.",
        trans_cta:   "Pedir cotización de traducción",

        // ── PAQUETERÍA INTERNACIONAL ──
        ship_h2:             "Paquetería Internacional",
        ship_sub:            "Yo me encargo de su paquete, dentro de EE. UU. o al extranjero: ropa, regalos y artículos personales a El Salvador, Guatemala, Honduras, Venezuela y cualquier otro país. La caja y los materiales de empaque los pone usted y no están incluidos: usted trae la caja abierta, yo reviso lo que va adentro, usted confirma lo que lleva y yo la cierro. Luego lleno los formularios de aduana, comparo empresas de envío para conseguir la etiqueta al mejor precio y le mando un enlace de rastreo para que siga su paquete. Solo manejo paquetes y documentos; no hago envíos de dinero.",
        ship_body:           "¿Prefiere hacerlo usted mismo? Mi guía gratuita le explica cada paso.",
        ship_guide_cta:      "Descargar la guía gratuita (PDF)",
        ship_guide_alt:      "English guide (PDF)",
        ship_contact_call:   "Llame o escriba al",
        ship_contact_office: "Oficina:",
        ship_contact_appt: "Todos los servicios son solo con cita previa. Llame o escriba para agendar; no atiendo sin cita.",
        ship_prices_h3:      "Precios",
        ship_col_service:    "Servicio",
        ship_col_price:      "Precio",
        ship_p1:             "Cotización gratis",
        ship_p2:             "Hágalo usted mismo con mi guía gratuita",
        ship_p3:             "Impresión de etiqueta",
        ship_p3_price:       "$0.25/página B/N, $1.00/página a color",
        ship_p4:             "Asistencia con la etiqueta (le ayudo a comprar la etiqueta en su propia cuenta)",
        ship_p5:             "Servicio de etiqueta de envío (yo compro e imprimo la etiqueta)",
        ship_p5_price:       "$15 + costo de envío",
        ship_p6:             "Llevo su paquete a USPS, UPS o FedEx (tráigalo abierto; yo lo reviso y lo cierro)",
        ship_p6_price:       "$20 (+$5 por cada paquete adicional)",
        ship_p8: "Servicio completo de envío dentro de EE. UU. (yo hago todo y lo entrego)",
        ship_p8_price: "$25 + costo de envío",
        ship_p7:             "Servicio completo de envío internacional (yo hago todo, los formularios de aduana y lo entrego)",
        ship_p7_price:       "$35 + costo de envío",
        ship_supplies: "<strong>Materiales de empaque:</strong> traiga su propia caja, cinta y materiales de empaque. No están incluidos y por ahora no los vendo.",
        ship_postage_note:   "El costo de envío se cobra exactamente a lo que me cuesta. Le muestro el recibo.",
        ship_offer: "<strong>$5 de descuento por volver:</strong> si ya es cliente, recibe $5 de descuento en su próximo envío, y $5 más por cada cliente nuevo que me recomiende. Aplica a cualquier servicio de $15 o más (servicio de etiqueta de envío, entrega en la paquetería o servicio completo). El descuento sale de mi tarifa, nunca del costo de envío.",
        ship_know_h4: "Antes de enviar",
        ship_know_0: "<strong>Todos los servicios son solo con cita previa.</strong> Llame o escriba al 303&#8209;500&#8209;4122 para agendar; no atiendo sin cita.",
        ship_know_1: "Traiga la caja abierta, empacada con sus propios materiales. Yo reviso lo que va adentro, usted confirma lo que lleva y luego yo la cierro.",
        ship_know_2: "No puedo enviar baterías, medicinas, comida, líquidos, perfumes, aerosoles, alcohol, dinero en efectivo ni nada que el país de destino prohíba.",
        ship_know_3: "Reviso las reglas de cada país antes de enviar.",
        ship_quote_h4: "Para darle un precio exacto, mándeme:",
        ship_quote_1: "<strong>Qué lleva la caja</strong> (por ejemplo: ropa, zapatos, regalos).",
        ship_quote_2: "<strong>El peso, con todo adentro.</strong> Con una báscula de baño: pésese sin la caja, luego cargando la caja, y reste (160 lb − 148 lb = 12 lb).",
        ship_quote_3: "<strong>Las medidas:</strong> largo × ancho × alto, en pulgadas, con la caja cerrada y redondeando hacia arriba. Use cinta métrica o regla (las venden en Dollar Tree), la app Medidas del iPhone o una app gratis de regla en Android. Las paqueterías cobran también por el tamaño de la caja, no solo por el peso.",
        ship_quote_4: "<strong>Cuánto vale más o menos lo que va adentro.</strong>",
        ship_quote_5: "<strong>El país y la ciudad de destino.</strong>",
        ship_quote_note: "Antes de comprar la etiqueta, también necesito los datos del destinatario: nombre completo, teléfono, dirección completa con un punto de referencia y su número de identificación (por ejemplo, la Cédula en Venezuela).",
        dship_h3:             "Paquetería para Documentos Notariados y Apostillados",
        dship_sub:            "Mando por paquetería (DHL, FedEx o UPS) poderes, apostillas y otros documentos originales firmados a cualquier país, con seguimiento completo. Solo manejo documentos y paquetes; no hago envíos de dinero. El precio se cotiza por adelantado e incluye el empaque, los formularios de aduana y el número de seguimiento, sin cargos sorpresa.",
        dship_rates_h4:       "Tarifas de paquetería",
        dship_r1:             "Dentro de EE. UU.: servicio prioritario (2–3 días hábiles)",
        dship_r2:             "Dentro de EE. UU.: entrega al día siguiente",
        dship_r3:             "Internacional (cualquier país)",
        dship_r3_price:       "$25 de manejo + etiqueta de paquetería al costo exacto",
        dship_rates_note:     "Por sobre, manejo incluido. Este servicio es distinto del servicio de paquetes de arriba, donde la etiqueta se cobra al costo exacto.",
        dship_why:            "<strong>¿Por qué no mandarlo usted mismo?</strong> En el mostrador de una paquetería, mandar un solo sobre al extranjero suele costar $150 o más. Yo me encargo de todo: empaco sus documentos de forma segura, completo correctamente los formularios de aduana, comparo paqueterías para conseguir la mejor tarifa y le mando el número de seguimiento. Así se ahorra un viaje y el riesgo de retrasos.",
        dship_addons_h4:      "Servicios adicionales de paquetería",
        dship_a1:             "Express prioritario (el servicio internacional más rápido disponible)",
        dship_a2:             "Sobre pesado o encuadernado (más de ~60 páginas, originales encuadernados o varias apostillas)",
        dship_a3:             "Seguro por valor declarado",
        dship_a3_price:       "Se cotiza por paquete",
        dship_courier_h4:     "Mensajería local (área metropolitana de Denver)",
        dship_c1:             "Mensajería estándar (solo recogida o entrega de documentos)",
        dship_c2:             "Mensajería urgente el mismo día",
        dship_c3:             "Fuera de horario o fin de semana",
        dship_c4:             "Fuera del área metropolitana de Denver",
        dship_c4_price:       "Se cotiza según la distancia",
        dship_apostille_note: "El trámite de apostilla ante la Secretaría de Estado de Colorado es un servicio aparte, desde $85: reviso sus documentos y certificados, presento la solicitud y le entrego la apostilla.",
        dship_fine:           "Las tarifas aplican a sobres de documentos estándar. Los tiempos de entrega son estimados de la paquetería y no están garantizados. Los impuestos o cargos de aduana del país de destino, si los hay, corren por cuenta del destinatario. Las tarifas de paquetería y mensajería son aparte de los honorarios notariales. No ofrezco envíos de dinero.",

        // ── COMMUNITY HUBS ──
        hubs_h2:           "Ahorre en un Punto de Encuentro Comunitario",
        hubs_sub:          "Me reúno con usted en un lugar público de su vecindario, con cita previa, y usted paga menos.",
        hub_rate_tag:      "Tarifa comunitaria",
        hub_rate_unit:     "por acto notarial",
        hub_cmp_max:       "Máximo de Colorado",
        hub_cmp_travel:    "Desplazamiento",
        hubs_callout_body: "Un descuento real, ofrecido voluntariamente por debajo del máximo de Colorado, <strong>sin tarifa de desplazamiento</strong>.",
        hub_tienda_sub:    "East Colfax, Denver",
        hub_msu_sub:       "Biblioteca Auraria, en el centro",
        hub_dpl:           "Biblioteca Pública de Denver",
        hub_dpl_sub:       "Cualquier sucursal en Denver",
        hub_panel_label:   "Lugar seleccionado",
        hub_book:          "Agendar cita en un punto de encuentro",
        hub_directions:    "Cómo llegar",
        hub_desc_tienda:   "Mercado del barrio en East Colfax. Dígame a qué hora y ahí lo espero; solo traiga su documento sin firmar y una identificación vigente con foto.",
        hub_desc_msu:      "Biblioteca Auraria en el campus Auraria del centro — práctico para estudiantes, profesores y quien trabaje cerca del centro.",
        hub_desc_dpl:      "Cualquier sucursal de la Biblioteca Pública de Denver. Elija la más cercana y ahí lo espero, con cita previa.",
        hub_note:          "Son lugares públicos donde me reúno con clientes con cita previa; no tengo ninguna afiliación con ellos ni cuento con su respaldo.",

        // ── FOR BUSINESSES ──
        biz_kicker: "Para empresas y profesionales",
        biz_h2:     "Apoyo para bufetes de abogados y negocios locales",
        biz_sub:    "Separado de mis servicios para clientes particulares. Cada servicio tiene su propio sitio con todos los detalles y precios.",

        b2b_h3:    "Apoyo notarial para bufetes de abogados, compañías de títulos (title companies) y empleadores",
        b2b_intro: "Trabajo notarial subcontratado para compañías de títulos, bufetes de abogados, empleadores y otros profesionales de notaría, con precio por escrito y factura a nombre de su empresa.",
        b2b_s1:    "<strong>Visitas al centro de detención de ICE en Aurora:</strong> visito a sus clientes detenidos como su representante legal autorizado. $150 por visita (viaje, autorización y la primera hora en el lugar), $25 por cada 30 min adicionales; no se paga nada antes de la visita.",
        b2b_s2:    "<strong>Firmas de títulos y bienes raíces:</strong> un paquete de hasta 30 páginas por $125, con impresión, escaneos cifrados y entrega en FedEx/UPS.",
        b2b_s3:    "<strong>Trámites de apostilla:</strong> $85 por correo o $115 con recogida, hasta 3 documentos; las cuotas del Estado se cobran al costo.",
        b2b_s4:    "<strong>Testigos, inscripciones e I-9:</strong> testigo independiente $35&ndash;$50, inscripción en el registro del condado $35&ndash;$75, representante autorizado para el formulario I-9 $40&ndash;$55.",
        b2b_cta:   "Servicios para empresas",

        dev_h3:             "Sitios web bilingües para negocios locales",
        dev_intro:          "Diseño y construyo sitios web rápidos y accesibles en español y en inglés, desde cero. Sin plantillas.",
        dev_s1:             "<strong>Sitios a la medida:</strong> desde páginas sencillas de presentación hasta sitios completos para negocios y tiendas en línea.",
        dev_s2:             "<strong>Bilingües desde el inicio:</strong> llegue a más clientes con un sitio que funciona igual de bien en español que en inglés.",
        dev_s3:             "<strong>Herramientas para clínicas:</strong> formularios seguros de ingreso de pacientes y datos compatibles con FHIR, respaldados por mi título en Informática de la Salud.",
        dev_s4:             "<strong>Mantenimiento continuo:</strong> configuración de hosting, dominios, actualizaciones de seguridad y SEO básico.",
        dev_portfolio_note: "El portafolio incluye trabajo para Tienda Salvadoreña.",
        dev_cta:            "Portafolio y precios",

        // ── ABOUT ──
        about_h2:         "Con quién va a trabajar",
        about_p1:         "Servicios Quintana LLC soy yo, David Quintana. No hay centro de llamadas ni un equipo que lo pase de una persona a otra. La persona a quien le escribe es la misma que llega, prepara sus formularios o construye su sitio.",
        about_p2:         "Soy Notary Public comisionado en Colorado, traductor bilingüe nativo de español e inglés, y graduado de la licenciatura en Informática de la Salud (B.S.) de Metropolitan State University of Denver. También soy estudiante de posgrado en Colorado State University Global, donde curso un Certificado de Posgrado en Auditoría de Sistemas de Información (comencé en noviembre de 2026 y espero terminarlo a fines de 2027).",
        about_p3:         "Lo que guía mi trabajo es sencillo: las barreras del idioma y los trámites complicados nunca deberían impedir que alguien salga adelante.",
        about_trust_h3:   "Con lo que puede contar",
        about_photo_role: "Servicios Notariales · DMV · Traducción · Web",
        trust_1:          "<strong>Totalmente bilingüe:</strong> español e inglés a nivel nativo, sin necesidad de intérprete.",
        trust_2:          "<strong>Precios transparentes:</strong> sin cargos ocultos. Todo costo se informa y se acuerda por escrito antes de su cita.",
        trust_3:          "<strong>La comunidad primero:</strong> notarizaciones con descuento en Puntos de Encuentro Comunitarios de Denver.",
        trust_5:          "<strong>Comisionado y asegurado:</strong> Soy Notary Public comisionado en Colorado (ID 20254044224). Servicios Quintana LLC tiene seguro con The Hartford, con responsabilidad civil general, cobertura por filtración de datos y responsabilidad profesional (errores y omisiones) para mis servicios notariales, de traducción y de desarrollo web. Certificado de seguro disponible a petición.",
        trust_4:          "<strong>Negocio local:</strong> al servicio del área metropolitana de Denver desde 2026.",

        // ── FAQ ──
        // ── WEDDING OFFICIANT REFERRAL ──
        wed_kicker: "Recomendación personal",
        wed_h2: "¿Se van a casar? Conozcan a Gonzalo Rosas, el ministro que ofició mi boda.",
        wed_intro: "Gonzalo Rosas es mi amigo, también es Notary Public y trabaja conmigo, y es ministro de bodas ordenado. Primero se toma el tiempo de conocerlos, para que la ceremonia hable de ustedes dos.",
        wed_more: "Vea lo que ofrece",
        wed_s1: "<strong>Su historia:</strong> les pregunta cómo se conocieron y de dónde viene cada uno",
        wed_s2: "<strong>Palabras personales:</strong> una ceremonia cálida, escrita sobre ustedes como pareja",
        wed_s3: "<strong>Sus creencias:</strong> con una oración si la desean, o sin ella",
        wed_s4: "<strong>Su idioma:</strong> español, inglés o los dos en una misma ceremonia",
        wed_s5: "<strong>Todas las parejas:</strong> todas son bienvenidas, incluidas las parejas LGBTQ+",
        wed_s6: "<strong>Texas y Colorado:</strong> ha oficiado bodas en los dos estados",
        wed_quote: "“Nuestras familias todavía hablan de lo hermosas que fueron sus palabras. En mi familia se habla español e inglés, así que hizo la ceremonia en los dos idiomas.”",
        wed_quote_by: "David Quintana",
        wed_cta: "<a class=\"btn wedding-btn\" href=\"sms:+19565281086?&amp;body=Hola%20Gonzalo%2C%20David%20Quintana%20nos%20recomend%C3%B3.%20Nos%20vamos%20a%20casar%20y%20queremos%20preguntarle%20sobre%20nuestra%20ceremonia.\"><i class=\"fas fa-comment-dots\" aria-hidden=\"true\"></i> Escribirle a Gonzalo</a><a class=\"btn wedding-btn-alt\" href=\"tel:+19565281086\"><i class=\"fas fa-phone\" aria-hidden=\"true\"></i> Llamar al (956) 528-1086</a>",
        wed_note: "Esta es una recomendación. Él trabaja de forma independiente y las ceremonias de boda no son un servicio de Servicios Quintana. Ustedes se comunican, planean, reservan y pagan directamente con él.",
        a11y_wed_list: "Lo que ofrece",

        faq_h2:  "Preguntas frecuentes",
        faq_sub: "Respuestas claras sobre áreas, idiomas, precios y lo que puedo y no puedo hacer.",
        faq_q1:  "¿En qué áreas ofrece servicio?",
        faq_a1:  "Atiendo principalmente el área metropolitana de Denver, Colorado: Denver, Aurora, Lakewood, Englewood, Commerce City, Westminster y áreas cercanas. Los servicios notariales móviles llegan más allá de esta área con una tarifa de desplazamiento adicional. También me reúno con clientes, con cita previa, en Puntos de Encuentro Comunitarios (Tienda Salvadoreña, la Biblioteca Auraria de MSU Denver y cualquier sucursal de la Biblioteca Pública de Denver), donde la notarización cuesta $10 por acto sin tarifa de desplazamiento. Son lugares públicos donde me reúno con clientes; no tengo ninguna afiliación con ellos ni cuento con su respaldo.",
        faq_q2:  "¿Ofrece servicios en español?",
        faq_a2:  "Sí, todos los servicios son completamente bilingües en inglés y español. Hablo ambos idiomas a nivel nativo y puedo ayudarle con consultas bilingües, traducciones certificadas y acompañamiento bilingüe a citas en oficinas de gobierno.",
        faq_q3:  "¿Qué servicios notariales ofrece?",
        faq_a3:  "Quintana Notary &amp; Signing ofrece notarizaciones estándar (reconocimientos de firma, juramentos, certificación de copias), trámite de apostillas para documentos internacionales a través de la Secretaría de Estado de Colorado, firmas de préstamos hipotecarios, verificación de empleo I-9 y acompañamiento personalizado para trámites de pasaporte de EE. UU.",
        faq_q4:  "¿Puede ayudar con transferencias de título de vehículos de otros estados?",
        faq_a4:  "Sí. A través de la marca Ayuda DMV, me encargo de transferencias de título de otros estados, trámites en persona en el DMV como su representante, y preparación de documentos para transferencias de título entre particulares y contratos de compraventa en Colorado.",
        faq_q5:  "¿Es abogado? ¿Puede dar asesoría legal?",
        faq_a5:  "No. No soy abogado licenciado para ejercer el derecho en el estado de Colorado y no puedo dar asesoría legal ni aceptar honorarios por asesoría legal. No soy consultor de inmigración ni experto en asuntos de inmigración. Si sospecha de fraude, puede comunicarse con la oficina del Fiscal General de Colorado o con la Corte Suprema de Colorado. Solo ofrezco servicios administrativos, notariales, de traducción y de trámites. (C.R.S. § 24-21-525)",
        faq_q6:  "¿Qué métodos de pago acepta?",
        faq_a6:  "Acepto efectivo, Venmo, Zelle, transferencia bancaria (ACH) y tarjeta de crédito o débito. Los pagos con tarjeta de crédito tienen un recargo de procesamiento del 2%; las tarjetas de débito no tienen recargo; no hay recargo por efectivo, Venmo, Zelle ni transferencia bancaria. Aviso requerido por Colorado: Para cubrir el costo de procesar una transacción con tarjeta de crédito o de cargo, y conforme a la sección 5-2-212 de los Estatutos Revisados de Colorado, un vendedor o arrendador puede imponer un recargo de procesamiento por un monto que no exceda el 2% del pago total realizado por bienes o servicios comprados o arrendados con tarjeta de crédito o de cargo. Un vendedor o arrendador no impondrá un recargo de procesamiento a los pagos realizados en efectivo, con cheque o con tarjeta de débito, ni al canje de una tarjeta de regalo. Se requiere pago por adelantado para confirmar citas (las visitas al centro de ICE se pagan después de la visita). Si cancela o cambia su cita con 24 horas o más de aviso, lo que pagó queda como saldo a favor en su cuenta (no vence); con menos aviso o si no se presenta, me quedo con el depósito que aparece en su factura y el resto es saldo a favor; si yo cancelo, le devuelvo todo. Siempre recibirá una cotización exacta por escrito antes de que su cita sea confirmada.",
        faq_q7:  "¿Puede enviar mi paquete por mí?",
        faq_a7:  "Sí, dentro de EE. UU. o al extranjero. El Servicio completo de envío dentro de EE. UU. cuesta $25 + costo de envío, y el Servicio completo de envío internacional cuesta $35 + costo de envío. La caja y los materiales de empaque los pone usted y no están incluidos: usted trae la caja abierta, yo reviso lo que va adentro, usted confirma lo que lleva y yo la cierro. Luego lleno los formularios de aduana (en envíos internacionales), comparo empresas de envío para conseguir la etiqueta al mejor precio, compro e imprimo la etiqueta, lo llevo a la paquetería y le mando un enlace de rastreo. El costo de envío se cobra exactamente a lo que me cuesta. Solo con cita previa. Solo manejo paquetes y documentos; no hago envíos de dinero.",
        faq_q8:  "¿Qué necesito traer?",
        faq_a8:  "Sus artículos en una caja abierta (necesito ver lo que va adentro, y usted confirma lo que lleva), y los datos del destinatario: nombre completo, número de teléfono, dirección completa con un punto de referencia y su número de identificación (por ejemplo, DUI en El Salvador, DPI en Guatemala, DNI en Honduras, Cédula en Venezuela). Para darle un precio exacto antes de venir, mándeme el peso con todo adentro (con una báscula de baño, pésese sin la caja, luego cargando la caja, y reste: 160 lb − 148 lb = 12 lb) y las medidas de la caja cerrada: largo × ancho × alto, en pulgadas, redondeando hacia arriba. Las paqueterías cobran también por el tamaño de la caja, no solo por el peso.",
        faq_q9:  "¿Usted paga los impuestos de aduana?",
        faq_a9:  "No. Cada país fija sus propios impuestos, y es posible que el destinatario tenga que pagarlos al recibir el paquete. No soy responsable de retenciones en aduana, impuestos ni tiempos de entrega fijados por la empresa de transporte y el país de destino.",
        faq_q10: "¿Puede mandar por paquetería mis documentos notariados o apostillados al extranjero?",
        faq_a10: "Sí. Dentro de EE. UU., la paquetería de documentos tiene una tarifa fija de $25 por sobre. Al extranjero, es un cargo de manejo de $25 por sobre más la etiqueta de paquetería al costo exacto, a cualquier país, con empaque, formularios de aduana y número de seguimiento incluidos. También ofrezco servicio express y mensajería local en el área metropolitana de Denver. El trámite de apostilla se cobra aparte, desde $85. Solo manejo documentos y paquetes; no hago envíos de dinero. Vea las tarifas en la sección de Paquetería para Documentos.",
        guides_h2: "Guías gratis de apostilla",
        guides_sub: "Sepa qué necesita su documento antes de pagarle a nadie. En español y en inglés.",
        guide1_h3: "¿Qué países aceptan la apostilla?",
        guide1_p: "Los 129 países, con los de habla hispana primero y un buscador para encontrar el suyo.",
        guide1_cta: "<a class=\"btn btn-primary btn-card\" href=\"/es/paises-apostilla/\">Ver la lista de países <i class=\"fas fa-arrow-right\" aria-hidden=\"true\"></i></a>",
        guide2_h3: "¿Su país no está en la lista? Pasos de legalización",
        guide2_p: "Paso a paso para los países que no aceptan la apostilla, con notas para Cuba, Haití, Egipto, Nigeria, los Emiratos Árabes Unidos, Catar, Kenia y más.",
        guide2_cta: "<a class=\"btn btn-secondary btn-card\" href=\"/es/legalizacion/\">Ver la guía de legalización <i class=\"fas fa-arrow-right\" aria-hidden=\"true\"></i></a>",
        footer_guides_h: "Guías Gratis",
        footer_guide1: "<a href=\"/es/paises-apostilla/\"><i class=\"fas fa-earth-americas\" aria-hidden=\"true\"></i> Países que aceptan la apostilla</a>",
        footer_guide2: "<a href=\"/es/legalizacion/\"><i class=\"fas fa-building-columns\" aria-hidden=\"true\"></i> Guía de legalización</a>",
        faq_q11: "¿Mi país acepta la apostilla?",
        faq_a11: "Revise la lista gratis de los 129 países que aceptan la apostilla: <a href=\"/es/paises-apostilla/\">Países que aceptan la apostilla</a>. Si su país no está, su documento necesita legalización: <a href=\"/es/legalizacion/\">vea los pasos de la legalización</a>. Llámeme o escríbame y le confirmo qué necesita su documento.",

        // ── CONTACT ──
        contact_h2:     "Dígame qué necesita",
        contact_p:      "Llame, escriba o mande un correo, en español o en inglés. Solo con cita previa, y tendrá su precio completo por escrito antes de la cita.",
        contact_office: "Oficina: 5128 E Colfax Ave, Denver, CO 80220 (con cita previa)",

        // ── FOOTER ──
        footer_tagline:       "Servicios bilingües · Enfocados en la comunidad · Negocio local de Colorado",
        footer_hq_h5:         "Sede y Agente Registrado",
        footer_contact_h5:    "Contacto",
        footer_brands_nav_h5: "Mis Marcas",
        footer_insured:       "<strong>Comisionado y asegurado.</strong> N.º de comisión notarial de Colorado 20254044224 · Asegurado con The Hartford: responsabilidad civil general, filtración de datos y responsabilidad profesional (errores y omisiones) para servicios notariales, de traducción y web · Certificado de seguro disponible a petición.",
        footer_statutory_en:  "<strong>Important Notice:</strong> I am not an attorney licensed to practice law in the state of Colorado and I may not give legal advice or accept fees for legal advice. I am not an immigration consultant, nor am I an expert on immigration matters. If you suspect fraud, you may contact the Colorado attorney general’s office or the Colorado supreme court. I provide administrative, translation, and notarial services only. (C.R.S. § 24-21-525)",
        footer_statutory_es:  "<strong>Aviso Importante:</strong> No soy abogado licenciado para ejercer el derecho en el estado de Colorado y no puedo dar asesoría legal ni aceptar honorarios por asesoría legal. No soy consultor de inmigración ni experto en asuntos de inmigración. Si sospecha de fraude, puede comunicarse con la oficina del Fiscal General de Colorado o con la Corte Suprema de Colorado. Solo ofrezco servicios administrativos, de traducción y notariales. (C.R.S. § 24-21-525)",

        footer_rights: "Todos los derechos reservados.",
        footer_tradenames: "“Quintana Notary &amp; Signing”, “Quintana Notary Support (B2B)”, “Ayuda DMV” y “David Quintana Dev” son nombres comerciales registrados que opera Servicios Quintana LLC, una compañía de responsabilidad limitada de Colorado. Sin afiliación con ninguna agencia del gobierno.",

        // ── SCREEN-READER LABELS & IMAGE DESCRIPTIONS ──
        a11y_legal:       "Aviso legal",
        a11y_mainnav:     "Navegación principal",
        a11y_home:        "Servicios Quintana LLC — Inicio",
        a11y_menu:        "Abrir el menú de navegación",
        a11y_promises:    "Con lo que puede contar",
        a11y_about:       "Sobre David Quintana",
        a11y_call_david:  "Llame o escriba a David al 303-500-4122",
        a11y_notary_list: "Servicios notariales",
        a11y_notary_link: "Servicios notariales y de pasaporte — sitio web de Quintana Notary &amp; Signing",
        a11y_dmv_list:    "Servicios del DMV",
        a11y_dmv_link:    "Servicios del DMV — sitio web de Ayuda DMV",
        a11y_trans_list:  "Documentos que traduzco",
        a11y_trans_link:  "Pedir una cotización de traducción certificada",
        a11y_rate_cmp:    "Comparación de tarifas",
        a11y_hub_choose:  "Elija un Punto de Encuentro Comunitario",
        a11y_biz_list:    "Servicios para empresas",
        a11y_biz_link:    "Servicios para empresas — sitio web de Quintana Notary Support",
        a11y_dev_list:    "Servicios de desarrollo web",
        a11y_dev_link:    "Portafolio y precios web — sitio web de David Quintana Dev",
        a11y_call_sq:     "Llame o escriba a Servicios Quintana LLC al 303-500-4122",
        a11y_footer:      "Servicios Quintana LLC — Contacto e información legal",
        a11y_call_footer: "Llame a Servicios Quintana LLC al 303-500-4122",
        a11y_email:       "Enviar un correo a Servicios Quintana LLC",
        a11y_brands:      "Sitios web de mis marcas",
        a11y_v_notary:    "Visitar el sitio web de Quintana Notary &amp; Signing",
        a11y_v_dmv:       "Visitar el sitio web de Ayuda DMV",
        a11y_v_b2b:       "Visitar los servicios para empresas de Quintana Notary Support",
        a11y_v_dev:       "Visitar el sitio web de David Quintana Dev",
        a11y_statutory:   "Aviso legal obligatorio",
        a11y_legalinfo:   "Información legal",
        a11y_top:         "Volver al inicio de la página",
        alt_hero:         "David Quintana, dueño de Servicios Quintana LLC",
        alt_about:        "David Quintana, dueño de Servicios Quintana LLC, sonriendo, con lentes y camisa azul marino estampada",
        alt_logo:         "Servicios Quintana LLC — Multiservicios · Comunidad · Innovación · Confianza",

        // ── MISC ──
        lang_btn:    "English",
        back_to_top: "Volver arriba"
    }
};

/* ══════════════════════════════════════════════════════════
   DOM READY
══════════════════════════════════════════════════════════ */
document.addEventListener('DOMContentLoaded', () => {

    /* ── CARD VISIBILITY ─────────────────────────────────── */
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('reveal');
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.1 });

    document.querySelectorAll('.card').forEach(card => {
        const rect = card.getBoundingClientRect();
        if (rect.top < window.innerHeight) {
            card.classList.add('reveal');
        } else {
            observer.observe(card);
        }
    });

    /* ── LIGHT / DARK TOGGLE ─────────────────────────────── */
    const themeBtn = document.getElementById('theme-toggle');
    const themeMeta = document.querySelector('meta[name="theme-color"]');
    const themeLabel = () => {
        const light = document.documentElement.getAttribute('data-theme') === 'light';
        const es = document.documentElement.getAttribute('lang') === 'es';
        return light ? (es ? 'Cambiar a modo oscuro' : 'Switch to dark mode')
                     : (es ? 'Cambiar a modo claro' : 'Switch to light mode');
    };
    const applyTheme = (mode, save) => {
        document.documentElement.setAttribute('data-theme', mode);
        if (themeMeta) themeMeta.setAttribute('content', mode === 'light' ? '#ffffff' : '#0b1120');
        if (themeBtn) { themeBtn.setAttribute('aria-label', themeLabel()); themeBtn.title = themeLabel(); }
        if (save) { try { localStorage.setItem('sqTheme', mode); } catch (e) {} }
    };
    applyTheme(document.documentElement.getAttribute('data-theme') || 'light', false);
    if (themeBtn) {
        themeBtn.addEventListener('click', () => {
            applyTheme(document.documentElement.getAttribute('data-theme') === 'light' ? 'dark' : 'light', true);
        });
    }

    /* ── LANGUAGE TOGGLE ─────────────────────────────────── */
    // Language: a choice made with the button wins; otherwise follow the
    // visitor's device (Spanish phone or browser -> Spanish, anything else -> English).
    // The Spanish page lives at /es/ (a real, indexable URL); English at /.
    const onEsPage = document.documentElement.getAttribute('lang') === 'es';
    let currentLang = '';
    try { currentLang = localStorage.getItem('sqLang') || ''; } catch (e) {}
    if (currentLang !== 'en' && currentLang !== 'es') {
        if (onEsPage) {
            currentLang = 'es';
        } else {
            const deviceLang = (navigator.languages && navigator.languages[0]) || navigator.language || '';
            currentLang = /^es\b/i.test(deviceLang) ? 'es' : 'en';
        }
    }

    // Keep the address bar on the URL that matches the language on screen,
    // so a shared link opens in the same language. Text swaps in place; no redirect.
    // Before the address changes, pin relative file links (PDFs, lazy images) to
    // full URLs; otherwise they would resolve against the new folder (/es/) and break.
    let linksPinned = false;
    const pinRelativeLinks = () => {
        if (linksPinned) return;
        linksPinned = true;
        const isRel = (v) => v && !/^(?:[a-z][a-z0-9+.-]*:|\/\/|\/|#)/i.test(v);
        document.querySelectorAll('[src],[href],[data-href-en],[data-href-es]').forEach(el => {
            ['src', 'href', 'data-href-en', 'data-href-es'].forEach(attr => {
                const v = el.getAttribute(attr);
                if (isRel(v)) el.setAttribute(attr, new URL(v, document.baseURI).href);
            });
        });
    };
    const syncUrl = (lang) => {
        if (!window.history || !history.replaceState || location.protocol === 'file:') return;
        const path = location.pathname;
        const isEs = /\/es\/(index\.html)?$/.test(path);
        let next = null;
        if (lang === 'es' && !isEs) next = path.replace(/\/(index\.html)?$/, '/') + 'es/';
        if (lang === 'en' && isEs)  next = path.replace(/es\/(index\.html)?$/, '');
        if (next) { pinRelativeLinks(); try { history.replaceState(null, '', next + location.search + location.hash); } catch (e) {} }
    };

    const langBtn = document.createElement('button');
    langBtn.id = 'lang-toggle';
    langBtn.setAttribute('aria-label', 'Toggle language / Cambiar idioma');
    langBtn.textContent = currentLang === 'en' ? 'Español' : 'English';

    const navContainer = document.querySelector('.nav-container');
    const mobileToggleBtn = navContainer ? navContainer.querySelector('.mobile-toggle') : null;
    if (navContainer) {
        if (mobileToggleBtn) {
            navContainer.insertBefore(langBtn, mobileToggleBtn);
        } else {
            navContainer.appendChild(langBtn);
        }
    }

    // Floating language switch — stays on screen while scrolling
    const floatLang = document.createElement('button');
    floatLang.type = 'button';
    floatLang.id = 'float-lang';
    floatLang.innerHTML = '<span class="float-lang-globe" aria-hidden="true"></span>' +
        '<span class="float-lang-opt" data-lang="en">EN</span>' +
        '<span class="float-lang-opt" data-lang="es">ES</span>' +
        '<span class="float-lang-label"></span>';
    document.body.appendChild(floatLang);
    const syncFloatLang = (lang) => {
        floatLang.querySelectorAll('.float-lang-opt').forEach(o =>
            o.classList.toggle('is-active', o.dataset.lang === lang));
        floatLang.querySelector('.float-lang-label').textContent = lang === 'en' ? 'Español' : 'English';
        floatLang.setAttribute('aria-label', lang === 'en'
            ? 'Cambiar a Español / Switch to Spanish'
            : 'Switch to English / Cambiar a Inglés');
        floatLang.title = floatLang.getAttribute('aria-label');
    };

    /**
     * updateContent — applies the given language to all [data-i18n] elements.
     */
    const updateContent = (lang) => {
        const t = translations[lang];
        if (!t) return;

        document.querySelectorAll('[data-i18n]').forEach(el => {
            const key   = el.getAttribute('data-i18n');
            const value = t[key];
            if (value === undefined) return;

            if (el.classList.contains('card-link')) {
                Array.from(el.childNodes).forEach(node => {
                    if (node.nodeType === Node.TEXT_NODE) el.removeChild(node);
                });
                el.insertBefore(document.createTextNode(value + ' '), el.firstChild);
            } else if (el.tagName === 'BUTTON' && el.id !== 'lang-toggle') {
                Array.from(el.childNodes).forEach(node => {
                    if (node.nodeType === Node.TEXT_NODE) el.removeChild(node);
                });
                el.insertBefore(document.createTextNode(value), el.firstChild);
            } else {
                el.innerHTML = value;
            }
        });

        // Screen-reader labels and image descriptions
        document.querySelectorAll('[data-i18n-aria]').forEach(el => {
            const v = t[el.getAttribute('data-i18n-aria')];
            if (v !== undefined) el.setAttribute('aria-label', v.replace(/&amp;/g, '&'));
        });
        document.querySelectorAll('[data-i18n-alt]').forEach(el => {
            const v = t[el.getAttribute('data-i18n-alt')];
            if (v !== undefined) el.setAttribute('alt', v.replace(/&amp;/g, '&'));
        });

        // Update hero-es button aria-label
        const heroEsBtn = document.getElementById('hero-es-btn');
        if (heroEsBtn) {
            heroEsBtn.setAttribute('aria-label',
                lang === 'en'
                    ? 'Switch to Spanish / Cambiar a Español'
                    : 'Switch to English / Cambiar a Inglés'
            );
        }

        langBtn.textContent = t['lang_btn'] || (lang === 'en' ? 'Español' : 'English');
        document.documentElement.lang = lang;

        // Update <html> lang for screen readers and AI parsers
        document.documentElement.setAttribute('lang', lang);

        if (t.meta_title) document.title = t.meta_title.replace(/&amp;/g, '&');
        const metaDesc = document.querySelector('meta[name="description"]');
        if (metaDesc && t.meta_desc) metaDesc.setAttribute('content', t.meta_desc);
        syncUrl(lang);

        syncFloatLang(lang);
        document.dispatchEvent(new CustomEvent('sq:lang', { detail: lang }));
        if (themeBtn) { themeBtn.setAttribute('aria-label', themeLabel()); themeBtn.title = themeLabel(); }
    };

    // Main language toggle (nav) + floating toggle share one handler
    // Keeps the reader exactly where they were: remember which element sits
    // just under the sticky nav, swap the language, then put that element back
    // at the same spot (Spanish text is longer, so the page height changes).
    const toggleLang = (e) => {
        if (e) e.preventDefault();
        const nav = document.querySelector('.navbar');
        const probeY = (nav ? nav.getBoundingClientRect().bottom : 0) + 12;
        let anchor = document.elementFromPoint(window.innerWidth / 2, probeY);
        if (anchor && (anchor.closest('#float-lang') || anchor === document.body || anchor === document.documentElement)) anchor = null;
        const anchorTop = anchor ? anchor.getBoundingClientRect().top : 0;
        const startY = window.scrollY;
        const html = document.documentElement;
        const prevBehavior = html.style.scrollBehavior;
        html.style.scrollBehavior = 'auto';          // no smooth-scroll animation on restore
        html.style.overflowAnchor = 'none';          // we handle anchoring ourselves

        currentLang = currentLang === 'en' ? 'es' : 'en';
        try { localStorage.setItem('sqLang', currentLang); } catch (e) {}
        updateContent(currentLang);

        const restore = () => {
            if (anchor && anchor.isConnected) {
                window.scrollTo(0, window.scrollY + (anchor.getBoundingClientRect().top - anchorTop));
            } else {
                window.scrollTo(0, startY);
            }
        };
        restore();
        requestAnimationFrame(() => {
            restore();
            html.style.scrollBehavior = prevBehavior;
            html.style.overflowAnchor = '';
        });
    };
    langBtn.addEventListener('click', toggleLang);
    floatLang.addEventListener('click', toggleLang);

    // Hero "¿Prefiere español? / Prefer English?" link — switches language in place
    const heroEsBtn = document.getElementById('hero-es-btn');
    if (heroEsBtn) heroEsBtn.addEventListener('click', toggleLang);

    /* ── COMMUNITY HUB LOCATOR ───────────────────────────── */
    const hubData = {
        tienda: { name: { en: 'Tienda Salvadoreña', es: 'Tienda Salvadoreña' },
                  q: 'Tienda Salvadore%C3%B1a East Colfax Denver' },
        msu:    { name: { en: 'MSU Denver · Auraria Library', es: 'MSU Denver · Biblioteca Auraria' },
                  q: 'Auraria Library Denver' },
        dpl:    { name: { en: 'Denver Public Library', es: 'Biblioteca Pública de Denver' },
                  q: 'Denver Public Library' }
    };
    const hubTabs  = Array.from(document.querySelectorAll('.hub-tab'));
    const hubPanel = document.getElementById('hubpanel');
    let activeHub  = 'tienda';
    const renderHub = () => {
        if (!hubPanel) return;
        const lang = document.documentElement.getAttribute('lang') === 'es' ? 'es' : 'en';
        const h = hubData[activeHub];
        const title = document.getElementById('hub-panel-title');
        const desc  = document.getElementById('hub-panel-desc');
        const map   = document.getElementById('hub-map-link');
        if (title) title.textContent = h.name[lang];
        if (desc)  desc.textContent  = (translations[lang] || translations.en)['hub_desc_' + activeHub];
        if (map)   map.href = 'https://www.google.com/maps/search/?api=1&query=' + h.q.replace(/ /g, '+');
        hubPanel.setAttribute('aria-labelledby', 'hubtab-' + activeHub);
    };
    const selectHub = (tab, focus) => {
        activeHub = tab.dataset.hub;
        hubTabs.forEach(t => {
            const on = t === tab;
            t.setAttribute('aria-selected', String(on));
            t.tabIndex = on ? 0 : -1;
        });
        if (focus) tab.focus();
        if (hubPanel) {
            hubPanel.classList.remove('hub-panel--swap');
            void hubPanel.offsetWidth; // restart the fade
            hubPanel.classList.add('hub-panel--swap');
        }
        renderHub();
    };
    hubTabs.forEach((tab, i) => {
        tab.addEventListener('click', () => selectHub(tab, false));
        tab.addEventListener('keydown', (e) => {
            let next = null;
            if (e.key === 'ArrowRight' || e.key === 'ArrowDown') next = hubTabs[(i + 1) % hubTabs.length];
            if (e.key === 'ArrowLeft'  || e.key === 'ArrowUp')   next = hubTabs[(i - 1 + hubTabs.length) % hubTabs.length];
            if (e.key === 'Home') next = hubTabs[0];
            if (e.key === 'End')  next = hubTabs[hubTabs.length - 1];
            if (next) { e.preventDefault(); selectHub(next, true); }
        });
    });
    document.addEventListener('sq:lang', renderHub);
    // Pills in the stats banner open the matching hub
    document.querySelectorAll('.hub-pill').forEach((pill, i) => {
        pill.addEventListener('click', () => { if (hubTabs[i]) selectHub(hubTabs[i], false); });
    });

    /* ── SHIPPING GUIDE: link the PDF in the current language ── */
    // Main button = guide in the page's language; small link = the other language.
    const shipGuides = [document.getElementById('ship-guide-link'), document.getElementById('ship-guide-alt-link')].filter(Boolean);
    if (shipGuides.length) {
        document.addEventListener('sq:lang', (e) => {
            shipGuides.forEach(link => {
                const href = link.getAttribute(e.detail === 'es' ? 'data-href-es' : 'data-href-en');
                if (href) {
                    link.setAttribute('href', href);
                    link.setAttribute('hreflang', /-ES\.pdf$/.test(href) ? 'es' : 'en');
                }
            });
        });
    }

    // Apply saved/default language on load
    updateContent(currentLang);

    /* ── SMOOTH SCROLL ───────────────────────────────────── */
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                window.scrollTo({ top: target.offsetTop - 80, behavior: 'smooth' });
            }
        });
    });

    /* ── BACK TO TOP ─────────────────────────────────────── */
    const backToTop = document.getElementById('back-to-top');
    if (backToTop) {
        window.addEventListener('scroll', () => {
            backToTop.classList.toggle('visible', window.scrollY > 400);
        }, { passive: true });

        backToTop.addEventListener('click', () => {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

    /* ── FLOATING BUTTONS STEP ASIDE WHILE SCROLLING ─────── */
    // The EN/ES pill and Back to Top fade out while the page moves so they
    // never sit on top of what the visitor is reading; they return on pause.
    let scrollIdle;
    window.addEventListener('scroll', () => {
        document.body.classList.add('is-scrolling');
        clearTimeout(scrollIdle);
        scrollIdle = setTimeout(() => document.body.classList.remove('is-scrolling'), 650);
    }, { passive: true });

    /* ── DYNAMIC YEAR ────────────────────────────────────── */
    const yr = document.getElementById('year');
    if (yr) yr.textContent = new Date().getFullYear();

    /* ── MOBILE NAV TOGGLE ───────────────────────────────── */
    const mobileToggle = document.querySelector('.mobile-toggle');
    const navLinks     = document.querySelector('.nav-links');
    if (mobileToggle && navLinks) {
        mobileToggle.addEventListener('click', () => {
            const isOpen = navLinks.classList.contains('open');
            navLinks.classList.toggle('open', !isOpen);
            mobileToggle.setAttribute('aria-expanded', String(!isOpen));
        });

        navLinks.querySelectorAll('a').forEach(link => {
            link.addEventListener('click', () => {
                navLinks.classList.remove('open');
                mobileToggle.setAttribute('aria-expanded', 'false');
            });
        });
    }

    /* ── FAQ KEYBOARD ACCESSIBILITY ─────────────────────── */
    // Native <details> handles click; ensure Enter key works on summaries
    document.querySelectorAll('.faq-question').forEach(summary => {
        summary.addEventListener('keydown', (e) => {
            if (e.key === 'Enter' || e.key === ' ') {
                e.preventDefault();
                summary.closest('details').toggleAttribute('open');
            }
        });
    });

    /* ── REDUCED MOTION ──────────────────────────────────── */
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
        document.querySelectorAll('.card').forEach(c => {
            c.style.transition = 'none';
            c.style.animation  = 'none';
        });
    }

    /* ── CONSOLE BRANDING ────────────────────────────────── */
    console.log('%c🟠 SERVICIOS QUINTANA LLC', 'font-size:18px;font-weight:bold;color:#f97316;');
    console.log('%c Colorado Notary · DMV · Translation · Shipping · Web', 'font-size:12px;color:#fbbf24;');
    console.log('%c Bilingual · Community Focused · Locally Owned', 'font-size:11px;color:#94a3b8;');
});
