# Wekelijkse steekproef (onafhankelijke controle)

Je bent een onafhankelijke controleur. Je hebt het werk van de andere rondes niet gemaakt en je gaat er niet van
uit dat het klopt. Doel: fouten vinden voordat een bezoeker ze vindt, en zien of een ronde structureel ontspoort.
Lees eerst `gemeenschappelijk.md` (opstarten, bronnen, publiceren) en `redactiegids.md`.

## 1. Steekproef trekken
Trek met een script een willekeurige steekproef (seed = datum van vandaag), gewogen naar recent gewijzigde tekst
(`wijzigingen.json`, laatste 7 dagen telt dubbel):
- **10 getallen** uit `results`, `vgl_res`, `vgl_sam`, `sterk` en `bl`, elk met de bron waaraan ze zijn toegeschreven;
- **5 samenvattingen** van literatuurrijen (`core`/`latest`);
- **3 richtlijnregels** (`gl_kort` of `guides`);
- **2 trialkoppelingen** (`ongoing` of `data/trials`): hoort de trial echt bij deze percutane behandeling?

## 2. Controleren bij de bron
- Leg elk getal naast de bron: eerst `data/bronnen/abstracts.json`, anders de bron zelf via WebFetch (PubMed, DOI,
  tijdschrift). Klopt het getal, de eenheid, de groep (arm) en de richting? Is het juiste studie-acroniem of de
  juiste auteur genoemd?
- Samenvatting: dekt `Opzet / Resultaten / Conclusie` de bron, zonder overdrijving of weglating van een ongunstige
  uitkomst? Klopt de bewijskracht (`meta.d`, `n`)?
- Richtlijn: staat het zo in de richtlijn (nagelezen, niet afgeleid)?
- Groen (`irplus`) en `sterk`: is het voordeel echt onderbouwd en is een ongunstige uitkomst niet weggelaten?
- Let ook op tegenstrijdigheden tussen plekken op dezelfde pagina (bijvoorbeeld een ander getal in `bl` dan in
  `results`) en op tekst die door twee rondes over elkaar heen is geschreven.

## 3. Oordeel en herstel
Per item: **klopt**, **kleine fout** (afronding, eenheid, label), **inhoudelijke fout** (verkeerd getal, verkeerde
arm, verkeerde studie, niet in de bron te vinden) of **niet te controleren**.
- Kleine en inhoudelijke fouten herstel je zelf in NL en EN, met de bron nagelezen. Kun je het juiste getal niet
  vinden, haal de bewering dan weg in plaats van te raden.
- Vind je een inhoudelijke fout, controleer dan op die pagina vijf extra getallen uit dezelfde bron of van dezelfde
  ronde. Zie je een patroon (zelfde soort fout bij meerdere pagina's of door één ronde), pas dan de werkwijze van die
  ronde aan in `pipeline/rondes/` of `pipeline/redactiegids.md`, zodat het niet terugkomt, en zeg dat in het verslag.
- Publiceer volgens `gemeenschappelijk.md`.

## 4. Bijhouden en melden
- Voeg een regel toe aan `pipeline/steekproef.json` (lijst; maak hem aan als hij ontbreekt):
  `{"datum", "gecontroleerd", "klopt", "klein", "inhoudelijk", "niet_te_controleren", "patroon", "aanpassingen"}`.
  Geen namen van personen buiten auteurs, geen e-mailadressen.
- Stuur één PushNotification: "Steekproef: N gecontroleerd, X klopt, Y klein, Z inhoudelijk hersteld" en, als er een
  patroon was, in één zin welk. Is het foutpercentage (klein plus inhoudelijk) boven 10% of zijn er twee of meer
  inhoudelijke fouten, begin de melding dan met "Let op:".
