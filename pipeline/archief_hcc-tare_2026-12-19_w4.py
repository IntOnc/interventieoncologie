#!/usr/bin/env python3
# Archiefronde 2026-12-19, werker 4: kaart hcc-tare (open niveau-A-items 2025, 2024 en 2023).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json
# (geen volledige teksten beschikbaar voor deze items in data/archief/volledig).
import json, re, sys

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM
KAART = 'hcc-tare'


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- publicaties
PUBS = [
    dict(titel='Histopathologic Response and Oncologic Outcomes after Segmental and Subsegmental Transarterial Chemoembolization and Radioembolization for Hepatocellular Carcinoma',
         tijdschrift='Journal of Vascular and Interventional Radiology', jaar=2025, doi='10.1016/j.jvir.2025.05.009', sk=202505,
         auteur='Sher et al.', score={'d': 'retro', 'n': 148, 'mc': 0, 'cmp': 1, 't': 'B'},
         vs=['tace', 'tare'], vsreden='segmentale TACE tegenover segmentale TARE voor transplantatie, pathologische necrose',
         nl='<b>Opzet:</b> retrospectieve studie in één centrum (januari 2014 tot maart 2022) bij 148 patiënten met 208 HCC-tumoren die segmentaal (hooguit 2 segmenten) of subsegmentaal werden behandeld met TACE (76 tumoren) of TARE (132 tumoren) en daarna een levertransplantatie kregen; multivariabele analyse en propensity score matching. <b>Resultaten:</b> complete pathologische necrose in het explantaat per tumor 83,3% na TARE tegen 29,0% na TACE (p<0,0001); over alle tumoren 63,5% complete necrose en 75,0% meer dan 90% necrose. Een complete radiologische respons (mRECIST) voorspelde complete necrose beter na TARE dan na TACE (positief voorspellende waarde 89,0% tegen 42,9%). TARE, subsegmentale injectie en de tijd tot transplantatie waren onafhankelijke voorspellers; complete necrose ging samen met een langere recidiefvrije overleving na 2 jaar (p=0,02). <b>Kanttekening:</b> niet gerandomiseerd, één centrum, analyse per tumor en alleen getransplanteerde patiënten; de keuze tussen TACE en TARE kan selectie weerspiegelen.',
         en='<b>Design:</b> single-centre retrospective study (January 2014 to March 2022) of 148 patients with 208 HCC tumours treated segmentally (at most 2 segments) or subsegmentally with TACE (76 tumours) or TARE (132 tumours) and then transplanted; multivariable analysis and propensity score matching. <b>Results:</b> complete pathological necrosis on explant per tumour 83.3% after TARE versus 29.0% after TACE (p<0.0001); across all tumours 63.5% complete necrosis and 75.0% more than 90% necrosis. Complete radiological response (mRECIST) predicted complete necrosis better after TARE than after TACE (positive predictive value 89.0% versus 42.9%). TARE, subsegmental injection and time to transplantation were independent predictors; complete necrosis was associated with longer recurrence-free survival at 2 years (p=0.02). <b>Caveat:</b> not randomised, single centre, per-tumour analysis and transplanted patients only; the choice between TACE and TARE may reflect selection.',
         vgl_nl='<span class="irplus">Complete pathologische necrose per tumor 83,3% na TARE tegen 29,0% na TACE</span> (p<0,0001), na segmentale of subsegmentale behandeling voor transplantatie. Retrospectief, één centrum, alleen getransplanteerde patiënten.',
         vgl_en='<span class="irplus">Complete pathological necrosis per tumour 83.3% after TARE versus 29.0% after TACE</span> (p<0.0001), after segmental or subsegmental treatment before transplantation. Retrospective, single centre, transplanted patients only.',
         pop={'geen': True, 'door': DOOR}),
    dict(titel='SIRT or TACE in combination with Lenvatinib and PD-(L)1 inhibitor in high tumor burden hepatocellular carcinoma: a multicenter, retrospective, propensity score-matched study',
         tijdschrift='International Journal of Surgery', jaar=2025, doi='10.1097/js9.0000000000004543', sk=202512,
         auteur='Huang et al.', score={'d': 'retro', 'n': 234, 'mc': 1, 'cmp': 1, 't': 'C'},
         vs=['tace', 'tare'], vsreden='SIRT tegenover TACE, beide met lenvatinib en een PD-(L)1-remmer',
         nl='<b>Opzet:</b> retrospectieve multicentrische studie in vier Chinese centra (2022 tot 2024) bij patiënten met HCC buiten de up-to-seven-criteria of met een portaveneuze tumortrombus, behandeld met SIRT of TACE, beide gecombineerd met lenvatinib en een PD-(L)1-remmer; 234 patiënten (109 tegen 125), na propensity score matching 91 per groep. <b>Resultaten:</b> met SIRT langere mediane progressievrije overleving (12,1 tegen 9,0 maanden; HR 0,647; p=0,021) en hogere 2-jaarsoverleving (68,9% tegen 39,1%; HR 0,517; p=0,014); objectieve respons 78,0% tegen 61,5% (mRECIST; p=0,017). Bijwerkingen van elke graad 83,5% tegen 95,6% (p=0,008); graad 3 niet verschillend (24,2% tegen 30,8%; p=0,319). <b>Kanttekening:</b> niet gerandomiseerd en een korte inclusieperiode; de drievoudige combinatie is vooral Chinese praktijk en de plaats van TARE daarin is niet prospectief onderzocht.',
         en='<b>Design:</b> retrospective multicentre study in four Chinese centres (2022 to 2024) of patients with HCC beyond the up-to-seven criteria or with portal vein tumour thrombus, treated with SIRT or TACE, both combined with lenvatinib and a PD-(L)1 inhibitor; 234 patients (109 versus 125), 91 per group after propensity score matching. <b>Results:</b> with SIRT longer median progression-free survival (12.1 versus 9.0 months; HR 0.647; p=0.021) and higher 2-year overall survival (68.9% versus 39.1%; HR 0.517; p=0.014); objective response 78.0% versus 61.5% (mRECIST; p=0.017). Adverse events of any grade 83.5% versus 95.6% (p=0.008); grade 3 not different (24.2% versus 30.8%; p=0.319). <b>Caveat:</b> not randomised and a short inclusion period; the triple combination is mainly Chinese practice and the place of TARE within it has not been studied prospectively.',
         vgl_nl='Beide met lenvatinib en een PD-(L)1-remmer, na matching 91 tegen 91: <span class="irplus">2-jaarsoverleving 68,9% tegen 39,1%</span> (HR 0,517; p=0,014) en progressievrije overleving 12,1 tegen 9,0 maanden (HR 0,647); bijwerkingen van graad 3 niet verschillend (24,2% tegen 30,8%). Retrospectief.',
         vgl_en='Both with lenvatinib and a PD-(L)1 inhibitor, 91 versus 91 after matching: <span class="irplus">2-year overall survival 68.9% versus 39.1%</span> (HR 0.517; p=0.014) and progression-free survival 12.1 versus 9.0 months (HR 0.647); grade 3 adverse events not different (24.2% versus 30.8%). Retrospective.',
         pop={'geen': True, 'door': DOOR}),
    dict(titel='Efficacy of transarterial radioembolization using Y-90 resin microspheres versus atezolizumab-bevacizumab in unresectable hepatocellular carcinoma: A matching-adjusted indirect comparison',
         tijdschrift='European Journal of Cancer', jaar=2024, doi='10.1016/j.ejca.2023.113427', sk=202401,
         auteur='Agirrezabal et al.', score={'d': 'retro', 'n': 342, 'mc': 1, 'cmp': 1, 't': 'B'},
         vs=['tare', 'systemisch'], vsreden='TARE tegenover atezolizumab-bevacizumab, ongeankerde indirecte vergelijking',
         nl='<b>Opzet:</b> ongeankerde matching-adjusted indirect comparison van individuele patiëntgegevens uit de SARAH-trial (TARE met yttrium-90-resinemicrosferen; per-protocolpopulatie in de basisanalyse) met geaggregeerde praktijkgegevens van atezolizumab plus bevacizumab (AB-real); weging op etiologie, macrovasculaire invasie, ECOG, AFP en ALBI. <b>Resultaten:</b> 140 patiënten met TARE tegen 202 met atezolizumab-bevacizumab: mediane totale overleving 15,0 tegen 14,9 maanden (HR 0,980; 95%-BI 0,658 tot 1,461; p=0,922); mediane progressievrije overleving 4,4 tegen 6,8 maanden (p=0,068); objectieve respons 19,8% tegen 25%. Gevoeligheidsanalyses met intention-to-treatgegevens gaven vergelijkbare uitkomsten. <b>Kanttekening:</b> geen gerandomiseerde vergelijking; een ongeankerde indirecte vergelijking corrigeert alleen voor gemeten kenmerken, en de per-protocolpopulatie van SARAH laat patiënten weg die geen radio-embolisatie kregen.',
         en='<b>Design:</b> unanchored matching-adjusted indirect comparison of individual patient data from the SARAH trial (TARE with yttrium-90 resin microspheres; per-protocol population in the base case) with aggregate real-world data on atezolizumab plus bevacizumab (AB-real); weighting on aetiology, macrovascular invasion, ECOG, AFP and ALBI. <b>Results:</b> 140 patients with TARE versus 202 with atezolizumab-bevacizumab: median overall survival 15.0 versus 14.9 months (HR 0.980; 95% CI 0.658 to 1.461; p=0.922); median progression-free survival 4.4 versus 6.8 months (p=0.068); objective response 19.8% versus 25%. Sensitivity analyses with intention-to-treat data gave similar results. <b>Caveat:</b> not a randomised comparison; an unanchored indirect comparison only adjusts for measured characteristics, and the SARAH per-protocol population leaves out patients who did not receive radioembolization.',
         vgl_nl='Ongeankerde indirecte vergelijking (SARAH tegen praktijkgegevens): mediane overleving 15,0 tegen 14,9 maanden (HR 0,980; p=0,922); progressievrije overleving 4,4 tegen 6,8 maanden (p=0,068) en objectieve respons 19,8% tegen 25%, beide numeriek in het voordeel van atezolizumab-bevacizumab.',
         vgl_en='Unanchored indirect comparison (SARAH versus real-world data): median survival 15.0 versus 14.9 months (HR 0.980; p=0.922); progression-free survival 4.4 versus 6.8 months (p=0.068) and objective response 19.8% versus 25%, both numerically favouring atezolizumab-bevacizumab.',
         pop={'geen': True, 'door': DOOR}),
    dict(titel='Immunotherapy and Transarterial Radioembolization Combination Treatment for Advanced Hepatocellular Carcinoma',
         tijdschrift='The American Journal of Gastroenterology', jaar=2023, doi='10.14309/ajg.0000000000002467', sk=202308,
         auteur='Yeo et al.', score={'d': 'retro', 'n': 1664, 'mc': 1, 'cmp': 1, 't': 'C'},
         vs=['tare+systemisch', 'systemisch'], vsreden='TARE plus immuuntherapie tegenover immuuntherapie alleen',
         nl='<b>Opzet:</b> retrospectieve analyse van de Amerikaanse National Cancer Database (diagnose 2017 tot 2019) bij 1664 patiënten met gevorderd HCC die als eerste behandeling immuuntherapie met TARE (142) of immuuntherapie alleen (1522) kregen; multivariabele Cox-regressie, met propensity score matching en weging als gevoeligheidsanalyse. <b>Resultaten:</b> mediane totale overleving 19,8 maanden met de combinatie tegen 9,5 maanden met immuuntherapie alleen (aHR 0,50; 95%-BI 0,36 tot 0,68; p<0,001), consistent in subgroepen. De combinatie werd vaker in academische centra gegeven en minder vaak aan Hispanic en zwarte patiënten. <b>Kanttekening:</b> registeronderzoek zonder randomisatie; wie beide behandelingen krijgt is geselecteerd, en selectie en immortal time bias kunnen het verschil grotendeels verklaren.',
         en='<b>Design:</b> retrospective analysis of the US National Cancer Database (diagnosis 2017 to 2019) of 1664 patients with advanced HCC who received first-line immunotherapy with TARE (142) or immunotherapy alone (1522); multivariable Cox regression, with propensity score matching and weighting as sensitivity analyses. <b>Results:</b> median overall survival 19.8 months with the combination versus 9.5 months with immunotherapy alone (aHR 0.50; 95% CI 0.36 to 0.68; p<0.001), consistent across subgroups. The combination was more often given at academic centres and less often to Hispanic and Black patients. <b>Caveat:</b> registry study without randomisation; patients who receive both treatments are selected, and selection and immortal time bias may largely explain the difference.',
         vgl_nl='Registeranalyse: mediane overleving 19,8 tegen 9,5 maanden met TARE plus immuuntherapie tegen immuuntherapie alleen (aHR 0,50; 95%-BI 0,36 tot 0,68). Niet gerandomiseerd; selectie en immortal time bias kunnen meespelen.',
         vgl_en='Registry analysis: median survival 19.8 versus 9.5 months with TARE plus immunotherapy versus immunotherapy alone (aHR 0.50; 95% CI 0.36 to 0.68). Not randomised; selection and immortal time bias may play a role.',
         pop={'geen': True, 'door': DOOR}),
    dict(titel='Transarterial radioembolization vs transarterial chemoembolization with drug-eluting beads for treating hepatocellular carcinoma: a cost-effectiveness analysis in Japanese healthcare system',
         tijdschrift='Japanese Journal of Radiology', jaar=2024, doi='10.1007/s11604-024-01640-1', sk=202409,
         auteur='Shirota et al.', score=None,
         vs=['tace', 'tare'], vsreden='kosteneffectiviteit TARE tegenover DEB-TACE (model)',
         nl='<b>Opzet:</b> kosteneffectiviteitsanalyse (Markov-model, cycli van 2 maanden over 5 jaar, betalersperspectief) van TARE tegen DEB-TACE in het Japanse zorgstelsel, voordat TARE daar was toegelaten; kosten van DEB-TACE uit een landelijke declaratiedatabase (6986 patiënten), kosten van TARE geschat. <b>Resultaten:</b> in de primaire analyse met intention-to-treatoverleving lagen de kosten per gewonnen QALY boven de Japanse drempel van 5 miljoen yen, in de aanvullende per-protocolanalyse eronder. De progressievrije overleving na beide behandelingen, de kosten van DEB-TACE en de vergoeding voor de microsferen bepaalden de uitkomst; bij een prijs ongeveer 2,8% onder die in het Verenigd Koninkrijk zou TARE kosteneffectief zijn. <b>Kanttekening:</b> modelstudie; de uitkomst hangt af van de overlevingsgegevens in het model en van Japanse prijzen.',
         en='<b>Design:</b> cost-effectiveness analysis (Markov model, 2-month cycles over 5 years, payer perspective) of TARE versus DEB-TACE in the Japanese healthcare system, before TARE was approved there; DEB-TACE costs from a nationwide claims database (6986 patients), TARE costs estimated. <b>Results:</b> in the primary analysis using intention-to-treat survival, the cost per QALY gained was above the Japanese threshold of 5 million yen, and below it in the ancillary per-protocol analysis. Progression-free survival after both treatments, DEB-TACE costs and the reimbursement price of the microspheres drove the result; at a price approximately 2.8% lower than in the United Kingdom, TARE would be cost-effective. <b>Caveat:</b> model study; the result depends on the survival data in the model and on Japanese prices.',
         vgl_nl='Kosteneffectiviteitsmodel (Japan, tegen DEB-TACE): in de primaire analyse boven de drempel van 5 miljoen yen per QALY, in de per-protocolanalyse eronder; kosteneffectief bij een microsferenprijs ongeveer 2,8% onder die in het Verenigd Koninkrijk.',
         vgl_en='Cost-effectiveness model (Japan, versus DEB-TACE): above the threshold of 5 million yen per QALY in the primary analysis, below it in the per-protocol analysis; cost-effective at a microsphere price approximately 2.8% below that in the United Kingdom.',
         pop={'geen': True, 'door': DOOR}),
    dict(titel='Cost-effectiveness analysis of interventional liver-directed therapies for downstaging of HCC before liver transplant',
         tijdschrift='Liver Transplantation', jaar=2023, doi='10.1097/lvt.0000000000000249', sk=202301,
         auteur=None, score=None,
         vs=['tace', 'tare'], vsreden='kosteneffectiviteit TARE tegenover TACE voor downstaging (model)',
         nl='<b>Opzet:</b> kosteneffectiviteitsanalyse (horizon 5 jaar, Amerikaans betalersperspectief) van TACE tegen TARE voor downstaging van HCC buiten de Milaan-criteria voor levertransplantatie; het klinisch beloop kwam uit de United Network for Organ Sharing. <b>Resultaten:</b> TARE gaf meer gezondheidswinst (2,51 tegen 2,29 QALY) tegen hogere kosten, met een ICER van 55.964 USD per QALY; TARE was kosteneffectief in 91,69% van 10.000 Monte-Carlo-simulaties. TARE werd voordeliger als het één locoregionale behandeling minder vergde dan TACE. <b>Kanttekening:</b> modelstudie; het voordeel hangt af van het aangenomen downstagingsucces (basis 74,6%, gepoold uit gepubliceerde cohorten) en van Amerikaanse prijzen.',
         en='<b>Design:</b> cost-effectiveness analysis (5-year horizon, US payer perspective) of TACE versus TARE for downstaging HCC beyond the Milan criteria before liver transplantation; the clinical course came from the United Network for Organ Sharing. <b>Results:</b> TARE gave more health benefit (2.51 versus 2.29 QALY) at higher cost, with an ICER of USD 55,964 per QALY; TARE was cost-effective in 91.69% of 10,000 Monte Carlo simulations. TARE became more favourable if it needed one fewer locoregional treatment than TACE. <b>Caveat:</b> model study; the benefit depends on the assumed downstaging success (base case 74.6%, pooled from published cohorts) and on US prices.',
         vgl_nl='Kosteneffectiviteitsmodel (Verenigde Staten, downstaging voor transplantatie): TARE 2,51 tegen 2,29 QALY bij hogere kosten, ICER 55.964 USD per QALY; kosteneffectief in 91,69% van de simulaties.',
         vgl_en='Cost-effectiveness model (United States, downstaging before transplantation): TARE 2.51 versus 2.29 QALY at higher cost, ICER USD 55,964 per QALY; cost-effective in 91.69% of simulations.',
         pop={'geen': True, 'door': DOOR}),
]

AFKORTINGEN = {
    'International Journal of Surgery': 'Int J Surg',
    'The American Journal of Gastroenterology': 'Am J Gastroenterol',
    'Liver Transplantation': 'Liver Transpl',
}

# ---------------------------------------------------------------- tekstwijzigingen (vgl_sam)
# (sleutel, taal, oud fragment, nieuw fragment)
VERVANG = [
    # 1. TARE tegen TACE: pathologische necrose na segmentale behandeling (Sher et al.)
    ('tace|tare', 'nl',
     'In het Amerikaanse transplantatieregister ging TARE als eerste behandeling samen met minder uitval van de wachtlijst (HR 0,78; Kim et al.); dat is niet gerandomiseerd en selectie kan meespelen.',
     'In het Amerikaanse transplantatieregister ging TARE als eerste behandeling samen met minder uitval van de wachtlijst (HR 0,78; Kim et al.), en na segmentale behandeling voor transplantatie was de complete pathologische necrose per tumor 83,3% na TARE tegen 29,0% na TACE (één centrum; Sher et al.); dat is niet gerandomiseerd en selectie kan meespelen.'),
    ('tace|tare', 'en',
     'In the US transplant registry, TARE as first treatment was associated with less waitlist dropout (HR 0.78; Kim et al.); this is not randomised and selection may play a role.',
     'In the US transplant registry, TARE as first treatment was associated with less waitlist dropout (HR 0.78; Kim et al.), and after segmental treatment before transplantation complete pathological necrosis per tumour was 83.3% after TARE versus 29.0% after TACE (single centre; Sher et al.); this is not randomised and selection may play a role.'),
    # 2. TARE tegen systemisch: indirecte vergelijking met atezolizumab-bevacizumab
    ('tare|systemisch', 'nl',
     'tegenover de huidige immuuntherapie is er geen gerandomiseerd bewijs.',
     'tegenover de huidige immuuntherapie is er geen gerandomiseerd bewijs. Een ongeankerde indirecte vergelijking van SARAH-gegevens met atezolizumab-bevacizumab uit de praktijk vond een vergelijkbare mediane overleving (15,0 tegen 14,9 maanden; HR 0,980), met numeriek kortere progressievrije overleving na TARE (4,4 tegen 6,8 maanden; p=0,068; Agirrezabal et al.).'),
    ('tare|systemisch', 'en',
     'there is no randomised evidence against current immunotherapy.',
     'there is no randomised evidence against current immunotherapy. An unanchored indirect comparison of SARAH data with real-world atezolizumab-bevacizumab found similar median survival (15.0 versus 14.9 months; HR 0.980), with numerically shorter progression-free survival after TARE (4.4 versus 6.8 months; p=0.068; Agirrezabal et al.).'),
    # 3. TARE plus systemisch: immuuntherapie (Yeo et al.)
    ('tare+systemisch|systemisch', 'nl',
     'Dit berust op één studie.',
     'Dit berust op één studie met sorafenib. Met immuuntherapie is de combinatie niet gerandomiseerd onderzocht: in de Amerikaanse National Cancer Database (1664 patiënten) ging TARE plus immuuntherapie samen met een langere mediane overleving dan immuuntherapie alleen (19,8 tegen 9,5 maanden; aHR 0,50), maar selectie en immortal time bias kunnen dat verschil verklaren (Yeo et al.).'),
    ('tare+systemisch|systemisch', 'en',
     'This rests on one study.',
     'This rests on one study with sorafenib. With immunotherapy the combination has not been studied in randomised trials: in the US National Cancer Database (1664 patients), TARE plus immunotherapy was associated with longer median survival than immunotherapy alone (19.8 versus 9.5 months; aHR 0.50), but selection and immortal time bias may explain that difference (Yeo et al.).'),
]

# ---------------------------------------------------------------- gezien.json
# (doi, pmid, besluit, reden)
BESLUITEN = [
    ('10.1097/lvt.0000000000000743', '41056563', 'gezien_archief',
     'mogelijk zelfde cohort: OPTN-register 2016 tot 2024 (8367, IPW), overlapt met Kim et al. (J Hepatol 2026, UNOS 2019 tot 2024, 5677) op de pagina; bevestigt minder uitval (sHR 0,83) en meer complete necrose (aOR 2,24), totale overleving niet verschillend (aHR 0,94; p=0,19). Kim et al. is recenter en hoort bij de huidige toewijzingsregels'),
    ('10.1016/j.jvir.2024.12.170', None, 'gezien_archief',
     'dubbel: congresabstract (SIR 2025, Abstract No. 131) van de meta-analyse SIRT plus checkpointremmers die als Mariussi et al. (Dig Dis Sci 2025) op de pagina staat; geen abstracttekst in de bestanden'),
    ('10.1097/js9.0000000000004543', '41403327', 'opgenomen',
     'multicentrisch retrospectief met PSM (91 tegen 91): SIRT tegen TACE, beide met lenvatinib en PD-(L)1-remmer; 2-jaars OS 68,9% tegen 39,1% (HR 0,517); latest en vgl_res onder TACE tegen TARE, met kanttekening selectie en korte inclusieperiode'),
    ('10.47829/jjgh.2025.11103', '42158238', 'afgewezen',
     'zwak bewijs: prognostische biomarkerstudie (116 patiënten, CRP, AFP, GGT) zonder vergelijkingsarm of behandeluitkomst die het bewijsbeeld raakt'),
    ('10.1016/j.jvir.2025.03.006', '40089103', 'gezien_archief',
     'TAE tegen TARE bij HCC >7 cm (PSM 44 tegen 22): langere PFS na TARE (10,0 tegen 3,6 maanden), OS niet significant (23,6 tegen 15,2; p=0,252); te klein (22 TARE) en bland TAE is geen gangbare vergelijker; TRACE, PREMIERE en Gogna et al. op de pagina laten de vergelijking met embolisatie beter zien'),
    ('10.1016/j.adro.2025.101743', '40503427', 'afgewezen',
     'zwak bewijs: interimanalyse fase 1 (10 patiënten met SBRT na SIRT), primaire en secundaire levertumoren door elkaar; alleen toxiciteit'),
    ('10.4103/jpbs.jpbs_1864_24', '40655683', 'afgewezen',
     'buiten IR: klinisch profiel en AFP-correlatie (57 patiënten), geen TARE-uitkomsten'),
    ('10.1016/j.jvir.2025.05.009', '40374102', 'opgenomen',
     'retrospectief, één centrum (148 patiënten, 208 tumoren, PSM): complete pathologische necrose per tumor 83,3% na segmentale TARE tegen 29,0% na TACE; explantaat als harde maat voor lokale werkzaamheid; latest, vgl_res en zin in vgl_sam TACE tegen TARE. lijkt_op 10.1016/j.jvir.2022.02.005 is een ander onderwerp (ALBI bij DEB-TACE)'),
    ('10.1016/j.jvir.2025.107917', '41344076', 'afgewezen',
     'geen getallen: auteursantwoord op een brief over Son et al. (JVIR 2025), correspondentie zonder abstract'),
    ('10.3389/fonc.2024.1511210', '39896190', 'gezien_archief',
     'meta-analyse 8 studies (358 TARE, 1026 TACE): hogere respons en 1-jaars OS na TARE, forse heterogeniteit (I2 tot 96%); Gogna et al. (Cancers 2026, 25 studies, 8146 patiënten) op de pagina is groter en recenter en vond geen OS-verschil'),
    ('10.3390/cancers16020319', '38254808', 'gezien_archief',
     'meta-analyse prognostische factor (lage spiermassa, 12 studies, 2450): HR voor OS bij TARE 1,94 (95%-BI 1,01 tot 3,73); selectiefactor, verandert de plaats van TARE niet'),
    ('10.1007/s11604-024-01640-1', '39325293', 'opgenomen',
     'kosteneffectiviteitsmodel TARE tegen DEB-TACE (Japan): primair boven de betalingsdrempel, per protocol eronder; eerste kostenstudie op de pagina, opgenomen naast de Amerikaanse downstagingstudie zodat beide uitkomsten zichtbaar zijn; geen tekstwijziging (land- en prijsafhankelijk)'),
    ('10.1016/j.hpb.2024.04.002', '38702254', 'gezien_archief',
     'netwerkmeta 13 observationele studies bij resectabel HCC >10 cm: TARE alleen ging samen met kortere OS dan resectie, maar dat betreft een resectabele populatie met confounding by indication en risico op bias (CINeMA); geen aanwijzing voor de indicatie van TARE op deze pagina'),
    ('10.3389/fphar.2024.1449722', '39834798', 'afgewezen',
     'geen getallen over uitkomsten: bibliometrische analyse'),
    ('10.1007/s00432-024-05947-4', '39503874', 'afgewezen',
     'zwak bewijs: retrospectieve biomarkerstudie (IL-8, 78 van 161 patiënten met serum), exploratief afkappunt'),
    ('10.1007/s12149-024-01926-4', '38647875', 'afgewezen',
     'zwak bewijs: 19 patiënten (35 laesies), metabole respons als surrogaat; dosis-responsrelatie staat beter onderbouwd door DOSISPHERE-01 en TARGET op de pagina'),
    ('10.1016/j.jvir.2024.02.004', '38342221', 'afgewezen',
     'zwak bewijs: retrospectief, 44 patiënten (19 per arm) TARE plus checkpointremmer tegen TARE plus TKI; alleen respons verschilde, PFS en OS niet (p=0,37 en 0,52)'),
    ('10.1007/s00261-024-04573-5', '39320494', 'gezien_archief',
     'TACE tegen TARE bij HCC >8 cm (PSM 40 tegen 40, retrospectief): geen verschil in OS (38,1 tegen 33,2 maanden; p=0,53) of respons; majeure bijwerkingen 72% na TACE tegen 5% ongedefinieerd en ongewoon hoog; klein, voegt niets toe aan TRACE, PREMIERE en Gogna et al. op de pagina'),
    ('10.1016/j.surg.2024.08.058', '39592331', 'afgewezen',
     'verkeerde interventie: gemengde leverdirigeerde therapie (ablatie, TAE, TACE, TARE samen) tegen resectie, geen TARE-specifieke uitkomst'),
    ('10.1080/03007995.2024.2322057', '38414420', 'afgewezen',
     'buiten kaart: drukgestuurde katheter (PEDD) bij TACE en TARE, zorggebruik uit declaraties, HCC en CRC gemengd; geen oncologische uitkomst'),
    ('10.3389/fonc.2024.1433480', '39169947', 'afgewezen',
     'zwak bewijs: 11 gehypoperfundeerde tegen 77 gehyperperfundeerde tumoren, primaire levertumoren gemengd; prognostische factor'),
    ('10.1186/s12957-023-03098-3', '37475030', 'gezien_archief',
     'netwerkmeta 23 RCT transarteriële therapie plus TKI: HAIC en TACE plus lenvatinib bovenaan, geen TARE-specifieke uitkomst in het abstract; hoort eerder bij hcc-tace en hcc-hai'),
    ('10.1007/s10238-023-00997-3', '36737488', 'gezien_archief',
     'Bayesiaanse netwerkmeta 9 studies (1954, RCT en observationeel): SIRT bovenaan op rangkansen; de RCT\'s SARAH, SIRveNIB en SORAMIC op de pagina laten direct geen overlevingsvoordeel zien; rangkansen zijn geen bewijs van superioriteit'),
    ('10.1016/j.ejca.2023.113427', '37988840', 'opgenomen',
     'ongeankerde MAIC SARAH (per protocol, 140) tegen AB-real (202): OS 15,0 tegen 14,9 maanden (HR 0,980), PFS numeriek korter na TARE; enige vergelijking met atezolizumab-bevacizumab op trialgegevens, met forse kanttekeningen; latest, vgl_res en zin in vgl_sam. Eerdere MAIC (10.1007/s12325-022-02099-0) gaat over kwaliteit van leven'),
    ('10.3390/cancers15072122', '37046783', 'gezien_archief',
     'gepoolde beschrijvende analyse 14 studies downstaging en bridging (55 van 204 getransplanteerd) zonder gepoolde schattingen; Kim et al. (J Hepatol 2026) en DOSISPHERE/LEGACY op de pagina laten het beter zien'),
    ('10.1097/hc9.0000000000000165', '37219875', 'gezien_archief',
     'exploratieve subanalyse SORAMIC (369): lichaamssamenstelling niet geassocieerd met overleving; SORAMIC staat op de pagina'),
    ('10.1016/j.jvir.2023.08.039', '37657500', 'gezien_archief',
     'prospectief register RESiN (262, 36 centra): OS na TARE gelijk met of zonder eerdere TACE (22,3 tegen 21,5 maanden; p=0,6); bruikbaar gegeven, maar geen vergelijking tussen behandelingen en respons bij 60% beschikbaar; verandert het bewijsbeeld niet'),
    ('10.1016/j.jimed.2023.09.002', '38312131', 'afgewezen',
     'zwak bewijs: 10 patiënten TARE plus atezolizumab-bevacizumab (opzet ten onrechte als rct gescreend)'),
    ('10.1097/lvt.0000000000000249', None, 'opgenomen',
     'kosteneffectiviteitsmodel TARE tegen TACE voor downstaging (VS): ICER 55.964 USD per QALY, kosteneffectief in 91,69% van de simulaties; samen met de Japanse analyse opgenomen; geen tekstwijziging (land- en prijsafhankelijk)'),
    ('10.1097/meg.0000000000002546', '37577805', 'afgewezen',
     'geen TARE-uitkomsten: epidemiologie en behandelpatronen (CHIEF, 367)'),
    ('10.14309/ajg.0000000000002467', '37561061', 'opgenomen',
     'NCDB (1664): TARE plus immuuntherapie tegen immuuntherapie alleen, OS 19,8 tegen 9,5 maanden (aHR 0,50); grootste vergelijkende gegevens over de combinatie, met kanttekening selectie en immortal time bias; latest, vgl_res en zin in vgl_sam'),
    ('10.21037/apm-23-463', '37953217', 'gezien_archief',
     'meta-analyse HCC met PVT (observationeel, ROBINS-I): Y90 en RT samen tegen sorafenib alleen na 6 maanden; Fortuny et al. (Hepatology 2025, 73 studies) op de pagina laat het beter zien'),
    ('10.1016/j.acra.2023.10.029', '38016824', 'afgewezen',
     'andere interventie: radio-embolisatie met jodium-131-lipiodol, geen yttrium-90; 33 patiënten'),
    ('10.3350/cmh.2023.0076', '37254488', 'gezien_archief',
     'mogelijk zelfde cohort: zelfde groep (Kim YJ, Seoul) en overlappende TARE-arm als Park et al. (Diagn Interv Imaging 2025) op de pagina; TARE tegen TKI bij Vp1 tot 3 (216): OS 28,2 tegen 7,2 maanden (aHR 0,41); Park et al. vergelijkt met de huidige standaard (atezolizumab-bevacizumab) en is recenter'),
    ('10.1007/s00259-023-06111-9', '36650357', 'gezien_archief',
     'prospectieve dosimetriestudie resine (30 patiënten): drempel 253 Gy voor respons; DOSISPHERE-01 en TARGET op de pagina onderbouwen de dosis-respons beter'),
    ('10.3389/fonc.2023.1081479', '36925930', 'afgewezen',
     'zwak bewijs: TACE bij te hoge longshunt (31) tegen TARE (144), sterke confounding by indication (tumoren 13,8 tegen 7,8 cm); geen bruikbare vergelijking'),
    ('10.1016/j.canrad.2023.01.004', '37150729', 'afgewezen',
     'andere interventie: TACE gevolgd door hypofractioneerde radiotherapie, geen TARE'),
    ('10.1136/jitc-2023-007106', '37586766', 'afgewezen',
     'geen klinische uitkomst: translationele moleculaire analyse (33 patiënten uit CA209-678)'),
    ('10.1016/j.ejca.2023.113442', '37988841', 'afgewezen',
     'zwak bewijs: biomarkerstudie PD-1-expressie na Y90 (99), geen behandelvergelijking'),
    ('10.1016/j.clinimag.2023.03.002', '36889113', 'afgewezen',
     'buiten IR: narratieve review over beeldvorming van invasief HCC'),
]

# bestaande publicaties op hcc-tare zonder populatiecorrectie, nagekeken in de abstracts
# (data/bronnen/abstracts.json en data/archief/screening/2026.json)
POP_BESTAAND = {
    'doi.org/10.1016/s1470-2045(17)30683-6': {'geen': True},
    'doi.org/10.1200/jco.2017.76.0892': {'geen': True},
    'doi.org/10.1016/j.jhep.2019.08.006': {'geen': True},
    'doi.org/10.1002/hep.24451': {'geen': True},
    'doi.org/10.1053/j.gastro.2009.09.006': {'geen': True},
    'pubmed.ncbi.nlm.nih.gov/41580092': {'geen': True},
    'link.springer.com/article/10.1007/s44343-026-00035-5': {'geen': True},
    'doi.org/10.1158/1078-0432.ccr-23-0581': {'geen': True},
    'doi.org/10.1016/j.jvir.2026.108573': {'gmed': 8.6, 'bewijs': ['Mean tumor size was 8.6 cm (median size, 7.9 cm; interquartile range [IQR], 5.6-10.2 cm)']},
    'doi.org/10.1016/j.jvir.2026.108781': {'geen': True},
    'doi.org/10.3390/cancers18132039': {'geen': True},
    'doi.org/10.1016/j.eclinm.2026.103884': {'geen': True},
}


def titels_ophalen():
    want = {b[0].lower() for b in BESLUITEN}
    t = {}
    for j in range(2023, 2027):
        for it in json.load(open(f'data/archief/screening/{j}.json'))['items']:
            dd = (it.get('doi') or '').lower()
            if dd in want:
                t.setdefault(dd, (it.get('titel') or '').rstrip('.'))
    for c in json.load(open('data/archief/overzicht.json'))['kaarten'][KAART]['kandidaten']:
        dd = (c.get('doi') or '').lower()
        if dd in want:
            t.setdefault(dd, (c.get('titel') or '').rstrip('.'))
    return t


def main():
    titels = titels_ophalen()
    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        if norm(url) not in bestaand:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            for taal in ('nl', 'en'):
                rij = [p['titel'], venue, url, p[taal], p['sk'], p['auteur'], p['score']]
                if p['auteur'] is None:
                    rij = [p['titel'], venue, url, p[taal], p['sk']]
                    rij += [None, p['score']] if p['score'] is not None else []
                c[taal]['latest'].append(rij)
            wijz.append('pub ' + p['doi'])
        c['nl']['vgl_res'].setdefault(norm(url), p['vgl_nl'])
        c['en']['vgl_res'].setdefault(norm(url), p['vgl_en'])
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

    for sleutel, taal, oud, nieuw in VERVANG:
        cur = c[taal]['vgl_sam'][sleutel]
        if nieuw in cur:
            continue
        if cur.count(oud) != 1:
            sys.exit(f'ANKER NIET GEVONDEN: vgl_sam/{sleutel}/{taal}: {oud[:60]}')
        c[taal]['vgl_sam'][sleutel] = cur.replace(oud, nieuw, 1)
        wijz.append(f'vgl_sam/{sleutel}/{taal}')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {((x.get('doi') or '').lower(), x.get('kaart')) for x in g}
    for doi, pmid, besluit, reden in BESLUITEN:
        if (doi.lower(), KAART) in al:
            continue
        e = {'doi': doi, 'titel': titels.get(doi.lower(), ''), 'datum': DATUM, 'kaart': KAART,
             'besluit': besluit, 'reden': reden, 'bron': 'archief'}
        if pmid:
            e['pmid'] = pmid
        g.append(e)
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    for u, v in POP_BESTAAND.items():
        pc['pubs'].setdefault(u, {**v, 'door': DOOR})
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': p['vs'], 'reden': p['vsreden'], 'door': DOOR})
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN))


if __name__ == '__main__':
    main()
