#!/usr/bin/env python3
"""Inhaalslag paginamodel: hcc-ablatie (2026-12-19), alle stappen plus nieuwe opzet (lay 2).
Herhaalbaar: zet velden op een vaste waarde. Alle getallen komen uit de abstracts in
data/bronnen/abstracts.json of data/archief/screening/JJJJ.json, of uit de opgehaalde
module van de Nederlandse richtlijn (minimaal invasieve chirurgie versus ablatie)."""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
DATUM = '2026-12-19'
KID = 'hcc-ablatie'


def laad(p):
    return json.load(open(P(p), encoding='utf-8'))


def sla(p, d):
    oud = open(P(p), encoding='utf-8').read()
    with open(P(p), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        if oud.endswith('\n'):
            f.write('\n')


def sl(u):
    return re.sub(r'^(https?://)?(www\.|dx\.)?', '', u.lower()).rstrip('/')


c = laad('content.json')
k = c['cards'][KID]
nl, en = k['nl'], k['en']

# ---------------- auteursvelden en richtlijnrij ----------------
AUTEUR = {'karger.com/lic/article/11/3/209/824965': 'Takayama et al.',
          'pubmed.ncbi.nlm.nih.gov/29503247': 'Vietti Violi et al.'}
for L in (nl, en):
    for lst in ('core', 'latest'):
        for r in L[lst]:
            a = AUTEUR.get(sl(r[2]))
            if a:
                while len(r) < 6:
                    r.append(None)
                r[5] = a

NLRL = 'https://richtlijnendatabase.nl/richtlijn/hepatocellulair_carcinoom_2023/startpagina_hepatocellulair_carcinoom_2023.html'
MODULE = 'https://richtlijnendatabase.nl/richtlijn/hepatocellulair_carcinoom_2023/chirurgische_interventie_hepatocellulair_2023/minimaal_invasieve_chirurgie_versus_ablatie_hepatocellulair_2023.html'
for L, tekst in ((nl, '<b>Bron:</b> de Nederlandse richtlijn Hepatocellulair carcinoom, module minimaal invasieve chirurgie versus ablatie (gepubliceerd 8 maart 2024). <b>Standpunt:</b> bij HCC tot 3 cm laat de literatuur vergelijkbare resultaten zien voor minimaal invasieve resectie en ablatie, bij zeer lage bewijskracht. Minimaal invasieve resectie kan de voorkeur hebben bij een gunstige ligging, zonder portale hypertensie of cirrose, bij behouden leverfunctie en relatief jonge leeftijd; volgens de werkgroep heeft ablatie een gunstiger complicatieprofiel met minder kosten. Bespreking in een MDO. <b>Betekenis:</b> nationale referentie voor de Nederlandse praktijk.'),
                 (en, '<b>Source:</b> the Dutch national guideline on hepatocellular carcinoma, module on minimally invasive surgery versus ablation (published 8 March 2024). <b>Position:</b> for HCC up to 3 cm the literature shows comparable results for minimally invasive resection and ablation, with very low certainty of evidence. Minimally invasive resection may be preferred with a favourable location, without portal hypertension or cirrhosis, with preserved liver function and at relatively young age; according to the working group ablation has a more favourable complication profile at lower cost. Discussion in a multidisciplinary team meeting. <b>Significance:</b> national reference for Dutch practice.')):
    for r in L['guides']:
        if r[2] == NLRL:
            r[3] = tekst
            r[4] = 202403

# ---------------- gl_kort ----------------
GL = {
 'https://www.journal-of-hepatology.eu/article/S0168-8278(25)02571-1/fulltext': (
   'Ablatie is de aanbevolen curatieve behandeling bij BCLC 0 en een optie bij BCLC A, naast resectie en transplantatie.',
   'Ablation is the recommended curative treatment in BCLC 0 and an option in BCLC A, alongside resection and transplantation.'),
 'https://easl.eu/publication/easl-clinical-practice-guidelines-management-of-hepatocellular-carcinoma/': (
   'Percutane ablatie is een curatieve behandeling bij vroeg HCC en heeft de voorkeur bij kleine tumoren die niet resectabel zijn.',
   'Percutaneous ablation is a curative treatment for early HCC and is preferred for small tumours that are not resectable.'),
 NLRL: (
   'Bij HCC tot 3 cm vergelijkbare resultaten van minimaal invasieve resectie en ablatie, bij zeer lage bewijskracht. Resectie kan de voorkeur hebben bij een gunstige ligging, zonder cirrose of portale hypertensie, bij behouden leverfunctie en jongere leeftijd; ablatie heeft volgens de werkgroep minder complicaties en kosten.',
   'For HCC up to 3 cm comparable results for minimally invasive resection and ablation, with very low certainty. Resection may be preferred with a favourable location, without cirrhosis or portal hypertension, with preserved liver function and younger age; according to the working group ablation has fewer complications and lower costs.'),
 'https://doi.org/10.1016/S1470-2045(26)00114-2': (
   'Percutane route waar mogelijk; een adequate ablatiemarge is het belangrijkste technische doel. Complexe ablaties door ervaren operateurs (meer dan 100 eerdere procedures), met gestructureerde training, multidisciplinaire bespreking en audit.',
   'Percutaneous route where possible; an adequate ablation margin is the principal technical goal. Complex ablations by experienced operators (more than 100 previous procedures), with structured training, multidisciplinary discussion and audit.'),
 'https://doi.org/10.1016/S1470-2045(26)00143-9': (
   'Beoordeel en documenteer de marge bij elke tumor, kwantitatief en driedimensionaal op contrast-CT of MRI, bij voorkeur tijdens de procedure met bevestigingssoftware; indeling A0, A1 of A2.',
   'Assess and document the margin for every tumour, quantitatively and in three dimensions on contrast CT or MRI, preferably during the procedure with confirmation software; categories A0, A1 or A2.'),
}
nl['gl_kort'] = {u: v[0] for u, v in GL.items()}
en['gl_kort'] = {u: v[1] for u, v in GL.items()}

# ---------------- kop, kernboodschap ----------------
nl['grade'] = 'Bewijs: gerandomiseerde trials tegenover resectie (SURF de grootste) en radiotherapie (STEREO); meta-analyses van gerandomiseerde trials tonen meer recidief na ablatie en konden non-inferioriteit voor overleving niet aantonen'
en['grade'] = 'Evidence: randomised trials versus resection (SURF the largest) and radiotherapy (STEREO); meta-analyses of randomised trials show more recurrence after ablation and could not demonstrate non-inferior survival'
nl['date'] = 'Herzien: 19 dec 2026 · v2.0'
en['date'] = 'Reviewed: 19 Dec 2026 · v2.0'
nl['lay'] = 2
en['lay'] = 2
nl['naam_kort'] = 'Ablatie'
en['naam_kort'] = 'Ablation'

nl['bl'] = ('Thermale ablatie (RFA of microwave) is een curatieve behandeling voor vroeg hepatocellulair carcinoom tot 3 cm, met een overleving die in de grootste gerandomiseerde trial niet significant verschilde van resectie.\n\n'
            'Dat bleek in de SURF-trial (Kawaguchi et al., J Clin Oncol 2025). Meta-analyses van alle gerandomiseerde trials tonen wel meer recidief na ablatie en konden non-inferioriteit voor overleving niet aantonen (Charbonneau et al., HPB 2024); gecorrigeerde cohorten wijzen op een langere overleving na resectie. Stereotactische radiotherapie was in de gerandomiseerde STEREO-trial non-inferieur aan RFA (Jung et al., J Clin Oncol 2026). Boven 3 cm neemt lokaal recidief toe.')
en['bl'] = ('Thermal ablation (RFA or microwave) is a curative treatment for early hepatocellular carcinoma up to 3 cm, with survival that did not differ significantly from resection in the largest randomised trial.\n\n'
            'This was shown in the SURF trial (Kawaguchi et al., J Clin Oncol 2025). Meta-analyses of all randomised trials do show more recurrence after ablation and could not demonstrate non-inferior survival (Charbonneau et al., HPB 2024); adjusted cohorts point to longer survival after resection. Stereotactic radiotherapy was non-inferior to RFA in the randomised STEREO trial (Jung et al., J Clin Oncol 2026). Above 3 cm local recurrence increases.')

# ---------------- crit, lim, alts ----------------
nl['crit'] = [
 'Vroeg HCC (BCLC 0/A): hoogstens drie tumoren van <b>≤3 cm</b> en een Child-Pugh-score tot 7, zoals in SURF (Takayama et al., Liver Cancer 2022).',
 'Het verschil met resectie is het kleinst bij tumoren <b>≤2 cm</b> (Lin et al., Eur J Surg Oncol 2026; Dai et al., Syst Rev 2026).',
 'Ablatie ligt meer voor de hand bij cirrose, portale hypertensie, beperkte leverfunctie of hogere leeftijd; bespreking in een MDO (NL-richtlijn 2024).']
en['crit'] = [
 'Early HCC (BCLC 0/A): up to three tumours of <b>≤3 cm</b> and a Child-Pugh score up to 7, as in SURF (Takayama et al., Liver Cancer 2022).',
 'The difference with resection is smallest for tumours <b>≤2 cm</b> (Lin et al., Eur J Surg Oncol 2026; Dai et al., Syst Rev 2026).',
 'Ablation is the more obvious choice with cirrhosis, portal hypertension, limited liver function or older age; discussion in a multidisciplinary team meeting (Dutch guideline 2024).']
nl['lim'] = [
 'Groter dan 3 cm: meer recidief; overweeg combinatie met TACE (Zaitoun et al., Int J Hyperthermia 2021) of resectie (Kariyama et al., J Liver Cancer 2023).',
 'Perivasculaire of subcapsulaire ligging: meer lokale tumorprogressie na RFA (Han et al., Eur Radiol 2023; Kim et al., J Vasc Interv Radiol 2025).',
 'Slechte zichtbaarheid of onbereikbare ligging: stereotactische radiotherapie is dan een alternatief (STEREO; Jung et al., J Clin Oncol 2026).']
en['lim'] = [
 'Larger than 3 cm: more recurrence; consider combination with TACE (Zaitoun et al., Int J Hyperthermia 2021) or resection (Kariyama et al., J Liver Cancer 2023).',
 'Perivascular or subcapsular location: more local tumour progression after RFA (Han et al., Eur Radiol 2023; Kim et al., J Vasc Interv Radiol 2025).',
 'Poor visibility or inaccessible location: stereotactic radiotherapy is then an alternative (STEREO; Jung et al., J Clin Oncol 2026).']
nl['alts'] = [
 ['Chirurgische resectie', 'Bij goede leverfunctie zonder cirrose of portale hypertensie, en bij grotere tumoren.'],
 ['Levertransplantatie', 'Behandelt ook de onderliggende cirrose, bij patiënten binnen de criteria.'],
 ['Stereotactische radiotherapie (SBRT)', 'Als ablatie technisch niet uitvoerbaar is.'],
 ['TACE', 'Samen met ablatie bij tumoren van 3 tot 5 cm, of bij meer uitgebreide ziekte.']]
en['alts'] = [
 ['Surgical resection', 'With good liver function without cirrhosis or portal hypertension, and for larger tumours.'],
 ['Liver transplantation', 'Also treats the underlying cirrhosis, in patients within the criteria.'],
 ['Stereotactic radiotherapy (SBRT)', 'When ablation is technically not feasible.'],
 ['TACE', 'Together with ablation for tumours of 3 to 5 cm, or for more extensive disease.']]

# ---------------- results (hooguit zes themaregels, geen vergelijkingen) ----------------
nl['results'] = [
 '<b>Veiligheid</b>: in een meta-analyse van 49 prospectieve studies (4149 patiënten, RFA of microwave) majeure complicaties bij <b>3,0%</b> (95% BI 2,50 tot 3,67) en procedure-gerelateerde sterfte binnen 90 dagen bij 1 van 4149 patiënten (Doppelt et al., Radiology 2026).',
 '<b>Ligging</b>: lokale tumorprogressie na 5 jaar <b>28,6% versus 12,9%</b> bij een perivasculaire tegen een niet-perivasculaire tumor (p<0,001; Kim et al., J Vasc Interv Radiol 2025); bij een peribiliaire ligging geen verschil (p=0,857; Cui et al., Insights into Imaging 2025).',
 '<b>No-touch RFA</b>: gepoolde lokale tumorprogressie <b>6%</b> (12 studies, 900 patiënten; Kim et al., Eur Radiol 2022); in een gerandomiseerde trial vaker een voldoende marge dan met conventionele RFA (95% versus 78,1%; Park et al., Liver Cancer 2021).',
 '<b>IRE bij een ligging ongeschikt voor thermale ablatie</b>: lokale-tumorprogressievrije overleving na 2 jaar <b>73,7%</b>, complicaties 10,7% (54 patiënten; Peddu et al., CVIR Oncology 2025).',
 '<b>Na downstaging</b> met TACE naar BCLC A: 5-jaarsoverleving na microwave <b>58,1%</b> versus 61,6% bij primair BCLC A (p=0,162; Yan et al., J Vasc Interv Radiol 2022).']
en['results'] = [
 '<b>Safety</b>: in a meta-analysis of 49 prospective studies (4149 patients, RFA or microwave) major complications in <b>3.0%</b> (95% CI 2.50 to 3.67) and procedure-related death within 90 days in 1 of 4149 patients (Doppelt et al., Radiology 2026).',
 '<b>Location</b>: local tumour progression at 5 years <b>28.6% versus 12.9%</b> for a perivascular versus a non-perivascular tumour (p<0.001; Kim et al., J Vasc Interv Radiol 2025); no difference for a peribiliary location (p=0.857; Cui et al., Insights into Imaging 2025).',
 '<b>No-touch RFA</b>: pooled local tumour progression <b>6%</b> (12 studies, 900 patients; Kim et al., Eur Radiol 2022); in a randomised trial a sufficient margin more often than with conventional RFA (95% versus 78.1%; Park et al., Liver Cancer 2021).',
 '<b>IRE for a location unsuitable for thermal ablation</b>: local tumour progression-free survival at 2 years <b>73.7%</b>, complications 10.7% (54 patients; Peddu et al., CVIR Oncology 2025).',
 '<b>After downstaging</b> with TACE to BCLC A: 5-year survival after microwave <b>58.1%</b> versus 61.6% in initial BCLC A (p=0.162; Yan et al., J Vasc Interv Radiol 2022).']

# ---------------- Kracht van IR ----------------
nl['sterk'] = {
 'punten': [
  '<b>Minder belastend</b>: ernstige bijwerkingen 0% tegen 3,3% na resectie (Kawaguchi et al., J Clin Oncol 2025), opname ruim 40% korter (Japan; Takayama et al., Liver Cancer 2022); in 11 RCT\'s majeure complicaties ruim vier keer minder (RR 0,22; Charbonneau et al., HPB 2024).',
  '<b>Lagere kosten</b>: in Amerikaanse Medicare-gegevens (gematcht) ongeveer een kwart van resectie voor de ingreep en minder dan de helft over 90 dagen (Charalel et al., Am J Roentgenol 2024); in Japan zorgkosten over drie jaar ruim 15% lager (Terashima et al., Hepatol Res 2022).',
  '<b class="kant">Kanttekening</b>: stereotactische radiotherapie is niet-invasief en vaker uitvoerbaar; in STEREO was RFA bij 20,2% van de patiënten technisch niet uitvoerbaar, SBRT bij 2,2% (Jung et al., J Clin Oncol 2026).'],
 'bronnen': [
  {'t': 'SURF (Kawaguchi et al., J Clin Oncol 2025)', 'u': 'https://doi.org/10.1200/JCO-24-02030'},
  {'t': 'SURF (Takayama et al., Liver Cancer 2022)', 'u': 'https://karger.com/lic/article/11/3/209/824965/'},
  {'t': 'Charbonneau et al., HPB 2024 (meta-analyse van RCT\'s)', 'u': 'https://doi.org/10.1016/j.hpb.2024.08.008'},
  {'t': 'Charalel et al., Am J Roentgenol 2024 (kosten, Medicare)', 'u': 'https://doi.org/10.2214/ajr.24.31272'},
  {'t': 'Terashima et al., Hepatol Res 2022 (kosten, Japan)', 'u': 'https://doi.org/10.1111/hepr.13756'},
  {'t': 'STEREO (Jung et al., J Clin Oncol 2026)', 'u': 'https://doi.org/10.1200/JCO-26-01003'}],
 'kort': [
  ['Minder ernstige bijwerkingen', '0% tegen 3,3% na resectie (SURF)'],
  ['Kortere opname', 'ruim 40% korter dan na resectie (SURF)'],
  ['Lagere kosten', 'over 90 dagen minder dan de helft van resectie (Medicare)']]}
en['sterk'] = {
 'punten': [
  '<b>Less burdensome</b>: serious adverse events 0% versus 3.3% after resection (Kawaguchi et al., J Clin Oncol 2025), hospital stay over 40% shorter (Japan; Takayama et al., Liver Cancer 2022); in 11 RCTs major complications over four times less frequent (RR 0.22; Charbonneau et al., HPB 2024).',
  '<b>Lower costs</b>: in US Medicare data (matched) about a quarter of resection for the procedure and less than half over 90 days (Charalel et al., Am J Roentgenol 2024); in Japan three-year healthcare costs over 15% lower (Terashima et al., Hepatol Res 2022).',
  '<b class="kant">Caveat</b>: stereotactic radiotherapy is non-invasive and more often feasible; in STEREO RFA was technically not feasible in 20.2% of patients, SBRT in 2.2% (Jung et al., J Clin Oncol 2026).'],
 'bronnen': [
  {'t': 'SURF (Kawaguchi et al., J Clin Oncol 2025)', 'u': 'https://doi.org/10.1200/JCO-24-02030'},
  {'t': 'SURF (Takayama et al., Liver Cancer 2022)', 'u': 'https://karger.com/lic/article/11/3/209/824965/'},
  {'t': 'Charbonneau et al., HPB 2024 (meta-analysis of RCTs)', 'u': 'https://doi.org/10.1016/j.hpb.2024.08.008'},
  {'t': 'Charalel et al., Am J Roentgenol 2024 (costs, Medicare)', 'u': 'https://doi.org/10.2214/ajr.24.31272'},
  {'t': 'Terashima et al., Hepatol Res 2022 (costs, Japan)', 'u': 'https://doi.org/10.1111/hepr.13756'},
  {'t': 'STEREO (Jung et al., J Clin Oncol 2026)', 'u': 'https://doi.org/10.1200/JCO-26-01003'}],
 'kort': [
  ['Fewer serious adverse events', '0% versus 3.3% after resection (SURF)'],
  ['Shorter stay', 'over 40% shorter than after resection (SURF)'],
  ['Lower costs', 'less than half of resection over 90 days (Medicare)']]}

# ---------------- Nederland, noot ----------------
nl['nl_regel'] = ('<b>In Nederland</b> De <a href="%s" target="_blank" rel="noopener">richtlijn hepatocellulair carcinoom (2024)</a> ziet bij HCC tot 3 cm vergelijkbare resultaten van ablatie en minimaal invasieve resectie, bij zeer lage bewijskracht; resectie kan de voorkeur hebben bij een gunstige ligging zonder cirrose of portale hypertensie, en ablatie geeft volgens de werkgroep minder complicaties en kosten.' % MODULE)
en['nl_regel'] = ('<b>In the Netherlands</b> The <a href="%s" target="_blank" rel="noopener">national guideline on hepatocellular carcinoma (2024)</a> sees comparable results for ablation and minimally invasive resection in HCC up to 3 cm, with very low certainty; resection may be preferred with a favourable location without cirrhosis or portal hypertension, and according to the working group ablation gives fewer complications and lower costs.' % MODULE)
nl['res_noot'] = 'SURF is de enige grote gerandomiseerde trial tegenover resectie, uit Japan, met ongeveer 65% tumoren tot 2 cm; het overlevingsvoordeel van resectie komt vooral uit niet-gerandomiseerde vergelijkingen. HCC recidiveert vaak elders in de lever, en een bewezen adjuvante behandeling ontbreekt.'
en['res_noot'] = 'SURF is the only large randomised trial versus resection, from Japan, with about 65% of tumours up to 2 cm; the survival advantage of resection comes mainly from non-randomised comparisons. HCC often recurs elsewhere in the liver, and a proven adjuvant treatment is lacking.'

# ---------------- pos ----------------
c['pos'][KID] = {
 'nl': {'g': 'Curatieve behandeling bij BCLC 0/A volgens BCLC (2026), EASL en AASLD; de Nederlandse richtlijn laat de keuze tussen ablatie en minimaal invasieve resectie afhangen van ligging, leverziekte en leeftijd.',
        'l': '',
        'v': 'Tegenover resectie bij HCC tot 3 cm (SURF, gerandomiseerd, 302 patiënten): 5-jaarsoverleving 70,4% na RFA tegen 74,6% (HR 0,96), ernstige bijwerkingen 0% tegen 3,3% (Kawaguchi et al., J Clin Oncol 2025), opname mediaan 10 tegen 17 dagen (Takayama et al., Liver Cancer 2022).'},
 'en': {'g': 'Curative treatment in BCLC 0/A according to BCLC (2026), EASL and AASLD; the Dutch guideline bases the choice between ablation and minimally invasive resection on location, liver disease and age.',
        'l': '',
        'v': 'Against resection in HCC up to 3 cm (SURF, randomised, 302 patients): 5-year survival 70.4% after RFA versus 74.6% (HR 0.96), serious adverse events 0% versus 3.3% (Kawaguchi et al., J Clin Oncol 2025), median hospital stay 10 versus 17 days (Takayama et al., Liver Cancer 2022).'}}

# ---------------- vergelijkingen: samenvatting (plat) ----------------
VS = {
 'ablatie|chirurgie': (
  'In SURF geen significant verschil in overleving met resectie (5 jaar 70,4% versus 74,6%), met minder ernstige bijwerkingen. Meta-analyses van RCT\'s tonen meer recidief en geen aangetoonde non-inferioriteit (Charbonneau et al., HPB 2024); gecorrigeerde cohorten wijzen op een langere overleving na resectie.',
  'In SURF no significant survival difference with resection (5 years 70.4% versus 74.6%), with fewer serious adverse events. Meta-analyses of RCTs show more recurrence and no demonstrated non-inferiority (Charbonneau et al., HPB 2024); adjusted cohorts point to longer survival after resection.'),
 'ablatie|radiotherapie': (
  'SBRT was non-inferieur aan RFA bij HCC tot 3 cm (STEREO) en gaf bij een klein recidief een betere lokale controle (Xi et al., J Clin Oncol 2024), zonder verschil in overleving. Niet-gerandomiseerde studies wijzen ook op minder lokaal recidief na radiotherapie.',
  'SBRT was non-inferior to RFA for HCC up to 3 cm (STEREO) and gave better local control in small recurrences (Xi et al., J Clin Oncol 2024), without a survival difference. Non-randomised studies also point to less local recurrence after radiotherapy.'),
 'mwa|rfa': (
  'Microwave gaf minder lokale tumorprogressie dan RFA met één naald in een RCT (16,4% versus 30,4%; Sugimoto et al., JHEP Rep 2024) en een meta-analyse, zonder verschil in overleving; multibipolaire RFA deed het in een gewogen cohort beter dan microwave.',
  'Microwave gave less local tumour progression than single-needle RFA in an RCT (16.4% versus 30.4%; Sugimoto et al., JHEP Rep 2024) and a meta-analysis, without a survival difference; multibipolar RFA did better than microwave in a weighted cohort.'),
 'cryo|rfa': (
  'Cryoablatie gaf in één RCT minder lokale tumorprogressie dan RFA, vooral boven 3 cm (Wang et al., Hepatology 2015); een RCT bij ouderen haalde het primaire eindpunt niet (Luo et al., Liver Int 2022).',
  'Cryoablation gave less local tumour progression than RFA in one RCT, especially above 3 cm (Wang et al., Hepatology 2015); an RCT in older patients did not meet its primary endpoint (Luo et al., Liver Int 2022).'),
 'ire|rfa': (
  'Bij een subcapsulair HCC minder lokale tumorprogressie na IRE dan na RFA (2 jaar 8,8% versus 21,1%; Wang et al., Acad Radiol 2025). Dit berust op één studie.',
  'In subcapsular HCC less local tumour progression after IRE than after RFA (2 years 8.8% versus 21.1%; Wang et al., Acad Radiol 2025). This rests on one study.'),
 'ablatie+tace|ablatie': (
  'TACE erbij verbeterde de overleving in RCT\'s bij tumoren tot 7 cm (Peng et al., J Clin Oncol 2013) en van 3 tot 5 cm (Zaitoun et al., Int J Hyperthermia 2021); bij HCC tot 3 cm is geen voordeel aangetoond (Li et al., Cancer Med 2021).',
  'Adding TACE improved survival in RCTs for tumours up to 7 cm (Peng et al., J Clin Oncol 2013) and of 3 to 5 cm (Zaitoun et al., Int J Hyperthermia 2021); no benefit has been shown for HCC up to 3 cm (Li et al., Cancer Med 2021).'),
 'ablatie+systemisch|ablatie': (
  'Adjuvant sorafenib verlengde de recidiefvrije overleving niet (STORM), en het aanvankelijke voordeel van atezolizumab met bevacizumab bleef niet behouden (IMbrave050; Yopp et al., J Hepatol 2026).',
  'Adjuvant sorafenib did not prolong recurrence-free survival (STORM), and the initial benefit of atezolizumab with bevacizumab was not sustained (IMbrave050; Yopp et al., J Hepatol 2026).'),
 'ablatie|tace': (
  'Bij een solitair HCC tot 3 cm een betere overleving na RFA dan na TACE in een gematcht cohort (Kim et al., Eur Radiol 2024); geen verschil als na TACE werd nabehandeld (Abdelmalak et al., Cancers 2024).',
  'In solitary HCC up to 3 cm better survival after RFA than after TACE in a matched cohort (Kim et al., Eur Radiol 2024); no difference when TACE was followed by further treatment (Abdelmalak et al., Cancers 2024).'),
}
nl['vgl_sam'] = {kk: v[0] for kk, v in VS.items()}
en['vgl_sam'] = {kk: v[1] for kk, v in VS.items()}

# ---------------- vergelijkingen per groep (objecten) ----------------
G = {}
G['klein', 'ablatie|chirurgie'] = ({
  'k': 'Overleving niet significant anders dan na resectie in de grootste RCT, met <span class="irplus">minder ernstige bijwerkingen</span>; meta-analyses en cohorten wijzen wel op meer recidief en een kortere overleving na ablatie.',
  'o': '5-jaarsoverleving 70,4% tegen 74,6% (HR 0,96; SURF; Kawaguchi et al., J Clin Oncol 2025) en 67,9% tegen 74,7% tegen laparoscopische resectie (p=0,451; Song et al., Br J Surg 2024). Meta-analyse van 11 RCT\'s: non-inferioriteit niet aangetoond (RR 0,92; 95% BI 0,85 tot 1,00; Charbonneau et al., HPB 2024); over RCT\'s vanaf 2010 betere overleving na resectie (HR 0,71; Patel et al., JAMA Netw Open 2024). Gecorrigeerde cohorten: hogere sterfte na ablatie (HR 2,04; Charalel et al., J Am Coll Radiol 2022), mediane overleving 60 tegen 93 maanden tegen laparoscopische resectie (Giuliante et al., JHEP Rep 2025); het verschil was het kleinst bij tumoren tot 2 cm (Lin et al., Eur J Surg Oncol 2026).',
  'l': 'Recidiefvrije overleving na 5 jaar in SURF 42,7% tegen 42,9%, maar over alle RCT\'s lager na ablatie (RR 0,80) met meer intrahepatisch recidief (RR 1,28; Charbonneau et al., HPB 2024); 3-jaars recidief 41,5% tegen 30,8% (Terashima et al., Hepatol Res 2022).',
  'b': '<span class="irplus">Ernstige bijwerkingen 0% tegen 3,3%</span> (Kawaguchi et al., J Clin Oncol 2025); majeure complicaties RR 0,22 (Charbonneau et al., HPB 2024); opname ruim 40% korter (Takayama et al., Liver Cancer 2022); kosten over 90 dagen minder dan de helft (Verenigde Staten; Charalel et al., Am J Roentgenol 2024).',
  'n': 'Vier RCT\'s, waarvan SURF (Japan) de grootste; het overlevingsvoordeel van resectie komt vooral uit niet-gerandomiseerde cohorten, met een zieker ablatiecohort (Yang et al., Int J Surg 2025; Giuliante et al., JHEP Rep 2025).'}, {
  'k': 'Survival not significantly different from resection in the largest RCT, with <span class="irplus">fewer serious adverse events</span>; meta-analyses and cohorts do point to more recurrence and shorter survival after ablation.',
  'o': '5-year survival 70.4% versus 74.6% (HR 0.96; SURF; Kawaguchi et al., J Clin Oncol 2025) and 67.9% versus 74.7% against laparoscopic resection (p=0.451; Song et al., Br J Surg 2024). Meta-analysis of 11 RCTs: non-inferiority not demonstrated (RR 0.92; 95% CI 0.85 to 1.00; Charbonneau et al., HPB 2024); across RCTs since 2010 better survival after resection (HR 0.71; Patel et al., JAMA Netw Open 2024). Adjusted cohorts: higher mortality after ablation (HR 2.04; Charalel et al., J Am Coll Radiol 2022), median survival 60 versus 93 months against laparoscopic resection (Giuliante et al., JHEP Rep 2025); the difference was smallest for tumours up to 2 cm (Lin et al., Eur J Surg Oncol 2026).',
  'l': 'Recurrence-free survival at 5 years in SURF 42.7% versus 42.9%, but across all RCTs lower after ablation (RR 0.80) with more intrahepatic recurrence (RR 1.28; Charbonneau et al., HPB 2024); 3-year recurrence 41.5% versus 30.8% (Terashima et al., Hepatol Res 2022).',
  'b': '<span class="irplus">Serious adverse events 0% versus 3.3%</span> (Kawaguchi et al., J Clin Oncol 2025); major complications RR 0.22 (Charbonneau et al., HPB 2024); hospital stay over 40% shorter (Takayama et al., Liver Cancer 2022); costs over 90 days less than half (United States; Charalel et al., Am J Roentgenol 2024).',
  'n': 'Four RCTs, of which SURF (Japan) is the largest; the survival advantage of resection comes mainly from non-randomised cohorts, with a sicker ablation cohort (Yang et al., Int J Surg 2025; Giuliante et al., JHEP Rep 2025).'})
G['klein', 'ablatie|radiotherapie'] = ({
  'k': 'SBRT was gerandomiseerd non-inferieur aan RFA; niet-gerandomiseerde studies wijzen op minder lokaal recidief na radiotherapie, bij gelijke of betere overleving na ablatie.',
  'l': 'Lokale progressievrije overleving na 2 jaar 89,7% na RFA tegen 92,0% na SBRT (STEREO; Jung et al., J Clin Oncol 2026). Meta-analyse van 12 niet-gerandomiseerde studies: minder lokaal recidief na radiotherapie (OR 0,36; Bae et al., Clin Mol Hepatol 2026); gewogen cohort aHR 0,30 (Hepatol Commun 2023). IRE tegen SBRT: lokaal recidief na 3 jaar 14,2% tegen 30,5% (Xu et al., JHEP Rep 2026).',
  'o': 'Na 2 jaar in beide armen boven 94% (Jung et al., J Clin Oncol 2026); geen verschil in de meta-analyse (HR 1,24; p=0,291; Bae et al., Clin Mol Hepatol 2026); in het gewogen cohort hogere sterfte na SBRT (aHR 2,04), mogelijk door restconfounding (Hepatol Commun 2023).',
  'b': '<span class="irplus">Minder leverfunctieverlies na 3 maanden na ablatie</span> (aOR 2,31 voor SBRT; Hepatol Commun 2023); ernstige toxiciteit niet verschillend (Bae et al., Clin Mol Hepatol 2026). RFA was in STEREO bij 20,2% technisch niet uitvoerbaar, SBRT bij 2,2%.',
  'n': 'Eén fase 3-RCT bij niet-resectabele tumoren van 1 tot 3 cm; de overige vergelijkingen zijn niet gerandomiseerd.'}, {
  'k': 'SBRT was non-inferior to RFA in a randomised trial; non-randomised studies point to less local recurrence after radiotherapy, with equal or better survival after ablation.',
  'l': 'Local progression-free survival at 2 years 89.7% after RFA versus 92.0% after SBRT (STEREO; Jung et al., J Clin Oncol 2026). Meta-analysis of 12 non-randomised studies: less local recurrence after radiotherapy (OR 0.36; Bae et al., Clin Mol Hepatol 2026); weighted cohort aHR 0.30 (Hepatol Commun 2023). IRE versus SBRT: local recurrence at 3 years 14.2% versus 30.5% (Xu et al., JHEP Rep 2026).',
  'o': 'At 2 years above 94% in both arms (Jung et al., J Clin Oncol 2026); no difference in the meta-analysis (HR 1.24; p=0.291; Bae et al., Clin Mol Hepatol 2026); in the weighted cohort higher mortality after SBRT (aHR 2.04), possibly due to residual confounding (Hepatol Commun 2023).',
  'b': '<span class="irplus">Less loss of liver function at 3 months after ablation</span> (aOR 2.31 for SBRT; Hepatol Commun 2023); severe toxicity not different (Bae et al., Clin Mol Hepatol 2026). In STEREO RFA was technically not feasible in 20.2%, SBRT in 2.2%.',
  'n': 'One phase 3 RCT in unresectable tumours of 1 to 3 cm; the other comparisons are not randomised.'})
G['klein', 'ablatie+systemisch|ablatie'] = ({
  'k': 'Geen bewezen adjuvante behandeling na ablatie: sorafenib en atezolizumab met bevacizumab verlengden de recidiefvrije overleving niet blijvend.',
  'p': 'Recidiefvrije overleving mediaan 33,3 maanden met sorafenib tegen 33,7 met placebo (HR 0,940; STORM; Bruix et al., Lancet Oncol 2015); atezolizumab plus bevacizumab na langere follow-up HR 0,90 (95% BI 0,72 tot 1,12; IMbrave050; Yopp et al., J Hepatol 2026).',
  'o': 'IMbrave050: nog onvolwassen (HR 1,26; Yopp et al., J Hepatol 2026).',
  'b': 'Graad 3 of 4 hand-voetsyndroom bij 28% met sorafenib (Bruix et al., Lancet Oncol 2015).',
  'n': 'Twee fase 3-RCT\'s na resectie of ablatie; in STORM hadden 900 van de 1114 patiënten een resectie.'}, {
  'k': 'No proven adjuvant treatment after ablation: sorafenib and atezolizumab with bevacizumab did not lastingly prolong recurrence-free survival.',
  'p': 'Median recurrence-free survival 33.3 months with sorafenib versus 33.7 with placebo (HR 0.940; STORM; Bruix et al., Lancet Oncol 2015); atezolizumab plus bevacizumab after longer follow-up HR 0.90 (95% CI 0.72 to 1.12; IMbrave050; Yopp et al., J Hepatol 2026).',
  'o': 'IMbrave050: still immature (HR 1.26; Yopp et al., J Hepatol 2026).',
  'b': 'Grade 3 or 4 hand-foot skin reaction in 28% with sorafenib (Bruix et al., Lancet Oncol 2015).',
  'n': 'Two phase 3 RCTs after resection or ablation; in STORM 900 of 1114 patients had a resection.'})
G['klein', 'ablatie|tace'] = ({
  'k': 'Ablatie als eerste behandeling gaf bij een solitair HCC tot 3 cm een betere overleving dan TACE in een groot gematcht cohort; een tweede cohort vond geen verschil als na TACE werd nabehandeld.',
  'o': '5- en 10-jaarsoverleving 81% en 61% na RFA tegen 77% en 51% na TACE (p=0,021; Kim et al., Eur Radiol 2024); geen verschil in een Australisch cohort (p=0,652; Abdelmalak et al., Cancers 2024).',
  'l': 'Volledige respons na de eerste behandeling 74% tegen 56% (Abdelmalak et al., Cancers 2024).',
  'n': 'Twee gematchte retrospectieve cohorten; geen RCT.'}, {
  'k': 'Ablation as first treatment gave better survival than TACE in solitary HCC up to 3 cm in a large matched cohort; a second cohort found no difference when TACE was followed by further treatment.',
  'o': '5- and 10-year survival 81% and 61% after RFA versus 77% and 51% after TACE (p=0.021; Kim et al., Eur Radiol 2024); no difference in an Australian cohort (p=0.652; Abdelmalak et al., Cancers 2024).',
  'l': 'Complete response after the first treatment 74% versus 56% (Abdelmalak et al., Cancers 2024).',
  'n': 'Two matched retrospective cohorts; no RCT.'})
G['groot', 'ablatie+tace|ablatie'] = ({
  'k': 'TACE erbij gaf in RCT\'s bij grotere tumoren een <span class="irplus">langere overleving</span>; bij HCC tot 3 cm is geen voordeel aangetoond.',
  'o': '4-jaarsoverleving 61,8% tegen 45,0% (HR 0,525; p=0,002) bij HCC tot 7 cm (Peng et al., J Clin Oncol 2013); 3-jaarsoverleving 69,6% tegen 54,3% met microwave alleen bij 3 tot 5 cm (p=0,02; Zaitoun et al., Int J Hyperthermia 2021); netwerkmeta-analyse van RCT\'s HR 0,52 (Kim et al., Clin Mol Hepatol 2023). Meta-analyse van 36 studies: 5-jaarsoverleving OR 1,90, geen verschil bij HCC tot 3 cm (Li et al., Cancer Med 2021).',
  'p': 'Recidiefvrije overleving HR 0,575 (Peng et al., J Clin Oncol 2013); recidief na 12 maanden 22,47% tegen 51,1% (Zaitoun et al., Int J Hyperthermia 2021).',
  'b': 'Geen toename van toxiciteit (Li et al., Cancer Med 2021); geen behandelgerelateerde sterfte (Peng et al., J Clin Oncol 2013).',
  'n': 'Twee RCT\'s met verschillende populaties; Peng includeerde tumoren tot 7 cm in één centrum.'}, {
  'k': 'Adding TACE gave <span class="irplus">longer survival</span> in RCTs for larger tumours; no benefit has been shown for HCC up to 3 cm.',
  'o': '4-year survival 61.8% versus 45.0% (HR 0.525; p=0.002) for HCC up to 7 cm (Peng et al., J Clin Oncol 2013); 3-year survival 69.6% versus 54.3% with microwave alone for 3 to 5 cm (p=0.02; Zaitoun et al., Int J Hyperthermia 2021); network meta-analysis of RCTs HR 0.52 (Kim et al., Clin Mol Hepatol 2023). Meta-analysis of 36 studies: 5-year survival OR 1.90, no difference for HCC up to 3 cm (Li et al., Cancer Med 2021).',
  'p': 'Recurrence-free survival HR 0.575 (Peng et al., J Clin Oncol 2013); recurrence at 12 months 22.47% versus 51.1% (Zaitoun et al., Int J Hyperthermia 2021).',
  'b': 'No increase in toxicity (Li et al., Cancer Med 2021); no treatment-related deaths (Peng et al., J Clin Oncol 2013).',
  'n': 'Two RCTs with different populations; Peng included tumours up to 7 cm at a single centre.'})
G['recidief', 'ablatie|chirurgie'] = ({
  'k': 'Bij een recidief geen significant verschil in overleving met resectie in een RCT en een meta-analyse, met <span class="irplus">minder complicaties</span>; wel meer nieuw recidief.',
  'o': '5-jaarsoverleving 69% met TACE plus RFA tegen 76% na resectie (HR 1,34; p=0,26; Zhang et al., Radiology 2025); RFA tegen herhaalde resectie HR 1,15 (p=0,094; Yeow et al., World J Surg 2022). Een bredere meta-analyse (18 studies) vond wel een betere overleving na resectie (HR 0,81; Yang et al., Int J Hyperthermia 2021).',
  'l': 'Meer recidief na RFA (HR 1,30; Yeow et al., World J Surg 2022).',
  'b': '<span class="irplus">Complicaties 24% tegen 41%</span> (p=0,01; Zhang et al., Radiology 2025); majeure complicaties OR 0,34 en een kortere opname (Yeow et al., World J Surg 2022).',
  'n': 'Eén RCT (laat recidief, TACE plus RFA); de meta-analyses combineren gerandomiseerde en niet-gerandomiseerde studies.'}, {
  'k': 'In recurrence no significant survival difference with resection in an RCT and a meta-analysis, with <span class="irplus">fewer complications</span>; but more new recurrence.',
  'o': '5-year survival 69% with TACE plus RFA versus 76% after resection (HR 1.34; p=0.26; Zhang et al., Radiology 2025); RFA versus repeat resection HR 1.15 (p=0.094; Yeow et al., World J Surg 2022). A broader meta-analysis (18 studies) did find better survival after resection (HR 0.81; Yang et al., Int J Hyperthermia 2021).',
  'l': 'More recurrence after RFA (HR 1.30; Yeow et al., World J Surg 2022).',
  'b': '<span class="irplus">Complications 24% versus 41%</span> (p=0.01; Zhang et al., Radiology 2025); major complications OR 0.34 and a shorter hospital stay (Yeow et al., World J Surg 2022).',
  'n': 'One RCT (late recurrence, TACE plus RFA); the meta-analyses combine randomised and non-randomised studies.'})
G['recidief', 'ablatie|radiotherapie'] = ({
  'k': 'Bij een klein recidief gaf radiotherapie in twee RCT\'s een betere of niet-inferieure lokale controle tegenover RFA, zonder verschil in overleving.',
  'l': 'Lokale progressievrije overleving na 2 jaar 75,8% na RFA tegen 92,7% na SBRT (HR 0,45; p=0,014; Xi et al., J Clin Oncol 2024) en 83,2% tegen 92,8% na protonentherapie (intention-to-treat; Kim et al., J Hepatol 2021).',
  'o': '2-jaarsoverleving 93,9% tegen 97,6% (HR 0,91; p=0,830; Xi et al., J Clin Oncol 2024).',
  'b': 'Bijwerkingen vergelijkbaar (Xi et al., J Clin Oncol 2024); in de protonentrial stapten 19 van de 72 patiënten in de RFA-arm over naar protonentherapie (Kim et al., J Hepatol 2021).',
  'n': 'Twee RCT\'s bij een recidief tot 5 cm of kleiner dan 3 cm; de protonentrial was opgezet voor non-inferioriteit.'}, {
  'k': 'In small recurrences radiotherapy gave better or non-inferior local control compared with RFA in two RCTs, without a survival difference.',
  'l': 'Local progression-free survival at 2 years 75.8% after RFA versus 92.7% after SBRT (HR 0.45; p=0.014; Xi et al., J Clin Oncol 2024) and 83.2% versus 92.8% after proton therapy (intention-to-treat; Kim et al., J Hepatol 2021).',
  'o': '2-year survival 93.9% versus 97.6% (HR 0.91; p=0.830; Xi et al., J Clin Oncol 2024).',
  'b': 'Adverse events comparable (Xi et al., J Clin Oncol 2024); in the proton trial 19 of 72 patients in the RFA arm crossed over to proton therapy (Kim et al., J Hepatol 2021).',
  'n': 'Two RCTs in recurrence up to 5 cm or smaller than 3 cm; the proton trial was designed for non-inferiority.'})
G['alg', 'mwa|rfa'] = ({
  'k': 'Microwave gaf minder lokale tumorprogressie dan RFA met één naald in een RCT en een meta-analyse, zonder verschil in overleving; multibipolaire RFA deed het in een gewogen cohort juist beter.',
  'l': 'Lokale tumorprogressie na 2 jaar 16,4% tegen 30,4% van de laesies (RR 0,54; p=0,007; Sugimoto et al., JHEP Rep 2024); in de eerdere RCT 6% tegen 12% (p=0,27; Vietti Violi et al., Lancet Gastroenterol Hepatol 2018). Meta-analyse van 38 studies: RR 0,67 (Ortiz et al., Cureus 2026). Multibipolaire RFA tegen microwave: 11,4% tegen 25,2% (Bahloul et al., World J Gastroenterol 2026).',
  'o': 'Geen verschil in overleving (Sugimoto et al., JHEP Rep 2024; Yu et al., Abdom Radiol 2021).',
  'b': 'Complicaties niet verschillend in de meta-analyses (Ortiz et al., Cureus 2026); in het DeGIR-register vaker na microwave (4,0% tegen 0,9%; Zensen et al., Eur Radiol 2023).',
  'n': 'Twee RCT\'s met een verschillende uitkomst; RFA met één naald is niet de multibipolaire techniek.'}, {
  'k': 'Microwave gave less local tumour progression than single-needle RFA in an RCT and a meta-analysis, without a survival difference; multibipolar RFA did better in a weighted cohort.',
  'l': 'Local tumour progression at 2 years 16.4% versus 30.4% of lesions (RR 0.54; p=0.007; Sugimoto et al., JHEP Rep 2024); in the earlier RCT 6% versus 12% (p=0.27; Vietti Violi et al., Lancet Gastroenterol Hepatol 2018). Meta-analysis of 38 studies: RR 0.67 (Ortiz et al., Cureus 2026). Multibipolar RFA versus microwave: 11.4% versus 25.2% (Bahloul et al., World J Gastroenterol 2026).',
  'o': 'No survival difference (Sugimoto et al., JHEP Rep 2024; Yu et al., Abdom Radiol 2021).',
  'b': 'Complications not different in the meta-analyses (Ortiz et al., Cureus 2026); in the DeGIR registry more frequent after microwave (4.0% versus 0.9%; Zensen et al., Eur Radiol 2023).',
  'n': 'Two RCTs with different outcomes; single-needle RFA is not the multibipolar technique.'})
G['alg', 'cryo|rfa'] = ({
  'k': 'Cryoablatie gaf in één RCT minder lokale tumorprogressie dan RFA, vooral boven 3 cm; een tweede RCT bij ouderen haalde het primaire eindpunt niet.',
  'l': 'Na 3 jaar 7% tegen 11% (p=0,043), boven 3 cm 7,7% tegen 18,2% (Wang et al., Hepatology 2015); bij 70 jaar of ouder 17% tegen 18% (p=0,735; Luo et al., Liver Int 2022).',
  'o': '5-jaarsoverleving 40% tegen 38% (p=0,747; Wang et al., Hepatology 2015).',
  'b': 'Majeure complicaties 3,9% tegen 3,3% (Wang et al., Hepatology 2015).',
  'n': 'Twee RCT\'s; cryoablatie is bij HCC in de praktijk geen gangbare eerste keus.'}, {
  'k': 'Cryoablation gave less local tumour progression than RFA in one RCT, especially above 3 cm; a second RCT in older patients did not meet its primary endpoint.',
  'l': 'At 3 years 7% versus 11% (p=0.043), above 3 cm 7.7% versus 18.2% (Wang et al., Hepatology 2015); at 70 years or older 17% versus 18% (p=0.735; Luo et al., Liver Int 2022).',
  'o': '5-year survival 40% versus 38% (p=0.747; Wang et al., Hepatology 2015).',
  'b': 'Major complications 3.9% versus 3.3% (Wang et al., Hepatology 2015).',
  'n': 'Two RCTs; cryoablation is not a common first choice for HCC in practice.'})
G['alg', 'ire|rfa'] = ({
  'k': 'IRE gaf bij een subcapsulair HCC minder lokale tumorprogressie dan RFA in een gewogen cohort. Dit berust op één studie.',
  'l': 'Na 2 jaar 8,8% tegen 21,1% (p=0,008; Wang et al., Acad Radiol 2025).',
  'o': '2-jaarsoverleving 100% tegen 99,1% (Wang et al., Acad Radiol 2025).',
  'b': 'Complicaties 6,3% tegen 9,8%, opnameduur gelijk (Wang et al., Acad Radiol 2025).',
  'n': 'Eén retrospectieve studie, mediane follow-up 22 maanden.'}, {
  'k': 'IRE gave less local tumour progression than RFA in subcapsular HCC in a weighted cohort. This rests on one study.',
  'l': 'At 2 years 8.8% versus 21.1% (p=0.008; Wang et al., Acad Radiol 2025).',
  'o': '2-year survival 100% versus 99.1% (Wang et al., Acad Radiol 2025).',
  'b': 'Complications 6.3% versus 9.8%, same length of stay (Wang et al., Acad Radiol 2025).',
  'n': 'One retrospective study, median follow-up 22 months.'})

REGELS = {
 'klein': ([
   {'m': '5-jaarsoverleving na RFA', 'g': '70,4%', 'b': 'Na resectie 74,6%; gerandomiseerd, 302 patiënten (SURF; Kawaguchi et al., J Clin Oncol 2025)'},
   {'m': '5-jaars recidiefvrije overleving', 'g': '42,7%', 'b': 'Na resectie 42,9% (SURF; Kawaguchi et al., J Clin Oncol 2025)'},
   {'m': 'Ernstige bijwerkingen', 'g': '0%', 'b': 'Na resectie 3,3% (SURF; Kawaguchi et al., J Clin Oncol 2025)'},
   {'m': 'Lokale progressievrije overleving na 2 jaar', 'g': '89,7%', 'b': 'Na SBRT 92,0%; gerandomiseerd (STEREO; Jung et al., J Clin Oncol 2026)'}], [
   {'m': '5-year survival after RFA', 'g': '70.4%', 'b': 'After resection 74.6%; randomised, 302 patients (SURF; Kawaguchi et al., J Clin Oncol 2025)'},
   {'m': '5-year recurrence-free survival', 'g': '42.7%', 'b': 'After resection 42.9% (SURF; Kawaguchi et al., J Clin Oncol 2025)'},
   {'m': 'Serious adverse events', 'g': '0%', 'b': 'After resection 3.3% (SURF; Kawaguchi et al., J Clin Oncol 2025)'},
   {'m': 'Local progression-free survival at 2 years', 'g': '89.7%', 'b': 'After SBRT 92.0%; randomised (STEREO; Jung et al., J Clin Oncol 2026)'}]),
 'groot': ([
   {'m': '3-jaarsoverleving met cTACE plus microwave', 'g': '69,6%', 'b': 'Tegen 54,3% met microwave alleen; gerandomiseerd, HCC van 3 tot 5 cm (Zaitoun et al., Int J Hyperthermia 2021)'},
   {'m': 'Lokale tumorprogressie boven 3 cm, cryoablatie', 'g': '7,7%', 'b': 'Tegen 18,2% na RFA; gerandomiseerd (Wang et al., Hepatology 2015)'},
   {'m': 'Recidiefvrije overleving bij 3 tot 5 cm', 'g': '2,0 jaar', 'b': 'Tegen 3,6 jaar na resectie, totale overleving niet verschillend; gematcht (Kariyama et al., J Liver Cancer 2023)'}], [
   {'m': '3-year survival with cTACE plus microwave', 'g': '69.6%', 'b': 'Versus 54.3% with microwave alone; randomised, HCC of 3 to 5 cm (Zaitoun et al., Int J Hyperthermia 2021)'},
   {'m': 'Local tumour progression above 3 cm, cryoablation', 'g': '7.7%', 'b': 'Versus 18.2% after RFA; randomised (Wang et al., Hepatology 2015)'},
   {'m': 'Recurrence-free survival at 3 to 5 cm', 'g': '2.0 years', 'b': 'Versus 3.6 years after resection, overall survival not different; matched (Kariyama et al., J Liver Cancer 2023)'}]),
 'recidief': ([
   {'m': 'Lokale progressievrije overleving na 2 jaar (RFA)', 'g': '75,8%', 'b': 'Tegen 92,7% na SBRT; gerandomiseerd, recidief tot 5 cm (Xi et al., J Clin Oncol 2024)'},
   {'m': '5-jaarsoverleving met TACE plus RFA', 'g': '69%', 'b': 'Tegen 76% na resectie; gerandomiseerd, laat recidief (Zhang et al., Radiology 2025)'}], [
   {'m': 'Local progression-free survival at 2 years (RFA)', 'g': '75.8%', 'b': 'Versus 92.7% after SBRT; randomised, recurrence up to 5 cm (Xi et al., J Clin Oncol 2024)'},
   {'m': '5-year survival with TACE plus RFA', 'g': '69%', 'b': 'Versus 76% after resection; randomised, late recurrence (Zhang et al., Radiology 2025)'}]),
 'alg': ([
   {'m': 'Majeure complicaties', 'g': '3,0%', 'b': 'Meta-analyse van 49 prospectieve studies, 4149 patiënten (Doppelt et al., Radiology 2026)'},
   {'m': 'Procedure-gerelateerde sterfte binnen 90 dagen', 'g': '1 van 4149', 'b': 'Doppelt et al., Radiology 2026'},
   {'m': 'Lokale tumorprogressie na 5 jaar, perivasculair', 'g': '28,6%', 'b': 'Tegen 12,9% niet-perivasculair, gewogen (Kim et al., J Vasc Interv Radiol 2025)'},
   {'m': 'No-touch RFA: lokale tumorprogressie', 'g': '6%', 'b': '12 studies, 900 patiënten (Kim et al., Eur Radiol 2022)'}], [
   {'m': 'Major complications', 'g': '3.0%', 'b': 'Meta-analysis of 49 prospective studies, 4149 patients (Doppelt et al., Radiology 2026)'},
   {'m': 'Procedure-related death within 90 days', 'g': '1 of 4149', 'b': 'Doppelt et al., Radiology 2026'},
   {'m': 'Local tumour progression at 5 years, perivascular', 'g': '28.6%', 'b': 'Versus 12.9% non-perivascular, weighted (Kim et al., J Vasc Interv Radiol 2025)'},
   {'m': 'No-touch RFA: local tumour progression', 'g': '6%', 'b': '12 studies, 900 patients (Kim et al., Eur Radiol 2022)'}]),
}
TITEL = {'klein': ('Vroeg HCC tot 3 cm', 'Early HCC up to 3 cm'),
         'groot': ('HCC van 3 tot 5 cm', 'HCC of 3 to 5 cm'),
         'recidief': ('Recidief HCC', 'Recurrent HCC'),
         'alg': ('Techniek en veiligheid', 'Technique and safety')}
for i, L in enumerate((nl, en)):
    groepen = []
    for gid in ('klein', 'groot', 'recidief', 'alg'):
        groepen.append({'id': gid, 'titel': TITEL[gid][i], 'regels': REGELS[gid][i],
                        'vgl_sam': {paar: v[i] for (g, paar), v in G.items() if g == gid}})
    L['res_groepen'] = groepen

POP = {}
for u in ['karger.com/lic/article/11/3/209/824965', 'pubmed.ncbi.nlm.nih.gov/16495695', 'pubmed.ncbi.nlm.nih.gov/29135366',
          'doi.org/10.1200/jco-24-02030', 'doi.org/10.1016/j.jhep.2013.04.009', 'doi.org/10.1016/j.ejso.2026.112361',
          'e-jlc.org/journal/view.php?doi=10.17998/jlc.2026.02.21', 'doi.org/10.1186/s13643-025-03057-x', 'doi.org/10.1111/liv.70802',
          'doi.org/10.1016/j.ejso.2026.111510', 'doi.org/10.1097/js9.0000000000002302', 'doi.org/10.1016/j.jhepr.2025.101420',
          'doi.org/10.1159/000548069', 'doi.org/10.1093/bjs/znae099', 'doi.org/10.1002/cac2.12614', 'doi.org/10.1016/j.hpb.2024.08.008',
          'doi.org/10.1001/jamanetworkopen.2024.47995', 'doi.org/10.2214/ajr.24.31272', 'doi.org/10.1007/s00464-024-11269-w',
          'doi.org/10.1007/s10620-023-08245-0', 'doi.org/10.1002/jso.27232', 'doi.org/10.17998/jlc.2023.09.11', 'doi.org/10.1111/hepr.13756',
          'doi.org/10.1016/j.jacr.2022.07.010', 'doi.org/10.1200/jco-26-01003', 'doi.org/10.3350/cmh.2026.0535',
          'doi.org/10.1097/hc9.0000000000000184', 'doi.org/10.1016/j.jhepr.2026.101834', 'doi.org/10.1111/1754-9485.70191',
          'pubmed.ncbi.nlm.nih.gov/26361969', 'doi.org/10.1016/j.jhep.2026.01.006', 'doi.org/10.1007/s00330-024-10634-6',
          'doi.org/10.3390/cancers16173010', 'doi.org/10.1016/j.jvir.2026.108867']:
    POP[u] = 'klein'
for u in ['pubmed.ncbi.nlm.nih.gov/23269991', 'doi.org/10.1080/02656736.2021.1887941', 'doi.org/10.1002/cam4.4350', 'doi.org/10.3350/cmh.2023.0131']:
    POP[u] = 'groot'
for u in ['doi.org/10.1148/radiol.241096', 'doi.org/10.1007/s00268-022-06691-x', 'doi.org/10.1080/02656736.2021.1933218',
          'doi.org/10.1200/jco-24-01532', 'doi.org/10.1016/j.jhep.2020.09.026']:
    POP[u] = 'recidief'
for u in ['pubmed.ncbi.nlm.nih.gov/29503247', 'jhep-reports.eu/article/s2589-5559(24)00273-8/fulltext', 'doi.org/10.7759/cureus.117078',
          'doi.org/10.1007/s00261-021-03080-1', 'doi.org/10.3748/wjg.v32.i2.113810', 'doi.org/10.1007/s00330-022-08537-5',
          'doi.org/10.1007/s00330-023-10412-w', 'pubmed.ncbi.nlm.nih.gov/25284802', 'doi.org/10.1111/liv.15169', 'doi.org/10.1016/j.acra.2025.03.013']:
    POP[u] = 'alg'
nl['vgl_pop'] = dict(POP)
en['vgl_pop'] = dict(POP)

# ---------------- vgl_res: één regel per vergelijkende studie ----------------
R = {
 'karger.com/lic/article/11/3/209/824965': (
  'Recidiefvrije overleving mediaan 3,0 jaar na RFA tegen 3,5 jaar na resectie (HR 0,92; p=0,58); <span class="irplus">opname mediaan 10 tegen 17 dagen</span>.',
  'Median recurrence-free survival 3.0 years after RFA versus 3.5 years after resection (HR 0.92; p=0.58); <span class="irplus">median stay 10 versus 17 days</span>.'),
 'doi.org/10.1200/jco-24-02030': (
  '<span class="irplus">5-jaarsoverleving 70,4% tegen 74,6%</span> (HR 0,96; p=0,84) en recidiefvrije overleving 42,7% tegen 42,9%; ernstige bijwerkingen 0% tegen 3,3%.',
  '<span class="irplus">5-year survival 70.4% versus 74.6%</span> (HR 0.96; p=0.84) and recurrence-free survival 42.7% versus 42.9%; serious adverse events 0% versus 3.3%.'),
 'pubmed.ncbi.nlm.nih.gov/16495695': (
  'Solitair HCC tot 5 cm: 4-jaarsoverleving 67,9% tegen 64,0%, <span class="irplus">geen significant verschil</span>; minder en lichtere complicaties na ablatie.',
  'Solitary HCC up to 5 cm: 4-year survival 67.9% versus 64.0%, <span class="irplus">no significant difference</span>; fewer and milder complications after ablation.'),
 'pubmed.ncbi.nlm.nih.gov/29135366': (
  'Vijf RCT\'s: gelijke 1- en 3-jaarsoverleving, maar lagere 5-jaarsoverleving na RFA (RR 1,91; p=0,001) en meer recidief; kortere opname na RFA.',
  'Five RCTs: equal 1- and 3-year survival, but lower 5-year survival after RFA (RR 1.91; p=0.001) and more recurrence; shorter stay after RFA.'),
 'doi.org/10.1093/bjs/znae099': (
  'Tegen laparoscopische resectie: 5-jaarsoverleving 67,9% tegen 74,7% (HR 1,26; p=0,451), recidiefvrije overleving niet significant verschillend (p=0,189).',
  'Against laparoscopic resection: 5-year survival 67.9% versus 74.7% (HR 1.26; p=0.451), recurrence-free survival not significantly different (p=0.189).'),
 'doi.org/10.1002/cac2.12614': (
  'Bij portale hypertensie: 5-jaarsoverleving 64,9% tegen 69,5% (p=0,325); <span class="irplus">complicaties 20% tegen 67,5%</span>.',
  'With portal hypertension: 5-year survival 64.9% versus 69.5% (p=0.325); <span class="irplus">complications 20% versus 67.5%</span>.'),
 'doi.org/10.1016/j.hpb.2024.08.008': (
  'Elf RCT\'s: non-inferioriteit voor overleving niet aangetoond (RR 0,92), lagere recidiefvrije overleving (RR 0,80); <span class="irplus">majeure complicaties RR 0,22</span>.',
  'Eleven RCTs: non-inferior survival not shown (RR 0.92), lower recurrence-free survival (RR 0.80); <span class="irplus">major complications RR 0.22</span>.'),
 'doi.org/10.1001/jamanetworkopen.2024.47995': (
  'RCT\'s vanaf 2010: betere overleving na resectie dan na RFA (HR 0,71; p=0,02) en betere progressievrije overleving (HR 0,74).',
  'RCTs since 2010: better survival after resection than after RFA (HR 0.71; p=0.02) and better progression-free survival (HR 0.74).'),
 'doi.org/10.1097/js9.0000000000002302': (
  'Solitair tot 3 cm: in twee RCT\'s geen verschil in overleving; in cohorten betere overleving na resectie (HR 0,80), ook tot 2 cm (HR 0,73).',
  'Solitary up to 3 cm: no survival difference in two RCTs; in cohorts better survival after resection (HR 0.80), also up to 2 cm (HR 0.73).'),
 'doi.org/10.1186/s13643-025-03057-x': (
  '25 studies tot 3 cm: betere 5-jaarsoverleving na resectie (HR 0,70); tot 2 cm gelijke 3-jaarsoverleving; minder complicaties en kortere opname na RFA.',
  '25 studies up to 3 cm: better 5-year survival after resection (HR 0.70); up to 2 cm equal 3-year survival; fewer complications and shorter stay after RFA.'),
 'e-jlc.org/journal/view.php?doi=10.17998/jlc.2026.02.21': (
  'Multinodulair BCLC A: betere overleving (HR 1,38) en ziektevrije overleving (HR 2,16) na resectie dan na RFA; overwegend cohortstudies.',
  'Multinodular BCLC A: better survival (HR 1.38) and disease-free survival (HR 2.16) after resection than after RFA; mostly cohort studies.'),
 'doi.org/10.1016/j.ejso.2026.112361': (
  'SEER, tot 3 cm, gewogen: gecorrigeerde overleving na 36 maanden 13,5 procentpunt lager na RFA; het kleinste verschil bij tumoren tot 2 cm.',
  'SEER, up to 3 cm, weighted: adjusted survival at 36 months 13.5 percentage points lower after RFA; the smallest difference for tumours up to 2 cm.'),
 'doi.org/10.1016/j.jhepr.2025.101420': (
  'Tegen laparoscopische resectie, gewogen: mediane overleving 60 tegen 93 maanden (HR 0,607); ablatiegroep vaker cirrose en Child-Pugh B.',
  'Against laparoscopic resection, weighted: median survival 60 versus 93 months (HR 0.607); ablation group more often cirrhosis and Child-Pugh B.'),
 'doi.org/10.1111/liv.70802': (
  'Multibipolaire RFA tegen open resectie: <span class="irplus">gelijke overleving (HR 1,05)</span>, minder ernstige complicaties; laparoscopische resectie gaf betere overleving (HR 0,57).',
  'Multibipolar RFA versus open resection: <span class="irplus">equal survival (HR 1.05)</span>, fewer severe complications; laparoscopic resection gave better survival (HR 0.57).'),
 'doi.org/10.1016/j.ejso.2026.111510': (
  'Microwave binnen Milaan, gematcht: <span class="irplus">5-jaarsoverleving 66,9% tegen 70,1%</span> (p=0,727); complicaties 24,6% tegen 35,3%, opname 4 tegen 8 dagen.',
  'Microwave within Milan, matched: <span class="irplus">5-year survival 66.9% versus 70.1%</span> (p=0.727); complications 24.6% versus 35.3%, stay 4 versus 8 days.'),
 'doi.org/10.1159/000548069': (
  'SURF-populatie, gewogen: 5-jaarsoverleving 80,1% tegen 85,2% na laparoscopische resectie (p=0,83); <span class="irplus">Clavien-Dindo III of hoger 4,2% tegen 22,5%</span>.',
  'SURF population, weighted: 5-year survival 80.1% versus 85.2% after laparoscopic resection (p=0.83); <span class="irplus">Clavien-Dindo III or higher 4.2% versus 22.5%</span>.'),
 'doi.org/10.1016/j.jacr.2022.07.010': (
  'Medicare, tot 5 cm, gematcht: hogere sterfte na ablatie (HR 2,04; 95% BI 1,51 tot 2,77) en meer recidief (HR 2,12).',
  'Medicare, up to 5 cm, matched: higher mortality after ablation (HR 2.04; 95% CI 1.51 to 2.77) and more recurrence (HR 2.12).'),
 'doi.org/10.2214/ajr.24.31272': (
  'Medicare, gematcht: <span class="irplus">kosten van de ingreep ongeveer een kwart en over 90 dagen minder dan de helft</span> van resectie.',
  'Medicare, matched: <span class="irplus">procedure costs about a quarter and costs over 90 days less than half</span> of resection.'),
 'doi.org/10.1111/hepr.13756': (
  'Japan, gematcht: <span class="irplus">zorgkosten over drie jaar ruim 15% lager</span>, 3-jaarsoverleving 87,6% tegen 90,4%; meer recidief (41,5% tegen 30,8%).',
  'Japan, matched: <span class="irplus">three-year healthcare costs over 15% lower</span>, 3-year survival 87.6% versus 90.4%; more recurrence (41.5% versus 30.8%).'),
 'doi.org/10.1016/j.jhep.2013.04.009': (
  'Model: <span class="irplus">bij een nodus kleiner dan 2 cm gelijke levensverwachting tegen lagere kosten</span>; bij een solitair HCC van 3 tot 5 cm was resectie kosteneffectiever.',
  'Model: <span class="irplus">for a nodule smaller than 2 cm equal life expectancy at lower cost</span>; for solitary HCC of 3 to 5 cm resection was more cost-effective.'),
 'doi.org/10.1016/j.jvir.2026.108867': (
  'Amerikaans model, solitair tot 3 cm: <span class="irplus">ablatie de meest kosteneffectieve strategie</span> (68,7% van de simulaties); radiation segmentectomy gaf de meeste QALY\'s.',
  'US model, solitary up to 3 cm: <span class="irplus">ablation the most cost-effective strategy</span> (68.7% of simulations); radiation segmentectomy gave the most QALYs.'),
 'doi.org/10.1002/jso.27232': (
  'NCDB, gematcht: 3-jaarsoverleving 67,64% tegen 78,13% na resectie bij tumoren tot 2 cm, en 60,53% tegen 77,88% bij 2 tot 3 cm.',
  'NCDB, matched: 3-year survival 67.64% versus 78.13% after resection for tumours up to 2 cm, and 60.53% versus 77.88% for 2 to 3 cm.'),
 'doi.org/10.17998/jlc.2023.09.11': (
  'Gematcht: <span class="irplus">tot 3 cm geen verschil in overleving</span>; bij 3 tot 5 cm recidiefvrije overleving 2,0 tegen 3,6 jaar.',
  'Matched: <span class="irplus">up to 3 cm no survival difference</span>; at 3 to 5 cm recurrence-free survival 2.0 versus 3.6 years.'),
 'doi.org/10.1007/s00464-024-11269-w': (
  '70 jaar of ouder: 5-jaarsoverleving 34% na ablatie tegen 82% en 81% na resectie; wel opname 3 tegen 5 tot 6 dagen.',
  'Aged 70 or older: 5-year survival 34% after ablation versus 82% and 81% after resection; but stay 3 versus 5 to 6 days.'),
 'doi.org/10.1007/s10620-023-08245-0': (
  '65 jaar of ouder, gematcht: <span class="irplus">sterfte niet significant verschillend</span> (HR 1,33; p=0,19); langere recidiefvrije overleving na resectie.',
  'Aged 65 or older, matched: <span class="irplus">mortality not significantly different</span> (HR 1.33; p=0.19); longer recurrence-free survival after resection.'),
 'doi.org/10.1200/jco-26-01003': (
  'Lokale progressievrije overleving na 2 jaar 89,7% na RFA tegen 92,0% na SBRT, SBRT non-inferieur; RFA bij 20,2% technisch niet uitvoerbaar.',
  'Local progression-free survival at 2 years 89.7% after RFA versus 92.0% after SBRT, SBRT non-inferior; RFA technically not feasible in 20.2%.'),
 'doi.org/10.3350/cmh.2026.0535': (
  '12 niet-gerandomiseerde studies: minder lokaal recidief na radiotherapie (OR 0,36); <span class="irplus">overleving niet verschillend</span> (HR 1,24; p=0,291).',
  '12 non-randomised studies: less local recurrence after radiotherapy (OR 0.36); <span class="irplus">survival not different</span> (HR 1.24; p=0.291).'),
 'doi.org/10.1097/hc9.0000000000000184': (
  'Gewogen: minder lokale progressie na SBRT (aHR 0,30), maar <span class="irplus">meer leverfunctieverlies en hogere sterfte na SBRT</span> (aHR 2,04).',
  'Weighted: less local progression after SBRT (aHR 0.30), but <span class="irplus">more liver dysfunction and higher mortality after SBRT</span> (aHR 2.04).'),
 'doi.org/10.1016/j.jhepr.2026.101834': (
  'IRE tegen SBRT, gematcht: <span class="irplus">lokaal recidief na 3 jaar 14,2% tegen 30,5%</span> (HR 0,31); overleving niet verschillend.',
  'IRE versus SBRT, matched: <span class="irplus">local recurrence at 3 years 14.2% versus 30.5%</span> (HR 0.31); survival not different.'),
 'doi.org/10.1111/1754-9485.70191': (
  'Microwave tegen SABR: meer lokaal recidief na microwave (aHR 0,24 voor SABR); overleving hoger in het microwavecohort (p<0,001).',
  'Microwave versus SABR: more local recurrence after microwave (aHR 0.24 for SABR); survival higher in the microwave cohort (p<0.001).'),
 'pubmed.ncbi.nlm.nih.gov/26361969': (
  'Adjuvant sorafenib: recidiefvrije overleving 33,3 tegen 33,7 maanden (HR 0,940), geen voordeel.',
  'Adjuvant sorafenib: recurrence-free survival 33.3 versus 33.7 months (HR 0.940), no benefit.'),
 'doi.org/10.1016/j.jhep.2026.01.006': (
  'Adjuvant atezolizumab plus bevacizumab: recidiefvrije overleving na langere follow-up HR 0,90 (95% BI 0,72 tot 1,12); overleving nog onvolwassen.',
  'Adjuvant atezolizumab plus bevacizumab: recurrence-free survival after longer follow-up HR 0.90 (95% CI 0.72 to 1.12); survival still immature.'),
 'doi.org/10.1007/s00330-024-10634-6': (
  'Solitair tot 3 cm, gematcht: <span class="irplus">10-jaarsoverleving 61% na RFA tegen 51% na TACE</span> (p=0,021).',
  'Solitary up to 3 cm, matched: <span class="irplus">10-year survival 61% after RFA versus 51% after TACE</span> (p=0.021).'),
 'doi.org/10.3390/cancers16173010': (
  'Gematcht: geen verschil in overleving (p=0,652); volledige respons na de eerste behandeling 74% na ablatie tegen 56% na TACE.',
  'Matched: no survival difference (p=0.652); complete response after the first treatment 74% after ablation versus 56% after TACE.'),
 'pubmed.ncbi.nlm.nih.gov/23269991': (
  'Tot 7 cm: 4-jaarsoverleving 61,8% met TACE plus RFA tegen 45,0% met RFA alleen (HR 0,525; p=0,002).',
  'Up to 7 cm: 4-year survival 61.8% with TACE plus RFA versus 45.0% with RFA alone (HR 0.525; p=0.002).'),
 'doi.org/10.1080/02656736.2021.1887941': (
  '3 tot 5 cm: 3-jaarsoverleving 69,6% met cTACE plus microwave tegen 54,3% met microwave alleen (p=0,02).',
  '3 to 5 cm: 3-year survival 69.6% with cTACE plus microwave versus 54.3% with microwave alone (p=0.02).'),
 'doi.org/10.3350/cmh.2023.0131': (
  'Netwerkmeta-analyse van RCT\'s: TACE plus RFA betere overleving dan RFA alleen (HR 0,52); microwave en cryoablatie gelijk aan RFA.',
  'Network meta-analysis of RCTs: TACE plus RFA better survival than RFA alone (HR 0.52); microwave and cryoablation similar to RFA.'),
 'doi.org/10.1002/cam4.4350': (
  '36 studies: 5-jaarsoverleving beter met TACE erbij (OR 1,90); bij HCC tot 3 cm geen verschil.',
  '36 studies: 5-year survival better with added TACE (OR 1.90); no difference for HCC up to 3 cm.'),
 'doi.org/10.1148/radiol.241096': (
  'Laat recidief: 5-jaarsoverleving 69% met TACE plus RFA tegen 76% na resectie (p=0,26); <span class="irplus">complicaties 24% tegen 41%</span>.',
  'Late recurrence: 5-year survival 69% with TACE plus RFA versus 76% after resection (p=0.26); <span class="irplus">complications 24% versus 41%</span>.'),
 'doi.org/10.1007/s00268-022-06691-x': (
  'RFA tegen herhaalde resectie: overleving niet significant verschillend (HR 1,15), meer recidief (HR 1,30); <span class="irplus">majeure complicaties OR 0,34</span>.',
  'RFA versus repeat resection: survival not significantly different (HR 1.15), more recurrence (HR 1.30); <span class="irplus">major complications OR 0.34</span>.'),
 'doi.org/10.1080/02656736.2021.1933218': (
  '18 studies: betere overleving na resectie (HR 0,81), wel meer complicaties en langere opname; gelijk bij een recidief kleiner dan 3 cm.',
  '18 studies: better survival after resection (HR 0.81), but more complications and longer stay; similar for recurrence smaller than 3 cm.'),
 'doi.org/10.1200/jco-24-01532': (
  'Recidief tot 5 cm: lokale progressievrije overleving na 2 jaar 75,8% na RFA tegen 92,7% na SBRT (HR 0,45); overleving gelijk.',
  'Recurrence up to 5 cm: local progression-free survival at 2 years 75.8% after RFA versus 92.7% after SBRT (HR 0.45); survival equal.'),
 'doi.org/10.1016/j.jhep.2020.09.026': (
  'Recidief kleiner dan 3 cm: protonentherapie non-inferieur, 2-jaars lokale progressievrije overleving 92,8% tegen 83,2% na RFA (intention-to-treat).',
  'Recurrence smaller than 3 cm: proton therapy non-inferior, 2-year local progression-free survival 92.8% versus 83.2% after RFA (intention-to-treat).'),
 'jhep-reports.eu/article/s2589-5559(24)00273-8/fulltext': (
  'Tot 4 cm: <span class="irplus">lokale tumorprogressie 16,4% na microwave tegen 30,4% na RFA</span> (RR 0,54; p=0,007); overleving niet verschillend.',
  'Up to 4 cm: <span class="irplus">local tumour progression 16.4% after microwave versus 30.4% after RFA</span> (RR 0.54; p=0.007); survival not different.'),
 'pubmed.ncbi.nlm.nih.gov/29503247': (
  'Tot 4 cm: lokale tumorprogressie na 2 jaar 6% na microwave tegen 12% na RFA (p=0,27), geen significant verschil.',
  'Up to 4 cm: local tumour progression at 2 years 6% after microwave versus 12% after RFA (p=0.27), no significant difference.'),
 'doi.org/10.7759/cureus.117078': (
  '38 studies: minder lokale tumorprogressie na microwave (RR 0,67; in RCT\'s 0,55); overleving en complicaties niet verschillend.',
  '38 studies: less local tumour progression after microwave (RR 0.67; in RCTs 0.55); survival and complications not different.'),
 'doi.org/10.1007/s00261-021-03080-1': (
  'Vijf RCT\'s: geen verschil in volledige ablatie, 3-jaarsoverleving of complicaties; ablatietijd korter met microwave.',
  'Five RCTs: no difference in complete ablation, 3-year survival or complications; shorter ablation time with microwave.'),
 'doi.org/10.3748/wjg.v32.i2.113810': (
  'Gewogen: lokale tumorprogressie 11,4% na multibipolaire RFA tegen 25,2% na microwave; majeure complicaties 9,5% tegen 7,5%.',
  'Weighted: local tumour progression 11.4% after multibipolar RFA versus 25.2% after microwave; major complications 9.5% versus 7.5%.'),
 'doi.org/10.1007/s00330-022-08537-5': (
  'Subcapsulair, gematcht: lokale tumorprogressie na 5 jaar 11,4% na microwave tegen 29,1% na RFA (p=0,006); overleving gelijk.',
  'Subcapsular, matched: local tumour progression at 5 years 11.4% after microwave versus 29.1% after RFA (p=0.006); survival equal.'),
 'doi.org/10.1007/s00330-023-10412-w': (
  'Register, 7228 ablaties: complicaties 4,0% na microwave tegen 0,9% na RFA, technisch succes 93,9% tegen 87,3%.',
  'Registry, 7228 ablations: complications 4.0% after microwave versus 0.9% after RFA, technical success 93.9% versus 87.3%.'),
 'pubmed.ncbi.nlm.nih.gov/25284802': (
  'Tot 4 cm: lokale tumorprogressie na 3 jaar 7% na cryoablatie tegen 11% na RFA (p=0,043); 5-jaarsoverleving gelijk.',
  'Up to 4 cm: local tumour progression at 3 years 7% after cryoablation versus 11% after RFA (p=0.043); 5-year survival equal.'),
 'doi.org/10.1111/liv.15169': (
  '70 jaar of ouder: lokale tumorprogressie na 3 jaar 17% tegen 18% (p=0,735), primair eindpunt niet gehaald.',
  'Aged 70 or older: local tumour progression at 3 years 17% versus 18% (p=0.735), primary endpoint not met.'),
 'doi.org/10.1016/j.acra.2025.03.013': (
  'Subcapsulair: lokale tumorprogressie na 2 jaar 8,8% na IRE tegen 21,1% na RFA (p=0,008); overleving gelijk.',
  'Subcapsular: local tumour progression at 2 years 8.8% after IRE versus 21.1% after RFA (p=0.008); survival equal.'),
}
nl['vgl_res'] = {u: v[0] for u, v in R.items()}
en['vgl_res'] = {u: v[1] for u, v in R.items()}

c['bijgewerkt'] = DATUM
sla('content.json', c)

# ---------------- correctie vergelijking ----------------
vc = laad('pipeline/vergelijkingen-correcties.json')
vc['pubs']['doi.org/10.1186/s13643-025-03057-x'] = {'vs': ['rfa', 'chirurgie'], 'reden': 'meta-analyse resectie tegenover RFA bij HCC tot 3 cm (niet RFA plus chirurgie)', 'door': 'paginamodel 2026-12-19'}
sla('pipeline/vergelijkingen-correcties.json', vc)

# ---------------- vastleggen ----------------
pm = laad('pipeline/paginamodel.json')
NOTITIES = (
 'Richtlijnen: BCLC 2026 (J Hepatol) en de EASL-pagina konden niet worden geopend (toestemming voor ophalen niet verleend); gl_kort voor beide steunt op het bestaande, concrete standpunt. '
 'Signaal: EASL publiceerde nieuwe HCC-richtlijnen (J Hepatol 2025, PMID 39690085); guides verwijst nog naar 2018, bij de bron nalezen en vervangen. '
 'AASLD 2023: standpunt te algemeen en niet geopend, geen gl_kort. Nederlandse richtlijn: module minimaal invasieve chirurgie versus ablatie (8 maart 2024) nagelezen; standpunt, datum, gl_kort en nl_regel bijgewerkt; vergoeding wordt niet genoemd. '
 'Delphi-consensussen (Lancet Oncol 2026): gl_kort uit het bestaande concrete standpunt. '
 'Verwijderd omdat niet terug te vinden in een abstract: 3-jaars recidiefvrije overleving 50,5% tegen 54,6% en bijwerkingen 0% tegen 3% (SURF 2022) in pos.v. '
 'Auteursvelden aangevuld: SURF Liver Cancer 2022 (Takayama et al.) en Vietti Violi et al. (Lancet Gastroenterol Hepatol 2018), op basis van de bestaande verwijzingen op de pagina, niet bij de bron nagelezen. Hepatol Commun 2023 heeft geen eerste auteur. '
 'Vergelijkingscorrectie: Dai et al., Syst Rev 2026 is resectie tegen RFA (stond als RFA plus chirurgie). '
 'Voordelencheck: onderbouwd zijn complicaties (Kawaguchi, Charbonneau, Masuda, Yuan, Zhang, Qi), opnameduur (SURF, Qi, Delvecchio, Yeow), kosten (Charalel AJR 2024, Terashima, Cucchetti, Wu JVIR 2026) en leverfunctie tegenover SBRT (Hepatol Commun 2023). Kanttekeningen: SBRT vaker uitvoerbaar (STEREO), meer recidief na ablatie, en bij 70-plussers een veel lagere overleving na ablatie (Delvecchio). '
 'Niet te onderbouwen met vergelijkende getallen op de pagina: verdoving (lokaal of sedatie), herstel en terugkeer naar dagelijks leven, dagbehandeling, herhaalbaarheid, tijd tot systemische therapie, biopt in dezelfde sessie. '
 'Mogelijk ontbrekende sleutelstudies (archief, niet opgenomen): kosteneffectiviteit SBRT tegen RFA (Radiology 2017, doi 10.1148/radiol.2016161509), RFA tegen resectie in Thailand (Clin Ther 2025, doi 10.1016/j.clinthera.2025.05.014), lokale tegen algehele anesthesie bij microwave (Front Oncol 2023, doi 10.3389/fonc.2023.1186133), kosten van recidief (Adv Ther 2026, doi 10.1007/s12325-026-03562-y). '
 'Results teruggebracht van 17 naar 5 themaregels; vergelijkingen verplaatst naar vgl_sam en vgl_res. WebSearch werkte; WebFetch alleen voor de Nederlandse richtlijn.')
for r in pm['paginas']:
    if r['id'] == KID:
        r.update(status='af', datum=DATUM, voordelen=True, opzet2=True, notities=NOTITIES)
sla('pipeline/paginamodel.json', pm)
nag = laad('pipeline/nagelopen.json')
nag[KID] = DATUM
sla('pipeline/nagelopen.json', nag)
print('klaar')
