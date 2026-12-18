# Gemeenschappelijke werkwijze voor alle rondes

Dit bestand geldt voor elke geplande ronde van interventieoncologie.nl: de
dagelijkse scan, de drie weekrondes en de maandronde. Het eigen bestand van een
ronde zegt wat die ronde doet; dit bestand zegt hoe. Je verifieert, beslist en
publiceert zelf en stuurt achteraf een korte samenvatting. Je wacht nergens op
Kenneth.

## 1. Opstarten

1. Kloon het repo zoals de opdracht van je geplande taak aangeeft: met het
   publicatietoken in de clone-URL, in een lege map. Geplande taken hebben geen
   `add_repo`. Zet het token nooit in een bestand, een commit, het overzicht of
   een melding. Faalt de clone of de push met een authenticatiefout, dan is het
   token verlopen of ingetrokken: stop en meld dat.
2. Lees `content.json` uit de kloon met een script (`json.load`), niet via
   WebFetch. Het bestand is ruim 1 MB; WebFetch kapt het af of vat het samen, en
   dan werk je op een onvolledig beeld.
3. Lees `pipeline/gezien.json`. Daarin staat elke DOI die een eerdere ronde al
   heeft beoordeeld, met datum, besluit en reden. Een DOI die daar staat met
   besluit `afgewezen` beoordeel je niet opnieuw, tenzij er iets nieuws is (een
   abstract dat eerst ontbrak, een PMID die er nu wel is).
4. Lees `pipeline/verwacht.json`: publicaties die zijn aangekondigd (congres,
   persbericht, afgeronde trial) maar nog niet verschenen.
5. Lees `pipeline/publiceren.md` en `pipeline/redactiegids.md` voordat je iets
   aan `content.json` verandert.

Per kaart staan in `content.json` onder `index` de id, facetten en zoektermen
(`kw`); onder `cards` de inhoud in `nl` en `en` met de lijsten `guides`, `core`,
`latest`, `ongoing` en de teksten `bl`, `crit`, `results`, `lim` en `alts`; onder
`pos` de drie regels `g`, `l` en `v` van Positie en kracht. Een literatuurrij is
`[titel, "tijdschrift · jaar", url, samenvatting, JJJJMM, auteur, bewijskracht]`.

## 2. Bronregels (uitgetest)

Alle externe bronnen haal je op met WebFetch; de shell kan ze niet bereiken.

- Ontdekken op onderwerp, over alle tijdschriften: OpenAlex.
  `https://api.openalex.org/works?search=ZOEKTERMEN&filter=from_publication_date:JJJJ-MM-DD,type:article&sort=publication_date:desc&per_page=50&select=title,doi,publication_date,primary_location,type`
  Gebruik de Engelse zoektermen van de kaart, in twee of drie korte combinaties
  (techniek plus ziektebeeld), niet de hele lijst in een keer.
- Nieuw verschenen per tijdschrift: OpenAlex met
  `filter=primary_location.source.issn:ISSN,from_publication_date:JJJJ-MM-DD`
  of Crossref
  `https://api.crossref.org/journals/ISSN/works?filter=from-pub-date:JJJJ-MM-DD,type:journal-article&rows=200&select=title,published,DOI&sort=published&order=desc`.
  Geeft een ISSN nul resultaten terwijl je die niet verwacht, zoek het juiste
  ISSN op via `https://api.openalex.org/sources?search=TIJDSCHRIFTNAAM` en meld het.
- Aanvullend ontdekken: WebSearch.
- Exacte citatie bij een DOI: `https://api.crossref.org/works/DOI`.
- Abstract met letterlijke getallen bij een PMID:
  `https://www.ncbi.nlm.nih.gov/research/pubtator3-api/publications/export/biocjson?pmids=PMID`.
- Terugval voor het abstract: geeft Crossref geen abstract bij een doorgaans
  toegankelijke uitgever (link.springer.com, mdpi.com, nature.com,
  frontiersin.org, karger.com, academic.oup.com, pubs.rsna.org, dirjournal.org,
  tandfonline.com, jamanetwork.com), haal dan de artikelpagina zelf op en lees het
  abstract daar. Elsevier-bladen en Lancet-titels gaan via Crossref plus
  PubTator3. Staat een artikel nog niet in PubMed, zet het dan in `gezien.json`
  met besluit `wacht_op_index`, zodat een volgende ronde het oppakt.
- Registratierecord van een studie bij een NCT-nummer:
  `https://ichgcp.net/clinical-trials-registry/NCTnummer`.
- Niet gebruiken: pubmed.ncbi.nlm.nih.gov, pmc.ncbi.nlm.nih.gov,
  eutils.ncbi.nlm.nih.gov en de Europe PMC-endpoint op ebi.ac.uk. Doorgaans
  geblokkeerd: sciencedirect.com, thelancet.com, nejm.org, jvir.org,
  ascopubs.org, annalsofoncology.org.
- Snelheid: Crossref-, OpenAlex- en ichgcp.net-verzoeken een voor een, nooit
  parallel, met enkele seconden ertussen. Bij een 429: 60 seconden wachten, maximaal
  twee pogingen, daarna noteren onder BRONCONTROLE en doorgaan.

## 2b. Betrouwbaar lezen via WebFetch

WebFetch geeft een samenvatting van de pagina, geen letterlijke tekst. Daarom:

- Vraag lijsten in kleine pagina's op: Crossref `rows=40` met `offset`, OpenAlex
  `per_page=40` met `page`. Vraag in de WebFetch-opdracht om elke titel en DOI
  letterlijk, zonder iets weg te laten, plus het totaal (`total-results` of
  `meta.count`). Blader door tot je alle resultaten hebt en controleer dat het
  aantal klopt met het totaal. Klopt het niet, haal die pagina opnieuw op.
- Houd URL's kort (onder ongeveer 300 tekens); langere worden geweigerd. Een
  OR-lijst met `|` werkt via WebFetch niet; Crossref accepteert wel meerdere
  `issn:`-filters na elkaar, gescheiden door komma's. Combineer zo vijf of zes
  tijdschriften per opvraag:
  `https://api.crossref.org/works?filter=issn:A,issn:B,issn:C,issn:D,issn:E,from-created-date:JJJJ-MM-DD,type:journal-article&rows=40&select=DOI,title,container-title,created`
- Vraag voor getallen het Resultaten-deel van het abstract letterlijk op ("geef de
  zinnen met resultaten woordelijk"). Komt een getal in `bl`, `pos` of `results`,
  bevestig het dan in een tweede bron (Crossref-abstract, PubTator3 of de
  uitgeverspagina). Lukt dat niet, dan mag het in de samenvatting van het item,
  niet in de kaarttekst.
- Het PMID vind je via OpenAlex: `https://api.openalex.org/works/doi:DOI?select=ids,title`
  (veld `ids.pmid`). Met dat PMID haal je het abstract op via PubTator3.

## 3. Tijdschriften

Groep A, interventieradiologie, filter ruim (bijna alles is potentieel relevant):

    1432-086X CardioVascular and Interventional Radiology
    1051-0443 Journal of Vascular and Interventional Radiology
    3059-2003 CVIR Oncology
    2520-8934 CVIR Endovascular
    1305-3825 Diagnostic and Interventional Radiology
    0265-6736 International Journal of Hyperthermia
    0739-9529 Seminars in Interventional Radiology
    1089-2516 Techniques in Vascular and Interventional Radiology
    2572-4614 American Journal of Interventional Radiology
    2456-4869 Journal of Clinical Interventional Radiology ISVIR

Groep B, breed, filter streng (alleen met een interventieterm in de titel):

    Algemeen:     0140-6736 The Lancet; 0028-4793 New England Journal of Medicine
    Oncologie:    1470-2045 The Lancet Oncology; 0732-183X Journal of Clinical Oncology;
                  2374-2437 JAMA Oncology; 0027-8874 Journal of the National Cancer Institute;
                  0923-7534 Annals of Oncology
    Lever en GI:  2468-1253 The Lancet Gastroenterology and Hepatology; 0168-8278 Journal of Hepatology;
                  0270-9139 Hepatology; 2589-5559 JHEP Reports; 2235-1795 Liver Cancer;
                  1365-182X HPB
    Chirurgie:    2168-6254 JAMA Surgery; 1068-9265 Annals of Surgical Oncology;
                  0748-7983 European Journal of Surgical Oncology; 0003-4932 Annals of Surgery
    Urologie:     0302-2838 European Urology; 2588-9311 European Urology Oncology;
                  1464-410X BJU International
    Long:         1556-0864 Journal of Thoracic Oncology; 0012-3692 Chest
    Radiologie:   0033-8419 Radiology; 1432-1084 European Radiology; 0361-803X American Journal of Roentgenology;
                  0720-048X European Journal of Radiology; 2366-004X Abdominal Radiology
    Radiotherapie (vergelijkingsarm): 0360-3016 International Journal of Radiation Oncology Biology Physics
    Bot en pijn:  0362-2436 Spine; 1529-9430 The Spine Journal; 1526-2375 Pain Medicine;
                  0364-2348 Skeletal Radiology; 0885-3924 Journal of Pain and Symptom Management
    Overig:       1050-7256 Thyroid

Aangevuld op 18 december 2026 na sneeuwbalonderzoek: voor de sterkste artikelen
per domein is in OpenAlex gekeken in welke bladen de citerende artikelen
verschijnen. Deze bladen kwamen daarbij herhaaldelijk boven en ontbraken nog.
Ook groep B, filter streng:

    Lever:        2253-5969 Journal of Hepatocellular Carcinoma; 1478-3223 Liver International;
                  2304-3881 HepatoBiliary Surgery and Nutrition
    Radiologie:   0007-1285 British Journal of Radiology; 2638-616X Radiology: Imaging Cancer;
                  1754-9477 Journal of Medical Imaging and Radiation Oncology;
                  1076-6332 Academic Radiology; 0195-6108 American Journal of Neuroradiology
    Long en pleura: 1944-6586 Journal of Bronchology and Interventional Pulmonology;
                  0169-5002 Lung Cancer; 0025-7931 Respiration; 0903-1936 European Respiratory Journal;
                  0040-6376 Thorax; 2218-6751 Translational Lung Cancer Research
    Chirurgie en oncologie: 0022-4790 Journal of Surgical Oncology; 0284-186X Acta Oncologica;
                  1318-2099 Radiology and Oncology (belangrijk voor elektrochemotherapie)
    Wervelkolom:  0940-6719 European Spine Journal
    Schildklier:  0021-972X Journal of Clinical Endocrinology and Metabolism;
                  1664-2392 Frontiers in Endocrinology

Grote open-access bladen met veel volume en wisselende kwaliteit (Cancers
2072-6694, Frontiers in Oncology 2234-943X, Journal of Clinical Medicine
2077-0383, Diagnostics 2075-4418) loop je niet per blad af. Die vang je via de
zoekopdracht op onderwerp in OpenAlex, met de gewone filter en extra kritisch op
opzet en aantal.

OpenAlex via WebFetch heeft een gedeelde limiet. Haal OpenAlex-pagina's een voor
een op, en bij een melding dat de limiet bereikt is: eerst een andere stap doen,
dan een keer opnieuw.

Interventietermen voor groep B: ablation, ablative, radiofrequency, microwave,
cryoablation, electroporation, electrochemotherapy, embolization, embolisation,
chemoembolization, radioembolization, SIRT, yttrium, TACE, TARE, transarterial,
intra-arterial, hepatic arterial, catheter-directed, percutaneous, image-guided,
vertebroplasty, kyphoplasty, cementoplasty, thermal, focused ultrasound,
histotripsy, hepatic perfusion, chemosaturation, locoregional, liver-directed,
metastasis-directed, stereotactic ablative, nephrostomy, biliary drainage,
gastrostomy, neurolysis, celiac plexus, lymphatic, thoracic duct, pleural catheter,
stent bij een maligne indicatie. Gewone radiotherapie zonder interventieradiologische
component hoort er niet in, tenzij het de vergelijkingsarm van een kaart is.

## 4. Filteren en verifieren

Sla over wat al op de kaart staat (titel en genormaliseerde link: https, www en
dx eraf; doi.org/10.x en link.springer.com/article/10.x zijn dezelfde bron) of in
`gezien.json` staat. Filter case reports weg, series zonder uitkomstmaten,
diermodellen, fantoomstudies en publicaties waarvan de cijfers niet te
verifieren zijn. Rangschik: richtlijnwijziging, dan iets dat een bestaand getal
tegenspreekt, dan gerandomiseerde trials, dan meta-analyses, dan cohortstudies.
Past iets bij geen enkele kaart, dan is het een mogelijke nieuwe kaart.

Zet elke beoordeelde DOI in `gezien.json`, ook wat je afwijst:
`{"doi": "...", "datum": "JJJJ-MM-DD", "kaart": "id of null", "besluit": "opgenomen | afgewezen | wacht_op_index | nieuwe_kaart", "reden": "kort"}`.

## 4b. Overzichtsartikelen

Een narratieve review gebruik je om literatuur te vinden, niet voor harde
uitspraken. Neem hem alleen op als overzichtsartikel volgens
`pipeline/redactiegids.md` (bewijskracht `{"d":"review"}`, samenvatting zonder
eigen getallen, maximaal drie per kaart). Haal altijd zijn referenties op via
OpenAlex (`works/doi:DOI?select=referenced_works`, daarna de titels in kleine
pagina's) en kijk of er primaire studies tussen zitten die de kaart mist; die
beoordeel je als gewone kandidaten. Een getal uit een review gaat nooit in
`bl`, `pos` of `results`; zoek het op in de primaire studie.

## 5. Raakt dit de kaarttekst

Een nieuwe publicatie in de lijst zetten is niet genoeg als de tekst daardoor
niet meer klopt. Loop per opgenomen publicatie `bl`, `pos` (g, l, v), `crit`,
`results`, `lim` en `alts` na, in beide talen. Pas een zin aan als (a) er een
achterhaalde richtlijnversie of een achterhaald jaartal in staat, (b) een getal,
grens of uitkomst wordt tegengesproken of achterhaald, of (c) de plaats van de
behandeling verandert. Verander niet meer dan nodig; pas de zin aan, niet de hele
alinea. Wees het meest terughoudend met `bl`, de meest geciteerde zin van de
kaart. Elke wijziging steunt op een bron die je in deze ronde hebt opgehaald.
Weet je het niet zeker, meld het dan als signalering zonder nieuwe zin. Maximaal
zes tekstwijzigingen per ronde.

## 6. Absolute regels

1. Noem nooit een getal dat je niet zelf op een opgehaalde pagina hebt gelezen.
2. Gebruik de exacte gepubliceerde titel.
3. Geef de URL die je echt hebt opgehaald.
4. Gebruik nergens em-dashes of en-dashes.
5. Bij twijfel over relevantie: opnemen in het overzicht met je twijfel erbij,
   maar niet publiceren.

## 7. Publiceren

Volg `pipeline/publiceren.md`, inclusief de controles en `node bouw-stubs.js`.
Publiceer alleen wat de controles doorstaat en waarvan de cijfers geverifieerd zijn.

Er kunnen rondes tegelijk lopen. Wordt je push naar `main` geweigerd omdat `main`
intussen veranderd is, merge dan niet en rebase niet: haal de nieuwste `main`
opnieuw op en draai je wijzigingsscript opnieuw op die verse bestanden. Dat
script past `content.json`, `gezien.json`, `verwacht.json` en `status.json` aan,
en controleert voor elk item opnieuw of het er inmiddels al staat (een andere
ronde kan hetzelfde artikel net hebben toegevoegd). Doe daarna de controles
opnieuw en push. Maximaal drie pogingen, met een halve minuut ertussen. Schrijf je
wijzigingen daarom altijd als script dat je opnieuw kunt draaien, nooit als
handbewerking.

## 8. Status en melding

Werk aan het eind van elke ronde, ook als je niets vond, `pipeline/status.json`
bij, onder `rondes` en dan de sleutel van jouw ronde:
`{"datum": "JJJJ-MM-DD", "geslaagd": true, "venster_van": "JJJJ-MM-DD", "venster_tot": "JJJJ-MM-DD", "bekeken": n, "opgenomen": n, "tekstwijzigingen": n, "toelichting": "..."}`.
Zet `geslaagd` alleen op true als alle bronnen zijn doorlopen. Kon je een bron
niet lezen (limiet, fout), zet het dan op false en noem de bron; de volgende
ronde begint dan bij jouw `venster_van`. Commit en
push dat bestand samen met `gezien.json`. De bewakingstaak kijkt hiernaar.

Lever het beoordelingsoverzicht als markdown-bestand met SendUserFile, met de
naam die het bestand van jouw ronde noemt. Stuur daarna een PushNotification met
een korte samenvatting binnen `<routine_summary>`-tags: per kaart wat je hebt
toegevoegd of gewijzigd en wat je niet kon verifieren. Faalde de ronde of een
controle, meld dat dan expliciet. De dagelijkse scan meldt alleen als er iets
gepubliceerd is of als er iets misging.
