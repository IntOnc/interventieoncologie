#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart hcc-ablatie (werker 2, run r4): 40 open niveau-A-items
# (22 uit 2024, daarna de 18 met de hoogste score uit 2023), na aftrek van pipeline/gezien.json.
# Plus de bijgewerkte IMbrave050-publicatie (J Hepatol 2026, niveau B), meegenomen als recentste
# en meest complete rapportage van de trial (zelfde cohort als Qin et al., Lancet 2023).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json; voor deze
# items stond geen volledige tekst in data/archief/volledig. Eerste auteur uit het veld 'auteurs'
# van de screening; de maand in de sorteersleutel volgt de PubMed-invoerperiode.
import json, re, sys

DATUM = '2026-12-19'
KAART = 'hcc-ablatie'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='core',
         titel='Updated data from IMbrave050: Adjuvant atezolizumab plus bevacizumab for high-risk hepatocellular carcinoma',
         tijdschrift='Journal of Hepatology', jaar=2026, doi='10.1016/j.jhep.2026.01.006', sk=202601, auteur='Yopp et al.',
         score={'d': 'rct3', 'n': 668, 'mc': 1, 'cmp': 1, 't': 'A'},
         vs=['ablatie+systemisch', 'ablatie'], vsreden='adjuvant atezolizumab plus bevacizumab tegen actieve surveillance na resectie of ablatie',
         nl='<b>Opzet:</b> open-label gerandomiseerde fase 3-trial (IMbrave050) in 134 centra in 26 landen: 668 patiënten met een hoog recidiefrisico na curatief bedoelde resectie of ablatie, gerandomiseerd naar 12 maanden atezolizumab plus bevacizumab (334) of actieve surveillance (334); primair eindpunt recidiefvrije overleving. <b>Resultaten:</b> bij de eerste interim-analyse (mediane follow-up 17,4 maanden) een betere recidiefvrije overleving (HR 0,72; gecorrigeerd 95% BI 0,53 tot 0,98; p=0,012), met graad 3 of 4 bijwerkingen bij 41% tegen 13% (Qin et al., Lancet 2023). In deze bijgewerkte, post-hoc analyse bleef dat voordeel niet behouden (HR 0,90; 95% BI 0,72 tot 1,12) en waren de overlevingsgegevens nog onvolledig (HR 1,26; 95% BI 0,85 tot 1,87). <b>Betekenis:</b> net als sorafenib in STORM geeft adjuvante systemische therapie na ablatie of resectie geen blijvend recidiefvoordeel; de auteurs concluderen dat de baten-risicoverhouding adjuvant gebruik niet steunt. Het aandeel patiënten na ablatie staat niet in de abstracts; de trial is door de industrie gefinancierd.',
         en='<b>Design:</b> open-label randomised phase 3 trial (IMbrave050) in 134 centres in 26 countries: 668 patients at high risk of recurrence after curative-intent resection or ablation, randomised to 12 months of atezolizumab plus bevacizumab (334) or active surveillance (334); primary end point recurrence-free survival. <b>Results:</b> at the first interim analysis (median follow-up 17.4 months) recurrence-free survival was better (HR 0.72; adjusted 95% CI 0.53 to 0.98; p=0.012), with grade 3 or 4 adverse events in 41% versus 13% (Qin et al., Lancet 2023). In this updated, post hoc analysis that benefit was not sustained (HR 0.90; 95% CI 0.72 to 1.12) and overall survival data remained immature (HR 1.26; 95% CI 0.85 to 1.87). <b>Meaning:</b> as with sorafenib in STORM, adjuvant systemic therapy after ablation or resection gives no lasting recurrence benefit; the authors conclude that the benefit-risk profile does not support adjuvant use. The proportion of patients treated with ablation is not reported in the abstracts; the trial was industry funded.',
         pop={'geen': True, 'bewijs': ['patients with HCC who had high recurrence risk following curative-intent resection or ablation'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Ablative and non-surgical therapies for early and very early hepatocellular carcinoma: a systematic review and network meta-analysis',
         tijdschrift='Health Technology Assessment', jaar=2023, doi='10.3310/gk5221', sk=202312, auteur='Wade et al.',
         score={'d': 'meta_rct', 'n': 3700, 'cmp': 1, 't': 'C'},
         vs=[], vsreden='netwerkmeta-analyse van meerdere ablatieve en niet-chirurgische behandelingen, geen enkel paar',
         nl='<b>Opzet:</b> systematische review en netwerkmeta-analyse in opdracht van het Britse NIHR naar ablatieve en niet-chirurgische behandelingen bij HCC van 3 cm of kleiner: 37 gerandomiseerde trials met ruim 3700 patiënten, vooral uit China en Japan en de meeste met een hoog of enig risico op bias; aangevuld met niet-gerandomiseerde prospectieve vergelijkingen. <b>Resultaten:</b> voor de meeste vergelijkingen was de uitkomst onzeker. Percutane ethanolinjectie was slechter dan RFA voor totale overleving (HR 1,45; 95% CrI 1,16 tot 1,82), progressievrije overleving (HR 1,36; 95% CrI 1,11 tot 1,67) en lokaal recidief (RR 1,80; 95% CrI 1,19 tot 2,71). <b>Betekenis:</b> bevestigt thermale ablatie boven ethanolinjectie, maar laat zien dat de rangorde tussen RFA, microwave en andere technieken niet op robuust gerandomiseerd bewijs rust; volgens de auteurs volgt de keuze in het Verenigd Koninkrijk eerder de techniek en het gebruiksgemak dan sterk bewijs. Hetzelfde project verscheen ook als artikel in Cancer Medicine (South et al., 2023).',
         en='<b>Design:</b> systematic review and network meta-analysis commissioned by the UK NIHR of ablative and non-surgical therapies for HCC of 3 cm or smaller: 37 randomised trials with over 3700 patients, mostly from China and Japan and most at high or some risk of bias; supplemented with non-randomised prospective comparisons. <b>Results:</b> for most comparisons the result was uncertain. Percutaneous ethanol injection was worse than RFA for overall survival (HR 1.45; 95% CrI 1.16 to 1.82), progression-free survival (HR 1.36; 95% CrI 1.11 to 1.67) and local recurrence (RR 1.80; 95% CrI 1.19 to 2.71). <b>Meaning:</b> confirms thermal ablation over ethanol injection, but shows that the ranking of RFA, microwave and other techniques does not rest on robust randomised evidence; according to the authors, uptake in the United Kingdom follows technology and ease of use more than strong evidence. The same project was also published as an article in Cancer Medicine (South et al., 2023).',
         pop={'gmax': 3.0, 'bewijs': ['all current ablative and non-surgical therapies for patients with small hepatocellular carcinoma (≤ 3 cm)'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Loco-regional therapies competing with radiofrequency ablation in potential indications for hepatocellular carcinoma: a network meta-analysis',
         tijdschrift='Clinical and Molecular Hepatology', jaar=2023, doi='10.3350/cmh.2023.0131', sk=202307, auteur='Kim et al.',
         score={'d': 'meta_rct', 'n': 2793, 'cmp': 1, 't': 'C'},
         vs=['rfa+tace', 'rfa'], vsreden='netwerkmeta met RFA als referentie; hoofdbevinding TACE plus RFA tegen RFA alleen',
         nl='<b>Opzet:</b> netwerkmeta-analyse van 19 gerandomiseerde trials (2793 patiënten, 11 strategieën) naar niet-chirurgische lokale behandelingen bij HCC tot 5 cm zonder extrahepatische uitbreiding of vaatinvasie, met RFA als referentie. <b>Resultaten:</b> TACE plus RFA gaf een betere totale overleving dan RFA alleen (HR 0,52; 95% BI 0,33 tot 0,82) en een betere progressievrije overleving (HR 0,61; 95% BI 0,42 tot 0,88), maar geen betere lokale progressievrije overleving. Cryoablatie, microwave, laserablatie en protonentherapie gaven een vergelijkbare overleving als RFA; ethanol- of azijnzuurinjectie was op alle uitkomsten minder effectief. <b>Betekenis:</b> steunt TACE plus RFA bij HCC tot 5 cm, met de winst in minder recidief buiten de ablatiezone en niet in lokale controle. Het abstract noemt geen risico op bias of heterogeniteit, en de netwerkmeta-analyse van het NIHR (Wade et al., 2023) vond bij tumoren tot 3 cm vooral onzekere rangordes.',
         en='<b>Design:</b> network meta-analysis of 19 randomised trials (2793 patients, 11 strategies) of non-surgical local treatments for HCC up to 5 cm without extrahepatic spread or portal invasion, with RFA as reference. <b>Results:</b> TACE plus RFA gave better overall survival than RFA alone (HR 0.52; 95% CI 0.33 to 0.82) and better progression-free survival (HR 0.61; 95% CI 0.42 to 0.88), but not better local progression-free survival. Cryoablation, microwave, laser ablation and proton beam therapy gave survival similar to RFA; ethanol or acetic acid injection was less effective on all outcomes. <b>Meaning:</b> supports TACE plus RFA for HCC up to 5 cm, with the gain in less recurrence outside the ablation zone rather than in local control. The abstract reports neither risk of bias nor heterogeneity, and the NIHR network meta-analysis (Wade et al., 2023) found mostly uncertain rankings for tumours up to 3 cm.',
         pop={'gmax': 5.0, 'bewijs': ['loco-regional treatments for HCCs ≤5 cm with no extrahepatic spread or portal invasion'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Current use of percutaneous image-guided tumor ablation for the therapy of liver tumors: lessons learned from the registry of the German Society for Interventional Radiology and Minimally Invasive Therapy (DeGIR) 2018-2022',
         tijdschrift='European Radiology', jaar=2023, doi='10.1007/s00330-023-10412-w', sk=202311, auteur='Zensen et al.',
         score={'d': 'prosp', 'n': 7228, 'mc': 1, 'cmp': 1, 't': 'B'},
         vs=['mwa', 'rfa'], vsreden='registervergelijking microwave tegen RFA voor technisch succes en complicaties',
         nl='<b>Opzet:</b> prospectief bijgehouden register van de Duitse vereniging voor interventieradiologie (DeGIR), 2018 tot 2022: 7228 percutane leverablaties in 136 centra in Duitsland en Oostenrijk, voor 37,3% bij HCC en 60,3% bij levermetastasen (van de gevallen met bekende etiologie); mediane laesiegrootte 19 mm. <b>Resultaten:</b> technisch succes (volledige ablatie met marge) 91,8%, hoger na microwave dan na RFA (93,9% tegen 87,3%; p<0,0001). Complicaties bij 3,0%, vaker na microwave dan na RFA (4,0% tegen 0,9%; p<0,0001). <b>Betekenis:</b> de grootste Europese praktijkreeks laat een laag complicatiecijfer zien, met een afweging tussen technisch succes en complicaties tussen beide technieken. Vrijwillig register, HCC en metastasen samen, zonder lokale controle of overleving; de meta-analyse van prospectieve studies (Doppelt et al., Radiology 2026) vond geen verschil in majeure complicaties tussen RFA en microwave.',
         en='<b>Design:</b> prospectively maintained registry of the German Society for Interventional Radiology (DeGIR), 2018 to 2022: 7228 percutaneous liver ablations in 136 centres in Germany and Austria, 37.3% for HCC and 60.3% for liver metastases (of cases with known aetiology); median lesion size 19 mm. <b>Results:</b> technical success (complete ablation with margin) 91.8%, higher after microwave than after RFA (93.9% versus 87.3%; p<0.0001). Complications in 3.0%, more frequent after microwave than after RFA (4.0% versus 0.9%; p<0.0001). <b>Meaning:</b> the largest European practice series shows a low complication rate, with a trade-off between technical success and complications between the two techniques. Voluntary registry, HCC and metastases combined, without local control or survival; the meta-analysis of prospective studies (Doppelt et al., Radiology 2026) found no difference in major complications between RFA and microwave.',
         pop={'gmed': 1.9, 'bewijs': ['The median lesion diameter was 19 mm (IQR 12-27 mm)'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Comparison of Surgical Resection and Radiofrequency Ablation in Elderly Patients with Hepatocellular Carcinoma',
         tijdschrift='Digestive Diseases and Sciences', jaar=2024, doi='10.1007/s10620-023-08245-0', sk=202402, auteur='Kim et al.',
         score={'d': 'retro', 'n': 366, 'mc': 1, 'cmp': 1, 't': 'C'},
         vs=['rfa', 'chirurgie'], vsreden='RFA tegen resectie bij 65-plussers met HCC tot 3 cm, propensity-matching',
         nl='<b>Opzet:</b> Koreaanse landelijke cohortstudie (declaratiegegevens gekoppeld aan het kankerregister) bij patiënten van 65 jaar of ouder met HCC kleiner dan 3 cm: resectie (141) tegen RFA (225), vergeleken na propensity score matching. <b>Resultaten:</b> vóór matching waren de tumoren in de resectiegroep groter (2,1 tegen 1,7 cm) en vaker stadium II (62,4% tegen 33,8%). Na matching geen significant verschil in sterfte na RFA (HR 1,33; 95% BI 0,86 tot 2,06; p=0,19) of in leverspecifieke sterfte (p=0,13), maar een langere recidiefvrije overleving na resectie (p=0,03). <b>Betekenis:</b> wijst erop dat RFA bij ouderen met een HCC tot 3 cm geen significant kortere overleving geeft dan resectie, wel met meer recidief; tegenwicht bij de Europese studie bij 70-plussers met een veel lagere overleving na ablatie (Delvecchio et al., Surg Endosc 2024). Het betrouwbaarheidsinterval laat een klinisch relevant nadeel voor RFA open, de grootte van de gematchte groepen staat niet in het abstract en declaratiegegevens missen details over ligging en techniek.',
         en='<b>Design:</b> Korean nationwide cohort study (claims data linked to the cancer registry) of patients aged 65 years or older with HCC smaller than 3 cm: resection (141) versus RFA (225), compared after propensity score matching. <b>Results:</b> before matching, tumours in the resection group were larger (2.1 versus 1.7 cm) and more often stage II (62.4% versus 33.8%). After matching no significant difference in mortality after RFA (HR 1.33; 95% CI 0.86 to 2.06; p=0.19) or in liver-related mortality (p=0.13), but longer recurrence-free survival after resection (p=0.03). <b>Meaning:</b> suggests that in older patients with HCC up to 3 cm RFA does not give significantly shorter survival than resection, though with more recurrence; a counterweight to the European study in patients aged 70 or older with much lower survival after ablation (Delvecchio et al., Surg Endosc 2024). The confidence interval leaves room for a clinically relevant disadvantage of RFA, the size of the matched groups is not reported in the abstract, and claims data lack details on location and technique.',
         pop={'gmax': 3.0, 'bewijs': ['comparable for hepatocellular carcinoma (HCC) less than 3 cm in elderly individuals aged 65 years or older'], 'door': DOOR}),
]

# Tekstwijzigingen (2): lim (adjuvante behandeling) en de veiligheidsregel in results (DeGIR-register).
TEKST = {
    ('lim', 'nl'): ('HCC recidiveert vaak elders in de (cirrotische) lever; ablatie behandelt de lokale laesie, niet de onderliggende leverziekte.',
                    'HCC recidiveert vaak elders in de (cirrotische) lever; ablatie behandelt de lokale laesie, niet de onderliggende leverziekte. Een adjuvante behandeling waarvan bewezen is dat ze dat recidief vermindert, ontbreekt: sorafenib verbeterde de recidiefvrije overleving niet (STORM) en het aanvankelijke voordeel van atezolizumab plus bevacizumab bleef bij langere follow-up niet behouden (IMbrave050).'),
    ('lim', 'en'): ('HCC often recurs elsewhere in the (cirrhotic) liver; ablation treats the local lesion, not the underlying liver disease.',
                    'HCC often recurs elsewhere in the (cirrhotic) liver; ablation treats the local lesion, not the underlying liver disease. No adjuvant treatment has been shown to reduce that recurrence: sorafenib did not improve recurrence-free survival (STORM) and the initial benefit of atezolizumab plus bevacizumab was not sustained with longer follow-up (IMbrave050).'),
    ('results', 'nl'): ('zonder verschil tussen RFA en microwave (3,21% tegen 2,65%; p=0,41) (Doppelt et al., Radiology 2026).',
                        'zonder verschil tussen RFA en microwave (3,21% tegen 2,65%; p=0,41) (Doppelt et al., Radiology 2026). In het Duits-Oostenrijkse DeGIR-register (7228 leverablaties, HCC en metastasen) waren complicaties wel vaker na microwave dan na RFA (<b>4,0% tegen 0,9%</b>; p<0,0001), bij een hoger technisch succes (93,9% tegen 87,3%) (Zensen et al., Eur Radiol 2023).'),
    ('results', 'en'): ('with no difference between RFA and microwave (3.21% versus 2.65%; p=0.41) (Doppelt et al., Radiology 2026).',
                        'with no difference between RFA and microwave (3.21% versus 2.65%; p=0.41) (Doppelt et al., Radiology 2026). In the German-Austrian DeGIR registry (7228 liver ablations, HCC and metastases) complications were more frequent after microwave than after RFA (<b>4.0% versus 0.9%</b>; p<0.0001), with higher technical success (93.9% versus 87.3%) (Zensen et al., Eur Radiol 2023).'),
}

# Correctie automatische vergelijking van een bestaande publicatie op de kaart.
VGL_EXTRA = {
    'doi.org/10.7759/cureus.117078': {'vs': ['mwa', 'rfa'], 'reden': 'meta-analyse microwave tegen RFA (automatisch ten onrechte mwa+rfa)', 'door': DOOR},
}

BESLUITEN = {
 # 2024
 '10.1007/s10620-023-08245-0': ('opgenomen', 'Koreaans landelijk cohort, 65 jaar of ouder, HCC <3 cm, PSM: sterfte na RFA niet significant anders dan na resectie (HR 1,33; 95% BI 0,86 tot 2,06), RFS beter na resectie (p=0,03); tegenwicht bij Delvecchio (Surg Endosc 2024); latest'),
 '10.5582/bst.2024.01224': ('gezien_archief', 'herhaalde laparoscopische resectie tegen RFA bij recidief (76 paren na PSM): OS en DFS beter na resectie, korter opname na RFA; abstract zonder overlevingsgetallen; de RCT bij laat recidief (Zhang, Radiology 2025) op de pagina is sterker'),
 '10.1159/000536518': ('afgewezen', 'verkeerde populatie: groot onresectabel HCC (≥7 cm) met TACE plus lenvatinib en daarna MWA, eenarmig fase 2 (43); hoort bij TACE-combinaties, niet bij curatieve ablatie'),
 '10.21037/tcr-23-1939': ('gezien_archief', 'eencentrum Beijing, RFA tegen MWA bij cirrose (268 paren): RFS en OS beter na RFA, maar abstract zonder getallen; tegenstrijdig met de meta-analyse van Ortiz (Cureus 2026) en Vietti Violi (RCT) op de pagina; signaal, niet sterk genoeg'),
 '10.1016/j.ijrobp.2024.10.040': ('gezien_archief', 'eenarmige fase 2 SBRT (STRSPH, 34 geanalyseerd): 3-jaars lokale controle 93%; vroegtijdig gestopt; STEREO (RCT) en Bae (meta) op de pagina zijn sterker'),
 '10.1080/02656736.2024.2331704': ('gezien_archief', 'prospectief eencentrum (52 pt) RFA met simulatiesoftware: LTP 3,9% na 1 jaar en 20,2% na 2 jaar; techniekserie, voegt niets toe'),
 '10.1002/cam4.7068': ('gezien_archief', 'laparoscopische resectie tegen RFA bij HCC in de lobus caudatus (31 paren): RFS en OS beter na resectie; klein, bijzondere ligging; lim noemt ongunstige ligging al'),
 '10.1111/hepr.14089': ('afgewezen', 'verkeerde populatie: intermediair HCC (BCLC B), lenvatinib met sequentiële RFA tegen lenvatinib alleen, 25 tegen 50 na PSM'),
 '10.3389/fonc.2024.1392495': ('gezien_archief', 'retrospectief eencentrum RFA met of zonder TACE binnen Milaan (135): 5-jaars LRFS 30,0%, geen voordeel van TACE; Peng (JCO 2013, RCT) en Kim (Clin Mol Hepatol 2023, NMA) op de pagina zijn sterker'),
 '10.3390/jcm13072128': ('afgewezen', 'geen kaart: endoportale RFA met stent bij portale tumortrombus'),
 '10.14218/jcth.2023.00559': ('afgewezen', 'biomarkerstudie (bloedsignatuur voor recidief na RFA), geen behandelvergelijking'),
 '10.1159/000538455': ('afgewezen', 'biomarkerstudie (APC-methylering) na ablatie bij BCLC B, geen behandelvergelijking'),
 '10.1186/s12885-024-12396-2': ('gezien_archief', 'eencentrum adjuvante TACE na herhaalde resectie of RFA bij vroeg recidief (225): geen verschil in RFS (p=0,897) of OS na PSM; geen ablatievraag in engere zin'),
 '10.1016/j.crad.2024.08.020': ('gezien_archief', 'TACE-MWA tegen herhaalde resectie bij recidief ≤3 cm, 19 paren: geen verschil; te klein, de RCT van Zhang (Radiology 2025) op de pagina is sterker'),
 '10.1007/s00261-024-04543-x': ('gezien_archief', 'prognostische studie (346 HCC): fibrose van het peritumorale parenchym beschermt tegen LTP; raakt de kaarttekst niet'),
 '10.1016/j.acra.2024.01.015': ('afgewezen', 'verkeerde populatie: groot HCC buiten up-to-seven, TACE plus lenvatinib plus MWA (28 tegen 36)'),
 '10.1080/20450923.2024.2403331': ('gezien_archief', 'resectie tegen RFA bij solitair HCC ≤2 cm: OS en RFS beter na resectie na PSM, maar abstract zonder aantallen of getallen; de meta-analyse van Yang (Int J Surg 2025) op de pagina toont dit cohortsignaal ook bij ≤2 cm'),
 '10.1016/j.clinre.2024.102298': ('gezien_archief', 'cryoablatie tegen MWA bij perivasculair HCC (32 paren): OS gelijk, minder pijn na cryo; klein, cryo bij HCC niet gangbaar'),
 '10.1016/j.acra.2024.04.025': ('gezien_archief', 'eencentrum cryoablatie op risicolocaties (95 paren): complete ablatie 71,7% na 24 maanden, gelijk aan niet-risicolocaties; cryo bij HCC niet gangbaar, RCT van Wang (Hepatology 2015) op de pagina'),
 '10.4251/wjgo.v16.i8.3481': ('afgewezen', 'verkeerde populatie: gevorderd HCC, HAIC plus camrelizumab en apatinib met of zonder MWA'),
 '10.1016/j.adro.2024.101441': ('afgewezen', 'buiten kaart: kosteneffectiviteit koolstofionen tegen TACE (34 pt)'),
 '10.2147/jhc.s455411': ('gezien_archief', 'TACE-MWA tegen chirurgie bij 70-plussers met recidief 3,1 tot 7 cm (43 tegen 33, IPTW): DFS en OS beter na TACE-MWA; klein, grote baselineverschillen, buiten de 3 cm-indicatie'),
 # 2023
 '10.1002/cam4.6643': ('gezien_archief', 'zelfde NIHR-netwerkmeta-analyse als Wade (Health Technol Assess 2023), dat als meest complete versie is opgenomen'),
 '10.1016/s0140-6736(23)01796-8': ('gezien_archief', 'IMbrave050 primaire analyse (668, RFS HR 0,72; p=0,012); opgenomen is de bijgewerkte analyse (Yopp, J Hepatol 2026) waarin het voordeel niet behouden bleef (HR 0,90); beide in de samenvatting'),
 '10.1016/j.jhep.2026.01.006': ('opgenomen', 'IMbrave050 bijgewerkt: RFS HR 0,90 (95% BI 0,72 tot 1,12), OS HR 1,26, voordeel niet behouden; naast STORM in core; lim aangevuld'),
 '10.1016/j.heliyon.2023.e18591': ('afgewezen', 'zwak bewijs: meta-analyse Chinese kruidengeneeskunde plus RFA, surrogaateindpunten, niet gangbaar'),
 '10.3310/gk5221': ('opgenomen', 'NIHR-netwerkmeta-analyse van 37 RCT (ruim 3700 pt), HCC ≤3 cm: PEI slechter dan RFA (OS HR 1,45), overige rangordes onzeker; latest'),
 '10.1016/j.clon.2023.07.002': ('gezien_archief', 'netwerkmeta SBRT, resectie en RFA (45 studies, vooral niet-gerandomiseerd): SBRT betere 1-jaars DPFS dan RFA, minder ernstige complicaties; Bae (Clin Mol Hepatol 2026) en STEREO op de pagina zijn sterker'),
 '10.3350/cmh.2023.0131': ('opgenomen', 'netwerkmeta 19 RCT (2793 pt), HCC ≤5 cm: TACE plus RFA betere OS dan RFA (HR 0,52), overige thermale technieken gelijk; latest'),
 '10.4103/jmas.jmas_344_22': ('gezien_archief', 'meta-analyse MWA tegen RFA (6 studies, 894 pt): betere RFS en OS na MWA; de grotere meta-analyse van Ortiz (Cureus 2026, 38 studies) op de pagina'),
 '10.1177/02841851231187638': ('gezien_archief', 'meta-analyse fusiebeeldvorming tegen echo-geleiding (15 studies): minder complicaties (RR 0,70) en LTP (RR 0,61), gelijke technische effectiviteit; techniekvraag, vooral cohorten'),
 '10.14701/ahbps.23-090': ('afgewezen', 'geen ablatievraag: meta-analyse van behandelvertraging bij HCC'),
 '10.3390/jcm12155006': ('afgewezen', 'zwak bewijs: gepoolde enkelarmige overlevingscijfers van resectie, RFA en MWA (1989 tot 2019), geen vergelijkende analyse'),
 '10.1158/1078-0432.ccr-23-0410': ('afgewezen', 'geen kaart: subtotale ablatie plus toripalimab bij voorbehandeld onresectabel HCC (gerandomiseerd fase 1/2)'),
 '10.1016/j.jhepr.2023.100699': ('gezien_archief', 'SORAMIC-ablatiearm (103 gerandomiseerd, vroegtijdig gestopt): adjuvant sorafenib geen langere TTR (HR 1,1); STORM (1114) op de pagina toont hetzelfde sterker'),
 '10.1016/j.ejrad.2023.111120': ('gezien_archief', 'SORAMIC-nevenstudie MRI-kenmerken (88): lokaal recidief 22,2% boven 3 cm tegen 4,5%; bevestigt de 3 cm-grens in crit en lim'),
 '10.20524/aog.2023.0812': ('gezien_archief', 'meta-analyse brugbehandeling voor transplantatie binnen Milaan (26 retrospectieve studies): geen verschil in uitval of 5-jaarsoverleving; niet ablatiespecifiek, crit noemt de brugfunctie'),
 '10.3390/cancers15133467': ('afgewezen', 'geen kaart: lokale behandeling (vooral radiotherapie) van extrahepatische oligometastasen van HCC'),
 '10.3390/cancers15030926': ('afgewezen', 'geen ablatievraag: suppletie met vertakte aminozuren bij locoregionale therapie'),
 '10.1055/a-2203-2733': ('gezien_archief', 'kleine RCT MWA tegen RFA (50 pt): LTP 4% tegen 16% (p=0,06), DFS 24,5 tegen 13,4 maanden; Vietti Violi (RCT) en de meta-analyse van Ortiz op de pagina zijn sterker'),
 '10.1007/s00330-023-10412-w': ('opgenomen', 'DeGIR-register (7228 leverablaties, 136 centra): complicaties 4,0% na MWA tegen 0,9% na RFA, technisch succes 93,9% tegen 87,3%; grootste Europese praktijkreeks; latest en veiligheidsregel in results'),
}

SCREENING_JAREN = (2023, 2024, 2026)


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
            sys.exit(f"TITEL WIJKT AF: {p['doi']}")

    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        if norm(url) in bestaand:
            continue
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], p['score']])
        c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], p['score']])
        wijz.append('pub ' + p['doi'])

    for (veld, taal), (oud, nieuw) in TEKST.items():
        lst = c[taal][veld]
        if any(nieuw in x for x in lst):
            continue
        idx = [i for i, x in enumerate(lst) if isinstance(x, str) and oud in x]
        if len(idx) != 1:
            sys.exit(f'TEKST NIET EENDUIDIG GEVONDEN ({veld}/{taal}): {len(idx)}')
        lst[idx[0]] = lst[idx[0]].replace(oud, nieuw)
        wijz.append(f'{veld}/{taal}')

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
    with open('pipeline/populatie-correcties.json', 'w') as f:
        json.dump(pc, f, ensure_ascii=False, indent=1); f.write('\n')

    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': p['vs'], 'reden': p['vsreden'], 'door': DOOR})
    for k, v in VGL_EXTRA.items():
        vc['pubs'].setdefault(k, v)
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN))


if __name__ == '__main__':
    main()
