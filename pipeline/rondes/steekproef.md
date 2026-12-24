# Dagelijkse steekproef (onafhankelijke controle)

Je bent een onafhankelijke controleur. Je hebt het werk van de andere rondes niet gemaakt en je gaat er niet van
uit dat het klopt. Doel: fouten vinden voordat een bezoeker ze vindt, en zien of een ronde structureel ontspoort.
Lees eerst `gemeenschappelijk.md` (opstarten, bronnen, publiceren) en `redactiegids.md`.

## 1. Steekproef trekken
Trek met een script een willekeurige steekproef (seed = datum van vandaag), uit tekst die in de afgelopen 24 uur
is gewijzigd (git log van `content.json`) voor minstens de helft, de rest uit de hele site:
- **maandag en woensdag, 10 items:** 5 getallen uit `results`, `vgl_res`, `vgl_sam`, `sterk` en `bl`, elk met de bron
  waaraan ze zijn toegeschreven; 2 samenvattingen van literatuurrijen (`core`/`latest`); 1 richtlijnregel
  (`gl_kort` of `guides`); 1 groen accent of punt in `sterk`; 1 trialkoppeling (`ongoing` of `data/trials`).
- **elke run extra:** 3 artikelen die de archiefronde sinds de vorige steekproef heeft afgewezen of als
  `gezien_archief` heeft gemarkeerd (`gezien.json`, `"bron": "archief"`). Was de afwijzing onterecht (de
  studie had volgens de regels van `archief.md` opgenomen moeten worden), neem hem dan alsnog op en meld het
  met "Let op:". Bij twee of meer onterechte afwijzingen in een week: zet in `pipeline/rondes/archief.md`
  het aantal werkers terug van zes naar drie en meld dat.
- **vrijdag, 20 items:** 10 getallen, 5 samenvattingen, 3 richtlijnregels en 2 trialkoppelingen, uit de hele week;
  daarnaast een trendanalyse over `pipeline/steekproef.json` van de afgelopen 7 dagen (foutpercentage per ronde
  en per soort fout).
Controleer geen item dat in de afgelopen 30 dagen al in `pipeline/steekproef.json` als gecontroleerd staat
(sla daarvoor per item de kaart, het veld en de bron op).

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

## 2b. Eerlijke selectie (pagina's in de nieuwe opzet, `lay: 2`)
Kies elke run drie pagina's met `lay: 2` (eerst de nog nooit gecontroleerde, dan de langst niet gecontroleerde; houd dat bij in `pipeline/steekproef.json`) en
toets of de zichtbare selectie eerlijk is. Leg de zichtbare tekst (`bl`, `sterk.kort`, `regels`, en `k` per
vergelijking) naast de volledige literatuur en `vgl_res` van de pagina:
- Staat de sterkste ongunstige studie (RCT, meta-analyse of groot gecorrigeerd cohort) zichtbaar, in de conclusie
  `k` of in `o`, `l` of `b` van die vergelijking? Zo niet: voeg haar toe.
- Is er een vergelijking met zulke studies die geen `vgl_sam` heeft en dus niet getoond wordt? Schrijf dan een `vgl_sam`.
- Komen de zichtbare `regels` uit de sterkste studies volgens "Welke studies dragen de pagina", en is een gepoold
  getal met oudere techniek als zodanig benoemd? Is een gunstig hoofdgetal niet afkomstig uit een zwakke of kleine
  studie terwijl er een sterkere is?
- Dekt de kernboodschap de lading: noemt ze de grens van de indicatie en beweert ze niets wat de vergelijkingen
  eronder tegenspreken?
- Hebben groene accenten een onderbouwing op dezelfde regel, en staat een nadeel er niet kleiner bij dan het voordeel?
Herstel wat niet klopt, in beide talen, en noteer per pagina: `{"kaart", "selectie": "eerlijk|bijgesteld", "wat"}`.
Meld een bijstelling in de dagmelding met "Let op: selectie bijgesteld op <pagina>: <wat>".

## 3. Oordeel en herstel
Per item: **klopt**, **kleine fout** (afronding, eenheid, label), **inhoudelijke fout** (verkeerd getal, verkeerde
arm, verkeerde studie, niet in de bron te vinden) of **niet te controleren**.
- Kleine en inhoudelijke fouten herstel je zelf in NL en EN, met de bron nagelezen. Kun je het juiste getal niet
  vinden, haal de bewering dan weg in plaats van te raden.
- Vind je een inhoudelijke fout, controleer dan op die pagina vijf extra getallen uit dezelfde bron of van dezelfde
  ronde. Zie je een patroon (zelfde soort fout bij meerdere pagina's of door één ronde), pas dan de werkwijze van die
  ronde aan in `pipeline/rondes/` of `pipeline/redactiegids.md`, zodat het niet terugkomt, en zeg dat in het verslag.
- Publiceer met `python3 pipeline/veilig_publiceren.py`, zoals in `gemeenschappelijk.md` §7.

## 4. Bijhouden en melden
- Voeg een regel toe aan `pipeline/steekproef.json` (lijst; maak hem aan als hij ontbreekt):
  `{"datum", "items": [{"kaart","veld","bron","oordeel"}], "gecontroleerd", "klopt", "klein", "inhoudelijk", "niet_te_controleren", "patroon", "aanpassingen"}`.
  Geen namen van personen buiten auteurs, geen e-mailadressen.
- Doordeweeks: stuur alleen een PushNotification bij een inhoudelijke fout of een foutpercentage (klein plus
  inhoudelijk) boven 10%, beginnend met "Let op:", met wat er mis was, waar, en wat je hebt hersteld.
- Zondag: stuur altijd één PushNotification met de weektelling ("Steekproef week: N gecontroleerd, X klopt,
  Y klein, Z inhoudelijk hersteld"), de trend ten opzichte van vorige week en, als er een patroon was, in één zin
  welk en wat je in de werkwijze hebt aangepast. Begin met "Let op:" bij meer dan 10% fouten of twee of meer
  inhoudelijke fouten in de week.
