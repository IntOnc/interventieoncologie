#!/usr/bin/env python3
# Archiefronde 2026-12-20 06:00, werker 4: 60 grensgevallen uit data/archief/grens.json, publicatiejaar 2017 tot en
# met 2021, na aftrek van pipeline/gezien.json (doi of pmid).
# Volgorde volgens de opdracht: de groep "sterke opzet maar geen kaart op regels" had in 2017 tot en met 2021 geen
# open items meer; daarna "n rond de grens A/B", nieuwste eerst: de eerste 60 open items van 2021 (bestandsvolgorde).
# Vier opnames (latest): rcc-ablatie (Dai et al., J Endourol 2021, IRE 5 jaar; Chan et al., Eur J Surg Oncol 2021,
# VHL), cca-ablatie (Chu et al., AJR 2021, RFA bij recidief iCCA na resectie) en pve (Dueland et al., JAMA Surg 2021,
# PVE en resectie tegen levertransplantatie). Twee tekstwijzigingen, elk in nl en en: cca-ablatie res_groepen
# recid/lokale progressie en rcc-ablatie lim (IRE).
# Alle getallen komen letterlijk uit de abstracts in data/archief/grens.json; volledige teksten waren voor deze
# items niet beschikbaar in data/archief/volledig. Eerste auteur uit het screeningrecord. Crossref en OpenAlex
# waren vanuit deze omgeving niet bereikbaar, dus geen auteurs- of instituutlijsten toegevoegd.
# Sorteersleutel: publicatiemaand staat niet in de bestanden, dus JJJJ01 (niet geschat).
# Herhaalbaar: items die al in gezien.json staan worden overgeslagen, een rij die al op de kaart staat wordt niet
# opnieuw toegevoegd, een tekstwijziging die al gedaan is wordt overgeslagen.
import json, re, sys

DATUM = '2026-12-20'
DOOR = 'ronde ' + DATUM
JAREN = (2017, 2021)


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


ZWAK = 'zwak bewijs: '

PUBS = [
    dict(kaart='rcc-ablatie', groep='t1a', doi='10.1089/end.2021.0115',
         titel='Irreversible Electroporation for the Treatment of Small Renal Masses: 5-Year Outcomes',
         tijdschrift='Journal of Endourology', jaar=2021, sk=202101, auteur='Dai et al.',
         score={'d': 'retro', 'n': 47, 'mc': 0, 'cmp': 0},
         vs=[], vsreden='eenarmige serie IRE bij cT1a-niertumoren; geen vergelijking tussen behandelingen',
         nl='<b>Opzet:</b> retrospectieve analyse in één centrum van percutane irreversibele elektroporatie (IRE, NanoKnife) bij cT1a-niertumoren (april 2013 tot december 2019): 48 tumoren bij 47 patiënten, van wie 22 tumoren (45,8%) biopsiebewezen niercelcarcinoom. <b>Resultaten:</b> geen complicaties van Clavien-Dindo graad III of hoger; 36 patiënten (76,6%) gingen dezelfde dag naar huis. Het initiële behandelsucces was 91,7% (44 van 48); drie falers kregen alsnog RFA en één een robotgeassisteerde partiële nefrectomie. Bij een mediane follow-up van 50,4 maanden was de 5-jaars lokaal-recidiefvrije overleving 81,4% bij biopsiebewezen niercelcarcinoom en 81,0% in de hele groep; de 5-jaars kankerspecifieke overleving was 100%. <b>Betekenis:</b> IRE is weinig belastend, maar de lokale controle na vijf jaar blijft volgens de auteurs achter bij die van thermale ablatie bij kleine, eenvoudige tumoren; zij beperken IRE tot geselecteerde gevallen. Klein en eencentrisch, en niet elke tumor was biopsiebewezen kwaadaardig.',
         en='<b>Design:</b> single-centre retrospective analysis of percutaneous irreversible electroporation (IRE, NanoKnife) of cT1a renal masses (April 2013 to December 2019): 48 tumours in 47 patients, of which 22 tumours (45.8%) were biopsy-confirmed renal cell carcinoma. <b>Results:</b> no Clavien-Dindo grade III or higher complications; 36 patients (76.6%) were discharged the same day. Initial treatment success was 91.7% (44 of 48); three failures received salvage RFA and one a robotic partial nephrectomy. At a median follow-up of 50.4 months, 5-year local recurrence-free survival was 81.4% in biopsy-confirmed renal cell carcinoma and 81.0% overall; 5-year cancer-specific survival was 100%. <b>Meaning:</b> IRE has low morbidity, but according to the authors local control at five years lags behind thermal ablation for small, low-complexity tumours; they restrict IRE to selected cases. Small and single-centre, and not every tumour was biopsy-proven malignant.',
         pop={'gmax': 4.0, 'bewijs': ['A single-institution retrospective review of cT1a renal masses treated with IRE from April 2013 to December 2019 was performed.'], 'door': DOOR}),
    dict(kaart='rcc-ablatie', groep='alg', doi='10.1016/j.ejso.2021.10.022',
         titel='Multimodal image-guided ablation on management of renal cancer in Von-Hippel-Lindau syndrome patients from 2004 to 2021 at a specialist centre: A longitudinal observational study',
         tijdschrift='European Journal of Surgical Oncology', jaar=2021, sk=202101, auteur='Chan et al.',
         score={'d': 'retro', 'n': 17, 'mc': 0, 'cmp': 0},
         vs=[], vsreden='eenarmige serie beeldgeleide ablatie bij VHL; geen vergelijking tussen behandelingen',
         nl='<b>Opzet:</b> retrospectieve analyse van een prospectieve database in één expertisecentrum (2004 tot 2021): 17 patiënten met het von Hippel-Lindau-syndroom (VHL) en 54 niercelcarcinomen (gemiddeld 2,06 cm, mediaan 3 per patiënt), in 50 sessies behandeld met cryoablatie (38), RFA (11) of IRE (8). <b>Resultaten:</b> primair technisch succes 94,4% (51 van 54), uiteindelijk 98%; één complicatie Clavien-Dindo graad III (letsel van de proximale urineleider). Bij vijf patiënten daalde de eGFR in zeven sessies direct na de ablatie met meer dan 25%, maar bij een mediane follow-up van 79 maanden hadden alle patiënten een behouden nierfunctie. Kankerspecifieke en metastasevrije overleving na 5 en 10 jaar 100%, lokaal-recidiefvrije overleving 97,8%. <b>Betekenis:</b> bij erfelijke, multipele niertumoren, waar herhaald nefronsparend behandelen telt, gaf beeldgeleide ablatie duurzame lokale controle met behoud van nierfunctie. Kleine groep uit één centrum, zonder vergelijkingsarm.',
         en='<b>Design:</b> retrospective analysis of a prospective database at a single specialist centre (2004 to 2021): 17 patients with von Hippel-Lindau syndrome (VHL) and 54 renal cell carcinomas (mean 2.06 cm, median 3 per patient), treated in 50 sessions with cryoablation (38), RFA (11) or IRE (8). <b>Results:</b> primary technical success 94.4% (51 of 54), overall 98%; one Clavien-Dindo grade III complication (proximal ureteric injury). Five patients had a more than 25% drop in eGFR immediately after ablation in seven sessions, but at a median follow-up of 79 months all patients had preserved renal function. Cancer-specific and metastasis-free survival at 5 and 10 years 100%, local recurrence-free survival 97.8%. <b>Meaning:</b> in hereditary, multiple renal tumours, where repeated nephron-sparing treatment matters, image-guided ablation gave durable local control with preserved renal function. Small single-centre group, without a comparison arm.',
         pop={'gmed': 2.06, 'bewijs': ['17 VHL patients (age 21-68.2) with a mean (±SD) RCC size of 2.06 ± 0.92 cm received IGA'], 'door': DOOR}),
    dict(kaart='cca-ablatie', groep='recid', doi='10.2214/ajr.20.23461',
         titel='Percutaneous Radiofrequency Ablation for Recurrent Intrahepatic Cholangiocarcinoma After Curative Resection: Multivariable Analysis of Factors Predicting Survival Outcomes',
         tijdschrift='American Journal of Roentgenology', jaar=2021, sk=202101, auteur='Chu et al.',
         score={'d': 'retro', 'n': 40, 'mc': 0, 'cmp': 0},
         vs=[], vsreden='eenarmige serie RFA bij recidief iCCA; geen vergelijking tussen behandelingen',
         nl='<b>Opzet:</b> retrospectieve studie in één centrum (1999 tot 2019) bij 40 patiënten met 64 recidieven van intrahepatisch cholangiocarcinoom na curatieve resectie (mediaan 1,5 cm; hooguit drie tumoren van maximaal 5 cm, beperkt tot de lever), behandeld met percutane RFA. <b>Resultaten:</b> technisch succes bij alle patiënten, geen procedure-gerelateerde sterfte. Lokale progressie trad op bij 31,3% van de tumoren. De mediane overleving vanaf de eerste RFA was 26,6 maanden, de 5-jaarsoverleving 18,3%. Multivariabel ging een tumor groter dan 2 cm samen met een kortere lokaal-progressievrije overleving (p=0,004), en een tumor groter dan 2 cm en een recidief binnen 1 jaar na de operatie met een kortere overleving (p=0,005 en p=0,006). <b>Betekenis:</b> bij een klein, laat recidief is RFA een goed verdraagbare optie, maar de lokale progressie per tumor is hoog en de langetermijnoverleving beperkt. Klein en eencentrisch, met een lange inclusieperiode en dus wisselende techniek, zonder vergelijkingsarm.',
         en='<b>Design:</b> single-centre retrospective study (1999 to 2019) of 40 patients with 64 recurrences of intrahepatic cholangiocarcinoma after curative resection (median 1.5 cm; three or fewer tumours of at most 5 cm, confined to the liver), treated with percutaneous RFA. <b>Results:</b> technical success in all patients, no procedure-related mortality. Local progression occurred in 31.3% of tumours. Median overall survival from the first RFA was 26.6 months, 5-year survival 18.3%. In multivariable analysis a tumour larger than 2 cm was associated with shorter local tumour progression-free survival (p=0.004), and a tumour larger than 2 cm and recurrence within 1 year of surgery with shorter overall survival (p=0.005 and p=0.006). <b>Meaning:</b> for a small, late recurrence RFA is a well-tolerated option, but local progression per tumour is high and long-term survival limited. Small and single-centre, with a long inclusion period and therefore varying technique, without a comparison arm.',
         pop={'gmax': 5.0, 'gmed': 1.5, 'nmax': 3, 'bewijs': ['Patients were included if they had three or fewer metastases, a maximum tumor diameter of 5 cm or less, and disease confined to the liver.', '40 patients (mean age, 56.3 years) with 64 recurrent iCCAs (median diameter, 1.5 cm)'], 'door': DOOR}),
    dict(kaart='pve', groep='crlm', doi='10.1001/jamasurg.2021.0267',
         titel='Survival Outcomes After Portal Vein Embolization and Liver Resection Compared With Liver Transplant for Patients With Extensive Colorectal Cancer Liver Metastases',
         tijdschrift='JAMA Surgery', jaar=2021, sk=202101, auteur='Dueland et al.',
         score={'d': 'retro', 'n': 103, 'mc': 0, 'cmp': 1},
         vs=['pve+chirurgie', 'chirurgie'], vsreden='PVE gevolgd door leverresectie tegenover levertransplantatie bij uitgebreide colorectale levermetastasen',
         nl='<b>Opzet:</b> vergelijkende studie uit Oslo University Hospital bij colorectale levermetastasen: 50 patiënten uit levertransplantatiestudies (november 2006 tot augustus 2019) tegenover een retrospectief cohort van 53 patiënten met PVE en leverresectie (maart 2006 tot november 2015) met vergelijkbare selectiecriteria. Hoge tumorlast was 9 of meer metastasen of een grootste laesie van 5,5 cm of meer. <b>Resultaten:</b> bij de 38 patiënten die na PVE werden gereseceerd was de 5-jaarsoverleving 44,6%. Bij hoge tumorlast was de 5-jaarsoverleving 33,4% na transplantatie en 6,7% na PVE; bij hoge tumorlast en een linkszijdige primaire tumor 45,3% na transplantatie en 12,5% na PVE en resectie. <b>Betekenis:</b> bij zeer uitgebreide, niet-resectabele levermetastasen levert de route via PVE en resectie weinig langetermijnoverleving op, en transplantatie deed het beter. Niet gerandomiseerd: de transplantatiepatiënten kwamen uit studies met strenge selectie en de PVE-groep is historisch, dus selectie kan het verschil deels verklaren.',
         en='<b>Design:</b> comparative study from Oslo University Hospital in colorectal liver metastases: 50 patients from liver transplant studies (November 2006 to August 2019) versus a retrospective cohort of 53 patients with PVE and liver resection (March 2006 to November 2015) with similar selection criteria. High tumour load was 9 or more metastases or a largest lesion of 5.5 cm or more. <b>Results:</b> among the 38 patients resected after PVE, 5-year overall survival was 44.6%. With high tumour load, 5-year survival was 33.4% after transplantation and 6.7% after PVE; with high tumour load and a left-sided primary tumour 45.3% after transplantation and 12.5% after PVE and resection. <b>Meaning:</b> in very extensive, non-resectable liver metastases the route via PVE and resection yields little long-term survival, and transplantation did better. Not randomised: the transplant patients came from strictly selected studies and the PVE group is historical, so selection may partly explain the difference.',
         vgl_nl='Tegen levertransplantatie bij hoge tumorlast: 5-jaarsoverleving 6,7% na PVE tegen 33,4% na transplantatie; niet gerandomiseerd, historische PVE-groep.',
         vgl_en='Versus liver transplantation with high tumour load: 5-year survival 6.7% after PVE versus 33.4% after transplantation; not randomised, historical PVE group.',
         pop={'geen': True, 'bewijs': ['High tumor load was defined as 9 or more metastatic tumors or a diameter of 5.5 cm or longer for the largest liver lesion.'], 'door': DOOR}),
]

# (kaart, pad, taal, oude tekst (deel), nieuwe tekst); pad = ('res_groepen', groep-id, regelindex, veld) of ('lim', index)
VERVANG = [
    ('cca-ablatie', ('res_groepen', 'recid', 'Lokale progressie per laesie', 'b'), 'nl',
     '11 van 50 laesies, gemiddeld 1,8 cm, 76% recidieven na resectie (Takahashi et al., Abdom Radiol 2018)',
     '11 van 50 laesies, gemiddeld 1,8 cm, 76% recidieven na resectie (Takahashi et al., Abdom Radiol 2018); na RFA van recidieven 31,3% van 64 tumoren, vaker boven 2 cm (Chu et al., AJR 2021)'),
    ('cca-ablatie', ('res_groepen', 'recid', 'Local progression per lesion', 'b'), 'en',
     '11 of 50 lesions, mean 1.8 cm, 76% recurrences after resection (Takahashi et al., Abdom Radiol 2018)',
     '11 of 50 lesions, mean 1.8 cm, 76% recurrences after resection (Takahashi et al., Abdom Radiol 2018); after RFA of recurrences 31.3% of 64 tumours, more often above 2 cm (Chu et al., AJR 2021)'),
    ('rcc-ablatie', ('lim', 'REWIRED'), 'nl',
     'IRE is dan een mogelijkheid (REWIRED; Wah et al., CVIR Oncology 2026).',
     'IRE is dan een mogelijkheid (REWIRED; Wah et al., CVIR Oncology 2026), met minder lokale controle: 5-jaars lokaal-recidiefvrije overleving 81,0% bij cT1a in één centrum (Dai et al., J Endourol 2021).'),
    ('rcc-ablatie', ('lim', 'REWIRED'), 'en',
     'IRE is then a possibility (REWIRED; Wah et al., CVIR Oncology 2026).',
     'IRE is then a possibility (REWIRED; Wah et al., CVIR Oncology 2026), with less local control: 5-year local recurrence-free survival 81.0% for cT1a in a single centre (Dai et al., J Endourol 2021).'),
]

AFKORTINGEN = {'Journal of Endourology': 'J Endourol'}

# sleutel (doi, of pmid:NUMMER zonder doi) -> (pmid, kaart, besluit, reden)
BESLUITEN = {
 '10.17998/jlc.2021.05.20': ('37383084', 'hcc-ablatie', 'afgewezen', ZWAK + 'niet-gerandomiseerde pilot met retrospectieve data, DEB-TACE (21) tegen RFA (19) bij solitair HCC tot 3 cm; geen verschil in respons of recidief, te klein; de RCTs en meta-analyses over ablatie op de pagina'),
 '10.3748/wjg.v27.i1.69': ('33505151', 'neurolyse', 'afgewezen', 'buiten IR: voorspellers van pijnrespons na EUS-geleide (endoscopische) coeliacusneurolyse (58 patienten, retrospectief); de RCT percutaan tegen EUS-geleid (Yoon et al., J Clin Med 2020) op de pagina'),
 '10.3389/fonc.2021.772144': ('34993137', 'ect', 'gezien_archief', 'eencentrum retrospectief, 55 patienten met huidmetastasen van borstkanker: complete respons 64% na 12 weken; de multicenterstudie (Oncol Res Treat 2019), de prospectieve multicenterstudie (Clin Exp Metastasis 2025) en de systematische review (Clin Exp Metastasis 2021) op de pagina'),
 '10.1001/jamasurg.2021.0267': ('33787838', 'pve', 'opgenomen', 'belangrijke ongunstige uitkomst: bij hoge tumorlast van colorectale levermetastasen 5-jaarsoverleving 6,7% na PVE tegen 33,4% na levertransplantatie (Oslo); niet gerandomiseerd, historische PVE-groep, transplantatiegroep uit studies met strenge selectie; alleen latest en vgl_res, geen tekstwijziging'),
 '10.3389/fendo.2021.663636': ('34177804', 'thyroid-ablatie', 'gezien_archief', 'eencentrum retrospectief RFA bij bilateraal PTMC (47 patienten, 100 tumoren): recidief bij 4,26%; multifocaliteit als risicofactor staat met meer patienten op de pagina (JAMA Surg 2024)'),
 '10.1007/s00423-020-02034-3': ('33211167', 'pve', 'afgewezen', 'buiten IR: chirurgische (transileocecale) PVE tijdens stagingslaparoscopie, eenarmig (52 patienten)'),
 '10.22603/ssrr.2021-0171': ('35800632', 'wervel-embolisatie', 'gezien_archief', 'eencentrum retrospectief (44 patienten, 30 met embolisatie): geen verschil in bloedverlies, twee patienten met krachtsverlies in de benen na embolisatie; de RCT (J Vasc Interv Radiol 2015), de meta-analyses en de enquete over ruggenmerginfarct (Brain Spine 2023) op de pagina dekken werkzaamheid en dit risico'),
 '10.1177/0284185120978512': ('33307712', 'cca-biliair', 'gezien_archief', 'eenarmig retrospectief, percutane stent-in-stent met large-cell-stents bij maligne hilaire obstructie (51 patienten): mediane doorgankelijkheid 179 dagen; de RCT (Krokidis et al., CVIR 2009) en unilateraal tegen bilateraal (Fu et al., Abdom Radiol 2019) op de pagina'),
 '10.23736/s2724-6051.20.03689-9': ('32026668', None, 'afgewezen', 'buiten IR: ureteroscopische thuliumlaserablatie van urotheelcelcarcinoom van de hoge urinewegen'),
 '10.3389/fonc.2021.818760': ('35127531', 'wervel-ablatie', 'afgewezen', ZWAK + 'eencentrum retrospectief (54 patienten) RFA en vertebroplastiek met chirurgische pedikelschroeffixatie, alleen pijnscore en cementvulling; de systematische review RFA plus cementaugmentatie (North Am Spine Soc J 2024) op de pagina'),
 '10.1089/end.2021.0115': ('33926224', 'rcc-ablatie', 'opgenomen', 'belangrijke ongunstige uitkomst: langste follow-up van IRE bij cT1a-niertumoren (48 tumoren, mediaan 50,4 maanden), 5-jaars lokaal-recidiefvrije overleving 81,0%; aanvulling op REWIRED (complexe tumoren); latest plus een zin in lim'),
 '10.12659/msm.932995': ('34954782', 'wervel-ablatie', 'afgewezen', 'buiten IR: vertebrectomie met of zonder intraoperatieve RFA (chirurgie), retrospectief 26 tegen 23'),
 '10.1016/j.livres.2021.07.001': ('39959806', 'hcc-tare', 'afgewezen', ZWAK + 'eencentrum eenarmig (52 patienten) Y-90 bij overwegend BCLC C, mediane OS 11,0 maanden; grotere series en RCTs op de pagina'),
 '10.3389/fmolb.2020.609322': ('33521054', 'hcc-tace', 'afgewezen', ZWAK + 'retrospectief TACE plus sorafenib met of zonder checkpointremmer bij TACE-refractair HCC (22 tegen 29), niet gecorrigeerd'),
 '10.3389/fonc.2021.673378': ('34414104', 'hcc-tace', 'afgewezen', ZWAK + 'retrospectief sorafenib tegen apatinib naast TACE bij portatrombus (32 tegen 41), vraag over het systemische middel'),
 '10.1016/j.purol.2020.09.021': ('33593696', 'rcc-ablatie', 'gezien_archief', 'eencentrum RFA bij biopsiebewezen T1a (41 patienten, mediane follow-up 90,5 maanden): lokaal recidief 7%, 10-jaars recidiefvrije overleving 72%; de langere RFA-serie (Interv Radiol 2026) en de serie van 200 tumoren (BJU Int 2014) op de pagina'),
 '10.3171/2021.2.focus217': ('33932919', None, 'afgewezen', 'buiten IR: open separatiechirurgie met cementaugmentatie van pedikelschroeven'),
 '10.2214/ajr.20.23461': ('34076458', 'cca-ablatie', 'opgenomen', 'ongunstige uitkomst bij recidief iCCA na resectie: RFA bij 40 patienten (64 tumoren), lokale progressie 31,3% per tumor, 5-jaarsoverleving 18,3%, tumor groter dan 2 cm voorspelt progressie; dunne kaart, aanvulling op de vergelijking met herhaalde resectie (Pang et al., Radiology 2026); latest plus een zin in de regel lokale progressie'),
 '10.1111/os.12849': ('33305522', 'bot-ablatie', 'afgewezen', ZWAK + 'eencentrum retrospectief MWA bij pijnlijke botmetastasen (50 patienten), follow-up 3 maanden, geen getallen voor de pijnscore in het abstract'),
 '10.1016/j.crad.2021.05.013': ('34120732', 'wervel-ablatie', 'gezien_archief', 'eencentrum cryoablatie van wervelmetastasen (41 patienten, 2008 tot 2020): klinisch succes 93,8% van de palliatieve sessies, lokale controle 6 van 10; mogelijk overlappend cohort met de grotere tweecentrumserie uit Straatsburg (Cazzato et al., Eur Radiol 2022) op de pagina'),
 '10.1016/j.jimed.2021.10.002': ('35586383', 'wervel-ablatie', 'afgewezen', ZWAK + 'retrospectief PVP plus RFA tegen PVP plus jodium-125-zaadjes bij metastatische myelumcompressie (19 tegen 21)'),
 '10.1177/0846537120903692': ('32157895', 'biopsie', 'gezien_archief', 'eencentrum retrospectief, echogeleide miltbiopsie (55 patienten): diagnostisch 94,7%, majeure complicaties 3,5%; klein; de milt staat niet apart op de pagina, een meta-analyse zou de betere bron zijn (signalering)'),
 '10.21037/apm-19-474': ('33302633', 'bot-ablatie', 'afgewezen', ZWAK + 'eenarmig retrospectief RFA voor pijn bij metastasen van NSCLC (40 patienten), 4 weken follow-up'),
 '10.3390/cancers13194908': ('34638392', 'crc-tare', 'afgewezen', ZWAK + 'eencentrum dosimetrie-analyse resin-Y90 bij CRLM (45 patienten), voorspellende tumordosis; geen behandelvergelijking'),
 '10.1111/his.14327': ('33393079', 'biopsie', 'gezien_archief', 'twee centra, 45 miltbiopten bij 44 patienten: voldoende materiaal 91,1%, geen majeure complicaties; klein, pathologisch perspectief; zie ook de miltserie in Can Assoc Radiol J 2021 (signalering)'),
 '10.1016/j.acuro.2020.10.009': ('33541744', 'rcc-ablatie', 'gezien_archief', 'eencentrum RFA kleine niertumoren (53 patienten): complete ablatie 89,5%, 5-jaars recidiefvrije overleving 89,5%; grotere en langere series en vergelijkende studies op de pagina'),
 '10.2147/cmar.s343572': ('34916851', 'net-embolisatie', 'afgewezen', ZWAK + 'retrospectief chemotherapie tegen TACE bij gevorderd primair hepatisch neuro-endocrien carcinoom (41 patienten): mediane OS 14,8 tegen 12,2 maanden, ongunstig voor TACE maar klein en niet gecorrigeerd; hooggradig carcinoom valt buiten de NET-metastasen van de pagina'),
 '10.1097/md.0000000000026441': ('34190168', 'hcc-tace', 'afgewezen', ZWAK + 'retrospectief TACE met of zonder partiele miltembolisatie bij hypersplenisme (19 tegen 51)'),
 '10.1016/j.jvir.2021.04.029': ('34058351', 'biopsie', 'gezien_archief', 'eencentrum intravasculaire echogeleide transveneuze biopsie (48 patienten, 50 procedures): diagnostische opbrengst 80%; nichetechniek voor moeilijk bereikbare laesies, verandert het beeld van percutane biopsie niet'),
 '10.1055/s-0041-1731600': ('34568220', 'hcc-tare', 'afgewezen', ZWAK + 'eenarmig retrospectief jodium-131-lipiodol (55 patienten), geen gangbare techniek'),
 '10.1177/02841851211024004': ('34225464', 'net-embolisatie', 'afgewezen', 'beeldvorming: ADC voor responsbeoordeling na TARE, geen behandeluitkomst'),
 '10.1007/s00270-021-02929-8': ('34327585', 'rcc-ablatie', 'gezien_archief', 'externe validatie van de (MC)2-risicoscore voor complicaties na percutane cryoablatie (201 patienten, niet 50 zoals de screening meldt): majeure complicaties 5,5%; risicostratificatie, complicatiecijfers staan op de pagina uit grotere vergelijkende studies'),
 '10.1007/s12029-021-00712-z': ('34550547', None, 'afgewezen', 'buiten IR: epidemiologie en overleving van HCC in een radiotherapie-polikliniek'),
 '10.1016/j.ejso.2021.10.022': ('34728141', 'rcc-ablatie', 'opgenomen', 'enige serie op de pagina over erfelijke multipele niertumoren (VHL): 17 patienten, 54 tumoren, mediane follow-up 79 maanden, 5- en 10-jaars kankerspecifieke overleving 100% met behoud van nierfunctie; klein, eencentrisch; alleen latest'),
 '10.1016/j.jimed.2021.12.004': ('35586278', 'hcc-tace', 'afgewezen', ZWAK + 'retrospectief cTACE tegen DEB-TACE bij vroeg HCC (20 tegen 20)'),
 '10.1007/s00261-020-02870-3': ('33385248', 'hcc-tare', 'afgewezen', ZWAK + 'retrospectief TARE (15) tegen systemische of palliatieve behandeling (38) bij infiltratief HCC, niet gecorrigeerd'),
 'pmid:33400443': ('33400443', 'vertebroplastiek', 'afgewezen', ZWAK + 'retrospectief, cementvullingsgraad als voorspeller van lokale botdestructie na PVP (48 patienten); technische voorspeller'),
 '10.1080/08941939.2021.1931575': ('34085878', 'hcc-ablatie', 'afgewezen', ZWAK + 'eenarmig no-touch RFA met perfusie (56 patienten), korte follow-up'),
 '10.1016/j.jpra.2020.12.004': ('33490356', 'ect', 'afgewezen', ZWAK + 'littekentevredenheid na ECT tegen excisie bij basaalcelcarcinoom, 14 tegen 11 respondenten'),
 '10.22575/interventionalradiology.2021-0007': ('35912281', 'hcc-tace', 'gezien_archief', 'retrospectief (49 patienten): poortaderschade op CT tijdens arteriele portografie vaker na DEB-TACE dan na lipiodol-TACE (70,8% tegen 20%); beeldvormend surrogaat, klein; signalering voor de veiligheid van DEB-TACE'),
 '10.1097/md.0000000000024060': ('33429769', 'hcc-tace', 'afgewezen', 'prognostische biomarker (circulerende tumorcellen) bij TACE, geen behandelvergelijking'),
 '10.26355/eurrev_202101_24404': ('33506926', 'hcc-tare', 'afgewezen', 'beeldvorming: CT-perfusie als voorspeller van respons na TARE, geen behandeluitkomst'),
 '10.1007/s00432-021-03760-x': ('34405295', 'hcc-ablatie', 'afgewezen', 'geen getallen: DEB-TACE plus MWA tegen MWA bij vroeg HCC (47 tegen 55), het abstract noemt geen getallen voor respons of overleving'),
 '10.1016/j.acuroe.2021.02.009': ('34764049', None, 'afgewezen', 'geen kaart: preoperatieve embolisatie van de nierarterie bij niercelcarcinoom met tumortrombus in de nierader (9 van 46 patienten)'),
 '10.14744/hf.2021.2021.0029': ('35784908', 'hcc-tace', 'afgewezen', ZWAK + 'eencentrum eenarmig DEB-TACE (40 patienten), geen overlevingsgetallen'),
 '10.3390/cancers13091992': ('33919073', 'bc-lever', 'afgewezen', ZWAK + 'medicamenteuze profylaxe van stralingsleverziekte na radio-embolisatie bij levermetastasen van borstkanker (59 tegen 34), historische vergelijking'),
 '10.5114/ceh.2021.104397': ('34027117', 'hcc-ablatie', 'afgewezen', ZWAK + 'eenarmig (52 patienten), recidief na ablatie bij gebruik van direct werkende antivirale middelen; vraag over antivirale therapie'),
 '10.5114/jcb.2021.112118': ('35079254', 'hcc-tace', 'afgewezen', ZWAK + 'retrospectief poortaderstent met jodium-125 plus TACE en sorafenib (28 tegen 25)'),
 '10.1080/13645706.2019.1678173': ('31621453', 'long-ablatie', 'afgewezen', ZWAK + 'eenarmig retrospectief MWA bij ouderen met gevorderd NSCLC (54 patienten), met of zonder chemotherapie'),
 '10.1097/md.0000000000023581': ('33545932', None, 'afgewezen', 'geen kaart: arteriele embolisatie bij bloeding na partiele nefrectomie (voorspellers, 12 patienten met vaatcomplicaties)'),
 '10.1186/s12885-021-08099-7': ('33827464', 'hcc-ablatie', 'gezien_archief', 'retrospectief MR- tegen CT-geleide MWA bij HCC tot 5 cm (54 tegen 47): geen verschil in lokale progressie of overleving, minder complicaties onder MR; navigatievraag, niet gematcht'),
 '10.4055/cios19179': ('34094020', 'bot-ablatie', 'afgewezen', ZWAK + 'eenarmig RFA bij moeilijk resectabele bottumoren (43 patienten, gemengde histologie), pijnscore'),
 '10.1002/ags3.12449': ('34337303', 'hcc-ablatie', 'afgewezen', ZWAK + 'behandeling van intrahepatisch recidief na resectie, ablatiegroep slechts 11 patienten, niet gecorrigeerd'),
 '10.1089/cbr.2020.3647': ('32551979', 'hcc-ablatie', 'afgewezen', 'verkeerde interventie: jodium-125-brachytherapie na onvolledige RFA (13 tegen 29)'),
 '10.1097/coc.0000000000000827': ('34028371', None, 'afgewezen', 'buiten IR: beloop van epithelioid hemangio-endothelioom, ablatie slechts bij een klein deel'),
 '10.1097/md.0000000000026584': ('34232206', 'hcc-tace', 'afgewezen', 'prognostische factor: microvasculaire invasie en necrose na TACE voor resectie, geen behandelvergelijking'),
 '10.21873/invivo.12621': ('34697157', 'cca-arterieel', 'afgewezen', 'beeldvorming: wash-out van lipiodol na cTACE, geen klinische uitkomst'),
 '10.1111/os.12865': ('33442922', None, 'afgewezen', 'buiten IR: curettage met intraoperatieve microwave bij reuzenceltumor van bot (chirurgie)'),
 '10.1002/pbc.29173': ('34061441', None, 'afgewezen', 'buiten IR: antistolling bij tumortrombus bij kinderen'),
 '10.1080/02656736.2021.1979257': ('34542009', 'crc-ablatie', 'gezien_archief', 'eencentrum MR-geleide thermoablatie van recidief na leverresectie (57 patienten, gemengde tumoren): mediane OS 40 maanden; COLLISION en de gematchte cohorten op de pagina laten de waarde van ablatie bij CRLM beter zien'),
}


def schrijf(obj, pad):
    with open(pad, 'w') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write('\n')


def sleutel(it):
    if it.get('doi'):
        return it['doi'].lower()
    if it.get('pmid'):
        return 'pmid:' + str(it['pmid'])
    return None


def main():
    titels = {}
    for it in json.load(open('data/archief/grens.json'))['items']:
        k = sleutel(it)
        if k in BESLUITEN and JAREN[0] <= it['jaar'] <= JAREN[1]:
            titels.setdefault(k, it['titel'])
    ontbreekt = [k for k in BESLUITEN if k not in titels]
    if ontbreekt:
        sys.exit(f'NIET IN grens.json (jaar {JAREN[0]} tot en met {JAREN[1]}): {ontbreekt}')

    d = json.load(open('content.json'))
    tijdschr = d.get('tijdschriften', {})
    wijz = []
    for p in PUBS:
        c = d['cards'][p['kaart']]
        url = 'https://doi.org/' + p['doi']
        sc = dict(p['score'])
        sc['t'] = 'A' if p['tijdschrift'] in tijdschr.get('A', []) else 'B' if p['tijdschrift'] in tijdschr.get('B', []) else 'C'
        bestaand = {norm(r[2]) for t in ('nl', 'en') for k in ('guides', 'core', 'latest', 'ongoing') for r in c[t][k]}
        bestaande_titels = {r[0].lower().rstrip('.') for k in ('core', 'latest') for r in c['nl'][k]}
        if norm(url) not in bestaand and p['titel'].lower() not in bestaande_titels:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            for t in ('nl', 'en'):
                c[t]['latest'].append([p['titel'], venue, url, p[t], p['sk'], p['auteur'], sc])
            wijz.append(f"{p['kaart']}: {url}")
        for t in ('nl', 'en'):
            c[t].setdefault('vgl_pop', {}).setdefault(norm(url), p['groep'])
            if p.get('vgl_' + t):
                c[t].setdefault('vgl_res', {}).setdefault(norm(url), p['vgl_' + t])

    for kaart, pad, taal, oud, nieuw in VERVANG:
        c = d['cards'][kaart][taal]
        if pad[0] == 'res_groepen':
            groep = next(g for g in c['res_groepen'] if g['id'] == pad[1])
            regel = next((r for r in groep['regels'] if r['m'] == pad[2]), None)
            if regel is None:
                sys.exit(f'REGEL NIET GEVONDEN (verse inhoud lezen): {kaart}/{pad}/{taal}')
            cur = regel[pad[3]]
            if nieuw in cur:
                continue
            if oud not in cur:
                sys.exit(f'ANKER NIET GEVONDEN (verse inhoud lezen): {kaart}/{pad}/{taal}: {oud[:60]}')
            regel[pad[3]] = cur.replace(oud, nieuw, 1)
        else:
            lijst = c[pad[0]]
            idx = next((i for i, s in enumerate(lijst) if pad[1] in s), None)
            if idx is None:
                sys.exit(f'ITEM NIET GEVONDEN (verse inhoud lezen): {kaart}/{pad}/{taal}')
            if nieuw in lijst[idx]:
                continue
            if oud not in lijst[idx]:
                sys.exit(f'ANKER NIET GEVONDEN (verse inhoud lezen): {kaart}/{pad}/{taal}: {oud[:60]}')
            lijst[idx] = lijst[idx].replace(oud, nieuw, 1)
        wijz.append(f'tekst {kaart}/{"/".join(pad)}/{taal}')

    for lang, kort in AFKORTINGEN.items():
        if lang not in d.setdefault('afkortingen', {}):
            d['afkortingen'][lang] = kort
            wijz.append(f'afkorting {lang}')

    if wijz:
        d['bijgewerkt'] = DATUM
        schrijf(d, 'content.json')

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pop = {k: v for k, v in p['pop'].items() if v is not None}
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), pop)
    schrijf(pc, 'pipeline/populatie-correcties.json')

    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': p['vs'], 'reden': p['vsreden'], 'door': DOOR})
    schrijf(vc, 'pipeline/vergelijkingen-correcties.json')

    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw = overgeslagen = 0
    for k, (pmid, kaart, besluit, reden) in BESLUITEN.items():
        doi = None if k.startswith('pmid:') else k
        if (doi and doi in al_doi) or (pmid and pmid in al_pmid):
            overgeslagen += 1
            continue
        rec = {}
        if doi:
            rec['doi'] = doi
        if pmid:
            rec['pmid'] = pmid
        titel = re.sub(r'^\[(.*)\]\.?$', r'\1', titels[k]).rstrip('.')
        rec.update({'titel': titel, 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(rec)
        nieuw += 1
    schrijf(g, 'pipeline/gezien.json')
    print('wijzigingen:', wijz)
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', nieuw, 'al gezien (overgeslagen):', overgeslagen)


if __name__ == '__main__':
    main()
