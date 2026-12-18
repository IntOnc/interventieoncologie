# Dagelijkse scan

Elke dag. Doel: alles wat nieuw in de bronnen verschijnt binnen een dag oppikken,
ook als een eerdere dag mislukte. Lees eerst `gemeenschappelijk.md`; dit bestand
zegt alleen wat deze ronde anders doet.

## Venster

- Begin bij `venster_tot` van de laatste geslaagde run onder `rondes.dagelijks`
  in `status.json`, min drie dagen overlap. Is er geen geslaagde run, of ligt die
  meer dan dertig dagen terug, begin dan dertig dagen voor vandaag.
- Zoek op de datum waarop een artikel aan de index is toegevoegd, niet op de
  publicatiedatum. Veel artikelen worden pas dagen of weken na hun
  publicatiedatum geindexeerd en zouden anders tussen de rondes door vallen.
  Crossref: `from-created-date`. OpenAlex: probeer `from_created_date`; geeft
  dat een fout, gebruik dan `from_publication_date` met een venster van dertig
  dagen en laat `gezien.json` het dubbele wegfilteren.
- Op zondag is het venster altijd dertig dagen: een wekelijks vangnet.

## Stappen

1. Tijdschriften: alle ISSN's uit groep A en groep B in `gemeenschappelijk.md`,
   gecombineerd per vijf of zes in een Crossref-opvraag, in pagina's van 40.
   Groep A filter je ruim, groep B streng op de interventietermen.
2. Onderwerp: per orgaan (zie `organs` in `content.json`) een of twee
   OpenAlex-zoekopdrachten die de Engelse zoektermen van de kaarten van dat orgaan
   bundelen, in hetzelfde venster. Dit vangt de grote open-access bladen en alles
   buiten de lijsten.
3. Haal alles weg wat al op de site of in `gezien.json` staat. Pas daarna haal je
   citatie, PMID en abstract op, alleen voor wat overblijft.
4. Verwerk volgens `gemeenschappelijk.md`, paragrafen 4 tot en met 7.
5. Kijk in `verwacht.json` of een aangekondigde publicatie inmiddels verschenen
   is. Zo ja, verwerk hem en haal hem van de lijst.
6. Kijk in `gezien.json` naar items met besluit `wacht_op_index` of `uitgesteld`
   en probeer die opnieuw.

7. Kijk in `data/kandidaten.json` (wekelijks gevuld door de sneeuwbal-Action uit
   OpenAlex: artikelen die site-publicaties citeren of aanhalen, en recent werk
   van auteurs en instituten van de site). Neem de vijf hoogst gerangschikte
   kandidaten die nog niet op de site of in `gezien.json` staan en beoordeel ze
   als gewone kandidaten; het veld `kaarten` geeft de waarschijnlijke kaarten.
   Kandidaten met route `trial` gaan voor: ze noemen het NCT-nummer van een
   lopende studie op een kaart (veld `nct`). Is het de resultatenpublicatie,
   verplaats de studie dan van `ongoing` naar `core` of `latest` en werk de tekst
   bij; een protocolartikel of review die de studie alleen noemt wijs je af.
   Leg elk besluit vast in `gezien.json`: de sneeuwbal leert daarvan welke routes
   bruikbaar zijn.

## Grenzen

Maximaal 8 publicaties en 6 tekstwijzigingen per dag. Vind je meer, neem dan de
sterkste op en zet de rest in `gezien.json` met besluit `uitgesteld`.

## Melden

Overzicht als `scan-JJJJ-MM-DD.md`, alleen als er iets gepubliceerd is of als er
iets misging. Een dag zonder vondsten staat alleen in `status.json`.
