# Dagronde: per pagina in de diepte (elke pagina minstens één keer per week)

**Elke pagina minstens één keer per week.** Deze ronde draait dagelijks en loopt per run zes pagina's na; met
37 pagina's komt elke pagina zo binnen een week aan de beurt. Welke zes: de pagina's met de oudste datum in
`pipeline/nagelopen.json` (ontbreekt een pagina daar, dan eerst die). Zet na de run voor elk van je zes pagina's
de datum van vandaag in dat bestand: `{"<id>": "JJJJ-MM-DD"}`.

**Tijdelijk: inhaalslag paginamodel.** Staat in `pipeline/paginamodel.json` `"klaar": false`, voer dan in plaats van
deze ronde `pipeline/rondes/paginamodel.md` uit (zes pagina's per run, elk door een eigen werker). Een pagina die de inhaalslag herzag, telt als
nagelopen: zet die datum ook in `nagelopen.json`. Pas als `klaar` true is, geldt de ronde hieronder.

**Zuinig (sinds 24 december 2026).** Een pagina die al in de nieuwe opzet staat, herzie je niet opnieuw van
voren af aan. Kijk alleen naar wat sinds de datum in `nagelopen.json` is bijgekomen of veranderd: nieuwe
kandidaten en archiefitems voor de kaart, nieuwe vergelijkende studies, open taken in `data/taken.json`, nieuwe
richtlijnen en trials. Is er niets wezenlijks nieuw, dan zet je alleen de datum bij en ga je door naar de
volgende pagina. Werk zonder extra werkers (geen Agent-tool), tenzij een pagina echt grondig herzien moet worden.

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
1. Neem de zes pagina's die het langst niet zijn nagelopen (`pipeline/nagelopen.json`, zie boven).
2. Neem uit `data/kandidaten.json` alle kandidaten waarvan `kaarten` een van je
   zes kaarten noemt en die nog niet in `gezien.json` staan, hoogste `score` en
   `koppeling` eerst. Dat zijn de artikelen die de sterkste publicaties van de
   kaart citeren of die zij aanhalen: daar zitten de opvolgende en de gemiste
   studies. Het abstract staat in `data/bronnen/abstracts.json` (de beste 100
   kandidaten). Zoek gericht naar gerandomiseerde trials, meta-analyses en grote
   cohorten die op de kaart ontbreken.
2b. Archief (dertig jaar, gescreend op titel en abstract, zonder plafond): `data/archief/overzicht.json`.
   Per kaart staan daar ALLE ingesloten publicaties die nog niet op de site of in `gezien.json`
   staan, gesorteerd op niveau (A, dan B, dan C) en daarbinnen op score met tijdweging.
   Werk zoals bij een systematische review:
   - Niveau A (RCT's, meta-analyses, gecorrigeerde vergelijkende cohorten, prospectief n≥30)
     beoordeel je per kaart allemaal, over meerdere rondes als het er veel zijn: elk item
     krijgt een besluit in `gezien.json`, zodat het de volgende keer niet terugkomt. Een
     kaart is pas "compleet" als er bij niveau A niets meer openstaat.
   - Niveau B: neem vergelijkende studies en de grootste cohorten mee; de rest alleen als
     de kaart op dat punt dun is.
   - Niveau C en besluit "twijfel" (geen abstract) alleen als er voor die vraag niets beters is.
   - `bron` "sneeuwbal": gevonden via de referenties van meta-analyses of via artikelen die een
     RCT citeren, niet via onze zoekvraag. Behandel ze als niveau A/B, en meld in je verslag als
     het er bij een kaart veel zijn: dan schiet de zoekvraag tekort (zie `data/archief/volledigheid.json`,
     `recall` onder 0,9).
   Het abstract van niveau A en B staat in `data/archief/screening/JJJJ.json` (of in
   `data/archief/gemist.json` bij sneeuwbal); beoordeel het als hoogleraar (redactiegids,
   "Kritische beoordeling"). De screening is automatisch: controleer zelf of de opzet, de
   n en de kaart kloppen, en corrigeer in je besluit als dat niet zo is. `lijkt_op` noemt
   een publicatie op de site waar het item sterk op lijkt (zelfde cohort of een update).
   Bij `tijdperk` "historisch" (ouder dan 15 jaar) weeg je of techniek, patiëntselectie en
   zorgpad nog vergelijkbaar zijn met nu; een oude studie neem je alleen op als ze een
   mijlpaal is of als er niets nieuwers is, en dan met jaartal en kanttekening. Ontbreekt
   het abstract en lukt ophalen niet, zet het item in `gezien.json` met besluit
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


## Onderzochte populatie vastleggen

De site toont per pagina welke tumorgrootte en welk aantal laesies elke studie onderzocht
(`data/populatie.json`, sectie "Onderzochte populatie"). De automatische afleiding uit titel en abstract is
grof en staat op de site als "nog niet nagekeken". Leg daarom bij elke publicatie die je opneemt, en bij
elke publicatie die je toch al naleest, de populatie vast in `pipeline/populatie-correcties.json`:

`{"pubs": {"<link zonder https:// en www., kleine letters>": {"gmin": 0, "gmax": 3.0, "gmed": 2.1, "nmax": 3, "bewijs": ["letterlijk fragment uit de publicatie"], "door": "ronde JJJJ-MM-DD"}}}`

- `gmax`/`gmin`: het insluitcriterium voor tumorgrootte in cm (niet de marge, naald of ablatiezone);
  `gmed`: gerapporteerde mediaan of gemiddelde; `nmax`: maximaal aantal laesies. Laat weg wat de
  publicatie niet noemt; verzin of schat niets.
- Bij een meta-analyse: de grens van de vraagstelling (bijvoorbeeld "HCC ≤3 cm"), niet die van losse studies.
- Klopt de automatische waarde niet, dan corrigeer je haar hier; is er geen groottecriterium, leg dan
  `{"geen": true}` vast zodat de automatische waarde vervalt.
- Per run: alle publicaties die je opneemt, plus tien bestaande op je kaart(en) die nog `bron: auto` hebben.


## Samenvatting per vergelijking (`vgl_sam`)

Op elke behandelpagina staat per vergelijking (bijvoorbeeld ablatie tegenover chirurgie) eerst een korte
samenvatting van wat de studies samen laten zien; de studies zelf klapt de lezer daaronder open. Schrijf of
actualiseer die samenvatting voor elke vergelijking op je kaart(en) met minstens twee studies, in
`cards.<id>.nl.vgl_sam` en `cards.<id>.en.vgl_sam`, met als sleutel de twee behandelingen zoals in
`data/vergelijkingen.json` (ablatievormen samengenomen als `ablatie`), bijvoorbeeld `"ablatie|chirurgie"`.

- Drie tot vier zinnen, als hoogleraar: begin bij het sterkste bewijs (RCT, dan meta-analyse, dan gecorrigeerd
  cohort), noem de studie bij naam of eerste auteur en geef het kerngetal.
- Benoem tegenstrijdige en voor de interventie ongunstige uitkomsten even duidelijk, en verklaar een verschil
  alleen als de studies dat zelf doen (bijvoorbeeld tumorgrootte, selectie, tijdperk).
- Geen aanbeveling voor een patiënt; alleen wat de studies laten zien en waar het bewijs ophoudt.
- Alleen studies die op de kaart staan; komt er een studie bij of valt er een af, herzie dan de samenvatting.


## Toon nalopen

Loop bij elke run de teksten van je kaart(en) na op te stellige formuleringen (redactiegids, "Toon: voorzichtig
waar het bewijs dat is") en zwak ze af tot wat het bewijs draagt. Dit telt als tekstwijziging.

## Plaats in de richtlijnen (`gl_kort`)

Schrijf per ronde voor de behandelde kaart een `gl_kort` volgens de redactiegids (sectie "Plaats in de richtlijnen").
Lees elke richtlijn na bij de bron; werk daarbij ook het "Standpunt" en de datum in `guides` bij als die verouderd
of te algemeen zijn.


## Voordelen van IR bijhouden
Komt er bij een pagina een nieuwe vergelijkende studie, kostenstudie of studie over opname, complicaties of herstel
bij, kijk dan of `sterk` daardoor beter onderbouwd kan worden of een kanttekening nodig heeft. Volg daarbij de
voordelencheck uit `paginamodel.md` (stap 3c): alleen onderbouwde punten, getallen van beide armen, en een
kanttekening als het alternatief op een punt beter is.


## Cureren (elke run)
Lees `data/omvang.json`. Staat een pagina die je in deze run naloopt in `te_groot`, breng die dan eerst binnen de
grenzen volgens de redactiegids ("Cureren: behapbaar blijven"), in beide talen. Draai daarna
`python3 pipeline/omvang.py` om te controleren.
