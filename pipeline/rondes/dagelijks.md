# Dagelijkse scan

Elke dag. Doel: nieuw verschenen literatuur binnen een dag oppikken. Lees eerst
`gemeenschappelijk.md`; dit bestand zegt alleen wat deze ronde anders doet.

## Venster

Kijk naar publicaties vanaf drie dagen voor vandaag. De overlap vangt wat een
eerdere dag miste; `gezien.json` voorkomt dubbel werk.

## Stappen

1. Per tijdschrift uit groep A en groep B (`gemeenschappelijk.md`, paragraaf 3):
   haal de nieuw verschenen artikelen op in het venster. Groep A filter je ruim,
   groep B streng op de interventietermen.
2. Per kaart: een of twee zoekopdrachten op onderwerp in OpenAlex in hetzelfde
   venster, met de Engelse zoektermen van de kaart. Dit vangt de grote
   open-access bladen en alles buiten de lijsten.
3. Haal alles weg wat al op de site of in `gezien.json` staat.
4. Alleen voor wat overblijft haal je citatie en abstract op en verifieer je de
   getallen. Werk volgens `gemeenschappelijk.md`, paragrafen 4 tot en met 7.
5. Kijk ook in `verwacht.json` of een aangekondigde publicatie inmiddels is
   verschenen. Zo ja, verwerk hem en haal hem uit `verwacht.json`.

## Grenzen

Maximaal 8 publicaties en 6 tekstwijzigingen per dag. Vind je meer, neem dan de
sterkste op en zet de rest in `gezien.json` met besluit `uitgesteld`, zodat de
volgende dag ze oppakt.

## Melden

Overzicht als `scan-JJJJ-MM-DD.md`, alleen als er iets gepubliceerd is of als
er iets misging. Een dag zonder vondsten meld je niet; die staat alleen in
`status.json` onder de sleutel `dagelijks`.
