# Redactiegids — Interventie Oncologie

Dit is de enige bron voor de huisstijl van de kaartteksten. Lees hem vóór je een
kaarttekst schrijft of wijzigt. Hij geldt voor de redactionele velden in beide
talen: `bl` (kernboodschap), de drie regels van `pos` (g/l/v), `crit`, `results`,
`lim`, `alts` en de `sterk`-callout.

Uitzondering: de losse publicatiesamenvatting (het vierde element van een
literatuurrij) blijft trouw aan het abstract en volgt deze stijlregels alleen
voor zover ze de feiten niet raken. De verwoordingsvrijheid hieronder geldt voor
de kaartteksten, niet voor die samenvattingen.

De machinaal te controleren regels worden afgedwongen door `pipeline/controle.py`
en de checklist in `pipeline/publiceren.md`. Draai die controle vóór het pushen.
De controle faalt hard op een em- of en-dash, een dubbele spatie en een
niet-compacte p-notatie (hoofdletter-P of spaties rond de operator), en
waarschuwt zacht (zonder te falen) bij een kwalitatief uitkomstwoord zonder getal
in de buurt en bij een zin van meer dan 45 woorden in de kernboodschap. Loop die
zachte punten na; ze zijn een uitnodiging om te kwantificeren of te splitsen,
geen verbod.

## 1. Toon en doel

De site toont de onderbouwing van interventieradiologie (IR). De verwoording mag
de sterke kant van IR vooropzetten, zolang er niets wordt weggelaten, verdraaid
of afgezwakt. Eerlijk en pro-IR sluiten elkaar niet uit: het is een kwestie van
volgorde en nadruk, nooit van selectie.

## 2. Opbouw van de kernboodschap (`bl`)

Vaste openingszin. Begin elke kernboodschap met hetzelfde patroon: "[techniek]
is [wat] voor [indicatie met maat]." Zo krijgt de lezer kaart na kaart meteen
houvast.

Bondig. Kort en to-the-point heeft de voorkeur. Elke feitelijke claim, elk getal,
elke p-waarde en elke trialnaam blijft staan, maar bindwoorden en herhaling gaan
eruit. Een kernboodschap van meer dan ongeveer honderd woorden is bijna altijd in
te korten zonder verlies; laat al compacte kaarten met rust.

Witregels tegen lappen tekst. Verdeel een kernboodschap van meer dan twee, drie
zinnen in alinea's. Zet in `bl` een lege regel (twee newlines, `\n\n`) op een
natuurlijk breekpunt, bijvoorbeeld tussen "wat het is" en "het bewijs", of vóór
een losse risico- of nuancezin. De front-end rendert elk door een lege regel
gescheiden blok als een eigen alinea. Houd het aantal alinea's in `nl` en `en`
gelijk en breek nooit midden in een citaat of een getal.

Geen opsomming van primaire-tumortypes. Laat bij een metastase-indicatie de
opsomming van welke primaire tumoren het kan betreffen (long, niercel,
colorectaal, melanoom, enzovoort) weg; die voegt niets toe aan de kernboodschap.

## 3. Getallen, eenheden en vergelijkingen

Kwantificeer vage woorden. Schrijf "hoog", "laag", "klein", "vaak" of "zeldzaam"
nooit zonder het getal uit de bron ernaast, waar de bron dat geeft: "technisch
succes rond 90%", niet "hoog technisch succes"; "zeldzaam (<1%)"; "kleine tumoren
(<5 cm)". De grens of het percentage moet steunen op de literatuur van de kaart;
verzin geen getal. De maat bij "klein" is kaartspecifiek: "(<5 cm)" bij
bijnierablatie, "(tot ongeveer 3 cm)" bij HCC, "(cT1a, ≤4 cm)" bij
niercelcarcinoom. Staat de maat al eerder in dezelfde zin, dan hoef je haar niet
te herhalen.

Vast vergelijkingspatroon. Schrijf een directe vergelijking als "A tegen B:
X% versus Y% (p=…)", met de IR-kant eerst. Gebruik consequent "versus" tussen de
twee cijfers en "tegen" (of "tegenover") om de twee behandelingen te introduceren;
wissel niet af met "vergeleken met" en "ten opzichte van" binnen dezelfde functie.

p-waarden. Schrijf "p=0,005" en "p<0,001" (in het Engels met punt: "p=0.005").
Een kleiner-dan-teken gevolgd door een cijfer (`<5 cm`, `<50%`, `p<0,001`) mag
letterlijk blijven staan; de browser leest dat als tekst, niet als een tag. Zwak
een p-waarde nooit af en laat er nooit een weg.

Decimalen en eenheden. In het Nederlands een komma als decimaalteken (2,7 cm), in
het Engels een punt (2.7 cm). Zet een spatie tussen getal en eenheid (10 mm,
44 maanden). Houd binnen een kaart dezelfde eenheid aan voor dezelfde grootheid.

## 4. Bewijskracht in de verwoording

Laat het werkwoord de opzet verraden. Een gerandomiseerde trial of meta-analyse
"toont", "geeft" of "bevestigt"; een prospectief of retrospectief cohort "wijst
op" of "suggereert". Zo signaleert de zin zelf hoe hard het bewijs is.

Zwak onderbouwd hoort niet in de kernboodschap. Rust een claim op één
retrospectieve studie of een enkel cohort, dan is dat te zwak voor `bl`; laat de
studie in de literatuurlijst staan en zet de nuance hooguit in `results`, met de
opzet expliciet benoemd ("in een retrospectieve studie"). Alleen een RCT of
meta-analyse is sterk genoeg voor een uitspraak in de kernboodschap.

Weeg de klinische context mee. Een techniek die in de richtlijnen en de praktijk
geen gangbare optie is voor een indicatie (bijvoorbeeld cryoablatie bij HCC, dat
op één RCT uit 2015 rust) hoort niet als voorkeur in de kernboodschap, ook niet
als er een positieve trial bestaat.

## 5. Vergelijking met chirurgie, resectie of radiotherapie

Bij een directe vergelijking, in deze volgorde:

- Begin met wat in het voordeel van IR is: gelijkwaardige uitkomst in de subgroep
  waar dat bewezen is (bijvoorbeeld onder een groottegrens), en de voordelen van
  IR zoals minder complicaties, lagere mortaliteit, lagere kosten, minder invasief
  of herhaalbaarheid.
- Noem daarna eerlijk waar de vergelijker beter was, met dezelfde cijfers en
  p-waarden.
- Benoem expliciet de subgroep waarin IR bewezen is en welke grotere of
  moeilijkere groep nog in lopende studies onderzocht wordt.

Voorbeeld. Niet: "chirurgie gaf betere lokale progressievrije overleving
(p=0,021), maar ablatie had de laagste complicatiekans; onder 5 cm geen verschil".
Wel: "onder 5 cm even goede lokale controle als chirurgie en radiotherapie
(p=0,23), met de laagste complicatiekans en kosten; bij grotere laesies bleven
chirurgie en radiotherapie superieur voor lokale progressievrije overleving
(p=0,021)". Dezelfde feiten, andere volgorde.

## 6. Modaliteitsvoorkeur binnen ablatie

Ablatie is geen monoliet: RFA, microwave (MWA), cryoablatie en IRE verschillen
per indicatie. Waar de literatuur laat zien dat één modaliteit voor een
behandeling betere resultaten haalt, benoem dat expliciet, met dezelfde bronregels
als elke andere claim. Is een modaliteit voor een indicatie achterhaald of
verdrongen, zeg dat dan ook, zodat de kaart niet suggereert dat alle
ablatievormen gelijkwaardig zijn.

Een voorkeur staat alleen op de kaart als een opgehaalde bron een vergelijking
onderbouwt, en alleen in de kernboodschap als die bron een RCT of meta-analyse is
(zie sectie 4). Ontbreekt de vergelijking, dan blijft de neutrale formulering
"thermale ablatie (RFA of microwave)" staan.

## 7. Terminologie

Afkortingen exact. RFA is uitsluitend radiofrequente ablatie, MWA is microwave-
of microgolfablatie, TARE en SIRT zijn radio-embolisatie (nooit
chemo-embolisatie), cTACE is conventionele TACE en DEB-TACE de variant met
drug-eluting beads. Koppel een afkorting nooit aan de verkeerde term;
`controle.py` meldt "microgolfablatie (RFA)" en dergelijke.

Eén term per begrip. Gebruik voor hetzelfde begrip steeds dezelfde term en wissel
niet tussen synoniemen. De vaste keuzes: "opnameduur" (niet "ligduur"),
"complicatiekans" (niet "complicatierisico"), "lokale controle" (niet "lokale
tumorcontrole"), "majeure complicaties", "technisch succes".

Bewaar wél de echte verschillen tussen eindpunten. "Lokale controle", "lokaal
recidiefvrije overleving", "progressievrije overleving" en "totale overleving"
zijn geen synoniemen en mogen niet door elkaar worden gebruikt; volg wat de bron
meet. Let ook op het verschil tussen "technisch succes" (de procedure is volgens
plan uitgevoerd) en "technische effectiviteit" (volledige ablatie op de eerste
controle-beeldvorming) — dat zijn twee verschillende eindpunten, geen synoniemen.

Tijdschriftnaam voluit. Zet in het tijdschriftveld de naam voluit; de site kort
hem zelf in via de lijst `afkortingen`. Nooit de afkorting zelf in het veld.

## 8. Visuele middelen

Inline-accent. Zet op de vergelijkingsregel de zinsnede met de gelijkwaardigheid
of het IR-voordeel tussen `<span class="ir">...</span>` voor een rustig groen
accent. Dit is de standaard.

Kracht-van-IR-callout. Op een vlaggenschipkaart met een echte
kop-aan-kop-vergelijking mag daarnaast het veld `sterk` (twee tot vier punten in
beide talen); de punten verschijnen dan zonder eigen kopje binnen de sectie "Positie en kracht", direct onder de kernboodschap.
Schrijf die punten in telegramstijl, niet als volzin, begin waar het kan met de
grens of het getal en benoem de vergelijker: "<5 cm: lokale controle even goed als
chirurgie en radiotherapie", "Solitair ≤5 cm: <50% van de kosten van resectie,
opname 3 vs 10 dagen". Gebruik op één kaart de callout óf het inline-accent, niet
allebei. De p-waarden en de referentie blijven in de gewone tekst; de callout is
een samenvatting, geen vervanging.

Bold alleen het uitkomstcijfer. Zet in de `results`-regels alleen het
uitkomstgetal tussen `<b>...</b>`, niet halve zinnen. Dat houdt de sectie
scanbaar.

Een resultatenregel noemt het getal. Niet "hoge respons" of "vergelijkbare
overleving", maar "objectieve respons <b>50%</b> (95% BI 38 tot 62)" of
"5-jaarsoverleving <b>70% tegen 72%</b> (p=0,6)". Geef de studiegrootte erbij
en, bij een vergelijking, beide armen. Een systematische review of meta-analyse
mag de bron van zo'n getal zijn (gepoolde schatting met interval); een
narratieve review niet. Alleen een regel die van nature kwalitatief is mag
zonder getal, en die hoort meestal beter in `pos` of `lim`.

## 9. Typografie

Geen em-dash of en-dash. Gebruik een komma, een dubbele punt of het woord "tot"
voor een bereik ("3 tot 5 cm", niet "3–5 cm"). Geen dubbele spaties.

## 10. Tweetaligheid

Nederlands is primair, Engels loopt parallel. De lijsten `guides`, `core`,
`latest` en `ongoing` zijn per kaart even lang in `nl` en `en` en staan in
dezelfde volgorde; de kernboodschap heeft in beide talen hetzelfde aantal
alinea's. Een wijziging in de ene taal krijgt altijd meteen zijn tegenhanger in
de andere.


## Overzichtsartikelen (narratieve reviews)

Een narratieve review is geen bewijs maar context. Onderscheid scherp:
een systematische review of meta-analyse is bewijs (`meta` of `meta_rct`), een
richtlijn of consensus hoort in `guides`, en een narratieve review is een
overzichtsartikel (`d` is `review`). Voor overzichtsartikelen geldt:

- De site geeft ze geen bewijsscore maar het label "Overzicht".
- De samenvatting zegt in woorden waar het artikel over gaat, wat de conclusie is
  en voor wie het nuttig is. Geen eigen getallen; een getal alleen met de
  primaire studie erbij, en dan liefst die studie zelf opnemen.
- Ze zijn nooit de basis voor `bl`, `pos` of `results`.
- Hooguit twee tot drie per kaart: de recentste en de meest gezaghebbende
  (expertgroep, standpunt van CIRSE of SIR).
- Een uitzonderlijk goede review kan een must read zijn: zet dan `"mr":1` in het
  bewijskrachtveld (`{"d":"review","mr":1}`). Alleen voor een recente review
  van een erkende expertgroep of vereniging die het onderwerp volledig en
  evenwichtig behandelt; hooguit een per kaart. Een must-read-review blijft een
  overzichtsartikel: geen score, geen basis voor harde uitspraken.
- Ze zijn wel een belangrijke ontdekkingsbron: hun referenties worden
  nagelopen op primaire studies die de site mist.


## Kritische beoordeling: lezen als hoogleraar interventieradiologie

Elke ronde die de inhoud van een artikel beoordeelt, leest het zoals een hoogleraar
interventieradiologie dat als reviewer zou doen: inhoudelijk deskundig,
methodologisch streng, en zonder voorkeur voor de eigen discipline. De vraag is
niet "is dit gunstig voor IR?" maar "wat bewijst dit werkelijk, voor welke
patiënt?". Loop per artikel deze punten na voordat je het opneemt, en noem in de
samenvatting de een of twee die de uitkomst het meest kleuren.

**Opzet en vergelijking**
- Wie kreeg welke behandeling, en waarom? Bij een niet-gerandomiseerde vergelijking
  is confounding by indication de regel: ablatie bij ouderen of inoperabelen,
  chirurgie bij fitte patiënten. Is daarvoor gecorrigeerd (propensity, weging,
  target trial)? Zo niet, zeg dat het verschil door selectie kan komen.
- Non-inferioriteit: welke marge, is die klinisch verdedigbaar, en is de analyse
  per protocol én intention-to-treat gedaan?
- Is de controle-arm de huidige standaard, of een verouderde behandeling?

**Eindpunten en meten**
- Per tumor of per patiënt? Lokale controle per tumor oogt gunstiger dan per patiënt.
- Definities volgens de standaarden (Ahmed et al., Radiology 2014; DATECAN): primaire
  en secundaire technische effectiviteit, lokale tumorprogressie. Telt een tweede
  ablatie mee als succes? Dan staat dat in de tekst.
- Follow-up: mediaan en volledigheid. Twee jaar lokale controle zegt weinig bij een
  mediane follow-up van 14 maanden.
- Overleving na een lokale behandeling bij gemetastaseerde ziekte weerspiegelt
  meestal de selectie, niet de behandeling. Benoem dat.
- Surrogaateindpunten (respons volgens mRECIST, tijd tot progressie) zijn geen
  overleving of kwaliteit van leven.

**Techniek en context**
- Tijdperk en techniek: RFA uit 2005 is niet microwave met navigatie en marge-
  bevestiging uit 2024. Een oude negatieve studie veroordeelt een nieuwe techniek
  niet, en een oude positieve studie bewijst haar niet.
- Ablatiemarge, tumorgrootte en ligging (perivasculair, subcapsulair) bepalen de
  lokale controle; staan ze in de studie?
- Ervaring van het centrum en de operateur; single-center expertseries zijn niet
  overal te halen.
- Complicaties volgens een vaste schaal (CIRSE, SIR, Clavien-Dindo), met mortaliteit
  apart.

**Statistiek en rapportage**
- Kleine aantallen: geef het interval, niet alleen het percentage. Bij n kleiner dan
  30 geen stellige conclusies.
- Meerdere subgroepen of eindpunten zonder correctie: een losse p-waarde onder 0,05
  is een hypothese, geen bevinding.
- Meta-analyse: wat is er gepoold (alleen RCT's, of ook cohorten), hoe groot is de
  heterogeniteit (I²), en is er publicatiebias onderzocht?
- Financiering door de industrie en auteurs met belangen: noemen als het relevant is.

**Wat dit betekent voor de tekst**
- De samenvatting zegt wat de studie aantoont, niet wat de auteurs hopen. Neem de
  conclusie van de auteurs niet over als de data die niet dragen.
- Een studie die ongunstig is voor IR krijgt dezelfde plek en dezelfde zorg als een
  gunstige. Zoek ze even actief.
- Is het bewijs zwak, dan staat dat er gewoon bij, in één zin, zonder verontschuldiging.
- Twijfel je of een getal of conclusie klopt: niet opnemen, in `gezien.json` met
  besluit `uitgesteld` en de reden.


## Cureren: behapbaar blijven
Een pagina is een overzicht, geen literatuurlijst. De literatuur mag groeien (die staat ingeklapt en volledig in
"Alle literatuur"); de zichtbare tekst niet. Grenzen per pagina (Nederlands; `pipeline/omvang.py` meet ze in
`data/omvang.json`):
- kernboodschap (`bl`) hooguit 120 woorden; `results` hooguit 6 themaregels; `crit`, `lim` en `alts` elk hooguit 5;
  Kracht van IR hooguit 3 punten van elk hooguit 45 woorden; samenvatting per vergelijking hooguit 60 woorden, één regel per studie hooguit
  30 woorden; alles zichtbaar samen hooguit ongeveer 900 woorden.
- Per vergelijking toont de site de drie sterkste studies; de rest zit achter "nog N studies". Schrijf `vgl_res`
  dus vooral voor de sterkste studies goed uit.
Cureren is kiezen, niet inkorten tot het onleesbaar is:
- Nieuwe studie erbij? Vervang of herschrijf de bestaande regel; voeg pas een regel toe als er ruimte is.
- Bij te veel: houd de sterkste en nieuwste bronnen (RCT en meta-analyse boven cohort, groot boven klein, recent
  boven oud) en voeg regels met dezelfde boodschap samen. Een ongunstige uitkomst mag nooit wegvallen omdat ze
  ongunstig is; als ze tot de sterkste bronnen hoort, blijft ze staan.
- Verwijder nooit een publicatie uit de literatuur om de pagina korter te maken; cureren gaat over de zichtbare tekst.

## Nieuwe paginaopzet (`lay: 2`)
De opzet van `long-ablatie` en `crc-ablatie` geldt voor alle pagina's; de inhaalslag zet ze één voor één om
(`rondes/paginamodel.md`, stap 5). Een pagina met `"lay": 2` toont van boven naar beneden:
1. **Kernboodschap** (`bl`): eerste alinea één korte zin, tweede alinea het dragende bewijs bij naam en de grens van
   de indicatie.
2. **Voordelen van IR** (`sterk.kort`): hooguit drie regels `[trefwoord, halve zin]`, elk met een getal van beide
   kanten of een verhouding; de volledige `sterk.punten` staan achter "onderbouwing van de voordelen".
3. **In Nederland** (`nl_regel`): één zichtbare regel met de Nederlandse richtlijn en de vergoeding, als die er zijn.
4. **Geschikt** (`crit`) en **Minder geschikt** (`lim`): elk hooguit drie klinische regels met bron.
5. **Resultaten** per indicatie onder elkaar (`res_groepen`): per groep hooguit vier `regels`
   (`{"m": maat, "g": getal, "b": context en bron tussen haakjes}`), daarna per vergelijking een uitklapbare regel.
   `vgl_sam` in een groep is een object: `k` de conclusie in één zin (altijd zichtbaar), `o` overleving, `p`
   progressievrije overleving (alleen als dat het eindpunt is), `l` lokale controle, `b` belasting en kosten (opname,
   complicaties, kosten; hier hoort de winst voor patiënt en zorg, en ook een nadeel), `n` korte noot over de
   bewijskracht. Vergelijkingen zonder `vgl_sam` worden niet getoond. `res_noot` is de kanttekening bij het bewijs.
6. **Lopende studies**, **Richtlijnen** en **Literatuur**: ingeklapt, met een teller.
`naam_kort` (bijvoorbeeld "Longablatie") staat in de titels van de vergelijkingen ("Longablatie vs. chirurgie").
Elke uitspraak met een getal heeft eerste auteur, tijdschrift en jaar. Rondes die een studie toevoegen werken de
bestaande `regels` of `vgl_sam` bij in plaats van regels toe te voegen, en laten deze velden verder intact.

## Resultaten per indicatie (`res_groepen`)
Behandelt een pagina duidelijk verschillende indicaties (bijvoorbeeld primair NSCLC en longmetastasen, of HCC en
levermetastasen), dan volgt "Resultaten" die indeling met `res_groepen`: een lijst van groepen
`{"id", "titel", "results": [...], "vgl_sam": {paar: tekst}}`, in volgorde van belang, met als laatste een algemene
groep (bijvoorbeeld "Veiligheid en techniek"). Per groep eerst de eigen uitkomsten van de IR-behandeling (themaregels),
daarna de vergelijkingen in vaste volgorde: tegenover chirurgie, tegenover radiotherapie, toegevoegd aan systemische
therapie, techniek tegen techniek. `vgl_pop` koppelt elke vergelijkende studie (genormaliseerde URL) aan een groep-id;
een studie zonder koppeling valt in de laatste groep. `results` blijft de platte lijst van alle themaregels (voor het
MDO-blad en de zoekfunctie). Dezelfde grenzen gelden per pagina; het themakopje herhaalt de groepstitel niet.

## Resultaten: overzicht, geen oerwoud
`results` ("Wat levert het op") geeft per pagina **hooguit zes regels, één per thema**: bijvoorbeeld lokale controle,
overleving, een specifieke groep (inoperabel, oud, metastasen), veiligheid, en wat de uitkomst bepaalt. Elke regel
begint met het thema in vet en bundelt de sterkste één of twee bronnen; noem een bereik als studies verschillen.
- Studies die twee behandelingen vergelijken horen **niet** in `results`, maar in "Per vergelijking":
  een samenvatting per paar in `vgl_sam` en één korte regel per studie in `vgl_res` (sleutel: de genormaliseerde URL).
  Klopt het automatisch herkende paar niet, leg het dan vast in `pipeline/vergelijkingen-correcties.json`.
- Alle overige getallen staan al in de samenvatting van de literatuurrij; herhaal ze niet in `results`.
- Voeg je een nieuwe studie toe: pas eerst de bestaande themaregel aan (of de vergelijking) in plaats van een regel
  toe te voegen. Komt `results` boven de zes regels, voeg dan samen.
- Hulpscripts van een ronde horen niet in het repo (schrijf ze in /tmp), behalve als ze blijvend nodig zijn.

## Welke studies dragen de pagina: de huidige stand van de techniek
De zichtbare uitkomsten (`regels`, kernboodschap, de conclusie per vergelijking) laten zien wat de behandeling nu
bereikt in ervaren handen. Kies daarvoor, in deze volgorde: prospectieve en multicentrische studies en registers;
series uit expertisecentra met de huidige techniek (bijvoorbeeld microwave of cryoablatie met margecontrole) en lange
follow-up; recente meta-analyses. Zet de huidige techniek bovenaan en benoem een gepoold getal waarin oudere
techniek meeweegt als zodanig ("alle series samen, RFA en microwave"). Bij vergelijkbare kwaliteit gaat een studie uit
een zorgsysteem dat op het Nederlandse lijkt voor.
Dit is kiezen op kwaliteit en representativiteit, niet op uitkomst of op land alleen:
- een RCT, meta-analyse of grote gecorrigeerde vergelijking blijft zichtbaar, ook als de uitkomst ongunstig is;
- een gunstig getal uit een zwakke of moeilijk vergelijkbare studie krijgt evenmin een hoofdrol;
- alles wat niet zichtbaar is, blijft in de literatuur staan.

## Toon: uit eigen kracht
Schrijf over IR als volwaardige behandeling met eigen resultaten, niet als underdog of noodoplossing. Begin met wat
de behandeling bereikt en voor wie, niet met "minder bekend", "denk ook aan" of "een alternatief voor". Vergelijk
zakelijk met de cijfers van beide kanten; grenzen benoem je als indicatie ("het beste resultaat onder 5 cm"), niet
als verontschuldiging. Dit geldt ook voor nieuwsberichten en LinkedIn-teksten.

## Kosten en opnameduur: relatief uitdrukken
Kosten en opnameduur verschillen sterk per land en zorgsysteem (een Chinese opname van 15 dagen of een bedrag in
dollars zegt een Nederlandse lezer weinig). Druk ze in `sterk`, `bl` en `vgl_sam` daarom **relatief** uit, als
percentage of verhouding ("ongeveer de helft", "ruim een derde lager", "70% korter"), en noem het land of het
zorgsysteem van de studie. Reken het percentage uit de getallen van de bron en rond af naar beneden ("ruim", "ongeveer").
De absolute getallen blijven alleen in de samenvatting van de literatuurrij, zodat ze na te lezen zijn. Medische
uitkomsten (lokale controle, overleving, complicaties) blijven absoluut, met de getallen van beide armen.

## Kernboodschap en "Kracht van IR": geen overlap

Bovenaan elke behandelpagina staan twee blokken met een eigen taak; wat in het ene staat, staat niet in het andere.

- **Kernboodschap** (`bl`, eerste alinea): de plaats van de behandeling en hoe goed ze werkt. Voor wie, met
  welke uitkomst (overleving, lokale controle), op welk bewijs. Eén alinea, liefst één of twee zinnen.
  Geen opnameduur, kosten of complicatiecijfers.
- **Kracht van IR** (`sterk.punten`): wat de behandeling de patiënt en de zorg bespaart ten opzichte van het
  alternatief. Alleen: complicaties, opnameduur, verdoving, herstel, herhaalbaarheid, orgaansparend, kosten.
  Twee tot vier punten, elk een volledige zin met een vet kopje (bijvoorbeeld "<b>Minder complicaties dan resectie</b>: ..."),
  met de getallen van beide behandelingen naast elkaar en de studie bij naam. Een eigenschap zonder getal
  (herhaalbaar, weefselsparend, onder sedatie) mag als eigen punt; zoek er wel een bron bij op de pagina en
  noem die zodra ze er is. Geen uitspraken over overleving of lokale controle; die horen
  in de kernboodschap. Een nadeel (bijvoorbeeld meer lokaal recidief) staat in de kernboodschap of bij
  Beperkingen, nooit weggelaten.

Staat er in de kernboodschap nog een zin over complicaties, opname of kosten terwijl de pagina een blok
"Kracht van IR" heeft, verplaats die zin dan daarheen. Heeft een pagina nog geen blok "Kracht van IR" en
zijn er vergelijkende cijfers over belasting of kosten op de pagina, maak het blok dan aan.


## Toon: voorzichtig waar het bewijs dat is

Een uitspraak mag niet stelliger zijn dan het bewijs eronder.

- Geen "biedt uitkomst", "is de oplossing", "werkt het best", "altijd", "duidelijk beter", "uitstekend" of "ideaal"
  als eigen oordeel. Schrijf "kan uitkomst bieden", "is een optie", "gaf in <studie> ...", "meestal", "vrijwel altijd".
- Stellige taal alleen bij een RCT of meta-analyse van RCT's, en dan met de studie en het getal erbij.
- Verwijzingen naar een andere behandeling ("hier kan IRE uitkomst bieden") zijn een suggestie, geen aanbeveling:
  formuleer ze als mogelijkheid en verwijs naar de pagina van die behandeling.
- Een conclusie van de auteurs van een studie mag je weergeven, maar als hun conclusie ("excellent", "safe and
  effective"), niet als die van de site: "de auteurs concluderen dat ...".
- Gebruik op de site het woord "pagina" of "stand van zaken", niet "kaart".


## Opbouw van een behandelpagina: één feit, één plek

Elke pagina heeft dezelfde blokken in dezelfde volgorde. Elk blok beantwoordt één vraag; een feit of getal staat
op precies één plek en wordt elders hooguit aangehaald met de studienaam.

| Blok (veld) | Vraag | Wel | Niet |
|---|---|---|---|
| Kernboodschap (`bl`, 1e alinea) | Wat is de plaats en werkt het? | één of twee zinnen, de drempel (bv. ≤3 cm), het sterkste bewijs bij naam | getallen, complicaties, kosten |
| Kracht van IR (`sterk`) | Wat bespaart het patiënt en zorg? | complicaties, opname, herstel, kosten, herhaalbaar; met getal | overleving, lokale controle |
| Positie in de richtlijn (`pos.g`) | Wat zeggen richtlijnen? | welke richtlijn, welke aanbeveling | studie-uitkomsten |
| Wanneer geschikt (`crit`) / Beperkingen (`lim`) | Voor wie wel en niet? | selectiecriteria en grenzen, kort | uitkomsten; hetzelfde punt aan beide kanten |
| Resultaten: per vergelijking (`vgl_sam`) | Wat laten vergelijkende studies zien? | per paar drie tot vier zinnen met getallen | herhaling van de kernboodschap |
| Resultaten: overige uitkomsten (`results`) | Wat weten we uit niet-vergelijkende studies? | lokale controle, complicaties, factoren (marge) | wat al bij een vergelijking staat |
| Alternatieven (`alts`) | Wat is er anders mogelijk? | wanneer het alternatief in beeld komt | uitkomsten van deze behandeling |
| Onderbouwing | Waar komt het vandaan? | richtlijnen, sinds de richtlijn, alle literatuur | |

`pos.l` (indicatiegrens) en `pos.v` (tegenover het alternatief) zijn overgangsvelden: `pos.l` staat als inleiding
boven "Wanneer geschikt", `pos.v` boven de resultaten zolang er geen `vgl_sam` is. Zodra `crit`/`lim` en `vgl_sam`
de inhoud dekken, maak je `pos.l` leeg en vervalt `pos.v` vanzelf in de weergave. Loop bij elke herziening de
pagina van boven naar beneden door en schrap wat al hoger staat. De pagina over ablatie bij colorectale
levermetastasen (`crc-ablatie`) is het voorbeeld.

## Plaats in de richtlijnen: per richtlijn één regel (`gl_kort`)

In "Positie en kracht" staat per richtlijn één korte regel: wat de richtlijn over deze behandeling zegt en welke
plaats de behandeling krijgt. Veld: `gl_kort` op de kaart (NL en EN), een object met de URL van de richtlijn uit
`guides` als sleutel. Ontbreekt de regel, dan toont de site het deel "Standpunt" uit `guides`; schrijf dan een
`gl_kort`.

- Concreet: de aanbeveling zelf (overweeg / pas toe / niet aanbevolen), de indicatie, grenzen (grootte, aantal,
  marge), contra-indicaties, en waar van toepassing de vergoeding. Geen algemeenheden als "positioneert binnen de
  zorgstandaard".
- Alleen wat in de richtlijn zelf staat: open de bron en lees de aanbeveling na. Staat er niets concreets over deze
  behandeling, schrijf dat dan ("noemt deze behandeling niet").
- Ook beperkingen en ongunstige punten horen erin (bijvoorbeeld: alleen vergoed bij niet-resectabele ziekte).
- Eén tot drie zinnen. De volgorde bepaalt de site: internationale klinische richtlijnen, dan Nederlandse, dan
  standaarden van de eigen beroepsgroep (CIRSE, SIR), dan overig; binnen een groep de nieuwste eerst.
- Voorbeeld: crc-ablatie.

## Expertisecentrum (`centrum`)

Op enkele pagina's staat onder de alternatieven een korte regel over een Nederlands expertisecentrum (veld `centrum`,
NL en EN). Dit veld beheert alleen Kenneth: rondes wijzigen of verwijderen het niet en voegen het nergens toe.

## Resultaten per vergelijking: één regel per studie (`vgl_res`) en groene accenten

Onder elke vergelijking (bijvoorbeeld ablatie tegenover chirurgie) staat eerst de samenvatting (`vgl_sam`) en daaronder
per studie één bondige regel: naam, opzet, aantal en jaar zet de site er zelf bij, jij schrijft de kernresultaten.
Veld: `vgl_res` op de kaart (NL en EN), een object met als sleutel de link van de publicatie zonder `https://` en
`www.`, in kleine letters. Zonder eigen regel toont de site het resultatendeel uit de samenvatting, ingekort.

- Eén of twee zinnen, met de getallen van beide armen, het effect (HR of verschil) en waar relevant de subgroep.
- Een bevinding in het voordeel van de interventie mag je subtiel groen markeren met
  `<span class="irplus">…</span>`: alleen de kern (bijvoorbeeld "non-inferieure overleving" of "opname 3 tegen 10 dagen"),
  hooguit één markering per regel, en alleen als de studie dat werkelijk laat zien.
- Ongunstige uitkomsten voor de interventie blijven in gewone tekst staan, even duidelijk en met dezelfde precisie; ze
  worden nooit weggelaten, afgezwakt of naar het eind van de regel geschoven. De markering mag de lezer niet sturen
  waar het bewijs dat niet doet.
- Hetzelfde `irplus`-accent mag spaarzaam in `results` en `sterk` worden gebruikt, met dezelfde regels.
- Voorbeeld: `crc-ablatie`.

### Nieuwe opzet bij dun bewijs (voorbeeld: lymfocele)
- Geen indicaties om op te splitsen? Groepeer de resultaten dan per behandelstap of techniek (bijvoorbeeld "Drainage en sclerotherapie", "Lymfangiografie met embolisatie") en sluit af met "Veiligheid".
- Zijn er geen studies die de vergelijking zelf maken, dan komen er geen vergelijkingsblokken. Verzin er geen; een niet-gerandomiseerde vergelijking mag als resultaatregel, met "niet gerandomiseerd" erbij.
- `res_noot` is dan verplicht en benoemt het soort bewijs. De kernboodschap eindigt met dezelfde beperking in één zin.
- Bij elk getal uit een kleine serie staat de noemer (15 van 16, 30 van 34).
- Twee voordelen is genoeg als er geen derde te onderbouwen is. `nl_regel` alleen bij een Nederlandse richtlijn of vergoeding.
- Alternatieven gaan op in "Geschikt" en "Minder geschikt" (wanneer afwachten, wanneer opereren).
