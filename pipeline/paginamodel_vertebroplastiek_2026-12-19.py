#!/usr/bin/env python3
"""Inhaalslag paginamodel: vertebroplastiek (2026-12-19). Herhaalbaar: zet velden op een vaste waarde."""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
DATUM = '2026-12-19'
KID = 'vertebroplastiek'


def laad(p):
    return json.load(open(P(p), encoding='utf-8'))


def sla(p, d):
    with open(P(p), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write('\n')


def sl(u):
    return re.sub(r'^(https?://)?(www\.|dx\.)?', '', u.lower()).rstrip('/')


c = laad('content.json')
k = c['cards'][KID]
nl, en = k['nl'], k['en']

U_CAFE = 'https://www.thelancet.com/journals/lanonc/article/PIIS1470-2045(11)70008-0/abstract'
U_MATTIE = 'https://pubmed.ncbi.nlm.nih.gov/33958537/'
U_SADEGHI = 'https://pubmed.ncbi.nlm.nih.gov/29283901/'
U_ITAGAKI = 'https://doi.org/10.1016/j.jvir.2012.08.010'
U_BECKER = 'https://doi.org/10.1007/s00586-011-1692-y'
U_HU = 'https://doi.org/10.1055/s-0042-1758121'
U_ORGERA = 'https://link.springer.com/article/10.1007/s00270-013-0624-0'
U_SHAIK = 'https://doi.org/10.3390/healthcare13233101'
U_CORREIA = 'https://doi.org/10.1016/j.jbo.2026.100802'
U_NL = 'https://richtlijnendatabase.nl/richtlijn/wervelmetastasen/overview_-_spinal_metastases.html'
U_IMWG = 'https://www.nature.com/articles/s41408-019-0187-7'


def zet_samenvatting(url, tnl, ten):
    for taal, tekst in ((nl, tnl), (en, ten)):
        for lijst in ('core', 'latest'):
            for r in taal[lijst]:
                if sl(r[2]) == sl(url):
                    r[3] = tekst


# ---------- samenvattingen gecorrigeerd naar het abstract ----------
zet_samenvatting(U_CAFE,
    "<b>Opzet:</b> internationale gerandomiseerde trial (22 centra) bij 134 kankerpatiënten met 1 tot 3 pijnlijke wervelinzakkingsfracturen: ballonkyfoplastiek (n=70) tegen niet-chirurgische behandeling (n=64), niet geblindeerd; primair eindpunt de Roland-Morris-score (RDQ) op 1 maand; cross-over naar kyfoplastiek toegestaan na 1 maand. <b>Resultaten:</b> de RDQ daalde na kyfoplastiek van 17,6 naar 9,1 en bleef in de controlegroep gelijk (18,2 naar 18,0); behandeleffect -8,4 punten (95% BI -7,6 tot -9,2; p<0,0001). De meest voorkomende bijwerkingen in de eerste maand waren rugpijn (4 van 70 tegen 5 van 64) en een symptomatische wervelfractuur (2 tegen 3); één peroperatief myocardinfarct werd aan de anesthesie toegeschreven en één nieuwe fractuur aan het hulpmiddel. <b>Kanttekening:</b> open-label, geen sham-arm, gefinancierd door de fabrikant (Medtronic). <b>Betekenis:</b> de enige grote RCT bij kankerpatiënten; de auteurs concluderen dat kyfoplastiek pijn snel vermindert en de functie verbetert.",
    "<b>Design:</b> international randomised trial (22 sites) in 134 cancer patients with 1 to 3 painful vertebral compression fractures: balloon kyphoplasty (n=70) versus non-surgical management (n=64), unmasked; primary endpoint the Roland-Morris score (RDQ) at 1 month; crossover to kyphoplasty allowed after 1 month. <b>Results:</b> RDQ fell after kyphoplasty from 17.6 to 9.1 and was unchanged in the control group (18.2 to 18.0); treatment effect -8.4 points (95% CI -7.6 to -9.2; p<0.0001). The most common adverse events in the first month were back pain (4 of 70 versus 5 of 64) and symptomatic vertebral fracture (2 versus 3); one intraoperative myocardial infarction was attributed to anaesthesia and one new fracture to the device. <b>Caveat:</b> open-label, no sham arm, funded by the manufacturer (Medtronic). <b>Significance:</b> the only large RCT in cancer patients; the authors conclude that kyphoplasty rapidly reduces pain and improves function.")
zet_samenvatting(U_BECKER,
    "<b>Opzet:</b> retrospectieve Oostenrijkse kostenanalyse bij 244 patiënten met een osteoporotische (niet-oncologische) wervelfractuur: 134 ballonkyfoplastiek en 110 conservatief. <b>Resultaten:</b> conservatief behandelde patiënten hadden 1,62 keer zoveel heropnames (p=0,039) en een 1,09 keer langere opnameduur (p=0,046), zonder verschil in DRG-kosten (p=0,11) of sterfte (6,7% tegen 9,9%). <b>Betekenis:</b> osteoporotische populatie, ongecorrigeerd; niet zonder meer over te zetten naar maligne fracturen.",
    "<b>Design:</b> retrospective Austrian cost analysis in 244 patients with an osteoporotic (non-oncological) vertebral fracture: 134 balloon kyphoplasty and 110 conservative. <b>Results:</b> conservatively treated patients had 1.62 times as many readmissions (p=0.039) and a 1.09 times longer hospital stay (p=0.046), with no difference in DRG costs (p=0.11) or mortality (6.7% versus 9.9%). <b>Significance:</b> osteoporotic population, unadjusted; not directly transferable to malignant fractures.")

# ---------- kernboodschap ----------
nl['bl'] = ("Percutane cementaugmentatie (vertebroplastiek of ballonkyfoplastiek) is een pijnstillende en stabiliserende behandeling voor pijnlijke pathologische wervelinzakkingen door metastasen of multipel myeloom. "
            "De gerandomiseerde CAFE-trial toont bij kankerpatiënten een betere rugfunctie na 1 maand dan niet-chirurgische behandeling, en een meta-analyse van zeven RCT's bevestigt de pijnwinst (Mattie et al., Spine 2021).\n\n"
            "Cement behandelt de fractuur, niet de tumor: het is aanvullend op radiotherapie en systemische therapie.")
en['bl'] = ("Percutaneous cement augmentation (vertebroplasty or balloon kyphoplasty) is a pain-relieving and stabilising treatment for painful pathological vertebral collapse from metastases or multiple myeloma. "
            "The randomised CAFE trial shows better back function at 1 month than non-surgical management in cancer patients, and a meta-analysis of seven RCTs confirms the pain benefit (Mattie et al., Spine 2021).\n\n"
            "Cement treats the fracture, not the tumour: it complements radiotherapy and systemic therapy.")

# ---------- Kracht van IR ----------
nl['sterk'] = {"punten": [
    "<b>Minder belastend dan open chirurgie</b>: bij pathologische wervelfracturen door een maligniteit gaf percutane behandeling in Amerikaanse Medicare-data (451 patiënten) een kortere opname (4,1 dagen minder) en lagere totale kosten dan chirurgie; na chirurgie was de kans op overlijden hoger (OR 3,38) en op ontslag naar huis lager (OR 0,42). De groepen verschilden: de percutaan behandelde patiënten waren ouder (Itagaki et al., JVIR 2012).",
    "<b>Weinig klachten door complicaties</b>: in een systematische review van 76 studies (3234 patiënten) had 3,41% een symptomatische complicatie; cementlekkage kwam bij 20,7% voor, meestal zonder klachten, en longcementembolie bij 1,08% (Correia et al., J Bone Oncol 2026). In CAFE waren rugpijn (4 van 70 tegen 5 van 64) en een symptomatische wervelfractuur (2 tegen 3) in de eerste maand even vaak als bij niet-chirurgische behandeling."],
    "bronnen": [{"t": "Itagaki et al., JVIR 2012 (Medicare)", "u": U_ITAGAKI},
                {"t": "Correia et al., J Bone Oncol 2026 (complicaties)", "u": U_CORREIA},
                {"t": "CAFE (Berenson et al., Lancet Oncol 2011)", "u": U_CAFE}]}
en['sterk'] = {"punten": [
    "<b>Less burdensome than open surgery</b>: for pathological vertebral fractures from malignancy, percutaneous treatment in US Medicare data (451 patients) gave a shorter stay (4.1 fewer days) and lower total costs than surgery; after surgery the odds of death were higher (OR 3.38) and of discharge home lower (OR 0.42). The groups differed: percutaneously treated patients were older (Itagaki et al., JVIR 2012).",
    "<b>Few symptomatic complications</b>: in a systematic review of 76 studies (3234 patients) 3.41% had a symptomatic complication; cement leakage occurred in 20.7%, mostly without symptoms, and pulmonary cement embolism in 1.08% (Correia et al., J Bone Oncol 2026). In CAFE, back pain (4 of 70 versus 5 of 64) and symptomatic vertebral fracture (2 versus 3) in the first month were as frequent as with non-surgical management."],
    "bronnen": [{"t": "Itagaki et al., JVIR 2012 (Medicare)", "u": U_ITAGAKI},
                {"t": "Correia et al., J Bone Oncol 2026 (complications)", "u": U_CORREIA},
                {"t": "CAFE (Berenson et al., Lancet Oncol 2011)", "u": U_CAFE}]}

# ---------- per vergelijking ----------
nl['vgl_sam'] = {
    "cement|conservatief": "De gerandomiseerde CAFE-trial (134 kankerpatiënten) toont na ballonkyfoplastiek een betere rugfunctie op 1 maand dan na niet-chirurgische behandeling: een verschil van 8,4 punten op de Roland-Morris-score (p<0,0001); de trial was open-label en zonder sham-arm. Een meta-analyse van zeven RCT's (476 patiënten) vond effectgroottes voor pijn van 0,0 tot -5,1, met een klinisch relevant effect in vier van de zeven trials (Mattie et al., Spine 2021). Een eerdere review van negen trials beoordeelde het bewijs voor pijn als van lage kwaliteit; vertebroplastiek met chemotherapie gaf 3,01 punten minder pijn dan chemotherapie alleen (Sadeghi-Naini et al., Clin Spine Surg 2018).",
    "cement|chirurgie": "In Amerikaanse Medicare-data (451 patiënten met een pathologische wervelfractuur door een maligniteit) ging percutane behandeling samen met een kortere opname (4,1 dagen minder), lagere kosten en een lagere kans op overlijden dan open chirurgie (OR 3,38 na chirurgie), gecorrigeerd voor demografie en comorbiditeit maar niet voor de indicatie: chirurgie krijgen vooral patiënten met instabiliteit of neurologische uitval (Itagaki et al., JVIR 2012). Dit berust op één studie.",
    "cement+ablatie|cement": "Of ablatie iets toevoegt aan cement is onzeker. In een gerandomiseerde pilotstudie (67 patiënten) was de pijnscore na microgolfablatie plus vertebroplastiek op 6 en 12 maanden een halve punt lager (2,7 versus 3,2 en 3,5 versus 4,0), bij hogere kosten (Hu et al., 2022). Een kleine RCT bij multipel myeloom (36 patiënten) vond geen verschil in pijn na 6 weken (VAS 2,0 versus 2,3; Orgera et al., CVIR 2013), en een propensity-gematchte databasestudie bij longkanker (703 patiënten) geen verschil in sterfte, recidief of opioïdgebruik (Shaik et al., Healthcare 2025)."}
en['vgl_sam'] = {
    "cement|conservatief": "The randomised CAFE trial (134 cancer patients) shows better back function at 1 month after balloon kyphoplasty than after non-surgical management: a difference of 8.4 points on the Roland-Morris score (p<0.0001); the trial was open-label without a sham arm. A meta-analysis of seven RCTs (476 patients) found pain effect sizes from 0.0 to -5.1, with a clinically relevant effect in four of the seven trials (Mattie et al., Spine 2021). An earlier review of nine trials rated the evidence for pain as low quality; vertebroplasty with chemotherapy gave 3.01 points less pain than chemotherapy alone (Sadeghi-Naini et al., Clin Spine Surg 2018).",
    "cement|chirurgie": "In US Medicare data (451 patients with a pathological vertebral fracture from malignancy), percutaneous treatment was associated with a shorter stay (4.1 fewer days), lower costs and lower odds of death than open surgery (OR 3.38 after surgery), adjusted for demographics and comorbidity but not for indication: surgery is mainly given for instability or neurological deficit (Itagaki et al., JVIR 2012). This rests on a single study.",
    "cement+ablatie|cement": "Whether ablation adds anything to cement is uncertain. In a randomised pilot study (67 patients) the pain score after microwave ablation plus vertebroplasty was half a point lower at 6 and 12 months (2.7 versus 3.2 and 3.5 versus 4.0), at higher cost (Hu et al., 2022). A small RCT in multiple myeloma (36 patients) found no difference in pain at 6 weeks (VAS 2.0 versus 2.3; Orgera et al., CVIR 2013), and a propensity-matched database study in lung cancer (703 patients) found no difference in mortality, recurrence or opioid use (Shaik et al., Healthcare 2025)."}

nl['vgl_res'] = {
    sl(U_CAFE): "<span class=\"irplus\">Roland-Morris-score 8,4 punten beter op 1 maand</span> (95% BI 7,6 tot 9,2; p<0,0001): van 17,6 naar 9,1 na kyfoplastiek tegen 18,2 naar 18,0 in de controlegroep; open-label.",
    sl(U_MATTIE): "Effectgroottes voor pijn van 0,0 (95% BI -1,7 tot 1,7) tot -5,1 (95% BI -5,3 tot -4,9); klinisch relevant effect in vier van de zeven RCT's; cementlekkage 24%.",
    sl(U_SADEGHI): "Vertebroplastiek met chemotherapie tegen chemotherapie alleen: pijn 3,01 punten lager (95% BI -3,21 tot -2,80), bewijs van lage kwaliteit; kyfoplastiek beter dan niet-chirurgische behandeling.",
    sl(U_ITAGAKI): "<span class=\"irplus\">4,1 opnamedagen minder en lagere kosten</span> na percutane behandeling (p<0,001); na chirurgie meer sterfte (OR 3,38; p=0,016) en minder ontslag naar huis (OR 0,42); percutaan behandelde patiënten waren ouder.",
    sl(U_HU): "Pijn (VAS) op 6 maanden 2,7 versus 3,2 en op 12 maanden 3,5 versus 4,0 in het voordeel van de combinatie (p<0,01); tot 3 maanden verbeterde de pijn in geen van beide groepen significant; behandelkosten hoger (26.418 tegen 15.606 yuan).",
    sl(U_ORGERA): "Geen verschil in pijn: VAS na 6 weken 2,0 met RFA plus vertebroplastiek tegen 2,3 met vertebroplastiek alleen; technisch succes 100% in beide groepen.",
    sl(U_SHAIK): "Na matching geen verschil in sterfte na 1 jaar (RR 1,021), tumorrecidief (RR 0,989), neurologische complicaties (RR 1,052) of opioïdgebruik (RR 0,986)."}
en['vgl_res'] = {
    sl(U_CAFE): "<span class=\"irplus\">Roland-Morris score 8.4 points better at 1 month</span> (95% CI 7.6 to 9.2; p<0.0001): from 17.6 to 9.1 after kyphoplasty versus 18.2 to 18.0 in controls; open-label.",
    sl(U_MATTIE): "Pain effect sizes from 0.0 (95% CI -1.7 to 1.7) to -5.1 (95% CI -5.3 to -4.9); clinically relevant effect in four of the seven RCTs; cement leakage 24%.",
    sl(U_SADEGHI): "Vertebroplasty with chemotherapy versus chemotherapy alone: pain 3.01 points lower (95% CI -3.21 to -2.80), low-quality evidence; kyphoplasty better than non-surgical management.",
    sl(U_ITAGAKI): "<span class=\"irplus\">4.1 fewer inpatient days and lower costs</span> after percutaneous treatment (p<0.001); after surgery higher mortality (OR 3.38; p=0.016) and less discharge home (OR 0.42); percutaneously treated patients were older.",
    sl(U_HU): "Pain (VAS) at 6 months 2.7 versus 3.2 and at 12 months 3.5 versus 4.0 in favour of the combination (p<0.01); up to 3 months pain did not improve significantly in either group; higher treatment costs (26,418 versus 15,606 yuan).",
    sl(U_ORGERA): "No difference in pain: VAS at 6 weeks 2.0 with RFA plus vertebroplasty versus 2.3 with vertebroplasty alone; technical success 100% in both groups.",
    sl(U_SHAIK): "After matching no difference in 1-year mortality (RR 1.021), tumour recurrence (RR 0.989), neurological complications (RR 1.052) or opioid use (RR 0.986)."}

# ---------- richtlijnen ----------
for taal, tekst in (
        (nl, "<b>Bron:</b> de volledig herziene Nederlandse richtlijn Wervelmetastasen (Richtlijnendatabase, publicatie 05-06-2026). <b>Standpunt:</b> adviseert vertebroplastiek of kyfoplastiek te overwegen als pijnstillende behandeling bij pijnlijke wervelmetastasen (module Chirurgie), in het bijzonder bij mechanische pijn die niet reageert op gangbare pijnstillers en die het gevolg is van inzakking van alleen het wervellichaam of de dekplaat (module Pijnbestrijding). <b>Betekenis:</b> nationale referentie; de indicatiecriteria volgen het standpunt van het Zorginstituut (2025)."),
        (en, "<b>Source:</b> the fully revised Dutch guideline on Spinal Metastases (Richtlijnendatabase, published 05-06-2026). <b>Position:</b> advises considering vertebroplasty or kyphoplasty as a pain-relieving treatment for painful vertebral metastases (Surgery module), particularly for mechanical pain resistant to standard analgesics due to collapse of the vertebral body or endplate only (Pain management module). <b>Significance:</b> national reference; the indication criteria follow the Zorginstituut position (2025).")):
    for g in taal['guides']:
        if sl(g[2]) == sl(U_NL):
            g[3] = tekst

gk_nl = dict(nl.get('gl_kort') or {})
gk_en = dict(en.get('gl_kort') or {})
gk_nl[U_NL] = "Overweeg vertebroplastiek of kyfoplastiek als pijnstillende behandeling bij pijnlijke wervelmetastasen, in het bijzonder bij mechanische pijn door inzakking van alleen het wervellichaam of de dekplaat die niet reageert op gangbare pijnstillers. De indicatie volgt het standpunt van het Zorginstituut (2025)."
gk_en[U_NL] = "Consider vertebroplasty or kyphoplasty as a pain-relieving treatment for painful vertebral metastases, particularly for mechanical pain from collapse of the vertebral body or endplate only that does not respond to standard analgesics. The indication follows the Zorginstituut position (2025)."
gk_nl[U_IMWG] = "Beveelt cementaugmentatie (vertebroplastiek of kyfoplastiek) aan bij pijnlijke wervelfracturen door multipel myeloom."
gk_en[U_IMWG] = "Recommends cement augmentation (vertebroplasty or kyphoplasty) for painful vertebral fractures in multiple myeloma."
nl['gl_kort'], en['gl_kort'] = gk_nl, gk_en

# ---------- positie ----------
pos = c['pos'][KID]
pos['nl']['g'] = "De Nederlandse richtlijn Wervelmetastasen (2026) adviseert cementaugmentatie te overwegen bij mechanische pijn door inzakking van het wervellichaam die niet reageert op pijnstillers; IMWG beveelt haar aan bij myeloom. Aanvullend op radiotherapie en systemische therapie."
pos['en']['g'] = "The Dutch guideline on Spinal Metastases (2026) advises considering cement augmentation for mechanical pain from vertebral body collapse that does not respond to analgesics; the IMWG recommends it in myeloma. Complementary to radiotherapy and systemic therapy."
pos['nl']['l'] = ""
pos['en']['l'] = ""
pos['nl']['v'] = "Tegenover niet-chirurgische behandeling: Roland-Morris-score 8,4 punten beter op 1 maand (CAFE, RCT; Berenson et al., Lancet Oncol 2011, p<0,0001). Tegenover open chirurgie: kortere opname en lagere kosten (Itagaki et al., JVIR 2012)."
pos['en']['v'] = "Against non-surgical management: Roland-Morris score 8.4 points better at 1 month (CAFE, RCT; Berenson et al., Lancet Oncol 2011, p<0.0001). Against open surgery: shorter stay and lower costs (Itagaki et al., JVIR 2012)."

# ---------- wanneer geschikt ----------
nl['crit'] = [
    "Pijnlijke wervelmetastase, myeloomlokalisatie of pathologische inzakkingsfractuur die correspondeert met de klachten (bevestigd op MRI).",
    "Pijn vooral <b>mechanisch en axiaal</b>, onvoldoende reagerend op gangbare pijnstillers of conservatieve behandeling.",
    "Bij voorkeur een intacte achterste wervelwand; bij epidurale uitbreiding of aantasting van de achterwand zorgvuldige selectie en beeldsturing wegens <b>cementlekkage-risico</b>.",
    "Geen instabiliteit, ernstige epidurale compressie of neurologische uitval die eerst chirurgische stabilisatie of decompressie vraagt.",
    "Beoordeling in een MDO met radiotherapie en chirurgie, ook over de volgorde met bestraling en het eventueel toevoegen van ablatie."]
en['crit'] = [
    "Painful vertebral metastasis, myeloma lesion or pathological compression fracture matching the symptoms (confirmed on MRI).",
    "Pain mainly <b>mechanical and axial</b>, insufficiently responsive to standard analgesics or conservative management.",
    "Preferably an intact posterior vertebral wall; with epidural extension or posterior-wall involvement, careful selection and image guidance because of <b>cement-leak risk</b>.",
    "No instability, severe epidural compression or neurological deficit that first requires surgical stabilisation or decompression.",
    "Assessment in an MDT with radiotherapy and surgery, including the sequence with radiotherapy and whether to add ablation."]

# ---------- resultaten: themaregels zonder vergelijkingen ----------
nl['results'] = [
    "<b>Pijn en functie</b>: in een systematische review (3426 patiënten, overwegend niet-gerandomiseerd) daalde de pijnscore bij de eerste controle van 7,48 naar 3,00 na vertebroplastiek en van 7,05 naar 2,96 na kyfoplastiek; de ODI verbeterde van 74,68 naar 17,73 en van 66,02 naar 34,73 (Sorensen et al., Spine J 2019). In een prospectieve serie (115 patiënten) daalde de VAS mediaan 4 punten (Markmiller et al., 2015).",
    "<b>Combinatie met ablatie</b>: in een meta-analyse van 25 niet-vergelijkende studies (947 patiënten) daalde de pijnscore na RFA plus cement op korte termijn gemiddeld <b>4,82 punten</b> (95% BI 4,48 tot 5,16), met lokale tumorprogressie van 5% na 1 tot 6 maanden en 1% complicaties (Chen et al., NASS Journal 2024). Of ablatie meer doet dan cement alleen staat onder Per vergelijking.",
    "<b>Volgorde met radiotherapie</b>: in een retrospectieve serie (180 patiënten) was het locoregionaal recidief lager als de bestraling vóór de cementaugmentatie viel (sHR 0,30; na propensity-score-matching 0,41); selectie kan meespelen (Jomy et al., J Neurosurg Spine 2026).",
    "<b>Veiligheid</b>: in een systematische review van 76 studies (3234 patiënten) gewogen 25,5% complicaties maar <b>3,41% symptomatisch</b>; cementlekkage 20,7% (meestal asymptomatisch, vaker gevonden bij CT-controle: 28,6% versus 11,9%) en longcementembolie 1,08% (Correia et al., J Bone Oncol 2026)."]
en['results'] = [
    "<b>Pain and function</b>: in a systematic review (3426 patients, mostly non-randomised) the pain score at first follow-up fell from 7.48 to 3.00 after vertebroplasty and from 7.05 to 2.96 after kyphoplasty; ODI improved from 74.68 to 17.73 and from 66.02 to 34.73 (Sorensen et al., Spine J 2019). In a prospective series (115 patients) VAS fell by a median of 4 points (Markmiller et al., 2015).",
    "<b>Combination with ablation</b>: in a meta-analysis of 25 non-comparative studies (947 patients) the pain score after RFA plus cement fell by a mean of <b>4.82 points</b> (95% CI 4.48 to 5.16) in the short term, with local tumour progression of 5% at 1 to 6 months and 1% complications (Chen et al., NASS Journal 2024). Whether ablation does more than cement alone is shown under By comparison.",
    "<b>Sequence with radiotherapy</b>: in a retrospective series (180 patients) locoregional recurrence was lower when radiotherapy preceded cement augmentation (sHR 0.30; after propensity score matching 0.41); selection may play a role (Jomy et al., J Neurosurg Spine 2026).",
    "<b>Safety</b>: in a systematic review of 76 studies (3234 patients) weighted 25.5% complications but <b>3.41% symptomatic</b>; cement leakage 20.7% (mostly asymptomatic, found more often with CT follow-up: 28.6% versus 11.9%) and pulmonary cement embolism 1.08% (Correia et al., J Bone Oncol 2026)."]

# ---------- beperkingen ----------
nl['lim'] = [
    "Cementaugmentatie behandelt pijn en stabiliteit, niet de tumor; tumorcontrole vraagt radiotherapie, ablatie of systemische therapie.",
    "Het gerandomiseerde oncologische bewijs is beperkt: CAFE was open-label, zonder sham-arm en door de fabrikant gefinancierd. Sham-gecontroleerde trials bij osteoporotische fracturen gaven wisselende resultaten.",
    "Niet bij een ongecorrigeerde stollingsstoornis of een actieve infectie of osteomyelitis van het niveau."]
en['lim'] = [
    "Cement augmentation treats pain and stability, not the tumour; tumour control requires radiotherapy, ablation or systemic therapy.",
    "Randomised oncological evidence is limited: CAFE was open-label, without a sham arm and funded by the manufacturer. Sham-controlled trials in osteoporotic fractures gave mixed results.",
    "Not with an uncorrected coagulopathy or an active infection or osteomyelitis at the level."]

# ---------- alternatieven ----------
nl['alts'] = [
    ["Percutane ablatie ± cementoplastie", "Wanneer naast stabilisatie ook lokale tumorcontrole gewenst is (RFA of cryoablatie, vaak met cement in dezelfde sessie). Zie de pagina over ablatie van wervelmetastasen."],
    ["Embolisatie van hypervasculaire metastasen", "Bij sterk doorbloede (niercel-, schildklier-)metastasen, preoperatief of palliatief. Zie de aparte pagina."],
    ["Radiotherapie / SBRT", "De standaardbehandeling voor pijnlijke wervelmetastasen en de basis van tumorcontrole; complementair aan cementaugmentatie, maar zonder directe mechanische stabilisatie."],
    ["Chirurgische stabilisatie / decompressie", "Bij instabiliteit, epidurale compressie met myelopathie of falen van minimaal invasieve behandeling."],
    ["Systemische therapie en botversterkers", "Systemische antitumortherapie plus bisfosfonaten of denosumab tegen skeletgerelateerde complicaties; niet gericht op acute mechanische pijn."]]
en['alts'] = [
    ["Percutaneous ablation ± cementoplasty", "When local tumour control is wanted alongside stabilisation (RFA or cryoablation, often with cement in the same session). See the page on ablation of vertebral metastases."],
    ["Embolization of hypervascular metastases", "For highly vascular (renal, thyroid) metastases, preoperatively or palliatively. See the separate page."],
    ["Radiotherapy / SBRT", "The standard treatment for painful vertebral metastases and the basis of tumour control; complementary to cement augmentation, but without immediate mechanical stabilisation."],
    ["Surgical stabilisation / decompression", "For instability, epidural compression with myelopathy, or failure of minimally invasive treatment."],
    ["Systemic therapy and bone-modifying agents", "Systemic anti-tumour therapy plus bisphosphonates or denosumab for skeletal-related events; not aimed at acute mechanical pain."]]

nl['date'] = 'Herzien: 19 dec 2026 · v1.2'
en['date'] = 'Reviewed: 19 Dec 2026 · v1.2'
c['bijgewerkt'] = DATUM
for lang, afk in (('Spine', 'Spine'), ('Clinical Spine Surgery', 'Clin Spine Surg'), ('Lancet Oncology', 'Lancet Oncol'), ('European Spine Journal', 'Eur Spine J')):
    c['afkortingen'].setdefault(lang, afk)
sla('content.json', c)

# ---------- vergelijkingen-correcties ----------
vc = laad('pipeline/vergelijkingen-correcties.json')
for key, vs, reden in [
        (sl(U_MATTIE), ["cement", "conservatief"], "meta-analyse van RCT's, augmentatie tegen vooral niet-chirurgische behandeling"),
        (sl(U_SADEGHI), ["cement", "conservatief"], "review van trials, augmentatie tegen niet-chirurgische behandeling"),
        (sl(U_ITAGAKI), ["cement", "chirurgie"], "percutane augmentatie tegen open chirurgie (Medicare)"),
        (sl(U_ORGERA), ["cement+rfa", "cement"], "RCT RFA plus vertebroplastiek tegen vertebroplastiek alleen bij myeloom"),
        (sl(U_BECKER), [], "osteoporotische fracturen, geen oncologische populatie; niet als vergelijking op deze pagina"),
        ("pubmed.ncbi.nlm.nih.gov/30822527", [], "review van overwegend niet-vergelijkende studies, uitkomsten voor en na"),
        ("doi.org/10.3171/2025.8.spine25764", [], "volgorde van radiotherapie en cement, geen vergelijking tussen behandelingen")]:
    vc['pubs'][key] = {"vs": vs, "reden": reden, "door": "paginamodel " + DATUM}
sla('pipeline/vergelijkingen-correcties.json', vc)

# ---------- vastleggen ----------
NOTITIE = ("Richtlijnen: Nederlandse richtlijn Wervelmetastasen (2026) nagelezen via de modules Chirurgie en Pijnbestrijding: beide adviseren vertebroplastiek of kyfoplastiek te overwegen; standpunt in guides bijgewerkt (stond 'komt beperkt aan bod') en gl_kort geschreven. Het indicatieprotocol (pdf-bijlage) en het Zorginstituut-standpunt 2025 niet geopend. "
           "CIRSE 2017 (Springer): alleen abstract en referenties leesbaar, geen aanbevelingen; standpunt te algemeen, geen gl_kort. IMWG 2019 (nature.com) en Annals of Oncology 2019 gaven een fout bij ophalen; IMWG-gl_kort volgt het bestaande, concrete standpunt; de Annals-publicatie lijkt een overzichtsartikel en geen richtlijn: geen gl_kort, nagaan of hij bij guides hoort. NASS AUC (2025) gl_kort bestond al. ESMO-richtlijn botgezondheid (2020) staat niet in guides: nagaan. "
           "Getallen gecorrigeerd naar het abstract: CAFE gaf een behandeleffect van 8,4 punten op de RDQ (stond 8,5 en p=0,0001); de pijnscore 3,8 tegen 0,3 op dag 7 staat niet in het abstract en is uit results, pos.v en de samenvatting gehaald (volledige tekst nalezen). Becker et al. (Eur Spine J 2011) betreft osteoporotische fracturen: samenvatting verduidelijkt en niet als vergelijking getoond. Myeloomserie AJNR 2008: abstract niet in de repo, getallen niet geverifieerd en niet in results. "
           "Kernboodschap: 'snelle en duurzame' en 'combinatie met RFA voegt lokale controle toe' weggehaald (te stellig; vergelijkende studies Hu, Orgera, Shaik laten weinig meerwaarde van ablatie zien). Namen INVEST, VERTOS IV en VAPOUR uit lim gehaald (niet op de pagina). "
           "Voordelencheck: onderbouwd zijn opname, kosten en sterfte tegenover open chirurgie (Itagaki, Medicare, groepen verschillend, kosten alleen als absoluut verschil zonder basis, dus niet relatief uit te drukken) en weinig symptomatische complicaties (Correia; CAFE bijwerkingen gelijk aan controle). Niet te onderbouwen met vergelijkende getallen: verdoving (sedatie tegen algehele anesthesie), herstel en terugkeer naar dagelijks leven, dagbehandeling (alleen Chew et al., Clin Radiol 2013: 8 van 11 poliklinisch onder sedatie, n=11, niet opgenomen), tijd tot radiotherapie of systemische therapie, weefseldiagnose in dezelfde sessie. Tegenover radiotherapie geen vergelijkende studie op de pagina; geen kanttekening waarin het alternatief beter scoorde op belasting. "
           "Kosten: kosteneffectiviteitsmodel Health Quality Ontario 2016 (ICER kyfoplastiek 33.471 en vertebroplastiek 17.870 CAD per QALY tegen niet-chirurgisch, PMID 27293494) gevonden in het archief; modelstudie, conform eerdere pagina's niet opgenomen. "
           "Mogelijk ontbrekende sleutelstudie: gerandomiseerde fase 2-trial radiotherapie tegen radiotherapie plus RFA en cement (Neuro Oncol 2025, doi 10.1093/neuonc/noaf231: geen verschil in pijnrespons na 3 maanden, 50 versus 48%), staat op wervel-ablatie maar niet op deze pagina; hoort bij de vergelijking cement+ablatie.")
pm = laad('pipeline/paginamodel.json')
for x in pm['paginas']:
    if x['id'] == KID:
        x.update({'status': 'af', 'datum': DATUM, 'notities': NOTITIE, 'voordelen': True})
pm['klaar'] = all(x['status'] != 'open' for x in pm['paginas'])
sla('pipeline/paginamodel.json', pm)
ng = laad('pipeline/nagelopen.json'); ng[KID] = DATUM; sla('pipeline/nagelopen.json', ng)
st = laad('pipeline/status.json')
st['rondes']['paginamodel'] = {"datum": DATUM, "geslaagd": True, "venster_van": DATUM, "venster_tot": DATUM, "bekeken": 1, "opgenomen": 0, "tekstwijzigingen": 14,
    "toelichting": "Inhaalslag paginamodel, run van 19 december (kaartenronde): vertebroplastiek herzien. Kernboodschap afgezwakt en zonder getallen; Kracht van IR nieuw (Itagaki, Correia, CAFE); vgl_sam voor cement tegen conservatief, tegen chirurgie en cement plus ablatie tegen cement, vgl_res voor 7 studies; gl_kort voor de Nederlandse richtlijn (nagelezen) en IMWG; CAFE-getallen gecorrigeerd naar het abstract (8,4 in plaats van 8,5; pijn 3,8 tegen 0,3 niet in abstract, weggehaald); results van 6 naar 4 themaregels, lim van 5 naar 3, crit en lim ontdubbeld. IMWG, Annals en CIRSE-aanbevelingen niet te openen. Volgende open pagina: hcc-ablatie. Bronbestanden van 2026-12-19 (verslag.json)."}
sla('pipeline/status.json', st)
print('ok')
