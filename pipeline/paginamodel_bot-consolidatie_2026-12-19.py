#!/usr/bin/env python3
"""Inhaalslag paginamodel 19-12-2026, werker 1: bot-consolidatie (alle stappen en stap 5).
Herdraaibaar: zet de velden van deze pagina op een vaste inhoud. Getallen alleen uit
data/bronnen/abstracts.json, data/archief/screening/2020.json (Kitridis) en de nagelezen richtlijnpagina's."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda p: os.path.join(ROOT, p)
ID = 'bot-consolidatie'
DATUM = '2026-12-19'


def schrijf_zoals(p, d, origineel):
    eind = '\n' if origineel.endswith('\n') else ''
    ea = '\\u00' in origineel and 'é' not in origineel
    with open(P(p), 'w', encoding='utf-8') as f:
        f.write(json.dumps(d, ensure_ascii=ea, indent=1) + eind)


GL_DF = 'https://richtlijnendatabase.nl/richtlijn/botmetastasen/chirurgie_bij_dreigende_fracturen_bij_rl_botmetstasen.html'
GL_TC = 'https://richtlijnendatabase.nl/richtlijn/botmetastasen/type_chirurgie_bij_rl_botmetastasen.html'
GL_CI = 'https://link.springer.com/article/10.1007/s00270-022-03126-x'

U_JIANG = 'doi.org/10.1007/s00270-023-03425-x'
U_COLMAN = 'doi.org/10.1016/j.arth.2015.02.022'
U_DOWD = 'doi.org/10.5435/jaaos-d-25-00569'

T = {
 'nl': {
  'grade': 'Bewijs: retrospectieve series (de grootste multicentrisch, 143 procedures), twee systematische reviews van niet-vergelijkende series en drie kleine, niet-gerandomiseerde vergelijkingen met orthopedische chirurgie; geen gerandomiseerde studies.',
  'bl': 'Percutane consolidatie met cement, schroeven of beide kan een pijnlijke of instabiele botmetastase in bekken of heup weer belastbaar maken, vaak al binnen 24 uur en met een korte opname.\n\nIn een multicentrische serie van 143 bekkenprocedures liep 99% na de ingreep belast en bleef de consolidatie bij 96,5% duurzaam (Dien et al., Eur Radiol 2024). Bij uitgebreide destructie rond het acetabulum gaf open reconstructie meer pijnverlichting dan cement alleen (Colman et al., J Arthroplasty 2015). Gerandomiseerde studies tegenover orthopedische chirurgie ontbreken.',
  'crit': [
   'Lytische metastase in bekken, sacrum, acetabulum of proximaal femur met mechanische pijn of een dreigende of bestaande pathologische fractuur (Dien et al., Eur Radiol 2024; Dassa et al., Radiology 2020).',
   'Open chirurgie is te belastend, of de systemische behandeling mag niet lang worden onderbroken (Dowd et al., J Am Acad Orthop Surg 2026).',
   'Cement alleen bij drukbelasting (acetabulumdak, sacrum); bij buig- en torsiekrachten, zoals in de femurhals, schroeven erbij, omdat cement daar onvoldoende weerstand biedt (Cazzato et al., Cardiovasc Intervent Radiol 2015; Tian et al., Cardiovasc Intervent Radiol 2015).'
  ],
  'lim': [
   'Uitgebreide destructie rond het acetabulum: open reconstructie gaf meer pijnverlichting en betere loopfunctie (Colman et al., J Arthroplasty 2015).',
   'Langdurige belastbaarheid nodig: na percutane fixatie van de femurhals vaker een revisie dan na een intramedullaire pen (16% tegen 5%; Jiang et al., Cardiovasc Intervent Radiol 2023).',
   'Pijn zonder mechanische component of fractuurdreiging: dan komen radiotherapie of ablatie eerst in beeld; de richtlijn Botmetastasen noemt radiotherapie als alternatief voor stabilisatie.'
  ],
  'alts_rt': 'Gangbare eerste behandeling bij pijnlijke botmetastasen zonder fractuurdreiging; herstelt geen mechanische stabiliteit.',
  'results': [
   '<b>Bekken: belastbaarheid en consolidatie</b>: belast lopen na de ingreep bij 99% (82% binnen 24 uur) en consolidatie op lange termijn bij 96,5% (143 procedures, multicentrisch; Dien et al., Eur Radiol 2024); bij een pathologische fractuur radiografische consolidatie bij 85,1% (57 van 67; Goker et al., J Bone Joint Surg Am 2025).',
   '<b>Bekken: pijn en mobiliteit</b>: na gecementeerde schroeven pijnscore van 6,1 naar 2,1 op 6 weken, technisch succes 97,2% (107 procedures; Roux et al., Radiology 2018); na cement alleen van 6,1 naar 2,4 op 1 maand (178 patiënten; Park et al., Ann Surg Oncol 2021). Na AORIF rond het acetabulum liepen 19 van 22 niet-mobiele patiënten weer (Dussik et al., Radiology 2023).',
   '<b>Dreigende femurhalsfractuur</b>: na gecementeerde schroeven VAS van 4,2 naar 1,8 op 1 maand, latere fractuur bij 5% (3 van 59), conversie naar een totale heupprothese bij 3% en consolidatie op lange termijn bij 92% (61 patiënten; Dassa et al., Radiology 2020).',
   '<b>Cement alleen of met fixatie</b>: in het proximale femur goede tot uitstekende pijnverlichting bij 89% met fixatie tegen 57% zonder (40 patiënten, niet gerandomiseerd; Tian et al., Cardiovasc Intervent Radiol 2015); een systematische review (343 patiënten) vond geen verschil in pijn (p=0,41) of latere fracturen (7% tegen 5%), wel majeure systemische complicaties bij 4% na augmentatie (Kitridis et al., Injury 2020). In het sacrum gaf schroeffixatie vooral bij een bestaande fractuur een betere functie (Cox et al., Front Oncol 2025).',
   '<b>Lange pijpbeenderen</b>: na cementoplastiek sterke pijnvermindering bij 68,2% en secundaire fracturen bij 8% (systematische review, 196 patiënten; Cazzato et al., Cardiovasc Intervent Radiol 2015).',
   '<b>Veiligheid</b>: complicaties bij 2,8% na schroeffixatie van het bekken (Goker et al., J Bone Joint Surg Am 2025); na cement in het bekken longcementembolie bij 11% en botcementimplantatiesyndroom bij 10%, allen zonder klachten (Park et al., Ann Surg Oncol 2021); cementlekkage buiten het bot bij 27,78%, zonder klinische gevolgen (Liu et al., Cardiovasc Intervent Radiol 2019).'
  ],
  'sterk_punten': [
   '<b>Minder belastend dan open reconstructie</b>: bij periacetabulaire metastasen gaf schroeffixatie met cement minder bloedverlies, minder transfusies, een kortere ingreep en opname en een snellere terugkeer naar aanvullende behandeling (p&lt;0,05; 65 patiënten, niet gerandomiseerd; Dowd et al., J Am Acad Orthop Surg 2026).',
   '<b>Snel belastbaar, kort opgenomen</b>: na consolidatie van het bekken liep 82% binnen 24 uur belast en ging 57% binnen 24 uur naar huis (Dien et al., Eur Radiol 2024); na fixatie van een bekkenfractuur gemiddeld 2 dagen opname (Roux et al., Radiology 2018).',
   '<b class="kant">Kanttekening</b>: open reconstructie gaf bij uitgebreide acetabulumdestructie meer pijnvermindering (3,6 tegen 1,5 punten; Colman et al., J Arthroplasty 2015); na percutane fixatie van de femurhals vaker een revisie dan na een pen (16% tegen 5%; Jiang et al., Cardiovasc Intervent Radiol 2023).'
  ],
  'sterk_kort': [
   ['Snel belastbaar', '82% loopt binnen 24 uur belast'],
   ['Korte opname', '57% binnen 24 uur naar huis; gemiddeld 2 dagen na een fractuur'],
   ['Minder belastend dan open reconstructie', 'minder bloedverlies en transfusies, kortere opname, sneller verder met aanvullende behandeling']
  ],
  'vgl_bekken': {
   'k': 'Op korte termijn <span class="irplus">minder belastend dan open reconstructie</span>, met na 3 maanden vergelijkbare pijn en functie; bij uitgebreide destructie gaf cement alleen minder pijnverlichting. Twee kleine, niet-gerandomiseerde vergelijkingen.',
   'f': 'Na schroeffixatie met cement na 3 maanden geen verschil in pijn- en loopscore met open reconstructie; een klinisch relevante verbetering bij 43,8% tegen 57,1% (Dowd et al., J Am Acad Orthop Surg 2026). Bij uitgebreide destructie rond het acetabulum meer pijnvermindering na open reconstructie dan na cement alleen: 3,6 tegen 1,5 punten op 3 maanden, met betere loopfunctie (28 patiënten; Colman et al., J Arthroplasty 2015).',
   'h': 'Geen verschil in heringrepen, complicaties of overlijden binnen 90 dagen (Dowd et al., J Am Acad Orthop Surg 2026).',
   'b': '<span class="irplus">Minder bloedverlies, minder transfusies, een kortere ingreep en opname</span> en een snellere terugkeer naar aanvullende behandeling na schroeffixatie met cement (p&lt;0,05; 65 patiënten; Dowd et al., J Am Acad Orthop Surg 2026).',
   'n': 'De behandelkeuze hing af van patiënt en laesie, dus de groepen zijn niet gelijk. Colman vergeleek cement zonder schroeven; Dowd volgde 14 van 17 open en 32 van 48 percutaan behandelde patiënten minstens 3 maanden.'
  },
  'vgl_res': {
   U_JIANG: '<span class="irplus">Grootste vroege verbetering van pijn en lopen</span> na AORIF (3,0 punten; tegen pen p=0,0008); revisie bij 16% na AORIF, 5% na pen en 0% na hemiartroplastiek.',
   U_COLMAN: 'Meer pijnvermindering na open reconstructie dan na cement-acetabuloplastiek op 3 maanden (3,6 tegen 1,5 punten, p=0,04) en betere loopfunctie (p=0,03).',
   U_DOWD: '<span class="irplus">Minder bloedverlies en transfusies, kortere ingreep en opname</span> (p&lt;0,05); na 3 maanden geen verschil in pijn- en loopscore, heringrepen of complicaties.'
  },
  'regel_infectie': {'m': 'Late infectie', 'g': '3 van 138 patiënten', 'b': 'Eenmaal schroefverwijdering (Dien et al., Eur Radiol 2024)'},
  'nl_regel': '<b>In Nederland</b> noemt de <a href="' + GL_DF + '" target="_blank" rel="noopener">richtlijn Botmetastasen (2024)</a> percutane consolidatie niet apart; bij een dreigende fractuur van de extremiteiten adviseert zij laagdrempelig chirurgische stabilisatie te overwegen, met radiotherapie als alternatief.',
  'gl_kort': {
   GL_DF: 'Overweeg bij een dreigende pathologische fractuur van de extremiteiten laagdrempelig chirurgische stabilisatie, ondersteund door predictiemodellen, en bespreek voor- en nadelen (implantaatfalen, overbehandeling) en alternatieven zoals radiotherapie. Cementoplastiek komt alleen voor als vergelijkingsarm; percutane schroeffixatie wordt niet genoemd.',
   GL_TC: 'Overweeg een oncologische resectie als curatie of langdurige ziektevrije overleving haalbaar lijkt; bij diafysaire metastasen in palliatieve setting een intramedullaire pen, eventueel met curettage en cementaugmentatie. Geen aparte aanbeveling voor het bekken; percutane consolidatie en interventieradiologie worden niet besproken.',
   GL_CI: 'In dragend bot hoort consolidatie bij ablatie: zonder cement of fixatie stijgt daar het fractuurrisico en mag ablatie alleen met terughoudendheid en toestemming. Ablatie en consolidatie kunnen in één sessie worden gecombineerd in wervels, femurkop en -hals en acetabulum.'
  },
  'guide_sam': {
   GL_DF: '<b>Bron:</b> de Nederlandse richtlijn Botmetastasen (initiatief NOV), module chirurgie bij dreigende fracturen, gepubliceerd 6 november 2024. <b>Standpunt:</b> overweeg bij een dreigende pathologische fractuur van de extremiteiten laagdrempelig chirurgische stabilisatie, ondersteund door predictiemodellen voor levensverwachting en fractuurkans; bespreek voordelen (minder pijn, behoud van mobiliteit), nadelen (overbehandeling, implantaatfalen, operatierisico) en alternatieven zoals radiotherapie. <b>Betekenis:</b> de nationale referentie voor stabilisatie; cementoplastiek staat alleen als vergelijkingsarm in de zoekvraag en percutane schroeffixatie wordt niet genoemd.',
   GL_TC: '<b>Bron:</b> de Nederlandse richtlijn Botmetastasen, module type chirurgie, gepubliceerd 6 november 2024. <b>Standpunt:</b> overweeg een oncologische resectie als curatie of langdurige ziektevrije overleving haalbaar lijkt, via een orthopedisch oncologisch centrum; bij diafysaire metastasen van femur of humerus in palliatieve setting een intramedullaire pen, eventueel met curettage en cementaugmentatie. Geen aparte aanbeveling voor bekken of acetabulum; interventieradiologische technieken worden niet besproken. <b>Betekenis:</b> beschrijft het orthopedische alternatief waartegen percutane consolidatie wordt afgewogen.'
  },
  'dassa': '<b>Opzet:</b> retrospectieve studie in één centrum, 61 opeenvolgende patiënten met een dreigende pathologische femurhalsfractuur behandeld met CT-geleide percutane fixatie met gecementeerde schroeven, gemiddelde follow-up 533 dagen. <b>Resultaten:</b> complicaties beperkt tot 3 vanzelf verdwenen hematomen; VAS van 4,2 naar 1,8 op 1 maand (p&lt;0,001); consolidatie op lange termijn bij 92% (54 van 59); latere fractuur ondanks fixatie bij 5% (3 van 59) en een totale heupprothese wegens lokale progressie bij 3% (2 van 59). <b>Conclusie:</b> een veilige niet-chirurgische behandeling met blijvende preventie van een femurhalsfractuur; geen vergelijkingsgroep.',
  'goker_concl': '<b>Conclusie:</b> de auteurs concluderen dat percutane schroeffixatie blijvend pijn en functie verbetert met weinig complicaties; geen vergelijkingsgroep.',
  'letty_res': '<b>Resultaten:</b> pijnscore van 8,4 naar 2,2 op 1 maand; geen late complicaties gerapporteerd. <b>Betekenis:</b> een kleine serie die aangeeft dat de winst van percutane fixatie op langere termijn standhoudt.',
  'dowd_res': '<b>Resultaten:</b> na de minimaal invasieve behandeling significant minder bloedverlies, minder transfusies, een kortere ingreep, een kortere opname en een snellere terugkeer naar aanvullende behandeling (p&lt;0,05). Bij de 14 en 32 patiënten met minstens 3 maanden follow-up geen verschil in heringrepen, complicaties, overlijden binnen 90 dagen of pijn- en loopscore; een klinisch relevante verbetering bij 57,1% na open en 43,8% na minimaal invasieve behandeling.',
 },
 'en': {
  'grade': 'Evidence: retrospective series (the largest multicentre, 143 procedures), two systematic reviews of non-comparative series and three small non-randomised comparisons with orthopaedic surgery; no randomised trials.',
  'bl': 'Percutaneous consolidation with cement, screws or both can restore weight-bearing in a painful or unstable bone metastasis of the pelvis or hip, often within 24 hours and with a short admission.\n\nIn a multicentre series of 143 pelvic procedures, 99% walked with weight-bearing after the procedure and consolidation was durable in 96.5% (Dien et al., Eur Radiol 2024). With extensive destruction around the acetabulum, open reconstruction gave more pain relief than cement alone (Colman et al., J Arthroplasty 2015). Randomised trials against orthopaedic surgery are lacking.',
  'crit': [
   'Lytic metastasis in the pelvis, sacrum, acetabulum or proximal femur with mechanical pain or an impending or existing pathological fracture (Dien et al., Eur Radiol 2024; Dassa et al., Radiology 2020).',
   'Open surgery is too burdensome, or systemic treatment must not be interrupted for long (Dowd et al., J Am Acad Orthop Surg 2026).',
   'Cement alone under compressive load (acetabular roof, sacrum); under bending and torsional forces, such as in the femoral neck, add screws, because cement offers insufficient resistance there (Cazzato et al., Cardiovasc Intervent Radiol 2015; Tian et al., Cardiovasc Intervent Radiol 2015).'
  ],
  'lim': [
   'Extensive destruction around the acetabulum: open reconstruction gave more pain relief and better walking function (Colman et al., J Arthroplasty 2015).',
   'Long-term weight-bearing needed: revision more often after percutaneous fixation of the femoral neck than after an intramedullary nail (16% versus 5%; Jiang et al., Cardiovasc Intervent Radiol 2023).',
   'Pain without a mechanical component or fracture risk: radiotherapy or ablation come first; the Dutch guideline on bone metastases names radiotherapy as an alternative to stabilisation.'
  ],
  'alts_rt': 'Usual first treatment for painful bone metastases without fracture risk; does not restore mechanical stability.',
  'results': [
   '<b>Pelvis: weight-bearing and consolidation</b>: weight-bearing ambulation after the procedure in 99% (82% within 24 hours) and long-term consolidation in 96.5% (143 procedures, multicentre; Dien et al., Eur Radiol 2024); with a pathological fracture, radiographic healing in 85.1% (57 of 67; Goker et al., J Bone Joint Surg Am 2025).',
   '<b>Pelvis: pain and mobility</b>: after cemented screws, pain score from 6.1 to 2.1 at 6 weeks, technical success 97.2% (107 procedures; Roux et al., Radiology 2018); after cement alone from 6.1 to 2.4 at 1 month (178 patients; Park et al., Ann Surg Oncol 2021). After periacetabular AORIF, 19 of 22 non-ambulatory patients walked again (Dussik et al., Radiology 2023).',
   '<b>Impending femoral neck fracture</b>: after cemented screws, VAS from 4.2 to 1.8 at 1 month, subsequent fracture in 5% (3 of 59), conversion to total hip arthroplasty in 3% and long-term consolidation in 92% (61 patients; Dassa et al., Radiology 2020).',
   '<b>Cement alone or with fixation</b>: in the proximal femur, good to excellent pain relief in 89% with fixation versus 57% without (40 patients, not randomised; Tian et al., Cardiovasc Intervent Radiol 2015); a systematic review (343 patients) found no difference in pain (p=0.41) or subsequent fractures (7% versus 5%), but major systemic complications in 4% after augmentation (Kitridis et al., Injury 2020). In the sacrum, screw fixation gave better function mainly in an established fracture (Cox et al., Front Oncol 2025).',
   '<b>Long bones</b>: after cementoplasty, high pain improvement in 68.2% and secondary fractures in 8% (systematic review, 196 patients; Cazzato et al., Cardiovasc Intervent Radiol 2015).',
   '<b>Safety</b>: complications in 2.8% after pelvic screw fixation (Goker et al., J Bone Joint Surg Am 2025); after pelvic cement, pulmonary cement embolism in 11% and bone cement implantation syndrome in 10%, all asymptomatic (Park et al., Ann Surg Oncol 2021); extraosseous cement leakage in 27.78%, without clinical consequences (Liu et al., Cardiovasc Intervent Radiol 2019).'
  ],
  'sterk_punten': [
   '<b>Less burdensome than open reconstruction</b>: for periacetabular metastases, screw fixation with cement gave less blood loss, fewer transfusions, a shorter procedure and stay and faster return to adjuvant treatment (p&lt;0.05; 65 patients, non-randomised; Dowd et al., J Am Acad Orthop Surg 2026).',
   '<b>Rapid weight-bearing, short stay</b>: after pelvic consolidation, 82% walked with weight-bearing within 24 hours and 57% went home within 24 hours (Dien et al., Eur Radiol 2024); after fixation of a pelvic fracture, mean stay 2 days (Roux et al., Radiology 2018).',
   '<b class="kant">Caveat</b>: open reconstruction gave more pain reduction with extensive acetabular destruction (3.6 versus 1.5 points; Colman et al., J Arthroplasty 2015); percutaneous femoral neck fixation needed revision more often than a nail (16% versus 5%; Jiang et al., Cardiovasc Intervent Radiol 2023).'
  ],
  'sterk_kort': [
   ['Rapid weight-bearing', '82% walk with weight-bearing within 24 hours'],
   ['Short admission', '57% home within 24 hours; mean 2 days after a fracture'],
   ['Less burdensome than open reconstruction', 'less blood loss and transfusion, shorter stay, faster return to adjuvant treatment']
  ],
  'vgl_bekken': {
   'k': 'In the short term <span class="irplus">less burdensome than open reconstruction</span>, with similar pain and function at 3 months; with extensive destruction, cement alone gave less pain relief. Two small non-randomised comparisons.',
   'f': 'After screw fixation with cement, no difference in pain and ambulation score versus open reconstruction at 3 months; a clinically relevant improvement in 43.8% versus 57.1% (Dowd et al., J Am Acad Orthop Surg 2026). With extensive destruction around the acetabulum, more pain reduction after open reconstruction than after cement alone: 3.6 versus 1.5 points at 3 months, with better walking function (28 patients; Colman et al., J Arthroplasty 2015).',
   'h': 'No difference in reinterventions, complications or death within 90 days (Dowd et al., J Am Acad Orthop Surg 2026).',
   'b': '<span class="irplus">Less blood loss, fewer transfusions, a shorter procedure and stay</span> and a faster return to adjuvant treatment after screw fixation with cement (p&lt;0.05; 65 patients; Dowd et al., J Am Acad Orthop Surg 2026).',
   'n': 'Treatment choice depended on patient and lesion, so the groups differ. Colman compared cement without screws; Dowd followed 14 of 17 open and 32 of 48 percutaneously treated patients for at least 3 months.'
  },
  'vgl_res': {
   U_JIANG: '<span class="irplus">Largest early improvement in pain and walking</span> after AORIF (3.0 points; versus nail p=0.0008); revision in 16% after AORIF, 5% after nailing and 0% after hemiarthroplasty.',
   U_COLMAN: 'More pain reduction after open reconstruction than after cement acetabuloplasty at 3 months (3.6 versus 1.5 points, p=0.04) and better ambulation (p=0.03).',
   U_DOWD: '<span class="irplus">Less blood loss and transfusion, shorter procedure and stay</span> (p&lt;0.05); at 3 months no difference in pain and ambulation score, reinterventions or complications.'
  },
  'regel_infectie': {'m': 'Late infection', 'g': '3 of 138 patients', 'b': 'One screw removal (Dien et al., Eur Radiol 2024)'},
  'nl_regel': '<b>In the Netherlands</b> the <a href="' + GL_DF + '" target="_blank" rel="noopener">Bone Metastases guideline (2024)</a> does not mention percutaneous consolidation separately; for an impending fracture of the extremities it advises considering surgical stabilisation readily, with radiotherapy as an alternative.',
  'gl_kort': {
   GL_DF: 'Consider surgical stabilisation readily in an impending pathological fracture of the extremities, supported by prediction models, and discuss benefits, drawbacks (implant failure, overtreatment) and alternatives such as radiotherapy. Cementoplasty appears only as a comparator; percutaneous screw fixation is not mentioned.',
   GL_TC: 'Consider oncological resection if cure or long disease-free survival seems achievable; for diaphyseal metastases in a palliative setting an intramedullary nail, possibly with curettage and cement augmentation. No separate recommendation for the pelvis; percutaneous consolidation and interventional radiology are not discussed.',
   GL_CI: 'In weight-bearing bone, consolidation belongs with ablation: without cement or fixation the fracture risk rises and ablation should proceed only with caution and consent. Ablation and consolidation can be combined in one session in vertebrae, femoral head and neck and acetabulum.'
  },
  'guide_sam': {
   GL_DF: '<b>Source:</b> the Dutch guideline on bone metastases (initiated by the Netherlands Orthopaedic Association), module on surgery for impending fractures, published 6 November 2024. <b>Position:</b> consider surgical stabilisation readily in an impending pathological fracture of the extremities, supported by prediction models for life expectancy and fracture risk; discuss benefits (less pain, preserved mobility), drawbacks (overtreatment, implant failure, surgical risk) and alternatives such as radiotherapy. <b>Meaning:</b> the national reference for stabilisation; cementoplasty appears only as a comparator in the search question and percutaneous screw fixation is not mentioned.',
   GL_TC: '<b>Source:</b> the Dutch guideline on bone metastases, module on type of surgery, published 6 November 2024. <b>Position:</b> consider oncological resection if cure or long disease-free survival seems achievable, via an orthopaedic oncology centre; for diaphyseal metastases of the femur or humerus in a palliative setting an intramedullary nail, possibly with curettage and cement augmentation. No separate recommendation for the pelvis or acetabulum; interventional radiology techniques are not discussed. <b>Meaning:</b> describes the orthopaedic alternative against which percutaneous consolidation is weighed.'
  },
  'dassa': '<b>Design:</b> single-centre retrospective study, 61 consecutive patients with an impending pathological femoral neck fracture treated with CT-guided percutaneous fixation with internal cemented screws, mean follow-up 533 days. <b>Results:</b> complications limited to 3 self-resolving haematomas; VAS from 4.2 to 1.8 at 1 month (p&lt;0.001); long-term consolidation in 92% (54 of 59); subsequent fracture despite fixation in 5% (3 of 59) and total hip arthroplasty for local progression in 3% (2 of 59). <b>Conclusion:</b> a safe non-surgical treatment with durable prevention of femoral neck fracture; no comparison group.',
  'goker_concl': '<b>Conclusion:</b> the authors conclude that percutaneous screw fixation gives sustained pain relief and functional improvement with few complications; no comparison group.',
  'letty_res': '<b>Results:</b> pain score from 8.4 to 2.2 at 1 month; no late adverse events reported. <b>Significance:</b> a small series suggesting that the benefit of percutaneous fixation holds up over the longer term.',
  'dowd_res': '<b>Results:</b> after minimally invasive treatment significantly less blood loss, fewer transfusions, a shorter procedure, a shorter stay and a faster return to adjuvant treatment (p&lt;0.05). In the 14 and 32 patients with at least 3 months of follow-up, no difference in secondary procedures, complications, death within 90 days or pain and ambulation score; a clinically relevant improvement in 57.1% after open and 43.8% after minimally invasive treatment.',
 }
}


def vervang_deel(sam, kop_begin, nieuw, kop_eind=None):
    """Vervang het deel vanaf <b>Kop</b> tot de volgende <b> (of het eind) door nieuw."""
    i = sam.find(kop_begin)
    if i < 0:
        return sam
    j = sam.find('<b>', i + len(kop_begin))
    if kop_eind:
        j = sam.find(kop_eind, i + len(kop_begin))
    return sam[:i] + nieuw + ((' ' + sam[j:]) if j > 0 else '')


def main():
    craw = open(P('content.json'), encoding='utf-8').read()
    c = json.loads(craw)
    kaart = c['cards'][ID]
    for t in ('nl', 'en'):
        d, x = kaart[t], T[t]
        d['grade'] = x['grade']
        d['bl'] = x['bl']
        d['crit'] = x['crit']
        d['lim'] = x['lim']
        d['results'] = x['results']
        for a in d['alts']:
            if a[0] in ('Palliatieve radiotherapie', 'Palliative radiotherapy'):
                a[1] = x['alts_rt']
        d['sterk']['punten'] = x['sterk_punten']
        d['sterk']['kort'] = x['sterk_kort']
        d['sterk']['bronnen'] = [
            {'t': 'Dowd et al., J Am Acad Orthop Surg 2026', 'u': 'https://doi.org/10.5435/JAAOS-D-25-00569'},
            {'t': 'Dien et al., Eur Radiol 2024', 'u': 'https://doi.org/10.1007/s00330-024-11193-6'},
            {'t': 'Roux et al., Radiology 2018', 'u': 'https://doi.org/10.1148/radiol.2018181105'},
            {'t': 'Colman et al., J Arthroplasty 2015', 'u': 'https://doi.org/10.1016/j.arth.2015.02.022'},
            {'t': 'Jiang et al., Cardiovasc Intervent Radiol 2023', 'u': 'https://doi.org/10.1007/s00270-023-03425-x'},
        ]
        d['vgl_res'] = x['vgl_res']
        d['nl_regel'] = x['nl_regel']
        d['gl_kort'] = x['gl_kort']
        for g in d['guides']:
            if g[2] in x['guide_sam']:
                g[3] = x['guide_sam'][g[2]]
        for grp in d['res_groepen']:
            if grp['id'] == 'bekken':
                grp['vgl_sam']['cement|chirurgie'] = x['vgl_bekken']
            if grp['id'] == 'alg':
                grp['regels'] = [r if r['m'] not in ('Late infectie', 'Late infection') else x['regel_infectie'] for r in grp['regels']]
        res_kop = '<b>Resultaten:</b>' if t == 'nl' else '<b>Results:</b>'
        concl_kop = '<b>Conclusie:</b>' if t == 'nl' else '<b>Conclusion:</b>'
        for lijst in ('core', 'latest'):
            for r in d[lijst]:
                if r[2] == 'https://doi.org/10.1148/radiol.2020201341':
                    r[3] = x['dassa']
                elif r[2] == 'https://pubmed.ncbi.nlm.nih.gov/39977531/':
                    i = r[3].find(concl_kop)
                    r[3] = r[3][:i] + x['goker_concl']
                elif r[2] == 'https://link.springer.com/article/10.1007/s00270-024-03746-5':
                    i = r[3].find(res_kop)
                    r[3] = r[3][:i] + x['letty_res']
                elif r[2] == 'https://doi.org/10.5435/JAAOS-D-25-00569':
                    i, j = r[3].find(res_kop), r[3].find(concl_kop)
                    r[3] = r[3][:i] + x['dowd_res'] + ' ' + r[3][j:]
        d['date'] = 'Herzien: 19 dec 2026 · v2.1' if t == 'nl' else 'Reviewed: 19 Dec 2026 · v2.1'
    c['pos'][ID]['nl']['l'] = ''
    c['pos'][ID]['en']['l'] = ''
    schrijf_zoals('content.json', c, craw)

    # paginamodel.json: alleen de eigen regel
    praw = open(P('pipeline/paginamodel.json'), encoding='utf-8').read()
    pm = json.loads(praw)
    for r in pm['paginas']:
        if r['id'] == ID:
            r.update({'status': 'af', 'datum': DATUM, 'opzet2': True, 'voordelen': True, 'notities': NOTITIES})
    schrijf_zoals('pipeline/paginamodel.json', pm, praw)

    nraw = open(P('pipeline/nagelopen.json'), encoding='utf-8').read()
    na = json.loads(nraw)
    na[ID] = DATUM
    schrijf_zoals('pipeline/nagelopen.json', na, nraw)

    # belastingprofiel
    braw = open(P('pipeline/belasting.json'), encoding='utf-8').read()
    be = json.loads(braw)
    be['kaarten'][ID] = {
        'opname': {'waarde': '1 nacht', 'toelichting': '57% binnen 24 uur naar huis, mediaan één dag (Dien et al., Eur Radiol 2024)', 'bron': 'https://doi.org/10.1007/s00330-024-11193-6'},
        'verdoving': {'waarde': 'wisselend', 'toelichting': 'cement in het bekken onder regionale anesthesie (Park et al., Ann Surg Oncol 2021); schroeffixatie in een andere serie onder narcose (Letty et al., Cardiovasc Intervent Radiol 2024)', 'bron': 'https://doi.org/10.1245/s10434-021-10640-8'},
        'herstel': {'waarde': 'binnen enkele dagen', 'toelichting': '82% loopt binnen 24 uur belast (Dien et al., Eur Radiol 2024)', 'bron': 'https://doi.org/10.1007/s00330-024-11193-6'},
        'herhaalbaar': {'waarde': None, 'toelichting': '', 'bron': None},
    }
    schrijf_zoals('pipeline/belasting.json', be, braw)

    # onderzochte populatie: geen groottecriterium in deze publicaties
    qraw = open(P('pipeline/populatie-correcties.json'), encoding='utf-8').read()
    q = json.loads(qraw)
    bewijs = {
        'pubmed.ncbi.nlm.nih.gov/39977531/': 'Sixty-nine had periacetabular lesions, whereas 38 had non-periacetabular lesions.',
        'doi.org/10.1007/s00330-024-11193-6': 'Inclusion criteria were patients treated for prophylactic consolidation or pathological fractures.',
        'doi.org/10.1148/radiol.2018181105': '100 consecutive patients with cancer with pathologic pelvic fractures managed with percutaneous FICS.',
        'doi.org/10.1148/radiol.2020201341': 'all patients with metastatic cancer treated between February 2010 and October 2019 with collimated-beam CT-guided percutaneous FICS procedures',
        U_JIANG: 'A retrospective study of 67 patients who underwent IM, AORIF, or HA for osteolytic femoral head and neck lesions was performed.',
        U_COLMAN: 'We reviewed 28 consecutive patients with Harrington grade II or III lesions',
        'doi.org/10.1007/s00270-015-1133-0': 'A total of 40 patients with malignant impending pathological fracture of proximal femur were selected',
        'doi.org/10.1245/s10434-021-10640-8': 'We retrospectively collected data from 178 patients who underwent percutaneous cementoplasty for pelvic metastatic lesions, 201 in total.',
        'doi.org/10.1007/s00270-019-02320-8': '126 patients (mean age 57.45 ± 11.46 years old) with 178 lesions were treated using POP.',
        U_DOWD: 'Seventeen open and 48 minimally invasive patients were identified.',
    }
    for k, b in bewijs.items():
        if k not in q['pubs']:
            q['pubs'][k] = {'geen': True, 'bewijs': [b], 'door': 'ronde ' + DATUM}
    schrijf_zoals('pipeline/populatie-correcties.json', q, qraw)


NOTITIES = ('19-12-2026 werker 1: alle stappen en stap 5 (lay 2) nagelopen en aangevuld. Richtlijnen: beide modules van de '
            'richtlijn Botmetastasen (richtlijnendatabase, gepubliceerd 6-11-2024) en de CIRSE-standaard (Springer) geopend en '
            'nagelezen; gl_kort en standpunt aangescherpt (richtlijn noemt percutane schroeffixatie niet, cementoplastiek alleen als '
            'vergelijkingsarm). Vergelijkingen: cement|chirurgie (Dowd, Colman, Jiang; alle ongecorrigeerd) met vgl_sam per groep en '
            'vgl_res per studie; Dowd aangevuld met geen verschil op 3 maanden en snellere terugkeer naar aanvullende behandeling. '
            'Kitridis (Injury 2020, systematische review cement met tegen zonder fixatie) en Tian en Cox staan als resultaatregel, niet '
            'als vergelijkingsblok: "fixatie" is geen modaliteit in vergelijkingen.py, dus geen eigen paar mogelijk zonder sitecode. '
            'Results van 9 naar 6 themaregels, vergelijkende studies naar vgl_res. Weggehaald: ongebronde getallen bij radiotherapie '
            '(8 Gy 60%, 41% op dag 10, herbehandeling 21%) en niet in de repo-abstract terug te vinden getallen van Letty (EQ VAS, '
            'opiaatgebruik, pijn tot 24 maanden; PubMed niet te openen). Goker-conclusie zonder vergelijking afgezwakt. Voordelencheck: '
            'onderbouwd zijn opname, bloedverlies, transfusies, ingreepduur en terugkeer naar aanvullende behandeling (Dowd, alleen '
            'p-waarden, geen armgetallen in het abstract) en snelle belastbaarheid (Dien, Roux). Niet te onderbouwen: kosten (geen '
            'kostenstudie gevonden in archief of WebSearch), verdoving tegenover chirurgie (Park regionale anesthesie, Letty narcose; '
            'geen vergelijking), herhaalbaarheid, dagbehandeling als vast gegeven, behoud van gewrichtsfunctie. Ontbrekende sleutelstudies '
            'om te beoordelen: NICE HTG117 (percutane cementoplastiek bij botmaligniteiten), Diagn Interv Imaging 2019 '
            '(systematische review extraspinale cementoplastiek, doi 10.1016/j.diii.2019.07.005), Radiology Imaging Cancer 2021 '
            '(profylactische FICS bekkenring, doi 10.1148/rycan.2021200137), JVIR 2020 AORIF bekken en periarticulair (doi 10.1016/j.jvir.2019.11.029).')

if __name__ == '__main__':
    main()
