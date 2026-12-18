# Weekronde maandag: richtlijnen

Lees eerst `gemeenschappelijk.md`.

Een gewijzigde richtlijn raakt de kaarten harder dan welke studie ook.

0. Handel in `data/taken.json` alle taken van soort `richtlijn_gewijzigd` en
   `link_kapot` af. Bij een herziene richtlijn noemt `steunt_op` de
   site-publicaties waarop hij steunt.
1. Lees `data/bronnen/richtlijnen.json` (op maandagnacht ververst). Elke link met
   `gewijzigd: true` (andere paginatitel of een nieuwer jaartal) bekijk je: is er
   een nieuwe versie, wat veranderde er voor de interventie? Links met
   `bereikbaar: false` controleer je; is de richtlijn verhuisd, vervang dan de link.
   `hash_anders` zonder `gewijzigd` is meestal ruis.
2. Lees in `data/bronnen/nieuw.json` de items met `richtlijn: true`: nieuwe
   richtlijnen, consensusdocumenten en standards of practice uit de gevolgde
   bladen en PubMed.
3. Kijk daarnaast, als WebFetch of WebSearch werkt (zie `gemeenschappelijk.md`,
   2b), bij deze bronnen of er een nieuwe of herziene richtlijn is die bij een
   kaart hoort. Lukt dat niet, noteer het en baseer je op stap 1 en 2:

- ESMO Clinical Practice Guidelines (esmo.org/guidelines)
- EASL Clinical Practice Guidelines (easl.eu) en de BCLC-update
- EAU-richtlijnen (uroweb.org)
- NICE Interventional Procedures Guidance (nice.org.uk, type IPG): beoordeelt
  per interventie de veiligheid en effectiviteit en is daarmee een van de
  meest directe bronnen voor deze site
- CIRSE Standards of Practice en CIRSE-richtlijnen (cirse.org, en CVIR)
- SIR-richtlijnen en quality improvement guidelines (sirweb.org, en JVIR)
- Richtlijnendatabase (richtlijnendatabase.nl), de Nederlandse richtlijnen
- ASCO-richtlijnen (asco.org) en, waar openbaar, NCCN-samenvattingen
- Vergoedingsstatus in Nederland bij het Zorginstituut (zorginstituutnederland.nl),
  als een kaart daar iets over zegt

Per richtlijn: is er een nieuwere versie dan op de kaart, wat is er veranderd in
de aanbeveling voor de interventie, en welke kaarten raakt het. Werk de kaart bij
volgens `gemeenschappelijk.md`, paragraaf 5. Een achterhaald jaartal of
versienummer in de tekst is altijd een tekstwijziging.

Overzicht als `ronde-richtlijnen-JJJJ-MM-DD.md`, met bovenaan een blok
RICHTLIJNWIJZIGINGEN. Status onder de sleutel `richtlijnen`.
