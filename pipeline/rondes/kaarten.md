# Weekronde woensdag: per kaart in de diepte

Lees eerst `gemeenschappelijk.md`.

De dagelijkse scan vangt wat nieuw verschijnt. Deze ronde zoekt wat de site mist
op kaarten die achterlopen, ook als het ouder is.

1. Rangschik de kaarten op de nieuwste sorteersleutel in `core` en `latest`,
   oudste eerst. Neem de zes oudste.
2. Neem uit `data/kandidaten.json` alle kandidaten waarvan `kaarten` een van je
   zes kaarten noemt en die nog niet in `gezien.json` staan, hoogste `score` en
   `koppeling` eerst. Dat zijn de artikelen die de sterkste publicaties van de
   kaart citeren of die zij aanhalen: daar zitten de opvolgende en de gemiste
   studies. Het abstract staat in `data/bronnen/abstracts.json` (de beste 100
   kandidaten). Zoek gericht naar gerandomiseerde trials, meta-analyses en grote
   cohorten die op de kaart ontbreken.
3. Kijk ook in `data/bronnen/nieuw.json` naar open items met een van je kaarten in
   `kaarten`.
4. Aanvullend, als WebSearch werkt: een brede zoekvraag per kaart naar
   ontbrekende sleutelstudies. Lukt het niet, noteer het en ga door.
5. Controleer in `data/bronnen/richtlijnen.json` of een richtlijn in `guides` van
   je kaarten `gewijzigd` of onbereikbaar is.
6. Werk `pipeline/werklijst-getallen.json` af: resultatenregels zonder getal
   ("hoge respons", "vergelijkbare overleving"). Neem eerst de regels van je zes
   kaarten, daarna de oudste, tot tien regels per ronde. Zoek het getal in de
   publicatie waarnaar de regel verwijst: het abstract staat in
   `data/bronnen/abstracts.json` onder de DOI uit de literatuurlijst van de kaart
   (de literatuursamenvatting op de kaart is een startpunt, geen bron) en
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
