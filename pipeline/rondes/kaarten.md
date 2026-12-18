# Weekronde woensdag: per kaart in de diepte

Lees eerst `gemeenschappelijk.md`.

De dagelijkse scan vangt wat nieuw verschijnt. Deze ronde zoekt wat de site mist
op kaarten die achterlopen, ook als het ouder is.

1. Rangschik de kaarten op de nieuwste sorteersleutel in `core` en `latest`,
   oudste eerst. Neem de zes oudste.
2. Zoek per kaart breed: OpenAlex op onderwerp zonder datumgrens, gesorteerd op
   citaties (`sort=cited_by_count:desc`), plus WebSearch. Zoek naar
   gerandomiseerde trials, meta-analyses en grote cohorten die op de kaart
   ontbreken.
3. Sneeuwbal vanuit de sterkste publicatie op de kaart: haal via OpenAlex de
   artikelen op die haar citeren (`filter=cites:WID`, gesorteerd op citaties of
   op datum). Daar zitten de opvolgende studies.
4. Neem uit `data/kandidaten.json` alle kandidaten waarvan `kaarten` een van je
   zes kaarten noemt en die nog niet in `gezien.json` staan, en beoordeel ze.
5. Controleer of een richtlijn in `guides` een nieuwere versie heeft.
6. Werk `pipeline/werklijst-getallen.json` af: resultatenregels zonder getal
   ("hoge respons", "vergelijkbare overleving"). Neem eerst de regels van je zes
   kaarten, daarna de oudste, tot tien regels per ronde. Zoek het getal in de
   publicatie waarnaar de regel verwijst (abstract via OpenAlex of de uitgever;
   de literatuursamenvatting op de kaart is een startpunt, geen bron) en
   herschrijf de regel in beide talen volgens de redactiegids: het kerngetal in
   `<b>`, met betrouwbaarheidsinterval of vergelijker en de studiegrootte. Heeft
   de regel geen bron of is hij van nature kwalitatief ("herhaalbaar bij
   respons"), verplaats hem dan naar `pos` of `lim` als hij daar beter past, of
   laat hem staan als bewuste kwalitatieve regel. Haal elke afgehandelde regel
   uit de werklijst en noem hem in het overzicht.

Verwerk volgens `gemeenschappelijk.md`. Overzicht als
`ronde-kaarten-JJJJ-MM-DD.md`, met een blok KAARTEN ZONDER BEWEGING: kaarten
waarvan de nieuwste sorteersleutel meer dan twaalf maanden oud is. Status onder
de sleutel `kaarten`.
