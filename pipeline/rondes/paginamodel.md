# Inhaalslag paginamodel (tijdelijk)

Doel: elke behandelpagina op het niveau van de voorbeeldpagina `crc-ablatie`. Zes pagina's per run, elk door een eigen werker, grondig.
Lees eerst `gemeenschappelijk.md` en in `pipeline/redactiegids.md` de secties "Opbouw van een behandelpagina:
één feit, één plek", "Kernboodschap en 'Kracht van IR': geen overlap", "Toon: voorzichtig waar het bewijs dat is",
"Plaats in de richtlijnen" en "Kritische beoordeling". Lees in `kaarten.md` de sectie `vgl_sam`. Bekijk daarna
`crc-ablatie` in `content.json` (nl en en, plus `pos.crc-ablatie`) als voorbeeld van het eindresultaat.

## Welke pagina

Neem in `pipeline/paginamodel.json`, in deze volgorde:
1. de eerste pagina met `"status": "af"` zonder `"opzet2": true`: die krijgt alleen stap 5 (omzetten naar de nieuwe
   opzet), plus wat daarvoor nodig is;
2. anders de eerste pagina met `"status": "open"`: alle stappen, met stap 5 als afsluiting.
Neem zo de eerste **zes** pagina's (minder als er minder over zijn). De inhaalslag is pas klaar (`klaar: true`) als elke pagina `af` is én `opzet2: true` heeft.

## Zes werkers per run (parallel)

Kenneth wil alle pagina's snel in de nieuwe opzet (19-12-2026). Jij bent de coördinator.
1. Kloon zoals de opdracht zegt. Kies de zes pagina's (zie hierboven).
2. Maak per werker een eigen kopie van de kloon: `cp -a <kloon> /tmp/werker1` tot en met `/tmp/werker6` (de push-URL
   zit in de kopie; zet het token nergens anders neer en geef het nooit door in een opdracht aan een werker).
3. Start de werkers tegelijk met de Agent-tool (subagent_type general-purpose, op de achtergrond). Geef elke werker:
   zijn map, zijn ene pagina, en de opdracht om `pipeline/rondes/gemeenschappelijk.md` en dit bestand uit te voeren
   voor alleen die pagina (een pagina `af`: alleen stap 5; een pagina `open`: alle stappen en dan stap 5), te
   publiceren met `python3 pipeline/veilig_publiceren.py`, en terug te melden: wat er gewijzigd is, welke ongunstige
   studie zichtbaar staat, wat niet te onderbouwen was, en eventuele CONFLICTEN of fouten. Een werker raakt alleen
   zijn eigen pagina aan, in `paginamodel.json` alleen zijn eigen regel, en start zelf geen werkers.
4. Wacht tot alle werkers klaar zijn. Haal `main` opnieuw op en controleer per pagina: `lay: 2` in beide talen,
   `python3 pipeline/omvang.py` zonder overschrijding, en dat elke vergelijking met een RCT, meta-analyse of
   gecorrigeerd cohort een `vgl_sam` heeft. Herstel wat ontbreekt en publiceer.
5. Is de Agent-tool niet beschikbaar, doe dan één pagina zelf en noem dat in de melding.
Kwaliteit gaat voor snelheid: een werker die een getal niet bij de bron of op de pagina kan terugvinden, laat het weg.

## Stappen

1. **Richtlijnen (`gl_kort`).** Open elke richtlijn uit `guides` bij de bron (richtlijnpagina, artikelpagina van
   de uitgever, of het abstract) en schrijf per richtlijn één tot drie zinnen: de aanbeveling zelf, indicatie,
   grenzen, contra-indicaties, en vergoeding als de richtlijn die noemt. Ook ongunstige punten. Werk het
   "Standpunt" en de datum in `guides` bij als ze te algemeen of verouderd zijn. Is een richtlijn niet te openen,
   schrijf dan alleen een `gl_kort` als het bestaande standpunt al concreet is; anders laat je hem weg en noteer
   je de richtlijn in `notities`. Verzin nooit wat een richtlijn zegt.
2. **Vergelijkingen (`vgl_sam`).** Voor elke vergelijking op de pagina (`data/vergelijkingen.json`, sleutel zoals
   op de site: ablatievormen samen als `ablatie`, bijvoorbeeld `ablatie|chirurgie`) met minstens twee studies:
   drie tot vier zinnen, sterkste bewijs eerst, studie bij naam, kerngetal, ongunstige uitkomsten even duidelijk.
   Bij één studie mag het ook, met de zin "Dit berust op één studie." Schrijf daarnaast per vergelijkende studie een
   regel in `vgl_res` volgens de redactiegids ("Resultaten per vergelijking"), met hooguit één groene markering voor
   een werkelijk gunstige bevinding en ongunstige uitkomsten onverkort.
3. **Kracht van IR (`sterk`).** Twee tot vier punten over wat de behandeling patiënt en zorg bespaart
   (complicaties, opname, herstel, kosten, herhaalbaarheid, verdoving), elk een volle zin met vet kopje, de
   cijfers van beide behandelingen naast elkaar en de studie bij naam; bronnen in `sterk.bronnen`. Alleen getallen
   die letterlijk in een abstract of volledige tekst in de repo staan, of die je bij de bron hebt nagelezen. Is er
   geen vergelijkend getal, dan een eigenschap zonder getal, of geen blok. Nooit overleving of lokale controle hier.
3b. **Kosten en maatschappelijke waarde.** Zoek per pagina gericht naar kostenstudies en kosteneffectiviteit
   tegenover het belangrijkste alternatief (chirurgie, ook robot- of VATS-chirurgie, radiotherapie, systemische
   therapie): in de archiefbestanden (`data/archief/screening/JJJJ.json`, titels en abstracts met cost, economic,
   cost-effectiveness, QALY, charges, reimbursement, length of stay, resource use) en met WebSearch ("<behandeling>
   cost analysis", "cost-effectiveness <behandeling> versus <alternatief>", "hospital costs", "Medicare"). Neem de
   sterkste studies op en gebruik ze in Kracht van IR, relatief uitgedrukt (percentage of verhouding, zie redactiegids "Kosten en opnameduur"), met het land, en de kanttekening als de groepen sterk verschillen in selectie. Ook andere praktische voordelen horen hier
   als ze onderbouwd zijn (bijvoorbeeld een biopt in dezelfde sessie, herhaalbaarheid, dagbehandeling).
3c. **Voordelencheck (elke pagina, verplicht).** Loop voor de behandeling tegenover elk alternatief op de pagina deze
   lijst langs en zoek per punt gericht bewijs (archief en WebSearch, ook in chirurgische, orthopedische,
   radiotherapie- en gezondheidseconomische tijdschriften): opnameduur en ligdagen; complicaties, infecties en
   wondproblemen; bloedverlies en transfusies; algehele anesthesie of sedatie; herstel en terugkeer naar dagelijks
   leven; tijd tot (her)start van systemische therapie of radiotherapie; behoud van orgaanfunctie (nier, long, lever);
   herhaalbaarheid; behandeling als dagbehandeling of poliklinisch; weefseldiagnose in dezelfde sessie; behandelbaar
   als chirurgie of radiotherapie niet kan; kosten. Een punt komt alleen in `sterk` als een studie het onderbouwt,
   met de getallen van beide armen of, zonder vergelijking, het getal van de IR-behandeling met de studie bij naam.
   Spreekt het bewijs een voordeel tegen, of is het alternatief op een punt beter, zet dat dan als laatste punt
   "<b class=\"kant\">Kanttekening</b>" (grijs) erbij. Leg in `notities` vast welke punten je zocht en niet kon onderbouwen. Pagina's die
   al af zijn maar nog geen voordelencheck hebben (`voordelen` false in paginamodel.json), krijgen deze stap
   alsnog in een eigen run, vóór de volgende open pagina.
3d. **Resultaten ordenen.** Breng `results` terug tot hooguit zes themaregels en verplaats vergelijkende
   studies naar `vgl_sam` en `vgl_res` (redactiegids "Resultaten: overzicht, geen oerwoud").
3d2. **Indeling per indicatie.** Heeft de pagina meerdere indicaties, deel `Resultaten` dan in met `res_groepen` en
   `vgl_pop` (redactiegids "Resultaten per indicatie").
3e. **Cureren.** Breng de pagina binnen de grenzen van de redactiegids ("Cureren: behapbaar blijven") en
   controleer met `python3 pipeline/omvang.py`. Pagina's die al af zijn maar in `data/omvang.json` onder
   `te_groot` staan, krijgen deze stap alsnog, net als de voordelencheck.
4. **Ontdubbelen.** Loop de pagina van boven naar beneden volgens de tabel in de redactiegids:
   - `bl`: eerste alinea één of twee zinnen (plaats, drempel, sterkste bewijs bij naam); wat dieper gaat mag in
     een tweede alinea, maar geen getal dat elders staat.
   - `pos.g`: kort houden; `pos.l` leeg zodra `crit`/`lim` de grens noemen; `pos.v` mag blijven als bron, de site
     verbergt hem zodra er `vgl_sam` is.
   - `crit` en `lim`: elk punt één keer, niet aan beide kanten; `lim` hooguit vier punten.
   - `results`: alleen wat niet al in `vgl_sam` staat.
   - `alts`: wanneer het alternatief in beeld komt, geen uitkomsten van deze behandeling.
   - Toon: zwak te stellige zinnen af tot wat het bewijs draagt.
5. **Beide talen** gelijk houden: dezelfde getallen en dezelfde strekking in nl en en.
6. **Controle** voor publiceren: content.json is geldige JSON; elk getal in `bl`, `sterk`, `vgl_sam` en `results`
   staat in een bron op de pagina of in de repo; geen em-dashes; `node bouw-offline.js` en `node bouw-stubs.js`
   draaien zonder fout.
   Elke verwijzing in de tekst (`Auteur et al., Tijdschrift JJJJ`, `(JVIR 2024)` of een studienaam) moet naar een
   publicatie in `core`, `latest` of `ongoing` van deze pagina wijzen: de site maakt er dan vanzelf een klikbare link
   van. Staat de geciteerde studie niet in de lijst, voeg haar dan toe (met samenvatting) of haal de verwijzing weg.
   Noem bij twee publicaties uit hetzelfde tijdschrift en jaar ook de eerste auteur, anders is de link niet eenduidig.
7. **Vastleggen** in `pipeline/paginamodel.json` (en de datum in `pipeline/nagelopen.json`): `status` "af", `datum`, en in `notities` wat niet lukte
   (richtlijn niet te openen, geen getal voor Kracht van IR gevonden). Publiceer zoals in `gemeenschappelijk.md` §7.
   Status onder de sleutel `paginamodel` in `pipeline/status.json`.

Geen grens op het aantal tekstwijzigingen voor deze pagina: het is een herziening. Nieuwe publicaties neem je in
deze run niet op (dat doen de andere rondes); ontbreekt er naar je oordeel een sleutelstudie, noteer die dan in
`notities`.

## Klaar

Staat geen enkele pagina meer op `open`: zet `"klaar": true`, stuur een PushNotification "Inhaalslag
paginamodel klaar" met het aantal pagina's en de open notities, en zet het schema van de geplande taak
"interventieoncologie.nl - per kaart (wo)" terug naar één keer per dag met update_trigger:
`cron_expression: "CRON_TZ=Europe/Amsterdam 47 5 * * *"`.

## Stap 5: omzetten naar de nieuwe paginaopzet (`lay: 2`)

Kenneth heeft de opzet van `long-ablatie` en `crc-ablatie` goedgekeurd voor alle pagina's. Bekijk die twee in
`content.json` (nl en en) als voorbeeld en lees in de redactiegids "Nieuwe paginaopzet (`lay: 2`)", "Welke studies
dragen de pagina", "Cureren" en "Kosten en opnameduur". Zet daarna op de pagina, in beide talen:
- `lay: 2`, `naam_kort` en een concrete `grade` ("Bewijs: ...", in woorden wat er is en wat ontbreekt);
- `bl`: eerste alinea één korte zin met de boodschap; tweede alinea twee tot vier zinnen die het dragende bewijs
  bij naam noemen (trial of meta-analyse, eerste auteur, tijdschrift, jaar) en de grens van de indicatie;
- `sterk.kort`: hooguit drie `[trefwoord, halve zin met een getal van beide kanten of een verhouding]`; alleen wat
  in `sterk.punten` onderbouwd is;
- `nl_regel`: alleen als er een Nederlandse richtlijn of een vergoedingsstandpunt op de pagina staat: één of twee
  zinnen, beginnend met `<b>In Nederland</b>`, met een link naar de richtlijn;
- `crit` en `lim`: elk hooguit drie korte regels, klinische criteria en grenzen, elk met bron;
- `res_groepen` per indicatie (bij één indicatie: indelen naar wat klinisch onderscheidt, bijvoorbeeld grootte of
  resectabel tegen irresectabel), met als laatste "Veiligheid en techniek"; per groep hooguit vier `regels`
  (`m`, `g`, `b` met eerste auteur, tijdschrift en jaar) uit de sterkste studies met de huidige techniek, en
  `vgl_sam` per vergelijking als object (`k`, `o`, `p`, `l`, `b`, `n`); `vgl_pop` koppelt elke vergelijkende
  studie aan een groep. Een vergelijking zonder `vgl_sam` wordt niet getoond: geef elke vergelijking met een RCT,
  meta-analyse of gecorrigeerd cohort een `vgl_sam`, ook als de uitkomst ongunstig is;
- `res_noot`: de kanttekening bij het bewijs in één of twee zinnen.
Elke uitspraak met een getal heeft eerste auteur, tijdschrift en jaar tussen haakjes, in een vorm die de site
herkent (zoals op de voorbeeldpagina's). Gebruik alleen getallen die al op de pagina staan of die je bij de bron
naleest. Controleer na afloop met `python3 pipeline/omvang.py` en zet in `paginamodel.json` `"opzet2": true`.
Laat `results`, `vgl_res` en de literatuur intact.

Extra bij stap 5 (geleerd op `lymfocele` en `bot-consolidatie`, bekijk die als voorbeeld bij dun bewijs of een
palliatieve behandeling; zie ook de redactiegids "Nieuwe opzet bij dun bewijs"):
- Een vergelijking als object kent naast `o`, `p`, `l`, `b` ook `f` (pijn en functie) en `h` (heringrepen). Gebruik
  wat bij de behandeling past; bij palliatieve behandelingen meestal `f`, `h` en `b`.
- Verschijnt een vergelijkingsblok niet, dan herkent `data/vergelijkingen.json` de studie niet als vergelijking: leg
  haar vast in `pipeline/vergelijkingen-correcties.json` (`vs`, `reden`, `door`) en draai `python3 pipeline/vergelijkingen.py`.
  De sleutel van `vgl_sam` is familie(a)|familie(b), bijvoorbeeld `cement|chirurgie`.
- Vul bij literatuurrijen zonder eerste auteur de auteur aan (veld 6) na controle bij de bron, zodat de verwijzing klikbaar is.
- `centrum` blijft onaangeroerd; de site toont het zelf onder de voordelen.
- Geen richtlijn op de pagina: dat onderdeel verdwijnt vanzelf; maak geen `nl_regel`.
