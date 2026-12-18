# interventieoncologie.nl

Tweetalige evidence-site over interventieoncologie.

## Structuur

    index.html      de schil: opmaak en weergavecode, ongeveer 30 kB
    content.json    alle inhoud: kaarten, literatuur, techniekpagina's
    bouw-offline.js maakt een enkel bestand voor lokaal bekijken
    interventieoncologie-offline.html  het resultaat daarvan

De site laadt `content.json` op bij het openen. Inhoud en vormgeving staan
daarmee los van elkaar, en dat is met opzet: de onderhoudspipeline bewerkt
uitsluitend `content.json` en komt nooit aan `index.html`.

## Wat er waar staat in content.json

    site        de vaste teksten van de site, per taal
    organs      de organen voor het filter
    diseases    de ziektebeelden voor het filter
    techs       de technieken voor het filter
    index       per kaart de facetten, ondertitel en zoektermen
    cards       de inhoud van elke kaart, in het Nederlands en Engels
    pos         de drie regels van "Positie en kracht" per kaart
    techpages   de techniekoverzichtspagina's
    editorial   de vaste voettekst over auteurschap en herziening

Een literatuurverwijzing is een rij van vijf, met een optioneel zesde element:

    [titel, "tijdschrift · jaar", url, samenvatting, sorteersleutel JJJJMM, auteur]

Het zesde element is de eerste auteur zoals die getoond wordt, bijvoorbeeld
"Meijerink et al." of, bij een enkele auteur, alleen de achternaam. Het mag
ontbreken of leeg zijn; de weergave laat het veld dan gewoon weg. Vul het
alleen met een naam die je op het registratie- of uitgeversrecord hebt gelezen.

Een zevende element bevat de gegevens voor de bewijskracht:

    {"d":"rct3","n":760,"mc":1,"cmp":1,"t":"A"}

`d` is de studieopzet (`meta_rct`, `rct3`, `rct`, `meta`, `prosp`, `retro`,
`serie` of `review`), `n` het aantal patienten, `mc` 1 bij multicentrisch,
`cmp` 1 bij een vergelijkende opzet en `t` de tijdschriftklasse A, B of C.
Ontbreekt het veld of is `d` leeg, dan toont de site geen score in plaats van
een gegokte. De klassenlijst met tijdschriften staat in `content.json` onder
`tijdschriften` en mag daar worden uitgebreid.

De score loopt van 0 tot 100 en is opgebouwd uit opzet (maximaal 50), aantal
patienten (maximaal 18), vergelijkend (10), multicentrisch (10) en tijdschrift
(maximaal 12). Opzet weegt bewust het zwaarst: een gerandomiseerde fase
III-trial in een gemiddeld blad hoort hoger uit te komen dan een kleine
retrospectieve serie in een goed blad. De opbouw staat bij elk item uitgeklapt,
zodat een lezer kan zien waar het cijfer vandaan komt en het desgewenst kan
negeren.

De lijsten `core`, `latest` en `ongoing` worden op de kaart als een lijst
getoond, gesorteerd op sorteersleutel met de nieuwste bovenaan, met knoppen om
op soort te filteren. De richtlijnen staan daarboven in een eigen blok.

De samenvatting gebruikt `<b>Opzet:</b>`, `<b>Resultaten:</b>` en
`<b>Conclusie:</b>` in het Nederlands, en `Design`, `Results` en `Conclusion`
in het Engels. Het ⚠-signaal kijkt naar het Resultaten-segment: staat daar geen
getal in, dan wordt het item gemarkeerd als "cijfers te verifiëren".

## Auteurs en instituten

Een GitHub Action (`.github/workflows/auteurs.yml`) draait elke nacht
`pipeline/auteurs.py`. Dat haalt per publicatie met een DOI de volledige
auteurslijst uit OpenAlex en telt instituten op tot hun koepel (de locaties van
Amsterdam UMC tot Amsterdam UMC). Het schrijft `data/auteurs.json`,
`data/personen.json`, `data/instituten.json` en het compacte `data/web.json`
dat de site laadt. Correcties staan in `pipeline/personen-correcties.json` en
`pipeline/instituten-correcties.json`.

Op de site zijn auteurs en instituten klikbaar: wie met de muis over een naam
gaat, ziet een kaartje met het aantal publicaties, de kaarten en het instituut;
een instituut heeft een eigen pagina op `#/nl/instituut/<OpenAlex-id>`.

## Sneeuwbal

Een tweede GitHub Action (`.github/workflows/sneeuwbal.yml`, elke zondag) draait
`pipeline/sneeuwbal.py`. Dat zoekt in OpenAlex rond alles wat op de site staat:
artikelen die site-publicaties citeren of aanhalen, recent werk van auteurs met
twee of meer publicaties op de site en van Nederlandse koepelinstituten. Wat over
interventieradiologie bij kanker gaat en nog niet op de site staat, komt
gerangschikt in `data/kandidaten.json`; bladen die vaak opduiken in
`data/tijdschriften-kandidaten.json`. De Claude-rondes beoordelen die kandidaten.

Daarnaast zoekt het op het NCT-nummer van elke lopende studie op de kaarten, zodat
de resultatenpublicatie wordt gevonden in welk blad die ook verschijnt. De
rangschikking weegt zwaar hoeveel verschillende site-publicaties een kandidaat
citeert (of hem citeren), en leert van de besluiten in `pipeline/gezien.json`:
`data/sneeuwbal-historie.json` onthoudt via welke routes elke kandidaat kwam, en
routes die vaker tot opname leiden wegen zwaarder (pas vanaf 10 besluiten per
route, begrensd tussen half en dubbel gewicht).

Het auteursscript voegt profielen met dezelfde ORCID automatisch samen;
handmatige samenvoegingen staan in `pipeline/personen-correcties.json`.

## Adressen

Elke kaart en elke techniekpagina heeft een eigen adres. In de applicatie is dat
een hash-route, bijvoorbeeld `#/nl/kaart/rcc-ablatie` of `#/en/techniek/abl`.
Daarnaast staat er per kaart een vindbare pagina op schijf, bijvoorbeeld
`kaart/rcc-ablatie/`, met een eigen titel, omschrijving en Open Graph-gegevens,
zodat zoekmachines en linkvoorbeelden iets zinnigs te pakken hebben. Die pagina
stuurt een bezoeker met JavaScript door naar de interactieve versie.

`node bouw-stubs.js` genereert die pagina's, plus `sitemap.xml`, `robots.txt` en
`wijzigingen.json`. Draai dat na elke inhoudelijke wijziging. Staat de site
later op het eigen domein, pas dan de constante `BASIS` bovenin dat bestand aan.

## Lokaal bekijken

`index.html` rechtstreeks vanaf de schijf openen werkt niet, omdat de browser
dan geen `content.json` mag ophalen. Twee manieren die wel werken:

    python -m http.server 8000

en dan http://localhost:8000 openen, of gebruik
`interventieoncologie-offline.html`, waarin de inhoud is ingebakken.

Na een wijziging in `content.json` de offline-versie opnieuw maken met:

    node bouw-offline.js

## Onderhoud

De maandelijkse ronde leest deze repository, zoekt per kaart naar nieuwe
evidentie, verifieert de cijfers en levert voorstellen aan. Goedgekeurde
voorstellen worden in `content.json` verwerkt. Zie de map `pipeline` voor het
ontwerp en de watchlist.

## Herkomst en aansprakelijkheid

De inhoud is een samenvatting van gepubliceerde evidentie en vervangt geen
klinisch oordeel. Bij elke verwijzing staat de directe link naar de bron, zodat
elk getal terug te voeren is op de publicatie waar het uit komt.


## Bronnen ophalen

`pipeline/ophalen.py` draait elke nacht om 01:05 UTC als GitHub Action
(`.github/workflows/ophalen.yml`) en haalt alle bronnen op waar de Claude-rondes
van leven, zodat die zelf geen websites hoeven op te halen:

- nieuwe publicaties uit de tijdschriften in `pipeline/bronnen.json` (Crossref),
  uit PubMed op onderwerp, en recent werk van gevolgde auteurs (3+ publicaties op
  de site) en Nederlandse instituten (OpenAlex), met abstract, opzet en
  vermoedelijke kaarten: `data/bronnen/nieuw.json`;
- de status van elke lopende studie op de kaarten (ClinicalTrials.gov) en
  publicaties die het NCT-nummer noemen: `data/bronnen/trials.json`;
- abstracts van alle publicaties op de site en de beste kandidaten:
  `data/bronnen/abstracts.json`;
- op maandag de richtlijnlinks, op zaterdag signalen voor de verkenning
  (opkomende bladen en onderwerpen), op zondag teruggetrokken artikelen en dode
  links.

De database groeit zo op vier manieren: de nachtelijke ophaalronde, de wekelijkse
sneeuwbal, de volglijsten (die vanzelf groeien als er meer auteurs en instituten op
de site komen) en de verkenning, die nieuwe tijdschriften in `bronnen.json` zet.
Elk besluit van de rondes komt in `pipeline/gezien.json`; daarvan leren de
sneeuwbal (routegewichten) en de ophaalronde (beoordeelde items verdwijnen).


## Slimme laag

`pipeline/slim.py` (Action `slim.yml`, na elke ophaalronde en elke wijziging van
`content.json`, zonder netwerk) maakt van de bestanden een database:
zelfcontrole van alle getallen tegen de abstracts (`data/controle.json`),
resultaatregels als records (`data/uitkomsten.json`), het bewijsnetwerk
(`data/netwerk.json`), leerstatistiek uit de besluiten (`data/leerstatistiek.json`)
en een takenlijst voor de rondes (`data/taken.json`). Nieuwe publicaties worden op
inhoud aan kaarten gekoppeld (`pipeline/tekst.py`, TF-IDF) en gemarkeerd als ze
sterk lijken op wat al op de site staat. `content.json` staat in een vaste opmaak met
een sleutel per regel (`pipeline/opmaak.py`), zodat gelijktijdige wijzigingen
samengevoegd kunnen worden. Het belastingprofiel per kaart staat in
`pipeline/belasting.json`.


## Archief

`pipeline/archief.py` (Action `archief.yml`, met de hand te starten) haalt per jaar de
IR-oncologieliteratuur op uit PubMed en de interventieradiologische tijdschriften,
filtert en koppelt die op inhoud aan de kaarten, en schrijft `data/archief/JJJJ.json`
en `data/archief/overzicht.json` (per kaart wat er is en wat er nog mist). De
kaartenronde put hieruit.

## Later (bewust uitgesteld)

- **Vergelijker**: pagina per ziektebeeld waar je twee behandelingen naast elkaar zet (uitkomsten uit
  rechtstreekse vergelijkingen, complicaties, belasting voor de patiënt, richtlijnen). Wacht tot de
  belastingprofielen (`pipeline/belasting.json`) gevuld zijn en het archief is verwerkt.
- **Op de hoogte blijven**: volgen op het eigen apparaat, feeds per onderwerp, uiteindelijk een maandelijkse
  e-mail. Wacht op de vulling van de site.
- **Stand van zaken**: overzichtspagina met per behandeling plaats, bewijskracht, rechtstreekse vergelijkingen en
  richtlijnen. Voorbeeld staat op de tak `stand` (niet live). Open punten: eigen korte regel per pagina voor de
  plaats, uniforme bewijslabels, kleine organen samenvoegen.
- **Juridische toets (MDR)** van de zoekfunctie op situatie, voordat die actief wordt gedeeld.
