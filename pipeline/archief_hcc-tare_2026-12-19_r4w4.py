#!/usr/bin/env python3
# Archiefronde 2026-12-19, run 4, werker 4: kaart hcc-tare (open niveau-A-items 2023, 2022 en 2021).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json
# (geen volledige teksten beschikbaar voor deze items in data/archief/volledig).
import json, re, sys

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM
KAART = 'hcc-tare'


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- publicaties
PUBS = [
    dict(titel='Radiation segmentectomy for curative intent of unresectable very early to early stage hepatocellular carcinoma (RASER): a single-centre, single-arm study',
         tijdschrift='Lancet Gastroenterology and Hepatology', jaar=2022, doi='10.1016/S2468-1253(22)00091-7', sk=202209,
         auteur='Kim et al.', score={'d': 'prosp', 'n': 29, 'mc': 0, 'cmp': 0, 't': 'A'},
         vs=[], vsreden='enkelarmige studie, geen vergelijking tussen behandelingen',
         nl='<b>Opzet:</b> prospectieve, enkelarmige studie in één centrum (inclusie 2016 tot 2019) bij solitair HCC van 3 cm of kleiner, ongunstig gelegen voor ablatie, zonder metastasen of macrovasculaire invasie (Child-Pugh A tot B7, ECOG 0); primair eindpunt respons van de doellaesie volgens mRECIST, follow-up tot 24 maanden. <b>Resultaten:</b> 29 patiënten: initiële complete respons bij 24 (83%), partiële respons bij 5 (17%); blijvende complete respons bij 26 (90%). Graad 3 leukopenie bij 14% en trombocytopenie bij 7%; twee niet-laboratoriumbijwerkingen van graad 3 (7%: één arterieel letsel, één ascites); één overlijden, niet behandelingsgerelateerd. <b>Kanttekening:</b> klein (29 patiënten), één centrum en gefinancierd door de fabrikant; geen vergelijkingsarm, en respons op beeldvorming is geen overleving.',
         en='<b>Design:</b> prospective, single-arm, single-centre study (enrolment 2016 to 2019) in solitary HCC of 3 cm or less, unfavourably located for ablation, without metastasis or macrovascular invasion (Child-Pugh A to B7, ECOG 0); primary endpoint target lesion response by mRECIST, follow-up up to 24 months. <b>Results:</b> 29 patients: initial complete response in 24 (83%), partial response in 5 (17%); sustained complete response in 26 (90%). Grade 3 leukopenia in 14% and thrombocytopenia in 7%; two non-laboratory grade 3 adverse events (7%: one arterial injury, one ascites); one death, not treatment related. <b>Caveat:</b> small (29 patients), single centre and funded by the manufacturer; no comparison arm, and imaging response is not survival.',
         vgl_nl=None, vgl_en=None,
         pop={'gmax': 3.0, 'nmax': 1, 'bewijs': ['solitary hepatocellular carcinoma with unfavourable location for ablation', 'Eligibility criteria included measurable disease 3 cm or less in diameter'], 'door': DOOR}),
    dict(titel='Effect of Yttrium-90 transarterial radioembolization in patients with non-surgical hepatocellular carcinoma: A systematic review and meta-analysis',
         tijdschrift='PLOS ONE', jaar=2021, doi='10.1371/journal.pone.0247958', sk=202103,
         auteur='Lemieux et al.', score={'d': 'meta_rct', 'n': 1439, 'cmp': 1, 't': 'C'},
         vs=[], vsreden='meta-analyse van RCT met wisselende standaardbehandeling als vergelijker, geen eenduidig paar',
         nl='<b>Opzet:</b> systematische review en meta-analyse van gerandomiseerde trials (tot april 2020) die TARE met yttrium-90 vergeleken met standaardbehandeling bij niet-chirurgisch HCC; risico op bias beoordeeld met RoB 2. <b>Resultaten:</b> 8 studies (1439 patiënten): geen verschil in totale overleving (HR 0,99; 95%-BI 0,81 tot 1,21; 6 studies; I² 77,6%), wel minder bijwerkingen van graad 3 of hoger na TARE (RR 0,64; 95%-BI 0,45 tot 0,92; 7 studies; I² 66%). Geen verschil in progressievrije overleving, tijd tot progressie, ziektecontrole of gastro-intestinale ulcera. <b>Kanttekening:</b> forse heterogeniteit, en de standaardbehandeling als vergelijker verschilt per trial.',
         en='<b>Design:</b> systematic review and meta-analysis of randomised trials (up to April 2020) comparing yttrium-90 TARE with standard treatment in non-surgical HCC; risk of bias assessed with RoB 2. <b>Results:</b> 8 studies (1439 patients): no difference in overall survival (HR 0.99; 95% CI 0.81 to 1.21; 6 studies; I² 77.6%), but fewer grade 3 or higher adverse events after TARE (RR 0.64; 95% CI 0.45 to 0.92; 7 studies; I² 66%). No difference in progression-free survival, time to progression, disease control or gastrointestinal ulcers. <b>Caveat:</b> substantial heterogeneity, and the standard treatment used as comparator differs between trials.',
         vgl_nl=None, vgl_en=None,
         pop={'geen': True, 'door': DOOR}),
    dict(titel='Health-related quality of life in locally advanced hepatocellular carcinoma treated by either radioembolisation or sorafenib (SARAH trial)',
         tijdschrift='European Journal of Cancer', jaar=2021, doi='10.1016/j.ejca.2021.05.032', sk=202109,
         auteur='Pereira et al.', score={'d': 'rct', 'n': 285, 'mc': 1, 'cmp': 1, 't': 'B'},
         vs=['tare', 'systemisch'], vsreden='TARE tegenover sorafenib (SARAH), kwaliteit van leven',
         nl='<b>Opzet:</b> nevenstudie van de gerandomiseerde SARAH-trial: kwaliteit van leven (EORTC QLQ-C30) bij patiënten met lokaal gevorderd of inoperabel HCC die TARE of ten minste één dosis sorafenib kregen, zonder grote protocolafwijking en met ten minste één meting na de start; gemeten tot progressie. <b>Resultaten:</b> 285 patiënten (122 TARE, 163 sorafenib); invulpercentage 77,5% tegen 80,4% (p=0,25). Mediane tijd tot verslechtering van de algemene gezondheid 3,9 maanden (95%-BI 3,7 tot 4,3) na TARE tegen 2,6 maanden (95%-BI 2,0 tot 3,0) met sorafenib; significante behandeleffecten op vermoeidheid, algemene gezondheid, verlies van eetlust, diarree en sociaal functioneren. <b>Kanttekening:</b> geen intention-to-treatpopulatie en open-label; de totale overleving was in SARAH niet beter met TARE.',
         en='<b>Design:</b> ancillary study of the randomised SARAH trial: quality of life (EORTC QLQ-C30) in patients with locally advanced or inoperable HCC who received TARE or at least one dose of sorafenib, without major protocol deviation and with at least one assessment after baseline; measured until progression. <b>Results:</b> 285 patients (122 TARE, 163 sorafenib); completion rates 77.5% versus 80.4% (p=0.25). Median time to deterioration of global health status 3.9 months (95% CI 3.7 to 4.3) after TARE versus 2.6 months (95% CI 2.0 to 3.0) with sorafenib; significant treatment effects on fatigue, global health status, appetite loss, diarrhoea and social functioning. <b>Caveat:</b> not the intention-to-treat population and open label; overall survival in SARAH was not better with TARE.',
         vgl_nl='<span class="irplus">Kwaliteit van leven langer behouden: mediane tijd tot verslechtering van de algemene gezondheid 3,9 tegen 2,6 maanden</span> na TARE tegen sorafenib (285 patiënten uit SARAH, geen intention-to-treat); de overleving verschilde in SARAH niet significant.',
         vgl_en='<span class="irplus">Quality of life preserved longer: median time to deterioration of global health status 3.9 versus 2.6 months</span> after TARE versus sorafenib (285 patients from SARAH, not intention to treat); survival in SARAH did not differ significantly.',
         pop={'geen': True, 'door': DOOR}),
    dict(titel='Comparative Efficacy of Atezolizumab plus Bevacizumab and Other Treatment Options for Patients with Unresectable Hepatocellular Carcinoma: A Network Meta-Analysis',
         tijdschrift='Liver Cancer', jaar=2021, doi='10.1159/000515302', sk=202107,
         auteur='Vogel et al.', score={'d': 'meta_rct', 'n': 3897, 'cmp': 1, 't': 'B'},
         vs=['tare', 'systemisch'], vsreden='indirecte vergelijking SIRT tegenover atezolizumab-bevacizumab (netwerkmeta-analyse van RCT)',
         nl='<b>Opzet:</b> systematische review en Bayesiaanse netwerkmeta-analyse van gerandomiseerde trials (2007 tot maart 2020) van eerstelijnsbehandeling bij lokaal gevorderd of gemetastaseerd irresectabel HCC, met indirecte vergelijkingen van onder meer atezolizumab plus bevacizumab, sorafenib, lenvatinib, nivolumab, SIRT en TACE. <b>Resultaten:</b> 9 studies (3897 deelnemers): totale overleving gunstiger voor atezolizumab-bevacizumab dan voor SIRT (odds ratio 0,51; 95%-CrI 0,32 tot 0,82; posterieure kans op superioriteit 100%), en ook tegenover sorafenib (0,59; 95%-CrI 0,39 tot 0,87), lenvatinib (0,63) en nivolumab (0,68). <b>Kanttekening:</b> indirecte vergelijking zonder rechtstreekse trial; verschillen tussen de trialpopulaties zijn maar beperkt te corrigeren.',
         en='<b>Design:</b> systematic review and Bayesian network meta-analysis of randomised trials (2007 to March 2020) of first-line treatment for locally advanced or metastatic unresectable HCC, with indirect comparisons of atezolizumab plus bevacizumab, sorafenib, lenvatinib, nivolumab, SIRT and TACE, among others. <b>Results:</b> 9 studies (3897 participants): overall survival favoured atezolizumab-bevacizumab over SIRT (odds ratio 0.51; 95% CrI 0.32 to 0.82; posterior probability of superiority 100%), and also over sorafenib (0.59; 95% CrI 0.39 to 0.87), lenvatinib (0.63) and nivolumab (0.68). <b>Caveat:</b> indirect comparison without a head-to-head trial; differences between trial populations can only partly be adjusted for.',
         vgl_nl='Indirecte vergelijking (netwerkmeta-analyse van 9 trials): totale overleving gunstiger voor atezolizumab-bevacizumab dan voor SIRT (odds ratio 0,51; 95%-CrI 0,32 tot 0,82). Geen rechtstreekse trial.',
         vgl_en='Indirect comparison (network meta-analysis of 9 trials): overall survival favoured atezolizumab-bevacizumab over SIRT (odds ratio 0.51; 95% CrI 0.32 to 0.82). No head-to-head trial.',
         pop={'geen': True, 'door': DOOR}),
    dict(titel='Cost-Utility Analysis of Transarterial Radioembolization With Yttrium-90 Resin Microspheres Compared With Sorafenib in Locally Advanced and Inoperable Hepatocellular Carcinoma',
         tijdschrift='Clinical Therapeutics', jaar=2021, doi='10.1016/j.clinthera.2021.04.018', sk=202107,
         auteur='Zarca et al.', score=None,
         vs=['tare', 'systemisch'], vsreden='kosten-utiliteit TARE tegenover sorafenib op SARAH-gegevens',
         nl='<b>Opzet:</b> kosten-utiliteitsanalyse op patiëntgegevens uit de gerandomiseerde SARAH-trial (zorggebruik, progressievrije en totale overleving, kwaliteit van leven), geëxtrapoleerd met een partitioned survival model; Frans perspectief. <b>Resultaten:</b> TARE gaf tegenover sorafenib gemiddeld een verlies van 0,036 levensjaar en een winst van 0,006 QALY, bij €17.179 (95%-BI 9926 tot 24.280) hogere kosten; ICER €3.153.086 per QALY. In de probabilistische gevoeligheidsanalyse was er 50% kans dat TARE gedomineerd werd, en in alle gevoeligheidsanalyses bleef de ICER boven €450.000 per QALY of was TARE gedomineerd. <b>Kanttekening:</b> Franse kosten en sorafenib als vergelijker; zegt niets over de huidige eerstelijns immuuntherapie of over gepersonaliseerde dosimetrie.',
         en='<b>Design:</b> cost-utility analysis using patient-level data from the randomised SARAH trial (resource use, progression-free and overall survival, quality of life), extrapolated with a partitioned survival model; French perspective. <b>Results:</b> compared with sorafenib, TARE gave an average loss of 0.036 life-years and a gain of 0.006 QALY, at €17,179 (95% CI 9,926 to 24,280) higher cost; ICER €3,153,086 per QALY. In the probabilistic sensitivity analysis there was a 50% risk that TARE was dominated, and in all sensitivity analyses the ICER stayed above €450,000 per QALY or TARE was dominated. <b>Caveat:</b> French costs and sorafenib as comparator; says nothing about current first-line immunotherapy or personalised dosimetry.',
         vgl_nl='Kosten-utiliteitsanalyse op SARAH-gegevens (Frankrijk): TARE duurder dan sorafenib bij nagenoeg gelijke QALY\'s (winst 0,006), ICER €3.153.086 per QALY; niet kosteneffectief bij de gangbare drempels.',
         vgl_en='Cost-utility analysis on SARAH data (France): TARE more expensive than sorafenib with almost equal QALYs (gain 0.006), ICER €3,153,086 per QALY; not cost-effective at the usual thresholds.',
         pop={'geen': True, 'door': DOOR}),
    dict(titel='Safety and Efficacy of 166Ho Radioembolization in Hepatocellular Carcinoma: The HEPAR Primary Study',
         tijdschrift='Journal of Nuclear Medicine', jaar=2022, doi='10.2967/jnumed.122.263823', sk=202212,
         auteur='Reinders et al.', score={'d': 'prosp', 'n': 31, 'cmp': 0, 't': 'B'},
         vs=[], vsreden='enkelarmige studie, geen vergelijking tussen behandelingen',
         nl='<b>Opzet:</b> prospectieve, enkelarmige vroege fase 2-studie van radio-embolisatie met holmium-166 bij meetbaar, leverdominant HCC in BCLC-stadium B of C, Child-Pugh tot B7 en ECOG 0 tot 1, zonder curatieve optie; primair eindpunt onaanvaardbare toxiciteit. <b>Resultaten:</b> 31 patiënten (71% BCLC B, 29% BCLC C; 87% multifocaal): onaanvaardbare toxiciteit bij 3 van 31; klinische toxiciteit van graad 3 tot 5 bij hooguit 10%. Na 3 maanden complete of partiële respons volgens mRECIST bij 54% van de doellaesies; mediane totale overleving 14,9 maanden (95%-BI 10,4 tot 24,9); geen significante verandering in kwaliteit van leven of pijn. <b>Kanttekening:</b> eerste prospectieve gegevens over holmium bij HCC, maar klein en zonder vergelijkingsarm; respons per laesie.',
         en='<b>Design:</b> prospective, single-arm early phase 2 study of holmium-166 radioembolization in measurable, liver-dominant HCC in BCLC stage B or C, Child-Pugh up to B7 and ECOG 0 to 1, without curative options; primary endpoint unacceptable toxicity. <b>Results:</b> 31 patients (71% BCLC B, 29% BCLC C; 87% multifocal): unacceptable toxicity in 3 of 31; grade 3 to 5 clinical toxicity in no more than 10%. At 3 months complete or partial response by mRECIST in 54% of target lesions; median overall survival 14.9 months (95% CI 10.4 to 24.9); no significant change in quality of life or pain. <b>Caveat:</b> first prospective data on holmium in HCC, but small and without a comparison arm; response per lesion.',
         vgl_nl=None, vgl_en=None,
         pop={'geen': True, 'door': DOOR}),
]

AFKORTINGEN = {
    'PLOS ONE': 'PLoS One',
    'Clinical Therapeutics': 'Clin Ther',
}

# ---------------------------------------------------------------- tekstwijzigingen
# (pad, taal, oud fragment, nieuw fragment); pad = ('results', index) | ('vgl_sam', sleutel) | ('sterk', index)
VERVANG = [
    # 1. results, regel radiation segmentectomy: prospectieve RASER-studie erbij
    (('results', 0), 'nl',
     '(LEGACY, retrospectief, 162 patiënten; Salem et al., Hepatology 2021).',
     '(LEGACY, retrospectief, 162 patiënten; Salem et al., Hepatology 2021). In de prospectieve RASER-studie (29 patiënten met een tumor tot 3 cm, ongunstig gelegen voor ablatie) was de initiële complete respons <b>83%</b>, blijvend bij 90% (Kim et al., Lancet Gastroenterol Hepatol 2022).'),
    (('results', 0), 'en',
     '(LEGACY, retrospective, 162 patients; Salem et al., Hepatology 2021).',
     '(LEGACY, retrospective, 162 patients; Salem et al., Hepatology 2021). In the prospective RASER study (29 patients with a tumour up to 3 cm, unfavourably located for ablation), initial complete response was <b>83%</b>, sustained in 90% (Kim et al., Lancet Gastroenterol Hepatol 2022).'),
    # 2. vgl_sam TARE tegen systemisch: netwerkmeta (Vogel) en kosten-utiliteit (Zarca)
    (('vgl_sam', 'tare|systemisch'), 'nl',
     'met numeriek kortere progressievrije overleving na TARE (4,4 tegen 6,8 maanden; p=0,068; Agirrezabal et al.).',
     'met numeriek kortere progressievrije overleving na TARE (4,4 tegen 6,8 maanden; p=0,068; Agirrezabal et al.). Een netwerkmeta-analyse van gerandomiseerde trials wees indirect op een langere overleving met atezolizumab-bevacizumab dan met SIRT (odds ratio 0,51; 95%-CrI 0,32 tot 0,82; Vogel et al.). Een kosten-utiliteitsanalyse op SARAH-gegevens (Frankrijk) vond TARE duurder dan sorafenib bij nagenoeg gelijke QALY\'s en niet kosteneffectief (Zarca et al.).'),
    (('vgl_sam', 'tare|systemisch'), 'en',
     'with numerically shorter progression-free survival after TARE (4.4 versus 6.8 months; p=0.068; Agirrezabal et al.).',
     'with numerically shorter progression-free survival after TARE (4.4 versus 6.8 months; p=0.068; Agirrezabal et al.). A network meta-analysis of randomised trials indirectly suggested longer survival with atezolizumab-bevacizumab than with SIRT (odds ratio 0.51; 95% CrI 0.32 to 0.82; Vogel et al.). A cost-utility analysis on SARAH data (France) found TARE more expensive than sorafenib with almost equal QALYs and not cost-effective (Zarca et al.).'),
    # 3. sterk, punt 1: meta-analyse van RCT (minder bijwerkingen) en kwaliteit van leven in SARAH
    (('sterk', 0), 'nl',
     'en een ernstige bijwerking 20,8% tegen 35,2% (Chow et al., J Clin Oncol 2018).',
     'en een ernstige bijwerking 20,8% tegen 35,2% (Chow et al., J Clin Oncol 2018). Een meta-analyse van gerandomiseerde trials (1439 patiënten) vond minder bijwerkingen van graad 3 of hoger na TARE dan na standaardbehandeling (RR 0,64; 95%-BI 0,45 tot 0,92; Lemieux et al., PLoS One 2021), en in SARAH bleef de kwaliteit van leven langer behouden (mediane tijd tot verslechtering van de algemene gezondheid 3,9 tegen 2,6 maanden; Pereira et al., Eur J Cancer 2021).'),
    (('sterk', 0), 'en',
     'and a serious adverse event 20.8% versus 35.2% (Chow et al., J Clin Oncol 2018).',
     'and a serious adverse event 20.8% versus 35.2% (Chow et al., J Clin Oncol 2018). A meta-analysis of randomised trials (1439 patients) found fewer grade 3 or higher adverse events after TARE than after standard treatment (RR 0.64; 95% CI 0.45 to 0.92; Lemieux et al., PLoS One 2021), and in SARAH quality of life was preserved longer (median time to deterioration of global health status 3.9 versus 2.6 months; Pereira et al., Eur J Cancer 2021).'),
]

STERK_BRONNEN = [
    {'t': 'Lemieux et al., PLoS One 2021 (meta-analyse RCT)', 'u': 'https://doi.org/10.1371/journal.pone.0247958'},
    {'t': 'SARAH kwaliteit van leven (Pereira et al., Eur J Cancer 2021)', 'u': 'https://doi.org/10.1016/j.ejca.2021.05.032'},
]
STERK_BRONNEN_EN = [
    {'t': 'Lemieux et al., PLoS One 2021 (meta-analysis of RCTs)', 'u': 'https://doi.org/10.1371/journal.pone.0247958'},
    {'t': 'SARAH quality of life (Pereira et al., Eur J Cancer 2021)', 'u': 'https://doi.org/10.1016/j.ejca.2021.05.032'},
]

# ---------------------------------------------------------------- gezien.json
# (doi, pmid, besluit, reden)
BESLUITEN = [
    ('10.7759/cureus.44784', '37680256', 'afgewezen', 'case report: coilembolisatie van een arterioveneuze fistel voor TARE'),
    ('10.1002/hep4.2025', '35785525', 'gezien_archief',
     'netwerkmeta 15 sorafenib-gecontroleerde RCT (7158): alleen atezolizumab-bevacizumab gaf langere OS dan sorafenib (HR 0,42); TARE (ook met sorafenib) niet superieur; Vogel et al. (Liver Cancer 2021, opgenomen) geeft de indirecte schatting SIRT tegen atezolizumab-bevacizumab, SARAH, SIRveNIB en SORAMIC staan op de pagina'),
    ('10.4174/astr.2022.103.5.280', '36452314', 'gezien_archief',
     'netwerkmeta 11 overwegend observationele studies bij PVTT (1623): rangorde op P-score, TACE plus SIRT boven sorafenib; Fortuny et al. (Hepatology 2025, 73 studies) op de pagina laat macrovasculaire invasie beter zien'),
    ('10.1007/s12325-022-02099-0', '35279814', 'gezien_archief',
     'geankerde MAIC SARAH tegen IMbrave150, tijd tot verslechtering kwaliteit van leven 8,64 tegen 11,23 maanden (HR 1,06; p=0,725); zelfde onderzoeksgroep als Agirrezabal et al. (Eur J Cancer 2024) op de pagina; de directe kwaliteit van leven uit SARAH (Pereira et al., opgenomen) is sterker bewijs'),
    ('10.1002/cam4.5125', '35943116', 'gezien_archief',
     'meta-analyse en IPD TACE tegen TARE (17 studies, 2465; IPD 311): geen OS-verschil, langere TTP na TARE; Gogna et al. (Cancers 2026, 25 studies, 8146) op de pagina is groter en recenter met dezelfde conclusie'),
    ('10.1016/j.jhepr.2022.100498', '35860434', 'afgewezen', 'buiten kaart: narratieve review over SBRT bij HCC (opzet ten onrechte als rct gescreend)'),
    ('10.3389/fonc.2022.920073', '36106105', 'gezien_archief',
     'kosteneffectiviteitsmodel Italië op DOSISPHERE-01 (op de pagina): gepersonaliseerde tegen standaarddosimetrie ICUR 5056 euro per QALY; bevestigt de dosimetrieboodschap, voegt klinisch niets toe'),
    ('10.1186/s12876-022-02396-6', '35780112', 'gezien_archief',
     'systematische review van 20 economische evaluaties, heterogeen; de primaire kostenstudies op de pagina (Japan, VS) en Zarca et al. (opgenomen, op SARAH-gegevens) zijn concreter'),
    ('10.1097/meg.0000000000002255', '34284416', 'gezien_archief',
     'retrospectief, één centrum (222; opzet ten onrechte als prosp gescreend): OS 15,6 tegen 14,8 maanden bij jonger en ouder dan 70 (p=0,86), toxiciteit gelijk; nuttig maar verandert het bewijsbeeld niet. Mogelijk zelfde centrum als 10.1007/s00270-020-02467-9; niet nagezocht omdat geen van beide wordt opgenomen'),
    ('10.1007/s00259-022-06002-5', '36282299', 'afgewezen', 'geen patiëntuitkomsten: Delphi-studie die een textbook outcome voor SIRT definieert'),
    ('10.1200/jco.2022.40.4_suppl.422', None, 'afgewezen',
     'zwak bewijs: congresabstract, enkelarmig, 29 patiënten pembrolizumab plus Y90; de enkelarmige meta-analyse van Mariussi et al. op de pagina vat de combinatie met checkpointremmers samen'),
    ('10.1016/j.jhepr.2022.100633', '36593888', 'gezien_archief',
     'prospectief observationeel register CIRT (422, Europa): mediane OS 16,5 maanden, partition model dosimetrie ging samen met langere OS (HR 0,65); PROACTIF (989) en DOSISPHERE-01 op de pagina laten resultaat en dosisafhankelijkheid beter zien'),
    ('10.1158/1078-0432.ccr-22-0569', '35763041', 'afgewezen', 'zwak bewijs: exploratieve biomarkerstudie (extracellulaire vesikels, 25 plus 20 patiënten uit SORAMIC)'),
    ('10.1016/j.ijsu.2021.106094', '35662438', 'gezien_archief',
     'Aziatische Delphi-consensus (10 experts, 31 uitspraken) over SIRT met resinemicrosferen; regionale consensus zonder eigen data, BCLC, EASL en AASLD staan bij de richtlijnen'),
    ('10.1007/s00259-022-05920-8', '35916920', 'gezien_archief',
     'post-hocanalyse SORAMIC (177): hogere respons (61,6% tegen 29,8%) en PFS (8,9 tegen 5,4 maanden) met de combinatie, maar geen langere overleving; SORAMIC staat op de pagina'),
    ('10.1007/s00270-022-03072-8', '35149884', 'gezien_archief',
     'narratieve review (Guiu, Salem) over de verschuiving van TARE naar BCLC 0 tot A; de pagina heeft al twee recentere overzichtsartikelen'),
    ('10.3390/cancers14215323', '36358742', 'afgewezen', 'zwak bewijs: prognostische test (LiMAx) bij 69 patiënten, waarvan 12 met TARE'),
    ('10.3390/cancers14194584', '36230506', 'afgewezen', 'zwak bewijs: prognostische test (LiMAx) voor leverdecompensatie bij 50 patiënten, geen behandeluitkomst'),
    ('10.1136/jitc-2022-005457', '36450386', 'gezien_archief',
     'enkelarmige fase 2 NASIR-HCC (42): SIRT plus nivolumab, ORR 41,5%, mediane OS 20,9 maanden; de combinatie staat via de meta-analyse van Mariussi et al. en de NCDB-studie van Yeo et al. op de pagina'),
    ('10.2967/jnumed.122.263823', '35589409', 'opgenomen',
     'prospectieve fase 2 HEPAR Primary (31): eerste prospectieve gegevens over holmium-166 bij HCC, onaanvaardbare toxiciteit 3 van 31, mediane OS 14,9 maanden; latest, naast de vergelijkende holmiumstudie (Cancers 2026) op de pagina'),
    ('10.1016/s2468-1253(22)00091-7', '35617978', 'opgenomen',
     'prospectieve RASER-studie (29, tumor tot 3 cm, ongunstig voor ablatie): initiële complete respons 83%, blijvend 90%; enige prospectieve studie naar radiation segmentectomy met curatieve opzet, aanvulling op LEGACY; latest en zin in results. 10.1016/j.jhep.2025.01.005 (lijkt_op) is een niveau-C-commentaar, geen ander cohort'),
    ('10.1186/s12876-022-02528-y', '36396989', 'gezien_archief',
     'subanalyse prospectief RESiN-register (75 BCLC C): Child-Pugh B/C voorspelt kortere OS; klein, en het register is al eerder als gezien_archief beoordeeld'),
    ('10.1016/j.jvir.2022.09.005', '36100064', 'gezien_archief',
     'TARE tegen DEB-TACE plus ablatie bij solitair HCC van 3 cm of groter, één centrum, PSM 19 tegen 19: geen verschil in respons, overleving of complicaties; te klein voor een conclusie, LEGACY en TRACE op de pagina dragen het bewijsbeeld. Mogelijk zelfde cohort als 10.1016/j.jvir.2026.108926 niet nagezocht omdat geen van beide wordt opgenomen'),
    ('10.1016/j.jvir.2022.03.244', None, 'afgewezen', 'dubbel: congresabstract (SIR 2022, Abstract No. 163) van Yu et al. (JVIR 2022, 10.1016/j.jvir.2022.09.005)'),
    ('10.1016/j.jvir.2022.03.274', None, 'afgewezen', 'geen getallen: congresabstract (SIR 2022, Abstract No. 193) zonder abstracttekst in de bestanden; een volledige publicatie komt als eigen item'),
    ('10.1159/000515302', '34239810', 'opgenomen',
     'netwerkmeta 9 RCT (3897): OS gunstiger voor atezolizumab-bevacizumab dan voor SIRT (OR 0,51; 95%-CrI 0,32 tot 0,82); ongunstige indirecte vergelijking die naast de MAIC van Agirrezabal et al. hoort; latest, vgl_res en zin in vgl_sam'),
    ('10.1016/j.dld.2021.06.003', '34193367', 'gezien_archief',
     'meta-analyse 9 studies (632) TARE plus sorafenib: geen verschil in OS tegen TARE alleen (HR 1,07); in lijn met SORAMIC op de pagina, overwegend observationeel'),
    ('10.1016/j.ejca.2021.05.032', '34243077', 'opgenomen',
     'nevenstudie SARAH (285): kwaliteit van leven langer behouden na TARE (tijd tot verslechtering 3,9 tegen 2,6 maanden); patiëntgerichte uitkomst uit een RCT; latest, vgl_res en zin in sterk'),
    ('10.1371/journal.pone.0247958', '33662011', 'opgenomen',
     'meta-analyse 8 RCT (1439): geen OS-verschil (HR 0,99), minder bijwerkingen graad 3 of hoger (RR 0,64); enige meta-analyse van alleen RCT op de pagina; latest en zin in sterk'),
    ('10.1080/0284186x.2021.2009563', '34846988', 'gezien_archief',
     'netwerkmeta 24 RCT en PSM-studies (5549): 1-jaars OS beter na Y90 dan TACE (RR 0,85), geen verschil na 2 en 3 jaar; Gogna et al. (Cancers 2026) op de pagina dekt TARE tegen TACE beter'),
    ('10.1016/j.jhep.2021.07.037', '34454995', 'gezien_archief',
     'post-hocanalyse SORAMIC per protocol (109 tegen 173): ALBI steeg meer na SIRT plus sorafenib, vooral in subgroepen zonder overlevingswinst; verklarend, subgroepen; SORAMIC en de subgroepkanttekening staan op de pagina, risico op leverschade staat bij de beperkingen'),
    ('10.1016/j.clinthera.2021.04.018', '34059326', 'opgenomen',
     'kosten-utiliteitsanalyse op SARAH-patiëntgegevens: TARE niet kosteneffectief tegenover sorafenib (ICER 3.153.086 euro per QALY); ongunstige kostenuitkomst naast de gunstigere modellen op de pagina; latest, vgl_res en zin in vgl_sam'),
    ('10.1007/s00432-021-03803-3', '34541612', 'afgewezen', 'zwak bewijs: prognostische beeldvormingsbiomarker (gadoxetaatopname) in SORAMIC, geen TARE-specifieke uitkomst'),
    ('10.1016/j.jval.2021.10.009', '35500948', 'gezien_archief',
     'kosteneffectiviteitsmodel VK (SIRT tegen sorafenib): goedkoper maar minder effectief, kosteneffectief alleen met kortingen; Zarca et al. (opgenomen) geeft de analyse op SARAH-patiëntgegevens'),
    ('10.1016/j.hpb.2021.06.420', '34294525', 'afgewezen', 'geen TARE-specifieke uitkomst: HCC bij sikkelcelziekte in SEER-Medicare, TACE en TARE samengenomen'),
    ('10.2147/ceor.s319857', '34588788', 'afgewezen', 'geen klinische uitkomst: methodologische review van kosten-utiliteitsanalyses (QALY-verschillen)'),
    ('10.2967/jnumed.121.261954', '33837067', 'gezien_archief',
     'NCDB 2010 tot 2017 (11259 T3bN0M0, 1454 TARE tegen 3915 systemisch): aHR 0,74 voor TARE; registeronderzoek met confounding by indication uit het sorafenibtijdperk, tegengesproken door de RCT SARAH en SIRveNIB op de pagina; Fortuny et al. (Hepatology 2025) en Park et al. dekken macrovasculaire invasie'),
    ('10.1016/j.cgh.2021.07.048', '34358718', 'gezien_archief',
     'mogelijk zelfde cohort: OPTN-register 2003 tot 2018 (31609); Kim et al. (J Hepatol 2026, UNOS 2019 tot 2024) op de pagina is recenter en specifiek voor TARE tegen TACE'),
    ('10.5152/dir.2021.201089', '34792027', 'afgewezen', 'geen eigen getallen: Turkse Delphi-consensus over DEB-TACE en TARE'),
    ('10.1080/14737140.2021.1842204', '33131346', 'gezien_archief',
     'netwerkmeta 3 RCT bij TACE-ongeschikt HCC: geen OS-verschil Y90-resine tegen sorafenib (HR 0,92) of lenvatinib (HR 0,88); Lemieux et al. en Vogel et al. (opgenomen) en de trials zelf op de pagina laten dit beter zien'),
]

# bestaande publicaties op hcc-tare met nog automatische populatie, nagekeken in de abstracts
POP_BESTAAND = {
    # HSA-resine segmentectomie (CVIR 2026): 95% solitair, geen insluitcriterium voor grootte of aantal; auto-waarde nmax 1 vervalt
    'doi.org/10.1007/s00270-026-04553-w': {'geen': True},
    # overzichtsartikelen zonder insluitcriterium
    'mdpi.com/2072-6694/16/3/669': {'geen': True},
    'mdpi.com/2072-6694/17/9/1494': {'geen': True},
}


def titels_ophalen():
    want = {b[0].lower() for b in BESLUITEN}
    t = {}
    for j in range(2021, 2024):
        for it in json.load(open(f'data/archief/screening/{j}.json'))['items']:
            dd = (it.get('doi') or '').lower()
            if dd in want:
                t.setdefault(dd, (it.get('titel') or '').rstrip('.'))
    for c in json.load(open('data/archief/overzicht.json'))['kaarten'][KAART]['kandidaten']:
        dd = (c.get('doi') or '').lower()
        if dd in want:
            t.setdefault(dd, (c.get('titel') or '').rstrip('.'))
    return t


def veld(c, taal, pad):
    soort, k = pad
    if soort == 'results':
        return c[taal]['results'], k
    if soort == 'vgl_sam':
        return c[taal]['vgl_sam'], k
    if soort == 'sterk':
        return c[taal]['sterk']['punten'], k
    raise ValueError(pad)


def main():
    titels = titels_ophalen()
    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        if norm(url) not in bestaand:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            for taal in ('nl', 'en'):
                c[taal]['latest'].append([p['titel'], venue, url, p[taal], p['sk'], p['auteur'], p['score']])
            wijz.append('pub ' + p['doi'])
        if p['vgl_nl']:
            c['nl']['vgl_res'].setdefault(norm(url), p['vgl_nl'])
            c['en']['vgl_res'].setdefault(norm(url), p['vgl_en'])
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

    for pad, taal, oud, nieuw in VERVANG:
        obj, k = veld(c, taal, pad)
        cur = obj[k]
        if nieuw in cur:
            continue
        if cur.count(oud) != 1:
            sys.exit(f'ANKER NIET GEVONDEN: {pad}/{taal}: {oud[:60]}')
        obj[k] = cur.replace(oud, nieuw, 1)
        wijz.append(f'{pad[0]}/{pad[1]}/{taal}')

    for taal, lijst in (('nl', STERK_BRONNEN), ('en', STERK_BRONNEN_EN)):
        br = c[taal]['sterk'].setdefault('bronnen', [])
        have = {norm(b['u']) for b in br}
        for b in lijst:
            if norm(b['u']) not in have:
                br.append(b)

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {((x.get('doi') or '').lower(), x.get('kaart')) for x in g}
    for doi, pmid, besluit, reden in BESLUITEN:
        if (doi.lower(), KAART) in al:
            continue
        e = {'doi': doi, 'titel': titels.get(doi.lower(), ''), 'datum': DATUM, 'kaart': KAART,
             'besluit': besluit, 'reden': reden, 'bron': 'archief'}
        if pmid:
            e['pmid'] = pmid
        g.append(e)
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    for u, v in POP_BESTAAND.items():
        pc['pubs'].setdefault(u, {**v, 'door': DOOR})
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': p['vs'], 'reden': p['vsreden'], 'door': DOOR})
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN))


if __name__ == '__main__':
    main()
