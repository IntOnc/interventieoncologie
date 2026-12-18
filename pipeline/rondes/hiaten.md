# Maandronde kennishiaten (privé)

Deze ronde is privé. Niets van wat je hier maakt gaat in het repo, op de site of in
een commit: het repo is openbaar. Je kloont alleen om te lezen.

Kenneth wil eerst zelf zien of een hiaat een eigen onderzoek of publicatie waard is.

## Werkwijze

1. Draai `python3 pipeline/hiaten.py /tmp/hiaten.json` in de kloon. Lees daarnaast
   `pipeline/redactiegids.md`, onderdeel "Kritische beoordeling".
2. Beoordeel per kaart, als hoogleraar interventieradiologie, waar het bewijs tekortschiet.
   Drie soorten hiaten:
   - **Vergelijking zonder goed bewijs**: twee behandelingen die beide in de richtlijn
     of in `alternatieven` staan voor dezelfde patiënt, zonder RCT, meta-analyse of
     gecorrigeerd cohort. Ook binnen de interventieradiologie (microwave tegenover
     cryo, TACE tegenover TARE) en technische vragen (marge, navigatie, dosimetrie).
     Niet te ver gezocht: er moet klinische twijfel bestaan over de keuze.
   - **Review die verouderd is**: laatste meta-analyse ouder dan vijf jaar en
     `publicaties_na_laatste_meta` aanzienlijk.
   - **Review die ontbreekt**: veel cohorten, nooit gepoold.
   Een vraag waar een lopende RCT op zit (`lopende_trials`) is geen hiaat; noem hem
   onder "wordt onderzocht".
3. Kies de tien sterkste hiaten. Per hiaat: de vraag (PICO in één zin), waarom het
   ertoe doet voor patiënt en zorg, wat er al is, welk onderzoek hem beantwoordt
   (systematische review, registerstudie, RCT, ook haalbaarheid in Nederland en een
   mogelijke rol voor het Antoni van Leeuwenhoek), en hoe groot de kans is dat een ander
   hem al oppakt.
4. Lever het resultaat als privé Claude Doc "Kennishiaten interventieoncologie,
   JJJJ-MM" en stuur een PushNotification met de drie sterkste in één regel elk.
   Houd een lijst bij van hiaten die vorige maand ook al genoemd werden; markeer wat
   nieuw is.
