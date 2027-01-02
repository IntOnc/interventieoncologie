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

## 2. Bronnen: bestanden in het repo

Je haalt zelf geen websites op om te zoeken. Een GitHub Action
(`pipeline/ophalen.py`, elke nacht om 01:05 UTC) haalt alle bronnen op en zet ze
in `data/bronnen/`. Je leest ze met een script uit je kloon, net als
`content.json`. Zo werkt een ronde ook om vijf uur 's nachts zonder dat iemand
toestemming hoeft te geven.

- `data/bronnen/verslag.json`: wat er vannacht is opgehaald, per bron, met
  fouten. Lees dit eerst. Is `datum` ouder dan twee dagen, of staat een bron op 0
  terwijl dat niet te verwachten is, meld dat onder BRONCONTROLE.
- `data/bronnen/nieuw.json`: alle nog niet beoordeelde nieuwe publicaties, hoogste
  `score` eerst. Per item: `doi`, `pmid`, `titel`, `tijdschrift`, `groep`
  (`groep_a`, `groep_b`, `mega`, `pubmed`, `overig`), `routes` (via welke bron
  gevonden: `tijdschrift` via Crossref, `pubmed`, `auteur` of `instituut` voor
  gevolgde auteurs en Nederlandse instituten), `abstract` (letterlijk, uit
  PubMed, OpenAlex of Crossref), `type`, `datum`, `kaarten` (vermoedelijke
  kaarten op trefwoorden; een hint, geen besluit), `opzet` en `richtlijn` (titel
  lijkt op een richtlijn of consensus). Een item verdwijnt vanzelf zodra het in
  `gezien.json` staat of 60 dagen oud is.
- `data/kandidaten.json`: wekelijks van de sneeuwbal-Action (artikelen die
  site-publicaties citeren of aanhalen, werk van auteurs en instituten van de site,
  publicaties bij NCT-nummers), met `koppeling` (aantal site-publicaties waarmee
  het verbonden is) en `routes`.
- `data/bronnen/abstracts.json`: abstracts van alle publicaties op de site en van
  de beste kandidaten, per DOI (of `pmid:NUMMER`). Hier controleer je getallen.
- `data/bronnen/trials.json`: per NCT op de kaarten en in `verwacht.json` de
  actuele status, data, inclusie, `resultaten_gepost`, `wijzigingen` en
  `publicaties` die het NCT-nummer noemen, met de vlaggen
  `gewijzigd_sinds_vorige` en `nieuwe_publicatie`.
- `data/bronnen/richtlijnen.json` (maandag ververst): per richtlijnlink of hij
  bereikbaar is, de paginatitel, jaartallen op de pagina en de vlag `gewijzigd`.
- `data/bronnen/integriteit.json` en `data/bronnen/links.json` (zondag
  ververst): teruggetrokken publicaties op de site en links die niet meer werken.

Na elke ophaalronde en na elke wijziging van `content.json` draait een tweede
Action (`pipeline/slim.py`, zonder netwerk) die er een database van maakt:

- `data/taken.json`: de takenlijst, belangrijkste eerst. Prioriteit 1 = vandaag
  (teruggetrokken artikel, trialresultaat verschenen, richtlijn herzien, sterk
  verbonden nieuwe RCT of meta-analyse). Een taak verdwijnt vanzelf als de
  aanleiding weg is. Bekijk je een taak en laat je het bewust zo, zet dan
  `{"id": "...", "datum": "JJJJ-MM-DD", "reden": "..."}` in
  `pipeline/taken-afgehandeld.json` (bij een getal: waar het in de volledige tekst staat).
- `data/controle.json`: zelfcontrole. Getallen op de site die niet in het abstract
  van de bron staan, Nederlandse en Engelse tekst met verschillende getallen,
  resultaatregels zonder herkenbare bron, verouderde kaarten.
- `data/uitkomsten.json`: elke resultaatregel als record (kaart, bron, soort
  uitkomst, tijdstip, getallen, status `geverifieerd` als alle kerngetallen in het
  abstract van de bron staan).
- `data/netwerk.json`: welke site-publicaties elkaar citeren, welke resultaatregels
  op een publicatie steunen, waarop richtlijnen steunen; `gewicht` = hoe dragend
  een publicatie is. Raakt een nieuwe studie een publicatie met hoog gewicht, kijk
  dan extra goed of een getal op de kaart moet veranderen.
- `data/leerstatistiek.json`: per tijdschrift, groep en route hoeveel er is
  beoordeeld en opgenomen. De ophaalronde weegt hiermee; bladen die nooit iets
  opleveren staan bij `schrap_kandidaten`.

In `nieuw.json` staan sinds deze laag ook `citeert_site` (site-publicaties die het
item aanhaalt), `kaart_scores` (koppeling op inhoud) en `lijkt_op` (sterke
gelijkenis met een publicatie op de site: zelfde cohort, update of dubbele
publicatie; neem dan hooguit de nieuwste op en noem het in de samenvatting).

`pipeline/belasting.json` houdt per kaart het belastingprofiel bij: opname,
verdoving, herstel en herhaalbaarheid, elk met een waarde uit de vaste lijst en
een bron waarin die waarde letterlijk staat. Geen bron, dan leeg.

De Action volgt de tijdschriften in `pipeline/bronnen.json` (de machineleesbare
versie van paragraaf 3) en de PubMed-zoekvraag daarin. Een tijdschrift toevoegen
doe je in dat bestand; paragraaf 3 houd je gelijk.

## 2b. Aanvullend en terugval

WebFetch en WebSearch zijn een aanvulling, nooit een voorwaarde:

- Gebruik ze alleen voor wat niet in de bestanden staat: een richtlijnpagina die
  `gewijzigd` meldt, het volledige artikel als het abstract een getal mist,
  congresnieuws voor `verwacht.json`.
- Wordt een ophaalpoging geweigerd, vraagt hij om toestemming of komt er niets
  terug: niet wachten en niet opnieuw proberen. Noteer het onder BRONCONTROLE en
  ga verder met de bestanden. Een ronde is geslaagd als de bestanden gelezen en
  verwerkt zijn; een mislukte aanvullende bron maakt hem niet mislukt.
- Getallen voor `bl`, `pos` en `results` komen uit het letterlijke abstract in
  `nieuw.json` of `abstracts.json` (of de artikelpagina). Staat een getal daar niet
  in, dan gaat het niet in de kaarttekst. Een samenvatting maakt WebFetch, dus
  een getal dat je alleen via WebFetch zag bevestig je in een tweede bron.
- Een publicatie zonder abstract in de bestanden zet je in `gezien.json` met
  besluit `wacht_op_index`; de Action probeert het abstract elke nacht opnieuw.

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

## Toegevoegd door de verkenning

Groep B, filter streng:

    0013-726X Endoscopy (groep B, 2026-12-19): herhaaldelijk gemiste vergelijkende studies over EUS- tegen percutane galwegdrainage en endobiliaire RFA.
    1533-3159 Pain Physician (groep B, 2026-12-19): herhaaldelijk gemiste studies over coeliacus- en splanchnicusneurolyse en ablatie met cement bij wervelmetastasen.
    0016-5107 Gastrointestinal Endoscopy (groep B, 2026-12-19): herhaaldelijk gemiste studies over endoscopische galweg- en galblaasdrainage als vergelijkingsarm.
    0033-8362 La radiologia medica (groep B, 2026-12-26): veel Italiaanse IR-oncologie (TACE, longablatie, schildklierablatie) die we alleen via PubMed vingen.
    0009-9260 Clinical Radiology (groep B, 2026-12-26): Britse IR-oncologie over biopsie, drainage, nefrostomie en ablatie, en de IO1-UK-dienstverlening.
    1867-1071 Japanese Journal of Radiology (groep B, 2026-12-26): Japanse studies over cTACE, radio-embolisatie en PVE.

    0098-7484 JAMA en 2574-3805 JAMA Network Open (groep B, 2027-01-01, maandronde): JAMA staat in klasse A maar ontbrak; de RCT TIME2 over de getunnelde pleurakatheter werd daardoor gemist.
    2211-5684 Diagnostic and Interventional Imaging (groep B, 2027-01-02): Franse IR-oncologie; werd al als feed opgehaald maar stond niet in de bronnenlijst.
    1557-900X Journal of Endourology (groep B, 2027-01-02): ablatie van niertumoren en focale therapie van de prostaat uit de urologie.
    1386-6346 Hepatology Research (groep B, 2027-01-02): Japanse studies naar TACE en thermische ablatie bij HCC.

PubMed-zoekvraag op 2026-12-19 aangevuld met: biliary drainage, nephrostomy, gastrostomy, celiac/coeliac plexus, splanchnic nerve, pleural catheter, core needle biopsy, focal therapy.
PubMed-zoekvraag op 2026-12-26 aangevuld met: hepatic arterial infusion, yttrium-90, thoracic duct, lymphangiography, chemosaturation.

## 3b. Takenlijst eerst

Begin elke ronde met `data/taken.json`. Neem de taken met prioriteit 1 die bij je
ronde passen (zie het bestand van je ronde), daarna die met prioriteit 2. Pas als
die op zijn, ga je aan het eigen werk van de ronde. Noem in het overzicht welke
taken je afhandelde.

## 4. Filteren en verifieren

Beoordeel de inhoud van elk artikel volgens "Kritische beoordeling" in
`pipeline/redactiegids.md`: op het niveau van een hoogleraar interventieradiologie,
methodologisch streng en zonder voorkeur voor de eigen discipline.

Sla over wat al op de kaart staat (titel en genormaliseerde link: https, www en
dx eraf; doi.org/10.x en link.springer.com/article/10.x zijn dezelfde bron) of in
`gezien.json` staat. Filter case reports weg, series zonder uitkomstmaten,
diermodellen, fantoomstudies en publicaties waarvan de cijfers niet te
verifieren zijn. Rangschik: richtlijnwijziging, dan iets dat een bestaand getal
tegenspreekt, dan gerandomiseerde trials, dan meta-analyses, dan cohortstudies.
Past iets bij geen enkele kaart, dan is het een mogelijke nieuwe kaart.

Vergelijkingen tussen behandelingen (ablatie tegenover chirurgie of SBRT) neem je
alleen op uit studies die die vergelijking zelf maken: een gerandomiseerde trial,
een vergelijkend cohort met correctie voor verschillen (propensity score) of een
meta-analyse van zulke studies. Getallen van een chirurgische of radiotherapeutische
serie zet je nooit als vergelijking naast een ablatieserie uit een andere studie;
wel mogen ze apart staan als context, met hun eigen populatie erbij. Zoek
vergelijkende studies even zorgvuldig uit waar ablatie slechter scoort als waar
ze beter scoort.

Zet elke beoordeelde DOI in `gezien.json`, ook wat je afwijst:
`{"doi": "...", "titel": "...", "datum": "JJJJ-MM-DD", "kaart": "id of null", "besluit": "opgenomen | afgewezen | gezien_archief | wacht_op_index | uitgesteld | nieuwe_kaart", "reden": "kort", "bron": "nieuw | kandidaten | trials | archief | feedback | eigen"}`.
Heeft een item geen DOI, zet dan `"pmid"` en de titel erin. Dit bestand is het
geheugen van de database: de Action haalt beoordeelde items uit `nieuw.json` en
de sneeuwbal leert eruit welke routes tot opname leiden. Geef bij afwijzen een
herkenbare reden (`geen oncologie`, `case report`, `buiten IR`, `dubbel`, `zwak
bewijs`, `geen getallen`), zodat later te zien is welke bronnen ruis geven.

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

Er kunnen rondes tegelijk lopen (archiefronde elk uur, inhaalslag, scans). Publiceer daarom altijd met

    python3 pipeline/veilig_publiceren.py "Beschrijvende Nederlandse commitboodschap"

Dat script legt je wijzigingen vast, haalt `main` op en voegt per veld samen met wat andere rondes intussen
pushten: velden die alleen jij wijzigde krijgen jouw versie, velden die alleen een ander wijzigde blijven van de
ander, literatuurrijen en lijsten met doi/id worden per item samengevoegd (twee rondes die elk een artikel
toevoegen houden ze allebei). Wijzigden jij en een andere ronde hetzelfde veld verschillend, dan blijft de versie
op `main` staan en meldt het script dat veld onder `CONFLICTEN:`. Doe in dat geval: lees de verse inhoud van dat
veld, beslis opnieuw of en hoe jouw wijziging erbij moet, pas het aan met je script en publiceer opnieuw. Noem
conflicten in je verslag. Het script bouwt de afgeleide bestanden opnieuw en probeert drie keer.

Gebruik nooit zelf `git push`, `git pull --rebase -X theirs`, `--force` of een merge met `-X`: die kunnen het werk
van een andere ronde stil overschrijven. Schrijf je wijzigingen altijd als script dat je opnieuw kunt draaien,
nooit als handbewerking.

## 8. Status en melding

Werk aan het eind van elke ronde, ook als je niets vond, `pipeline/status.json`
bij, onder `rondes` en dan de sleutel van jouw ronde:
`{"datum": "JJJJ-MM-DD", "geslaagd": true, "venster_van": "JJJJ-MM-DD", "venster_tot": "JJJJ-MM-DD", "bekeken": n, "opgenomen": n, "tekstwijzigingen": n, "toelichting": "..."}`.
Zet `geslaagd` op true als je de bestanden in `data/bronnen/` hebt doorlopen en
verwerkt. Een aanvullende webbron die niet lukte noem je in de toelichting, maar
die maakt de ronde niet mislukt. Op false alleen als je de bestanden niet kon
verwerken (kloon mislukt, `verslag.json` ouder dan twee dagen, content.json
onleesbaar). Commit en
push dat bestand samen met `gezien.json`. De bewakingstaak kijkt hiernaar.

Lever het beoordelingsoverzicht als markdown-bestand met SendUserFile, met de
naam die het bestand van jouw ronde noemt. Stuur daarna een PushNotification met
een korte samenvatting binnen `<routine_summary>`-tags: per kaart wat je hebt
toegevoegd of gewijzigd en wat je niet kon verifieren. Faalde de ronde of een
controle, meld dat dan expliciet. De dagelijkse scan meldt alleen als er iets
gepubliceerd is of als er iets misging.
