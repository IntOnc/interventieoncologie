# Inhaalslag paginamodel (tijdelijk)

Doel: elke behandelpagina op het niveau van de voorbeeldpagina `crc-ablatie`. Eén pagina per run, grondig.
Lees eerst `gemeenschappelijk.md` en in `pipeline/redactiegids.md` de secties "Opbouw van een behandelpagina:
één feit, één plek", "Kernboodschap en 'Kracht van IR': geen overlap", "Toon: voorzichtig waar het bewijs dat is",
"Plaats in de richtlijnen" en "Kritische beoordeling". Lees in `kaarten.md` de sectie `vgl_sam`. Bekijk daarna
`crc-ablatie` in `content.json` (nl en en, plus `pos.crc-ablatie`) als voorbeeld van het eindresultaat.

## Welke pagina

Neem in `pipeline/paginamodel.json` de eerste pagina met `"status": "open"`. Werk alleen aan die pagina.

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
