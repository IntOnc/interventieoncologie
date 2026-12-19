#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart thyroid-ablatie (werker 2, tweede portie). Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json (geen volledige tekst beschikbaar).
import json, re, sys, glob

DATUM = '2026-12-19'
KAART = 'thyroid-ablatie'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- publicaties
PUBS = [
    dict(lijst='latest', titel='Ablative Technologies for Thyroid Nodules: A Health Technology Assessment',
         tijdschrift='Ontario Health Technology Assessment Series', jaar=2026, url='https://pubmed.ncbi.nlm.nih.gov/42311839/',
         sk=202601, auteur=None, score={'d': 'meta', 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> health technology assessment van Ontario Health met GRADE: 4 systematische reviews en 1 gerandomiseerde trial over ablatie bij symptomatische benigne en cysteuze noduli, autonoom functionerende noduli en klein laag-risico papillair carcinoom, aangevuld met een kosten-utiliteitsanalyse over de levensduur vanuit de publieke betaler, een budgetimpactanalyse en onderzoek naar voorkeuren van patiënten. <b>Resultaten:</b> bij klein laag-risico papillair carcinoom kan thermale ablatie even effectief zijn als chirurgie wat betreft tumorverdwijning, met minder recidief, een kortere ingreep en opname, minder pijn, een betere kwaliteit van leven na de ingreep en minder complicaties (GRADE laag tot zeer laag). In het model was RFA effectiever en goedkoper dan chirurgie en kosteneffectief tegenover active surveillance (ICER 1574 dollar per gewonnen QALY); publieke financiering van RFA bij dit carcinoom zou in Ontario over 5 jaar 4,03 miljoen dollar besparen. <b>Betekenis:</b> de eerste onafhankelijke overheidsbeoordeling die RFA economisch naast zowel chirurgie als active surveillance zet; de klinische bewijskwaliteit is laag tot zeer laag en de kostencijfers gelden voor het Canadese zorgsysteem. Het aantal patiënten staat niet in het abstract.',
         en='<b>Design:</b> Ontario Health health technology assessment using GRADE: 4 systematic reviews and 1 randomised trial on ablation for symptomatic benign and cystic nodules, autonomously functioning nodules and small low-risk papillary carcinoma, complemented by a lifetime cost-utility analysis from the public payer perspective, a budget impact analysis and research on patient preferences. <b>Results:</b> in small low-risk papillary carcinoma, thermal ablation may be as effective as surgery for tumour disappearance, with a lower recurrence rate, shorter procedure and hospital stay, less pain, better post-procedural quality of life and fewer adverse events (GRADE low to very low). In the model, RFA was more effective and less costly than surgery and cost-effective compared with active surveillance (ICER 1574 dollars per QALY gained); publicly funding RFA for this carcinoma would save 4.03 million dollars in Ontario over 5 years. <b>Meaning:</b> the first independent government assessment to place RFA economically alongside both surgery and active surveillance; the clinical evidence is of low to very low quality and the cost figures apply to the Canadian health system. The number of patients is not given in the abstract.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest', titel='Long-term comparison of image-guided thermal ablation vs. lobectomy for solitary papillary thyroid microcarcinoma: a multi-center retrospective cohort study',
         tijdschrift='International Journal of Surgery', jaar=2024, url='https://doi.org/10.1097/js9.0000000000001595',
         sk=202401, auteur='Yan et al.', score={'d': 'retro', 'n': 1021, 'mc': 1, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> retrospectieve studie in vier universitaire ziekenhuizen bij 1021 opeenvolgende patiënten met solitair papillair microcarcinoom: echogeleide thermale ablatie (444) tegen lobectomie (577), vergeleken na propensity-score-matching; mediane follow-up 96,5 maanden. <b>Resultaten:</b> na matching geen significant verschil in ziekteprogressie (4,7% tegen 3,4%; p=0,307), kliermetastasen (1,6% tegen 1,6%), recidieftumoren (2,9% tegen 1,8%; p=0,269) of ziektevrije overleving (95,5% tegen 97,1%; p=0,246). Minder complicaties na ablatie (0,7% tegen 5,2%; p&lt;0,001), mediane opname 0 tegen 4,0 dagen, ingreepduur 8,5 tegen 90,0 minuten en kosten 1873,2 tegen 2292,9 dollar (alle p&lt;0,001). <b>Betekenis:</b> de langste vergelijkende follow-up op deze pagina; numeriek iets meer progressie na ablatie, niet gerandomiseerd, en van dezelfde groep als de RFA-lobectomievergelijking in Thyroid 2021, zodat de patiënten waarschijnlijk deels overlappen.',
         en='<b>Design:</b> retrospective study in four university hospitals of 1021 consecutive patients with solitary papillary microcarcinoma: image-guided thermal ablation (444) versus lobectomy (577), compared after propensity score matching; median follow-up 96.5 months. <b>Results:</b> after matching no significant difference in disease progression (4.7% versus 3.4%; p=0.307), lymph node metastasis (1.6% versus 1.6%), recurrent tumours (2.9% versus 1.8%; p=0.269) or disease-free survival (95.5% versus 97.1%; p=0.246). Fewer complications after ablation (0.7% versus 5.2%; p&lt;0.001), median hospital stay 0 versus 4.0 days, procedure time 8.5 versus 90.0 minutes and cost 1873.2 versus 2292.9 dollars (all p&lt;0.001). <b>Meaning:</b> the longest comparative follow-up on this page; numerically slightly more progression after ablation, not randomised, and from the same group as the RFA versus lobectomy comparison in Thyroid 2021, so the patients probably overlap in part.',
         pop={'nmax': 1, 'bewijs': ['1021 consecutive patients with solitary PTMC'], 'door': DOOR}),
    dict(lijst='latest', titel='Microwave Ablation versus Surgical Resection for US-detected Multifocal T1N0M0 Papillary Thyroid Carcinoma: A 10-Center Study',
         tijdschrift='Radiology', jaar=2024, url='https://pubs.rsna.org/doi/10.1148/radiol.230459',
         sk=202401, auteur='Zhao et al.', score={'d': 'retro', 'n': 775, 'mc': 1, 'cmp': 1, 't': 'A'},
         nl='<b>Opzet:</b> retrospectieve studie in 10 centra (2015 tot 2021) bij 775 patiënten met echografisch multifocaal T1N0M0 papillair carcinoom, microwave-ablatie tegen chirurgische resectie; na propensity-score-matching 229 tegen 453 patiënten, mediane follow-up 20 en 26 maanden. <b>Resultaten:</b> geen significant verschil in progressievrije overleving (5-jaars 77,2% tegen 83,1%; p=0,36). Na ablatie minder bloedverlies, een kleinere incisie en een kortere ingreep en opname; permanente heesheid (2,2%) en hypoparathyreoïdie (4,0%) kwamen alleen na resectie voor. <b>Betekenis:</b> de grootste vergelijking bij multifocale ziekte, die meestal als contra-indicatie voor ablatie geldt; de progressievrije overleving is numeriek ongunstiger na ablatie, en bij een mediane follow-up van 20 maanden zijn de 5-jaarscijfers onzeker.',
         en='<b>Design:</b> retrospective 10-centre study (2015 to 2021) of 775 patients with US-detected multifocal T1N0M0 papillary carcinoma, microwave ablation versus surgical resection; after propensity score matching 229 versus 453 patients, median follow-up 20 and 26 months. <b>Results:</b> no significant difference in progression-free survival (5-year 77.2% versus 83.1%; p=0.36). Ablation gave less blood loss, a shorter incision and shorter procedure and hospital stay; permanent hoarseness (2.2%) and hypoparathyroidism (4.0%) occurred only after resection. <b>Meaning:</b> the largest comparison in multifocal disease, which is usually considered a contraindication to ablation; progression-free survival is numerically less favourable after ablation, and with a median follow-up of 20 months the 5-year figures are uncertain.',
         pop={'bewijs': ['preoperative US-detected T1N0M0 multifocal PTC'], 'door': DOOR}),
    dict(lijst='latest', titel='Ultrasonography-Guided Thermal Ablation for Cervical Lymph Node Metastasis of Recurrent Papillary Thyroid Carcinoma: Is it Superior to Surgical Resection?',
         tijdschrift='Frontiers in Endocrinology', jaar=2022, url='https://doi.org/10.3389/fendo.2022.907195',
         sk=202201, auteur='Zhang et al.', score={'d': 'meta', 'n': 321, 't': 'C'},
         nl='<b>Opzet:</b> systematische review en meta-analyse van 18 studies (10 RFA, 4 laser, 4 microwave) met 321 patiënten en 498 kliermetastasen bij recidief papillair schildkliercarcinoom. <b>Resultaten:</b> volumereductie 88,4% (95% BI 77,8 tot 97,3%); totale complicaties 5,0% (95% BI 3,0 tot 7,0%) en majeure complicaties 4,0% (95% BI 2,0 tot 6,0%). Bij de 131 klieren in het centrale compartiment was de kans op een majeure complicatie 12,0% (95% BI 6,0 tot 18,0%). <b>Betekenis:</b> anders dan de meta-analyse per techniek op deze pagina (geen majeure complicaties) een duidelijk signaal dat ablatie van centrale klieren, dicht bij de nervus recurrens, meer risico geeft; kleine, niet-vergelijkende series, en de definitie van een majeure complicatie staat niet in het abstract. Ondanks de titel bevat het abstract geen vergelijking met chirurgie.',
         en='<b>Design:</b> systematic review and meta-analysis of 18 studies (10 RFA, 4 laser, 4 microwave) with 321 patients and 498 nodal metastases from recurrent papillary thyroid carcinoma. <b>Results:</b> volume reduction 88.4% (95% CI 77.8 to 97.3%); overall complications 5.0% (95% CI 3.0 to 7.0%) and major complications 4.0% (95% CI 2.0 to 6.0%). For the 131 nodes in the central compartment the major complication rate was 12.0% (95% CI 6.0 to 18.0%). <b>Meaning:</b> unlike the by-modality meta-analysis on this page (no major complications), a clear signal that ablation of central nodes, close to the recurrent laryngeal nerve, carries more risk; small non-comparative series, and the definition of a major complication is not given in the abstract. Despite the title, the abstract contains no comparison with surgery.',
         pop={'geen': True, 'door': DOOR}),
]

AFKORTINGEN = {'Ontario Health Technology Assessment Series': 'Ont Health Technol Assess Ser'}

# ---------------------------------------------------------------- tekstwijzigingen: nieuwe resultaatregels na een ankerregel
NIEUWE_REGELS = [
    # 1. langste vergelijkende follow-up tegenover lobectomie
    ('Bij subcapsulaire microcarcinomen spreken', 'In subcapsular microcarcinoma, two retrospective',
     'Tegenover lobectomie bij solitair microcarcinoom met de langste follow-up (retrospectief, vier centra, 1021 patiënten, propensity-gematcht, mediaan 96,5 maanden): ziekteprogressie <b>4,7% tegen 3,4%</b> (p=0,307) en ziektevrije overleving 95,5% tegen 97,1% (p=0,246), niet significant verschillend, met minder complicaties na ablatie (<b>0,7% tegen 5,2%</b>; p&lt;0,001) en een mediane opname van 0 tegen 4,0 dagen (Yan et al., Int J Surg 2024).',
     'Against lobectomy in solitary microcarcinoma with the longest follow-up (retrospective, four centres, 1021 patients, propensity-matched, median 96.5 months): disease progression <b>4.7% versus 3.4%</b> (p=0.307) and disease-free survival 95.5% versus 97.1% (p=0.246), not significantly different, with fewer complications after ablation (<b>0.7% versus 5.2%</b>; p&lt;0.001) and a median hospital stay of 0 versus 4.0 days (Yan et al., Int J Surg 2024).'),
    # 2. multifocaal carcinoom tegenover resectie
    ('Buiten de indicatie, bij T2N0M0', 'Outside the indication, in T2N0M0',
     'Bij multifocaal T1N0M0-carcinoom, buiten de gangbare indicatie, tegenover chirurgische resectie (retrospectief, 10 centra, 229 tegen 453 gematchte patiënten, mediaan 20 en 26 maanden): 5-jaars progressievrije overleving <b>77,2% tegen 83,1%</b> (p=0,36), numeriek ongunstiger na ablatie en bij korte follow-up; permanente heesheid (2,2%) en hypoparathyreoïdie (4,0%) alleen na resectie (Zhao et al., Radiology 2024).',
     'In multifocal T1N0M0 carcinoma, outside the usual indication, against surgical resection (retrospective, 10 centres, 229 versus 453 matched patients, median 20 and 26 months): 5-year progression-free survival <b>77.2% versus 83.1%</b> (p=0.36), numerically less favourable after ablation and with short follow-up; permanent hoarseness (2.2%) and hypoparathyroidism (4.0%) only after resection (Zhao et al., Radiology 2024).'),
    # 3. majeure complicaties bij centrale klieren
    ('Per techniek bij recidief kliermetastasen', 'By modality in recurrent nodal metastases',
     'Een andere meta-analyse bij recidief kliermetastasen (18 studies, 321 patiënten, 498 klieren) vond wel majeure complicaties, bij 4,0% (95% BI 2,0 tot 6,0%), en bij klieren in het centrale compartiment bij <b>12,0%</b> (95% BI 6,0 tot 18,0%; 131 klieren) (Zhang et al., Front Endocrinol 2022).',
     'Another meta-analysis of recurrent nodal metastases (18 studies, 321 patients, 498 nodes) did find major complications, in 4.0% (95% CI 2.0 to 6.0%), and in nodes in the central compartment in <b>12.0%</b> (95% CI 6.0 to 18.0%; 131 nodes) (Zhang et al., Front Endocrinol 2022).'),
    # 4. kosteneffectiviteit (HTA Ontario)
    ('Umbrella review van 8 meta-analyses', 'Umbrella review of 8 meta-analyses',
     'Een Canadese health technology assessment (Ontario Health 2026; 4 systematische reviews en 1 RCT, GRADE laag tot zeer laag) vond RFA bij klein laag-risico papillair carcinoom in een kostenmodel <span class="irplus">effectiever en goedkoper dan chirurgie</span> en kosteneffectief tegenover active surveillance (ICER <b>1574 dollar</b> per gewonnen QALY), met een geschatte besparing van 4,03 miljoen dollar over 5 jaar bij publieke financiering in Ontario.',
     'A Canadian health technology assessment (Ontario Health 2026; 4 systematic reviews and 1 RCT, GRADE low to very low) found RFA for small low-risk papillary carcinoma in a cost model <span class="irplus">more effective and less costly than surgery</span> and cost-effective compared with active surveillance (ICER <b>1574 dollars</b> per QALY gained), with estimated savings of 4.03 million dollars over 5 years if publicly funded in Ontario.'),
]

# ---------------------------------------------------------------- gezien.json (sleutel: doi, of 'pmid:NUMMER')
BESLUITEN = {
 'pmid:42311839': ('opgenomen', 'health technology assessment Ontario Health (GRADE, 4 SR en 1 RCT, kosten-utiliteit): RFA bij klein laag-risico PTC effectiever en goedkoper dan chirurgie, ICER 1574 dollar per QALY tegen active surveillance; eerste economische overheidsbeoordeling, latest en resultaatregel (geen DOI, link naar PubMed)'),
 '10.1097/js9.0000000000001595': ('opgenomen', 'PSM ablatie tegen lobectomie (1021, vier centra, mediaan 96,5 mnd): progressie 4,7% tegen 3,4% (p=0,307), complicaties 0,7% tegen 5,2%; langste vergelijkende follow-up. Zelfde groep (Luo Y) als Thyroid 2021 op de pagina en Ann Surg 2023 (gezien_archief): meest complete publicatie'),
 '10.1148/radiol.230459': ('opgenomen', 'PSM MWA tegen resectie bij multifocaal T1N0M0 (229 tegen 453, 10 centra): 5-jaars PFS 77,2% tegen 83,1% (p=0,36), numeriek ongunstig voor ablatie, korte follow-up; enige grote vergelijking bij een contra-indicatie. Zelfde groep als Eur Radiol 2023 multifocaal tegen unifocaal (gezien_archief)'),
 '10.3389/fendo.2022.907195': ('opgenomen', 'meta-analyse 18 studies (321 pt, 498 klieren) ablatie recidief kliermetastasen: majeure complicaties 4,0%, centraal compartiment 12,0% (6 tot 18%); ongunstig veiligheidssignaal dat Toraih 2024 (geen majeure complicaties) tegenspreekt; latest en resultaatregel'),
 '10.1080/02656736.2023.2270671': ('gezien_archief', 'PSM trachea-nabij tegen trachea-ver (122 tegen 470): progressie 4,1% tegen 4,5%; zelfde vraag beter beantwoord door de paratracheale vergelijking met partiële thyreoïdectomie (Eur Radiol 2025) op de pagina; zelfde groep (Luo Y)'),
 '10.3389/fendo.2024.1398208': ('gezien_archief', 'prospectief RFA, laser en chirurgie bij PTC tot 5 mm (162): verdwijning 71,4% en 71,0%, kwaliteit van leven beter na ablatie; klein, verdeling over drie armen; PRO-meta-analyse (JAMA Otolaryngol 2026) op de pagina'),
 '10.1016/j.jvir.2024.08.008': ('gezien_archief', 'SIR Foundation research consensus: onderzoeksprioriteiten (registratie, fase I/II bij T1b, RCT embolisatie grote functionerende noduli), geen klinische aanbeveling; automatische opzet rct onjuist'),
 '10.21037/gs-24-221': ('afgewezen', 'zwak bewijs: narratieve review techniek MWA tegen RFA en laser, geen getallen'),
 '10.1007/s12020-023-03660-9': ('gezien_archief', 'meta-analyse RFA lokaal recidief (6 studies, 229 pt, 2 jaar): verdwijning 92%, recidief 6%, complicaties 5%; Toraih 2024 (25 studies) en Suh 2016 op de pagina laten dit beter zien'),
 '10.1016/j.amjsurg.2024.115929': ('afgewezen', 'geen kaart: Bethesda III-noduli met benigne moleculaire test, geen bewezen carcinoom'),
 '10.1007/s00330-024-10910-5': ('gezien_archief', 'PSM RFA tegen resectie in de danger triangle (91 tegen 91), kortetermijn; paratracheale vergelijking met 183 paren (Eur Radiol 2025) op de pagina is groter'),
 '10.1007/s11547-024-01924-6': ('afgewezen', 'geen oncologie: benigne schildkliernoduli (systematische review zonder getallen)'),
 '10.34172/jlms.2024.23': ('afgewezen', 'zwak bewijs: brede review laser bij endocriene aandoeningen, geen getallen'),
 '10.1097/js9.0000000000001201': ('afgewezen', 'geen oncologie: benigne noduli, RFA tegen transorale endoscopische thyreoïdectomie'),
 '10.1177/01455613231189067': ('gezien_archief', 'meta-analyse 10 studies (2939) Bethesda V/VI-T1a: recidief RR 1,17, permanente heesheid RR 0,29; gedekt door Gatta 2026 en de umbrella review op de pagina'),
 '10.1007/s12020-023-03502-8': ('gezien_archief', 'meta-analyse 13 retrospectieve cohorten (4034) ablatie of active surveillance tegen chirurgie, lage bewijskwaliteit, zoektocht tot 2020; recentere meta-analyses en umbrella review op de pagina'),
 '10.1016/j.amjoto.2023.103994': ('gezien_archief', 'meta-analyse active surveillance (9 studies, 4166): progressie 15%, 12% alsnog chirurgie; geen ablatiedata; alternatief active surveillance staat op de pagina met ATA 2025-cijfers'),
 '10.1016/j.endien.2023.08.007': ('afgewezen', 'geen oncologie: 3 RCT\'s ethanol tegen RFA bij benigne noduli; geen data over kliermetastasen'),
 '10.1007/s00330-023-09802-x': ('gezien_archief', 'prospectief multicentrisch MWA bij PTMC (1278, gemiddeld 34,6 mnd): LTP bij 6 patiënten, centrale kliermetastasen 0,78% op 36 mnd, complicaties 1,41%; zelfde groep en prospectieve opzet als Radiology 2023 en Mayo Clin Proc IQO 2026 op de pagina, die vergelijkend zijn'),
 '10.3389/fonc.2023.1088265': ('gezien_archief', 'meta-analyse MWA tegen chirurgie (7 studies, 1567): complicaties OR 0,28; gedekt door Gatta 2026 en de umbrella review'),
 '10.1007/s00330-023-09932-2': ('gezien_archief', 'PSM MWA multifocaal tegen unifocaal (164 tegen 340): progressie 6,7% tegen 4,3% (p=0,33), verdwijning 40,9% tegen 62,8%; zelfde groep als de opgenomen vergelijking met resectie (Radiology 2024), die de klinische vraag beter beantwoordt'),
 '10.1080/02656736.2022.2160880': ('gezien_archief', 'PSM TSH-niveau na RFA (516): geen verband met progressie; nazorgvraag, vergelijkbare TSH-studie eerder gezien'),
 '10.1080/02656736.2023.2266668': ('gezien_archief', 'PSM isthmus tegen lobus na RFA (104 tegen 458): LTP 2,9% tegen 3,8%; isthmus-meta-analyses eerder gezien, subgroep zonder invloed op de pagina'),
 '10.1080/02656736.2023.2244713': ('gezien_archief', 'meta-analyse 36 studies RFA, MWA en laser bij T1N0M0: verdwijning 81%, 71% en 93%, recidief 2%; Korean J Radiol 2026 en de PSM RFA tegen MWA (Eur Radiol 2025) op de pagina'),
 '10.1080/02656736.2023.2257908': ('gezien_archief', 'PSM T1a tegen T1b na RFA (272 tegen 38, mediaan 26 mnd): geen verschil; T1b-groep klein; T1a/T1b-verschil staat er met Korean J Radiol 2026 en JAMA Otolaryngol 2024'),
 '10.1007/s00330-023-09908-2': ('gezien_archief', 'prospectief MWA tegen chirurgie bij T1b (52 tegen 71, ongeveer 10,5 mnd): kliermetastasen 5,8% tegen 1,4% (p=0,177); te kort en klein, wel signaal voor kliermetastasen bij T1b'),
 '10.1097/sla.0000000000005800': ('gezien_archief', 'multicentrisch thermale ablatie bij PTMC (474, mediaan 77,2 mnd): progressie 3,6%; zelfde groep en centra als de opgenomen vergelijking met lobectomie (Int J Surg 2024, 444 ablatie, mediaan 96,5 mnd), die completer is'),
 '10.1080/02656736.2023.2278823': ('afgewezen', 'zwak bewijs: narratieve review techniek en nazorg, geen getallen'),
 '10.2174/1871530323666230201104112': ('afgewezen', 'geen oncologie: Italiaanse richtlijn benigne symptomatische noduli'),
 '10.21053/ceo.2023.00689': ('gezien_archief', 'gematcht ethanolablatie tegen heroperatie bij halsrecidief (41 paren, mediaan 72,8 mnd): complicaties 9,75% tegen 29,27%, gelijke structurele recidiefkans; klein, ethanol; RFA tegen heroperatie (Front Endocrinol 2026) op de pagina'),
 '10.1007/s12020-022-02991-3': ('gezien_archief', 'meta-analyse kosten (7 retrospectieve studies, 1582): kosten SMD -3,40, complicaties OR 0,07; SMD voor kosten weinig informatief, kosten beter onderbouwd door Ontario HTA 2026 en Gatta 2026'),
 '10.21037/gs-22-243': ('gezien_archief', 'meta-analyse MWA tegen open chirurgie (13 studies): recidief OR 0,80, complicaties OR 0,23; gedekt door Gatta 2026 en de umbrella review'),
 '10.3389/fendo.2022.967044': ('gezien_archief', 'meta-analyse kliermetastasen (17 studies, 312): verdwijning 67,9%, recidief 7,8%, majeure complicaties 0,3%; Toraih 2024 (25 studies) en de opgenomen meta-analyse met centrale klieren op de pagina'),
 '10.3389/fonc.2022.994728': ('gezien_archief', 'meta-analyse RFA tegen thyreoïdectomie (6 studies, 1708): progressie OR 1,31, complicaties OR 0,18; gedekt door Gatta 2026 en de umbrella review'),
 '10.1155/2022/9714140': ('afgewezen', 'zwak bewijs: netwerkmeta-analyse met rangordes zonder significante verschillen, methodiek onduidelijk'),
 '10.1001/jamaoto.2021.4381': ('gezien_archief', 'meta-analyse RFA bij PTMC (15 studies, 1770 pt, Erasmus MC): verdwijning 79%, progressie 1,5%; achterhaald door Korean J Radiol 2026 (35 studies, 9787 tumoren) op de pagina'),
 '10.1155/2022/9448349': ('afgewezen', 'geen getallen: netwerkmeta-analyse zonder uitkomstcijfers in het abstract'),
 '10.1111/jce.15749': ('afgewezen', 'geen oncologie: katheterablatie bij ventriculaire extrasystolen'),
 '10.3389/fonc.2022.738299': ('gezien_archief', 'meta-analyse kliermetastasen (11 studies, 208): verdwijning 82%, majeure complicaties 0%; Toraih 2024 en de opgenomen meta-analyse met centrale klieren op de pagina'),
 '10.1097/md.0000000000032193': ('gezien_archief', 'meta-analyse kliermetastasen (190 pt): verdwijning 86%, geen majeure complicaties; kleiner dan Toraih 2024 op de pagina'),
}

# ---------------------------------------------------------------- populatie van bestaande publicaties (nagekeken in de abstracts)
POP_BESTAAND = {
    'jamanetwork.com/journals/jamasurgery/fullarticle/2810897': {'gmax': 2.0, 'bewijs': ['with a maximum diameter of 20 mm or less'], 'door': DOOR},
    'doi.org/10.1007/s12020-025-04519-x': {'gmax': 1.0, 'bewijs': ['in patients with less-than-1-cm papillary thyroid carcinoma'], 'door': DOOR},
    'frontiersin.org/journals/endocrinology/articles/10.3389/fendo.2026.1852967/full': {'nmax': 1, 'bewijs': ['recurrent papillary thyroid carcinoma presenting as solitary cervical lymph node metastasis'], 'door': DOOR},
    'nature.com/articles/s41598-026-40119-z': {'nmax': 1, 'bewijs': ['compare the QoL of RFA and SR for unifocal T1N0M0 PTC'], 'door': DOOR},
}


def titels_laden():
    titels = {}
    for f in sorted(glob.glob('data/archief/screening/*.json')) + ['data/archief/gemist.json']:
        for it in json.load(open(f))['items']:
            if it.get('doi'):
                titels.setdefault(it['doi'].lower(), it['titel'].rstrip('.'))
            if it.get('pmid'):
                titels.setdefault('pmid:' + str(it['pmid']), it['titel'].rstrip('.'))
    return titels


def main():
    titels = titels_laden()
    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        if norm(p['url']) in bestaand:
            continue
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        c['nl'][p['lijst']].append([p['titel'], venue, p['url'], p['nl'], p['sk'], p['auteur'], p['score']])
        c['en'][p['lijst']].append([p['titel'], venue, p['url'], p['en'], p['sk'], p['auteur'], p['score']])
        wijz.append('pub ' + p['url'])
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

    for anker_nl, anker_en, nl, en in NIEUWE_REGELS:
        for taal, anker, tekst in (('nl', anker_nl, nl), ('en', anker_en, en)):
            lst = c[taal]['results']
            if tekst in lst:
                continue
            idx = [i for i, x in enumerate(lst) if x.startswith(anker)]
            if not idx:
                sys.exit(f'ANKER NIET GEVONDEN: results/{taal}: {anker}')
            lst.insert(idx[0] + 1, tekst)
            wijz.append(f'results/{taal} nieuw')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g if x.get('doi')} | {'pmid:' + str(x['pmid']) for x in g if x.get('pmid')}
    for sleutel, (besluit, reden) in BESLUITEN.items():
        if sleutel in al:
            continue
        rec = {'titel': titels.get(sleutel, ''), 'datum': DATUM, 'kaart': KAART, 'besluit': besluit, 'reden': reden, 'bron': 'archief'}
        if sleutel.startswith('pmid:'):
            rec = {'pmid': sleutel[5:], **rec}
        else:
            rec = {'doi': sleutel, **rec}
        g.append(rec)
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm(p['url']), p['pop'])
    for u, v in POP_BESTAAND.items():
        pc['pubs'].setdefault(u, v)
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN))


if __name__ == '__main__':
    main()
