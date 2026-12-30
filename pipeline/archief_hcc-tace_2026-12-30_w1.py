#!/usr/bin/env python3
# Archiefronde 2026-12-30, kaart hcc-tace (werker 1): 40 open niveau-A-items van 2006 (11), 2005 (17) en 2004 (12).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2004.json, 2005.json en 2006.json;
# volledige teksten waren voor deze items niet beschikbaar. Sorteersleutel: maand staat niet in de bestanden, dus JJJJ01.
import json, re, sys

DATUM = '2026-12-30'
KAART = 'hcc-tace'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(groep='gev', titel='Chemoocclusion vs chemoperfusion for treatment of advanced hepatocellular carcinoma: a randomised trial',
         tijdschrift='European Journal of Surgical Oncology', jaar=2005, doi='10.1016/j.ejso.2005.11.003', sk=200501, auteur='Kirchhoff et al.',
         score={'d': 'rct', 'n': 74, 'cmp': 1}, vs=[], vsreden='temporaire occlusie met zetmeelmicrosferen tegenover chemoperfusie zonder embolisatie, geen vergelijkingspaar op de pagina',
         nl='<b>Opzet:</b> gerandomiseerde fase II-trial bij 74 patiënten met gevorderd, niet-resectabel HCC: transarteriële chemo-occlusie met afbreekbare zetmeelmicrosferen (600 tot 1200 mg) tegen transarteriële chemoperfusie zonder microsferen, in beide armen cisplatine (100 mg/m2) en doxorubicine (60 mg/m2), maximaal zes cycli met een maand tussenpoos. <b>Resultaten:</b> partiële respons 26% tegen 9%, stabiele ziekte 41% tegen 55%, progressie 33% tegen 36% (geen significant verschil); tijd tot progressie 32 tegen 27 weken en totale overleving 60 tegen 69 weken (niet significant); graad 4-bijwerkingen zeldzaam, geen behandelgerelateerde sterfte, geen verschil in kwaliteit van leven. <b>Betekenis:</b> tijdelijke vaatafsluiting met zetmeelmicrosferen verbeterde respons en overleving niet aantoonbaar ten opzichte van perfusie zonder embolisatie; kleine fase II-trial zonder aangetoond vermogen voor een verschil, geen conventionele TACE met lipiodol.',
         en='<b>Design:</b> randomised phase II trial in 74 patients with advanced, unresectable HCC: transarterial chemo-occlusion with degradable starch microspheres (600 to 1200 mg) versus transarterial chemoperfusion without microspheres, both arms cisplatin (100 mg/m2) and doxorubicin (60 mg/m2), maximum six cycles at monthly intervals. <b>Results:</b> partial response 26% versus 9%, stable disease 41% versus 55%, progression 33% versus 36% (no significant difference); time to progression 32 versus 27 weeks and overall survival 60 versus 69 weeks (not significant); grade 4 adverse events rare, no treatment-related mortality, no difference in quality of life. <b>Meaning:</b> temporary vascular occlusion with starch microspheres did not demonstrably improve response or survival over perfusion without embolisation; small phase II trial without demonstrated power for a difference, not conventional lipiodol TACE.',
         vgl_nl='Gevorderd HCC (RCT fase II, 74 patiënten): totale overleving 60 tegen 69 weken met zetmeelmicrosferen tegen perfusie zonder embolisatie (niet significant); partiële respons 26% tegen 9%.',
         vgl_en='Advanced HCC (phase II RCT, 74 patients): overall survival 60 versus 69 weeks with starch microspheres versus perfusion without embolisation (not significant); partial response 26% versus 9%.',
         pop={'geen': True, 'bewijs': ['Seventy-four patients with advanced HCC were randomised to two treatment arms'], 'door': DOOR}),
    dict(groep='alg', titel='Role of additional angiography and chemoembolization in patients with hepatocellular carcinoma who achieved complete necrosis following transarterial chemoembolization',
         tijdschrift='Journal of Gastroenterology and Hepatology', jaar=2004, doi='10.1111/j.1440-1746.2004.03414.x', sk=200401, auteur='Jang et al.',
         score={'d': 'rct', 'n': 68, 'cmp': 1}, vs=[], vsreden='extra angiografie met chemo-embolisatie tegen CT-controle na complete necrose (follow-upstrategie), geen vergelijkingspaar op de pagina',
         nl='<b>Opzet:</b> gerandomiseerde trial bij 68 patiënten met HCC die na TACE complete necrose hadden op dynamische CT: CT-controle elke 3 maanden zonder verdere ingreep (34) tegen extra angiografie een maand na complete necrose met chemo-embolisatie (34). <b>Resultaten:</b> cumulatief recidief na 12 en 24 maanden 55% en 66% in de angiografiegroep tegen 48% en 67% in de CT-groep (p=0,92); totale overleving na 12 en 24 maanden 88% en 84% tegen 88% en 70% (p=0,57); in de angiografiegroep kreeg 79% (27 van 34) bijwerkingen van de extra procedure, bij 20,6% steeg het bilirubine met minstens 1 mg/dl en bij 5,9% ontstond nierfunctiestoornis. <b>Betekenis:</b> routinematig herhalen van angiografie en chemo-embolisatie bij complete necrose verlaagde het recidief niet en verbeterde de overleving niet, met aanzienlijke bijwerkingen; kleine eencentrumtrial uit 2004.',
         en='<b>Design:</b> randomised trial in 68 patients with HCC who achieved complete necrosis on dynamic CT after TACE: CT follow-up every 3 months without further intervention (34) versus additional angiography one month after complete necrosis with chemoembolisation (34). <b>Results:</b> cumulative recurrence at 12 and 24 months 55% and 66% in the angiography group versus 48% and 67% in the CT group (p=0.92); overall survival at 12 and 24 months 88% and 84% versus 88% and 70% (p=0.57); in the angiography group 79% (27 of 34) had adverse reactions to the extra procedure, 20.6% had a serum bilirubin increase of at least 1 mg/dl and 5.9% developed renal impairment. <b>Meaning:</b> routinely repeating angiography and chemoembolisation after complete necrosis did not lower recurrence or improve survival, with substantial adverse reactions; small single-centre trial from 2004.',
         vgl_nl='HCC met complete necrose na TACE (RCT, 68 patiënten): recidief na 24 maanden 66% met extra angiografie en chemo-embolisatie tegen 67% met alleen CT-controle (p=0,92); 79% bijwerkingen in de interventiegroep.',
         vgl_en='HCC with complete necrosis after TACE (RCT, 68 patients): recurrence at 24 months 66% with additional angiography and chemoembolisation versus 67% with CT follow-up alone (p=0.92); 79% adverse reactions in the intervention group.',
         pop={'geen': True, 'bewijs': ['A total of 68 patients who achieved CN after TACE, as assessed using dynamic computed tomography (CT), were randomized into two groups.'], 'door': DOOR}),
    dict(groep='alg', titel='Transcatheter arterial chemoembolization of hepatocellular carcinoma: prevalence and causative factors of extrahepatic collateral arteries in 479 patients',
         tijdschrift='Korean Journal of Radiology', jaar=2006, doi='10.3348/kjr.2006.7.4.257', sk=200601, auteur='Chung et al.',
         score={'d': 'prosp', 'n': 479}, vs=[], vsreden='prevalentie van extrahepatische collateralen bij TACE, geen vergelijking van behandelingen',
         nl='<b>Opzet:</b> prospectieve eencentrumserie van 479 patiënten met nieuw gediagnosticeerd HCC (1998 tot 2000) met 1629 TACE-sessies (gemiddeld 3,4 per patiënt); bij elke sessie selectieve angiografie van alle verdachte extrahepatische collateralen. <b>Resultaten:</b> bij de eerste presentatie had 17% (82 van 479) in totaal 108 extrahepatische collateralen die de tumor voedden; het risico nam toe met de tumorgrootte (univariaat) en was hoger bij tumoren van 5 cm of groter dan bij kleinere tumoren (p<0,01). <b>Betekenis:</b> extrahepatische arteriële voeding is vooral bij grotere tumoren frequent, dus bij onvolledige respons na TACE hoort het zoeken naar collateralen bij de techniek; beschrijvende serie zonder vergelijkingsarm en zonder overlevingsuitkomst.',
         en='<b>Design:</b> prospective single-centre series of 479 patients with newly diagnosed HCC (1998 to 2000) with 1629 TACE sessions (mean 3.4 per patient); at each session selective angiography of all suspected extrahepatic collaterals. <b>Results:</b> at initial presentation 17% (82 of 479) had a total of 108 extrahepatic collateral arteries supplying the tumour; the risk rose with tumour size (univariate) and was higher for tumours of 5 cm or more than for smaller tumours (p<0.01). <b>Meaning:</b> extrahepatic arterial supply is common, especially in larger tumours, so searching for collaterals belongs to the technique when response after TACE is incomplete; descriptive series without a comparison arm and without a survival outcome.',
         vgl_nl='HCC (prospectieve serie, 479 patiënten): extrahepatische collateralen bij 17% bij de eerste presentatie; vaker bij tumoren van 5 cm of groter (p<0,01).',
         vgl_en='HCC (prospective series, 479 patients): extrahepatic collaterals in 17% at initial presentation; more often in tumours of 5 cm or more (p<0.01).',
         pop={'geen': True, 'bewijs': ['consecutive 479 patients with newly diagnosed HCC were prospectively enrolled into this study'], 'door': DOOR}),
    dict(groep='alg', titel='Long-term oral branched chain amino acids in patients undergoing chemoembolization for hepatocellular carcinoma: a randomized trial',
         tijdschrift='Alimentary Pharmacology & Therapeutics', jaar=2004, doi='10.1111/j.1365-2036.2004.01920.x', sk=200401, auteur='Poon et al.',
         score={'d': 'rct', 'n': 84, 'cmp': 1}, vs=[], vsreden='ondersteunende behandeling (voeding) bij TACE, geen vergelijking van behandelingen',
         nl='<b>Opzet:</b> gerandomiseerde trial bij 84 patiënten die chemo-embolisatie kregen voor HCC: orale vertakte-ketenaminozuren gedurende maximaal vier chemo-embolisaties (41) tegen geen voedingssupplement (43); uitkomsten waren morbiditeit, leverfunctie, voedingstoestand, kwaliteit van leven en overleving. <b>Resultaten:</b> morbiditeit 17,1% tegen 37,2% (p=0,039), met minder ascites (7,3% tegen 23,2%; p=0,043) en perifeer oedeem (9,8% tegen 27,9%; p=0,034); hoger albumine, lager bilirubine en betere kwaliteit van leven na chemo-embolisatie; geen verschil in overleving. <b>Betekenis:</b> voedingssupplementatie verminderde morbiditeit na TACE bij patiënten met cirrose en ondervoeding, zonder invloed op overleving; kleine trial, secundaire uitkomsten.',
         en='<b>Design:</b> randomised trial in 84 patients undergoing chemoembolisation for HCC: oral branched chain amino acids for up to four chemoembolisations (41) versus no nutritional supplement (43); outcomes were morbidity, liver function, nutritional status, quality of life and survival. <b>Results:</b> morbidity 17.1% versus 37.2% (p=0.039), with less ascites (7.3% versus 23.2%; p=0.043) and peripheral oedema (9.8% versus 27.9%; p=0.034); higher albumin, lower bilirubin and better quality of life after chemoembolisation; no difference in survival. <b>Meaning:</b> nutritional supplementation reduced morbidity after TACE in patients with cirrhosis and malnutrition, without effect on survival; small trial, secondary outcomes.',
         vgl_nl='HCC met TACE (RCT, 84 patiënten): morbiditeit 17,1% met vertakte-ketenaminozuren tegen 37,2% zonder (p=0,039); geen verschil in overleving.',
         vgl_en='HCC with TACE (RCT, 84 patients): morbidity 17.1% with branched chain amino acids versus 37.2% without (p=0.039); no difference in survival.',
         pop={'geen': True, 'bewijs': ['Forty-one patients received oral branched chain amino acids for up to four courses of chemoembolization and 43 patients did not receive any nutritional supplement.'], 'door': DOOR}),
]

# Tekstwijziging (een): lim, tweede punt (herhaalde TACE)
LIM = {
    'nl': ('(Hiraoka et al., Dig Dis 2017).',
           '(Hiraoka et al., Dig Dis 2017); routinematig herhalen van angiografie en chemo-embolisatie na complete necrose verlaagde het recidief niet (66% tegen 67% na 24 maanden; p=0,92) en gaf bij 79% bijwerkingen (RCT, 68 patiënten; Jang et al., J Gastroenterol Hepatol 2004).'),
    'en': ('(Hiraoka et al., Dig Dis 2017).',
           '(Hiraoka et al., Dig Dis 2017); routinely repeating angiography and chemoembolisation after complete necrosis did not lower recurrence (66% versus 67% at 24 months; p=0.92) and caused adverse reactions in 79% (RCT, 68 patients; Jang et al., J Gastroenterol Hepatol 2004).'),
}

B = {}
def b(pmid, besluit, reden, ankers=()):
    B[pmid] = (besluit, reden, list(ankers))

LLOVET = ['Arterial embolisation or chemoembolisation versus symptomatic treatment', 'Randomized controlled trial of transarterial lipiodol chemoembolization']
b('17058027', 'gezien_archief', 'RCT (112) postoperatieve TACE met poortaderchemotherapie bij HCC met poortadertumortrombus: abstract zonder getallen voor de recidiefvrije overleving (alleen p-waarden); mogelijk zelfde cohort als 10.1159/000095396; adjuvante TACE bij PVTT is gedekt door de RCT in JAMA Surg (2024) en de meta-analyse in Hepatology (2025) op de pagina', ['Adjuvant Transarterial Chemoembolization With Sorafenib for Portal Vein Tumor Thrombus', 'Adjuvant transarterial chemoembolization for hepatocellular carcinoma following curative resection'])
b('17100154', 'gezien_archief', 'eencentrum prospectieve serie (47 behandeld) zonder vergelijkingsarm: 1-, 2- en 3-jaarsoverleving 76,6, 55,5 en 50%, 4% behandelgerelateerde sterfte; overleving na TACE is gedekt door de systematische review van 101 studies (Hepatology 2016) en de RCT\'s op de pagina', ['Lipiodol transarterial chemoembolization for hepatocellular carcinoma: A systematic review'] + LLOVET)
b('16541431', 'afgewezen', 'narratieve review over uitwendige radiotherapie bij HCC, geen TACE-vraag en geen eigen data; screening rct onjuist')
b('16769274', 'afgewezen', 'buiten kaartvraag: longresectie bij longmetastasen van HCC (8 tegen 6 patienten), TACE alleen als bijbehandeling; screening prosp onjuist')
b('16939518', 'gezien_archief', 'evidence-based review zonder gepoolde analyse: TACE als brug naar transplantatie verbetert de overleving op lange termijn niet (graad C); TACE voor transplantatie is gedekt door het cohort in Br J Surg (2021) en de RCT XXL (Lancet Oncol 2020) op de pagina', ['Transarterial chemoembolization of hepatocellular carcinoma before liver transplantation and risk of', 'Liver transplantation in hepatocellular carcinoma after tumour downstaging (XXL)'])
b('17143948', 'afgewezen', 'buiten kaartvraag: risicofactoren voor recidief na levertransplantatie (412), TACE slechts een van 24 variabelen; screening prosp onjuist')
b('16708358', 'afgewezen', 'buiten kaartvraag: prognostische score (MELD-gebaseerde JIS) bij locoregionale therapie, geen interventie-uitkomst')
b('17143029', 'opgenomen', 'grote prospectieve serie (479 patienten, 1629 sessies) naar extrahepatische collateralen bij TACE: 17% bij de eerste presentatie, vaker bij tumoren van 5 cm of groter; beschrijvend zonder vergelijkingsarm; alleen als literatuur, geen tekstwijziging')
b('17148993', 'afgewezen', 'buiten kaartvraag: 3D-conforme radiotherapie na onvoldoende TACE, eenarmige serie (70), geen vergelijking')
b('16624189', 'gezien_archief', 'eencentrum cohort (35 geanalyseerd) met mediane overleving 13,6 maanden na TACE zonder vergelijkingsarm; overleving na TACE is gedekt door de systematische review (Hepatology 2016) op de pagina', ['Lipiodol transarterial chemoembolization for hepatocellular carcinoma: A systematic review'])
b('16613896', 'afgewezen', 'buiten kaartvraag: radiotherapie bij poortadertumortrombus (43, 14 evalueerbaar), geen TACE-vergelijking; screening prosp onjuist')
b('16113029', 'afgewezen', 'verkeerde interventie: meta-analyse van Chinese kruidengeneeskunde met chemotherapie, geen TACE-vraag')
b('16273634', 'afgewezen', 'zwak bewijs: RCT van 52 patienten TACE met PEI tegen TACE alleen, totale overleving niet significant verschillend; voordeel alleen in een post-hoc subgroep (Okuda I)')
b('16373084', 'opgenomen', 'RCT fase II (74): chemo-occlusie met zetmeelmicrosferen tegen chemoperfusie zonder embolisatie, geen verschil in respons of overleving (60 tegen 69 weken); beperkte relevantie voor lipiodol-TACE; als literatuur opgenomen, geen tekstwijziging')
b('15858105', 'afgewezen', 'zwak bewijs: afwisselende toewijzing (geen randomisatie) van HIFU na TACE (50 patienten), follow-up gemiddeld 8 maanden, T4-tumoren; HIFU valt buiten de kaart')
b('16371532', 'gezien_archief', 'eenarmige prospectieve serie (32) TACE bij poortaderthrombose zonder vergelijkingsarm, mediane overleving 9,5 maanden; TACE bij poortaderinvasie is gedekt door de systematische review in HPB (2017) en de meta-analyse in BMC Gastroenterol (2013) op de pagina', ['Transarterial chemoembolization in hepatocellular carcinoma with portal vein tumor thrombosis: a sys', 'Transarterial chemoembolization for hepatocellular carcinoma with portal vein tumor thrombus: a meta'])
b('16356582', 'afgewezen', 'narratieve review over HCC bij HIV, geen eigen data en geen getallen; screening rct onjuist')
b('16001654', 'afgewezen', 'buiten kaartvraag: gallekkage na leverresectie (605), preoperatieve TACE slechts risicofactor in een chirurgische serie')
b('15962394', 'afgewezen', 'zwak bewijs: postoperatieve TACE, historische vergelijking (987 tegen 643) met recidiefpercentages alleen van patienten die recidiveerden, geen overleving; adjuvante TACE staat elders op de pagina')
b('16025970', 'afgewezen', 'buiten IR-vraag: ginsenosiden en dexamethason tegen post-embolisatiesyndroom (80), Chinees abstract zonder getallen')
b('15871083', 'gezien_archief', 'eencentrum cohort (35 getransplanteerd, 17 buiten Milaan; 9 van 17 downstaged) zonder vergelijkingsarm; TACE voor transplantatie is gedekt door het cohort in Br J Surg (2021) en de RCT XXL (Lancet Oncol 2020) op de pagina', ['Transarterial chemoembolization of hepatocellular carcinoma before liver transplantation and risk of', 'Liver transplantation in hepatocellular carcinoma after tumour downstaging (XXL)'])
b('16343071', 'gezien_archief', 'retrospectief cohort (73): TACE met radiotherapie tegen TACE alleen, 2-jaarsoverleving 36,8 tegen 14,3%; niet gerandomiseerd met selectie; TACE met radiotherapie is gedekt door de RCT in JHEP Rep (2023) op de pagina', ['TACE and conformal radiotherapy vs. TACE alone'])
b('15946574', 'afgewezen', 'zwak bewijs: Chinese vergelijking van vijf behandelgroepen bij poortadertumortrombus (84), chirurgie en TACE gemengd, kleine groepen (7 tot 38), selectie')
b('16371533', 'afgewezen', 'zwak bewijs: opzet en toewijzing niet vermeld in het abstract (81 patienten, Gelfoam-poeder tegen PVA), alleen overleving van embolisaten; niet in de score op te nemen')
b('16248948', 'afgewezen', 'buiten kaartvraag: MRI-pathologiecorrelatie na TACE (23 patienten, 31 laesies), geen klinische uitkomst')
b('16181368', 'afgewezen', 'zwak bewijs: HBV-reactivatie na een TACE-sessie, controlegroep van 20 patienten die geen TACE kreeg, geen significant verschil (p=0,334), te klein voor een conclusie')
b('16234031', 'gezien_archief', 'gematchte case-controlstudie (56 paren) TACE tegen ondersteunende zorg, mediane overleving 25 tegen 7 maanden; niet gerandomiseerd, follow-up 16 tegen 5 maanden (immortal time en selectie); TACE tegen ondersteunende zorg is gedekt door de twee RCT\'s van 2002 op de pagina', LLOVET)
b('15754408', 'afgewezen', 'verkeerde interventie: chirurgie bij HCC met poortadertumortrombus (179), TACE niet apart onderzocht; selectie tussen groepen')
b('15530260', 'gezien_archief', 'retrospectief cohort (203, waarvan 54 met radiotherapie): TACE met radiotherapie tegen TACE alleen, niet gerandomiseerd; TACE met radiotherapie is gedekt door de RCT in JHEP Rep (2023) op de pagina', ['TACE and conformal radiotherapy vs. TACE alone'])
b('15043519', 'opgenomen', 'RCT (84) vertakte-ketenaminozuren bij chemo-embolisatie: morbiditeit 17,1 tegen 37,2% (p=0,039), geen verschil in overleving; ondersteunende behandeling, als literatuur opgenomen; geen tekstwijziging')
b('15329203', 'afgewezen', 'zwak bewijs: Chinees abstract, interferon na TACE bij HBV-HCC (62), randomisatiemethode niet vermeld, antivirale werking als confounder')
b('15312371', 'afgewezen', 'dubbel: zelfde cohort (57) als de Engelstalige publicatie 15362772; adjuvante TACE met thymosine, geen vergelijkend voordeel op recidief (p=0,926)')
b('15362772', 'afgewezen', 'zwak bewijs: RCT (57) adjuvante TACE met thymosine alpha1 na resectie, groepen van 16 tot 23, geen verschil in recidief (p=0,926); zelfde cohort als 15312371')
b('15309735', 'afgewezen', 'zwak bewijs: toewijzing van de lipiodoldosis op basis van tumorgrootte en doorbloeding (niet gerandomiseerd, 50 tegen 50), eindpunt radiologische effectiviteit')
b('15166617', 'afgewezen', 'narratieve review over niet-embolisatiebehandelingen bij HCC, buiten kaartvraag, geen eigen data')
b('15166616', 'gezien_archief', 'narratieve review van 18 RCT\'s over embolisatiebehandelingen (Anticancer Drugs 2004), geen gepoolde analyse; chemo-embolisatie tegen embolisatie is gedekt door de systematische review in Hepatology (2003) en de Cochrane-review (2011) op de pagina', ['Systematic review of randomized trials for unresectable hepatocellular carcinoma: Chemoembolization', 'Transarterial (chemo)embolisation for unresectable hepatocellular carcinoma'])
b('15191512', 'afgewezen', 'zwak bewijs: prospectieve niet-gerandomiseerde vergelijking TACE (195) tegen PAI (115) zonder correctie voor selectie; PAI valt buiten de kaart')
b('15189271', 'gezien_archief', 'prospectieve serie (140): acuut nierfalen na TACE bij 8,6%, risico per extra sessie; nierschade na TACE is gedekt door het gematchte cohort in Eur Radiol (2017) op de pagina', ['Risk of acute kidney injury after transarterial chemoembolisation'])
b('15304127', 'opgenomen', 'RCT (68) extra angiografie met chemo-embolisatie na complete necrose tegen CT-controle: geen verschil in recidief (66 tegen 67% na 24 maanden; p=0,92) of overleving (p=0,57), 79% bijwerkingen; negatieve uitkomst, tekstwijziging in lim (herhaalde TACE)')
b('15235823', 'afgewezen', 'zwak bewijs: multimodale combinatie (epirubicine/cisplatine-infusie, 5-FU en PEI, 30) tegen TACE met adriamycine en gelfoam (22), niet gerandomiseerd, gemengde interventies')


def bewijs_aanvullen(d, pc, n_max=10):
    ab = json.load(open('data/bronnen/abstracts.json'))
    c = d['cards'][KAART]['nl']
    gedaan = []
    for l in ('core', 'latest'):
        for r in c[l]:
            u = norm(r[2])
            e = pc.get(u)
            if not e or e.get('bewijs') or not u.startswith('doi.org/'):
                continue
            rec = ab.get(u[8:])
            tekst = (rec or {}).get('abstract') if isinstance(rec, dict) else rec
            if not tekst:
                continue
            zinnen = re.split(r'(?<=[.!?])\s+', tekst)
            kand = [z for z in zinnen if re.search(r'unresectable|inoperable|intermediate|BCLC|eligible|were enrolled|were randomi[sz]ed', z) and 40 <= len(z) <= 300]
            if not kand:
                continue
            frag = kand[0].strip()
            assert frag in tekst
            e['bewijs'] = [frag]
            e['door'] = DOOR
            gedaan.append(u)
            if len(gedaan) >= n_max:
                return gedaan
    return gedaan


def main():
    o = json.load(open('data/archief/overzicht.json'))
    recs = o['kaarten'][KAART]['kandidaten']
    byp = {str(it['pmid']): it for it in recs if it.get('pmid')}
    alle = []
    for pm, (bes, reden, ank) in B.items():
        it = byp.get(pm)
        if not it:
            sys.exit('GEEN OVERZICHTSRECORD: ' + pm)
        alle.append((it, bes, reden, ank))
    assert len(alle) == 40, len(alle)
    # abstractcontrole: de gebruikte getallen staan letterlijk in het abstract
    ab = {}
    for y in (2004, 2005, 2006):
        for it in json.load(open('data/archief/screening/%d.json' % y))['items']:
            if it.get('pmid'):
                ab[str(it['pmid'])] = it.get('abstract') or ''
    for pm, frag in [('15304127', '55%vs 48% at 12 months and 66%vs 67% at 24 months, P = 0.92'), ('15304127', 'seven (20.6%)'), ('15304127', '27 (79%)'),
                     ('15043519', '17.1% vs. 37.2%, P = 0.039'), ('16373084', 'overall survival (60 vs 69 weeks)'), ('17143029', '82 (17%) of these 479')]:
        assert frag in ab[pm], (pm, frag)

    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    titels = [r[0] for k in ('core', 'latest') for r in c['nl'][k]]
    for it, bes, reden, ank in alle:
        for a in ank:
            if not any(a.lower() in t.lower() for t in titels):
                sys.exit('ANKER NIET OP KAART: %s (%s)' % (a, it['pmid']))

    tijdschr = d.get('tijdschriften', {})
    bestaand = {norm(r[2]) for t in ('nl', 'en') for k in ('guides', 'core', 'latest', 'ongoing') for r in c[t][k]}
    bestaande_titels = {r[0].lower().rstrip('.') for k in ('core', 'latest') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        sc = dict(p['score'])
        sc['t'] = 'A' if p['tijdschrift'] in tijdschr.get('A', []) else 'B' if p['tijdschrift'] in tijdschr.get('B', []) else 'C'
        if norm(url) not in bestaand and p['titel'].lower() not in bestaande_titels:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            c['nl']['latest'].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], sc])
            c['en']['latest'].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], sc])
            wijz.append('pub ' + p['doi'])
        c['nl']['vgl_res'].setdefault(norm(url), p['vgl_nl'])
        c['en']['vgl_res'].setdefault(norm(url), p['vgl_en'])
        for t in ('nl', 'en'):
            c[t]['vgl_pop'].setdefault(norm(url), p['groep'])

    # tekstwijziging 1: lim, herhaalde TACE
    for t in ('nl', 'en'):
        oud, nieuw = LIM[t]
        i = next((k for k, s in enumerate(c[t]['lim']) if 'Hiraoka' in s), None)
        if i is None:
            sys.exit('ANKER NIET GEVONDEN lim ' + t)
        if 'Jang et al.' in c[t]['lim'][i]:
            continue
        assert oud in c[t]['lim'][i]
        c[t]['lim'][i] = c[t]['lim'][i].replace(oud, nieuw, 1)
        wijz.append('lim/' + t)

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g} | {'pmid:' + str(x['pmid']) for x in g if x.get('pmid')}
    for it, bes, reden, ank in alle:
        doi = (it.get('doi') or '')
        if (doi and doi.lower() in al) or ('pmid:' + str(it.get('pmid'))) in al:
            continue
        rec = {'titel': (it.get('titel') or '').rstrip('.'), 'datum': DATUM, 'kaart': KAART,
               'besluit': bes, 'reden': reden, 'bron': 'archief'}
        if doi:
            rec['doi'] = doi
        if it.get('pmid'):
            rec['pmid'] = str(it['pmid'])
        g.append(rec)
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    gedaan = bewijs_aanvullen(d, pc['pubs'])
    with open('pipeline/populatie-correcties.json', 'w') as f:
        json.dump(pc, f, ensure_ascii=False, indent=1); f.write('\n')

    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': p['vs'], 'reden': p['vsreden'], 'door': DOOR})
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(alle), 'bewijs aangevuld bestaand:', len(gedaan))


if __name__ == '__main__':
    main()
