# Archiefronde (tijdelijk, tot het archief is afgewerkt)

Doel: de dertig jaar literatuur in het archief afwerken op het niveau van een hoogleraar
interventieradiologie, zodat elke kaart volledig is. Deze ronde draait tijdelijk vaak
(elk uur, dag en nacht) en zet zichzelf uit als er niets meer openstaat.

Lees eerst `gemeenschappelijk.md` (regels, publiceren, status) en in `pipeline/redactiegids.md`
het onderdeel "Kritische beoordeling: lezen als hoogleraar interventieradiologie".

## Bronnen

- `data/archief/overzicht.json`: per kaart alle ingesloten, nog niet beoordeelde publicaties,
  niveau A eerst. Velden: `niveau`, `opzet`, `n`, `studies`, `vergelijkend`, `tijdperk`,
  `lijkt_op` (lijkt op een site-publicatie), `mogelijk_zelfde_cohort_als`, `bron` ("sneeuwbal").
- Abstract: `data/archief/screening/JJJJ.json` (zoek op doi of pmid) of `data/archief/gemist.json`.
- Volledige tekst (open access, niveau A): `data/archief/volledig/index.json` geeft per PMID het
  PMCID; het bestand `data/archief/volledig/<PMCID>.json` heeft methoden, resultaten, discussie
  en tabellen. Gebruik die als ze er zijn: lees uitval, complicaties, subgroepen en follow-up
  in de tekst, niet alleen in het abstract.
- `data/archief/grens.json`: grensgevallen van de automatische screening.
- `pipeline/gezien.json`: alles wat al beoordeeld is. Sla elk item over dat daar al staat
  (het overzicht wordt niet na elke ronde opnieuw gemaakt).

## Twee werkers per run (parallel)

Sinds 24 december 2026 draait deze geplande taak **één keer per nacht** met **twee werkers** (zuiniger met het
gebruikstegoed; Kenneth). Jij bent de coördinator.

1. Kloon zoals de opdracht zegt en lees de bronnen hieronder.
   - **Werker 1, niveau A:** de kaart die als eerste aan de beurt is volgens stap 1 van de werkwijze (meest recente
     jaar met open niveau-A-items, daarbinnen de kaart met de meeste open items). Kaarten over behandelingen die
     het AVL niet aanbiedt (HCC, cholangiocarcinoom, prostaat, IRE, leverperfusie) komen pas aan de beurt als
     de andere kaarten geen open niveau-A-items meer hebben.
   - **Werker 2, grensgevallen:** tot 40 grensgevallen (stap 3), nieuwste jaar eerst, in de volgorde: sterke
     opzet, dan n rond de grens, dan opzet onbekend met een kaarthint, dan de rest. Zo worden de grensgevallen
     geleidelijk afgewerkt.
   - Zijn er geen open niveau-A-items meer, dan doen beide werkers grensgevallen (verdeel op jaar).
2. Maak per werker een eigen kopie van de kloon: `cp -a <kloon> /tmp/werker1` tot en met
   `/tmp/werker2` (de push-URL zit in de kopie; zet het token nergens anders neer en geef het
   nooit door in een opdracht aan een werker).
3. Start de twee werkers tegelijk met de Agent-tool (subagent_type general-purpose, op de
   achtergrond). Geef elke werker: zijn map, zijn kaart (of "grensgevallen"), en de opdracht om
   `pipeline/rondes/gemeenschappelijk.md` en `pipeline/rondes/archief.md` (onderdeel "Werkwijze
   per run", stap 2 tot en met 5) uit te voeren voor alleen die kaart, te publiceren met
   `python3 pipeline/veilig_publiceren.py`, `pipeline/status.json` niet aan te raken, en terug te
   melden: beoordeeld, opgenomen, gezien_archief, afgewezen, tekstwijzigingen en eventuele
   CONFLICTEN of fouten. Een werker start zelf geen nieuwe werkers.
4. Wacht tot alle werkers klaar zijn. Haal daarna `main` opnieuw op, tel het aantal open
   items opnieuw en werk `pipeline/status.json` één keer bij (stap 6), met de totalen en per
   werker de kaart en aantallen. Publiceer met `veilig_publiceren.py`.
5. Is de Agent-tool niet beschikbaar, werk dan zoals hieronder in één portie (één kaart) en
   noem dat in de status.

## Werkwijze per run

Let op de omvang: neem je een studie op, werk dan de bestaande themaregel of vergelijking bij in plaats van een
regel toe te voegen (redactiegids, "Cureren: behapbaar blijven"). De literatuur mag groeien, de zichtbare tekst niet.

1. **Van nieuw naar oud.** De recentste literatuur moet het eerst op de site staan. Bepaal over
   alle kaarten het meest recente publicatiejaar waarin nog open niveau-A-items staan (na aftrek
   van `gezien.json`). **Kies de kaart** met de meeste open niveau-A-items in dat jaar. Werk in
   deze run alleen aan die kaart; zo blijft de beoordeling consistent en zie je dubbele cohorten
   en tegenstrijdige resultaten naast elkaar. Pas als een jaar over alle kaarten is afgewerkt,
   ga je naar het jaar ervoor.
2. **Beoordeel tot 40 items van niveau A** van die kaart, nieuwste jaar eerst (zo sorteert het
   overzicht ze; binnen een jaar de hoogste score eerst). Heeft de kaart in het gekozen jaar
   minder dan 40 open items, ga dan op dezelfde kaart door met het jaar ervoor. Een oudere studie
   die je daarbij tegenkomt als bron van een nieuwere (de oorspronkelijke RCT achter een
   meta-analyse of een langetermijnrapportage) mag je meteen meenemen. Per item:
   - Klopt de automatische screening? Opzet, n, kaart en of het echt over de interventie
     van de kaart gaat. Corrigeer in je besluit als dat niet zo is.
   - Beoordeel de studie (opzet, selectie en confounding, vergelijkingsarm, eindpunten,
     follow-up, verlies, tijdperk en techniek, belangenverstrengeling). Weeg ongunstige
     uitkomsten voor IR even zwaar als gunstige.
   - `mogelijk_zelfde_cohort_als`: zoek uit of het hetzelfde cohort is. Neem dan alleen de
     meest complete of recente publicatie op en noem de andere in de reden.
   - Besluit:
     - `opgenomen`: de studie verandert of versterkt het bewijsbeeld op de kaart (een RCT of
       meta-analyse die er nog niet staat, een vergelijkende studie, de grootste of langste
       serie, een belangrijke negatieve uitkomst, of een mijlpaal). Verwerk volgens
       `gemeenschappelijk.md` §4 tot en met §7, met cijfers in de resultaatregel.
     - `gezien_archief`: degelijk, maar voegt niets toe aan wat er al staat (reden: welke
       publicatie op de kaart hetzelfde al beter laat zien).
       Controleer met een script dat elke publicatie die je in die reden noemt werkelijk in `core`
       of `latest` van die kaart staat (zelfde opzet: een meta-analyse is geen RCT). Staat er voor die
       vraag nog geen meta-analyse op de kaart, dan is de beste meta-analyse met getallen `opgenomen`,
       niet `gezien_archief` (steekproef 2026-12-25: DEB-TACE tegen cTACE).
     - `afgewezen`: methodologisch te zwak, verkeerde populatie of interventie (reden).
   - Leg elk besluit vast in `gezien.json` met `"bron": "archief"`.
3. **Grensgevallen**: beoordeel daarna tot 20 items uit `grens.json` (eerst
   "sterke opzet maar geen kaart op regels", en daarbinnen de nieuwste eerst). Hoort het bij een kaart, beoordeel het dan als
   in stap 2; hoort het bij geen kaart, zet het in `gezien.json` als `afgewezen` met reden
   `geen kaart: <onderwerp>` (de verkenningsronde telt die).
4. **Grenzen per run**: maximaal 6 publicaties opnemen en 6 tekstwijzigingen. Nieuwe kaarten
   maak je hier niet. Bij twijfel over een kaarttekst: niet wijzigen, wel noemen in het verslag.
5. **Publiceren**: altijd met `python3 pipeline/veilig_publiceren.py "boodschap"`, zoals in
   `gemeenschappelijk.md` §7 (andere rondes werken tegelijk).
6. **Status**: werk `pipeline/status.json` bij onder `"archief"` met datum, kaart, aantallen
   (beoordeeld, opgenomen, gezien_archief, afgewezen) en het aantal open niveau-A-items en
   grensgevallen dat overblijft over alle kaarten.

## Klaar

Staan er over alle kaarten geen open niveau-A-items en geen open grensgevallen meer, dan is
het archief afgewerkt. Schrijf dat in `status.json` (`"archief": {"klaar": true, ...}`),
stuur een PushNotification "Archief afgewerkt" met de totalen, en zet daarna deze geplande taak
uit met update_trigger (enabled: false). Niveau B en C komen daarna aan bod in de gewone
kaartenronde, waar de kaart op een punt dun is.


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
