# Maandronde: achterstand en onderhoud

Lees eerst `gemeenschappelijk.md`. Deze ronde voegt geen nieuwe literatuur toe;
ze maakt wat er staat beter.

1. Teruggetrokken artikelen: `data/bronnen/integriteit.json` (elke zondag
   ververst, alle DOI's op de site, via OpenAlex en Retraction Watch). Een
   teruggetrokken artikel gaat van de kaart, met een melding. Correcties en errata
   staan daar niet in; controleer die alleen als WebFetch werkt, via
   `api.crossref.org/works/DOI` (`update-to`, `relation`), 50 per ronde.
2. Items met het ⚠-signaal: samenvattingen zonder getal in het Resultaten-deel.
   Werk er maximaal 15 af met het abstract uit `data/bronnen/abstracts.json`, of markeer ze als review of richtlijn waar een getal niet te
   verwachten is.
3. Ontbrekende bewijskracht, auteurs, instituten en landen bij bestaande
   publicaties aanvullen, maximaal 25 per ronde.
4. Dode links: `data/bronnen/links.json` (elke zondag alle links). Vervang elke
   link met `keer` van 2 of meer door de DOI-link of de nieuwe plek.
5a. Lees `data/controle.json` en `data/uitkomsten.json`. Meld in het overzicht het
   aandeel resultaatregels met status `geverifieerd` en hoe dat veranderde sinds
   vorige maand (sla het getal op in `status.json` onder `rondes.maand.geverifieerd`).
   Handel de oudste taken van soort `getal_herleiden` af, tot twintig.
5b. Lees `data/leerstatistiek.json`: meld bladen bij `schrap_kandidaten` en de
   meest voorkomende afwijsredenen. Past de PubMed-zoekvraag of het filter in
   `pipeline/bronnen.json` beter, pas het dan aan en meld het.
5. Steekproef op juistheid: kies tien willekeurige getallen uit `bl`, `pos` en
   `results` van verschillende kaarten en controleer ze opnieuw tegen het abstract
   van de bron in `data/bronnen/abstracts.json`. Wijkt er een af, corrigeer het en meld het; vind je er twee of
   meer, controleer dan alle getallen op die kaarten.
6. Werk `pipeline/staleness.json` en `pipeline/watchlist.json` bij uit de
   huidige `content.json`.

Overzicht als `ronde-maand-JJJJ-MM.md`. Status onder de sleutel `maand`.

## Auteurs en instituten

De volledige auteurslijsten, personen en instituten vult een GitHub Action uit
OpenAlex (`pipeline/auteurs.py`, elke nacht en de 1e van de maand volledig) in
`data/auteurs.json`, `data/personen.json` en `data/instituten.json`. Raak die
bestanden niet aan. Zie je in `data/personen.json` dezelfde persoon onder twee
id's (zelfde naam en instituut, of zelfde ORCID), of twee personen onder een id,
voeg dan een regel toe aan `pipeline/personen-correcties.json` en meld het.


## Volledigheid (recall)

Lees `data/archief/volledigheid.json`. Noem in het maandoverzicht de kaarten met een recall onder
0,9 en wat er sinds vorige maand aan de zoekvraag of tijdschriftenlijst is veranderd. Daalt of
blijft de recall laag ondanks aanpassingen, kijk dan in `gemist` per kaart welk soort studie we
missen (tijdschrift, terminologie, jaar) en pas `pipeline/bronnen.json` gericht aan. Kijk ook in
`data/runs.json` en de open issues met label `run-mislukt` of er workflows structureel falen.


## Kloppen de verwijzingen?

`data/bronnen/integriteit.json` bevat `titel_afwijkend` (de titel op de site wijkt af van de titel bij de DOI) en
`titel_onvindbaar` (geen publicatie met deze titel te vinden in Crossref). Beide wijzen op een verwisselde of
onjuiste verwijzing. Zoek per item de juiste publicatie op en corrigeer titel, tijdschrift, jaar, link, auteur en
samenvatting; bestaat de publicatie niet, verwijder de verwijzing en controleer of de kaarttekst erop steunde.
Dit gaat voor alle andere taken: een onjuiste bron ondermijnt de betrouwbaarheid van de hele site.
