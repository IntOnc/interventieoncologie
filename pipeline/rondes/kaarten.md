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

Verwerk volgens `gemeenschappelijk.md`. Overzicht als
`ronde-kaarten-JJJJ-MM-DD.md`, met een blok KAARTEN ZONDER BEWEGING: kaarten
waarvan de nieuwste sorteersleutel meer dan twaalf maanden oud is. Status onder
de sleutel `kaarten`.
