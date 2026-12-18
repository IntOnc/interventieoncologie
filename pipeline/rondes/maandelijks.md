# Maandronde: achterstand en onderhoud

Lees eerst `gemeenschappelijk.md`. Deze ronde voegt geen nieuwe literatuur toe;
ze maakt wat er staat beter.

1. Teruggetrokken en gecorrigeerde artikelen. Haal voor elke DOI op de site het
   Crossref-record op (`api.crossref.org/works/DOI`) en kijk naar `update-to`,
   `relation` en de velden voor retraction, correction en erratum. Een
   teruggetrokken artikel gaat van de kaart, met een melding. Bij een erratum
   controleer je of de getallen in de samenvatting nog kloppen. Dit zijn
   ruim 400 DOI's: verdeel ze over de maanden, ten minste 100 per ronde, en houd
   in `status.json` bij waar je gebleven bent.
2. Items met het ⚠-signaal: samenvattingen zonder getal in het Resultaten-deel.
   Werk er maximaal 15 af door het abstract op te halen en de getallen toe te
   voegen, of markeer ze als review of richtlijn waar een getal niet te
   verwachten is.
3. Ontbrekende bewijskracht, auteurs, instituten en landen bij bestaande
   publicaties aanvullen, maximaal 25 per ronde.
4. Dode links: controleer de URL's van 50 publicaties per ronde; vervang een
   dode link door de DOI-link.
5. Steekproef op juistheid: kies tien willekeurige getallen uit `bl`, `pos` en
   `results` van verschillende kaarten en controleer ze opnieuw tegen het abstract
   van de bron. Wijkt er een af, corrigeer het en meld het; vind je er twee of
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
