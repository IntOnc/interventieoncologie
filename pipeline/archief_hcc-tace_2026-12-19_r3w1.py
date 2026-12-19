#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart hcc-tace (ronde 3, werker 1): de volgende 40 open niveau-A-items (de laatste zeven
# van 2025, daarna 33 van 2024), na archief_hcc-tace_2026-12-19.py, _w2b.py en _r2.py.
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2024.json en 2025.json; volledige teksten
# waren voor deze items niet beschikbaar in data/archief/volledig. Eerste auteur uit het screeningrecord (PubMed).
# Sorteersleutel: maand niet in de bestanden, geschat uit de PMID-volgorde en het nummer van het blad.
import json, re, sys

DATUM = '2026-12-19'
KAART = 'hcc-tace'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='latest',
         titel='Survival in Patients With Recurrent Intermediate-Stage Hepatocellular Carcinoma: Sorafenib Plus TACE vs TACE Alone Randomized Clinical Trial',
         tijdschrift='JAMA Oncology', jaar=2024, doi='10.1001/jamaoncol.2024.1831', sk=202408, auteur='Fan et al.',
         score={'d': 'rct3', 'n': 162, 'mc': 1, 'cmp': 1},
         vs=['tace+systemisch', 'tace'], vsreden='sorafenib plus TACE tegenover TACE alleen bij intermediair recidief na resectie',
         nl="<b>Opzet:</b> open-label gerandomiseerde fase 3-trial in 5 Chinese ziekenhuizen (inclusie 2019 tot 2021) bij 162 patiënten met een intermediair recidief van HCC na R0-hepatectomie en microvasculaire invasie: TACE 'on demand' met sorafenib (81) of TACE alleen (81); primair eindpunt totale overleving (intention-to-treat), follow-up 24 maanden. <b>Resultaten:</b> mediane totale overleving 22,2 tegen 15,1 maanden (HR 0,55) en progressievrije overleving 16,2 tegen 11,8 maanden (HR 0,54), beide in het voordeel van de combinatie; objectieve respons (mRECIST) 80,2% tegen 58,0%; bijwerkingen van elke graad vaker met sorafenib, geen behandelingsgerelateerde sterfte. <b>Betekenis:</b> gerandomiseerd bewijs voor sorafenib bovenop TACE in een smalle groep met een hoog risico: een recidief na resectie met microvasculaire invasie. Open-label, uit één land en met 24 maanden follow-up; niet zonder meer over te zetten naar primair intermediair HCC, waar de trials met een tyrosinekinaseremmer op deze pagina geen overlevingswinst lieten zien.",
         en="<b>Design:</b> open-label randomised phase 3 trial in 5 Chinese hospitals (enrolment 2019 to 2021) of 162 patients with intermediate-stage recurrence of HCC after R0 hepatectomy and microvascular invasion: on-demand TACE with sorafenib (81) or TACE alone (81); primary end point overall survival (intention to treat), follow-up 24 months. <b>Results:</b> median overall survival 22.2 versus 15.1 months (HR 0.55) and progression-free survival 16.2 versus 11.8 months (HR 0.54), both in favour of the combination; objective response (mRECIST) 80.2% versus 58.0%; adverse events of any grade more frequent with sorafenib, no treatment-related deaths. <b>Meaning:</b> randomised evidence for sorafenib added to TACE in a narrow high-risk group: recurrence after resection with microvascular invasion. Open-label, from one country and with 24 months of follow-up; not directly transferable to primary intermediate HCC, where the tyrosine kinase inhibitor trials on this page showed no survival gain.",
         vgl_nl='Bij een intermediair recidief na R0-resectie met microvasculaire invasie (162 patiënten) mediane totale overleving 22,2 tegen 15,1 maanden met sorafenib bovenop TACE (HR 0,55) en progressievrije overleving 16,2 tegen 11,8 maanden (HR 0,54); open-label.',
         vgl_en='In intermediate-stage recurrence after R0 resection with microvascular invasion (162 patients) median overall survival 22.2 versus 15.1 months with sorafenib added to TACE (HR 0.55) and progression-free survival 16.2 versus 11.8 months (HR 0.54); open-label.',
         pop={'geen': True, 'bewijs': ['patients with recurrent intermediate-stage HCC after R0 hepatectomy with positive MVI'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Comparison of drug-eluting bead transarterial chemoembolization combined with apatinib versus drug-eluting bead transarterial chemoembolization for the treatment of unresectable hepatocellular carcinoma: a randomized, prospective, multicenter phase III trial',
         tijdschrift='Signal Transduction and Targeted Therapy', jaar=2024, doi='10.1038/s41392-024-02012-x', sk=202411, auteur='Duan et al.',
         score={'d': 'rct3', 'n': 243, 'mc': 1, 'cmp': 1},
         vs=['tace+systemisch', 'tace'], vsreden='DEB-TACE plus apatinib tegenover DEB-TACE alleen',
         nl='<b>Opzet:</b> gerandomiseerde prospectieve fase 3-trial in 12 Chinese centra bij 243 patiënten met niet-resectabel HCC: DEB-TACE plus apatinib (122) tegen DEB-TACE alleen (121); primair eindpunt progressievrije overleving. <b>Resultaten:</b> mediane progressievrije overleving 7,1 tegen 5,2 maanden en totale overleving 23,3 tegen 18,9 maanden (beide p<0,001); objectieve respons (mRECIST) 56,6% tegen 38,8% en ziektecontrole 89,3% tegen 80,2%; bij de tweede DEB-TACE vaker vernauwing en spasme van de leverslagader in de groep met apatinib. <b>Betekenis:</b> een tweede gerandomiseerde trial met apatinib bovenop TACE die een langere overleving vindt. Het stadium van de patiënten, blindering en hazard ratio\'s staan niet in het abstract; de winst in progressievrije overleving is bescheiden, en de arteriële veranderingen kunnen herhaalde TACE bemoeilijken.',
         en='<b>Design:</b> randomised prospective phase 3 trial in 12 Chinese centres of 243 patients with unresectable HCC: DEB-TACE plus apatinib (122) versus DEB-TACE alone (121); primary end point progression-free survival. <b>Results:</b> median progression-free survival 7.1 versus 5.2 months and overall survival 23.3 versus 18.9 months (both p<0.001); objective response (mRECIST) 56.6% versus 38.8% and disease control 89.3% versus 80.2%; at the second DEB-TACE more hepatic artery thinning and spasm in the apatinib group. <b>Meaning:</b> a second randomised trial with apatinib added to TACE that finds longer survival. Patient stage, blinding and hazard ratios are not given in the abstract; the gain in progression-free survival is modest, and the arterial changes may hamper repeat TACE.',
         vgl_nl='Mediane totale overleving 23,3 tegen 18,9 maanden en progressievrije overleving 7,1 tegen 5,2 maanden met apatinib bovenop DEB-TACE (243 patiënten; beide p<0,001); stadium en blindering niet in het abstract.',
         vgl_en='Median overall survival 23.3 versus 18.9 months and progression-free survival 7.1 versus 5.2 months with apatinib added to DEB-TACE (243 patients; both p<0.001); stage and blinding not given in the abstract.',
         pop={'geen': True, 'bewijs': ['patients with unresectable hepatocellular carcinoma (uHCC)'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Adjuvant Transarterial Chemoembolization With Sorafenib for Portal Vein Tumor Thrombus: A Randomized Clinical Trial',
         tijdschrift='JAMA Surgery', jaar=2024, doi='10.1001/jamasurg.2024.0506', sk=202406, auteur='Peng et al.',
         score={'d': 'rct3', 'n': 158, 'mc': 1, 'cmp': 1},
         vs=['tace+chirurgie', 'chirurgie'], vsreden='adjuvante TACE plus sorafenib tegenover sorafenib alleen na resectie bij portatrombus (sorafenib in beide armen)',
         nl='<b>Opzet:</b> gerandomiseerde multicentrische fase 3-trial in 5 Chinese ziekenhuizen (inclusie 2019 tot 2022) bij 158 patiënten met HCC en een tumortrombus in de vena portae (Cheng-graad I tot III) na resectie: adjuvante TACE met sorafenib tegen sorafenib alleen; primair eindpunt recidiefvrije overleving (intention-to-treat), mediane follow-up 28,4 maanden. <b>Resultaten:</b> mediane recidiefvrije overleving 16,8 tegen 12,6 maanden (HR 0,57; 95%-BI 0,39 tot 0,83; p=0,002) en totale overleving 30,4 tegen 22,5 maanden (HR 0,57; 95%-BI 0,36 tot 0,91; p=0,02); hand-voetsyndroom van graad 3 of 4 bij 29,1% tegen 30,4%, geen behandelingsgerelateerde sterfte. <b>Betekenis:</b> gerandomiseerd bewijs voor adjuvante TACE in een groep met een hoog recidiefrisico (portatrombus), anders dan bij TNM-stadium I tot II, waar adjuvante TACE in een fase 3-trial geen winst gaf (Ma et al.). De controle-arm met sorafenib alleen is geen erkende adjuvante standaard, en blindering staat niet in het abstract.',
         en='<b>Design:</b> randomised multicentre phase 3 trial in 5 Chinese hospitals (enrolment 2019 to 2022) of 158 patients with HCC and portal vein tumour thrombus (Cheng grade I to III) after resection: adjuvant TACE with sorafenib versus sorafenib alone; primary end point recurrence-free survival (intention to treat), median follow-up 28.4 months. <b>Results:</b> median recurrence-free survival 16.8 versus 12.6 months (HR 0.57; 95% CI 0.39 to 0.83; p=0.002) and overall survival 30.4 versus 22.5 months (HR 0.57; 95% CI 0.36 to 0.91; p=0.02); grade 3 or 4 hand-foot syndrome in 29.1% versus 30.4%, no treatment-related deaths. <b>Meaning:</b> randomised evidence for adjuvant TACE in a group at high risk of recurrence (portal vein thrombus), unlike TNM stage I to II, where adjuvant TACE gave no benefit in a phase 3 trial (Ma et al.). The control arm of sorafenib alone is not an established adjuvant standard, and blinding is not given in the abstract.',
         vgl_nl='Bij een portatrombus na resectie (158 patiënten) mediane recidiefvrije overleving 16,8 tegen 12,6 maanden (HR 0,57) en totale overleving 30,4 tegen 22,5 maanden (HR 0,57) met adjuvante TACE bovenop sorafenib; controle-arm sorafenib alleen.',
         vgl_en='With portal vein thrombus after resection (158 patients) median recurrence-free survival 16.8 versus 12.6 months (HR 0.57) and overall survival 30.4 versus 22.5 months (HR 0.57) with adjuvant TACE added to sorafenib; control arm sorafenib alone.',
         pop={'geen': True, 'bewijs': ['Eligible patients with hepatocellular carcinoma with Cheng grade I to III portal vein tumor thrombus'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Comparison of drug-eluting bead with conventional transcatheter arterial chemoembolization for hepatocellular carcinoma with portal vein tumor thrombus: a randomized clinical trial',
         tijdschrift='International Journal of Surgery', jaar=2024, doi='10.1097/js9.0000000000001691', sk=202409, auteur='Zhou et al.',
         score={'d': 'rct', 'n': 163, 'cmp': 1},
         vs=[], vsreden='twee TACE-technieken (DEB tegen conventioneel) bij portatrombus, geen vergelijking tussen behandelingen',
         nl='<b>Opzet:</b> gerandomiseerde eencentrumtrial in Zuidoost-China (2018 tot 2020) bij 163 patiënten met HCC en een tumortrombus in de vena portae: DEB-TACE (82) tegen conventionele TACE (81), 154 geanalyseerd; primair eindpunt progressievrije overleving, respons beoordeeld door een onafhankelijke commissie; systemische therapie was niet beperkt. <b>Resultaten:</b> mediane progressievrije overleving 6,0 tegen 4,0 maanden (HR 0,63; 95%-BI 0,42 tot 0,95; p=0,027), respons 66,2% tegen 46,8% en mediane totale overleving 12,0 tegen 8,0 maanden (p=0,039); bijwerkingen vergelijkbaar, vooral postembolisatiesyndroom. <b>Betekenis:</b> geeft bij portatrombus een voordeel voor DEB-TACE, anders dan PRECISION V bij intermediair HCC. Eencentrum, negen gerandomiseerde patiënten niet in de analyse, en aanvullende tyrosinekinaseremmers waren toegestaan en zelf een onafhankelijke prognostische factor.',
         en='<b>Design:</b> randomised single-centre trial in south-east China (2018 to 2020) of 163 patients with HCC and portal vein tumour thrombus: DEB-TACE (82) versus conventional TACE (81), 154 analysed; primary end point progression-free survival, response assessed by an independent review committee; systemic therapy was not restricted. <b>Results:</b> median progression-free survival 6.0 versus 4.0 months (HR 0.63; 95% CI 0.42 to 0.95; p=0.027), response 66.2% versus 46.8% and median overall survival 12.0 versus 8.0 months (p=0.039); similar adverse events, mainly post-embolisation syndrome. <b>Meaning:</b> gives a benefit for DEB-TACE in portal vein thrombus, unlike PRECISION V in intermediate HCC. Single-centre, nine randomised patients not analysed, and additional tyrosine kinase inhibitors were allowed and were themselves an independent prognostic factor.',
         vgl_nl=None, vgl_en=None,
         pop={'geen': True, 'bewijs': ['HCC patients with PVTT were randomized at a 1:1 ratio into the DEB-TACE or cTACE groups'], 'door': DOOR}),
]

# (pad, taal, oude tekst (deel), nieuwe tekst (deel))
VERVANG = [
    # 1. vgl_sam TACE plus systemisch tegen TACE: twee fase 3-trials met een tyrosinekinaseremmer erbij
    (('vgl_sam', 'tace+systemisch|tace'), 'nl',
     '28,9 tegen 24,0 maanden (HR 0,55; p=0,0005; Kan et al.).',
     '28,9 tegen 24,0 maanden (HR 0,55; p=0,0005; Kan et al.). Ook een Chinese multicentrische fase 3-trial met DEB-TACE plus apatinib (243 patiënten) gaf een langere mediane totale overleving: 23,3 tegen 18,9 maanden (Duan et al., Signal Transduct Target Ther 2024). Bij een intermediair recidief na R0-resectie met microvasculaire invasie verlengde sorafenib bovenop TACE in een open-label fase 3-trial (162 patiënten) de mediane totale overleving: 22,2 tegen 15,1 maanden (HR 0,55; Fan et al., JAMA Oncol 2024).'),
    (('vgl_sam', 'tace+systemisch|tace'), 'en',
     '28.9 versus 24.0 months (HR 0.55; p=0.0005; Kan et al.).',
     '28.9 versus 24.0 months (HR 0.55; p=0.0005; Kan et al.). A Chinese multicentre phase 3 trial with DEB-TACE plus apatinib (243 patients) also gave longer median overall survival: 23.3 versus 18.9 months (Duan et al., Signal Transduct Target Ther 2024). In intermediate-stage recurrence after R0 resection with microvascular invasion, sorafenib added to TACE prolonged median overall survival in an open-label phase 3 trial (162 patients): 22.2 versus 15.1 months (HR 0.55; Fan et al., JAMA Oncol 2024).'),
    # 2. vgl_sam adjuvante TACE: gerandomiseerde trial bij portatrombus
    (('vgl_sam', 'tace+chirurgie|chirurgie'), 'nl',
     'dan observatie (Ma et al., Hepatology 2025).',
     'dan observatie (Ma et al., Hepatology 2025). Bij een tumortrombus in de vena portae (Cheng-graad I tot III) gaf adjuvante TACE bovenop sorafenib na resectie in een fase 3-trial (158 patiënten) wel een langere recidiefvrije overleving (16,8 tegen 12,6 maanden; HR 0,57) en totale overleving (30,4 tegen 22,5 maanden; HR 0,57) dan sorafenib alleen (Peng et al., JAMA Surg 2024).'),
    (('vgl_sam', 'tace+chirurgie|chirurgie'), 'en',
     'compared with observation (Ma et al., Hepatology 2025).',
     'compared with observation (Ma et al., Hepatology 2025). With portal vein tumour thrombus (Cheng grade I to III), adjuvant TACE added to sorafenib after resection did give longer recurrence-free survival (16.8 versus 12.6 months; HR 0.57) and overall survival (30.4 versus 22.5 months; HR 0.57) than sorafenib alone in a phase 3 trial (158 patients; Peng et al., JAMA Surg 2024).'),
    # 3. results DEB-TACE tegen cTACE: trial bij portatrombus
    (('results', 1), 'nl',
     '(Lammer et al., CVIR 2010).',
     '(Lammer et al., CVIR 2010). Bij een tumortrombus in de vena portae gaf DEB-TACE in een Chinese gerandomiseerde eencentrumtrial (163 patiënten) wel een langere mediane progressievrije overleving (6,0 versus 4,0 maanden; HR 0,63) en totale overleving (12,0 versus 8,0 maanden) dan conventionele TACE (Zhou et al., Int J Surg 2024).'),
    (('results', 1), 'en',
     '(Lammer et al., CVIR 2010).',
     '(Lammer et al., CVIR 2010). With portal vein tumour thrombus, DEB-TACE did give longer median progression-free survival (6.0 versus 4.0 months; HR 0.63) and overall survival (12.0 versus 8.0 months) than conventional TACE in a Chinese randomised single-centre trial (163 patients; Zhou et al., Int J Surg 2024).'),
]

BESLUITEN = {
 # opgenomen
 '10.1001/jamaoncol.2024.1831': ('opgenomen', 'open-label fase 3-RCT (162), sorafenib plus TACE tegen TACE bij intermediair recidief na R0-resectie met MVI: mediane OS 22,2 tegen 15,1 mnd, HR 0,55; smalle hoog-risicogroep. Zelfde onderzoeksgroep als 10.1001/jamasurg.2024.0506 maar andere trial (NCT04103398 tegen NCT04143191)'),
 '10.1038/s41392-024-02012-x': ('opgenomen', 'multicentrische fase 3-RCT (243), DEB-TACE plus apatinib tegen DEB-TACE: mediane PFS 7,1 tegen 5,2 en OS 23,3 tegen 18,9 mnd; geen HR en stadium in abstract; vaker arteriele vernauwing bij tweede DEB-TACE. Mogelijke overlap met eerdere apatinibstudies gecontroleerd: andere trial (ChiCTR2000041170)'),
 '10.1001/jamasurg.2024.0506': ('opgenomen', 'fase 3-RCT (158), adjuvante TACE plus sorafenib tegen sorafenib na resectie bij portatrombus Cheng I tot III: RFS 16,8 tegen 12,6 mnd (HR 0,57), OS 30,4 tegen 22,5 mnd (HR 0,57); controle-arm geen erkende standaard; tegenwicht voor negatieve adjuvante trial Ma et al. bij TNM I tot II'),
 '10.1097/js9.0000000000001691': ('opgenomen', 'eencentrum-RCT (163) DEB-TACE tegen cTACE bij portatrombus: PFS 6,0 tegen 4,0 mnd (HR 0,63), OS 12,0 tegen 8,0 mnd; 9 niet geanalyseerd, TKI toegestaan; aanvulling op PRECISION V buiten BCLC B'),
 # 2025, rest
 '10.1159/000547723': ('gezien_archief', 'retrospectief gematcht (55 paren): resectie na klinische complete respons op TACE plus systemische therapie; vraag gaat over de vervolgbehandeling na conversie, niet over TACE; mogelijk overlappend cohort met 10.1016/j.ejso.2025.109588'),
 '10.2147/jhc.s506457': ('gezien_archief', 'retrospectief gematcht (294) TACE plus HAIC plus lenvatinib tegen TACE alleen buiten up-to-seven: OS 34,6 tegen 15,7 mnd; drievoudige combinatie tegen monotherapie, niet gerandomiseerd; gerandomiseerde trials HAIC tegen TACE en TACE plus systemisch staan op de pagina'),
 '10.2147/jhc.s537915': ('gezien_archief', 'retrospectief eencentrum adjuvante TACE bij CK19-positief HCC (453); smal subtype, subgroepen zonder correctie; gerandomiseerde adjuvante TACE-trial (Ma et al.) staat op de pagina'),
 '10.21037/tcr-2024-2585': ('afgewezen', 'geen getallen: predictiemodel (random forest) voor adjuvante TACE bij MVI, alleen p<0,05 in abstract'),
 '10.1111/hepr.14219': ('gezien_archief', 'target trial emulation: adjuvante TACE na echt curatieve resectie (DSA zonder aankleuring) geen significante winst (RFS HR 0,92, OS HR 0,86); zelfde conclusie als de fase 3-trial van Ma et al. op de pagina; aantal patienten niet in abstract'),
 '10.1245/s10434-025-17250-8': ('afgewezen', 'prognostische factoren spontane ruptuur van HCC; geen vergelijking van TACE met een alternatief (screening-kaart te ruim)'),
 '10.17998/jlc.2025.03.08': ('afgewezen', 'geen klinische studie: proteomics van stamcelmarkers in cellijnen'),
 # 2024
 '10.3389/fimmu.2024.1430196': ('gezien_archief', 'netwerkmeta van fase 3-RCTs eerstelijns gevorderd HCC (17 studies, 10322); vooral HAIC en systemisch; TACE plus lenvatinib (LAUNCH) staat op de pagina; hoort bij haic-hcc'),
 '10.1016/j.hpb.2024.02.003': ('afgewezen', 'zwak bewijs: meta van 30 grotendeels eenarmige studies, overleving als SMD en p-waarden in abstract onleesbaar'),
 '10.1016/j.pharmthera.2024.108634': ('gezien_archief', 'meta van 13 cohortstudies TACE plus lenvatinib plus PD-1 tegen diverse regimes, geen effectgrootten in abstract; LEAP-012 (RCT) staat op de pagina'),
 '10.4254/wjh.v16.i1.91': ('gezien_archief', 'meta (1 RCT en 4 retrospectief, 2780) sorafenib plus TACE tegen sorafenib: OS HR 0,65; gedomineerd door observationele data; SELECT-RCT en LAUNCH staan op de pagina'),
 '10.3389/fimmu.2024.1466113': ('gezien_archief', 'meta van 10 retrospectieve cohorten (1128) TACE plus lenvatinib met of zonder PD-1: OS HR 0,51; selectie, geen RCT; LEAP-012 staat op de pagina'),
 '10.1016/j.clinre.2024.102313': ('gezien_archief', 'meta (8 studies, 1513) DEB-TACE plus TKI: tegen DEB-TACE alleen geen verschil in subgroep, grote heterogeniteit; RCT-meta TKI (Peng et al.) staat op de pagina'),
 '10.3892/ol.2024.14534': ('gezien_archief', 'meta van 7 cohortstudies (1798) TACE plus TKI met of zonder camrelizumab; observationeel; RCT-meta Trovato et al. staat op de pagina'),
 '10.2478/acph-2024-0019': ('afgewezen', 'zwak bewijs: meta van "12 RCTs" bij portatrombus met 458 tegen 1288 patienten (onwaarschijnlijke verdeling voor RCTs), DCR-heterogeniteit 79,6%; betrouwbaarheid onduidelijk'),
 '10.1097/md.0000000000036865': ('afgewezen', 'buiten kaart: apatinib tegen sorafenib (systemische middelen), TACE in beide armen'),
 '10.14701/ahbps.24-009': ('gezien_archief', 'meta van 5 studies (1556) neoadjuvante TACE tegen directe resectie bij solitair groot HCC: geen significant verschil in OS of DFS, geen effectgrootten in abstract; past bij de tegenstrijdige cohorten in vgl_sam, voegt geen getal toe'),
 '10.25259/jcis_32_2024': ('afgewezen', 'zwak bewijs: meta CBCT-geleide TACE (8 studies) met inconsistente statistiek (OS OR 3,03, BI 1,65 tot 11,80 bij p=0,14)'),
 '10.1097/md.0000000000038037': ('gezien_archief', 'meta van 14 observationele studies (2144) TACE plus TKI met of zonder immuuntherapie; RCT-meta Trovato et al. en LEAP-012 staan op de pagina'),
 '10.3389/fonc.2024.1344798': ('gezien_archief', 'netwerkmeta van RCTs bij portatrombus (15 RCTs, 5236): HAIC-FO best; buiten indicatie van de pagina, hoort bij haic-hcc'),
 '10.3389/fonc.2024.1526268': ('gezien_archief', 'meta van 32 observationele studies (4367) DEB-TACE tegen cTACE: OS 3,54 mnd langer; observationeel, PRECISION V (RCT) staat op de pagina'),
 '10.15403/jgld-5159': ('gezien_archief', 'meta van 8 studies (2352) TACE plus apatinib plus PD-1 tegen niet-triple; observationeel, gemengde controle-armen'),
 '10.26355/eurrev_202401_35066': ('afgewezen', 'zwak bewijs: meta van 17 publicaties camrelizumab plus TACE met OS HR 2,60 in de verkeerde richting gerapporteerd; MINORS, gemengde controles'),
 '10.3389/fonc.2024.1354964': ('afgewezen', 'prognostisch model (TP-score) bij TACE, geen vergelijking van behandelingen (screening rct onjuist)'),
 '10.4251/wjgo.v16.i12.4728': ('gezien_archief', 'meta van 12 studies (1177) DEB-TACE tegen cTACE: alleen CR en 12-maandsoverleving iets beter; PRECISION V (RCT) staat op de pagina'),
 '10.5152/tjg.2024.23228': ('gezien_archief', 'meta van 7 cohortstudies (630) TACE plus HAIC tegen TACE, geen effectgrootten in abstract; RCT HAIC tegen TACE (Li et al., JCO 2022) staat op de pagina'),
 '10.1080/00365521.2024.2390025': ('uitgesteld', 'RCT (144) CalliSpheres DEB-TACE tegen cTACE: abstract in screening afgekapt (OS 18,2 tegen 14,6 mnd zonder p-waarde, tekst tussen < en > weggevallen); opnieuw beoordelen met volledig abstract'),
 '10.1186/s43046-024-00224-4': ('afgewezen', 'zwak bewijs: systematische review van 4 observationele studies (401) zonder meta-analyse'),
 '10.1002/14651858.cd013731.pub2': ('afgewezen', 'buiten kaart: gentherapie bij HCC (Cochrane); de enige trial met TACE (46) had onvoldoende data'),
 '10.1016/j.radonc.2024.110614': ('gezien_archief', 'meta (RCTs en PS-cohorten) SBRT tegen TACE: OS HR 0,83 (ns), lokale controle HR 0,25 voor SBRT, grote heterogeniteit; zelfde conclusie als de RCT-meta Kuehnle et al. (Cancer 2025) op de pagina; aantal patienten niet in abstract'),
 '10.62347/mbqj8679': ('afgewezen', 'zwak bewijs: gepoolde eenarmige studies (405) atezolizumab-bevacizumab plus TACE of HAIC, geen vergelijking'),
 '10.1007/s12094-024-03458-9': ('gezien_archief', 'Bayesiaanse netwerkmeta (21 studies, 2052) TACE, lenvatinib en PD-1: alleen rangkansen, overwegend observationeel; LEAP-012 staat op de pagina'),
 '10.1016/j.heliyon.2024.e30759': ('afgewezen', 'zwak bewijs: netwerkmeta van 35 cohorten naar NLR en cytostaticum, effectmaat onduidelijk (lnHR); ACE 500 (RCT cisplatine tegen epirubicine) staat op de pagina'),
 '10.1016/j.clinre.2024.102465': ('afgewezen', 'zwak bewijs: gepoolde eenarmige uitkomsten camrelizumab plus TACE (12 studies, 1123), geen vergelijking'),
 '10.1016/j.critrevonc.2024.104522': ('gezien_archief', 'netwerkmeta fase 3-RCTs systemische therapie eerste en tweede lijn; TACE alleen via LAUNCH, dat op de pagina staat'),
 '10.21037/jgo-24-497': ('gezien_archief', 'fase 2-RCT (38) TACE plus anlotinib tegen TACE: PFS 11,04 tegen 6,87 mnd (HR 0,46), OS niet bereikt; te klein, grotere fase 3-trials met TKI staan op de pagina'),
}


def zet(c, pad, taal, waarde=None):
    obj = c[taal]
    for p in pad[:-1]:
        obj = obj[p]
    if waarde is None:
        return obj[pad[-1]]
    obj[pad[-1]] = waarde


def main():
    titels = {}
    for jaar in ('2024', '2025'):
        for it in json.load(open(f'data/archief/screening/{jaar}.json'))['items']:
            if (it.get('doi') or '').lower() in BESLUITEN:
                titels.setdefault(it['doi'].lower(), it['titel'].rstrip('.'))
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
            c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], sc])
            c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], sc])
            wijz.append('pub ' + p['doi'])
        if p.get('vgl_nl'):
            c['nl']['vgl_res'].setdefault(norm(url), p['vgl_nl'])
            c['en']['vgl_res'].setdefault(norm(url), p['vgl_en'])

    for pad, taal, oud, nieuw in VERVANG:
        cur = zet(c, pad, taal)
        if nieuw in cur:
            continue
        if oud not in cur:
            sys.exit(f'ANKER NIET GEVONDEN: {pad}/{taal}: {oud[:60]}')
        zet(c, pad, taal, cur.replace(oud, nieuw, 1))
        wijz.append(f'{"/".join(map(str, pad))}/{taal}')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    for doi, (besluit, reden) in BESLUITEN.items():
        if doi.lower() in al:
            continue
        g.append({'doi': doi, 'titel': titels.get(doi.lower(), ''), 'datum': DATUM, 'kaart': KAART,
                  'besluit': besluit, 'reden': reden, 'bron': 'archief'})
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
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
