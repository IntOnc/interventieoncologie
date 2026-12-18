# Dagelijkse scan

Elke dag. Doel: alles wat nieuw in de bronnen verschijnt binnen een dag oppikken.
Lees eerst `gemeenschappelijk.md`; dit bestand zegt alleen wat deze ronde anders
doet. Alles wat je nodig hebt staat in je kloon: de Action `ophalen.py` heeft
vannacht om 01:05 UTC alle bronnen opgehaald.

## Stappen

0. Lees `data/taken.json` en handel de taken met prioriteit 1 af van de soorten
   `teruggetrokken`, `trial_resultaat`, `nieuwe_publicatie` en `kandidaat`, daarna
   `nl_en_verschil` (een verschil in getallen tussen de talen: zoek de juiste waarde
   in het abstract en zet beide talen gelijk).
1. Lees `data/bronnen/verslag.json`. Noteer onder BRONCONTROLE welke bronnen
   vannacht iets opleverden en welke fouten er waren.
2. Lees `data/bronnen/nieuw.json`. Werk de items af van hoog naar laag `score`.
   Het abstract staat erbij; beoordeel daarop. Groep A (interventieradiologische
   bladen) is bijna altijd relevant; `mega` en `overig` beoordeel je extra kritisch
   op opzet en aantal. Items met `richtlijn: true` horen eerder bij de
   richtlijnronde: zet ze in het overzicht, en neem ze op als het een echte
   richtlijn of standard of practice is.
3. Lees `data/bronnen/trials.json`. Een trial met `nieuwe_publicatie: true` of
   `resultaten_gepost: true` die op een kaart onder `ongoing` staat: kijk of de
   nieuwe publicatie de resultatenpublicatie is (in `nieuw.json`, `kandidaten.json`
   of `abstracts.json`). Zo ja, dan verhuist de studie van `ongoing` naar `core`
   of `latest` met een geverifieerde samenvatting.
4. Kijk in `verwacht.json` of een aangekondigde publicatie inmiddels in
   `nieuw.json` staat. Zo ja, verwerk hem en haal hem van de lijst.
5. Kijk in `gezien.json` naar items met besluit `wacht_op_index` of `uitgesteld`;
   staat er inmiddels een abstract in `nieuw.json` of `abstracts.json`, beoordeel
   ze dan opnieuw.
6. Neem uit `data/kandidaten.json` de vijf hoogst gerangschikte kandidaten die
   nog niet op de site of in `gezien.json` staan, en beoordeel ze als gewone
   kandidaten. Route `trial` gaat voor: dat zijn publicaties die het NCT-nummer van
   een lopende studie op een kaart noemen (veld `nct`). Is het de
   resultatenpublicatie, verwerk het zoals in stap 3; een protocolartikel of
   review die de studie alleen noemt wijs je af. Ontbreekt het abstract, kijk dan
   in `abstracts.json`.
7. Verwerk volgens `gemeenschappelijk.md`, paragrafen 4 tot en met 7. Leg elk
   besluit vast in `gezien.json`, ook afwijzingen met hun reden: daarvan leren de
   Action en de sneeuwbal.

## Grenzen

Maximaal 8 publicaties en 6 tekstwijzigingen per dag. Vind je meer, neem dan de
sterkste op en zet de rest in `gezien.json` met besluit `uitgesteld`; ze blijven
dan niet in `nieuw.json` staan, dus noem ze in het overzicht.

Wil je een item later beoordelen, laat het dan gewoon in `nieuw.json` staan (niet
in `gezien.json` zetten): het blijft er 60 dagen.

## Melden

Overzicht als `scan-JJJJ-MM-DD.md`, alleen als er iets gepubliceerd is of als er
iets misging. Een dag zonder vondsten staat alleen in `status.json`.
