# Weekronde woensdag: per kaart in de diepte

Lees eerst `gemeenschappelijk.md`.

De dagelijkse scan vangt wat nieuw verschijnt. Deze ronde zoekt wat de site mist
op kaarten die achterlopen, ook als het ouder is.

0. Lees `data/taken.json`. Handel af: alle taken van soort `getal_herleiden`,
   `bron_koppelen` en `getal_toevoegen` op je zes kaarten, en tot tien van die
   soort op andere kaarten (prioriteit 2 eerst). Daarnaast per ronde voor twee
   kaarten `belasting_invullen`: vul `pipeline/belasting.json` met waarden die
   letterlijk in een bron op de kaart staan (opnameduur, type verdoving, herstel,
   herhaalbaarheid). Een getal dat wel in de volledige tekst staat maar niet in het
   abstract: zet de taak in `taken-afgehandeld.json` met de vindplaats.
0b. Controleer de vergelijkende studies op je zes kaarten (`data/vergelijkingen.json`,
   op de site het blok Vergelijkende studies): klopt welke behandelingen er
   tegenover elkaar staan, en de zuiverheid? Corrigeer in
   `pipeline/vergelijkingen-correcties.json`. Ontbreekt op een kaart een
   vergelijkende studie die je kent (ook als die ongunstig is voor de interventie),
   zoek en beoordeel die.
1. Rangschik de kaarten op de nieuwste sorteersleutel in `core` en `latest`,
   oudste eerst. Neem de zes oudste.
2. Neem uit `data/kandidaten.json` alle kandidaten waarvan `kaarten` een van je
   zes kaarten noemt en die nog niet in `gezien.json` staan, hoogste `score` en
   `koppeling` eerst. Dat zijn de artikelen die de sterkste publicaties van de
   kaart citeren of die zij aanhalen: daar zitten de opvolgende en de gemiste
   studies. Het abstract staat in `data/bronnen/abstracts.json` (de beste 100
   kandidaten). Zoek gericht naar gerandomiseerde trials, meta-analyses en grote
   cohorten die op de kaart ontbreken.
2b. Kijk in `data/archief/overzicht.json` (tien jaar literatuur, per kaart de 40
   sterkste publicaties die nog niet op de site of in `gezien.json` staan). Neem per
   kaart eerst de RCT's en meta-analyses, en vooral vergelijkende studies, ook als ze
   ongunstig zijn voor de interventie. `lijkt_op` noemt een publicatie op de site
   waar het item sterk op lijkt (zelfde cohort of een update). Het abstract staat niet
   in het archief; zoek het in `abstracts.json` of haal het via PubMed of OpenAlex
   (dat mag hier). Bij `tijdperk` "historisch" (ouder dan 15 jaar) weeg je of de
   techniek, de patiëntselectie en het zorgpad nog vergelijkbaar zijn met nu; een
   oude studie neem je alleen op als ze een mijlpaal is (een RCT of meta-analyse
   waar richtlijnen en latere studies op steunen) of als er niets nieuwers is, en
   dan met het jaartal en die kanttekening in de samenvatting. Lukt dat niet, zet het item in `gezien.json` met besluit
   `wacht_op_index` en reden `abstract ontbreekt`.
3. Kijk ook in `data/bronnen/nieuw.json` naar open items met een van je kaarten in
   `kaarten`.
4. Aanvullend, als WebSearch werkt: een brede zoekvraag per kaart naar
   ontbrekende sleutelstudies. Lukt het niet, noteer het en ga door.
5. Controleer in `data/bronnen/richtlijnen.json` of een richtlijn in `guides` van
   je kaarten `gewijzigd` of onbereikbaar is.
6. (Vervangen door taken van soort `getal_toevoegen`; `werklijst-getallen.json` blijft als archief.) Werk anders `pipeline/werklijst-getallen.json` af: resultatenregels zonder getal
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
