#!/usr/bin/env python3
# Archiefronde 2026-12-19 23:01, kaart hcc-ablatie (werker 2, run r7): 40 open niveau-A-items (de laatste 8 uit
# 2019 en de eerste 32 uit 2018, in de volgorde van data/archief/overzicht.json), na aftrek van pipeline/gezien.json.
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Getallen letterlijk uit de abstracts in data/archief/screening/2019.json en 2018.json; voor Lee et al. (Ann Surg
# Treat Res 2018) ook de volledige tekst data/archief/volledig/PMC5801331.json (vroegtijdig gestopt, 68
# gerandomiseerd, 217 nodig, mediane follow-up 1948 dagen, vervolgbehandelingen). Eerste auteur uit 'auteurs' van de
# screening. Publicatiemaand niet te bevestigen: sorteersleutel 201801.
# Opgenomen (3, latest): Lee (Ann Surg Treat Res 2018, RCT), Rajyaguru (J Clin Oncol 2018), Liu (Aliment Pharmacol
# Ther 2018).
# Tekstwijzigingen (6, beide talen):
#  1. crit (curatie): regels over tot 2 cm en ouderen ingekort, zonder bron of getal te verliezen;
#  2. results (curatie): regels Veiligheid, Ligging (Cui et al. alleen nog in de literatuur), No-touch en Na downstaging ingekort;
#  3. Lee: res_groepen klein, ablatie|chirurgie 'n' (vijf RCT's) en vgl_res;
#  4. Rajyaguru: res_groepen klein, ablatie|radiotherapie 'o' en vgl_res;
#  5. Liu: res_groepen alg, mwa|rfa 'o' en vgl_res;
#  6. vgl_res Kim et al. (J Hepatol 2020) ingekort tot onder 30 woorden.
# Populatie: de drie opgenomen publicaties en Clin Res Hepatol Gastroenterol 2025 (de enige publicatie op de kaart
# zonder correctie). Er staan op hcc-ablatie geen publicaties met bron auto meer.
import json, re, sys

DATUM = '2026-12-19'
KAART = 'hcc-ablatie'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='latest',
         titel='A prospective randomized study comparing radiofrequency ablation and hepatic resection for hepatocellular carcinoma',
         tijdschrift='Annals of Surgical Treatment and Research', jaar=2018, doi='10.4174/astr.2018.94.2.74', sk=201801,
         auteur='Lee et al.', score={'d': 'rct', 'n': 68, 'mc': 1, 'cmp': 1, 't': 'C'},
         vs=['rfa', 'chirurgie'], vsreden='gerandomiseerd: RFA tegen resectie bij solitair HCC van 2 tot 4 cm', groep='klein',
         vgl_nl='Solitair 2 tot 4 cm, vroegtijdig gestopt (29 tegen 34 patiënten): 5-jaarsoverleving <span class="irplus">86,2% na RFA tegen 83,4%</span> (p=0,812); ziektevrije overleving 31,2% tegen 44,4%, meer lokaal recidief na RFA.',
         vgl_en='Solitary 2 to 4 cm, stopped early (29 versus 34 patients): 5-year survival <span class="irplus">86.2% after RFA versus 83.4%</span> (p=0.812); disease-free survival 31.2% versus 44.4%, more local recurrence after RFA.',
         nl='<b>Opzet:</b> gerandomiseerde trial in twee Koreaanse centra (juli 2005 tot september 2009) bij patiënten van 20 tot 70 jaar met een solitair, onbehandeld HCC van 2 tot 4 cm en Child-Pugh A: resectie (29) tegen RFA (34), intention-to-treat. Vroegtijdig gestopt: 68 patiënten gerandomiseerd, terwijl er minstens 217 nodig waren; 5 patiënten in de resectiearm trokken na randomisatie hun toestemming in. <b>Resultaten:</b> mediane follow-up 1948 dagen. 5-jaarsoverleving 83,4% na resectie tegen 86,2% na RFA (p=0,812); 3- en 5-jaars ziektevrije overleving 66,7% en 44,4% tegen 44,1% en 31,2% (p=0,071 log-rank, p=0,023 Breslow). Intrahepatisch lokaal recidief vaker na RFA (p=0,042); complicaties niet verschillend. Na recidief 103 vervolgbehandelingen bij 24 patiënten na RFA tegen 46 bij 15 na resectie. <b>Betekenis:</b> past bij SURF: geen verschil in overleving, wel meer recidief en meer vervolgbehandelingen na RFA. Te klein voor een conclusie over overleving; tumoren tegen grote vaten waren uitgesloten en RFA gebeurde met één naald of een clusterelektrode.',
         en='<b>Design:</b> randomised trial in two Korean centres (July 2005 to September 2009) of patients aged 20 to 70 with a solitary, untreated HCC of 2 to 4 cm and Child-Pugh A: resection (29) versus RFA (34), intention-to-treat. Stopped early: 68 patients randomised, whereas at least 217 were needed; 5 patients in the resection arm withdrew consent after randomisation. <b>Results:</b> median follow-up 1948 days. 5-year overall survival 83.4% after resection versus 86.2% after RFA (p=0.812); 3- and 5-year disease-free survival 66.7% and 44.4% versus 44.1% and 31.2% (p=0.071 log-rank, p=0.023 Breslow). Intrahepatic local recurrence more frequent after RFA (p=0.042); complications not different. After recurrence 103 subsequent treatments in 24 patients after RFA versus 46 in 15 after resection. <b>Meaning:</b> consistent with SURF: no difference in survival, but more recurrence and more subsequent treatments after RFA. Too small for a conclusion on survival; tumours abutting large vessels were excluded and RFA used a single needle or a cluster electrode.',
         pop={'gmin': 2.0, 'gmax': 4.0, 'nmax': 1, 'bewijs': ['maximal diameter of the tumor ≥ 2 cm but ≤ 4 cm', 'newly diagnosed with a solitary hepatocellular carcinoma'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Radiofrequency Ablation Versus Stereotactic Body Radiotherapy for Localized Hepatocellular Carcinoma in Nonsurgically Managed Patients: Analysis of the National Cancer Database',
         tijdschrift='Journal of Clinical Oncology', jaar=2018, doi='10.1200/jco.2017.75.3228', sk=201801,
         auteur='Rajyaguru et al.', score={'d': 'retro', 'n': 3980, 'mc': 1, 'cmp': 1, 't': 'A'},
         vs=['rfa', 'radiotherapie'], vsreden='RFA tegen SBRT bij niet-geopereerd HCC stadium I of II, propensity-matching en IPW (NCDB)', groep='klein',
         vgl_nl='Niet-geopereerd stadium I of II, gematcht: 5-jaarsoverleving <span class="irplus">29,8% na RFA tegen 19,3% na SBRT</span> (p<0,001); registerstudie, selectie kan meespelen.',
         vgl_en='Nonsurgically managed stage I or II, matched: 5-year survival <span class="irplus">29.8% after RFA versus 19.3% after SBRT</span> (p<0.001); registry study, selection may contribute.',
         nl='<b>Opzet:</b> observationele studie in de Amerikaanse National Cancer Database bij niet-geopereerde patiënten met HCC stadium I of II: 3684 na RFA en 296 na SBRT; propensity score matching en inverse probability weighting, met een gevoeligheidsanalyse voor ernstige fibrose of cirrose. <b>Resultaten:</b> na matching 5-jaarsoverleving 29,8% (95% BI 24,5 tot 35,3) na RFA tegen 19,3% (95% BI 13,5 tot 25,9) na SBRT (p<0,001); de gewogen analyse gaf een vergelijkbaar resultaat en het voordeel van RFA gold in alle onderzochte subgroepen. <b>Betekenis:</b> wijst op een langere overleving na RFA dan na SBRT bij niet-geopereerd vroeg HCC. Niet gerandomiseerd: lokale controle, leverfunctie en tumorgrootte staan niet in het abstract, en confounding by indication (SBRT bij moeilijker te ableren tumoren) is waarschijnlijk. De gerandomiseerde STEREO-trial (Jung et al., J Clin Oncol 2026) vond SBRT non-inferieur aan RFA voor lokale controle.',
         en='<b>Design:</b> observational study in the US National Cancer Database of nonsurgically managed patients with stage I or II HCC: 3684 after RFA and 296 after SBRT; propensity score matching and inverse probability weighting, with a sensitivity analysis for severe fibrosis or cirrhosis. <b>Results:</b> after matching, 5-year overall survival 29.8% (95% CI 24.5 to 35.3) after RFA versus 19.3% (95% CI 13.5 to 25.9) after SBRT (p<0.001); the weighted analysis gave a similar result and the benefit of RFA held in all subgroups examined. <b>Meaning:</b> suggests longer survival after RFA than after SBRT in nonsurgically managed early HCC. Non-randomised: local control, liver function and tumour size are not reported in the abstract, and confounding by indication (SBRT for tumours harder to ablate) is likely. The randomised STEREO trial (Jung et al., J Clin Oncol 2026) found SBRT non-inferior to RFA for local control.',
         pop={'geen': True, 'bewijs': ['nonsurgically managed patients with stage I or II HCC'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Microwave vs radiofrequency ablation for hepatocellular carcinoma within the Milan criteria: a propensity score analysis',
         tijdschrift='Alimentary Pharmacology & Therapeutics', jaar=2018, doi='10.1111/apt.14929', sk=201801,
         auteur='Liu et al.', score={'d': 'retro', 'n': 562, 'cmp': 1, 't': 'C'},
         vs=['mwa', 'rfa'], vsreden='microwave tegen RFA binnen Milaan, propensity score matching', groep='alg',
         vgl_nl='Binnen Milaan, gematcht: 5-jaarsoverleving 79,3% na microwave tegen 68,4% na RFA (p=0,021); bij solitair tot 3 cm niet significant (81,2% tegen 66,3%; p=0,062).',
         vgl_en='Within Milan, matched: 5-year survival 79.3% after microwave versus 68.4% after RFA (p=0.021); for solitary up to 3 cm not significant (81.2% versus 66.3%; p=0.062).',
         nl='<b>Opzet:</b> retrospectieve studie (januari 2002 tot januari 2017) bij primair HCC binnen de Milaan-criteria: 126 patiënten na microwave en 436 na RFA, vergeleken met propensity score matching. <b>Resultaten:</b> vóór matching 5-jaarsoverleving 80,1% na microwave tegen 75,8% na RFA (p=0,190) en recidiefvrije overleving 28,1% tegen 19,6% (p=0,036). Na matching 5-jaarsoverleving 79,3% tegen 68,4% (p=0,021) en recidiefvrije overleving 27,9% tegen 6,4% (p<0,001); bij solitair HCC tot 3 cm geen significant verschil (81,2% tegen 66,3%, p=0,062; recidiefvrij 37,7% tegen 17,4%, p=0,088). RFA, ligging in een risicogebied en een laag albumine waren ongunstig voor de overleving. <b>Betekenis:</b> wijst op betere uitkomsten met microwave dan met RFA binnen Milaan, niet aangetoond bij solitair tot 3 cm. Niet gerandomiseerd, over een lange periode waarin de techniek veranderde; de gerandomiseerde trial van Sugimoto et al. (JHEP Rep 2024) vond geen verschil in overleving, en de recidiefvrije overleving van 6,4% in de gematchte RFA-groep is opvallend laag.',
         en='<b>Design:</b> retrospective study (January 2002 to January 2017) of primary HCC within the Milan criteria: 126 patients after microwave and 436 after RFA, compared with propensity score matching. <b>Results:</b> before matching, 5-year overall survival 80.1% after microwave versus 75.8% after RFA (p=0.190) and recurrence-free survival 28.1% versus 19.6% (p=0.036). After matching, 5-year overall survival 79.3% versus 68.4% (p=0.021) and recurrence-free survival 27.9% versus 6.4% (p<0.001); for solitary HCC up to 3 cm no significant difference (81.2% versus 66.3%, p=0.062; recurrence-free 37.7% versus 17.4%, p=0.088). RFA, location in a risk area and low albumin were unfavourable for survival. <b>Meaning:</b> suggests better outcomes with microwave than with RFA within Milan, not shown for solitary tumours up to 3 cm. Non-randomised, over a long period in which technique changed; the randomised trial of Sugimoto et al. (JHEP Rep 2024) found no difference in survival, and the recurrence-free survival of 6.4% in the matched RFA group is strikingly low.',
         pop={'gmax': 5.0, 'nmax': 3, 'bewijs': ['To compare the efficacy of MWA vs RFA for treating primary HCC within the Milan criteria.'], 'door': DOOR}),
]

# Extra populatie: bestaande publicatie op de kaart zonder correctie (abstract in data/archief/screening/2025.json).
POP_EXTRA = {
    'doi.org/10.1016/j.clinre.2025.102750': {'gmax': 5.0, 'nmax': 1, 'bewijs': ['RFA provides comparable OS and rRFS to RHT for HCC patients with solitary intrahepatic recurrence ≤ 5 cm after hepatic resection.'], 'door': DOOR},
}

# (veld, oud, nieuw) per taal; veld is een lijst in c[taal].
TEKST = {
    'crit': {
        'nl': [
            ('(Lin et al., Eur J Surg Oncol 2026; Dai et al., Syst Rev 2026); een oudere meta-analyse van 32 studies vond ook daar een hogere sterfte na RFA (HR 1,61; Fan et al., Medicine 2020). Ook een gewogen cohort met lange follow-up vond dat (aHR 1,29; Chu et al., Liver Int 2019).',
             '(Lin et al., Eur J Surg Oncol 2026; Dai et al., Syst Rev 2026), al vonden een meta-analyse (HR 1,61; Fan et al., Medicine 2020) en een gewogen cohort (aHR 1,29; Chu et al., Liver Int 2019) ook daar een hogere sterfte na RFA.'),
            ('Bij 70-plussers wezen Europese gematchte cohorten wel op langere overleving na resectie (Conticchio et al., World J Gastroenterol 2021) en een Japans landelijk cohort bij 75-plussers (HR 1,57; Kaibori et al., Ann Surg 2019), een Koreaans cohort niet (Kim et al., Dig Dis Sci 2024).',
             'Bij ouderen wezen gematchte cohorten wel op langere overleving na resectie (Conticchio et al., World J Gastroenterol 2021; HR 1,57; Kaibori et al., Ann Surg 2019), een Koreaans cohort niet (Kim et al., Dig Dis Sci 2024).'),
        ],
        'en': [
            ('(Lin et al., Eur J Surg Oncol 2026; Dai et al., Syst Rev 2026); an earlier meta-analysis of 32 studies still found higher mortality after RFA in that group (HR 1.61; Fan et al., Medicine 2020). A weighted cohort with long follow-up found the same (aHR 1.29; Chu et al., Liver Int 2019).',
             '(Lin et al., Eur J Surg Oncol 2026; Dai et al., Syst Rev 2026), although a meta-analysis (HR 1.61; Fan et al., Medicine 2020) and a weighted cohort (aHR 1.29; Chu et al., Liver Int 2019) still found higher mortality after RFA in that group.'),
            ('In patients over 70, matched European cohorts did point to longer survival after resection (Conticchio et al., World J Gastroenterol 2021), as did a Japanese nationwide cohort aged 75 or older (HR 1.57; Kaibori et al., Ann Surg 2019); a Korean cohort did not (Kim et al., Dig Dis Sci 2024).',
             'In older patients matched cohorts did point to longer survival after resection (Conticchio et al., World J Gastroenterol 2021; HR 1.57; Kaibori et al., Ann Surg 2019); a Korean cohort did not (Kim et al., Dig Dis Sci 2024).'),
        ],
    },
    'results': {
        'nl': [
            ('<b>Veiligheid</b>: in een meta-analyse van 49 prospectieve studies (4149 patiënten, RFA of microwave) majeure complicaties bij <b>3,0%</b> (95% BI 2,50 tot 3,67) en procedure-gerelateerde sterfte binnen 90 dagen bij 1 van 4149 patiënten (Doppelt et al., Radiology 2026).',
             '<b>Veiligheid</b>: majeure complicaties <b>3,0%</b> (95% BI 2,50 tot 3,67), procedure-gerelateerde sterfte binnen 90 dagen 1 van 4149 (49 prospectieve studies, RFA of microwave; Doppelt et al., Radiology 2026).'),
            ('bij een perivasculaire tegen een niet-perivasculaire tumor (p<0,001; Kim et al., J Vasc Interv Radiol 2025); bij een peribiliaire ligging geen verschil na RFA (p=0,857; Cui et al., Insights into Imaging 2025), na microwave meer majeure complicaties',
             'perivasculair tegen niet-perivasculair (p<0,001; Kim et al., J Vasc Interv Radiol 2025); peribiliair na microwave meer majeure complicaties'),
            ('in een gerandomiseerde trial vaker een voldoende marge dan met conventionele RFA (95% versus 78,1%; Park et al., Liver Cancer 2021)',
             'vaker een voldoende marge dan conventionele RFA (95% versus 78,1%; RCT, Park et al., Liver Cancer 2021)'),
            ('<b>Na downstaging</b> met TACE naar BCLC A: 5-jaarsoverleving na microwave <b>58,1%</b> versus 61,6% bij primair BCLC A (p=0,162; Yan et al., J Vasc Interv Radiol 2022); na RFA, bij downstaging tot binnen Milaan, 66% versus 69% (p=0,74; Shi et al., Radiology 2019).',
             '<b>Na downstaging</b> met TACE: 5-jaarsoverleving na microwave <b>58,1%</b> versus 61,6% bij primair BCLC A (p=0,162; Yan et al., J Vasc Interv Radiol 2022), na RFA 66% versus 69% bij primair binnen Milaan (p=0,74; Shi et al., Radiology 2019).'),
        ],
        'en': [
            ('<b>Safety</b>: in a meta-analysis of 49 prospective studies (4149 patients, RFA or microwave) major complications in <b>3.0%</b> (95% CI 2.50 to 3.67) and procedure-related death within 90 days in 1 of 4149 patients (Doppelt et al., Radiology 2026).',
             '<b>Safety</b>: major complications <b>3.0%</b> (95% CI 2.50 to 3.67), procedure-related death within 90 days 1 of 4149 (49 prospective studies, RFA or microwave; Doppelt et al., Radiology 2026).'),
            ('for a perivascular versus a non-perivascular tumour (p<0.001; Kim et al., J Vasc Interv Radiol 2025); no difference for a peribiliary location after RFA (p=0.857; Cui et al., Insights into Imaging 2025), but more major complications after microwave',
             'perivascular versus non-perivascular (p<0.001; Kim et al., J Vasc Interv Radiol 2025); peribiliary more major complications after microwave'),
            ('in a randomised trial a sufficient margin more often than with conventional RFA (95% versus 78.1%; Park et al., Liver Cancer 2021)',
             'a sufficient margin more often than conventional RFA (95% versus 78.1%; RCT, Park et al., Liver Cancer 2021)'),
            ('<b>After downstaging</b> with TACE to BCLC A: 5-year survival after microwave <b>58.1%</b> versus 61.6% in initial BCLC A (p=0.162; Yan et al., J Vasc Interv Radiol 2022); after RFA, with downstaging to within Milan, 66% versus 69% (p=0.74; Shi et al., Radiology 2019).',
             '<b>After downstaging</b> with TACE: 5-year survival after microwave <b>58.1%</b> versus 61.6% in initial BCLC A (p=0.162; Yan et al., J Vasc Interv Radiol 2022), after RFA 66% versus 69% in initial within-Milan (p=0.74; Shi et al., Radiology 2019).'),
        ],
    },
}

# (groep, paar, sleutel, oud, nieuw) per taal, in res_groepen[..]['vgl_sam'][paar][sleutel]
GROEP_TEKST = {
    'nl': [
        ('klein', 'ablatie|chirurgie', 'n', "Vier RCT's, waarvan SURF (Japan) de grootste;",
         "Vijf RCT's, waarvan SURF (Japan) de grootste en een Koreaanse vroegtijdig gestopt (Lee et al., Ann Surg Treat Res 2018);"),
        ('klein', 'ablatie|radiotherapie', 'o', 'in het gewogen cohort hogere sterfte na SBRT (aHR 2,04), mogelijk door restconfounding (Hepatol Commun 2023).',
         'in het gewogen cohort hogere sterfte na SBRT (aHR 2,04), mogelijk door restconfounding (Hepatol Commun 2023); in een Amerikaans landelijk register 5-jaarsoverleving 29,8% na RFA tegen 19,3% na SBRT (gematcht; Rajyaguru et al., J Clin Oncol 2018).'),
        ('alg', 'mwa|rfa', 'o', 'Geen verschil in overleving (Sugimoto et al., JHEP Rep 2024; Yu et al., Abdom Radiol 2021).',
         'Geen verschil in overleving in de RCT en een meta-analyse van RCT\'s (Sugimoto et al., JHEP Rep 2024; Yu et al., Abdom Radiol 2021); in een gematcht cohort binnen Milaan 5-jaarsoverleving 79,3% na microwave tegen 68,4% na RFA, niet significant bij solitair tot 3 cm (Liu et al., Aliment Pharmacol Ther 2018).'),
    ],
    'en': [
        ('klein', 'ablatie|chirurgie', 'n', 'Four RCTs, of which SURF (Japan) is the largest;',
         'Five RCTs, of which SURF (Japan) is the largest and a Korean one stopped early (Lee et al., Ann Surg Treat Res 2018);'),
        ('klein', 'ablatie|radiotherapie', 'o', 'in the weighted cohort higher mortality after SBRT (aHR 2.04), possibly due to residual confounding (Hepatol Commun 2023).',
         'in the weighted cohort higher mortality after SBRT (aHR 2.04), possibly due to residual confounding (Hepatol Commun 2023); in a US national registry 5-year survival 29.8% after RFA versus 19.3% after SBRT (matched; Rajyaguru et al., J Clin Oncol 2018).'),
        ('alg', 'mwa|rfa', 'o', None, None),  # Engelse tekst wordt hieronder opgezocht
    ],
}

VGL_RES_KORT = {
    'doi.org/10.1016/j.jhep.2020.03.005': {
        'nl': 'Lokaal recidief na 3 jaar 21,2% na SBRT tegen 27,9% na RFA (gematcht HR 0,36), bij een ongunstiger SBRT-groep; toxiciteit graad 3 of hoger 1,6% tegen 2,6%.',
        'en': 'Local recurrence at 3 years 21.2% after SBRT versus 27.9% after RFA (matched HR 0.36), with a less favourable SBRT group; grade 3 or higher toxicity 1.6% versus 2.6%.',
    },
}

BESLUITEN = {
 # 2019
 '10.1007/s00330-019-06351-0': ('afgewezen', 'geen ablatievraag: diagnostische MRI (gadoxetaat en DWI) voor vroeg recidief na resectie of ablatie'),
 '10.2147/cmar.s179540': ('afgewezen', 'buiten IR: fractiedosis bij 3D-conforme radiotherapie, geen ablatiearm'),
 '10.1159/000497112': ('gezien_archief', 'minimaal invasieve resectie tegen RFA (59 gematchte paren): OS en DFS beter na resectie, alleen p-waarden; Song (Br J Surg 2024, RCT) en Giuliante (JHEP Rep 2025) op de pagina'),
 '10.1007/s10620-019-05733-0': ('gezien_archief', 'TACE plus RFA tegen TACE alleen bij recidief tot 5 cm na resectie (96 tegen 63, IPW): DFS beter met de combinatie; recidiefgroep steunt op RCTs van Xia (JAMA Oncol 2020) en Zhang (Radiology 2025)'),
 '10.1080/02656736.2019.1648886': ('gezien_archief', 'stereotactische RFA bij subcardiaal HCC (79 patiënten tegen gematchte controles): lokaal recidief 7,0%, geen verschil met andere ligging; eencentrumtechniek, raakt de kaarttekst niet'),
 '10.7150/jca.31246': ('gezien_archief', 'resectie tegen ablatie bij multifocaal BCLC A (46 gematchte paren): 5-jaars OS 77,0% tegen 83,6% (p=0,790), RFS 40,4% tegen 16,9%, minder majeure complicaties na ablatie; Viana (J Liver Cancer 2026, meta-analyse multinodulair BCLC A) op de pagina'),
 '10.12659/msm.916451': ('afgewezen', 'geen getallen: SEER-analyse naar tumorgrootte onder 1 cm, vergelijking van behandelingen zonder kerngetallen in het abstract'),
 '10.1080/02656736.2019.1606456': ('afgewezen', 'buiten kaartvraag: microwave als hulpmiddel bij laparoscopische resectie (26 paren)'),
 # 2018
 '10.1136/bmjopen-2017-021269': ('gezien_archief', 'netwerkmeta-analyse van 74 studies (vooral niet-gerandomiseerd): rangorde resectie, TACE plus RFA, RFA, microwave, PEI, veel vergelijkingen niet significant en geen effectmaten in het abstract; Charbonneau (HPB 2024) en Patel (JAMA Netw Open 2024), meta-analyses van RCTs, op de pagina'),
 '10.2147/ott.s170836': ('gezien_archief', 'meta-analyse van prognostische factoren na RFA (34 studies, 11216 patiënten; Child-Pugh B HR 2,32); abstract deels afgebroken; geen behandelvergelijking, raakt de kaarttekst niet; screening als meta van RCTs is onjuist'),
 '10.1007/s00270-018-2069-y': ('afgewezen', 'zwak bewijs: IRE met of zonder NK-celtherapie, 40 patiënten, overlevingsgetallen in het abstract inconsistent'),
 '10.1177/1724600818760234': ('afgewezen', 'geen ablatievraag: prognostische waarde van PIVKA-II (meta-analyse)'),
 '10.1016/j.lfs.2018.06.016': ('gezien_archief', 'meta-analyse (16 studies) ligging en lokale tumorprogressie na RFA: subcapsulair meer LTP (p=0,04, I2 65%), perivasculair niet (p=0,54, I2 77%); geen effectmaten; Kim (J Vasc Interv Radiol 2025) en Han (Eur Radiol 2023) op de pagina zijn recenter'),
 '10.1371/journal.pone.0192173': ('gezien_archief', 'kleine RCT (69 patiënten) twee RFA-elektrodetechnieken: LTP-vrije overleving gelijk (p=0,687); technische variant, raakt de kaarttekst niet'),
 '10.1016/j.hpb.2018.04.006': ('gezien_archief', 'eencentrum ITT-analyse transplantatie, resectie en thermale ablatie (444): 5-jaars OS 73%, 54% en 49%, ongecorrigeerd; SURF en gecorrigeerde cohorten op de pagina'),
 '10.4174/astr.2018.94.2.74': ('opgenomen', 'RCT RFA tegen resectie bij solitair 2 tot 4 cm, vroegtijdig gestopt (29 tegen 34): 5-jaars OS 86,2% tegen 83,4% (p=0,812), DFS 31,2% tegen 44,4%, meer lokaal recidief na RFA; volledige tekst gelezen; RCT die op de pagina ontbrak; vgl_res en noot klein; latest'),
 '10.1080/02656736.2018.1424946': ('afgewezen', 'buiten kaartvraag: pregabaline voor pijnstilling na RFA (RCT, anesthesiologie)'),
 '10.3760/cma.j.issn.0376-2491.2018.08.004': ('afgewezen', 'buiten kaartvraag: dexmedetomidine tegen remifentanil bij sedatie voor RFA (RCT, anesthesiologie)'),
 '10.1111/1754-9485.12754': ('gezien_archief', 'SEER-Medicare RFA tegen SBRT (408 tegen 32): na propensity-correctie geen verschil in overleving of kosten; te weinig SBRT, STEREO (RCT) en Rajyaguru (J Clin Oncol 2018, in deze ronde opgenomen) sterker'),
 '10.1186/s12885-018-5069-z': ('gezien_archief', 'follow-upinterval na ablatie (616): bij hoog risico 5-jaars OS 69,9% tegen 42,7% met kort interval; surveillance, raakt de kaarttekst niet'),
 '10.1200/jco.2017.75.3228': ('opgenomen', 'NCDB RFA tegen SBRT bij niet-geopereerd stadium I of II (3684 tegen 296, PSM en IPW): 5-jaars OS 29,8% tegen 19,3% (p<0,001); grootste vergelijking, confounding by indication waarschijnlijk; vgl klein ablatie|radiotherapie aangevuld; latest'),
 '10.1148/radiol.2018172822': ('afgewezen', 'commentaar zonder eigen data en zonder abstract'),
 '10.1136/gutjnl-2018-316408': ('afgewezen', 'translationeel: biomarkers in STORM (adjuvant sorafenib), vooral na resectie; STORM zelf staat op de pagina'),
 '10.1200/jco.2018.78.1005': ('afgewezen', 'commentaar (brief) zonder eigen data en zonder abstract'),
 '10.26355/eurrev_201810_16144': ('afgewezen', 'zwak bewijs: TACE tegen RFA (31 tegen 31) met serummarkers en kortetermijnrespons, abstract afgebroken'),
 '10.1016/j.ijsu.2018.04.048': ('gezien_archief', 'meta-analyse van 5 studies (729) resectie tegen RFA bij solitair tot 2 cm: 5-jaars OS HR 0,63 voor resectie; Fan (Medicine 2020, 32 studies), Lin (Eur J Surg Oncol 2026) en Dai (Syst Rev 2026) op de pagina'),
 '10.3348/kjr.2018.19.4.613': ('gezien_archief', 'meta-analyse TACE plus RFA tegen resectie binnen Milaan (7 case-control en 1 RCT): alleen 1-jaars OS beter, 3- en 5-jaars OS en RFS gelijk, minder majeure complicaties (OR 1,88) en kortere opname; vooral niet-gerandomiseerd; Zhang (Radiology 2025, RCT) en Peng (J Clin Oncol 2013) op de pagina'),
 '10.19779/j.cnki.2096-3602.2018.01.10': ('afgewezen', 'dubbel: dezelfde meta-analyse als Wang et al. (Korean J Radiol 2018, 10.3348/kjr.2018.19.4.613)'),
 '10.1080/17474124.2018.1503531': ('gezien_archief', 'netwerkmeta-analyse van 14 RCTs (resectie, RFA, PEI, PAI): RFA beste ablatievorm, resectie meer bijwerkingen; Charbonneau (HPB 2024) en Wade (Health Technol Assess 2023) recenter op de pagina'),
 '10.3348/kjr.2018.19.2.237': ('afgewezen', 'verkeerde vergelijking: TACE plus microwave tegen TACE alleen bij groot of multinodulair HCC, ongecorrigeerd; hoort eerder bij hcc-tace'),
 '10.1097/mcg.0000000000000841': ('gezien_archief', 'AFP-respons na RFA als prognostische factor (255 patiënten met HBV); geen behandelvergelijking, raakt de kaarttekst niet'),
 '10.1016/j.jvir.2018.04.023': ('gezien_archief', 'NCDB RFA tegen resectie tot 2 cm (620 tegen 213): na matching geen verschil in OS (p=0,646); Lin (Eur J Surg Oncol 2026) en Dai (Syst Rev 2026) op de pagina laten dit groter zien'),
 '10.1111/liv.13670': ('gezien_archief', 'Japans landelijk register, hypovasculair HCC tot 2 cm (853, gewogen 732): OS niet verschillend tussen resectie, RFA en PEI (5 jaar 70%, 75%, 73%); bijzondere populatie (vroeg, hypovasculair), raakt de kaarttekst niet'),
 '10.1016/j.crad.2018.02.007': ('gezien_archief', 'RFA tegen resectie bij multipel HCC binnen Milaan, 20 gematchte paren: RFS en OS niet significant anders; te klein, Viana (J Liver Cancer 2026) op de pagina'),
 '10.1053/j.gastro.2018.04.027': ('afgewezen', 'geen ablatievraag: naleving van HCC-surveillance (CirVir)'),
 '10.21873/anticanres.12997': ('gezien_archief', 'SEER RFA tegen cryoablatie (91 gematchte paren): geen verschil in OS of LCSS; RCTs van Wang (Hepatology 2015) en Luo (Liver Int 2022) op de pagina'),
 '10.1111/apt.14929': ('opgenomen', 'microwave tegen RFA binnen Milaan (126 tegen 436, PSM): 5-jaars OS 79,3% tegen 68,4% (p=0,021), niet significant bij solitair tot 3 cm; grootste gematchte vergelijking met 5 jaar, nuanceert geen verschil in overleving; vgl alg mwa|rfa aangevuld; latest'),
 '10.1245/s10434-017-6329-x': ('gezien_archief', 'salvagetransplantatie na RFA of resectie (48 tegen 48 gematcht): 5-jaars overleving 70% tegen 69%; transplantatie, raakt de kaarttekst niet'),
 '10.1016/j.ajg.2018.02.004': ('afgewezen', 'geen ablatievraag: overleving bij HCV-HCC in Egypte, ongecorrigeerd per behandeling'),
 '10.1007/s00330-018-5902-4': ('gezien_archief', 'NCDB RFA tegen resectie (8211 tegen 10085, gematcht): opname korter na RFA, OS beter na resectie (5 jaar 29,9% tegen 45,7%), gelijk onder 15 mm; abstract deels afgebroken; Charalel (J Am Coll Radiol 2022) en Lin (Eur J Surg Oncol 2026) op de pagina'),
}

SCREENING_JAREN = (2019, 2018)


def main():
    titels, pmids = {}, {}
    for j in SCREENING_JAREN:
        for it in json.load(open(f'data/archief/screening/{j}.json'))['items']:
            k = (it.get('doi') or '').lower()
            if k in BESLUITEN:
                titels.setdefault(k, it['titel'].rstrip('.'))
                pmids.setdefault(k, it.get('pmid'))
    ontbreekt = [k for k in BESLUITEN if k not in titels]
    if ontbreekt:
        sys.exit(f'TITEL NIET GEVONDEN: {ontbreekt}')
    for p in PUBS:
        if titels[p['doi'].lower()] != p['titel']:
            sys.exit(f"TITEL WIJKT AF: {p['doi']}: {titels[p['doi'].lower()]}")

    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    d['afkortingen'].setdefault('Annals of Surgical Treatment and Research', 'Ann Surg Treat Res')

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        if norm(url) not in bestaand:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], p['score']])
            c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], p['score']])
            wijz.append('pub ' + p['doi'])
        for t in ('nl', 'en'):
            if norm(url) not in c[t]['vgl_res']:
                c[t]['vgl_res'][norm(url)] = p['vgl_' + t]
                wijz.append(f'vgl_res/{t}: {p["doi"]}')
            c[t]['vgl_pop'].setdefault(norm(url), p['groep'])

    for u, per in VGL_RES_KORT.items():
        for t in ('nl', 'en'):
            if c[t]['vgl_res'].get(u) != per[t]:
                c[t]['vgl_res'][u] = per[t]
                wijz.append(f'vgl_res/{t} ingekort: {u}')

    for veld, per_taal in TEKST.items():
        for taal, paren in per_taal.items():
            lst = c[taal][veld]
            for oud, nieuw in paren:
                if any(nieuw in x for x in lst):
                    continue
                idx = [i for i, x in enumerate(lst) if oud in x]
                if len(idx) != 1:
                    sys.exit(f'TEKST NIET EENDUIDIG GEVONDEN ({veld}/{taal}): {oud[:60]} -> {len(idx)}')
                lst[idx[0]] = lst[idx[0]].replace(oud, nieuw)
                wijz.append(f'{veld}/{taal}: {oud[:40]}')

    # Engelse tegenhanger van mwa|rfa 'o' (letterlijke tekst opzoeken)
    en_mwa_oud = 'No survival difference (Sugimoto et al., JHEP Rep 2024; Yu et al., Abdom Radiol 2021).'
    en_mwa_nieuw = ('No difference in survival in the RCT and a meta-analysis of RCTs (Sugimoto et al., JHEP Rep 2024; Yu et al., Abdom Radiol 2021); '
                    'in a matched cohort within Milan 5-year survival 79.3% after microwave versus 68.4% after RFA, not significant for solitary up to 3 cm (Liu et al., Aliment Pharmacol Ther 2018).')
    for taal, items in GROEP_TEKST.items():
        groepen = {g['id']: g for g in c[taal]['res_groepen']}
        for gid, paar, sl, oud, nieuw in items:
            if oud is None:
                oud, nieuw = en_mwa_oud, en_mwa_nieuw
            v = groepen[gid]['vgl_sam'][paar]
            if nieuw in v[sl]:
                continue
            if oud not in v[sl]:
                sys.exit(f'GROEPTEKST NIET GEVONDEN ({taal}/{gid}/{paar}/{sl}): {v[sl][:120]}')
            v[sl] = v[sl].replace(oud, nieuw)
            wijz.append(f'res_groepen/{taal}/{gid}/{paar}/{sl}')

    for veld in ('crit', 'results', 'latest', 'core'):
        if len(c['nl'][veld]) != len(c['en'][veld]):
            sys.exit(f'{veld} NL/EN ONGELIJK')
    for t in ('nl', 'en'):
        for p in PUBS:
            u = norm('https://doi.org/' + p['doi'])
            if len(c[t]['vgl_res'][u].split()) > 30:
                sys.exit(f'VGL_RES TE LANG {t} {u}')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    for doi, (besluit, reden) in BESLUITEN.items():
        if doi.lower() in al:
            continue
        g.append({'doi': doi, 'pmid': pmids[doi.lower()], 'titel': titels[doi.lower()], 'datum': DATUM, 'kaart': KAART,
                  'besluit': besluit, 'reden': reden, 'bron': 'archief'})
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    for u, v in POP_EXTRA.items():
        pc['pubs'].setdefault(u, v)
    with open('pipeline/populatie-correcties.json', 'w') as f:
        json.dump(pc, f, ensure_ascii=False, indent=1); f.write('\n')

    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': p['vs'], 'reden': p['vsreden'], 'door': DOOR})
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN))


if __name__ == '__main__':
    main()
