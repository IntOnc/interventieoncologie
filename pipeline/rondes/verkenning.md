# Weekronde zaterdag: verkenning van nieuwe grond

Lees eerst `gemeenschappelijk.md`.

De andere rondes houden de bestaande kaarten bij. Deze ronde kijkt verder: welke
tijdschriften, technieken, ziektebeelden en indicaties worden in de literatuur
beschreven voor interventieradiologie in de oncologie, die de site nog niet
volgt. Ze voegt geen publicaties toe aan bestaande kaarten; dat doen de andere
rondes.

## 1. Sneeuwbal vooruit en terug

Houd in `status.json` onder `rondes.verkenning.laatste_kaarten` bij welke kaarten
je de vorige keer deed, en neem nu de volgende zes (in de volgorde van `index`),
zodat alle kaarten in zes weken langskomen.

Per kaart: kijk in `data/kandidaten.json` welke kandidaten deze kaart noemen
(de sneeuwbal heeft vooruit en terug al gedaan vanaf alle publicaties op de site).
Gaat een kandidaat over een techniek of indicatie die geen kaart heeft, dan is dat
een kandidaat voor stap 3. Welke bladen daarbij vaak opduiken, staat in
`data/tijdschriften-kandidaten.json`.

Neem daarnaast per ronde de overzichtsartikelen die sinds de vorige verkenning
op de site zijn gekomen, en loop hun referenties na: welke primaire studies en
welke tijdschriften noemen ze die de site nog niet volgt.

Gebruik ook de uitvoer van de sneeuwbal-Action: `data/tijdschriften-kandidaten.json`
(bladen die vaak opduiken en niet in de bronnenlijst staan, met voorbeelden) voor
stap 2, en de kandidaten in `data/kandidaten.json` zonder passende kaart of met
een onderwerp dat geen kaart heeft voor stap 3.

Kijk ook in `data/leerstatistiek.json` naar `schrap_kandidaten`: bladen met
minstens 15 besluiten en geen enkele opname. Meld ze onder SCHRAPPEN.

## 2. Nieuwe tijdschriften

Een blad uit stap 1, uit `data/tijdschriften-kandidaten.json` of uit
`tijdschriften` in `data/bronnen/signalen.json` (elke zaterdagnacht ververst:
bladen buiten de bronnenlijst met de meeste IR-oncologietreffers in twaalf
maanden, met DOAJ-status en uitgever) is een kandidaat. Neem het zelf op als het aan alle drie voldoet:
- ten minste drie artikelen over interventieradiologie in de oncologie in de
  afgelopen twaalf maanden (`treffers_12m` in `signalen.json` of `aantal` in
  `tijdschriften-kandidaten.json`);
- peer-reviewed en geindexeerd (OpenAlex-bron met ISSN; bij open access in DOAJ,
  zie `is_in_doaj`); geen congresboek, preprintserver of eBook-reeks;
- geen roofuitgever (twijfel je, niet opnemen, wel melden).

Zet een opgenomen blad in `pipeline/bronnen.json` (in `groep_a` of `groep_b`, met
`issn`, `naam`, `toegevoegd` en `reden`): vanaf de volgende nacht haalt de Action
het op. Zet het ook in `gemeenschappelijk.md` onder de kop "Toegevoegd door de
verkenning" (maak die kop aan als hij er nog niet is), met ISSN, naam, groep, de
datum en in een zin waarom. Maximaal drie per ronde. Een blad dat al twaalf
maanden in de lijst staat maar in `gezien.json` geen enkel opgenomen artikel heeft
opgeleverd, meld je als kandidaat om te schrappen; schrap het niet zelf.

## 3. Nieuwe technieken, ziektebeelden en indicaties

Vergelijk wat er gepubliceerd wordt met `organs`, `diseases` en `techs` in
`content.json` en met de bestaande kaarten. Bronnen:
- `data/bronnen/signalen.json`: `onderwerpen` (OpenAlex-topics met de meeste
  IR-oncologietreffers in twaalf maanden) en `zonder_kaart` (nieuwe publicaties die
  bij geen kaart passen). Een onderwerp dat vaak terugkomt maar geen kaart heeft,
  is een signaal;
- als WebSearch werkt (zie `gemeenschappelijk.md`, 2b; anders overslaan en
  noemen): trialregisters via WebSearch: nieuwe gerandomiseerde trials met een
  interventieradiologische arm in een indicatie zonder kaart (zet het NCT-nummer
  in `verwacht.json`, dan haalt de Action het record op);
- programma's en late-breaking sessies van CIRSE, SIO, ECIO, SIR en ESMO, en
  nieuwe CE- of FDA-goedkeuringen van IR-technieken (WebSearch).

Een onderwerp is een kandidaat voor een nieuwe kaart als er ten minste een
gerandomiseerde trial of meta-analyse is, of drie cohorten van elk 50 patienten of
meer, die je zelf hebt geverifieerd. Houd alle kandidaten bij in
`pipeline/verkenning.json`:
`{"onderwerp": "...", "orgaan": "...", "techniek": "...", "status": "signaal | kandidaat | concept | afgewezen", "bewijs": [{"titel": "...", "doi": "...", "opzet": "...", "n": 0}], "eerst_gezien": "JJJJ-MM-DD", "bijgewerkt": "JJJJ-MM-DD", "toelichting": "..."}`.
Een onderwerp met te weinig bewijs blijft `signaal` en wordt elke ronde opnieuw
bekeken.

## 4. Conceptkaart

Schrijf per ronde voor de sterkste kandidaat een volledige conceptkaart in
`pipeline/conceptkaarten/ID.json`, in exact het formaat van een kaart in
`content.json` (`index`, `cards` met `nl` en `en`, `pos`), volgens
`pipeline/redactiegids.md` en met alleen geverifieerde getallen. Zet de status in
`verkenning.json` op `concept`. Een conceptkaart gaat NIET in `content.json`:
Kenneth beslist of hij live gaat. Zegt hij ja, dan voegt een volgende sessie hem
toe.

## Melden

Overzicht als `verkenning-JJJJ-MM-DD.md` met de blokken NIEUWE TIJDSCHRIFTEN
(opgenomen en kandidaat), NIEUWE ONDERWERPEN (kandidaten en signalen, met het
bewijs), CONCEPTKAART (welke, en een samenvatting in vijf regels) en SCHRAPPEN
(kandidaten). Stuur altijd een PushNotification met de kern. Status onder de
sleutel `verkenning`.


## Weesonderwerpen en zoekvraag (uit het archief)

- `data/archief/wezen.json`: IR-oncologie die bij geen enkele kaart past, geclusterd op techniek
  en ziekte (met aantal, groei over de laatste drie jaar en aantal RCT's/meta-analyses). Beoordeel
  de vijf sterkste clusters: verdient het een kaart (genoeg bewijs, klinisch relevant voor IR,
  niet al gedekt)? Zo ja: conceptkaart zoals hierboven (gaat pas live na Kenneths akkoord). Zo nee:
  noteer het cluster met reden in `pipeline/verkenning.json`, zodat het niet elke week terugkomt.
  Tel ook de afwijzingen met reden `geen kaart: ...` in `gezien.json` mee.
- `data/archief/zoekvraag-advies.json`: tijdschriften waarin we via de sneeuwbal herhaaldelijk
  relevante studies misten, en woorden uit titels van gemiste studies zonder herkende IR-term.
  Voeg tijdschriften met ≥3 gemiste relevante studies toe aan `pipeline/bronnen.json` (groep_b),
  en vul de PubMed-zoekvraag in `bronnen.json` aan met termen die echt een IR-techniek beschrijven
  (geen algemene woorden). Noteer wat je aanpaste in je verslag; de maandronde controleert het effect
  op de recall (`data/archief/volledigheid.json`).


## Splitsen en opkomende behandelingen binnen een pagina

`data/splitsing.json` (dagelijks bijgewerkt) geeft per pagina de techniekfamilies in de literatuur en twee soorten
signalen. Beoordeel elke week alle signalen als hoogleraar interventieradiologie:

- **meerdere_behandelingen**: een pagina dekt twee behandelingen die elk een eigen literatuur, eigen indicaties of
  een eigen vergelijkingsarm hebben (voorbeeld: ablatie tegenover cementoplastiek en schroeffixatie bij botmetastasen,
  in december 2026 gesplitst). Splits alleen als de lezer daar beter van wordt: andere patiënten, andere
  uitkomsten of andere richtlijnaanbevelingen. Twee varianten van dezelfde behandeling (zoals RFA en MWA, of drainage
  en stent) blijven samen.
- **opkomend**: een techniek die niet bij de pagina hoort, groeit in de literatuur van de pagina, met RCT's of
  meta-analyses (voorbeelden: HAIC naast TACE bij HCC, histotripsie naast thermische ablatie). Is het een eigen
  behandeling geworden met eigen bewijs, dan is het een kandidaat voor een eigen pagina.

Leg elk signaal vast in `pipeline/verkenning.json` met `"type": "splitsing"` of `"type": "opkomend"`, de pagina, je
oordeel en het bewijs (status `signaal`, `kandidaat`, `concept` of `afgewezen`, met reden), zodat het niet elke week
opnieuw wordt beoordeeld. Bij een kandidaat schrijf je de conceptpagina('s) in `pipeline/conceptkaarten/` zoals bij
een nieuwe kaart, en voor een splitsing ook welke publicaties, resultaten en richtlijnen naar welke pagina gaan.
Niets gaat live zonder akkoord van Kenneth. Noem nieuwe kandidaten in het verslag onder SPLITSEN EN OPKOMEND en in de
PushNotification.
