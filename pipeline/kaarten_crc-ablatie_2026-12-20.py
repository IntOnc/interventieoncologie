#!/usr/bin/env python3
# Dagronde per kaart 2026-12-20 (werker 2): crc-ablatie.
# Herdraaibaar: elke stap controleert of hij al gedaan is en werkt op de actuele inhoud.
#
# Bronnen: alle getallen letterlijk uit de abstracts in data/bronnen/nieuw.json, data/bronnen/abstracts.json
# en data/archief/screening/*.json. WebFetch was in deze ronde niet beschikbaar; niets komt uit volledige teksten.
import json, re, sys, glob

DATUM = '2026-12-20'
DOOR = 'ronde ' + DATUM
KAART = 'crc-ablatie'


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


def woorden(x):
    return len(re.sub(r'<[^>]+>', ' ', x).split())


# ------------------------------------------------------------------ nieuwe publicaties
PUBS = [
    dict(doi='10.1007/s00270-026-04702-1', url='https://doi.org/10.1007/s00270-026-04702-1',
         titel='Local Tumour Progression after Thermal Ablation for Colorectal Liver Metastases: A Relic of the Past? A 15-year Update from the AmCORE Registry',
         venue_nl='CardioVascular and Interventional Radiology · dec 2026', venue_en='CardioVascular and Interventional Radiology · Dec 2026',
         sk=202612, auteur='Jensma et al.', score={'d': 'prosp', 'n': 556, 'cmp': 0, 't': 'B'},
         nl='<b>Opzet:</b> analyse van het Amsterdamse AmCORE-register over 15 jaar (2010 tot 2025): 556 patiënten met colorectale levermetastasen, 891 thermale ablaties (open, laparoscopisch of percutaan) van 2161 tumoren, verdeeld over vier perioden; primair eindpunt lokale-tumorprogressievrije overleving (LTPFS). <b>Resultaten:</b> de LTPFS verbeterde per periode (per tumor HR 0,61, per procedure HR 0,60; beide p<0,001); de 2-jaars LTPFS steeg van 76,4% naar 93,2% per tumor en van 49,1% naar 86,5% per procedure, bij percutane behandeling van 43,8% naar 92,8%. De lokale controle na 2 jaar bereikte 99,3 tot 99,8% in 2022 tot 2025. De totale overleving verbeterde (HR 0,85 per periode; p=0,0097), de afstandsprogressievrije overleving niet (p=0,73). Complicaties bij 20,9% van de procedures, zonder verandering in de tijd; na percutane ablatie minder complicaties dan na open ablatie (17,2% tegen 28,7%; graad 3 tot 5: 4,5% tegen 17,4%) en een kortere mediane opname (1 tegen 5 dagen). <b>Kanttekening:</b> registerdata, niet gerandomiseerd; de auteurs schrijven de verbetering toe aan moderne techniek en gestandaardiseerde protocollen in gespecialiseerde centra. De afstandsprogressie veranderde niet, dus de winst is lokaal.',
         en='<b>Design:</b> analysis of the Amsterdam AmCORE registry over 15 years (2010 to 2025): 556 patients with colorectal liver metastases, 891 thermal ablation procedures (open, laparoscopic or percutaneous) for 2161 tumours, divided into four periods; primary endpoint local tumour progression-free survival (LTPFS). <b>Results:</b> LTPFS improved per period (per tumour HR 0.61, per procedure HR 0.60; both p<0.001); 2-year LTPFS rose from 76.4% to 93.2% per tumour and from 49.1% to 86.5% per procedure, and for percutaneous treatment from 43.8% to 92.8%. Local control at 2 years reached 99.3 to 99.8% in 2022 to 2025. Overall survival improved (HR 0.85 per period; p=0.0097), distant progression-free survival did not (p=0.73). Complications in 20.9% of procedures, unchanged over time; fewer complications after percutaneous than after open ablation (17.2% versus 28.7%; grade 3 to 5: 4.5% versus 17.4%) and a shorter median hospital stay (1 versus 5 days). <b>Caveat:</b> registry data, non-randomised; the authors attribute the improvement to modern technology and standardised protocols in specialised centres. Distant progression did not change, so the gain is local.',
         vs=[], vs_reden='vergelijking tussen perioden en benaderingen binnen ablatie, geen behandelvergelijking',
         pop={'geen': True, 'bewijs': ['556 patients with CRLM who underwent 891 thermal ablation procedures (open, laparoscopic, or percutaneous) for 2161 tumours between 2010 and 2025'], 'door': DOOR},
         gezien='opgenomen', reden='15-jaarsupdate AmCORE (556 patiënten, 2161 tumoren): 2-jaars LTPFS percutaan van 43,8% naar 92,8%, lokale controle 99,3 tot 99,8% in 2022 tot 2025, opname percutaan 1 tegen 5 dagen open; latest, regel in res_groepen (klein) bijgewerkt (vervangt Puijk 2022 als zichtbare bron)', bron='nieuw'),
    dict(doi='10.1148/radiol.250864', url='https://doi.org/10.1148/radiol.250864',
         titel='Optimizing Colorectal Liver Metastasis Ablation through Metabolic Imaging, Margin Assessment, and Biopsy (The OPTABLATE Prospective Trial)',
         venue_nl='Radiology · mrt 2026', venue_en='Radiology · Mar 2026',
         sk=202603, auteur='Dimopoulos et al.', score={'d': 'prosp', 'n': 77, 'mc': 0, 'cmp': 0, 't': 'A'},
         nl='<b>Opzet:</b> prospectieve studie in één centrum (november 2019 tot februari 2023) bij 77 patiënten met 104 colorectale levermetastasen en PET/CT-geleide microwave-ablatie. Direct opnieuw ableren bij een minimale marge onder 5 mm op contrast-CT, restactiviteit op PET of vitale tumorcellen bij snelle weefselbeoordeling van biopten uit centrum en rand van de ablatiezone. <b>Resultaten:</b> 15 van 104 metastasen (14%) werden direct opnieuw geableerd (12 wegens vitale tumorcellen, 7 wegens een marge onder 5 mm, 4 wegens restactiviteit op PET); na herablatie waren alle 12 herhaalde biopten negatief. Een marge groter dan 5 mm beschermde tegen lokale tumorprogressie (subdistributie-HR 0,12; 95% BI 0,05 tot 0,30; p<0,001); bij een marge groter dan 10 mm trad geen lokale progressie op. Bij biopsie-bewezen volledige ablatie met een marge boven 5 mm was de cumulatieve lokale progressie 7%, 12% en 12% na 1, 2 en 3 jaar. <b>Kanttekening:</b> één centrum zonder controlegroep; de werkwijze vraagt PET/CT-geleiding en snelle pathologie ter plaatse.',
         en='<b>Design:</b> prospective single-centre trial (November 2019 to February 2023) in 77 patients with 104 colorectal liver metastases treated with PET/CT-guided microwave ablation. Immediate re-ablation if the minimal margin was below 5 mm on contrast-enhanced CT, if there was residual PET avidity, or if rapid tissue assessment of biopsies from the centre and margin of the ablation zone showed viable tumour cells. <b>Results:</b> 15 of 104 metastases (14%) were re-ablated immediately (12 for viable tumour cells, 7 for a margin below 5 mm, 4 for residual PET avidity); after re-ablation all 12 repeat biopsies were negative. A margin greater than 5 mm protected against local tumour progression (subdistribution HR 0.12; 95% CI 0.05 to 0.30; p<0.001); there was no local progression with margins greater than 10 mm. With biopsy-proven complete ablation and a margin above 5 mm, cumulative local progression was 7%, 12% and 12% at 1, 2 and 3 years. <b>Caveat:</b> single centre without a control group; the workflow requires PET/CT guidance and on-site rapid pathology.',
         vs=[], vs_reden='geen behandelvergelijking: werkwijze met directe herablatie, eenarmig',
         pop={'geen': True, 'bewijs': ['Seventy-seven participants (median age, 56 years [IQR, 47-64.5 years]; 39 male participants) underwent ablation in 104 CLMs.'], 'door': DOOR},
         gezien='opgenomen', reden='prospectief (77 patiënten, 104 metastasen): marge >5 mm beschermt tegen lokale progressie (sHR 0,12), geen lokale progressie bij marge >10 mm; 14% direct herablatie; latest, geen tekstwijziging (marge-onderbouwing staat al in res_groepen)', bron='nieuw'),
    dict(doi='10.1097/xcs.0000000000001624', url='https://doi.org/10.1097/XCS.0000000000001624',
         titel='Laparoscopic Microwave Ablation vs Resection for Small Solitary Colorectal Liver Metastases: Multicenter Analysis of Long-Term Results',
         venue_nl='Journal of the American College of Surgeons · 2026', venue_en='Journal of the American College of Surgeons · 2026',
         sk=202601, auteur='Akgun et al.', score={'d': 'retro', 'n': 376, 'mc': 1, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> retrospectieve studie in 3 centra over 25 jaar bij patiënten met één colorectale levermetastase kleiner dan 3 cm als eerste lokale behandeling: laparoscopische microwave-ablatie (n=158) tegen leverresectie (n=218), met multivariate Cox-analyse. De ablatiegroep was ouder, had meer comorbiditeit (leeftijdsgecorrigeerde Charlson-index 10 tegen 8; p<0,0001) en vaker tumoren in de posterosuperieure segmenten. <b>Resultaten:</b> na een mediane follow-up van 76 maanden geen verschil in 5-jaarsoverleving (51,5% tegen 56,7%; p=0,6404) of 5-jaars ziektevrije overleving (30,5% tegen 36,2%; p=0,1042). Mediane opnameduur 1 dag na ablatie tegen 4 dagen na resectie (p<0,0001). <b>Kanttekening:</b> niet gerandomiseerd en zonder propensity-matching, dus selectie kan de uitkomst kleuren; laparoscopische, geen percutane ablatie.',
         en='<b>Design:</b> retrospective study in 3 centres over 25 years of patients with a single colorectal liver metastasis smaller than 3 cm as first local treatment: laparoscopic microwave ablation (n=158) versus liver resection (n=218), with multivariable Cox analysis. The ablation group was older, had more comorbidity (age-adjusted Charlson index 10 versus 8; p<0.0001) and more often posterosuperior tumours. <b>Results:</b> after a median follow-up of 76 months no difference in 5-year overall survival (51.5% versus 56.7%; p=0.6404) or 5-year disease-free survival (30.5% versus 36.2%; p=0.1042). Median hospital stay 1 day after ablation versus 4 days after resection (p<0.0001). <b>Caveat:</b> non-randomised and without propensity matching, so selection may colour the outcome; laparoscopic rather than percutaneous ablation.',
         vs=['ablatie', 'chirurgie'], vs_reden='laparoscopische microwave-ablatie tegen resectie, solitair <3 cm', vgl_groep='klein',
         vgl_nl='Solitair, kleiner dan 3 cm, laparoscopisch: 5-jaarsoverleving 51,5% tegen 56,7% (p=0,64), ziektevrij 30,5% tegen 36,2% (p=0,10); <span class="irplus">opname 1 tegen 4 dagen</span>.',
         vgl_en='Solitary, smaller than 3 cm, laparoscopic: 5-year survival 51.5% versus 56.7% (p=0.64), disease-free 30.5% versus 36.2% (p=0.10); <span class="irplus">stay 1 versus 4 days</span>.',
         pop={'gmax': 3.0, 'nmax': 1, 'bewijs': ['patients with a solitary CRLM measuring less than 3 cm treated with LR or MWA in 3 centers over 25 years'], 'door': DOOR},
         gezien='opgenomen', reden='vergelijkend multicenter (158 MWA tegen 218 resecties, solitair <3 cm, mediane follow-up 76 maanden): 5-jaarsoverleving 51,5% tegen 56,7% (p=0,64), opname 1 tegen 4 dagen; niet gematcht; latest, vergelijking tot 3 cm bijgewerkt', bron='archief', pmid='40923629'),
    dict(doi='10.1007/s00464-026-12912-4', url='https://doi.org/10.1007/s00464-026-12912-4',
         titel='Intra-procedural CT control versus ultrasound only in ultrasound-guided thermal ablation of colorectal liver metastases: a single-centre cohort study',
         venue_nl='Surgical Endoscopy · mei 2026', venue_en='Surgical Endoscopy · May 2026',
         sk=202605, auteur='Syversveen et al.', score={'d': 'retro', 'n': 137, 'mc': 0, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> retrospectief cohort in één centrum (2018 tot 2021): 152 percutane echogeleide ablaties bij 137 patiënten met colorectale levermetastasen, met (62 procedures) of zonder (90) controle-CT tijdens de procedure, waarbij direct kon worden bijgeableerd voor een ruimere marge. <b>Resultaten:</b> lokale tumorprogressie na 8,0% tegen 22,2% van de procedures en bij 4,5% (5 van 111) tegen 16,6% (22 van 132) van de metastasen (p=0,0035 en p=0,0255). Bij metastasen tot 10 mm die goed zichtbaar waren op echo geen verschil (1 van 50 tegen 0 van 51; p=0,495). Alleen lichte complicaties (Accordion graad 1 tot 2), 8% tegen 12%. <b>Kanttekening:</b> niet gerandomiseerd, één centrum; lokale progressie ging meestal samen met recidief elders in de lever (60% en 73%).',
         en='<b>Design:</b> retrospective single-centre cohort (2018 to 2021): 152 percutaneous ultrasound-guided ablations in 137 patients with colorectal liver metastases, with (62 procedures) or without (90) intraprocedural CT control, allowing immediate re-ablation for margin extension. <b>Results:</b> local tumour progression after 8.0% versus 22.2% of procedures and in 4.5% (5 of 111) versus 16.6% (22 of 132) of metastases (p=0.0035 and p=0.0255). For metastases up to 10 mm clearly visible on ultrasound there was no difference (1 of 50 versus 0 of 51; p=0.495). Only minor complications (Accordion grade 1 to 2), 8% versus 12%. <b>Caveat:</b> non-randomised, single centre; local progression mostly occurred together with recurrence elsewhere in the liver (60% and 73%).',
         vs=[], vs_reden='techniekvergelijking binnen ablatie (controle-CT tegen alleen echo), geen behandelvergelijking',
         pop={'geen': True, 'bewijs': ['All percutaneous US-guided ablations for CRLM performed in a single centre from 2018 to 2021 were reviewed for LTP.'], 'door': DOOR},
         gezien='opgenomen', reden='retrospectief (137 patiënten): controle-CT tijdens echogeleide ablatie gaf minder lokale progressie (4,5% tegen 16,6% per metastase); latest, geen tekstwijziging', bron='nieuw'),
]

# ------------------------------------------------------------------ correcties op bestaande items
VGL_CORR = {
    'link.springer.com/article/10.1007/s00270-018-1959-3': (['ablatie', 'chirurgie'], 'meta-analyse: ablatie tegenover partiële hepatectomie (CLOCC staat apart als ablatie plus chemotherapie)'),
    'doi.org/10.21873/anticanres.18372': (['ablatie', 'chirurgie'], 'thermale ablatie tegenover herhaalde hepatectomie bij recidief (niet ablatie plus chirurgie)'),
    'frontiersin.org/journals/surgery/articles/10.3389/fsurg.2026.1878151/full': (['ablatie', 'chirurgie'], 'microwave-ablatie tegenover hepatectomie, ongecorrigeerd'),
    'doi.org/10.1001/jama.2026.1929': ([], 'ORCHESTRA: debulking met resectie, radiotherapie en/of ablatie tegen chemotherapie; geen vergelijking van ablatie zelf; staat bij Minder geschikt'),
}
VGL_POP_NIEUW = {
    'link.springer.com/article/10.1007/s00270-018-1959-3': 'klein',
    'doi.org/10.21873/anticanres.18372': 'klein',
    'frontiersin.org/journals/surgery/articles/10.3389/fsurg.2026.1878151/full': 'klein',
}
VGL_RES_NIEUW = {
    'link.springer.com/article/10.1007/s00270-018-1959-3': (
        '48 studies, vooral niet-gerandomiseerd: resectie beter dan RFA alleen, niet dan RFA met resectie of microwave; minder complicaties na RFA. Restconfounding: ablatie alleen bij irresectabele ziekte.',
        '48 studies, mostly non-randomised: resection better than RFA alone, not than RFA with resection or microwave; fewer complications after RFA. Residual confounding: ablation only in unresectable disease.'),
    'doi.org/10.21873/anticanres.18372': (
        'Recidief na resectie, gematcht: totale overleving gelijk (HR 1,33; p=0,37), lokale-progressievrije overleving slechter na ablatie (HR 4,54; p=0,004); <span class="irplus">opname 4,6 tegen 15,5 dagen</span>.',
        'Recurrence after resection, matched: equal overall survival (HR 1.33; p=0.37), worse local progression-free survival after ablation (HR 4.54; p=0.004); <span class="irplus">stay 4.6 versus 15.5 days</span>.'),
    'frontiersin.org/journals/surgery/articles/10.3389/fsurg.2026.1878151/full': (
        'Klein ongecorrigeerd cohort (31 resecties, 67 ablaties): betere recidiefvrije en totale overleving na resectie; boven 3 cm op risicolocaties vaker incomplete ablatie.',
        'Small unadjusted cohort (31 resections, 67 ablations): better recurrence-free and overall survival after resection; above 3 cm in high-risk locations more often incomplete ablation.'),
}
# vgl_res bestaand: inkorten tot hooguit 30 woorden (cureren) en CLOCC-PFS juist toeschrijven
VGL_RES_KORT = {
    'doi.org/10.1186/s12916-026-04767-2': (
        'Solitair tot 5 cm: <span class="irplus">opname mediaan 3 tegen 10 dagen, minder dan de helft van de kosten</span>, Clavien-Dindo III-IV 2,1% tegen 5,0%; 5-jaarsoverleving 62,4% tegen 67,8% (p=0,30).',
        'Solitary up to 5 cm: <span class="irplus">median stay 3 versus 10 days, less than half the cost</span>, Clavien-Dindo III-IV 2.1% versus 5.0%; 5-year survival 62.4% versus 67.8% (p=0.30).'),
    'doi.org/10.12182/20220560107': (
        'Metachroon, gematcht (92 tegen 92): kortere totale overleving na ablatie (p<0,01), meer intrahepatisch recidief (59,8% tegen 23,9%), ziektevrij 10 tegen 33 maanden; opname 7 tegen 14 dagen.',
        'Metachronous, matched (92 versus 92): shorter overall survival after ablation (p<0.01), more intrahepatic recurrence (59.8% versus 23.9%), disease-free 10 versus 33 months; stay 7 versus 14 days.'),
    'doi.org/10.1038/s41598-021-03802-x': (
        'Gerandomiseerd (82 patiënten, HCC of levermetastasen van 1,5 tot 4 cm): lokale tumorprogressie 21% na microwave tegen 12% na RFA (p=0,238), technisch succes 98% tegen 90% (p=0,108).',
        'Randomised (82 patients, HCC or liver metastases of 1.5 to 4 cm): local tumour progression 21% after microwave versus 12% after RFA (p=0.238), technical success 98% versus 90% (p=0.108).'),
    'doi.org/10.1016/j.jhepr.2022.100594': (
        'Meta-analyse, 21 studies (overwegend HCC): bij colorectale metastasen <span class="irplus">geen verschil in overleving (p=0,996) of lokale controle (p=0,484)</span>; over alle studies betere lokale controle na radiotherapie (OR 0,458; p<0,001).',
        'Meta-analysis, 21 studies (mostly HCC): for colorectal metastases <span class="irplus">no difference in survival (p=0.996) or local control (p=0.484)</span>; across all studies better local control after radiotherapy (OR 0.458; p<0.001).'),
    'doi.org/10.7717/peerj.8398': (
        'Gematcht (145 tegen 145, tot 5 cm): 5-jaarsoverleving 42,5% tegen 53,6% (p=0,075); lever-progressievrij 15 tegen 35 maanden, <span class="irplus">onder 3 cm geen verschil</span>, boven 3 cm 5 tegen 11.',
        'Matched (145 versus 145, up to 5 cm): 5-year survival 42.5% versus 53.6% (p=0.075); liver progression-free 15 versus 35 months, <span class="irplus">no difference below 3 cm</span>, above 3 cm 5 versus 11.'),
    'doi.org/10.1001/jamasurg.2013.1431': (
        'Bilateraal, niet gematcht: 5-jaarsoverleving 56% na ablatie met of zonder resectie tegen 49% na bilaterale resectie (p=0,16), <span class="irplus">opname 7 tegen 9 dagen</span>; slechtere uitgangsprognose bij ablatie.',
        'Bilateral, unmatched: 5-year survival 56% after ablation with or without resection versus 49% after bilateral resection (p=0.16), <span class="irplus">stay 7 versus 9 days</span>; poorer baseline prognosis with ablation.'),
    'doi.org/10.1093/jnci/djx015': (
        'Irresectabel, lever-beperkt: <span class="irplus">8-jaarsoverleving 35,9% met RFA bovenop chemotherapie tegen 8,9%</span>; progressievrije overleving 16,8 tegen 9,9 maanden (eerste rapportage, 2012). Gerandomiseerde fase 2-trial.',
        'Unresectable, liver-limited: <span class="irplus">8-year survival 35.9% with RFA added to chemotherapy versus 8.9%</span>; progression-free survival 16.8 versus 9.9 months (first report, 2012). Randomised phase 2 trial.'),
}

# vgl_sam op kaartniveau: cureren tot hooguit 60 woorden per paar (de groepen in res_groepen blijven de uitgebreide weergave)
VGL_SAM = {
    'nl': {
        'ablatie|chirurgie': 'Tot 3 cm toont de gerandomiseerde COLLISION-trial een niet slechtere overleving na ablatie dan na resectie (HR 1,05), met minder complicaties. Over alle groottes samen wijzen meta-analyses en cohorten op een slechtere overleving en meer lokaal recidief na ablatie (Ansab et al.: HR 1,56); bij 3 tot 5 cm gaf resectie een betere lokale-progressievrije overleving (AmCORE: HR 1,86).',
        'ablatie+systemisch|systemisch': 'In de gerandomiseerde fase 2-trial CLOCC gaf RFA bovenop chemotherapie een 8-jaarsoverleving van 35,9% tegen 8,9% (Ruers et al., JNCI 2017) en een mediane progressievrije overleving van 16,8 tegen 9,9 maanden (eerste rapportage, Ann Oncol 2012). Een meta-analyse van drie deels niet-gerandomiseerde studies wijst dezelfde kant op (HR 0,46), bij beperkt en heterogeen bewijs (Bakht et al., 2026).',
        'mwa|rfa': 'In een gerandomiseerde fase 2-trial (82 patiënten, HCC of levermetastasen van 1,5 tot 4 cm) gaven microwave en RFA geen significant verschil in lokale tumorprogressie: 21% versus 12% (p=0,238; Radosevic et al., 2022). Een meta-analyse van vijf retrospectieve studies vond minder lokale tumorprogressie na microwave, bij bewijs van lage kwaliteit (Tang et al., 2023).',
        'ablatie|radiotherapie': 'In de gerandomiseerde fase 2-trial LAVA-CRLM was de 1-jaars vrijheid van lokale progressie 77,7% na microwave versus 83,0% na SBRT (p=0,70), met meer toxiciteit graad 2 of hoger na microwave (25% versus 3%). Een gewogen cohort vond minder lokaal recidief na SBRT (HR 0,38; Franzese et al., 2018).',
    },
    'en': {
        'ablatie|chirurgie': 'Up to 3 cm the randomised COLLISION trial shows survival after ablation not worse than after resection (HR 1.05), with fewer complications. Across all sizes, meta-analyses and cohorts point to worse survival and more local recurrence after ablation (Ansab et al.: HR 1.56); at 3 to 5 cm resection gave better local progression-free survival (AmCORE: HR 1.86).',
        'ablatie+systemisch|systemisch': 'In the randomised phase 2 CLOCC trial, RFA added to chemotherapy gave 8-year survival of 35.9% versus 8.9% (Ruers et al., JNCI 2017) and median progression-free survival of 16.8 versus 9.9 months (first report, Ann Oncol 2012). A meta-analysis of three partly non-randomised studies points the same way (HR 0.46), with limited and heterogeneous evidence (Bakht et al., 2026).',
        'mwa|rfa': 'In a randomised phase 2 trial (82 patients, HCC or liver metastases of 1.5 to 4 cm), microwave and RFA showed no significant difference in local tumour progression: 21% versus 12% (p=0.238; Radosevic et al., 2022). A meta-analysis of five retrospective studies found less local tumour progression after microwave, with low-quality evidence (Tang et al., 2023).',
        'ablatie|radiotherapie': 'In the randomised phase 2 trial LAVA-CRLM, 1-year freedom from local progression was 77.7% after microwave versus 83.0% after SBRT (p=0.70), with more grade 2 or higher toxicity after microwave (25% versus 3%). A weighted cohort found less local relapse after SBRT (HR 0.38; Franzese et al., 2018).',
    },
}

# sterk.punten: cureren tot 3 punten van hooguit 45 woorden; de kanttekening (SBRT) blijft, bij het complicatiepunt
STERK = {
    'nl': [
        '<b>Minder complicaties dan resectie</b>: bijwerkingen 19% tegen 46%, ernstig 7% tegen 20%, geen sterfte door de behandeling tegen 2% (COLLISION). <b class="kant">Kanttekening</b>: na SBRT minder ernstige bijwerkingen dan na ablatie, 0 van 55 tegen 9 van 144 (niet gerandomiseerd; Nieuwenhuizen et al., Cancers 2021).',
        '<b>Kortere opname en lagere kosten</b>: bij een solitaire metastase tot 5 cm ongeveer 70% kortere opname en minder dan de helft van de kosten (Li et al., 2026); in MAVERRIC (≤3 cm) zorgkosten over twee jaar ruim een kwart lager (Tinguely et al., 2022).',
        '<b>Herhaalbaar en leversparend</b>: na een lokaal recidief kan opnieuw worden geablateerd (AmCORE, Cancers 2026). In een landelijke Nederlandse propensity-gematchte studie trad leverfalen minder vaak op na resectie met ablatie dan na resectie alleen (p=0,017; HPB 2024).',
    ],
    'en': [
        '<b>Fewer complications than resection</b>: adverse events 19% versus 46%, serious 7% versus 20%, no treatment-related death versus 2% (COLLISION). <b class="kant">Caveat</b>: fewer serious adverse events after SBRT than after ablation, 0 of 55 versus 9 of 144 (non-randomised; Nieuwenhuizen et al., Cancers 2021).',
        '<b>Shorter stay and lower cost</b>: for a solitary metastasis up to 5 cm about 70% shorter stay and less than half the cost (Li et al., 2026); in MAVERRIC (≤3 cm) two-year healthcare costs over a quarter lower (Tinguely et al., 2022).',
        '<b>Repeatable and liver-sparing</b>: after a local recurrence, ablation can be repeated (AmCORE, Cancers 2026). In a Dutch nationwide propensity-matched study, liver failure occurred less often after resection with ablation than after resection alone (p=0.017; HPB 2024).',
    ],
}

# literatuursamenvattingen: alleen wat letterlijk in het abstract staat (taken getal_herleiden) en toon
SAMENVATTING = {
    ('core', 'link.springer.com/article/10.1007/s00270-018-1959-3'): (
        '<b>Opzet:</b> systematische review en meta-analyse van gerandomiseerde trials en vergelijkende observationele studies met multivariate analyse of matching, die radiofrequente en microwave-ablatie vergelijken met systemische chemotherapie en met partiële hepatectomie bij colorectale levermetastasen; 48 studies ingesloten (2 gerandomiseerd, 26 vergelijkend observationeel), plus 13 richtlijnen beoordeeld met AGREE II. <b>Resultaten:</b> RFA plus systemische chemotherapie was superieur aan chemotherapie alleen. Partiële hepatectomie was superieur aan RFA alleen, maar niet aan RFA plus resectie of aan microwave-ablatie. RFA gaf minder complicaties dan resectie, microwave-ablatie niet. <b>Kanttekening:</b> restconfounding, omdat ablatie alleen bij irresectabele ziekte werd toegepast; de auteurs vonden het bewijs voor ablatie beperkt en vroegen om gerandomiseerde vergelijkingen met chirurgie, later beantwoord door COLLISION.',
        '<b>Design:</b> systematic review and meta-analysis of randomised trials and comparative observational studies with multivariable analysis or matching, comparing radiofrequency and microwave ablation with systemic chemotherapy and with partial hepatectomy for colorectal liver metastases; 48 studies included (2 randomised, 26 comparative observational), plus 13 guidelines appraised with AGREE II. <b>Results:</b> RFA plus systemic chemotherapy was superior to chemotherapy alone. Partial hepatectomy was superior to RFA alone, but not to RFA plus resection or to microwave ablation. RFA gave fewer complications than resection, microwave ablation did not. <b>Caveat:</b> residual confounding, because ablation was only used for unresectable disease; the authors judged the evidence for ablation limited and called for randomised comparisons with surgery, later answered by COLLISION.'),
    ('core', 'doi.org/10.1093/jnci/djx015'): (
        '<b>Opzet:</b> gerandomiseerde fase II-studie (EORTC 40004) bij 119 patiënten met irresectabele colorectale levermetastasen, die RFA (al of niet met resectie) plus systemische chemotherapie vergeleek met chemotherapie alleen; langetermijnanalyse bij een mediane follow-up van 9,7 jaar. <b>Resultaten:</b> betere totale overleving met RFA erbij (HR 0,58; 95% BI 0,38 tot 0,88; p=0,01), met 3-, 5- en 8-jaars overleving van 56,9%, 43,1% en 35,9% versus 55,2%, 30,3% en 8,9%; mediane overleving 45,6 tegen 40,5 maanden. De mediane progressievrije overleving van 16,8 tegen 9,9 maanden komt uit de eerste rapportage (Ann Oncol 2012). <b>Conclusie:</b> het gerandomiseerde bewijs waarop richtlijnen lokale ablatie bij irresectabele, lever-beperkte ziekte baseren; één fase 2-trial.',
        '<b>Design:</b> randomised phase II trial (EORTC 40004) in 119 patients with unresectable colorectal liver metastases comparing RFA (with or without resection) plus systemic chemotherapy versus chemotherapy alone; long-term analysis at a median follow-up of 9.7 years. <b>Results:</b> better overall survival with RFA added (HR 0.58; 95% CI 0.38 to 0.88; p=0.01), with 3-, 5- and 8-year survival of 56.9%, 43.1% and 35.9% versus 55.2%, 30.3% and 8.9%; median survival 45.6 versus 40.5 months. Median progression-free survival of 16.8 versus 9.9 months comes from the first report (Ann Oncol 2012). <b>Conclusion:</b> the randomised evidence on which guidelines base local ablation for unresectable, liver-limited disease; a single phase 2 trial.'),
    ('latest', 'doi.org/10.3389/fonc.2021.757167'): (
        '<b>Opzet:</b> retrospectieve analyse binnen een prospectieve multicenterstudie: 3D-kwantitatieve ablatiemarge na stereotactische microwave-ablatie van colorectale levermetastasen (65 tumoren bij 47 patiënten). <b>Resultaten:</b> 10 van 65 tumoren (15,4%) kregen binnen 1 jaar een recidief op de ablatieplaats. Een marge kleiner dan 1 mm over meer dan 23% van het tumoroppervlak was de belangrijkste voorspeller (OR 21,67; 95% BI 2,48 tot 165,21); ook de minimale ablatiemarge voorspelde recidief (OR 0,52; 95% BI 0,29 tot 0,95). <b>Betekenis:</b> onderstreept het belang van margebeoordeling tijdens de procedure; klein aantal tumoren.',
        '<b>Design:</b> retrospective analysis within a prospective multicentre study: 3D quantitative ablation margin after stereotactic microwave ablation of colorectal liver metastases (65 tumours in 47 patients). <b>Results:</b> 10 of 65 tumours (15.4%) developed ablation site recurrence within 1 year. A margin below 1 mm over more than 23% of the tumour surface was the main predictor (OR 21.67; 95% CI 2.48 to 165.21); the minimal ablation margin also predicted recurrence (OR 0.52; 95% CI 0.29 to 0.95). <b>Meaning:</b> underlines the importance of intraprocedural margin assessment; small number of tumours.'),
    ('latest', 'frontiersin.org/journals/surgery/articles/10.3389/fsurg.2026.1878151/full'): (
        '<b>Opzet:</b> retrospectief vergelijkend cohort van 98 patiënten met colorectale levermetastasen (2008 tot 2019): hepatectomie (31) tegen microwave-ablatie (67), met een analyse van 105 laesies naar risicolokalisatie (36 hoog-risico). <b>Resultaten:</b> resectie gaf een betere recidiefvrije en totale overleving. Laesies kleiner dan 3 cm werden ongeacht de lokalisatie volledig geableerd; boven 3 cm lukte volledige ablatie op risicolocaties minder vaak, en tumordiameter was een onafhankelijke risicofactor voor incomplete ablatie. <b>Kanttekening:</b> klein en niet gecorrigeerd voor verschillen tussen de groepen; het abstract geeft geen overlevingsgetallen.',
        '<b>Design:</b> retrospective comparative cohort of 98 patients with colorectal liver metastases (2008 to 2019): hepatectomy (31) versus microwave ablation (67), with an analysis of 105 lesions by high-risk location (36 high-risk). <b>Results:</b> resection gave better recurrence-free and overall survival. Lesions smaller than 3 cm were completely ablated regardless of location; above 3 cm complete ablation was achieved less often in high-risk locations, and tumour diameter was an independent risk factor for incomplete ablation. <b>Caveat:</b> small and not adjusted for differences between groups; the abstract gives no survival figures.'),
}
SCORE_FIX = {
    ('latest', 'doi.org/10.3389/fonc.2021.757167'): {'d': 'retro', 'n': 47, 'mc': 1, 'cmp': 0, 't': 'C'},
    ('latest', 'frontiersin.org/journals/surgery/articles/10.3389/fsurg.2026.1878151/full'): {'d': 'retro', 'n': 98, 'cmp': 1, 't': 'C'},
}
# n aanvullen waar het abstract het aantal patiënten letterlijk geeft (59 + 221; 316 + 332)
N_FIX = {('latest', 'doi.org/10.3390/cancers15174346'): 280, ('latest', 'doi.org/10.1016/j.clinre.2023.102182'): 648}
TOON_OUD = {'nl': 'met duidelijk minder complicaties.', 'en': 'with clearly fewer complications.'}
TOON_NIEUW = {'nl': 'met minder dan half zoveel bijwerkingen.', 'en': 'with fewer than half as many adverse events.'}

POP_BESTAAND = {
    'frontiersin.org/journals/surgery/articles/10.3389/fsurg.2026.1878151/full': {'geen': True, 'bewijs': ['A total of 98 patients with CRLM treated between July 2008 and February 2019 were retrospectively enrolled.'], 'door': DOOR},
}

# ------------------------------------------------------------------ besluiten voor gezien.json (nieuw.json en archief niveau B)
A = 'afgewezen'
BESLUITEN = {
    '10.3389/fsurg.2026.1878151': ('opgenomen', 'stond al op de pagina onder de frontiersin-link; abstract nu gelezen: samenvatting, bewijskracht en vergelijking (ablatie tegen chirurgie, ongecorrigeerd) aangevuld', 'nieuw'),
    '10.1245/s10434-026-20087-4': (A, 'dubbel: visual abstract van Hansen et al. (Ann Surg Oncol 2026), dat op de pagina staat', 'nieuw'),
    '10.1016/j.annonc.2026.05.009': (A, 'dubbel: congresabstract van LAVA-CRLM; de volledige publicatie (Lancet Reg Health Eur 2026) staat op de pagina', 'nieuw'),
    '10.1016/j.annonc.2026.05.185': ('uitgesteld', 'congresabstract (CIEMAR langetermijn) zonder abstracttekst in de bestanden; CIEMAR staat op de pagina (CVIR 2026); wacht op volledige publicatie', 'nieuw'),
    '10.1200/jco.2026.44.2_suppl.144': ('uitgesteld', 'congresabstract meta-analyse microwave tegen open resectie (21 studies, 4014 patiënten); auteurs noemen de bewijskwaliteit zeer laag en selectie waarschijnlijk; wacht op volledige publicatie', 'nieuw'),
    '10.5463/thesis.1910': (A, 'proefschrift; de onderliggende studies (COLLISION, AmCORE) staan op de pagina', 'nieuw'),
    '10.1007/s11547-026-02207-y': (A, 'buiten kaart: HCC (geleidingstechniek microwave), past bij hcc-ablatie', 'nieuw'),
    '10.1007/s44178-026-00314-4': (A, 'Chinese verenigingsrichtlijn over ablatie bij alle tumoren; abstract zonder concrete aanbeveling voor colorectale levermetastasen; internationale en Nederlandse richtlijnen staan op de pagina', 'nieuw'),
    '10.1016/j.jvir.2026.108697': (A, 'techniek: robotgeleide naaldplaatsing bij gemengde levertumoren, retrospectief; geen uitkomst per colorectale metastase', 'nieuw'),
    '10.1007/s00270-025-04342-x': (A, 'techniek: voorspelbaarheid ablatievolume 150 W (ex vivo en gemengde tumoren), geen oncologische uitkomst', 'nieuw'),
    '10.1007/s00270-026-04528-x': (A, 'reproduceerbaarheid margebeoordeling (67 patiënten), geen klinische uitkomst; marge-onderbouwing staat op de pagina (COVER-ALL, Delphi-consensus)', 'nieuw'),
    '10.1136/bmjopen-2026-119746': (A, 'protocol zonder resultaten; arteriële infusiechemotherapie, buiten kaart', 'nieuw'),
    '10.1016/j.hpb.2026.03.007': (A, 'enquête naar praktijkpatronen (CARe), geen patiëntuitkomsten', 'nieuw'),
    '10.1007/s11912-026-01807-1': (A, 'narratieve review (immunologie locoregionale therapie)', 'nieuw'),
    '10.1016/j.hoc.2026.05.008': (A, 'narratieve review', 'nieuw'),
    '10.1200/edbk-26-515562': (A, 'narratieve review (ASCO Educational Book); de geciteerde sleutelstudies staan op de pagina', 'nieuw'),
    '10.1007/s00270-026-04415-5': (A, 'case series pericholecystische ablatie, gemengde tumoren', 'nieuw'),
    '10.1007/s00270-026-04451-1': ('wacht_op_index', 'abstract ontbreekt; titel wijst op een commentaar', 'nieuw'),
    '10.1016/j.ijrobp.2026.01.012': (A, 'buiten IR: SABR bij oligometastasen van alle tumoren, geen vergelijking met ablatie', 'nieuw'),
    '10.1007/s44343-026-00065-z': (A, 'anesthesietechniek (leverbeweging per ventilatiemodus), 20 patiënten, geen oncologische uitkomst', 'nieuw'),
    '10.3390/cancers18182994': (A, 'hypothesevormend standpunt over verdwijnende metastasen, geen eigen data', 'nieuw'),
    '10.1007/s44343-025-00029-9': (A, 'simulatiestudie meetfouten marge, geen patiëntuitkomst', 'nieuw'),
    '10.1080/02656736.2026.2710713': (A, 'prognostische score (GAME) na ablatie, retrospectief; geen invloed op de kaarttekst', 'nieuw'),
    '10.1007/s00330-026-12725-y': (A, 'zwak bewijs: MR-geleide microwave bij 40 patiënten met gemengde tumoren', 'nieuw'),
    '10.3390/diagnostics16142239': (A, 'narratieve review', 'nieuw'),
    '10.1136/bmjcsurg-2026-000035': (A, 'IDEAL 0/1-haalbaarheid robotresectie met CBCT-ablatie, zeer klein', 'nieuw'),
    '10.1371/journal.pone.0322917': (A, 'zwak bewijs: 16 patiënten, overwegend HCC', 'nieuw'),
    '10.1016/j.clinre.2026.102851': (A, 'case report (SIRT als brug naar chirurgie)', 'nieuw'),
    '10.62347/clcn3399': (A, 'zwak bewijs: retrospectief, één centrum, conversiebehandeling met resectie of ablatie tegen voortgezette systemische therapie; selectie bij conversie, geen ablatie-specifieke vergelijking', 'nieuw'),
    '10.14366/usg.25264': (A, 'narratieve review HCC', 'nieuw'),
    '10.1007/s12029-026-01424-y': (A, 'buiten IR: prognostische factoren bij chirurgie', 'nieuw'),
    '10.1080/07853890.2025.2612393': (A, 'buiten kaart: longmetastasen (past bij long-ablatie)', 'nieuw'),
    '10.1016/j.jgo.2025.102840': (A, 'narratieve review (resectie bij ouderen)', 'nieuw'),
    '10.1007/s44343-026-00043-5': ('wacht_op_index', 'abstract ontbreekt; titel wijst op een opiniestuk', 'nieuw'),
    '10.3390/cancers18193169': (A, 'narratieve review', 'nieuw'),
    '10.3390/cancers18030489': (A, 'narratieve review (chirurgie)', 'nieuw'),
    '10.1148/radiol.260546': ('wacht_op_index', 'abstract ontbreekt; titel wijst op een editorial', 'nieuw'),
    '10.1016/j.ejrad.2026.112817': (A, 'narratieve review cryoablatie', 'nieuw'),
    '10.1016/j.ejrad.2026.112948': (A, 'buiten kaart: prostaat', 'nieuw'),
    '10.1148/rycan.250106': (A, 'buiten kaart: HCC', 'nieuw'),
    '10.1016/j.ctro.2026.101343': (A, 'buiten IR: consensus brachytherapie (ESTRO)', 'nieuw'),
    '10.2478/raon-2026-0030': (A, 'beleidsdocument (green paper), geen data', 'nieuw'),
    '10.1148/rycan.250501': (A, 'buiten kaart: longablatie', 'nieuw'),
    '10.1016/j.clon.2026.104077': ('wacht_op_index', 'abstract ontbreekt; titel wijst op een opiniestuk', 'nieuw'),
    '10.1055/a-2781-8926': (A, 'zwak bewijs: 21 patiënten', 'nieuw'),
    '10.1097/js9.0000000000004764': (A, 'voorspellingsmodel ablatiemarge bij gemengde levertumoren tot 3 cm; geen uitkomst per colorectale metastase', 'nieuw'),
    '10.1080/02656736.2026.2620731': (A, 'buiten kaart: HIPEC', 'nieuw'),
    '10.4274/dir.2026.264201': (A, 'buiten kaart: HCC na resectie', 'nieuw'),
    '10.21873/anticanres.18477': (A, 'narratieve review biomarkers bij chirurgie', 'nieuw'),
    '10.3389/fimmu.2026.1859114': (A, 'narratieve review immunotherapie', 'nieuw'),
    '10.1016/j.acra.2026.11.027': (A, 'techniek: automatische beeldregistratie, geen klinische uitkomst', 'nieuw'),
    '10.1016/j.hpb.2025.12.031': (A, 'zwak bewijs: 75 patiënten zonder vergelijkingsgroep', 'nieuw'),
    '10.1016/j.ejso.2026.111511': (A, 'buiten kaart: arteriële oxaliplatine-infusie', 'nieuw'),
    '10.1148/radiol.260355': ('wacht_op_index', 'abstract ontbreekt; titel wijst op een editorial', 'nieuw'),
    '10.1093/bjr/tqag260': (A, 'buiten kaart: longablatie', 'nieuw'),
    '10.65868/dmlf6346': (A, 'narratief overzicht (Zweeds)', 'nieuw'),
    '10.1200/op-26-00381': (A, 'populatiestudie lokale therapie (87% metastasectomie), geen ablatie-specifieke uitkomst', 'nieuw'),
    '10.2340/1651-226x.2026.45529': (A, 'buiten kaart: patiëntinformatie', 'nieuw'),
    '10.3760/cma.j.cn501113-20260524-00201': (A, 'narratief overzicht chirurgie (Chinees)', 'nieuw'),
    '10.1002/1878-0261.70337': (A, 'diermodel', 'nieuw'),
    '10.1186/s41747-026-00781-4': (A, 'buiten kaart: HCC', 'nieuw'),
    '10.64898/2026.08.03.26359612': (A, 'preprint, beeldregistratiemodel', 'nieuw'),
    '10.1186/s12957-026-04451-y': (A, 'narratieve review', 'nieuw'),
    '10.3390/bioengineering13040421': (A, 'simulatiestudie', 'nieuw'),
    '10.1016/j.jpha.2025.101488': (A, 'diermodel', 'nieuw'),
    '10.1371/journal.pone.0347625': (A, 'buiten kaart: gel-ethanolablatie, immunologie', 'nieuw'),
    '10.1186/s41747-026-00687-1': (A, 'diermodel', 'nieuw'),
    '10.1245/s10434-026-19483-7': (A, 'buiten IR: verschillen in chirurgische zorg', 'nieuw'),
    '10.2478/raon-2026-0011': (A, 'zwak bewijs: 88 patiënten, prognostische beeldmarkers', 'nieuw'),
    '10.1002/advs.202522918': (A, 'diermodel', 'nieuw'),
    '10.1007/s00384-025-05079-2': (A, 'radiomicsmodel, geen invloed op de kaarttekst', 'nieuw'),
    '10.7759/cureus.118571': (A, 'narratieve review', 'nieuw'),
    '10.3390/cancers18101584': (A, 'beeldoverzicht techniek', 'nieuw'),
    '10.1016/j.omton.2026.201383': (A, 'diermodel', 'nieuw'),
    '10.36303/sajs.04062': (A, 'case report', 'nieuw'),
    '10.1200/jco.2026.44.2_suppl.160': (A, 'buiten kaart: SIRT tegen trifluridine-tipiracil (crc-tare)', 'nieuw'),
    '10.21037/tgh-2026-0061': (A, 'buiten IR: leverschade na chemotherapie bij resectie', 'nieuw'),
    '10.1016/j.jcpo.2026.100818': (A, 'buiten IR: sociaaleconomische ongelijkheid in resectie', 'nieuw'),
    '10.7754/clin.lab.2025.251001': (A, 'buiten kaart: HCC', 'nieuw'),
    '10.1016/j.isci.2026.117406': (A, 'buiten kaart: longablatie bij NSCLC', 'nieuw'),
    '10.1007/s00595-026-03377-y': (A, 'buiten IR: KRAS en recidief na hepatectomie', 'nieuw'),
    '10.1245/s10434-026-19904-7': (A, 'buiten IR: chirurgische serie, ablatie alleen als salvage', 'nieuw'),
    '10.1097/as9.0000000000000677': (A, 'onbepaalde longnoduli bij lokale behandeling, geen ablatie-specifieke uitkomst', 'nieuw'),
    '10.1016/j.soc.2026.02.001': (A, 'narratieve review chirurgie', 'nieuw'),
    '10.1148/radiol.253143': (A, 'buiten kaart: LI-RADS bij HCC', 'nieuw'),
    '10.3390/cancers18142209': (A, 'technische notitie hypervasculaire tumoren', 'nieuw'),
    '10.3390/jcm15083171': (A, 'complicatieserie darmnabijheid, gemengde tumoren', 'nieuw'),
    '10.3390/diagnostics16111610': (A, 'simulatiestudie', 'nieuw'),
    '10.3389/fonc.2026.1728876': (A, 'zwak bewijs: kleine eenarmige studie microwave met fruquintinib en tislelizumab', 'nieuw'),
    '10.3390/cancers18132053': (A, 'buiten IR: opnameduur na leverchirurgie', 'nieuw'),
    '10.3389/fonc.2026.1963313': (A, 'radiomicsmodel (echo), geen invloed op de kaarttekst', 'nieuw'),
    '10.3389/fonc.2026.1726128': (A, 'narratieve review', 'nieuw'),
    '10.3390/cancers18071111': (A, 'narratieve review', 'nieuw'),
    '10.1016/j.transproceed.2026.08.006': (A, 'case report', 'nieuw'),
    '10.3389/fonc.2026.1932328': (A, 'case report', 'nieuw'),
    # archief niveau B (vergelijkend, grootste cohorten)
    '10.1016/j.ejso.2017.08.008': ('gezien_archief', 'recidief na resectie, 64 patiënten: gelijke mediane overleving (33,3 maanden), kortere progressievrije overleving na ablatie (4,3 tegen 10,2 maanden; p=0,002), minder complicaties; dezelfde boodschap met een grotere gematchte reeks op de pagina (Ikuta, Anticancer Res 2026)', 'archief'),
    '10.3389/fonc.2021.638165': ('gezien_archief', 'ongecorrigeerd, tot 3 cm, 200 patiënten: gelijke overleving (p=0,839), meer lokale progressie na percutane microwave (p=0,023), minder majeure complicaties; boodschap gedekt door COLLISION en gematchte cohorten op de pagina', 'archief'),
    '10.1245/s10434-026-20694-1': ('gezien_archief', 'ouderen met levergerichte therapie breed gedefinieerd (resectie, HAI, ablatie, radiotherapie, TACE, Y-90); geen ablatie-specifieke uitkomst', 'archief'),
    '10.1245/s10434-025-17486-4': ('gezien_archief', 'SEER-Medicare populatieniveau, curatieve levertherapie samen; ablatie niet apart', 'archief'),
    '10.14701/ahbps.2021.25.2.198': (A, 'zwak bewijs: 29 ablaties tegen 182 resecties, ongecorrigeerd', 'archief'),
    '10.1007/s12029-025-01200-4': ('gezien_archief', 'ongecorrigeerd retrospectief (303 patiënten, tot 5 metastasen tot 3 cm): vroeg recidief gelijk (6-maands RFS 65,81% tegen 66,23%), minder ernstige complicaties na ablatie; gedekt door COLLISION', 'archief'),
    '10.1002/wjs.12616': ('gezien_archief', 'retrospectief (220): bij KRAS-mutatie was ablatie naast resectie geassocieerd met kortere ziektevrije overleving (p=0,044); hypothesevormend, geen invloed op de tekst', 'archief'),
    '10.1016/j.gassur.2025.102176': ('gezien_archief', 'chirurgische microwave bij gemengde levertumoren (1416 patiënten); mediane overleving bij colorectale metastasen 3,9 jaar; geen vergelijking', 'archief'),
    '10.1007/s00270-025-04260-y': ('uitgesteld', 'AmCORE: geen bovengrens voor het aantal metastasen bij lokale behandeling; aantal patiënten ontbreekt in het abstract; kandidaat ter onderbouwing van crit (tot ongeveer 10 metastasen)', 'archief'),
    '10.1007/s00330-023-10270-6': ('gezien_archief', 'CT- tegen MR-geleide RFA (238 patiënten, retrospectief): lokaal recidief 20,1% tegen 4,6%; MR-geleiding geen gangbare praktijk, techniekvraag', 'archief'),
    '10.1177/10732748251324627': ('gezien_archief', 'prognostische score na ablatie (423 patiënten, retrospectief); geen invloed op de tekst', 'archief'),
}

TAKEN = [
    ('d4d9841012', 'getallen staan in het abstract met middenpunt als decimaalteken (0·69, 1·58, 28·9, p<0·0001) of in woorden (ten or fewer); HR 1,30 = 1·30'),
    ('c93e3ec885', '2,2 en 5,9 mm staan in het abstract met middenpunt (2·2 mm, 5·9 mm)'),
    ('655cfd0d6a', 'afrondingen van 1.029, 1.477, 1.976 en 2.121 uit het abstract'),
    ('618097df41', 'kosten staan in het abstract als 80\'964 en 110\'059'),
    ('d528980c7f', 'p-waarden staan in het abstract als P = .08 en P = .26'),
    ('9fcf445294', 'bron is Li et al., Int J Surg 2024 (latest, doi 10.1097/js9.0000000000001397); de herkenning mist achternamen van twee letters'),
    ('0783a527f5', 'samenvatting herschreven naar het abstract; HR 1,78, 1824 patiënten en de overige gepoolde getallen niet in het abstract te verifiëren (volledige tekst niet opgehaald) en verwijderd'),
    ('ce8dd9af39', 'progressievrije overleving 16,8 tegen 9,9 maanden staat letterlijk in het abstract van de eerste rapportage (Ruers, Ann Oncol 2012, doi 10.1093/annonc/mds053); samenvatting, vgl_res en vgl_sam schrijven het nu daaraan toe'),
    ('888d72123d', 'samenvatting herschreven naar het abstract; -2,4 mm tegen 0,0 mm niet in het abstract en verwijderd, 10 staat er als Ten'),
    ('60af251de5', 'bronvermelding toegevoegd: Odisio et al., Lancet Gastroenterol Hepatol 2025 (COVER-ALL, latest)'),
    ('e118777606', 'belastingprofiel ingevuld voor opname (Jensma et al., CVIR 2026), verdoving (Paolucci et al., JVIR 2026) en herhaalbaar (AmCORE, Cancers 2026); herstel zonder letterlijke bron leeg gelaten'),
]

BELASTING = {
    'opname': {'waarde': '1 nacht', 'toelichting': '"shorter median hospital stay (1 vs. 5 days)" na percutane tegen open ablatie (AmCORE 2010 tot 2025)', 'bron': 'https://doi.org/10.1007/s00270-026-04702-1'},
    'verdoving': {'waarde': 'narcose', 'toelichting': '"General anesthesia with complete neuromuscular blockade was delivered with breath holds or high-frequency jet ventilation" (stereotactische ablatie)', 'bron': 'https://doi.org/10.1016/j.jvir.2026.108855'},
    'herhaalbaar': {'waarde': 'ja', 'toelichting': '"With the option of repeat ablation, comparable local tumor control can be achieved."', 'bron': 'https://doi.org/10.3390/cancers18061017'},
}


def titel_index():
    t = {}
    for x in json.load(open('data/bronnen/nieuw.json'))['items']:
        if x.get('doi'):
            t[x['doi'].lower()] = (x.get('titel'), x.get('pmid'))
    for f in sorted(glob.glob('data/archief/screening/*.json')):
        d = json.load(open(f))
        items = d if isinstance(d, list) else d.get('items', d)
        if isinstance(items, dict):
            items = list(items.values())
        for x in items:
            if isinstance(x, dict) and x.get('doi'):
                t.setdefault(x['doi'].lower(), (x.get('titel'), x.get('pmid')))
    return t


def main():
    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    # 1. nieuwe publicaties
    for p in PUBS:
        key = norm(p['url'])
        for taal in ('nl', 'en'):
            alle = [r for k in ('guides', 'core', 'latest', 'ongoing') for r in c[taal][k]]
            if key in {norm(r[2]) for r in alle} or p['titel'].lower() in {r[0].lower().rstrip('.') for r in alle}:
                continue
            c[taal]['latest'].append([p['titel'], p['venue_' + taal], p['url'], p[taal], p['sk'], p['auteur'], p['score']])
            wijz.append(f'latest {taal} {p["doi"]}')
        if p.get('vgl_groep'):
            for taal in ('nl', 'en'):
                if key not in c[taal]['vgl_res']:
                    c[taal]['vgl_res'][key] = p['vgl_' + taal]
                    wijz.append(f'vgl_res {taal} {key}')
                if c[taal]['vgl_pop'].get(key) != p['vgl_groep']:
                    c[taal]['vgl_pop'][key] = p['vgl_groep']

    # 2. vgl_pop en vgl_res voor bestaande vergelijkende studies
    for key, groep in VGL_POP_NIEUW.items():
        for taal in ('nl', 'en'):
            if c[taal]['vgl_pop'].get(key) != groep:
                c[taal]['vgl_pop'][key] = groep
                wijz.append(f'vgl_pop {taal} {key}')
    for key, (tnl, ten) in list(VGL_RES_NIEUW.items()) + list(VGL_RES_KORT.items()):
        for taal, t in (('nl', tnl), ('en', ten)):
            if c[taal]['vgl_res'].get(key) != t:
                c[taal]['vgl_res'][key] = t
                wijz.append(f'vgl_res {taal} {key}')

    # 3. vgl_sam op kaartniveau (cureren)
    for taal in ('nl', 'en'):
        for paar, t in VGL_SAM[taal].items():
            if paar not in c[taal]['vgl_sam']:
                sys.exit(f'vgl_sam-paar ontbreekt: {paar}')
            if c[taal]['vgl_sam'][paar] != t:
                c[taal]['vgl_sam'][paar] = t
                wijz.append(f'vgl_sam {taal} {paar}')

    # 4. sterk.punten (cureren); bronnen en kort blijven
    for taal in ('nl', 'en'):
        if c[taal]['sterk']['punten'] != STERK[taal]:
            c[taal]['sterk']['punten'] = STERK[taal]
            wijz.append(f'sterk {taal}')

    # 5. results[1]: bronvermelding COVER-ALL
    for taal, oud, nieuw in (
            ('nl', '42% met colorectale levermetastasen);', '42% met colorectale levermetastasen; Odisio et al., Lancet Gastroenterol Hepatol 2025);'),
            ('en', '42% with colorectal liver metastases);', '42% with colorectal liver metastases; Odisio et al., Lancet Gastroenterol Hepatol 2025);')):
        for i, r in enumerate(c[taal]['results']):
            if 'COVER-ALL' in r and 'Odisio' not in r and oud in r:
                c[taal]['results'][i] = r.replace(oud, nieuw)
                wijz.append(f'results {taal} {i}')

    # 6. res_groepen
    REGEL = {'nl': {'m': 'Percutane ablatie: lokale-tumorprogressievrije overleving na 2 jaar, per tumor', 'g': '92,8%',
                    'b': 'Recentste periode, tegen 43,8% in de eerste; 556 patiënten, 2010 tot 2025 (AmCORE; Jensma et al., Cardiovasc Intervent Radiol 2026)'},
             'en': {'m': 'Percutaneous ablation: 2-year local tumour progression-free survival, per tumour', 'g': '92.8%',
                    'b': 'Most recent period, versus 43.8% in the first; 556 patients, 2010 to 2025 (AmCORE; Jensma et al., Cardiovasc Intervent Radiol 2026)'}}
    O_EXTRA = {'nl': ' Laparoscopische microwave bij een solitaire metastase kleiner dan 3 cm: 5-jaarsoverleving 51,5% tegen 56,7% (p=0,64; Akgun et al., J Am Coll Surg 2026).',
               'en': ' Laparoscopic microwave for a solitary metastasis smaller than 3 cm: 5-year survival 51.5% versus 56.7% (p=0.64; Akgun et al., J Am Coll Surg 2026).'}
    L_EXTRA = {'nl': ' Bij een recidief na eerdere resectie een slechtere lokale-progressievrije overleving na ablatie dan na herhaalde resectie (HR 4,54; p=0,004), bij gelijke totale overleving (Ikuta et al., Anticancer Res 2026).',
               'en': ' For recurrence after prior resection, worse local progression-free survival after ablation than after repeat resection (HR 4.54; p=0.004), with equal overall survival (Ikuta et al., Anticancer Res 2026).'}
    P_NIEUW = {'nl': '16,8 tegen 9,9 maanden (eerste rapportage van CLOCC; Ruers et al., Ann Oncol 2012).',
               'en': '16.8 versus 9.9 months (first report of CLOCC; Ruers et al., Ann Oncol 2012).'}
    for taal in ('nl', 'en'):
        groepen = {g['id']: g for g in c[taal]['res_groepen']}
        klein = groepen['klein']
        for i, r in enumerate(klein['regels']):
            if 'Puijk' in r.get('b', '') and 'AmCORE' in r.get('b', ''):
                klein['regels'][i] = REGEL[taal]
                wijz.append(f'res_groepen {taal} klein regel {i}')
        vs = klein['vgl_sam']['ablatie|chirurgie']
        if 'Akgun' not in vs['o']:
            vs['o'] = vs['o'].rstrip() + O_EXTRA[taal]
            wijz.append(f'res_groepen {taal} klein vgl_sam o')
        if 'Ikuta' not in vs['l']:
            vs['l'] = vs['l'].rstrip() + L_EXTRA[taal]
            wijz.append(f'res_groepen {taal} klein vgl_sam l')
        irr = groepen['irres']['vgl_sam']['ablatie+systemisch|systemisch']
        if irr.get('p') != P_NIEUW[taal]:
            irr['p'] = P_NIEUW[taal]
            wijz.append(f'res_groepen {taal} irres p')

    # 7. literatuursamenvattingen en bewijskracht
    for (lijst, key), (tnl, ten) in SAMENVATTING.items():
        for taal, t in (('nl', tnl), ('en', ten)):
            for r in c[taal][lijst]:
                if norm(r[2]) == key and r[3] != t:
                    r[3] = t
                    wijz.append(f'samenvatting {taal} {key}')
    for (lijst, key), sc in SCORE_FIX.items():
        for taal in ('nl', 'en'):
            for r in c[taal][lijst]:
                if norm(r[2]) == key:
                    while len(r) < 7:
                        r.append(None)
                    if r[6] != sc:
                        r[6] = sc
                        wijz.append(f'bewijskracht {taal} {key}')
    for (lijst, key), n in N_FIX.items():
        for taal in ('nl', 'en'):
            for r in c[taal][lijst]:
                if norm(r[2]) == key and isinstance(r[6] if len(r) > 6 else None, dict) and 'n' not in r[6]:
                    r[6]['n'] = n
                    wijz.append(f'n {taal} {key}')
    for taal in ('nl', 'en'):
        r = c[taal]['core'][0]
        if 'COLLISION' in r[0] and TOON_OUD[taal] in r[3]:
            r[3] = r[3].replace(TOON_OUD[taal], TOON_NIEUW[taal])
            wijz.append(f'toon {taal} core0')

    # controles
    for taal in ('nl', 'en'):
        for k in ('guides', 'core', 'latest', 'ongoing'):
            if len(c['nl'][k]) != len(c['en'][k]):
                sys.exit(f'lengte {k} nl/en verschilt')
    for x in [STERK['nl']]:
        for p in x:
            assert woorden(p) <= 45, (woorden(p), p)
    for t in VGL_SAM['nl'].values():
        assert woorden(t) <= 60, (woorden(t), t)
    for k, t in c['nl']['vgl_res'].items():
        assert woorden(t) <= 30, (woorden(t), k, t)
    alles = json.dumps(c, ensure_ascii=False)
    assert '\u2013' not in alles and '\u2014' not in alles, 'em/en-dash'

    d['bijgewerkt'] = DATUM
    with open('content.json', 'w') as f:
        json.dump(d, f, ensure_ascii=False, indent=1); f.write('\n')

    # vergelijkingen-correcties
    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        e = {'vs': p['vs'], 'reden': p['vs_reden'], 'door': DOOR}
        if vc['pubs'].get(norm(p['url']), {}).get('vs') != p['vs']:
            vc['pubs'][norm(p['url'])] = e
    for key, (vs, reden) in VGL_CORR.items():
        if vc['pubs'].get(key, {}).get('vs') != vs:
            vc['pubs'][key] = {'vs': vs, 'reden': reden, 'door': DOOR}
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')

    # populatie
    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm(p['url']), p['pop'])
    for key, pop in POP_BESTAAND.items():
        pc['pubs'].setdefault(key, pop)
    with open('pipeline/populatie-correcties.json', 'w') as f:
        json.dump(pc, f, ensure_ascii=False, indent=1); f.write('\n')

    # belasting
    b = json.load(open('pipeline/belasting.json'))
    for veld, w in BELASTING.items():
        if not (b['kaarten'][KAART].get(veld) or {}).get('waarde'):
            b['kaarten'][KAART][veld] = w
    with open('pipeline/belasting.json', 'w') as f:
        json.dump(b, f, ensure_ascii=False, indent=1); f.write('\n')

    # taken-afgehandeld
    ta = json.load(open('pipeline/taken-afgehandeld.json'))
    al = {x['id'] for x in ta}
    for tid, reden in TAKEN:
        if tid not in al:
            ta.append({'id': tid, 'datum': DATUM, 'reden': reden})
    with open('pipeline/taken-afgehandeld.json', 'w') as f:
        json.dump(ta, f, ensure_ascii=False, indent=1); f.write('\n')

    # gezien
    titels = titel_index()
    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g}
    nieuw = 0
    items = [(p['doi'], p['gezien'], p['reden'], p['bron']) for p in PUBS] + [(k, *v) for k, v in BESLUITEN.items()]
    for doi, besluit, reden, bron in items:
        if doi.lower() in al_doi:
            continue
        titel, pmid = titels.get(doi.lower(), (None, None))
        if not titel:
            sys.exit(f'titel niet gevonden: {doi}')
        e = {'doi': doi}
        if pmid:
            e['pmid'] = str(pmid)
        e.update({'titel': re.sub(r'\.$', '', titel), 'datum': DATUM, 'kaart': KAART, 'besluit': besluit, 'reden': reden, 'bron': bron})
        g.append(e)
        al_doi.add(doi.lower())
        nieuw += 1
    with open('pipeline/gezien.json', 'w') as f:
        json.dump(g, f, ensure_ascii=False, indent=1); f.write('\n')

    print('wijzigingen:', len(wijz))
    for w in wijz:
        print(' ', w)
    print('gezien nieuw:', nieuw, 'van', len(items))


if __name__ == '__main__':
    main()
