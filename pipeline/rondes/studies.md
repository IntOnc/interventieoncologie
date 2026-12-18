# Weekronde vrijdag: lopende studies en aangekondigde resultaten

Lees eerst `gemeenschappelijk.md`.

## Lopende studies

Handel eerst in `data/taken.json` de taken van soort `trial_status` en
`trial_resultaat` af. Lees daarna `data/bronnen/trials.json`: daar staat voor elk NCT-nummer op de kaarten
de actuele status, primaire en definitieve einddatum, laatste update, inclusie,
of er resultaten gepost zijn, en welke publicaties het nummer noemen. Vergelijk
dat met de regel op de kaart. Wijkt het af, werk de regel bij in beide talen. Staat een
studie op Completed of Terminated, zoek dan of de resultaten gepubliceerd zijn;
zo ja, dan verhuist het item van `ongoing` naar `core` of `latest` met een
geverifieerde samenvatting. Nieuwe studies ontdek je met WebSearch, als die werkt (zie
`gemeenschappelijk.md`, 2b; anders sla je dit over en noem je het); neem alleen
Recruiting, Not yet recruiting, Enrolling by invitation en Active, not recruiting
op. Verzin nooit een NCT-nummer, status of aantal. Maximaal zes wijzigingen.
Vier kaarten dragen bewust een negatieve bevinding in plaats van studies
(wervel-embolisatie, ect-wervel, vcs-stent, conduit-enkelj); komt daar een studie
voor, dan vervangt die de bevinding.

## Aangekondigde resultaten

Dit deel leunt op WebSearch en WebFetch; lukt dat niet, noteer het en ga door.
Congresabstracts zijn geen te citeren bewijs en komen niet op de site. Ze zijn
wel een signaal dat er een artikel aankomt. Kijk naar late-breaking en
hoofdsessies van CIRSE, SIO, ECIO, ESMO, ESMO GI, ASCO, ASCO GI, ILCA en EASL,
en naar persberichten over afgeronde trials die bij een kaart horen. Zet wat je
vindt in `pipeline/verwacht.json`:
`{"titel": "...", "trial": "naam of NCT", "kaart": "id", "bron": "url", "gezien": "JJJJ-MM-DD", "verwacht": "artikel"}`.
De dagelijkse scan kijkt elke dag of het artikel er is. Haal items weg die
langer dan achttien maanden op de lijst staan zonder artikel, en meld dat.

Overzicht als `ronde-studies-JJJJ-MM-DD.md` met de blokken LOPENDE STUDIES en
VERWACHT. Status onder de sleutel `studies`.
