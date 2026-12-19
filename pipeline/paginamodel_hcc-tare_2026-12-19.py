#!/usr/bin/env python3
"""Inhaalslag paginamodel: hcc-tare (2026-12-19). Herhaalbaar: zet velden op een vaste waarde."""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
DATUM = '2026-12-19'
KID = 'hcc-tare'


def laad(p):
    return json.load(open(P(p), encoding='utf-8'))


def sla(p, d, compact=False):
    with open(P(p), 'w', encoding='utf-8') as f:
        if compact:
            json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
        else:
            json.dump(d, f, ensure_ascii=False, indent=1)
            f.write('\n')


def sl(u):
    return re.sub(r'^(https?://)?(www\.|dx\.)?', '', u.lower()).rstrip('/')


c = laad('content.json')
k = c['cards'][KID]
nl, en = k['nl'], k['en']

U = dict(
    legacy='https://pubmed.ncbi.nlm.nih.gov/33739462/',
    dosi='https://doi.org/10.1016/S2468-1253(20)30290-9',
    trace='https://doi.org/10.1148/radiol.211806',
    premiere='https://doi.org/10.1053/j.gastro.2016.08.029',
    sirvenib='https://doi.org/10.1200/JCO.2017.76.0892',
    soramic='https://doi.org/10.1016/j.jhep.2019.08.006',
    sarah='https://doi.org/10.1016/S1470-2045(17)30683-6',
    gogna='https://doi.org/10.3390/cancers18121985',
    park='https://doi.org/10.1016/j.diii.2025.09.002',
    kim='https://pubmed.ncbi.nlm.nih.gov/41580092/',
    serhal='https://doi.org/10.1016/j.jvir.2026.108781',
    proactif='https://doi.org/10.1016/j.eclinm.2026.103884',
)
for key, u in U.items():
    assert any(sl(r[2]) == sl(u) for L in ('core', 'latest') for r in nl[L]), key

AASLD = 'https://www.aasld.org/practice-guidelines'
BCLC = 'https://www.journal-of-hepatology.eu/article/S0168-8278(25)02571-1/fulltext'

# ---------- kleine correcties in literatuurrijen ----------
for L in ('core', 'latest'):
    for taal in (nl, en):
        for r in taal[L]:
            if sl(r[2]) == sl(U['kim']):
                while len(r) < 7:
                    r.append(None)
                r[5] = 'Kim et al.'  # zelfde publicatie als op hcc-tace (doi 10.1016/j.jhep.2026.01.008)
                r[6] = {"d": "retro", "n": 5677, "mc": 1, "cmp": 1, "t": "A"}
            if r[2] == 'https://www.mdpi.com/2072-6694/17/9/1494' and len(r) > 6 and r[6] is None:
                r[6] = {"d": "review", "t": "C"}
# NL/EN-gelijkheid (taken nl_en_verschil)
for r in nl['core']:
    if sl(r[2]) == 'doi.org/10.1007/s00259-022-05774-0':
        r[3] = r[3].replace('ernstige hyperbilirubinemie trad op bij 4,8%', 'hyperbilirubinemie van graad 3 of hoger trad op bij 4,8%')
for r in en['latest']:
    if sl(r[2]) == 'doi.org/10.1158/1078-0432.ccr-23-0581':
        r[3] = r[3].replace('single-arm phase I/IIa trial', 'single-arm phase 1/2a trial')

# ---------- kernboodschap ----------
nl['bl'] = ("Radio-embolisatie met yttrium-90 (TARE) is een transarteriële, interne bestraling voor HCC dat niet voor resectie in aanmerking komt. "
            "Ze is ablatief bedoeld als radiation segmentectomy bij een solitaire tumor tot 8 cm (LEGACY) en een alternatief voor TACE bij intermediair HCC (BCLC B). "
            "In de gerandomiseerde fase 2-trial TRACE gaf TARE een langere overleving dan DEB-TACE bij BCLC A en B. Een meta-analyse van overwegend observationele studies vond geen verschil (Gogna et al.).\n\n"
            "Bij lokaal gevorderd HCC gaf radio-embolisatie in drie gerandomiseerde trials (SARAH, SIRveNIB, SORAMIC) geen langere overleving dan sorafenib. "
            "De dosis op de tumor telt: gepersonaliseerde dosimetrie gaf in de gerandomiseerde DOSISPHERE-01 een betere respons dan standaarddosering.")
en['bl'] = ("Yttrium-90 radioembolization (TARE) is a transarterial, internal radiation treatment for HCC not eligible for resection. "
            "It is used with ablative intent as radiation segmentectomy for a solitary tumour up to 8 cm (LEGACY) and as an alternative to TACE in intermediate HCC (BCLC B). "
            "In the randomised phase 2 TRACE trial, TARE gave longer survival than DEB-TACE in BCLC A and B. A meta-analysis of mainly observational studies found no difference (Gogna et al.).\n\n"
            "In locally advanced HCC, radioembolization gave no longer survival than sorafenib in three randomised trials (SARAH, SIRveNIB, SORAMIC). "
            "Tumour dose matters: personalised dosimetry gave a better response than standard dosing in the randomised DOSISPHERE-01 trial.")

# ---------- Kracht van IR ----------
nl['sterk'] = {"punten": [
    "<b>Minder ernstige bijwerkingen dan sorafenib</b>: in de gerandomiseerde SIRveNIB-trial had 27,7% na radio-embolisatie een bijwerking van graad 3 of hoger, tegen 50,6% met sorafenib (p<0,001), en een ernstige bijwerking 20,8% tegen 35,2% (Chow et al., J Clin Oncol 2018).",
    "<b>Vaak één behandeling en minder toxiciteit dan TACE</b>: in het Amerikaanse transplantatieregister (5677 kandidaten, gewogen) volstond na TARE als eerste behandeling bij 80,6% één locoregionale behandeling, tegen 57,8% na TACE (Kim et al., J Hepatol 2026). In de gerandomiseerde PREMIERE-trial (45 patiënten) kreeg 4% na TARE hypoalbuminemie tegen 58% na cTACE, en diarree 0% tegen 21% (Salem et al., Gastroenterology 2016).",
    "<b>Leversparend, ook bij verhoogd bilirubine</b>: segmentale TARE bij een bilirubine van 2,0 mg/dL of hoger gaf bilirubinetoxiciteit van graad 3 tot 4 bij 1,0% na 1 en 3 maanden en 8,0% na 6 maanden, bij een stabiele ALBI-graad; van de 71 patiënten die werden overbrugd bleef 92,0% binnen de Milaan-criteria (retrospectief, 119 patiënten; Serhal et al., JVIR 2026).",
    "<b class=\"kant\">Kanttekening</b>: tegenover DEB-TACE verschilden de ernstige bijwerkingen in TRACE niet significant (39% versus 53%; p=0,47), en een meta-analyse van 25 studies vond vergelijkbare bijwerkingen na TARE en TACE (Gogna et al., Cancers 2026). Bovenop sorafenib gaf radio-embolisatie meer bijwerkingen van graad 3 tot 4 (64,8% tegen 53,8%; p=0,04; SORAMIC)."
], "bronnen": [
    {"t": "SIRveNIB (Chow et al., J Clin Oncol 2018)", "u": U['sirvenib']},
    {"t": "Kim et al., J Hepatol 2026 (transplantatieregister)", "u": U['kim']},
    {"t": "PREMIERE (Salem et al., Gastroenterology 2016)", "u": U['premiere']},
    {"t": "Serhal et al., JVIR 2026 (verhoogd bilirubine)", "u": U['serhal']},
    {"t": "TRACE (Dhondt et al., Radiology 2022)", "u": U['trace']},
    {"t": "Gogna et al., Cancers 2026 (meta-analyse TARE tegen TACE)", "u": U['gogna']},
    {"t": "SORAMIC (Ricke et al., J Hepatol 2019)", "u": U['soramic']},
]}
en['sterk'] = {"punten": [
    "<b>Fewer severe adverse events than sorafenib</b>: in the randomised SIRveNIB trial, 27.7% had a grade 3 or higher adverse event after radioembolization, versus 50.6% with sorafenib (p<0.001), and a serious adverse event 20.8% versus 35.2% (Chow et al., J Clin Oncol 2018).",
    "<b>Often one treatment and less toxicity than TACE</b>: in the US transplant registry (5677 candidates, weighted), one locoregional treatment sufficed in 80.6% after TARE as first treatment, versus 57.8% after TACE (Kim et al., J Hepatol 2026). In the randomised PREMIERE trial (45 patients), 4% developed hypoalbuminemia after TARE versus 58% after cTACE, and diarrhoea 0% versus 21% (Salem et al., Gastroenterology 2016).",
    "<b>Liver-sparing, also with raised bilirubin</b>: segmental TARE at a bilirubin of 2.0 mg/dL or higher gave grade 3 to 4 bilirubin toxicity in 1.0% at 1 and 3 months and 8.0% at 6 months, with a stable ALBI grade; of the 71 bridged patients, 92.0% remained within Milan criteria (retrospective, 119 patients; Serhal et al., JVIR 2026).",
    "<b class=\"kant\">Caveat</b>: against DEB-TACE, serious adverse events in TRACE did not differ significantly (39% versus 53%; p=0.47), and a meta-analysis of 25 studies found comparable adverse events after TARE and TACE (Gogna et al., Cancers 2026). Added to sorafenib, radioembolization gave more grade 3 to 4 adverse events (64.8% versus 53.8%; p=0.04; SORAMIC)."
], "bronnen": [
    {"t": "SIRveNIB (Chow et al., J Clin Oncol 2018)", "u": U['sirvenib']},
    {"t": "Kim et al., J Hepatol 2026 (transplant registry)", "u": U['kim']},
    {"t": "PREMIERE (Salem et al., Gastroenterology 2016)", "u": U['premiere']},
    {"t": "Serhal et al., JVIR 2026 (raised bilirubin)", "u": U['serhal']},
    {"t": "TRACE (Dhondt et al., Radiology 2022)", "u": U['trace']},
    {"t": "Gogna et al., Cancers 2026 (meta-analysis TARE versus TACE)", "u": U['gogna']},
    {"t": "SORAMIC (Ricke et al., J Hepatol 2019)", "u": U['soramic']},
]}

# ---------- Plaats in de richtlijnen ----------
nl['gl_kort'] = {
    BCLC: "Radio-embolisatie heeft een plaats bij geselecteerde vroege (solitaire) en intermediaire tumoren en bij portaveneuze invasie.",
    AASLD: "Radiation segmentectomy (of uitwendige radiotherapie) mag als alternatief voor thermale ablatie bij BCLC A als resectie niet kan, ook bij tumoren groter dan 3 cm (niveau 3, sterk). "
           "Bij BCLC B is TACE de standaard en radio-embolisatie een alternatief (niveau 3, sterk); combinatie met systemische therapie wordt buiten studies afgeraden en voor bridging is geen locoregionale behandeling te verkiezen. "
           "Ongunstig voor radio-embolisatie: een longdosis boven 25 Gy per behandeling, een tumortrombus in de hoofdstam van de vena porta (Vp4) en ALBI-graad 2 tot 3, vooral bij behandeling buiten één segment.",
}
en['gl_kort'] = {
    BCLC: "Radioembolization has a place in selected early (solitary) and intermediate tumours and in portal vein invasion.",
    AASLD: "Radiation segmentectomy (or external beam radiotherapy) may be used as an alternative to thermal ablation in BCLC A when resection is not possible, including tumours larger than 3 cm (level 3, strong). "
           "In BCLC B, TACE is the standard and radioembolization an alternative (level 3, strong); combination with systemic therapy is advised against outside trials, and no locoregional treatment is preferred for bridging. "
           "Unfavourable for radioembolization: a lung dose above 25 Gy per treatment, tumour thrombus in the main portal vein (Vp4) and ALBI grade 2 to 3, especially when treating beyond one segment.",
}
pos = c['pos'][KID]
pos['nl']['g'] = "Erkend alternatief bij BCLC A en B. AASLD noemt radiation segmentectomy een alternatief voor thermale ablatie en radio-embolisatie een alternatief voor TACE; BCLC 2026 geeft radio-embolisatie ook een plaats bij portaveneuze invasie."
pos['en']['g'] = "Recognised alternative in BCLC A and B. AASLD lists radiation segmentectomy as an alternative to thermal ablation and radioembolization as an alternative to TACE; BCLC 2026 also gives radioembolization a place in portal vein invasion."
pos['nl']['l'] = ''
pos['en']['l'] = ''

# ---------- Vergelijkingen ----------
nl['vgl_sam'] = {
    "tace|tare": "In de gerandomiseerde fase 2-trial TRACE (72 patiënten, BCLC A en B, gestopt bij de interimanalyse) gaf TARE een langere tijd tot progressie (17,1 tegen 9,5 maanden; HR 0,36) en een langere mediane overleving (30,2 tegen 15,6 maanden; HR 0,48) dan DEB-TACE (Dhondt et al.). "
                 "De kleinere PREMIERE-trial (45 patiënten) vond een langere tijd tot progressie na TARE dan na cTACE (meer dan 26 tegen 6,8 maanden), maar geen verschil in overleving (18,6 tegen 17,7 maanden; p=0,99; Salem et al., Gastroenterology 2016). "
                 "Een meta-analyse van 25 overwegend observationele studies (8146 patiënten) vond geen verschil in totale overleving (HR 0,99; 95%-BI 0,70 tot 1,39) of respons (Gogna et al.). "
                 "In het Amerikaanse transplantatieregister ging TARE als eerste behandeling samen met minder uitval van de wachtlijst (HR 0,78; Kim et al.); dat is niet gerandomiseerd en selectie kan meespelen.",
    "tare|systemisch": "Twee gerandomiseerde fase 3-trials bij lokaal gevorderd HCC vonden geen langere overleving met radio-embolisatie dan met sorafenib: SARAH (459 patiënten; 8,0 tegen 9,9 maanden; HR 1,15; p=0,18) en SIRveNIB (360 patiënten; 8,8 tegen 10,0 maanden; HR 1,1; p=0,36), met in SIRveNIB minder ernstige bijwerkingen na radio-embolisatie. "
                       "In SARAH kreeg 22% van de TARE-arm geen radio-embolisatie en geen van beide trials gebruikte gepersonaliseerde dosimetrie (DOSISPHERE-01). "
                       "Bij een portaveneuze tumortrombus Vp1 tot 3 wees een retrospectieve, gewogen multicenterstudie op een langere overleving met TARE dan met atezolizumab plus bevacizumab (HR 0,36), zonder verschil bij Vp4 (Park et al.); tegenover de huidige immuuntherapie is er geen gerandomiseerd bewijs.",
    "tare+systemisch|systemisch": "In de gerandomiseerde SORAMIC-trial (424 patiënten met gevorderd HCC) gaf radio-embolisatie bovenop sorafenib geen langere overleving dan sorafenib alleen (12,1 tegen 11,4 maanden; HR 1,01; p=0,95), met meer bijwerkingen van graad 3 tot 4 (64,8% tegen 53,8%; p=0,04; Ricke et al.). "
                                  "Een voordeel in subgroepen (zonder cirrose, 65 jaar of jonger) noemen de auteurs hypothesegenererend. Dit berust op één studie.",
}
en['vgl_sam'] = {
    "tace|tare": "In the randomised phase 2 TRACE trial (72 patients, BCLC A and B, stopped at the interim analysis), TARE gave a longer time to progression (17.1 versus 9.5 months; HR 0.36) and longer median survival (30.2 versus 15.6 months; HR 0.48) than DEB-TACE (Dhondt et al.). "
                 "The smaller PREMIERE trial (45 patients) found a longer time to progression after TARE than after cTACE (more than 26 versus 6.8 months), but no difference in survival (18.6 versus 17.7 months; p=0.99; Salem et al., Gastroenterology 2016). "
                 "A meta-analysis of 25 mainly observational studies (8146 patients) found no difference in overall survival (HR 0.99; 95% CI 0.70 to 1.39) or response (Gogna et al.). "
                 "In the US transplant registry, TARE as first treatment was associated with less waitlist dropout (HR 0.78; Kim et al.); this is not randomised and selection may play a role.",
    "tare|systemisch": "Two randomised phase 3 trials in locally advanced HCC found no longer survival with radioembolization than with sorafenib: SARAH (459 patients; 8.0 versus 9.9 months; HR 1.15; p=0.18) and SIRveNIB (360 patients; 8.8 versus 10.0 months; HR 1.1; p=0.36), with fewer severe adverse events after radioembolization in SIRveNIB. "
                       "In SARAH, 22% of the TARE arm did not receive radioembolization and neither trial used personalised dosimetry (DOSISPHERE-01). "
                       "In portal vein tumour thrombus Vp1 to 3, a retrospective, weighted multicentre study suggests longer survival with TARE than with atezolizumab plus bevacizumab (HR 0.36), with no difference in Vp4 (Park et al.); there is no randomised evidence against current immunotherapy.",
    "tare+systemisch|systemisch": "In the randomised SORAMIC trial (424 patients with advanced HCC), radioembolization added to sorafenib gave no longer survival than sorafenib alone (12.1 versus 11.4 months; HR 1.01; p=0.95), with more grade 3 to 4 adverse events (64.8% versus 53.8%; p=0.04; Ricke et al.). "
                                  "The authors call a benefit in subgroups (no cirrhosis, age 65 or younger) hypothesis-generating. This rests on one study.",
}
nl['vgl_res'] = {
    sl(U['trace']): "<span class=\"irplus\">Langere mediane overleving na TARE: 30,2 tegen 15,6 maanden</span> (HR 0,48; p=0,006) en langere tijd tot progressie (17,1 tegen 9,5 maanden; HR 0,36); ernstige bijwerkingen 39% tegen 53% (p=0,47). Gestopt bij de interimanalyse.",
    sl(U['premiere']): "<span class=\"irplus\">Tijd tot progressie meer dan 26 tegen 6,8 maanden</span> (HR 0,122; p=0,007), maar geen verschil in overleving (18,6 tegen 17,7 maanden; p=0,99); hypoalbuminemie 4% tegen 58%.",
    sl(U['gogna']): "Geen verschil in totale overleving (HR 0,99; 95%-BI 0,70 tot 1,39) of objectieve respons (RR 0,94); progressievrije overleving numeriek in het voordeel van TARE, niet significant (HR 0,54; 95%-BI 0,29 tot 1,01); bijwerkingen vergelijkbaar.",
    sl(U['kim']): "Gewogen registeranalyse: <span class=\"irplus\">minder uitval van de wachtlijst na TARE</span> (HR 0,78; 95%-BI 0,69 tot 0,89; na 3 jaar 16,8% tegen 22,1%) en vaker volledige necrose in het explantaat (35,3% tegen 20,2%).",
    sl(U['sarah']): "Geen langere overleving dan sorafenib: 8,0 tegen 9,9 maanden (HR 1,15; 95%-BI 0,94 tot 1,41; p=0,18); 22% van de TARE-arm kreeg geen radio-embolisatie.",
    sl(U['sirvenib']): "Geen langere overleving dan sorafenib: 8,8 tegen 10,0 maanden (HR 1,1; p=0,36); <span class=\"irplus\">minder bijwerkingen van graad 3 of hoger (27,7% tegen 50,6%)</span>; 28,6% van de TARE-arm kreeg de toegewezen behandeling niet.",
    sl(U['park']): "Bij Vp1 tot 3 langere overleving met TARE dan met atezolizumab plus bevacizumab (HR 0,36), niet bij Vp4; progressievrije overleving vergelijkbaar. Retrospectief, gewogen en gematcht.",
    sl(U['soramic']): "Geen langere overleving met radio-embolisatie bovenop sorafenib: 12,1 tegen 11,4 maanden (HR 1,01; p=0,95), met meer bijwerkingen van graad 3 tot 4 (64,8% tegen 53,8%; p=0,04).",
}
en['vgl_res'] = {
    sl(U['trace']): "<span class=\"irplus\">Longer median survival after TARE: 30.2 versus 15.6 months</span> (HR 0.48; p=0.006) and longer time to progression (17.1 versus 9.5 months; HR 0.36); serious adverse events 39% versus 53% (p=0.47). Stopped at the interim analysis.",
    sl(U['premiere']): "<span class=\"irplus\">Time to progression more than 26 versus 6.8 months</span> (HR 0.122; p=0.007), but no difference in survival (18.6 versus 17.7 months; p=0.99); hypoalbuminemia 4% versus 58%.",
    sl(U['gogna']): "No difference in overall survival (HR 0.99; 95% CI 0.70 to 1.39) or objective response (RR 0.94); progression-free survival numerically favoured TARE, not significant (HR 0.54; 95% CI 0.29 to 1.01); adverse events comparable.",
    sl(U['kim']): "Weighted registry analysis: <span class=\"irplus\">less waitlist dropout after TARE</span> (HR 0.78; 95% CI 0.69 to 0.89; at 3 years 16.8% versus 22.1%) and more often complete necrosis on explant (35.3% versus 20.2%).",
    sl(U['sarah']): "No longer survival than sorafenib: 8.0 versus 9.9 months (HR 1.15; 95% CI 0.94 to 1.41; p=0.18); 22% of the TARE arm did not receive radioembolization.",
    sl(U['sirvenib']): "No longer survival than sorafenib: 8.8 versus 10.0 months (HR 1.1; p=0.36); <span class=\"irplus\">fewer grade 3 or higher adverse events (27.7% versus 50.6%)</span>; 28.6% of the TARE arm did not receive the assigned treatment.",
    sl(U['park']): "In Vp1 to 3 longer survival with TARE than with atezolizumab plus bevacizumab (HR 0.36), not in Vp4; progression-free survival comparable. Retrospective, weighted and matched.",
    sl(U['soramic']): "No longer survival with radioembolization added to sorafenib: 12.1 versus 11.4 months (HR 1.01; p=0.95), with more grade 3 to 4 adverse events (64.8% versus 53.8%; p=0.04).",
}

# ---------- Resultaten (alleen wat niet in vgl_sam staat) ----------
R0NL = "Radiation segmentectomy bij solitaire HCC: objectieve respons <b>88%</b> en 3-jaars overleving <b>87%</b> (LEGACY; Salem et al., Hepatology 2021)."
R0EN = "Radiation segmentectomy for solitary HCC: objective response <b>88%</b> and 3-year survival <b>87%</b> (LEGACY; Salem et al., Hepatology 2021)."
def pak(lst, begin):
    m = [x for x in lst if x.startswith(begin)]
    assert len(m) == 1, begin
    return m[0]
oud_nl, oud_en = nl['results'], en['results']
if not oud_nl[0].startswith('Radiation segmentectomy bij solitaire HCC: objectieve respons <b>88%</b> en 3-jaars overleving <b>87%</b> (LEGACY'):
    pass
nieuw_nl = [
    "Radiation segmentectomy bij solitaire HCC tot 8 cm (mediaan 2,7 cm): objectieve respons <b>88%</b> en 3-jaars overleving <b>87%</b> (LEGACY, retrospectief, 162 patiënten; Salem et al., Hepatology 2021).",
    "Gepersonaliseerde dosimetrie (205 Gy of meer op de indexlaesie) gaf in de gerandomiseerde fase 2-trial DOSISPHERE-01 een objectieve respons van <b>71% versus 36%</b> bij standaarddosering (28 tegen 28 behandelde patiënten met een tumor van 7 cm of groter; Garin et al., Lancet Gastroenterol Hepatol 2021).",
    pak(oud_nl, "Een hogere tumor-geabsorbeerde dosis"),
    "In het prospectieve Franse PROACTIF-cohort (989 patiënten, 57,9% BCLC C) was de mediane totale overleving <b>21,8 maanden</b>, met 16,8 maanden bij een dosis op de indexlaesie onder 200 Gy tegen 26,0 maanden bij 200 Gy of meer (p<0,001); 10,7% werd daarna curatief geopereerd (Guiu et al., EClinicalMedicine 2026).",
    pak(oud_nl, "Bij macrovasculaire invasie"),
    pak(oud_nl, "Combinatie met immuuncheckpointremmers"),
    pak(oud_nl, "Toevoeging van microbubbel"),
]
nieuw_en = [
    "Radiation segmentectomy for solitary HCC up to 8 cm (median 2.7 cm): objective response <b>88%</b> and 3-year survival <b>87%</b> (LEGACY, retrospective, 162 patients; Salem et al., Hepatology 2021).",
    "Personalised dosimetry (205 Gy or more to the index lesion) gave an objective response of <b>71% versus 36%</b> with standard dosing in the randomised phase 2 DOSISPHERE-01 trial (28 versus 28 treated patients with a tumour of 7 cm or larger; Garin et al., Lancet Gastroenterol Hepatol 2021).",
    pak(oud_en, "A higher tumour-absorbed dose"),
    "In the prospective French PROACTIF cohort (989 patients, 57.9% BCLC C), median overall survival was <b>21.8 months</b>, with 16.8 months at an index lesion dose below 200 Gy versus 26.0 months at 200 Gy or more (p<0.001); 10.7% subsequently underwent curative-intent surgery (Guiu et al., EClinicalMedicine 2026).",
    pak(oud_en, "In macrovascular invasion"),
    pak(oud_en, "Combination with immune checkpoint"),
    pak(oud_en, "Adding microbubble"),
] if not any(x.startswith('Radiation segmentectomy bij solitaire HCC tot 8 cm') for x in oud_nl) else None
if nieuw_en is not None:
    nl['results'], en['results'] = nieuw_nl, nieuw_en

# ---------- Wanneer geschikt / Beperkingen / Alternatieven ----------
nl['crit'] = [
    "Solitaire tumor zonder mogelijkheid tot resectie: <b>radiation segmentectomy</b> als ablatief bedoeld alternatief voor thermale ablatie, ook bij ongunstige ligging of een tumor groter dan 3 cm.",
    "Intermediair HCC (BCLC B), vooral bij grotere of ongunstig gelegen tumoren.",
    "Segmentale of lobaire <b>portaveneuze tumorinvasie</b> (Vp1 tot 3), waar TACE minder geschikt is.",
    "Behouden leverfunctie en een aanvaardbare longshunt op de voorbereidende MAA-scan.",
    "Ook voor downstaging of bridging naar levertransplantatie; beoordeling in een lever-MDO.",
]
en['crit'] = [
    "Solitary tumour not amenable to resection: <b>radiation segmentectomy</b> as an ablative-intent alternative to thermal ablation, also for unfavourable locations or tumours larger than 3 cm.",
    "Intermediate HCC (BCLC B), especially for larger or unfavourably located tumours.",
    "Segmental or lobar <b>portal venous tumour invasion</b> (Vp1 to 3), where TACE is less suitable.",
    "Preserved liver function and an acceptable lung shunt on the preparatory MAA scan.",
    "Also for downstaging or bridging to liver transplantation; assessment in a liver MDT.",
]
nl['lim'] = [
    "Bij lokaal gevorderd HCC geen overlevingswinst boven of naast sorafenib (zie de vergelijkingen) en geen rol bij extrahepatische ziekte; de plaats naast immuuntherapie is niet gerandomiseerd onderzocht.",
    "Uitgebreide voorbereiding nodig (MAA-mapping, dosimetrie, berekening van de longshunt), meestal in twee sessies.",
    "Risico op radio-embolisatie-geïnduceerde leverschade bij grote behandelvolumes of beperkte reserve.",
    "Beschikbaarheid, kosten en logistiek (nucleaire geneeskunde) beperken de toegankelijkheid.",
]
en['lim'] = [
    "In locally advanced HCC no survival benefit over or added to sorafenib (see the comparisons) and no role in extrahepatic disease; its place alongside immunotherapy has not been tested in randomised trials.",
    "Extensive work-up needed (MAA mapping, dosimetry, lung-shunt calculation), usually in two sessions.",
    "Risk of radioembolization-induced liver injury with large treatment volumes or limited reserve.",
    "Availability, cost and logistics (nuclear medicine) limit access.",
]
nl['alts'] = [
    ["TACE", "Standaardbehandeling bij intermediair HCC (BCLC B) en breed beschikbaar, zonder voorbereidende mapping."],
    ["Thermale ablatie", "Behandeling van keuze bij vroeg HCC tot 3 cm als resectie niet kan; radiation segmentectomy komt in beeld bij ongunstige ligging of een grotere tumor."],
    ["Systeemtherapie", "Immuun- of doelgerichte therapie bij gevorderd HCC of extrahepatische ziekte."],
    ["Levertransplantatie / resectie", "Curatieve opties; TARE kan als brug of downstaging dienen."],
]
en['alts'] = [
    ["TACE", "Standard treatment for intermediate HCC (BCLC B) and widely available, without preparatory mapping."],
    ["Thermal ablation", "Treatment of choice for early HCC up to 3 cm when resection is not possible; radiation segmentectomy comes into view for unfavourable locations or a larger tumour."],
    ["Systemic therapy", "Immune or targeted therapy for advanced HCC or extrahepatic disease."],
    ["Liver transplantation / resection", "Curative options; TARE can serve as a bridge or downstaging."],
]
nl['date'] = 'Herzien: 19 dec 2026 · v1.1'
en['date'] = 'Reviewed: 19 Dec 2026 · v1.1'
c['bijgewerkt'] = DATUM
sla('content.json', c, compact=True)

# ---------- vergelijkingen-correcties ----------
vc = laad('pipeline/vergelijkingen-correcties.json')
for u, vs, reden in [
    (U['kim'], ['tace', 'tare'], 'TARE tegenover TACE als eerste behandeling op de transplantatiewachtlijst'),
    (U['dosi'], [], 'twee dosimetriestrategieen binnen TARE, geen vergelijking tussen behandelingen'),
    ('https://doi.org/10.1148/radiol.250083', [], 'TARE met of zonder microbubbel-radiosensitisatie, zelfde behandeling'),
    ('https://doi.org/10.3390/cancers18132039', [], 'yttrium-90 tegen holmium-166, beide radio-embolisatie'),
]:
    vc['pubs'][sl(u)] = {"vs": vs, "reden": reden, "door": "paginamodel hcc-tare " + DATUM}
sla('pipeline/vergelijkingen-correcties.json', vc)

# ---------- populatie ----------
pc = laad('pipeline/populatie-correcties.json')
pc.setdefault('pubs', {})
for u, v in [
    (U['legacy'], {"gmax": 8.0, "gmed": 2.7, "nmax": 1, "bewijs": ["Eligibility criteria included solitary HCC ≤ 8 cm", "the median tumor size was 2.7 cm (range: 1-8)"]}),
    (U['dosi'], {"gmin": 7.0, "bewijs": ["at least one measurable lesion 7 cm or more in size"]}),
    ('https://pubmed.ncbi.nlm.nih.gov/42468839/', {"gmin": 4.0, "bewijs": ["112 consecutive patients who underwent TARE for untreated HCC ≥ 4 cm"]}),
    ('https://doi.org/10.1007/s00270-025-04130-7', {"gmed": 2.6, "nmax": 1, "bewijs": ["Twenty tumors in 20 patients were treated, median size 2.6 [range 1.4-6.3] cm"]}),
    (U['trace'], {"geen": True}),
    (U['premiere'], {"geen": True}),
]:
    v["door"] = "ronde " + DATUM
    pc['pubs'][sl(u)] = v
sla('pipeline/populatie-correcties.json', pc)

# ---------- paginamodel, nagelopen, status ----------
pm = laad('pipeline/paginamodel.json')
for p in pm['paginas']:
    if p['id'] == KID:
        p['status'] = 'af'
        p['datum'] = DATUM
        p['voordelen'] = True
        p['notities'] = (
            "Richtlijnen: AASLD 2023 nagelezen (PMC10663390): gl_kort met statements 40 tot 44 en tabel 5 (ongeschiktheid voor Y90). "
            "BCLC 2026 (journal-of-hepatology.eu) en de Nederlandse module radioembolisatie (Richtlijnendatabase) gaven een toestemmingsfout bij ophalen: BCLC-gl_kort volgt het bestaande, concrete standpunt; de NL-module heeft een te algemeen standpunt en kreeg geen gl_kort (aanbevelingen nalezen). "
            "EASL: de site citeert de richtlijn van 2018; EASL publiceerde de nieuwe HCC-richtlijn in J Hepatol 2025;82:315-74 (doi 10.1016/j.jhep.2024.08.028, bevestigd via Guideline Central), maar de tekst was niet te openen (PubMed captcha): geen gl_kort, vermelding vervangen zodra leesbaar. "
            "Voordelencheck: onderbouwd zijn minder ernstige bijwerkingen dan sorafenib (SIRveNIB), minder behandelsessies dan TACE (Kim et al., J Hepatol 2026, register) en minder toxiciteit dan cTACE (PREMIERE), leversparend bij verhoogd bilirubine (Serhal et al., JVIR 2026, zonder vergelijkingsarm); kanttekening geen significant verschil in ernstige bijwerkingen tegen DEB-TACE (TRACE, Gogna) en meer toxiciteit bovenop sorafenib (SORAMIC). "
            "Niet te onderbouwen met vergelijkende getallen: opnameduur, verdoving, herstel, tijd tot systemische therapie. Kosten: alleen modelstudies gevonden (Rognoni et al., CVIR 2025, Italie: TARE over 2 jaar duurder dan DEB-TACE maar kosteneffectief, 1,52 tegen 2,94 sessies uit TRACE; systematische review Alonso et al., BMC Gastroenterol 2022; kostenanalyse percutane segmentectomie met historische vergelijkers, CVIR 2026, doi 10.1007/s00270-026-04647-5); niet opgenomen, conform hcc-tace en crc-ablatie. "
            "Ontdubbeld: TRACE en Park uit resultaten naar vgl_sam/vgl_res, SARAH uit lim, regel 'goed verdragen' zonder getal geschrapt, voorbereiding niet meer dubbel in crit en lim, uitkomst uit alts gehaald; pos.l leeg. PROACTIF-dosisregel toegevoegd aan resultaten. "
            "Mogelijk ontbrekende sleutelstudies: propensity-gematchte studie TARE met gepersonaliseerde dosimetrie tegen DEB-TACE (Hepatol Commun 2026, doi 10.1097/hc9.0000000000000935; in nieuw.json, aan de dagelijkse scan); EASL 2025 als richtlijn.")
sla('pipeline/paginamodel.json', pm)
nag = laad('pipeline/nagelopen.json')
nag[KID] = DATUM
sla('pipeline/nagelopen.json', nag)
print('klaar')

# ---------- gezien en status ----------
gz = laad('pipeline/gezien.json')
if not any((x.get('doi') or '').lower() == '10.1007/s00270-025-04214-4' for x in gz):
    gz.append({"doi": "10.1007/s00270-025-04214-4", "titel": "Cost–Benefit Analysis of Trans-Arterial Radio-Embolization with Y-90 Glass Microspheres Versus Drug-Eluting Bead Trans-Arterial Chemo-Embolization in Patients with Hepatocellular Carcinoma in Italy",
               "datum": DATUM, "kaart": KID, "besluit": "afgewezen", "reden": "zwak bewijs: modelstudie (partitioned survival, invoer uit TRACE), geen patientgegevens; TARE over 2 jaar duurder dan DEB-TACE maar kosteneffectief", "bron": "eigen"})
    sla('pipeline/gezien.json', gz)
st = laad('pipeline/status.json')
st.setdefault('rondes', {})['paginamodel'] = {"datum": DATUM, "geslaagd": True, "venster_van": DATUM, "venster_tot": DATUM, "bekeken": 32, "opgenomen": 0, "tekstwijzigingen": 14,
    "toelichting": "Inhaalslag paginamodel, run 4 van 19 december (kaartenronde): hcc-tare herzien. Kernboodschap zonder getallen en met de negatieve sorafenib-trials; Kracht van IR nieuw (SIRveNIB, Kim register, PREMIERE, Serhal) met kanttekening (TRACE, Gogna, SORAMIC); gl_kort voor AASLD (nagelezen) en BCLC (bestaand standpunt); vgl_sam voor TACE tegen TARE, TARE tegen systemisch en TARE plus sorafenib, vgl_res voor 8 studies; resultaten, crit, lim en alts ontdubbeld; PROACTIF-dosisregel; auteur en bewijskracht Kim et al. aangevuld; twee NL/EN-verschillen opgelost. Richtlijnendatabase, BCLC-pagina en EASL 2025-tekst niet te openen. Kostenstudies alleen modelstudies, niet opgenomen. Volgende open pagina: biopsie. Bronbestanden van 2026-12-18 (verslag.json)."}
sla('pipeline/status.json', st)
print('status bijgewerkt')
