#!/usr/bin/env python3
# Archiefronde 2026-12-28, werker 1, niveau A: hcc-ablatie (de 7 open items, 2013 en ouder) en daarna hcc-tace
# (3 uit 2010, 26 uit 2009, 4 uit 2008) = 40 beoordeeld. Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json (volledige tekst was voor deze
# items niet beschikbaar in data/archief/volledig). Eerste auteur uit het screeningrecord (PubMed). Geen webophalingen.
# Sorteersleutel: maand niet in de bestanden, geschat (200912 en 200906).
import json, re, sys, glob

DATUM = '2026-12-28'
DOOR = 'ronde ' + DATUM
KAART = 'hcc-tace'


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(titel='Transarterial chemotherapy alone versus transarterial chemoembolization for hepatocellular carcinoma: a randomized phase III trial',
         tijdschrift='Journal of Hepatology', jaar=2009, doi='10.1016/j.jhep.2009.09.004', sk=200912, auteur='Okusaka et al.',
         score={'d': 'rct3', 'n': 161, 'mc': 1, 'cmp': 1},
         vs=['tace', 'hai'], vsreden='TACE tegenover transarteriele infusie zonder embolisatie (zelfde cytostaticum)',
         pop='alg',
         nl='<b>Opzet:</b> multicentrische open-label gerandomiseerde fase 3-trial bij patiënten met nieuw gediagnosticeerd niet-resectabel HCC: zinostatine stimalamer in de leverslagader met gelatinespons (TACE; 79 patiënten) of zonder spons (infusie, TAI; 82 patiënten); herhaald bij nieuwe of teruggegroeide tumoren; doel was het effect van toevoegen van embolisatie op de overleving. <b>Resultaten:</b> de groepen waren bij aanvang vergelijkbaar; bij de analyse waren 51 patiënten in de TACE-groep en 58 in de TAI-groep overleden; mediane totale overleving 646 dagen na TACE tegen 679 dagen na infusie (p=0,383). <b>Betekenis:</b> bij niet-resectabel HCC verlengde embolisatie bovenop infusie van hetzelfde middel de overleving niet. Het abstract noemt geen hazard ratio, betrouwbaarheidsinterval, bijwerkingen of berekende power, dus een klein verschil is niet uit te sluiten. Dit staat tegenover het niet-gerandomiseerde cohort van Takayasu et al. (AJR 2010) op deze pagina, waar TACE wel een langere overleving gaf dan infusie.',
         en='<b>Design:</b> multicentre open-label randomised phase 3 trial in patients with newly diagnosed unresectable HCC: zinostatin stimalamer into the hepatic artery with gelatin sponge (TACE; 79 patients) or without sponge (infusion, TAI; 82 patients), repeated for new or regrowing tumours; the aim was to assess the effect of adding embolisation on survival. <b>Results:</b> the groups were comparable at baseline; at analysis 51 patients in the TACE group and 58 in the TAI group had died; median overall survival 646 days after TACE versus 679 days after infusion (p=0.383). <b>Meaning:</b> in unresectable HCC, adding embolisation to infusion of the same drug did not prolong survival. The abstract gives no hazard ratio, confidence interval, adverse events or calculated power, so a small difference cannot be excluded. This contrasts with the non-randomised cohort of Takayasu et al. (AJR 2010) on this page, where TACE did give longer survival than infusion.',
         vgl_nl='TACE tegen infusie zonder embolisatie (zelfde middel; 161 patiënten, gerandomiseerd): mediane totale overleving 646 tegen 679 dagen (p=0,383); embolisatie gaf geen winst.',
         vgl_en='TACE versus infusion without embolisation (same drug; 161 patients, randomised): median overall survival 646 versus 679 days (p=0.383); embolisation gave no gain.',
         popfix={'geen': True, 'bewijs': ['Patients with newly diagnosed unresectable HCC were randomly assigned to either a TACE group or a TAI group'], 'door': DOOR}),
    dict(titel='Transcatheter arterial chemoembolization vs. chemoinfusion for unresectable hepatocellular carcinoma in patients with major portal vein thrombosis',
         tijdschrift='Alimentary Pharmacology & Therapeutics', jaar=2009, doi='10.1111/j.1365-2036.2009.04016.x', sk=200906, auteur='Kim et al.',
         score={'d': 'retro', 'n': 110, 'cmp': 1},
         vs=['tace', 'hai'], vsreden='TACE tegenover transarteriele chemo-infusie zonder embolisatie bij hoofdstamtrombose',
         pop='gev',
         nl='<b>Opzet:</b> vergelijkend niet-gerandomiseerd cohort (2005 tot 2007) bij 110 patiënten met niet-resectabel HCC en trombose van de hoofdstam van de vena porta: TACE (49) tegen transarteriële chemo-infusie zonder embolisatie (TACI; 61); correctie met multivariabele Cox-analyse en propensity-matching (27 paren). <b>Resultaten:</b> morbiditeit 6,1% na TACE tegen 6,5% na TACI; mediane overleving 14,9 tegen 4,4 maanden (p<0,001); de kans op overlijden was hoger na TACI in de Cox-analyse (OR 3,09; p<0,001) en in de gematchte paren (OR 2,27; p=0,024). <b>Betekenis:</b> TACE lijkt bij hoofdstamtrombose veilig uitvoerbaar en hangt samen met een langere overleving dan infusie zonder embolisatie. Waarom patiënten TACE of TACI kregen en hun leverfunctie bij aanvang staan niet in het abstract; de matching beslaat 54 van de 110 patiënten. De gerandomiseerde trial van Okusaka et al. op deze pagina vond bij niet-resectabel HCC in het algemeen geen overlevingswinst van embolisatie.',
         en='<b>Design:</b> comparative non-randomised cohort (2005 to 2007) of 110 patients with unresectable HCC and main portal vein thrombosis: TACE (49) versus transarterial chemoinfusion without embolisation (TACI; 61); adjusted with multivariable Cox analysis and propensity matching (27 pairs). <b>Results:</b> morbidity 6.1% after TACE versus 6.5% after TACI; median survival 14.9 versus 4.4 months (p<0.001); the probability of death was higher after TACI in the Cox analysis (OR 3.09; p<0.001) and in the matched pairs (OR 2.27; p=0.024). <b>Meaning:</b> TACE appears safely feasible with main portal vein thrombosis and is associated with longer survival than infusion without embolisation. Why patients received TACE or TACI and their baseline liver function are not given in the abstract; the matching covers 54 of the 110 patients. The randomised trial of Okusaka et al. on this page found no survival gain from embolisation in unresectable HCC in general.',
         vgl_nl='Hoofdstamtrombose (110 patiënten): mediane overleving 14,9 na TACE tegen 4,4 maanden na infusie zonder embolisatie (p<0,001; 27 gematchte paren OR 2,27); niet gerandomiseerd.',
         vgl_en='Main portal vein thrombosis (110 patients): median survival 14.9 months after TACE versus 4.4 after infusion without embolisation (p<0.001; 27 matched pairs OR 2.27); non-randomised.',
         popfix={'geen': True, 'bewijs': ['110 HCC patients with major portal vein thrombosis were treated with TACE (n = 49) or TACI (n = 61)'], 'door': DOOR}),
]

# (pad, taal, oude tekst, nieuwe tekst); pad met 'RG' = res_groepen met vgl_sam tace|hai
VERVANG = [
    (('vgl_sam', 'tace|hai'), 'nl',
     '(HR 0,58; Li et al.; Chinese trials).',
     '(HR 0,58; Li et al.; Chinese trials). Embolisatie bovenop infusie van hetzelfde middel gaf geen langere overleving in een RCT (646 tegen 679 dagen; Okusaka et al.); bij hoofdstamtrombose wel in een gecorrigeerd cohort (14,9 tegen 4,4 maanden; Kim et al.).'),
    (('vgl_sam', 'tace|hai'), 'en',
     '(HR 0.58; Li et al.; Chinese trials).',
     '(HR 0.58; Li et al.; Chinese trials). Embolisation added to infusion of the same drug gave no longer survival in an RCT (646 versus 679 days; Okusaka et al.); with main portal vein thrombosis it did in an adjusted cohort (14.9 versus 4.4 months; Kim et al.).'),
    (('RG', 'o'), 'nl',
     '(Lai et al., J National Cancer Center 2026).',
     '(Lai et al., J National Cancer Center 2026). Infusie met zinostatine stimalamer zonder embolisatie gaf een gelijke mediane totale overleving als TACE: 679 tegen 646 dagen (161 patiënten; p=0,383; Okusaka et al., J Hepatol 2009).'),
    (('RG', 'o'), 'en',
     '(Lai et al., J National Cancer Center 2026).',
     '(Lai et al., J National Cancer Center 2026). Infusion with zinostatin stimalamer without embolisation gave a similar median overall survival to TACE: 679 versus 646 days (161 patients; p=0.383; Okusaka et al., J Hepatol 2009).'),
    (('RG', 'n'), 'nl',
     'Beide trials komen uit China.',
     'Beide trials komen uit China. De infusie-RCT uit het abstract gebruikte geen FOLFOX, en het cohort bij hoofdstamtrombose (Kim et al., 2009) is niet gerandomiseerd.'),
    (('RG', 'n'), 'en',
     'Both trials are from China.',
     'Both trials are from China. The infusion RCT in the abstract did not use FOLFOX, and the cohort with main portal vein thrombosis (Kim et al., 2009) is non-randomised.'),
]

# Besluiten: sleutel = doi (kleine letters) of 'pmid:NNN'; (kaart, besluit, reden, [verwijzingen die in core/latest moeten staan])
CERT = 'pubmed.ncbi.nlm.nih.gov/12049862'
B = {}
def b(sleutel, kaart, besluit, reden, ref=()):
    B[sleutel] = (kaart, besluit, reden, list(ref))

A = 'hcc-ablatie'; T = 'hcc-tace'
# hcc-ablatie (niveau A, 7 open)
b('pmid:24019044', A, 'afgewezen', 'zwak bewijs: 20 tegen 20 patiënten met solitair HCC kleiner dan 3 cm, ongecorrigeerd, verschil in ziektevrije overleving p<0,06; "prospectief" niet bevestigd in de methoden; RFA tegen chirurgie is beter onderbouwd met gerandomiseerde trials op de pagina')
b('10.1002/14651858.cd006745.pub2', A, 'afgewezen', 'zwak bewijs en verouderde techniek: Cochrane-review van drie kleine RCT\'s (261 patiënten, hoog risico op bias) naar PEI of azijnzuurinjectie; PEI tegen chirurgie HR 1,57 (95%-BI 0,53 tot 4,61); geen thermale ablatie; RFA tegen PEI-meta (Orlando) eerder beoordeeld')
b('10.1111/j.1872-034x.2007.00190.x', A, 'afgewezen', 'narratieve review (TACE bij HCC, 2007), geen eigen data en geen vergelijking; screening-label rct onjuist')
b('10.1097/01.mog.0000218961.86182.8c', A, 'afgewezen', 'narratieve review (Curr Opin Gastroenterol 2006), geen eigen data; verouderd; screening-label rct onjuist')
b('10.1053/j.gastro.2004.09.032', A, 'afgewezen', 'narratieve review over TACE (2004) zonder eigen meta-analyse, buiten de kaart ablatie; screening-label meta_rct onjuist')
b('10.1023/a:1008370324827', A, 'afgewezen', 'narratieve review (Ann Oncol 2001), geen eigen data; verouderd; screening-label rct onjuist')
b('pmid:10929592', A, 'afgewezen', 'narratieve review (Oncology 2000), geen eigen data; verouderd; screening-label rct onjuist')
# hcc-tace 2010
b('10.1002/jso.21593', T, 'gezien_archief', 'prospectief geregistreerde eenarmige serie (38) SBRT na onvoldoende effect van TACE: 2-jaarsoverleving 61,4%, lokale respons 63%; geen vergelijkingsarm; de vergelijking met ablatie na TACE en de RCT-meta over radiotherapie staan al op de pagina',
  ['doi.org/10.2214/ajr.20.24117', 'doi.org/10.1002/cncr.35720'])
b('10.1007/s00270-010-0077-7', T, 'gezien_archief', 'propensity-gecorrigeerd cohort (87 patiënten, 22 tegen 43 vergelijkbaar): uitvalrisico van de transplantatielijst 3% na TACE tegen 15% (p=0,04), 2-jaarsoverleving 76,0% tegen 57,3% (p=0,078); klein, eencentrum; de meta-analyse van TACE voor transplantatie staat op de pagina',
  ['doi.org/10.1111/jgh.13727'])
b('10.1136/gut.2009.194217', T, 'afgewezen', 'buiten de vraag van de kaart: algemeen HCC-cohort (614 oudere en 1104 jongere patiënten) naar leeftijd; de TACE-subgroep heeft in het abstract geen eigen getallen; retrospectief')
# hcc-tace 2009
b('10.1002/14651858.cd001199.pub2', T, 'gezien_archief', 'Cochrane-review (12 RCT\'s, 843 patiënten, zoekactie tot 2005, niet gepoold) neoadjuvante en adjuvante therapie bij resectie: vier van twaalf trials met overlevingswinst na vijf jaar; verouderd; de recente meta-analyses van adjuvante en preoperatieve TACE staan op de pagina',
  ['doi.org/10.1016/j.hpb.2019.12.013', 'doi.org/10.1080/00365521.2016.1216588'])
b('10.1111/j.1440-1746.2009.05863.x', T, 'gezien_archief', 'RCT (216, HBV-gerelateerd): interferon-alfa na TACE, mediane totale overleving 29 tegen 26 maanden (p=0,003); adjuvant middel, geen vraag over de TACE-techniek; blindering en intention-to-treat niet in het abstract; de meta-analyse van TACE plus systemische therapie (RCT\'s) staat op de pagina',
  ['doi.org/10.1159/000552229'])
b('10.1111/j.1478-3231.2009.02166.x', T, 'gezien_archief', 'systematische review zonder meta-analyse (18 studies, 3927 patiënten; drie RCT\'s, 15 observationeel) van neoadjuvante TACE: ziektevrije overleving meestal gelijk, pathologische respons hoger, geen conclusie over totale overleving; de RCT en de meta-analyse van preoperatieve TACE staan op de pagina',
  ['doi.org/10.1097/sla.0b013e3181961c16', 'doi.org/10.1080/00365521.2016.1216588'])
b('10.1111/j.1365-2354.2008.00984.x', T, 'gezien_archief', 'RCT (100) TACE tegen systemisch doxorubicine bij niet-resectabel HCC: partiële respons 32% tegen 10% (p=0,007), totale overleving gelijk volgens de auteurs; het abstract is op cruciale plekken afgekapt (overlevingscijfers ontbreken) en het controle-regime is verouderd; de RCT tegen symptomatische behandeling en de Cochrane-meta-analyse staan op de pagina',
  [CERT, 'doi.org/10.1002/14651858.cd004787.pub2'])
b('10.1111/j.1365-2036.2009.04198.x', T, 'afgewezen', 'zwak bewijs: retrospectieve registeranalyse van praktijkpatronen (336 patiënten uit twee perioden) met TACE tegen niet-behandeld, sterk geconfoundeerd; screening-label rct onjuist')
b('10.1007/s12072-009-9132-3', T, 'afgewezen', 'zwak bewijs: fase 2-RCT met 25 patiënten (14 tegen 11), thymalfasine als adjuvans, overleving p=0,45; te klein voor conclusies')
b('10.1016/j.jhep.2009.09.004', T, 'opgenomen', 'multicentrische open-label fase 3-RCT (161: 79 TACE, 82 TAI met zinostatine stimalamer): mediane totale overleving 646 tegen 679 dagen (p=0,383); embolisatie bovenop infusie geen winst; gerandomiseerd tegenwicht voor het cohort van Takayasu et al.; screening-n (51) was het aantal overledenen in de TACE-groep; latest, vgl_sam, vgl_res')
b('10.1089/acm.2008.0093', T, 'afgewezen', 'geen getallen en buiten de kaart: ginsenosiden met dexamethason tegen postembolisatiesyndroom (120, vier groepen van 30), abstract zonder effectgrootten; de RCT met dexamethason (Hepatology 2018) staat op de pagina')
b('10.1007/s00432-009-0588-2', T, 'gezien_archief', 'RCT (115 stadium IIIA, adjuvante TACE na hepatectomie): totale overleving na 5 jaar 22,8% tegen 17,5% (mediaan 23,0 tegen 14,0 maanden; p=0,048), ziektevrij p=0,004; eencentrum, open, p net onder 0,05, uit 2001 tot 2004; mogelijk overlappend met PMID 19619442; de adjuvante-TACE-RCT bij portatrombus en de fase 3-RCT staan op de pagina',
  ['doi.org/10.1001/jamasurg.2024.0506', 'doi.org/10.1097/hep.0000000000001233'])
b('pmid:19595104', T, 'afgewezen', 'zwak bewijs: Chinese RCT TACE met HIFU (68 patiënten, groot HCC) met inconsistente aantallen in het abstract (68, 70 en 88); overleving 18 tegen 10 maanden zonder spreiding; de latere studie over HIFU met chemo-embolisatie staat op de pagina')
b('10.1016/j.nutres.2008.12.005', T, 'afgewezen', 'buiten de kaart en surrogaateindpunten: BCAA-snack (56 patiënten) en laboratoriumwaarden na TACE, geen klinische uitkomst')
b('pmid:19619442', T, 'gezien_archief', 'RCT (108 stadium IIIA, adjuvante TACE na hepatectomie; Ai Zheng): totale overleving mediaan 24,5 tegen 15,5 maanden (p=0,013); waarschijnlijk deels hetzelfde cohort (stadium IIIA, 2001 tot 2004) als PMID 19408012; de adjuvante-TACE-RCT bij portatrombus en de fase 3-RCT staan op de pagina',
  ['doi.org/10.1001/jamasurg.2024.0506', 'doi.org/10.1097/hep.0000000000001233'])
b('pmid:19923089', T, 'afgewezen', 'surrogaateindpunten: immuunparameters bij 40 patiënten (TACE met intratumorale injectie), geen klinische uitkomst; Chinees tijdschrift')
b('10.3349/ymj.2009.50.5.601', T, 'afgewezen', 'narratieve review over radiotherapie bij HCC (Yonsei Med J 2009), geen eigen data; verouderd; screening-label rct onjuist')
b('10.3346/jkms.2009.24.2.242', T, 'afgewezen', 'zwak bewijs: 16 patiënten, retrospectieve serie neoadjuvante TACE plus radiotherapie, mediane overleving 13,3 maanden; screening-label rct onjuist')
b('10.1016/j.jvir.2008.12.171', T, 'wacht_op_index', 'abstract ontbreekt: congresabstract nr. 182 (JVIR), gerandomiseerde fase 2 DEB-TACE; de Action probeert het abstract opnieuw')
b('10.1517/13543780902855308', T, 'afgewezen', 'geen getallen en zwak bewijs: meta-analyse Chinese kruidentherapie bij TACE zonder effectgrootten in het abstract, ongeblindeerde Chinese trials en heterogeniteit')
b('10.1007/s00270-009-9728-y', T, 'afgewezen', 'zwak bewijs en diagnostisch: CT tegen MRI na TACE bij 20 patiënten (115 noduli); lipiodol-artefacten, geen klinische uitkomst; screening-n (115) was het aantal noduli')
b('10.1016/j.jvir.2008.11.023', T, 'afgewezen', 'zwak bewijs: eencentrum-serie (60) naar diafragmaparese (18%) na TACE van de rechter a. phrenica inferior; geen vergelijkingsarm, nauwe complicatie')
b('10.1016/j.ijrobp.2009.07.1730', T, 'gezien_archief', 'prospectieve serie (42) TACE met conformele radiotherapie tegen historische controles (29) bij HCC met tumortrombus in de v. cava inferior: mediane overleving 11,7 tegen 4,7 maanden (HR 0,38); historische controle, selectie; de RCT en de Cochrane-meta-analyse van TACE met radiotherapie staan op de pagina',
  ['doi.org/10.1016/j.jhepr.2023.100689', 'doi.org/10.1002/14651858.cd012244.pub2'])
b('10.1097/coc.0b013e3181967da0', T, 'afgewezen', 'zwak bewijs: eenarmige serie (114 patiënten met TACE bij recidief na resectie), geen vergelijkingsarm; screening-n (169) was de hele recidiefgroep')
b('10.1002/jso.21354', T, 'afgewezen', 'buiten de kaart: prognostische studie naar vroeg recidief na hepatectomie (178), TACE alleen als vervolgbehandeling; geen vergelijking van behandelingen')
b('10.1097/ppo.0b013e3181c5214b', T, 'gezien_archief', 'prospectieve eencentrum fase 2-pilot (20 patiënten) DEB-TACE met doxorubicine (34 sessies): gunstig veiligheidsprofiel; te klein voor conclusies over werkzaamheid; de RCT PRECISION V en PRECISION ITALIA (DEB-TACE tegen conventionele TACE) staan op de pagina',
  ['doi.org/10.1038/bjc.2014.199'])
b('10.1016/j.jvir.2009.03.036', T, 'afgewezen', 'zwak bewijs: technische studie (32 patiënten) C-arm-CT van de rechter a. phrenica inferior, alleen informatiewaarde, geen klinische uitkomst')
b('10.3748/wjg.15.1843', T, 'gezien_archief', 'prospectief cohort (71 patiënten met TACE) naar leverfunctie na selectieve TACE: Child-Pugh-score 5,62 naar 6,11 bij ontslag (p<0,0001), na vier maanden niet significant anders; de RCT over leverfunctie na selectieve TACE (PRESIDENT-ALBI) en de studie naar leverfunctie bij herhaalde TACE staan op de pagina',
  ['doi.org/10.1159/000549879', 'doi.org/10.1159/000480256'])
b('10.1111/j.1365-2036.2009.04016.x', T, 'opgenomen', 'gecorrigeerd vergelijkend cohort (110 met hoofdstamtrombose; TACE 49 tegen TACI 61; propensity 27 paren): mediane overleving 14,9 tegen 4,4 maanden (p<0,001), OR 2,27 in de gematchte paren; niet gerandomiseerd, kleine matching; latest, vgl_sam, vgl_res; staat tegenover de RCT van Okusaka et al.')
# hcc-tace 2008
b('10.1016/j.radonc.2008.11.002', T, 'gezien_archief', 'meta-analyse (17 trials, 1476 patiënten; 5 RCT\'s, 12 niet-gerandomiseerd) TACE met radiotherapie tegen TACE alleen: overleving en respons beter, zonder effectgrootten in het abstract; verouderd; de Cochrane-meta-analyse van RCT\'s (TACE plus 3D-conformele radiotherapie) en de recente RCT staan op de pagina',
  ['doi.org/10.1002/14651858.cd012244.pub2', 'doi.org/10.1016/j.jhepr.2023.100689'])
b('10.1089/acm.2008.0060', T, 'afgewezen', 'geen getallen en zwak bewijs: meta-analyse van 37 Chinese trials (2653 patiënten) traditionele Chinese geneeskunde bij TACE, abstract zonder effectgrootten, auteurs noemen methodologische tekortkomingen en risico op bias')
b('10.1007/s00270-008-9379-4', T, 'afgewezen', 'surrogaateindpunten: 34 gerandomiseerde patiënten laag tegen hoog gedoseerde preoperatieve TACE, necrosepercentage 88,4% tegen 87,1% zonder verschil; geen overleving; klein')
b('pmid:18425398', T, 'afgewezen', 'zwak bewijs: 28 gerandomiseerde patiënten, UFT na TACE bij recidief, tijd tot behandelfalen 127 tegen 87 dagen; geen overleving')


def lookup(c, url):
    for l in ('core', 'latest'):
        for r in c['nl'][l]:
            if norm(r[2]) == url or url in norm(r[2]):
                return l, r
    return None, None


def zoek_abstracts():
    out = {}
    for f in glob.glob('data/archief/screening/*.json'):
        for it in json.load(open(f))['items']:
            if it.get('doi'): out.setdefault(it['doi'].lower(), it)
            if it.get('pmid'): out.setdefault('pmid:' + str(it['pmid']), it)
    for it in json.load(open('data/archief/gemist.json'))['items']:
        if it.get('doi'): out.setdefault(it['doi'].lower(), it)
    return out


def main():
    d = json.load(open('content.json'))
    tijdschr = d.get('tijdschriften', {})
    c = d['cards'][KAART]
    wijz = []

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        sc = dict(p['score'])
        sc['t'] = 'A' if p['tijdschrift'] in tijdschr.get('A', []) else 'B' if p['tijdschrift'] in tijdschr.get('B', []) else 'C'
        if norm(url) not in bestaand:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            for t, tekst in (('nl', p['nl']), ('en', p['en'])):
                c[t]['latest'].append([p['titel'], venue, url, tekst, p['sk'], p['auteur'], sc])
            wijz.append('pub ' + p['doi'])
        for t, k in (('nl', 'vgl_nl'), ('en', 'vgl_en')):
            c[t]['vgl_res'].setdefault(norm(url), p[k])
            c[t]['vgl_pop'].setdefault(norm(url), p['pop'])

    # tekstwijzigingen
    for pad, taal, oud, nieuw in VERVANG:
        obj = c[taal]
        if pad[0] == 'RG':
            gr = [g for g in obj['res_groepen'] if 'tace|hai' in g.get('vgl_sam', {})]
            assert len(gr) == 1
            doel, sl = gr[0]['vgl_sam']['tace|hai'], pad[1]
        else:
            doel, sl = obj[pad[0]], pad[1]
        cur = doel[sl]
        if nieuw in cur:
            continue
        if oud not in cur:
            sys.exit(f'ANKER NIET GEVONDEN: {pad}/{taal}: {oud[:60]}')
        doel[sl] = cur.replace(oud, nieuw, 1)
        wijz.append(f'{"/".join(pad)}/{taal}')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    # controle: elke publicatie die een gezien_archief-reden noemt, staat echt in core of latest van de kaart
    fout = []
    for sl, (kaart, besluit, reden, refs) in B.items():
        if besluit == 'gezien_archief':
            if not refs:
                fout.append(f'{sl}: gezien_archief zonder verwijzing')
            for ref in refs:
                l, r = lookup(d['cards'][kaart], ref)
                if not l:
                    fout.append(f'{sl}: verwijzing {ref} niet in core/latest van {kaart}')
    if fout:
        print('FOUT in verwijzingen:'); [print(' ', f) for f in fout]; sys.exit(1)

    # gezien.json
    ab = zoek_abstracts()
    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g} | {'pmid:' + str(x['pmid']) for x in g if x.get('pmid')}
    nieuw = 0
    for sl, (kaart, besluit, reden, refs) in B.items():
        bron = ab.get(sl)
        if bron is None:
            sys.exit('geen screeningrecord voor ' + sl)
        keys = {sl}
        if bron.get('doi'): keys.add(bron['doi'].lower())
        if bron.get('pmid'): keys.add('pmid:' + str(bron['pmid']))
        if keys & al:
            continue
        rij = {}
        if bron.get('doi'): rij['doi'] = bron['doi']
        else: rij['pmid'] = str(bron['pmid'])
        rij.update({'titel': bron['titel'].rstrip('.'), 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(rij); nieuw += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    # populatie
    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['popfix'])
    for k, v in POP_BESTAAND.items():
        pc['pubs'].setdefault(k, dict(v, door=DOOR))
    with open('pipeline/populatie-correcties.json', 'w') as f:
        json.dump(pc, f, ensure_ascii=False, indent=1); f.write('\n')

    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': p['vs'], 'reden': p['vsreden'], 'door': DOOR})
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')

    from collections import Counter
    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten in script:', len(B), dict(Counter(v[1] for v in B.values())), 'nieuw in gezien.json:', nieuw)


# Populatie van bestaande TACE-publicaties op de kaart die nog niet nagekeken waren (letterlijk uit data/bronnen/abstracts.json)
POP_BESTAAND = {
    'doi.org/10.1053/jhep.2002.33156': {'geen': True, 'bewijs': ['patients with newly diagnosed unresectable hepatocellular carcinoma fulfilled the entry criteria']},
    'doi.org/10.1053/jhep.2003.50047': {'geen': True, 'bewijs': ['assessing arterial embolization (7 trials, 545 patients)']},
    'doi.org/10.1097/sla.0b013e3181961c16': {'gmin': 5.0, 'bewijs': ['108 patients (hepatitis B carrier = 98.1%) with resectable HCC (> or =5 cm)']},
    'doi.org/10.1007/s00270-009-9750-0': {'geen': True, 'bewijs': ['intermediate-stage hepatocellular carcinoma (HCC)']},
    'doi.org/10.1016/s0168-8278(98)80187-6': {'geen': True, 'bewijs': ['Seventy-three patients with unresectable hepatocellular carcinoma, but without severe liver disease or portal vein occlusion']},
    'doi.org/10.1016/j.dld.2016.02.005': {'geen': True, 'bewijs': ['unresectable hepatocellular carcinoma patients']},
    'doi.org/10.4251/wjgo.126990': {'geen': True, 'bewijs': ['consecutive patients who underwent initial lipiodol-based conventional TACE for HCC between 2010 and 2012']},
    'doi.org/10.1016/j.jhepr.2026.102142': {'geen': True, 'bewijs': ['998 eligible patients with Barcelona Clinic Liver Cancer (BCLC) stage 0-B hepatocellular carcinoma']},
}

if __name__ == '__main__':
    main()
