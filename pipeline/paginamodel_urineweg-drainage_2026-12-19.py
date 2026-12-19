#!/usr/bin/env python3
"""Inhaalslag paginamodel, 19 december 2026: urineweg-drainage (alle stappen plus stap 5, lay 2).

Herdraaibaar: zet de velden van deze ene pagina op een vaste inhoud en voegt drie
publicaties toe als ze er nog niet staan. Getallen komen uit data/bronnen/abstracts.json,
data/archief/screening/*.json of uit zelf gelezen pagina's (CIRSE-standaard op Springer,
SIR-kwaliteitsnormen 2016 (pdf), Gauhar et al. op PMC, New et al. op MDPI, Wang et al. op
Spandidos, Shah et al. op PMC).
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = 'urineweg-drainage'
DATUM = '2026-12-19'
CP = os.path.join(ROOT, 'content.json')


def norm(u):
    u = u.lower()
    u = re.sub(r'^https?://', '', u)
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


IR = 'class="irplus"'

# ---------------------------------------------------------------- vaste sleutels
U_GAUHAR = 'doi.org/10.1590/s1677-5538.ibju.2022.0225'
U_AHMAD = 'doi.org/10.1016/j.urology.2024.05.042'
U_ESHU = 'doi.org/10.48083/aykf2124'
U_KU = 'doi.org/10.1016/j.urology.2004.06.029'
U_GHAN = 'link.springer.com/article/10.1186/s12894-024-01640-3'
U_SHV = 'doi.org/10.1007/s00520-022-07354-2'
U_LAP = 'doi.org/10.1111/j.1447-0756.2010.01486.x'
U_TIB = 'doi.org/10.1590/0100-3984.2018.0127'
U_TLI = 'doi.org/10.1016/j.amsu.2021.102726'
U_CARR = 'doi.org/10.1007/s00270-007-9016-7'

CIRSE = 'https://link.springer.com/article/10.1007/s00270-025-04328-9'
SIR = 'https://servei.org/wp-content/uploads/Guidelines-for-percutaneous-Nephrostomy-JVIR.pdf'

# ---------------------------------------------------------------- nieuwe publicaties (stap 3b/3c)
NIEUW = {
    'nl': [
        ['Percutaneous nephrostomy versus antegrade double-J stent placement in the treatment of malignant obstructive uropathy: a cost-effectiveness analysis from the perspective of the Brazilian public health care system',
         'Radiologia Brasileira · 2019', 'https://doi.org/10.1590/0100-3984.2018.0127',
         '<b>Opzet:</b> retrospectieve kosteneffectiviteitsanalyse met beslismodel in een Braziliaans publiek ziekenhuis: 41 patiënten met maligne obstructieve uropathie, 16 met een antegrade double J-stent (26 procedures) en 10 met een percutane nefrostomie (15 procedures). <b>Resultaten:</b> geen significante complicaties (eenmaal lage rugpijn, eenmaal een voorbijgaand retroperitoneaal hematoom); gemiddelde ingreepduur 24 minuten; klinisch succes 97,5%; gemiddelde kosten van de antegrade stent US$164,10 tegen US$552,20 voor de nefrostomie. <b>Betekenis:</b> bij een gedilateerd systeem is een antegrade stent in één zitting een goedkoper alternatief voor een nefrostomie; klein aantal, kosten uit één zorgsysteem.',
         201901, 'Tibana et al.', {'d': 'retro', 'n': 41, 'mc': 0, 'cmp': 1, 't': 'C'}],
        ['Antegrade double-J stent placement for the treatment of malignant obstructive uropathy: A retrospective cohort study',
         'Annals of Medicine and Surgery · 2021', 'https://doi.org/10.1016/j.amsu.2021.102726',
         '<b>Opzet:</b> retrospectieve serie van opeenvolgende patiënten met maligne obstructieve uropathie die op een afdeling interventieradiologie in Tunesië (2013 tot 2020) een antegrade ureterstent kregen, 188 pogingen. <b>Resultaten:</b> bij 63 patiënten was een retrograde poging mislukt; 103 keer in één zitting; anders eerst een nefrostomie gedurende gemiddeld 22,4 dagen; slechts vier patiënten hadden algehele anesthesie nodig; klinisch succes 96%; opname nodig bij twee patiënten voor een perirenaal abces en drie voor hematurie. <b>Betekenis:</b> de antegrade route lukt meestal zonder algehele of spinale anesthesie, ook na een mislukte retrograde poging; niet vergelijkend.',
         202101, 'Tlili et al.', {'d': 'serie', 'mc': 0, 'cmp': 0, 't': 'C'}],
        ['Quality of life with tandem ureteral stents compared to percutaneous nephrostomy for malignant ureteral obstruction',
         'Supportive Care in Cancer · 2022', 'https://doi.org/10.1007/s00520-022-07354-2',
         '<b>Opzet:</b> single-center vragenlijststudie (2019 tot 2020) bij patiënten met maligne ureterobstructie: 74 met een nefrostomie en 30 met tandemureterstents; kwaliteit van leven, kathetergerelateerde klachten en voorkeur. <b>Resultaten:</b> geen statistisch significant verschil in kwaliteit van leven of kathetergerelateerde klachten; het type drain voorspelde die niet; 84% (11 van 13) van de patiënten met ervaring met beide gaf de voorkeur aan de tandemstents. <b>Betekenis:</b> beide drains belasten de kwaliteit van leven in gelijke mate; niet gerandomiseerd en kleine voorkeursgroep.',
         202201, 'Shvero et al.', {'d': 'retro', 'n': 104, 'mc': 0, 'cmp': 1, 't': 'C'}],
    ],
    'en': [
        ['Percutaneous nephrostomy versus antegrade double-J stent placement in the treatment of malignant obstructive uropathy: a cost-effectiveness analysis from the perspective of the Brazilian public health care system',
         'Radiologia Brasileira · 2019', 'https://doi.org/10.1590/0100-3984.2018.0127',
         '<b>Design:</b> retrospective cost-effectiveness analysis with a decision model in a Brazilian public hospital: 41 patients with malignant obstructive uropathy, 16 with an antegrade double J stent (26 procedures) and 10 with a percutaneous nephrostomy (15 procedures). <b>Results:</b> no significant complications (one case of low back pain, one transient retroperitoneal haematoma); mean procedure time 24 minutes; clinical success 97.5%; mean cost of the antegrade stent US$164.10 versus US$552.20 for nephrostomy. <b>Meaning:</b> with a dilated system, a single-stage antegrade stent is a cheaper alternative to nephrostomy; small numbers, costs from a single health system.',
         201901, 'Tibana et al.', {'d': 'retro', 'n': 41, 'mc': 0, 'cmp': 1, 't': 'C'}],
        ['Antegrade double-J stent placement for the treatment of malignant obstructive uropathy: A retrospective cohort study',
         'Annals of Medicine and Surgery · 2021', 'https://doi.org/10.1016/j.amsu.2021.102726',
         '<b>Design:</b> retrospective series of consecutive patients with malignant obstructive uropathy who received an antegrade ureteric stent in an interventional radiology department in Tunisia (2013 to 2020), 188 attempts. <b>Results:</b> a retrograde attempt had failed in 63 patients; 103 single-stage procedures; otherwise a nephrostomy first for a mean of 22.4 days; only four patients required general anaesthesia; clinical success 96%; admission needed in two patients for a perirenal abscess and three for haematuria. <b>Meaning:</b> the antegrade route usually succeeds without general or spinal anaesthesia, also after a failed retrograde attempt; not comparative.',
         202101, 'Tlili et al.', {'d': 'serie', 'mc': 0, 'cmp': 0, 't': 'C'}],
        ['Quality of life with tandem ureteral stents compared to percutaneous nephrostomy for malignant ureteral obstruction',
         'Supportive Care in Cancer · 2022', 'https://doi.org/10.1007/s00520-022-07354-2',
         '<b>Design:</b> single-centre questionnaire study (2019 to 2020) in patients with malignant ureteric obstruction: 74 with a nephrostomy and 30 with tandem ureteric stents; quality of life, tube-related symptoms and preference. <b>Results:</b> no statistically significant difference in quality of life or tube-related symptoms; drain type did not predict them; 84% (11 of 13) of patients with experience of both preferred the tandem stents. <b>Meaning:</b> both drains burden quality of life to a similar degree; not randomised, small preference group.',
         202201, 'Shvero et al.', {'d': 'retro', 'n': 104, 'mc': 0, 'cmp': 1, 't': 'C'}],
    ],
}

# auteur aanvullen (veld 6) na controle bij de bron; en sorteersleutel SIUJ (september 2023, DOAJ)
AUTEUR = {'mdpi.com/2077-0383/10/11/2354': 'New et al.', U_ESHU: 'Eshumani et al.', 'doi.org/10.1002/bco2.340': 'Shah et al.'}
SORT = {U_ESHU: 202309}

# ---------------------------------------------------------------- teksten
T = {}
T['nl'] = {
    'date': 'Herzien: 19 dec 2026 · v2.0',
    'lay': 2,
    'naam_kort': 'Percutane drainage',
    'grade': 'Bewijs: drie systematische reviews van niet-gerandomiseerde vergelijkingen met de retrograde stent (twee met meta-analyse), retrospectieve series en één prospectief cohort tegenover afzien van drainage; geen gerandomiseerde studies.',
    'bl': 'Percutane nefrostomie, zo nodig gevolgd door een antegrade ureterstent, heft maligne ureterobstructie vrijwel altijd op, ook als een retrograde stent niet lukt.\n\n'
          'In 25 directe vergelijkingen slaagde nefrostomie bij 98,8% tegen 70,3% voor de retrograde stent (Eshumani et al., SIUJ 2023). Een meta-analyse van 18 studies bevestigt dat de drainage na nefrostomie minder vaak faalt (Ahmad et al., Urology 2024). '
          'De overleving na drainage is kort, gemiddeld 5,6 maanden (New et al., J Clin Med 2021). In een prospectief cohort bij cervixcarcinoom was de overleving na 12 maanden niet beter dan zonder drainage (Lapitan et al., J Obstet Gynaecol Res 2011). Gerandomiseerde studies ontbreken.',
    'sterk': {
        'punten': [
            '<b>Lukt ook waar de retrograde stent faalt</b>: technisch succes 98,8% tegen 70,3% (Eshumani et al., SIUJ 2023); drainage die faalde door verstopping bij 1 van 80 na nefrostomie tegen 8 van 68 na een interne stent (p=0,012; Ku et al., Urology 2004).',
            '<b>Zonder narcose, ook als interne stent</b>: bij 188 antegrade stentplaatsingen hadden 4 patiënten algehele anesthesie nodig (Tlili et al., Ann Med Surg 2021). In Brazilië kostte een antegrade stent ruim 70% minder dan een nefrostomie (41 patiënten; Tibana et al., Radiol Bras 2019).',
            '<b class="kant">Kanttekening</b>: met een retrograde stent was de ingreep 10,3 minuten en de opname 1,3 dag korter, met minder dislocaties (OR 0,25; Gauhar et al., Int Braz J Urol 2022); opnameduur en kosten waren hoger na nefrostomie (Eshumani et al., SIUJ 2023).',
        ],
        'bronnen': [
            {'t': 'Eshumani et al., SIUJ 2023', 'u': 'https://doi.org/10.48083/aykf2124'},
            {'t': 'Ku et al., Urology 2004', 'u': 'https://doi.org/10.1016/j.urology.2004.06.029'},
            {'t': 'Tlili et al., Ann Med Surg 2021', 'u': 'https://doi.org/10.1016/j.amsu.2021.102726'},
            {'t': 'Tibana et al., Radiol Bras 2019 (kosten)', 'u': 'https://doi.org/10.1590/0100-3984.2018.0127'},
            {'t': 'Gauhar et al., Int Braz J Urol 2022', 'u': 'https://doi.org/10.1590/S1677-5538.IBJU.2022.0225'},
        ],
        'kort': [
            ['Lukt vrijwel altijd', '98,8% technisch succes tegen 70,3% voor de retrograde stent'],
            ['Zonder narcose', '4 patiënten met algehele anesthesie bij 188 antegrade stentplaatsingen'],
            ['Antegrade stent goedkoper', 'ruim 70% minder kosten dan een nefrostomie (Brazilië)'],
        ],
    },
    'crit': [
        'Maligne ureterobstructie met nierinsufficiëntie, urosepsis of pyonefrose; een geïnfecteerde, geobstrueerde nier is een spoedindicatie (CIRSE-standaard, Cardiovasc Intervent Radiol 2026).',
        'Retrograde stent mislukt of weinig kansrijk: blaaswandinvasie, hydronefrose boven 30 mm of ECOG 2 of hoger (Wang et al., Oncol Lett 2016; Kim et al., PLOS ONE 2017).',
        'Drainage maakt verdere oncologische behandeling mogelijk; bespreek dat vooraf in een MDO met urologie en oncologie (Corkill et al., J Clin Urol 2023).',
    ],
    'lim': [
        'Zeer beperkte prognose: gemiddeld 5,6 maanden overleving en 30,8% overleed tijdens dezelfde opname (New et al., J Clin Med 2021); afzien van drainage is dan een legitieme keuze.',
        'Unilaterale obstructie zonder pijn of infectie bij een korte levensverwachting mag onbehandeld blijven (CIRSE-standaard, Cardiovasc Intervent Radiol 2026).',
        'Een nefrostomiekatheter moet aanvankelijk om de 6 tot 8 weken worden gewisseld en disloceert vaker dan een interne stent; bij een verwachte overleving boven een jaar een metalen stent overwegen (CIRSE-standaard, Cardiovasc Intervent Radiol 2026).',
    ],
    'results': [
        '<b>Technisch succes</b>: nefrostomie bij een gedilateerd systeem 96 tot 100% in de literatuur (SIR-drempel 96%), bij een niet-gedilateerd systeem 82 tot 96% (drempel 80%) (SIR-kwaliteitsnormen, J Vasc Interv Radiol 2016); antegrade double J-stent: klinisch succes 96% (Tlili et al., Ann Med Surg 2021).',
        '<b>Falen van de retrograde stent</b>: bij 34,7% van 202 ureters, met ECOG 2 of hoger, hydronefrose boven 30 mm en blaaswandinvasie als voorspellers (Wang et al., Oncol Lett 2016); per patiënt 14,1%, met graad 4-hydronefrose (HR 4,10) en blaasinvasie (HR 4,78) (Kim et al., PLOS ONE 2017).',
        '<b>Overleving na drainage</b>: gemiddeld 5,6 maanden en 30,8% overleed tijdens dezelfde opname (New et al., J Clin Med 2021); mediaan ongeveer 11,7 maanden over 82 studies (Shah et al., BJUI Compass 2024); na een interne stent mediaan 266 dagen (Matsuura et al., Support Care Cancer 2020).',
        '<b>Wat drainage oplevert</b>: in een prospectief cohort van 119 acute patiënten verbeterde de eGFR bij ontslag ook zonder interventie, en was de overleving na interventie alleen beter als verdere behandeling volgde (Corkill et al., J Clin Urol 2023).',
        '<b>Infectie</b>: pyelonefritis bij 56,5% binnen twee jaar (Selman Mert et al., Actas Urol Esp 2026); urineweginfectie na de eerste plaatsing 0 van 158 met en 3 van 66 zonder antibioticaprofylaxe, maar een meta-analyse vond geen bescherming (OR 0,883) (Zanon et al., Front Radiol 2026).',
        '<b>Ernstige complicaties</b>: septische shock bij nefrostomie voor pyonefrose 7 tot 9%, niet-doelorgaanpunctie 0,1 tot 0,2% en overlijden binnen 30 dagen 0,192% (CIRSE-standaard, Cardiovasc Intervent Radiol 2026).',
    ],
    'alts_0': ['Retrograde ureterstent', 'Eerste keuze wanneer haalbaar, vooral zonder blaaswandinvasie of ernstige hydronefrose; de vergelijking met nefrostomie staat bij de resultaten.'],
    'res_groepen': [
        {'id': 'succes', 'titel': 'Haalbaarheid en succes van de drainage',
         'regels': [
             {'m': 'Technisch succes nefrostomie, gedilateerd systeem', 'g': '96 tot 100%', 'b': 'Drempel 96%; niet-gedilateerd 82 tot 96% (SIR-kwaliteitsnormen, J Vasc Interv Radiol 2016)'},
             {'m': 'Retrograde stent mislukt', 'g': '34,7%', 'b': '202 ureters bij 164 patiënten (Wang et al., Oncol Lett 2016); per patiënt 14,1% bij 284 patiënten (Kim et al., PLOS ONE 2017)'},
             {'m': 'Antegrade double J-stent: klinisch succes', 'g': '96%', 'b': '188 pogingen, 63 na een mislukte retrograde poging (Tlili et al., Ann Med Surg 2021)'},
             {'m': 'Antegrade stent zonder voorafgaande nefrostomie: technisch succes', 'g': '98,89%', 'b': '45 patiënten, geen majeure complicaties (Carrafiello et al., Cardiovasc Intervent Radiol 2007)'},
         ],
         'vgl_sam': {
             'drainage|endoscopisch': {
                 'k': 'Nefrostomie <span class="irplus">slaagt vaker en faalt minder vaak als drainage</span>; een interne stent geeft een kortere ingreep en opname en minder dislocaties. Geen gerandomiseerde studies.',
                 'o': 'Geen verschil in overleving (Gauhar et al., Int Braz J Urol 2022).',
                 'h': '<span class="irplus">Technisch succes 98,8% tegen 70,3%</span>, conversie van stent naar nefrostomie gemiddeld 22,5% (Eshumani et al., SIUJ 2023). Minder procedurefalen (p&lt;0,00001) en interventiefalen (p=0,0004) na nefrostomie (Ahmad et al., Urology 2024); drainage die faalde door verstopping 1 van 80 tegen 8 van 68 (p=0,012; Ku et al., Urology 2004).',
                 'b': 'Met de stent een 10,3 minuten kortere ingreep, een 1,3 dag kortere opname en minder dislocaties (OR 0,25), zonder verschil in complicaties of koorts (Gauhar et al., Int Braz J Urol 2022); opnameduur en kosten hoger na nefrostomie (Eshumani et al., SIUJ 2023).',
                 'f': 'Kwaliteit van leven vergelijkbaar (Eshumani et al., SIUJ 2023; Shvero et al., Support Care Cancer 2022); 11 van 13 patiënten met ervaring met beide kozen de interne stents (Shvero et al.).',
                 'n': 'Reviews van retrospectieve en niet-gerandomiseerde studies met heterogene populaties; Eshumani poolde niet en Gauhar vermeldt de plaatsingsroute van de stent niet.',
             },
         }},
        {'id': 'prog', 'titel': 'Prognose en effect op overleving',
         'regels': [
             {'m': 'Gemiddelde overleving na nefrostomie', 'g': '5,6 maanden', 'b': '21 studies, 1674 patiënten; spreiding 2 tot 8,5 maanden (New et al., J Clin Med 2021)'},
             {'m': 'Overleden tijdens dezelfde opname', 'g': '30,8%', 'b': 'Gemiddelde, spreiding 12,5 tot 70% (New et al., J Clin Med 2021)'},
             {'m': 'Mediane overleving na interventie', 'g': 'ongeveer 11,7 maanden', 'b': '82 studies, 8796 patiënten, meest retrospectief (Shah et al., BJUI Compass 2024)'},
             {'m': 'Mediane overleving na een interne stent', 'g': '266 dagen', 'b': '93 patiënten; 807 tot 12 dagen naar risicogroep (Matsuura et al., Support Care Cancer 2020)'},
         ],
         'vgl_sam': {
             'drainage|conservatief': {
                 'k': 'Drainage gaf op korte termijn een betere overleving dan afzien ervan, maar na 12 maanden en in kwaliteit van leven geen verschil. Dit berust op één studie.',
                 'o': 'Overleving na 12 maanden niet hoger bij wie drainage kreeg (93 patiënten) dan bij wie met een indicatie afzag (56), wel op kortere termijn (Lapitan et al., J Obstet Gynaecol Res 2011).',
                 'f': 'Kwaliteit van leven verschilde op geen enkel meetmoment (Lapitan et al., J Obstet Gynaecol Res 2011).',
                 'n': 'Eén prospectief, niet-gerandomiseerd cohort bij gevorderd cervixcarcinoom in Manila; wie afzag kan systematisch verschillen.',
             },
         }},
        {'id': 'alg', 'titel': 'Veiligheid en techniek', 'vgl_sam': {},
         'regels': [
             {'m': 'Septische shock bij nefrostomie voor pyonefrose', 'g': '7 tot 9%', 'b': 'Onbehandeld overlijdt tot 19% van de ernstige gevallen (CIRSE-standaard, Cardiovasc Intervent Radiol 2026)'},
             {'m': 'Overlijden binnen 30 dagen', 'g': '0,192%', 'b': 'Niet-doelorgaanpunctie 0,1 tot 0,2% (CIRSE-standaard, Cardiovasc Intervent Radiol 2026)'},
             {'m': 'Pyelonefritis binnen twee jaar', 'g': '56,5%', 'b': '115 patiënten, prospectief (Selman Mert et al., Actas Urol Esp 2026)'},
             {'m': 'Urineweginfectie na eerste plaatsing, met tegen zonder profylaxe', 'g': '0 van 158 tegen 3 van 66', 'b': 'Bij wissels geen verschil; meta-analyse OR 0,883 (Zanon et al., Front Radiol 2026)'},
         ]},
    ],
    'res_noot': 'Alle vergelijkingen met de retrograde stent zijn retrospectief of niet-gerandomiseerd en heterogeen. De overleving na drainage weerspiegelt vooral de onderliggende ziekte en de verdere behandeling.',
    'vgl_res': {
        U_GAUHAR: 'Stent: ingreep 10,3 minuten korter, opname 1,3 dag korter en minder dislocaties (OR 0,25); geen verschil in complicaties, creatininedaling, koorts of overleving.',
        U_AHMAD: '<span class="irplus">Minder procedure- en interventiefalen na nefrostomie</span> (p&lt;0,00001 en p=0,0004); stent beter voor dislocaties (p=0,003), ingreepduur en opnameduur (beide p&lt;0,00001).',
        U_ESHU: '<span class="irplus">Technisch succes 98,8% tegen 70,3%</span>; conversie van stent naar nefrostomie gemiddeld 22,5%; opnameduur en kosten hoger na nefrostomie; niet gepoold.',
        U_KU: '<span class="irplus">Drainage faalde door verstopping bij 1 van 80 tegen 8 van 68</span> (p=0,012); geen verschil in koorts, pyelonefritis of totale complicaties.',
        U_GHAN: 'Geen significant verschil in complicaties, IC-opname of nierfunctie; creatinine en ureum bleven na beide vaak afwijkend.',
        U_SHV: 'Geen verschil in kwaliteit van leven of kathetergerelateerde klachten (74 nefrostomie, 30 tandemstents); 11 van 13 met ervaring met beide kozen de interne stents.',
        U_LAP: 'Op korte termijn betere overleving met drainage; na 12 maanden geen verschil met afzien ervan, en geen verschil in kwaliteit van leven.',
    },
    'gl_kort': {
        CIRSE: 'Nefrostomie heeft geen absolute contra-indicaties; een actieve urineweginfectie is een contra-indicatie voor een ureterstent. Bij maligne obstructie maakt een primaire metalen stent een vrijwel stent-and-forget-benadering mogelijk, met wissel pas bij overleving tot een jaar; een unilaterale obstructie zonder pijn of infectie mag bij een korte levensverwachting onbehandeld blijven.',
        SIR: 'Drempelwaarden voor nefrostomie: technisch succes 96% bij een gedilateerd en 80% bij een niet-gedilateerd systeem; septische shock 4% (bij pyonefrose 10%) en bloeding met transfusie 4%. Maligniteit staat bij de indicaties voor drainage, maar krijgt geen eigen drempels.',
    },
    'pos_g': 'Geen urologische of oncologische richtlijn specifiek voor deze indicatie; de CIRSE-standaard en de SIR-kwaliteitsnormen geven de techniek en de drempelwaarden.',
}

T['en'] = {
    'date': 'Reviewed: 19 Dec 2026 · v2.0',
    'lay': 2,
    'naam_kort': 'Percutaneous drainage',
    'grade': 'Evidence: three systematic reviews of non-randomised comparisons with the retrograde stent (two with meta-analysis), retrospective series and one prospective cohort against withholding drainage; no randomised trials.',
    'bl': 'Percutaneous nephrostomy, followed by an antegrade ureteric stent where needed, relieves malignant ureteric obstruction almost always, also when a retrograde stent fails.\n\n'
          'In 25 head-to-head comparisons nephrostomy succeeded in 98.8% versus 70.3% for the retrograde stent (Eshumani et al., SIUJ 2023). A meta-analysis of 18 studies confirms that drainage fails less often after nephrostomy (Ahmad et al., Urology 2024). '
          'Survival after drainage is short, a mean of 5.6 months (New et al., J Clin Med 2021). In a prospective cohort in cervical cancer survival at 12 months was no better than without drainage (Lapitan et al., J Obstet Gynaecol Res 2011). Randomised trials are lacking.',
    'sterk': {
        'punten': [
            '<b>Succeeds where the retrograde stent fails</b>: technical success 98.8% versus 70.3% (Eshumani et al., SIUJ 2023); drainage failing through obstruction in 1 of 80 after nephrostomy versus 8 of 68 after an internal stent (p=0.012; Ku et al., Urology 2004).',
            '<b>No general anaesthesia, also as an internal stent</b>: in 188 antegrade stent placements 4 patients needed it (Tlili et al., Ann Med Surg 2021). In Brazil an antegrade stent cost just over 70% less than nephrostomy (41 patients; Tibana et al., Radiol Bras 2019).',
            '<b class="kant">Caveat</b>: with a retrograde stent the procedure was 10.3 minutes and the stay 1.3 days shorter, with fewer dislodgements (OR 0.25; Gauhar et al., Int Braz J Urol 2022); length of stay and costs were higher after nephrostomy (Eshumani et al., SIUJ 2023).',
        ],
        'bronnen': [
            {'t': 'Eshumani et al., SIUJ 2023', 'u': 'https://doi.org/10.48083/aykf2124'},
            {'t': 'Ku et al., Urology 2004', 'u': 'https://doi.org/10.1016/j.urology.2004.06.029'},
            {'t': 'Tlili et al., Ann Med Surg 2021', 'u': 'https://doi.org/10.1016/j.amsu.2021.102726'},
            {'t': 'Tibana et al., Radiol Bras 2019 (costs)', 'u': 'https://doi.org/10.1590/0100-3984.2018.0127'},
            {'t': 'Gauhar et al., Int Braz J Urol 2022', 'u': 'https://doi.org/10.1590/S1677-5538.IBJU.2022.0225'},
        ],
        'kort': [
            ['Almost always succeeds', '98.8% technical success versus 70.3% for the retrograde stent'],
            ['No general anaesthesia', '4 patients with general anaesthesia in 188 antegrade stent placements'],
            ['Antegrade stent cheaper', 'just over 70% lower cost than a nephrostomy (Brazil)'],
        ],
    },
    'crit': [
        'Malignant ureteric obstruction with renal failure, urosepsis or pyonephrosis; an infected obstructed kidney is an emergency (CIRSE standard, Cardiovasc Intervent Radiol 2026).',
        'Retrograde stent failed or unlikely to succeed: bladder wall invasion, hydronephrosis above 30 mm or ECOG 2 or higher (Wang et al., Oncol Lett 2016; Kim et al., PLOS ONE 2017).',
        'Drainage enables further oncological treatment; discuss this beforehand in an MDT with urology and oncology (Corkill et al., J Clin Urol 2023).',
    ],
    'lim': [
        'Very limited prognosis: mean survival 5.6 months and 30.8% died during the same admission (New et al., J Clin Med 2021); withholding drainage is then a legitimate choice.',
        'Unilateral obstruction without pain or infection with a short life expectancy may be left untreated (CIRSE standard, Cardiovasc Intervent Radiol 2026).',
        'A nephrostomy catheter needs exchange every 6 to 8 weeks initially and dislodges more often than an internal stent; with an expected survival beyond a year, consider a metal stent (CIRSE standard, Cardiovasc Intervent Radiol 2026).',
    ],
    'results': [
        '<b>Technical success</b>: nephrostomy in a dilated system 96 to 100% in the literature (SIR threshold 96%), in a non-dilated system 82 to 96% (threshold 80%) (SIR quality standards, J Vasc Interv Radiol 2016); antegrade double J stent: clinical success 96% (Tlili et al., Ann Med Surg 2021).',
        '<b>Failure of the retrograde stent</b>: in 34.7% of 202 ureters, with ECOG 2 or higher, hydronephrosis above 30 mm and bladder wall invasion as predictors (Wang et al., Oncol Lett 2016); per patient 14.1%, with grade 4 hydronephrosis (HR 4.10) and bladder invasion (HR 4.78) (Kim et al., PLOS ONE 2017).',
        '<b>Survival after drainage</b>: a mean of 5.6 months and 30.8% died during the same admission (New et al., J Clin Med 2021); median around 11.7 months across 82 studies (Shah et al., BJUI Compass 2024); after an internal stent median 266 days (Matsuura et al., Support Care Cancer 2020).',
        '<b>What drainage achieves</b>: in a prospective cohort of 119 acute patients eGFR at discharge improved also without intervention, and survival after intervention was only better when further treatment followed (Corkill et al., J Clin Urol 2023).',
        '<b>Infection</b>: pyelonephritis in 56.5% within two years (Selman Mert et al., Actas Urol Esp 2026); urinary tract infection after first placement 0 of 158 with and 3 of 66 without antibiotic prophylaxis, but a meta-analysis found no protection (OR 0.883) (Zanon et al., Front Radiol 2026).',
        '<b>Serious complications</b>: septic shock at nephrostomy for pyonephrosis 7 to 9%, non-target organ puncture 0.1 to 0.2% and death within 30 days 0.192% (CIRSE standard, Cardiovasc Intervent Radiol 2026).',
    ],
    'alts_0': ['Retrograde ureteric stent', 'First choice where feasible, particularly without bladder wall invasion or severe hydronephrosis; the comparison with nephrostomy is shown under the results.'],
    'res_groepen': [
        {'id': 'succes', 'titel': 'Feasibility and success of drainage',
         'regels': [
             {'m': 'Technical success of nephrostomy, dilated system', 'g': '96 to 100%', 'b': 'Threshold 96%; non-dilated 82 to 96% (SIR quality standards, J Vasc Interv Radiol 2016)'},
             {'m': 'Retrograde stent fails', 'g': '34.7%', 'b': '202 ureters in 164 patients (Wang et al., Oncol Lett 2016); per patient 14.1% in 284 patients (Kim et al., PLOS ONE 2017)'},
             {'m': 'Antegrade double J stent: clinical success', 'g': '96%', 'b': '188 attempts, 63 after a failed retrograde attempt (Tlili et al., Ann Med Surg 2021)'},
             {'m': 'Antegrade stent without prior nephrostomy: technical success', 'g': '98.89%', 'b': '45 patients, no major complications (Carrafiello et al., Cardiovasc Intervent Radiol 2007)'},
         ],
         'vgl_sam': {
             'drainage|endoscopisch': {
                 'k': 'Nephrostomy <span class="irplus">succeeds more often and fails less often as drainage</span>; an internal stent gives a shorter procedure and stay and fewer dislodgements. No randomised trials.',
                 'o': 'No difference in survival (Gauhar et al., Int Braz J Urol 2022).',
                 'h': '<span class="irplus">Technical success 98.8% versus 70.3%</span>, conversion from stent to nephrostomy a mean of 22.5% (Eshumani et al., SIUJ 2023). Fewer procedure failures (p&lt;0.00001) and intervention failures (p=0.0004) after nephrostomy (Ahmad et al., Urology 2024); drainage failing through obstruction 1 of 80 versus 8 of 68 (p=0.012; Ku et al., Urology 2004).',
                 'b': 'With the stent a 10.3 minutes shorter procedure, a 1.3 days shorter stay and fewer dislodgements (OR 0.25), with no difference in complications or fever (Gauhar et al., Int Braz J Urol 2022); length of stay and costs higher after nephrostomy (Eshumani et al., SIUJ 2023).',
                 'f': 'Quality of life comparable (Eshumani et al., SIUJ 2023; Shvero et al., Support Care Cancer 2022); 11 of 13 patients with experience of both chose the internal stents (Shvero et al.).',
                 'n': 'Reviews of retrospective and non-randomised studies with heterogeneous populations; Eshumani did not pool and Gauhar does not report the stent placement route.',
             },
         }},
        {'id': 'prog', 'titel': 'Prognosis and effect on survival',
         'regels': [
             {'m': 'Mean survival after nephrostomy', 'g': '5.6 months', 'b': '21 studies, 1674 patients; range 2 to 8.5 months (New et al., J Clin Med 2021)'},
             {'m': 'Died during the same admission', 'g': '30.8%', 'b': 'Mean, range 12.5 to 70% (New et al., J Clin Med 2021)'},
             {'m': 'Median survival after intervention', 'g': 'around 11.7 months', 'b': '82 studies, 8796 patients, mostly retrospective (Shah et al., BJUI Compass 2024)'},
             {'m': 'Median survival after an internal stent', 'g': '266 days', 'b': '93 patients; 807 to 12 days by risk group (Matsuura et al., Support Care Cancer 2020)'},
         ],
         'vgl_sam': {
             'drainage|conservatief': {
                 'k': 'Drainage gave better short-term survival than withholding it, but no difference at 12 months or in quality of life. This rests on a single study.',
                 'o': 'Survival at 12 months no higher in those who had drainage (93 patients) than in those with an indication who declined (56), but better in the shorter term (Lapitan et al., J Obstet Gynaecol Res 2011).',
                 'f': 'Quality of life did not differ at any time point (Lapitan et al., J Obstet Gynaecol Res 2011).',
                 'n': 'One prospective, non-randomised cohort in advanced cervical cancer in Manila; those who declined may differ systematically.',
             },
         }},
        {'id': 'alg', 'titel': 'Safety and technique', 'vgl_sam': {},
         'regels': [
             {'m': 'Septic shock at nephrostomy for pyonephrosis', 'g': '7 to 9%', 'b': 'Untreated, up to 19% of severe cases die (CIRSE standard, Cardiovasc Intervent Radiol 2026)'},
             {'m': 'Death within 30 days', 'g': '0.192%', 'b': 'Non-target organ puncture 0.1 to 0.2% (CIRSE standard, Cardiovasc Intervent Radiol 2026)'},
             {'m': 'Pyelonephritis within two years', 'g': '56.5%', 'b': '115 patients, prospective (Selman Mert et al., Actas Urol Esp 2026)'},
             {'m': 'Urinary tract infection after first placement, with versus without prophylaxis', 'g': '0 of 158 versus 3 of 66', 'b': 'No difference at exchanges; meta-analysis OR 0.883 (Zanon et al., Front Radiol 2026)'},
         ]},
    ],
    'res_noot': 'All comparisons with the retrograde stent are retrospective or non-randomised and heterogeneous. Survival after drainage mainly reflects the underlying disease and further treatment.',
    'vgl_res': {
        U_GAUHAR: 'Stent: procedure 10.3 minutes shorter, stay 1.3 days shorter and fewer dislodgements (OR 0.25); no difference in complications, creatinine reduction, fever or survival.',
        U_AHMAD: '<span class="irplus">Fewer procedure and intervention failures after nephrostomy</span> (p&lt;0.00001 and p=0.0004); stent better for dislodgement (p=0.003), procedure time and length of stay (both p&lt;0.00001).',
        U_ESHU: '<span class="irplus">Technical success 98.8% versus 70.3%</span>; conversion from stent to nephrostomy a mean of 22.5%; length of stay and costs higher after nephrostomy; not pooled.',
        U_KU: '<span class="irplus">Drainage failed through obstruction in 1 of 80 versus 8 of 68</span> (p=0.012); no difference in fever, pyelonephritis or overall complications.',
        U_GHAN: 'No significant difference in complications, ICU admission or renal function; creatinine and urea often remained abnormal after both.',
        U_SHV: 'No difference in quality of life or tube-related symptoms (74 nephrostomy, 30 tandem stents); 11 of 13 with experience of both chose the internal stents.',
        U_LAP: 'Better short-term survival with drainage; no difference at 12 months versus withholding it, and no difference in quality of life.',
    },
    'gl_kort': {
        CIRSE: 'Nephrostomy has no absolute contraindications; active urinary tract infection is a contraindication to a ureteric stent. In malignant obstruction a primary metal stent permits an almost stent-and-forget approach, with exchange only if the patient survives to one year; unilateral obstruction without pain or infection may be left untreated with a short life expectancy.',
        SIR: 'Thresholds for nephrostomy: technical success 96% in a dilated and 80% in a non-dilated system; septic shock 4% (10% with pyonephrosis) and haemorrhage requiring transfusion 4%. Malignancy is listed among the indications for drainage but has no thresholds of its own.',
    },
    'pos_g': 'No urological or oncological guideline specific to this indication; the CIRSE standard and the SIR quality standards set out the technique and the thresholds.',
}

# CIRSE-standaard: het document geeft geen technisch-succespercentage (nagelezen op de Springer-pagina);
# die zin in de samenvatting vervangen door wat er wel staat.
CIRSE_FIX = {
    'nl': ('technisch succes tegen 100% bij gedilateerde systemen; ', 'zesmaal meer complicaties bij punctie van een niet-gedilateerd systeem; '),
    'en': ('technical success approaching 100% in dilated systems; ', 'six times more complications when puncturing a non-dilated system; '),
}
CIRSE_FIX2 = {
    'nl': ('mortaliteit tot 19% bij onbehandelde geïnfecteerde obstructie', 'mortaliteit tot 19% bij onbehandelde ernstige geïnfecteerde obstructie'),
    'en': ('mortality up to 19% with untreated infected obstruction', 'mortality up to 19% with untreated severe infected obstruction'),
}

CORRECTIES = {
    U_GAUHAR: {'vs': ['drainage', 'endoscopisch'], 'reden': 'nefrostomie tegen double J-stent bij maligne ureterobstructie'},
    U_KU: {'vs': ['drainage', 'endoscopisch'], 'reden': 'nefrostomie tegen inwendige ureterstent'},
    U_GHAN: {'vs': ['drainage', 'endoscopisch'], 'reden': 'nefrostomie tegen double J-stent'},
    U_SHV: {'vs': ['drainage', 'endoscopisch'], 'reden': 'nefrostomie tegen tandemureterstents'},
    U_LAP: {'vs': ['drainage', 'conservatief'], 'reden': 'drainage tegen afzien van drainage, geen radiotherapievergelijking'},
    U_CARR: {'vs': [], 'reden': 'drie technieken van antegrade stentplaatsing, geen vergelijking tussen behandelingen'},
    U_TIB: {'vs': [], 'reden': 'antegrade stent tegen nefrostomie, beide percutaan; kostenanalyse binnen dezelfde familie'},
}


def main():
    d = json.load(open(CP, encoding='utf-8'))
    kaart = d['cards'][ID]
    for t in ('nl', 'en'):
        c = kaart[t]
        x = T[t]
        # nieuwe publicaties in latest, als ze er nog niet staan
        bestaand = {norm(r[2]) for L in ('core', 'latest') for r in c[L]}
        for rij in NIEUW[t]:
            if norm(rij[2]) not in bestaand:
                c['latest'].append(rij)
        # auteur en sorteersleutel aanvullen
        for L in ('core', 'latest'):
            for r in c[L]:
                k = norm(r[2])
                if k in AUTEUR and (len(r) < 6 or not r[5]):
                    while len(r) < 6:
                        r.append(None)
                    r[5] = AUTEUR[k]
                if k in SORT:
                    r[4] = SORT[k]
        # CIRSE-samenvatting corrigeren
        for g in c['guides']:
            if g[2] == CIRSE:
                for a, b in (CIRSE_FIX[t], CIRSE_FIX2[t]):
                    g[3] = g[3].replace(a, b)
                if t == 'nl':
                    g[3] = g[3].replace('waarbij wisselen alleen aan de orde is bij overleving boven één jaar', 'waarbij wisselen pas aan de orde is als de patiënt een jaar overleeft')
                else:
                    g[3] = g[3].replace('with exchange indicated only if the patient survives beyond one year', 'with exchange indicated only if the patient survives to one year')
        for f in ('date', 'lay', 'naam_kort', 'grade', 'bl', 'sterk', 'crit', 'lim', 'results', 'res_groepen', 'res_noot', 'vgl_res', 'gl_kort'):
            c[f] = json.loads(json.dumps(x[f]))
        c['vgl_pop'] = {U_GAUHAR: 'succes', U_AHMAD: 'succes', U_ESHU: 'succes', U_KU: 'succes', U_GHAN: 'succes', U_SHV: 'succes', U_LAP: 'prog'}
        c['alts'][0] = list(x['alts_0'])
        c.pop('nl_regel', None)  # geen Nederlandse richtlijn of vergoedingsstandpunt op de pagina
        d['pos'][ID][t]['g'] = x['pos_g']
        d['pos'][ID][t]['l'] = ''
    # lijsten even lang in beide talen
    for L in ('guides', 'core', 'latest', 'ongoing'):
        assert len(kaart['nl'][L]) == len(kaart['en'][L]), L
        for a, b in zip(kaart['nl'][L], kaart['en'][L]):
            assert norm(a[2]) == norm(b[2]), (L, a[2], b[2])
    d['afkortingen'].setdefault('Radiologia Brasileira', 'Radiol Bras')
    d['bijgewerkt'] = DATUM
    s = json.dumps(d, ensure_ascii=False, indent=1)
    assert '\u2013' not in json.dumps(kaart, ensure_ascii=False) and '\u2014' not in json.dumps(kaart, ensure_ascii=False)
    with open(CP, 'w', encoding='utf-8') as f:
        f.write(s)

    # vergelijkingen-correcties
    cp = os.path.join(ROOT, 'pipeline', 'vergelijkingen-correcties.json')
    vc = json.load(open(cp, encoding='utf-8'))
    for k, v in CORRECTIES.items():
        vc['pubs'][k] = dict(v, door='handmatig ' + DATUM)
    json.dump(vc, open(cp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

    # paginamodel.json: alleen de eigen regel
    pp = os.path.join(ROOT, 'pipeline', 'paginamodel.json')
    pm = json.load(open(pp, encoding='utf-8'))
    for p in pm['paginas']:
        if p['id'] == ID:
            p.update({'status': 'af', 'datum': DATUM, 'voordelen': True, 'opzet2': True, 'notities': NOTITIES})
    json.dump(pm, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

    # nagelopen.json
    np_ = os.path.join(ROOT, 'pipeline', 'nagelopen.json')
    nl = json.load(open(np_, encoding='utf-8'))
    nl[ID] = DATUM
    json.dump(nl, open(np_, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

    # gezien.json: de drie opgenomen publicaties
    gp = os.path.join(ROOT, 'pipeline', 'gezien.json')
    gz = json.load(open(gp, encoding='utf-8'))
    al = {(x.get('doi') or '').lower() for x in gz}
    for doi, titel, reden in [
        ('10.1590/0100-3984.2018.0127', NIEUW['nl'][0][0], 'kosten antegrade stent tegen nefrostomie (Brazilië) voor Kracht van IR; latest'),
        ('10.1016/j.amsu.2021.102726', NIEUW['nl'][1][0], 'antegrade stent zonder algehele anesthesie, klinisch succes 96%; voor Kracht van IR; latest'),
        ('10.1007/s00520-022-07354-2', NIEUW['nl'][2][0], 'kwaliteit van leven nefrostomie tegen tandemstents, geen verschil, voorkeur interne stent; vergelijking; latest'),
    ]:
        if doi not in al:
            gz.append({'doi': doi, 'titel': titel, 'datum': DATUM, 'kaart': ID, 'besluit': 'opgenomen', 'reden': reden, 'bron': 'archief'})
    json.dump(gz, open(gp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


NOTITIES = ('19-12-2026 (inhaalslag, alle stappen en lay 2). Richtlijnen: CIRSE-standaard (Springer) en SIR-kwaliteitsnormen 2016 (pdf) '
            'nagelezen; gl_kort voor beide. De CIRSE-standaard noemt geen technisch-succespercentage; de oude bewering "tegen 100% bij gedilateerde '
            'systemen" (CIRSE) is gecorrigeerd: dat getal komt uit de SIR-normen. Geen Nederlandse richtlijn of vergoedingsstandpunt, dus geen nl_regel. '
            'Vergelijkingen: drainage|endoscopisch (Gauhar, Ahmad, Eshumani, Ku, Ghannam, Shvero) en drainage|conservatief (Lapitan, één studie); '
            'Lapitan stond onterecht als radiotherapievergelijking. Voordelencheck: onderbouwd zijn technisch succes en minder falende drainage tegen de '
            'retrograde stent, geen algehele anesthesie bij antegrade stent (Tlili) en kosten antegrade stent tegen nefrostomie (Tibana, Brazilië). '
            'Niet te onderbouwen: dagbehandeling of poliklinische nefrostomie bij maligne obstructie (alleen Gray, Radiology 1996, geselecteerd en gemengd), '
            'tijd tot herstart van systemische therapie, kwantitatief nierfunctiebehoud, kosten tegen de retrograde stent (Eshumani: kosten en opnameduur '
            'juist hoger na nefrostomie, als kanttekening opgenomen). Niet geverifieerd en uit de zichtbare tekst gehaald: de percentages van Ghannam '
            '(BMC Urol 2024; Springer-pagina niet te openen) en de Ishioka-cijfers (abstract niet op te halen). Auteurs en instituten van de drie nieuwe '
            'publicaties niet ingevuld (Crossref en OpenAlex niet bereikbaar). Ontbrekende sleutelstudies voor een volgende ronde: Folkard et al., Int Urol '
            'Nephrol 2020 (doi 10.1007/s11255-020-02466-2; slechts 30,47% kreeg na nefrostomie nog oncologische behandeling, ongunstig) en Song et al., '
            'Int J Gynecol Cancer 2012 (retrograde stent tegen nefrostomie, kosten en ingreepduur).')

if __name__ == '__main__':
    main()
