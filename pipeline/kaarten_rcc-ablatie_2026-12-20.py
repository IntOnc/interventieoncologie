#!/usr/bin/env python3
"""Kaartenronde 2026-12-20, pagina rcc-ablatie (werker 6). Herdraaibaar.

Getallen komen uitsluitend uit de letterlijke abstracts in data/bronnen/nieuw.json en
data/archief/screening/JJJJ.json. Doet niets dubbel bij opnieuw draaien.
"""
import json, re, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DATUM = '2026-12-20'
KID = 'rcc-ablatie'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = u.lower()
    u = re.sub(r'^https?://', '', u)
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


d = json.load(open('content.json', encoding='utf-8'))
c = d['cards'][KID]
nl, en = c['nl'], c['en']
fout = []


def vervang(obj, sleutel, oud, nieuw, label):
    """Vervang tekst in obj[sleutel]; idempotent (al vervangen = ok)."""
    t = obj[sleutel]
    if nieuw and nieuw in t and (not oud or oud not in t):
        return
    if oud not in t:
        fout.append(f'{label}: oude tekst niet gevonden')
        return
    obj[sleutel] = t.replace(oud, nieuw, 1)


def zet_in_rij(lijst, url, oud, nieuw, label):
    for r in lijst:
        if norm(r[2]) == norm(url):
            if oud not in r[3] and (not nieuw or nieuw in r[3]):
                return  # al toegepast bij een eerdere run
            if oud not in r[3]:
                fout.append(f'{label}: oude tekst niet gevonden')
                return
            r[3] = r[3].replace(oud, nieuw, 1)
            return
    fout.append(f'{label}: rij niet gevonden')


def voeg_toe(oud, nieuw):
    """Zin achter een bestaande tekst plakken (idempotent)."""
    return oud if nieuw.strip() in oud else oud.rstrip() + ' ' + nieuw.strip()


# ---------------------------------------------------------------------------
# 1. Samenvattingen: getallen die niet in het abstract staan eruit (taken
#    170cf066bb, 45d03b7e71, 546d337be7). Volledige tekst niet bereikbaar.
# ---------------------------------------------------------------------------
MORKOS = 'https://pubs.rsna.org/doi/abs/10.1148/radiol.2020192325'
zet_in_rij(nl['core'], MORKOS, ' (partiele nefrectomie n is 13090, radicale nefrectomie n is 6645)', '', 'Morkos nl n')
zet_in_rij(en['core'], MORKOS, ' (partial nephrectomy n is 13090, radical nephrectomy n is 6645)', '', 'Morkos en n')
zet_in_rij(nl['core'], MORKOS, 'lokaal recidief 3,7%; ', '', 'Morkos nl lr')
zet_in_rij(en['core'], MORKOS, 'local recurrence 3.7%; ', '', 'Morkos en lr')

FAST = 'https://doi.org/10.1016/S1470-2045(26)00091-4'
zet_in_rij(nl['latest'], FAST,
           'kankerspecifieke overleving 100%, totale overleving 64% op 84 maanden en metastasevrije overleving 78%;',
           'zonder lokale recidieven of sterfte aan niercelcarcinoom;', 'FASTRACK nl')
zet_in_rij(en['latest'], FAST,
           'cancer-specific survival 100%, overall survival 64% at 84 months and distant progression-free survival 78%;',
           'with no local recurrences or deaths from renal cell carcinoma;', 'FASTRACK en')

IRE = 'https://link.springer.com/article/10.1007/s44343-026-00049-z'
zet_in_rij(nl['latest'], IRE,
           ', de metastasevrije overleving 91,0 procent, de ziektespecifieke overleving 98,0 procent en de totale overleving 88,0 procent.',
           '.', 'IRE nl overleving')
zet_in_rij(en['latest'], IRE,
           ', metastasis-free survival 91.0 percent, cancer-specific survival 98.0 percent and overall survival 88.0 percent.',
           '.', 'IRE en overleving')
zet_in_rij(nl['latest'], IRE, ' binnen een totaal van 15,5 procent', '', 'IRE nl compl')
zet_in_rij(en['latest'], IRE, ' within an overall 15.5 percent', '', 'IRE en compl')

# ---------------------------------------------------------------------------
# 2. Nieuwe publicaties (latest), NL en EN in dezelfde volgorde
# ---------------------------------------------------------------------------
NIEUW = [
 # Deens landelijk register, Radiology 2026 (nieuw.json, PMID 41773967)
 dict(url='https://doi.org/10.1148/radiol.251485',
      titel='Ablation and Surgery Show Comparable Long-term Outcomes for T1a Renal Cell Carcinoma: A Danish Nationwide Registry Study',
      blad_nl='Radiology · mrt 2026', blad_en='Radiology · Mar 2026', sk=202603, auteur='Ahrenfeldt et al.',
      bk={"d": "retro", "n": 1862, "mc": 1, "cmp": 1, "t": "A"},
      nl='<b>Opzet:</b> retrospectieve landelijke registerstudie in Denemarken (2013 tot 2021) van 1862 volwassenen met T1a-niercelcarcinoom (mediane leeftijd 64 jaar), behandeld met ablatie (540), chirurgische resectie (1002) of nefrectomie (320); primaire uitkomst progressie (afstandsmetastase of lokaal recidief), geanalyseerd met competing-risks-regressie. <b>Resultaten:</b> na correctie voor confounders geen aantoonbaar verschil in progressie tussen ablatie en resectie (HR 1,46; 95% BI 0,60 tot 3,56; p=0,40). Lokaal recidief het vaakst na ablatie: 2,41% (13 van 540) tegen 1,20% na resectie en 0% na nefrectomie (p=0,007), en behandelbaar met een aanvullende ingreep. Afstandsmetastasen 1,67%, 1,90% en 4,38% (p=0,02). Mediane opnameduur 0 dagen na ablatie tegen 2 dagen na resectie en na nefrectomie (p<0,001), en de minste ziekenhuiscontacten binnen 30 dagen (p=0,001). <b>Kanttekening:</b> niet gerandomiseerd; complicaties zijn afgeleid uit ziekenhuiscontacten en niet gegradeerd, en de duur van de follow-up en de ablatietechniek staan niet in het abstract.',
      en='<b>Design:</b> retrospective nationwide registry study in Denmark (2013 to 2021) of 1862 adults with T1a renal cell carcinoma (median age 64 years) treated with ablation (540), surgical resection (1002) or nephrectomy (320); primary outcome progression (distant metastasis or local recurrence), analysed with competing risk regression. <b>Results:</b> after adjustment for confounders no evidence of a difference in progression between ablation and resection (HR 1.46; 95% CI 0.60 to 3.56; p=0.40). Local recurrence was most frequent after ablation: 2.41% (13 of 540) versus 1.20% after resection and 0% after nephrectomy (p=0.007), and was treatable with additional procedures. Distant metastasis 1.67%, 1.90% and 4.38% (p=0.02). Median hospital stay 0 days after ablation versus 2 days after resection and after nephrectomy (p<0.001), with the fewest 30-day hospital contacts (p=0.001). <b>Caveat:</b> not randomised; complications are inferred from hospital contacts and not graded, and follow-up duration and ablation technique are not given in the abstract.',
      vgl=['ablatie', 'chirurgie'], groep='t1a',
      vres_nl='Progressie gelijk na correctie (HR 1,46; p=0,40); lokaal recidief 2,41% tegen 1,20% na resectie (p=0,007); <span class="irplus">mediane opname 0 tegen 2 dagen</span>.',
      vres_en='Progression equal after adjustment (HR 1.46; p=0.40); local recurrence 2.41% versus 1.20% after resection (p=0.007); <span class="irplus">median stay 0 versus 2 days</span>.',
      pop={"gmax": 4.0, "bewijs": ["This retrospective nationwide-registry cohort study included Danish adults diagnosed with T1a RCC between January 2013 and December 2021."]},
      vreden='ablatie tegenover chirurgische resectie en nefrectomie, gecorrigeerd landelijk register'),
 # Microwave tegen partiele en radicale nefrectomie, Cancers 2026 (nieuw.json, PMID 41595253)
 dict(url='https://doi.org/10.3390/cancers18020334',
      titel='Percutaneous Microwave Ablation Preserves Renal Function with Similar Long Term Oncologic Outcomes Compared to Surgery for Clinical T1 Renal Cell Carcinoma',
      blad_nl='Cancers · jan 2026', blad_en='Cancers · Jan 2026', sk=202601, auteur='Roadman et al.',
      bk={"d": "retro", "n": 2201, "cmp": 1, "t": "C"},
      nl='<b>Opzet:</b> retrospectieve vergelijking (2001 tot 2025) van 2201 patiënten met een klinische T1-niertumor tot 7 cm, behandeld met percutane microwave-ablatie (708), partiële nefrectomie (729) of radicale nefrectomie (764), met uni- en multivariabele correctie. <b>Resultaten:</b> complicaties binnen 90 dagen 8,9% na microwave-ablatie tegen 20,3% na partiële en 19,9% na radicale nefrectomie (beide p<0,001); mediane opnameduur 1 tegen 3 dagen. eGFR-daling na 6 maanden -5,2% tegen -4,7% na partiële nefrectomie (p=0,84) en -32,9% na radicale nefrectomie. 5-jaars lokaal recidiefvrije overleving 96,4% na microwave-ablatie tegen 99,7% na partiële nefrectomie (p<0,001); metastasevrije overleving (99,5% tegen 99,7%; p=0,24) en kankerspecifieke overleving (99,3% tegen 99,7%; p=0,71) verschilden niet. <b>Kanttekening:</b> de microwave-patiënten waren ouder en hadden meer comorbiditeit; de auteurs beperken hun conclusie tot een ervaren centrum, en de gecorrigeerde effectmaten staan niet in het abstract.',
      en='<b>Design:</b> retrospective comparison (2001 to 2025) of 2201 patients with a clinical T1 renal mass up to 7 cm treated with percutaneous microwave ablation (708), partial nephrectomy (729) or radical nephrectomy (764), with univariable and multivariable adjustment. <b>Results:</b> 90-day complications 8.9% after microwave ablation versus 20.3% after partial and 19.9% after radical nephrectomy (both p<0.001); median hospital stay 1 versus 3 days. 6-month eGFR decline -5.2% versus -4.7% after partial nephrectomy (p=0.84) and -32.9% after radical nephrectomy. 5-year local recurrence-free survival 96.4% after microwave ablation versus 99.7% after partial nephrectomy (p<0.001); metastasis-free survival (99.5% versus 99.7%; p=0.24) and cancer-specific survival (99.3% versus 99.7%; p=0.71) did not differ. <b>Caveat:</b> microwave patients were older and more comorbid; the authors limit their conclusion to an experienced centre, and the adjusted effect sizes are not given in the abstract.',
      vgl=['ablatie', 'chirurgie'], groep='t1a',
      vres_nl='Microwave: <span class="irplus">complicaties 8,9% tegen 20,3%</span>, opname 1 tegen 3 dagen, gelijke eGFR-daling; 5-jaars lokaal recidiefvrije overleving 96,4% tegen 99,7% (p<0,001).',
      vres_en='Microwave: <span class="irplus">complications 8.9% versus 20.3%</span>, stay 1 versus 3 days, equal eGFR decline; 5-year local recurrence-free survival 96.4% versus 99.7% (p<0.001).',
      pop={"gmax": 7.0, "bewijs": ["A total of 2201 patients with renal masses ≤ 7 cm and no evidence of locally advanced or metastatic disease were treated with MW ablation (708), PN (729), or RN (764)."]},
      vreden='microwave-ablatie tegenover partiële en radicale nefrectomie, multivariabel gecorrigeerd'),
 # AblatT1b (UroCCR 80), Eur Radiol 2023 (archief niveau B, PMID 37004570)
 dict(url='https://doi.org/10.1007/s00330-023-09564-6',
      titel='A multicenter comparative matched-pair analysis of percutaneous tumor ablation and robotic-assisted partial nephrectomy of T1b renal cell carcinoma (AblatT1b study-UroCCR 80)',
      blad_nl='European Radiology · 2023', blad_en='European Radiology · 2023', sk=202301, auteur='Cazalas et al.',
      bk={"d": "retro", "n": 150, "mc": 1, "cmp": 1, "t": "B"},
      nl='<b>Opzet:</b> retrospectieve multicenterstudie uit de Franse nationale database (UroCCR, 11 centra, 2010 tot 2020): 81 patiënten met percutane thermale ablatie en 308 met robotgeassisteerde partiële nefrectomie voor T1b-niercelcarcinoom (4,1 tot 7 cm), gematcht op tumorgrootte, histologie en RENAL-score tot 75 tegen 75. <b>Resultaten:</b> lokaal recidief 14,6% na ablatie tegen 4% na partiële nefrectomie (p=0,02); 14,7% (9 van 61) na cryoablatie, 11,1% (1 van 9) na RFA en 20% (1 van 5) na microwave. Majeure complicaties (Clavien-Dindo 3 of hoger) 0% na ablatie tegen 5,3% na partiële nefrectomie (p<0,001). Metastasen, eGFR-daling en opnameduur verschilden niet significant. <b>Kanttekening:</b> niet gematcht op leeftijd (gemiddeld 76,6 tegen 61,1 jaar) of comorbiditeit; de duur van de follow-up staat niet in het abstract.',
      en='<b>Design:</b> retrospective multicentre study from the French national database (UroCCR, 11 centres, 2010 to 2020): 81 patients with percutaneous thermal ablation and 308 with robot-assisted partial nephrectomy for T1b renal cell carcinoma (4.1 to 7 cm), matched for tumour size, histology and RENAL score to 75 versus 75. <b>Results:</b> local recurrence 14.6% after ablation versus 4% after partial nephrectomy (p=0.02); 14.7% (9 of 61) after cryoablation, 11.1% (1 of 9) after RFA and 20% (1 of 5) after microwave. Major complications (Clavien-Dindo 3 or higher) 0% after ablation versus 5.3% after partial nephrectomy (p<0.001). Metastases, eGFR decline and length of stay did not differ significantly. <b>Caveat:</b> not matched for age (mean 76.6 versus 61.1 years) or comorbidity; follow-up duration is not given in the abstract.',
      vgl=['ablatie', 'chirurgie'], groep='t1b',
      vres_nl='cT1b, gematcht 75 tegen 75: lokaal recidief 14,6% tegen 4% (p=0,02); <span class="irplus">majeure complicaties 0% tegen 5,3%</span>; metastasen, eGFR en opname gelijk.',
      vres_en='cT1b, matched 75 versus 75: local recurrence 14.6% versus 4% (p=0.02); <span class="irplus">major complications 0% versus 5.3%</span>; metastases, eGFR and stay equal.',
      pop={"gmin": 4.1, "gmax": 7.0, "bewijs": ["This study compared the perioperative and recurrence outcomes of percutaneous thermal ablation (TA) and robotic-assisted partial nephrectomy (RAPN) for the treatment of T1b renal cell carcinomas (4.1-7 cm)."]},
      vreden='percutane thermale ablatie tegenover robotgeassisteerde partiële nefrectomie bij T1b, gematcht'),
 # EuRECA-register, CVIR 2025 (archief niveau B, PMID 39821654)
 dict(url='https://doi.org/10.1007/s00270-024-03951-2',
      titel='Risk Factors for Residual Unablated Tumour Following CT-Guided Percutaneous Renal Cryoablation: Lessons from the EuRECA Registry',
      blad_nl='CardioVascular and Interventional Radiology · 2025', blad_en='CardioVascular and Interventional Radiology · 2025', sk=202501, auteur='King et al.',
      bk={"d": "retro", "n": 1424, "mc": 1, "cmp": 0, "t": "B"},
      nl='<b>Opzet:</b> analyse van het Europese EuRECA-register (11 centra, december 2014 tot november 2020) van 1424 niertumoren behandeld met CT-geleide percutane cryoablatie, naar tumorfactoren voor achtergebleven tumor binnen 90 dagen (per tumor). <b>Resultaten:</b> primaire technische effectiviteit 97,3% (38 keer restweefsel). Contact met een centrale arterie of vene was de sterkste risicofactor (OR 5,29; 95% BI 2,59 tot 10,81), met een effectiviteit van 89,8%; T1b tegen T1a gaf OR 2,31 (94,1% tegen 97,9%). Nabijheid van het verzamelsysteem (<4 mm) en een RENAL-score van 10 of hoger waren alleen univariaat significant. <b>Betekenis:</b> grote multicenterdata voor de selectie van tumoren voor cryoablatie; geen langetermijnuitkomsten en het aantal patiënten staat niet in het abstract.',
      en='<b>Design:</b> analysis of the European EuRECA registry (11 centres, December 2014 to November 2020) of 1424 renal tumours treated with CT-guided percutaneous cryoablation, assessing tumour factors for residual unablated tumour within 90 days (per tumour). <b>Results:</b> primary technical efficacy 97.3% (38 episodes of residual tumour). Contact with a central artery or vein was the strongest risk factor (OR 5.29; 95% CI 2.59 to 10.81), with an efficacy of 89.8%; T1b versus T1a gave OR 2.31 (94.1% versus 97.9%). Proximity to the collecting system (<4 mm) and a RENAL score of 10 or more were significant only on univariable analysis. <b>Significance:</b> large multicentre data for selecting tumours for cryoablation; no long-term outcomes, and the number of patients is not given in the abstract.',
      vgl=[], groep=None, vres_nl=None, vres_en=None,
      pop={"geen": True, "bewijs": ["Patients were taken from the EuRECA registry between December 2014 and November 2020. To focus on tumour factors rather than individual technique, this study was limited to cases using CT"]},
      vreden='eenarmig cryoablatieregister, geen vergelijking tussen behandelingen'),
 # Cryoablatie tegen RFA, Int Braz J Urol 2025 (archief niveau B, PMID 39913094)
 dict(url='https://doi.org/10.1590/s1677-5538.ibju.2024.0565',
      titel='Percutaneous Cryotherapy and Radiofrequency Ablation of Renal Masses: Multicenter Comparative Analysis with Minimum 3-Year Follow-up',
      blad_nl='International Brazilian Journal of Urology · 2025', blad_en='International Brazilian Journal of Urology · 2025', sk=202501, auteur='Carbonara et al.',
      bk={"d": "retro", "n": 643, "mc": 1, "cmp": 1, "t": "C"},
      nl='<b>Opzet:</b> retrospectieve internationale multicenterstudie (2004 tot 2020) van 643 patiënten met een solitaire cT1-niertumor, behandeld met percutane cryoablatie (492) of RFA (151); mediane follow-up 43 en 37 maanden. <b>Resultaten:</b> technisch succes 96,5% tegen 93,4% (p=0,09); complicaties 10,4% tegen 6% (p=0,1) en majeure complicaties 0,8% tegen 1,3% (p=0,06). Lokaal recidiefvrije overleving 85,7% tegen 84,9% (p=0,2), metastasevrije overleving 96,9% tegen 95,8% (p=0,4) en totale overleving 89% tegen 87,4% (p=0,8). <b>Kanttekening:</b> niet gecorrigeerd voor verschillen tussen de groepen, en het tijdstip waarop de overleving is gemeten staat niet in het abstract.',
      en='<b>Design:</b> retrospective international multicentre study (2004 to 2020) of 643 patients with a single cT1 renal mass treated with percutaneous cryoablation (492) or RFA (151); median follow-up 43 and 37 months. <b>Results:</b> technical success 96.5% versus 93.4% (p=0.09); complications 10.4% versus 6% (p=0.1) and major complications 0.8% versus 1.3% (p=0.06). Local recurrence-free survival 85.7% versus 84.9% (p=0.2), metastasis-free survival 96.9% versus 95.8% (p=0.4) and overall survival 89% versus 87.4% (p=0.8). <b>Caveat:</b> not adjusted for differences between the groups, and the time point of the survival estimates is not given in the abstract.',
      vgl=['cryo', 'rfa'], groep='t1a',
      vres_nl='Cryoablatie tegen RFA (492 tegen 151): technisch succes 96,5% tegen 93,4%; lokaal recidiefvrije overleving 85,7% tegen 84,9% (p=0,2); ongecorrigeerd.',
      vres_en='Cryoablation versus RFA (492 versus 151): technical success 96.5% versus 93.4%; local recurrence-free survival 85.7% versus 84.9% (p=0.2); unadjusted.',
      pop={"gmax": 7.0, "nmax": 1, "bewijs": ["Data of patients with single cT1 solid renal mass undergoing CRYO or RFA between 2004 and 2020 were retrospectively retrieved"]},
      vreden='percutane cryoablatie tegenover RFA, ongecorrigeerd'),
 # Microwave tegen RAPN, World J Urol 2025 (archief niveau B, PMID 41247513)
 dict(url='https://doi.org/10.1007/s00345-025-06037-x',
      titel='Computed tomography guided microwave ablation for the treatment of clinical T1a renal cell carcinoma: a comparison to robot-assisted laparoscopic partial nephrectomy',
      blad_nl='World Journal of Urology · 2025', blad_en='World Journal of Urology · 2025', sk=202501, auteur='Petersson et al.',
      bk={"d": "retro", "n": 443, "cmp": 1, "t": "C"},
      nl='<b>Opzet:</b> retrospectieve vergelijking van CT-geleide microwave-ablatie (71 patiënten) met robotgeassisteerde partiële nefrectomie (372) bij klinisch T1a-niercelcarcinoom; mediane follow-up 2,4 en 3,7 jaar. <b>Resultaten:</b> majeure complicaties (Clavien-Dindo 3 of hoger) 6% tegen 5%, zonder significant verschil. 5-jaars cumulatieve incidentie van recidief 10% tegen 4% en van afstandsrecidief 0% tegen 2%; in univariabele analyse meer recidief (HR 4,24; 95% BI 1,26 tot 14,4) en lokaal recidief (HR 6,95; 95% BI 1,83 tot 26,4) na microwave-ablatie. <b>Kanttekening:</b> de microwave-patiënten waren ouder en zieker en hadden een slechtere nierfunctie; de recidiefanalyse is niet gecorrigeerd en de microwave-groep is klein.',
      en='<b>Design:</b> retrospective comparison of CT-guided microwave ablation (71 patients) with robot-assisted laparoscopic partial nephrectomy (372) in clinical T1a renal cell carcinoma; median follow-up 2.4 and 3.7 years. <b>Results:</b> major complications (Clavien-Dindo 3 or higher) 6% versus 5%, without a significant difference. 5-year cumulative incidence of any recurrence 10% versus 4% and of distant recurrence 0% versus 2%; on univariable analysis more recurrence (HR 4.24; 95% CI 1.26 to 14.4) and local recurrence (HR 6.95; 95% CI 1.83 to 26.4) after microwave ablation. <b>Caveat:</b> microwave patients were older, more comorbid and had worse kidney function; the recurrence analysis is unadjusted and the microwave group is small.',
      vgl=['ablatie', 'chirurgie'], groep='t1a',
      vres_nl='Microwave tegen robotchirurgie (71 tegen 372): majeure complicaties 6% tegen 5%; 5-jaars recidief 10% tegen 4%, lokaal recidief HR 6,95 (ongecorrigeerd).',
      vres_en='Microwave versus robotic surgery (71 versus 372): major complications 6% versus 5%; 5-year recurrence 10% versus 4%, local recurrence HR 6.95 (unadjusted).',
      pop={"gmax": 4.0, "bewijs": ["Retrospective study including patients treated for clinical T1a RCC with either MW or RAPN."]},
      vreden='microwave-ablatie tegenover robotgeassisteerde partiële nefrectomie, ongecorrigeerd'),
 # Zweeds register, Curr Oncol 2024 (archief niveau B, PMID 38392063)
 dict(url='https://doi.org/10.3390/curroncol31020069',
      titel='Ablative or Surgical Treatment for Small Renal Masses (T1a): A Single-Center Comparison of Perioperative Morbidity and Complications',
      blad_nl='Current Oncology · 2024', blad_en='Current Oncology · 2024', sk=202401, auteur='Radros et al.',
      bk={"d": "retro", "n": 444, "mc": 0, "cmp": 1, "t": "C"},
      nl='<b>Opzet:</b> observationele studie in één Zweeds centrum met gegevens uit het nationale nierkankerregister (2015 tot 2021): 444 behandelingen van T1a-niertumoren, chirurgie (partiële of totale nefrectomie, 256) tegen RFA of microwave-ablatie (188). <b>Resultaten:</b> ernstige chirurgische complicaties 6,3% (16 van 256) na chirurgie tegen 2,1% (4 van 188) na ablatie (OR 0,39; p=0,013); na correctie voor leeftijd, BMI, ASA-klasse, roken en RENAL-score OR 0,34 (0,17 tot 0,68; p=0,002). <b>Kanttekening:</b> één centrum met verschillen in patiënt- en tumorkenmerken tussen de groepen; geen oncologische uitkomsten.',
      en='<b>Design:</b> observational single-centre study using data from the Swedish national kidney cancer register (2015 to 2021): 444 treatments of T1a renal tumours, surgery (partial or total nephrectomy, 256) versus RFA or microwave ablation (188). <b>Results:</b> severe surgical complications 6.3% (16 of 256) after surgery versus 2.1% (4 of 188) after ablation (OR 0.39; p=0.013); after adjustment for age, BMI, ASA class, smoking and RENAL score OR 0.34 (0.17 to 0.68; p=0.002). <b>Caveat:</b> single centre with differences in patient and tumour characteristics between the groups; no oncological outcomes.',
      vgl=['ablatie', 'chirurgie'], groep='t1a',
      vres_nl='<span class="irplus">Ernstige complicaties 2,1% tegen 6,3%</span>, gecorrigeerd OR 0,34 (p=0,002); chirurgie omvatte ook totale nefrectomie; geen oncologische uitkomsten.',
      vres_en='<span class="irplus">Severe complications 2.1% versus 6.3%</span>, adjusted OR 0.34 (p=0.002); surgery included total nephrectomy; no oncological outcomes.',
      pop={"gmax": 4.0, "bewijs": ["In total, 444 treatments of T1a tumors were included."]},
      vreden='RFA of microwave tegenover partiële of totale nefrectomie, gecorrigeerd voor complicaties'),
 # Sedatie tegen narcose, CVIR 2025 (archief niveau B, PMID 40481312)
 dict(url='https://doi.org/10.1007/s00270-025-04079-7',
      titel='CT-Guided Percutaneous Cryoablation of Small Renal Masses: General Anesthesia Versus Conscious Sedation with Dexmedetomidine',
      blad_nl='CardioVascular and Interventional Radiology · 2025', blad_en='CardioVascular and Interventional Radiology · 2025', sk=202501, auteur='Junker et al.',
      bk={"d": "retro", "n": 350, "mc": 0, "cmp": 1, "t": "B"},
      nl='<b>Opzet:</b> retrospectieve studie in één centrum (2015 tot 2019) van 350 patiënten met CT-geleide percutane cryoablatie van een kleine niertumor: algehele anesthesie (148) tegen bewuste sedatie met dexmedetomidine en remifentanil (202). <b>Resultaten:</b> onder sedatie kortere tijd op de behandelkamer (gemiddeld 2,1 tegen 2,6 uur; p<0,001) en een kortere mediane opname (5,5 tegen 8,5 uur; p<0,001), zonder verschil in complicaties (CIRSE-classificatie; p=0,463) of onvolledige ablatie na drie maanden (p=0,229). <b>Betekenis:</b> cryoablatie van de nier kan onder sedatie, met een opname van uren; niet gerandomiseerd en zonder langetermijnuitkomsten.',
      en='<b>Design:</b> retrospective single-centre study (2015 to 2019) of 350 patients undergoing CT-guided percutaneous cryoablation of a small renal mass: general anaesthesia (148) versus conscious sedation with dexmedetomidine and remifentanil (202). <b>Results:</b> under sedation shorter theatre time (mean 2.1 versus 2.6 hours; p<0.001) and shorter median hospital stay (5.5 versus 8.5 hours; p<0.001), with no difference in complications (CIRSE classification; p=0.463) or incomplete ablation at three months (p=0.229). <b>Significance:</b> renal cryoablation can be done under sedation with a stay of hours; not randomised and without long-term outcomes.',
      vgl=[], groep=None, vres_nl=None, vres_en=None,
      pop={"geen": True, "bewijs": ["This retrospective study reviewed 350 patients treated with PCA between January 1, 2015, and December 31, 2019."]},
      vreden='narcose tegenover sedatie bij dezelfde cryoablatie; geen vergelijking tussen behandelingen'),
]

bestaand = {norm(r[2]) for l in ('core', 'latest', 'guides', 'ongoing') for r in nl[l]}
for p in NIEUW:
    k = norm(p['url'])
    if k not in bestaand:
        nl['latest'].append([p['titel'], p['blad_nl'], p['url'], p['nl'], p['sk'], p['auteur'], p['bk']])
        en['latest'].append([p['titel'], p['blad_en'], p['url'], p['en'], p['sk'], p['auteur'], p['bk']])
    else:  # eigen rij uit deze ronde: tekst gelijkhouden met dit script
        for taal, tekst in (('nl', p['nl']), ('en', p['en'])):
            for r in c[taal]['latest']:
                if norm(r[2]) == k:
                    r[3] = tekst
    if p['vres_nl']:
        nl.setdefault('vgl_res', {})[k] = p['vres_nl']
        en.setdefault('vgl_res', {})[k] = p['vres_en']
    if p['groep']:
        nl.setdefault('vgl_pop', {})[k] = p['groep']
        if 'vgl_pop' in en:
            en['vgl_pop'][k] = p['groep']

# ---------------------------------------------------------------------------
# 3. Resultaten per indicatie (res_groepen): bestaande velden aanvullen
# ---------------------------------------------------------------------------
def groep(taal, gid):
    return next(g for g in c[taal]['res_groepen'] if g['id'] == gid)

T = {
 ('t1a', 'l'): (
   'In een Deens landelijk register lokaal recidief 2,41% tegen 1,20% na resectie, zonder verschil in progressie na correctie (HR 1,46; p=0,40; Ahrenfeldt et al., Radiology 2026); 5-jaars lokaal recidiefvrije overleving na microwave 96,4% tegen 99,7% (Roadman et al., Cancers 2026).',
   'In a Danish nationwide registry local recurrence 2.41% versus 1.20% after resection, with no difference in progression after adjustment (HR 1.46; p=0.40; Ahrenfeldt et al., Radiology 2026); 5-year local recurrence-free survival after microwave 96.4% versus 99.7% (Roadman et al., Cancers 2026).'),
 ('t1a', 'b'): (
   'Mediane opname 0 tegen 2 dagen in Denemarken (Ahrenfeldt et al., Radiology 2026); complicaties binnen 90 dagen 8,9% na microwave tegen 20,3% na partiële nefrectomie (Roadman et al., Cancers 2026).',
   'Median stay 0 versus 2 days in Denmark (Ahrenfeldt et al., Radiology 2026); 90-day complications 8.9% after microwave versus 20.3% after partial nephrectomy (Roadman et al., Cancers 2026).'),
 ('t1b', 'l'): (
   'Gematcht in 11 Franse centra (75 tegen 75): lokaal recidief 14,6% tegen 4% (p=0,02; Cazalas et al., Eur Radiol 2023).',
   'Matched in 11 French centres (75 versus 75): local recurrence 14.6% versus 4% (p=0.02; Cazalas et al., Eur Radiol 2023).'),
 ('t1b', 'b'): (
   'In dezelfde gematchte studie majeure complicaties 0% tegen 5,3% (p<0,001; Cazalas et al., Eur Radiol 2023).',
   'In the same matched study major complications 0% versus 5.3% (p<0.001; Cazalas et al., Eur Radiol 2023).'),
}
for (gid, veld), (tnl, ten) in T.items():
    for taal, tekst in (('nl', tnl), ('en', ten)):
        vs = groep(taal, gid)['vgl_sam']['ablatie|chirurgie']
        vs[veld] = voeg_toe(vs[veld], tekst)

REGEL = {
 'nl': {"m": "Cryoablatie cT1b: primaire technische effectiviteit", "g": "94,1%",
        "b": "Tegen 97,9% bij cT1a, en 89,8% bij contact met een centraal vat; 1424 tumoren, 11 centra (EuRECA; King et al., Cardiovasc Intervent Radiol 2025)"},
 'en': {"m": "Cryoablation cT1b: primary technical efficacy", "g": "94.1%",
        "b": "Versus 97.9% in cT1a, and 89.8% with contact with a central vessel; 1424 tumours, 11 centres (EuRECA; King et al., Cardiovasc Intervent Radiol 2025)"},
}
for taal in ('nl', 'en'):
    regels = groep(taal, 't1b')['regels']
    if not any('EuRECA' in r['b'] for r in regels):
        regels.append(REGEL[taal])

d['bijgewerkt'] = DATUM

if fout:
    print('FOUTEN, niets geschreven:', *fout, sep='\n  ')
    sys.exit(1)

json.dump(d, open('content.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------------------
# 4. Populatie- en vergelijkingscorrecties
# ---------------------------------------------------------------------------
pc = json.load(open('pipeline/populatie-correcties.json', encoding='utf-8'))
for p in NIEUW:
    pc['pubs'][norm(p['url'])] = dict(p['pop'], door=DOOR)
json.dump(pc, open('pipeline/populatie-correcties.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

vc = json.load(open('pipeline/vergelijkingen-correcties.json', encoding='utf-8'))
for p in NIEUW:
    vc['pubs'][norm(p['url'])] = {'vs': p['vgl'], 'reden': p['vreden'], 'door': DOOR}
vc['pubs']['doi.org/10.1016/j.urolonc.2012.01.006'] = {
    'vs': ['ablatie', 'chirurgie'],
    'reden': 'kostenvergelijking percutane en laparoscopische RFA tegenover open en robotgeassisteerde partiële nefrectomie (automatisch fout herkend als rfa+chirurgie tegen rfa)',
    'door': DOOR}
json.dump(vc, open('pipeline/vergelijkingen-correcties.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------------------
# 5. Belastingprofiel (waarden letterlijk uit bronnen die op de pagina staan)
# ---------------------------------------------------------------------------
bl = json.load(open('pipeline/belasting.json', encoding='utf-8'))
kb = bl['kaarten'] if 'kaarten' in bl else bl
kb[KID]['opname'] = {'waarde': 'dagbehandeling',
                     'toelichting': '"median hospitalization time: 0 days for ablation, 2 days for resection, 2 days for nephrectomy" (Deens landelijk register, T1a)',
                     'bron': 'https://doi.org/10.1148/radiol.251485'}
kb[KID]['verdoving'] = {'waarde': 'wisselend',
                        'toelichting': 'Cryoablatie onder narcose of sedatie: "148 patients who received PCA in GA ... and 202 patients who received PCA in CS"; RFA "more frequently performed under local anesthesia (93.2% vs. 0%" (Yang et al., Cancers 2026)',
                        'bron': 'https://doi.org/10.1007/s00270-025-04079-7'}
kb[KID]['herhaalbaar'] = {'waarde': 'ja',
                          'toelichting': '"Local recurrence was most frequent following ablation ... but was treatable with additional procedures."',
                          'bron': 'https://doi.org/10.1148/radiol.251485'}
json.dump(bl, open('pipeline/belasting.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------------------
# 6. Taken afgehandeld
# ---------------------------------------------------------------------------
TAKEN = [
 ('309dda9695', 'Getal is herleid uit het abstract: 19 = 1 + 7 + 11 patiënten met CKD 4 tot 5 ("1/35 (2.8%) of baseline CKD 1-2, 7/27 (25.9%) CKD 3a and 11/16 (68.8%) CKD 3b"), noemer 78 = "Seventy-eight consecutive patients".'),
 ('170cf066bb', '134 staat uitgeschreven in het abstract ("One hundred thirty-four"); 13090, 6645 en 3,7% niet herleidbaar (volledige tekst niet bereikbaar) en daarom uit de samenvatting gehaald (NL en EN).'),
 ('45d03b7e71', 'Totale overleving 64% en metastasevrije overleving 78% staan niet in het abstract en de volledige tekst was niet bereikbaar; uit de samenvatting gehaald en vervangen door "geen lokale recidieven of sterfte aan niercelcarcinoom" uit het abstract.'),
 ('b05621f1ec', 'Herleid: 82 = "Eighty-two patients"; 90 = 80 T1a + 10 T1b tumoren; 93,1% en 97,9% = 100% min technisch falen 6,9% (RFA) en 2,1% (cryoablatie) uit het abstract.'),
 ('546d337be7', 'Metastasevrije (91,0%), ziektespecifieke (98,0%) en totale overleving (88,0%) en totaal complicaties 15,5% staan niet in het abstract; volledige tekst niet bereikbaar, dus uit de samenvatting gehaald (NL en EN).'),
 ('64d0c074c0', 'Notatieverschil: het abstract schrijft "P = .15", "P = .48" en "P = .98"; de waarden kloppen.'),
 ('bac123ea4a', 'Notatieverschil: het abstract schrijft P = .655, .369, .547, .033 en .029; 32 = "Thirty-two studies". Waarden kloppen.'),
 ('62fabc103d', 'Bron staat op de pagina: Wu et al., J Endourol 2023 (pubmed.ncbi.nlm.nih.gov/37819699, eerste auteur in de rij); alle getallen van de regel staan letterlijk in het abstract. Koppeling lijkt verouderd.'),
 ('40ef8aeb93', 'Opname, verdoving en herhaalbaarheid ingevuld met letterlijke bron (Ahrenfeldt et al., Radiology 2026; Junker et al., CVIR 2025); herstel blijft leeg: geen bron op de pagina noemt de hersteltijd letterlijk.'),
]
ta = json.load(open('pipeline/taken-afgehandeld.json', encoding='utf-8'))
have = {x['id'] for x in ta}
for tid, reden in TAKEN:
    if tid not in have:
        ta.append({'id': tid, 'datum': DATUM, 'reden': reden})
json.dump(ta, open('pipeline/taken-afgehandeld.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------------------
# 7. gezien.json
# ---------------------------------------------------------------------------
G = []
def g(doi, titel, besluit, reden, bron, pmid=None, kaart=KID):
    x = {'doi': doi, 'titel': titel, 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': bron}
    if pmid:
        x['pmid'] = pmid
    G.append(x)

for p in NIEUW:
    bron = 'nieuw' if p['url'].endswith(('radiol.251485', 'cancers18020334')) else 'archief'
    g(p['url'].split('doi.org/')[1], p['titel'], 'opgenomen', 'latest; ' + p['vreden'], bron)

# archief niveau B, beoordeeld en niet opgenomen
for doi, titel, besluit, reden in [
 ('10.1016/j.clinimag.2026.110977', 'A comparative study of effectiveness and safety of percutaneous cryoablation and microwave ablation of renal cell carcinoma.', 'afgewezen', 'zwak bewijs: ongecorrigeerde techniekvergelijking (214 tegen 63), auteurs noemen het hypothesevormend'),
 ('10.1111/ans.70678', 'Laparoscopic Partial Nephrectomy Versus Microwave Ablation in the Treatment of Renal Masses.', 'afgewezen', 'zwak bewijs: ongecorrigeerd, 158 patiënten; zelfde ongunstige boodschap (meer lokaal recidief) staat er al met grotere studies (Petersson 2025, Roadman 2026)'),
 ('10.3390/cancers16081528', 'Perioperative and Oncological Outcomes of Percutaneous Radiofrequency Ablation versus Partial Nephrectomy for cT1a Renal Cancers: A Retrospective Study on Groups with Similar Clinical Characteristics.', 'afgewezen', 'zwak bewijs: 41 tegen 44 patiënten, één centrum'),
 ('10.1111/bju.70074', 'Non-surgical management vs active treatment in T1a renal cell carcinoma: a population-based study.', 'afgewezen', 'buiten de vraag: chirurgie en ablatie samen tegen surveillance, geen uitkomst voor ablatie apart'),
 ('10.1007/s00330-023-09975-5', 'Minimally invasive nephron-sparing treatments for T1 renal cell cancer in patients over 75 years: a comparison of outcomes after robot-assisted partial nephrectomy and percutaneous ablation.', 'gezien_archief', 'relevant maar klein (66 ablaties, 75-plussers) en ongecorrigeerd voor opname; boodschap gedekt door grotere studies'),
 ('10.1002/jso.27962', 'Treatment Modalities and Risks of Complication for Patients With Localized Renal Cell Carcinoma Aged 75 and Older.', 'afgewezen', 'zwak bewijs: ongecorrigeerd, 70 ablaties, geen complicatiecijfers in het abstract'),
 ('10.1016/j.urolonc.2023.07.008', 'Comparison of microwave ablation and partial nephrectomy for T1a small renal masses.', 'afgewezen', 'zwak bewijs: één centrum, 126 tegen 80, ongecorrigeerd'),
 ('10.1016/j.urolonc.2025.11.002', 'Perioperative and oncological outcomes of incomplete thermal ablations with or without immediate retreatment for patients with small renal masses.', 'gezien_archief', 'eencentrumserie (551); onvolledige ablatie 5,2%, herablatie bij 27 van 29 zonder nadeel; kandidaat bij uitbreiding van het punt herhaalbaarheid'),
]:
    g(doi, titel, besluit, reden, 'archief')

# nieuw.json: alle open items met deze kaart
EXPL = {
 '10.1200/jco.2026.44.7_suppl.459': ('uitgesteld', 'congresabstract (ASCO GU 2026), ongunstig voor ablatie (PS-gematcht 489 tegen 116: meer recidief, sterfte en nierfunctieverlies); ablatietechniek en benadering niet omschreven en het sterfteverschil wijst op restconfounding; opnemen zodra volledig gepubliceerd'),
 '10.1007/s11547-026-02240-x': ('uitgesteld', 'narratieve review; referentielijst via OpenAlex niet na te lopen (netwerk geblokkeerd), pagina heeft al twee reviews'),
 '10.1001/jamaoncol.2026.4172': ('afgewezen', 'buiten de kaart: neoadjuvante SABR bij cavatrombus, geen ablatie'),
 '10.1016/j.annonc.2026.08.3890': ('afgewezen', 'trial in progress RAPN tegen SABR zonder ablatie-arm; geen resultaten'),
 '10.1016/j.ijrobp.2026.06.3118': ('afgewezen', 'geen oncologie van de nier: SABR bij prostaatcarcinoom'),
 '10.1200/jco.2026.44.7_suppl.tps584': ('afgewezen', 'trial in progress bij gemetastaseerd niercelcarcinoom, geen resultaten; buiten de indicatie van de pagina'),
 '10.1016/j.ijrobp.2026.01.008': ('afgewezen', 'buiten IR: intekenrichtlijn voor SABR'),
 '10.1097/mou.0000000000001458': ('afgewezen', 'buiten IR: review robotchirurgie'),
 '10.1186/s40814-026-01833-7': ('afgewezen', 'kwalitatieve studie naar ervaringen in NEST, geen uitkomsten; NEST zelf staat op de pagina'),
 '10.1007/s00270-025-04320-3': ('wacht_op_index', 'abstract ontbreekt'),
 '10.1016/j.ijrobp.2026.11.015': ('afgewezen', 'SABR fase II zonder vergelijking met ablatie; radiotherapiecontext staat al op de pagina'),
 '10.1016/j.jvir.2026.108604': ('afgewezen', 'buiten de kaart: embolisatietechniek (4D tegen 3D CTA)'),
 '10.1007/s11701-026-04206-7': ('afgewezen', 'buiten IR: robotchirurgie'),
 '10.22575/interventionalradiology.2025-0113': ('afgewezen', 'zwak bewijs: eencentrumserie RFA (60 patiënten, 2002 tot 2014); boodschap gedekt door grotere langetermijnseries'),
 '10.1159/000553176': ('afgewezen', 'zwak bewijs: 71 patiënten, mediane follow-up 10 maanden'),
 '10.1007/s00261-026-05589-9': ('afgewezen', 'narratieve review (primer), geen nieuw bewijs'),
 '10.3390/life16010073': ('afgewezen', 'narratieve review, geen nieuw bewijs'),
 '10.1093/jjco/hyag069': ('afgewezen', 'narratieve review over overbehandeling'),
 '10.1186/s40644-026-01030-y': ('afgewezen', 'narratieve review T1b; pagina heeft al twee reviews'),
 '10.1016/j.jvir.2025.107966': ('afgewezen', 'zwak bewijs: pilotstudie, 7 patiënten'),
 '10.1016/j.jvir.2026.108041': ('wacht_op_index', 'congresabstract, abstract ontbreekt'),
 '10.1016/j.jvir.2026.108044': ('wacht_op_index', 'congresabstract, abstract ontbreekt; lijkt op Tanas et al. (CVIR 2026, NCDB T1b) die al op de pagina staat'),
 '10.1016/j.jvir.2026.108214': ('wacht_op_index', 'congresabstract, abstract ontbreekt'),
 '10.1016/j.jvir.2026.108466': ('wacht_op_index', 'congresabstract, abstract ontbreekt; vergelijkend (microwave tegen partiële nefrectomie)'),
 '10.1016/j.jvir.2026.108039': ('wacht_op_index', 'congresabstract, abstract ontbreekt'),
 '10.1016/j.jvir.2026.108350': ('afgewezen', 'case report (serie van zes)'),
 '10.1016/j.ijrobp.2026.06.045': ('wacht_op_index', 'congresabstract SABR fase 2, abstract ontbreekt; FASTRACK II staat al op de pagina'),
 '10.1016/j.ijrobp.2026.06.1971': ('wacht_op_index', 'congresabstract, abstract ontbreekt'),
 '10.1016/j.eururo.2026.06.004': ('afgewezen', 'commentaar (letter) op FASTRACK-publicaties, geen eigen data'),
 '10.1016/s0168-8278(26)01465-0': ('afgewezen', 'buiten de kaart: HCC-congresabstract over antibioticaprofylaxe'),
 '10.1016/j.acuroe.2026.501922': ('afgewezen', 'beschrijvend register zonder uitkomsten van ablatie'),
 '10.5334/jbsr.3919': ('afgewezen', 'zwak bewijs: eencentrumserie, 59 patiënten'),
 '10.17219/acem/217095': ('afgewezen', 'zwak bewijs: 92 ingrepen, één centrum, alleen eGFR'),
 '10.1111/iju.70714': ('afgewezen', 'zwak bewijs: 101 patiënten, één centrum (subgroep 80-plussers)'),
 '10.3390/cancers18203292': ('afgewezen', 'zwak bewijs: eencentrumserie (86), zelfde centrum als Abdelsalam et al. CVIR 2026 op de pagina'),
 '10.1016/j.urolonc.2025.11.018': ('afgewezen', 'zwak bewijs: 46 patiënten, embolisatie plus cryoablatie'),
 '10.1016/j.clinimag.2026.110977': ('afgewezen', 'zwak bewijs: ongecorrigeerde techniekvergelijking, hypothesevormend'),
 '10.1111/ans.70678': ('afgewezen', 'zwak bewijs: ongecorrigeerd, 158 patiënten'),
 '10.1002/bco2.70148': ('afgewezen', 'trendstudie behandelkeuze, geen uitkomsten van ablatie'),
 '10.3390/cancers18172859': ('afgewezen', 'biopsie en behandelkeuze, geen uitkomsten van ablatie'),
 '10.1093/bjr/tqag107': ('afgewezen', 'zwak bewijs: eenarmige techniekserie (61)'),
 '10.1177/08465371261418513': ('afgewezen', 'beeldvormingsstudie (pseudoprogressie), geen behandeluitkomst'),
}
n = json.load(open('data/bronnen/nieuw.json', encoding='utf-8'))
items = n['items'] if isinstance(n, dict) else n
gezien = json.load(open('pipeline/gezien.json', encoding='utf-8'))
al = {(x.get('doi') or '').lower() for x in gezien}
reeds = {x['doi'].lower() for x in G}
RENAAL = re.compile(r'(ablat|cryo|radiofrequen|microwave|electroporat|histotrips)', re.I)
for it in items:
    doi = (it.get('doi') or '').lower()
    if KID not in (it.get('kaarten') or []) or not doi or doi in al or doi in reeds:
        continue
    t = it['titel']
    if doi in EXPL:
        besluit, reden = EXPL[doi]
    elif re.search(r'case report|a case|case series|: a case|in a cat', t, re.I) or (it.get('score') or 0) <= -6:
        besluit, reden = 'afgewezen', 'case report'
    elif it.get('type') == 'review':
        besluit, reden = 'afgewezen', 'narratieve review, geen nieuw bewijs'
    elif it.get('type') == 'editorial':
        besluit, reden = 'afgewezen', 'commentaar, geen eigen data'
    elif RENAAL.search(t) and re.search(r'renal|kidney|nier', t, re.I):
        besluit, reden = 'afgewezen', 'zwak bewijs: kleine eenarmige of technische serie zonder meerwaarde voor de pagina'
    else:
        besluit, reden = 'afgewezen', 'buiten de kaart (geen percutane ablatie van gelokaliseerd niercelcarcinoom)'
    x = {'doi': it['doi'], 'titel': t, 'datum': DATUM, 'kaart': KID, 'besluit': besluit, 'reden': reden, 'bron': 'nieuw'}
    if it.get('pmid'):
        x['pmid'] = str(it['pmid'])
    G.append(x)

for x in G:
    if x['doi'].lower() not in al:
        gezien.append(x)
        al.add(x['doi'].lower())
json.dump(gezien, open('pipeline/gezien.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

from collections import Counter
print('gezien toegevoegd/bijgewerkt:', len(G), Counter(x['besluit'] for x in G))
print('klaar')
