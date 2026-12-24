#!/usr/bin/env python3
# Kaartenronde 2026-12-24, pagina bc-lever (leverdirecte behandeling bij levermetastasen van mammacarcinoom),
# plus twee getal_herleiden-taken op conduit-enkelj (d26082b9fa, 6be30c4aec).
# Herhaalbaar: elke stap controleert of hij al gedaan is; draai opnieuw op verse inhoud na CONFLICTEN.
#
# Bronnen van getallen (alle letterlijk in abstracts in het repo):
# - Aarts et al., Breast Cancer Res Treat 2019 (10.1007/s10549-019-05254-4): data/archief/screening/2019.json
# - Sadot et al., Ann Surg 2016 (10.1097/sla.0000000000001371): data/archief/screening/2016.json
# - Chang et al., Anticancer Res 2018 (10.21873/anticanres.12563): data/archief/screening/2018.json
# - Vogl et al., Int J Hyperthermia 2023 (10.1080/02656736.2023.2200582): data/archief/screening/2023.json
# - Mikkelsen et al., Surg Oncol 2026 (10.1016/j.suronc.2026.102569): data/bronnen/nieuw.json
# - Deipolyi et al., AJR 2023 (10.2214/ajr.23.29454): data/archief/screening/2023.json (overzicht, geen getallen)
# - Fendler et al., J Nucl Med 2016 (PMID 26742710): data/archief/screening/2016.json
# Netwerk (WebFetch Springer, Frontiers, JNM) niet beschikbaar: getallen die alleen in de volledige tekst
# zouden staan zijn uit de literatuursamenvattingen gehaald in plaats van bevestigd.
import json, os

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
DATUM = '2026-12-24'
K = 'bc-lever'


def laad(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def schrijf(p, o):
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(o, f, ensure_ascii=False, indent=1)
        f.write('\n')


def norm(u):
    u = u.lower().strip()
    for p in ('https://', 'http://'):
        if u.startswith(p):
            u = u[len(p):]
    for p in ('www.', 'dx.'):
        if u.startswith(p):
            u = u[len(p):]
    return u.rstrip('/')


d = laad('content.json')
c = d['cards'][K]
nl, en = c['nl'], c['en']

# ---------- 1. Nieuwe publicaties in latest ----------
AARTS = 'https://doi.org/10.1007/s10549-019-05254-4'
SADOT = 'https://doi.org/10.1097/sla.0000000000001371'
CHANG = 'https://doi.org/10.21873/anticanres.12563'
VOGL23 = 'https://doi.org/10.1080/02656736.2023.2200582'
DK = 'https://doi.org/10.1016/j.suronc.2026.102569'
AJR = 'https://doi.org/10.2214/ajr.23.29454'

nieuw = [
    (
        ["Intra-arterial Mitomycin C infusion in a large cohort of advanced liver metastatic breast cancer patients: safety, efficacy and factors influencing survival",
         "Breast Cancer Research and Treatment · 2019", AARTS,
         "<b>Opzet:</b> retrospectieve analyse van 176 patiënten met gevorderde levermetastasen van mammacarcinoom die tussen 2000 en 2017 in totaal 599 infusies van mitomycine-C in de leverarterie kregen; de meesten waren zwaar voorbehandeld, met mediaan 36,9 maanden tussen de diagnose van gemetastaseerde ziekte en de eerste infusie. <b>Resultaten:</b> bij 132 evalueerbare patiënten partiële respons 15%, stabiele ziekte 43% en progressie 17%; bijwerkingen van graad 3 en 4 bij 17,5%; mediane progressievrije overleving 5,5 maanden en mediane totale overleving 7,8 maanden. Meer eerdere chemotherapielijnen, eerdere leverablatie, een hogere tumorlast in de lever en verhoogd bilirubine en ALT voorspelden onafhankelijk een kortere overleving. <b>Kanttekening:</b> het grootste cohort met intra-arterieel mitomycine-C bij deze indicatie, zonder controlegroep; de overleving ligt in lijn met de 7 maanden van de kleinere onafhankelijke series en ver onder de Frankfurtse cijfers.",
         201901, "Aarts et al.", {"d": "retro", "n": 176, "cmp": 0, "t": "C"}],
        ["Intra-arterial Mitomycin C infusion in a large cohort of advanced liver metastatic breast cancer patients: safety, efficacy and factors influencing survival",
         "Breast Cancer Research and Treatment · 2019", AARTS,
         "<b>Design:</b> retrospective analysis of 176 patients with advanced breast cancer liver metastases who received a total of 599 hepatic arterial infusions of mitomycin C between 2000 and 2017; most were heavily pretreated, with a median of 36.9 months between diagnosis of metastatic disease and the first infusion. <b>Results:</b> in 132 evaluable patients partial response 15%, stable disease 43% and progression 17%; grade 3 and 4 adverse events in 17.5%; median progression-free survival 5.5 months and median overall survival 7.8 months. More prior chemotherapy lines, prior liver ablation, higher liver tumour burden and elevated bilirubin and ALT independently predicted shorter survival. <b>Caveat:</b> the largest cohort with intra-arterial mitomycin C for this indication, without a control group; survival is in line with the 7 months of the smaller independent series and far below the Frankfurt figures.",
         201901, "Aarts et al.", {"d": "retro", "n": 176, "cmp": 0, "t": "C"}],
    ),
    (
        ["Hepatic Resection or Ablation for Isolated Breast Cancer Liver Metastasis: A Case-control Study With Comparison to Medically Treated Patients",
         "Annals of Surgery · 2016", SADOT,
         "<b>Opzet:</b> case-controlstudie in één centrum: uit 2150 patiënten met levermetastasen van mammacarcinoom werden 167 met geïsoleerde levermetastasen geselecteerd, van wie 69 resectie en/of ablatie kregen en 98 alleen medicamenteuze behandeling; mediane follow-up van de overlevenden 73 maanden. <b>Resultaten:</b> de chirurgische groep had vaker oestrogeenreceptor-positieve tumoren, een lagere tumorlast in de lever en een langer interval van diagnose tot levermetastasen (53 tegen 30 maanden). De totale overleving verschilde niet: mediaan 50 tegen 45 maanden, 5-jaarsoverleving 38% tegen 39%. Na chirurgie was het mediane recidiefvrije interval 28,5 maanden (95% BI 19 tot 38) en waren 10 patiënten (15%) na 5 jaar recidiefvrij. <b>Conclusie:</b> resectie en/of ablatie ging niet gepaard met een overlevingswinst; de auteurs zien een plaats bij sterk geselecteerde patiënten om tijd zonder chemotherapie te winnen. <b>Kanttekening:</b> niet gerandomiseerd en ablatie niet apart gerapporteerd; een belangrijk tegenwicht voor de gunstige retrospectieve vergelijkingen.",
         201601, "Sadot et al.", {"d": "retro", "n": 167, "mc": 0, "cmp": 1, "t": "A"}],
        ["Hepatic Resection or Ablation for Isolated Breast Cancer Liver Metastasis: A Case-control Study With Comparison to Medically Treated Patients",
         "Annals of Surgery · 2016", SADOT,
         "<b>Design:</b> single-centre case-control study: from 2150 patients with breast cancer liver metastases, 167 with isolated liver metastases were selected, of whom 69 underwent resection and/or ablation and 98 medical therapy alone; median follow-up of survivors 73 months. <b>Results:</b> the surgical group more often had oestrogen receptor-positive tumours, a lower hepatic tumour burden and a longer interval from diagnosis to liver metastases (53 versus 30 months). Overall survival did not differ: median 50 versus 45 months, 5-year survival 38% versus 39%. After surgery the median recurrence-free interval was 28.5 months (95% CI 19 to 38) and 10 patients (15%) were recurrence-free at 5 years. <b>Conclusion:</b> resection and/or ablation was not associated with a survival advantage; the authors see a role in highly selected patients to gain time off chemotherapy. <b>Caveat:</b> not randomised and ablation not reported separately; an important counterweight to the favourable retrospective comparisons.",
         201601, "Sadot et al.", {"d": "retro", "n": 167, "mc": 0, "cmp": 1, "t": "A"}],
    ),
    (
        ["Liver-dominant Breast Cancer Metastasis: A Comparative Outcomes Study of Chemoembolization Versus Radioembolization",
         "Anticancer Research · 2018", CHANG,
         "<b>Opzet:</b> retrospectieve vergelijking in één Amerikaans academisch centrum (2006 tot 2016) van 17 patiënten met chemo-embolisatie (32 behandelingen) en 30 met radio-embolisatie (49 behandelingen) bij leverdominante levermetastasen van mammacarcinoom; mediane follow-up 9 maanden. <b>Resultaten:</b> bijwerkingen van elke graad bij 71% na chemo-embolisatie tegen 44% na radio-embolisatie (p=0,02); mediane totale overleving 4,6 tegen 12,9 maanden, niet significant (p=0,2349); het type behandeling was geen onafhankelijke prognostische factor. <b>Kanttekening:</b> klein, niet gerandomiseerd en zonder correctie voor verschillen; volgens de auteurs waren de achtergrondkenmerken vergelijkbaar.",
         201801, "Chang et al.", {"d": "retro", "n": 47, "mc": 0, "cmp": 1, "t": "C"}],
        ["Liver-dominant Breast Cancer Metastasis: A Comparative Outcomes Study of Chemoembolization Versus Radioembolization",
         "Anticancer Research · 2018", CHANG,
         "<b>Design:</b> retrospective comparison at one US academic centre (2006 to 2016) of 17 patients treated with chemoembolisation (32 treatments) and 30 with radioembolisation (49 treatments) for liver-dominant breast cancer metastases; median follow-up 9 months. <b>Results:</b> all-grade adverse events in 71% after chemoembolisation versus 44% after radioembolisation (p=0.02); median overall survival 4.6 versus 12.9 months, not significant (p=0.2349); treatment type was not an independent prognostic factor. <b>Caveat:</b> small, not randomised and without adjustment for differences; according to the authors, background variables were similar.",
         201801, "Chang et al.", {"d": "retro", "n": 47, "mc": 0, "cmp": 1, "t": "C"}],
    ),
    (
        ["Interventional oncological treatment of breast cancer liver metastasis (BCLM): single center long-term evaluation over 26 years using thermoablation techniques like LITT, MWA and TACE in a multimodal application",
         "International Journal of Hyperthermia · 2023", VOGL23,
         "<b>Opzet:</b> retrospectieve evaluatie in één centrum (Frankfurt) van lokale behandeling van levermetastasen van mammacarcinoom tussen 1993 en 2020, met laserablatie (LITT), microwave-ablatie (MWA) en chemo-embolisatie, alleen of gecombineerd. <b>Resultaten:</b> mediane overleving 2,2 jaar na LITT (212 patiënten), 2,1 jaar na LITT met chemo-embolisatie (215), 5,6 jaar na MWA (17) en 2,4 jaar na MWA met chemo-embolisatie (143). In een aparte groep van 549 patiënten met alleen chemo-embolisatie was de geschatte mediane overleving 0,8 jaar, met 1-, 3- en 5-jaarsoverleving van 37%, 8% en 4%. <b>Kanttekening:</b> de groepen verschillen naar ziektelast en tijdperk en zijn niet gecorrigeerd vergeleken; de MWA-groep telt 17 patiënten, wat de auteurs zelf als beperking noemen. De chemo-embolisatiecijfers van hetzelfde centrum liggen hier ver onder de 18,5 maanden uit de serie van 2010.",
         202301, "Vogl et al.", {"d": "retro", "n": 549, "mc": 0, "t": "B"}],
        ["Interventional oncological treatment of breast cancer liver metastasis (BCLM): single center long-term evaluation over 26 years using thermoablation techniques like LITT, MWA and TACE in a multimodal application",
         "International Journal of Hyperthermia · 2023", VOGL23,
         "<b>Design:</b> single-centre (Frankfurt) retrospective evaluation of local treatment of breast cancer liver metastases between 1993 and 2020, with laser ablation (LITT), microwave ablation (MWA) and chemoembolisation, alone or combined. <b>Results:</b> median survival 2.2 years after LITT (212 patients), 2.1 years after LITT with chemoembolisation (215), 5.6 years after MWA (17) and 2.4 years after MWA with chemoembolisation (143). In a separate group of 549 patients treated with chemoembolisation alone the estimated median survival was 0.8 years, with 1-, 3- and 5-year survival of 37%, 8% and 4%. <b>Caveat:</b> the groups differ in disease burden and era and were not compared with adjustment; the MWA group has 17 patients, which the authors themselves note as a limitation. The chemoembolisation figures from the same centre are far below the 18.5 months of the 2010 series.",
         202301, "Vogl et al.", {"d": "retro", "n": 549, "mc": 0, "t": "B"}],
    ),
    (
        ["Surgical treatment of breast cancer liver metastases - A study from the Danish Liver Cancer Group",
         "Surgical Oncology · 2026", DK,
         "<b>Opzet:</b> landelijk registeronderzoek in Denemarken (Danish Liver and Bile Duct Cancer Database) van 46 patiënten die tussen 2013 en 2023 werden beoordeeld voor leverresectie of thermale ablatie van levermetastasen van mammacarcinoom; 45 kregen een leverdirecte behandeling en 70% had gecontroleerde extrahepatische ziekte. <b>Resultaten:</b> mediane follow-up 31 maanden; mediane totale overleving 42 maanden met een 5-jaarsoverleving van 35% (95% BI 23 tot 53); mediane progressievrije overleving 17,7 maanden, na 5 jaar 10% (95% BI 4 tot 25); geen sterfte binnen 90 dagen. Bilobaire ziekte voorspelde een slechtere overleving (HR 3,07; p=0,017) en progressievrije overleving (HR 4,60; p<0,001); de overleving verschilde niet tussen resectie en ablatie. <b>Kanttekening:</b> klein en zonder controlegroep; genezing is zeldzaam: 4 van 14 patiënten met curatieve opzet waren aan het eind van de follow-up in leven en recidiefvrij.",
         202609, "Mikkelsen et al.", {"d": "retro", "n": 46, "mc": 1, "cmp": 0, "t": "C"}],
        ["Surgical treatment of breast cancer liver metastases - A study from the Danish Liver Cancer Group",
         "Surgical Oncology · 2026", DK,
         "<b>Design:</b> nationwide registry study in Denmark (Danish Liver and Bile Duct Cancer Database) of 46 patients evaluated between 2013 and 2023 for liver resection or thermal ablation of breast cancer liver metastases; 45 underwent liver-directed treatment and 70% had controlled extrahepatic disease. <b>Results:</b> median follow-up 31 months; median overall survival 42 months with 5-year survival of 35% (95% CI 23 to 53); median progression-free survival 17.7 months, 10% at 5 years (95% CI 4 to 25); no 90-day mortality. Bilobar disease predicted worse survival (HR 3.07; p=0.017) and progression-free survival (HR 4.60; p<0.001); survival did not differ between resection and ablation. <b>Caveat:</b> small and without a control group; cure is uncommon: 4 of 14 patients treated with curative intent were alive and recurrence-free at the end of follow-up.",
         202609, "Mikkelsen et al.", {"d": "retro", "n": 46, "mc": 1, "cmp": 0, "t": "C"}],
    ),
    (
        ["Locoregional Therapies for Primary and Metastatic Breast Cancer: AJR Expert Panel Narrative Review",
         "American Journal of Roentgenology · 2023", AJR,
         "<b>Opzet:</b> narratief overzicht door een expertpanel van het American Journal of Roentgenology over locoregionale behandeling van primair en gemetastaseerd mammacarcinoom. <b>Inhoud:</b> bij oligometastatische ziekte zijn er aanwijzingen dat behandeling van alle ziektelocaties een overlevingswinst kan geven; trans-arteriële behandelingen (chemo-embolisatie, chemoperfusie en radio-embolisatie) kunnen sommige patiënten met gevorderde levermetastasen helpen, zoals bij oligoprogressie in de lever of als systemische therapie niet wordt verdragen. Welke modaliteit het beste is, is onbekend; prospectieve studies zijn nodig voordat interventieoncologie in de richtlijnen van beroepsverenigingen kan worden opgenomen. <b>Betekenis:</b> evenwichtig startpunt over de plaats van IR bij mammacarcinoom, zonder eigen data.",
         202301, "Deipolyi et al.", {"d": "review", "t": "B"}],
        ["Locoregional Therapies for Primary and Metastatic Breast Cancer: AJR Expert Panel Narrative Review",
         "American Journal of Roentgenology · 2023", AJR,
         "<b>Design:</b> narrative review by an American Journal of Roentgenology expert panel on locoregional therapies for primary and metastatic breast cancer. <b>Content:</b> in oligometastatic disease there is emerging evidence that treating all disease sites may confer a survival advantage; transarterial therapies (chemoembolisation, chemoperfusion and radioembolisation) may help some patients with advanced liver metastases, such as those with hepatic oligoprogression or who cannot tolerate systemic therapy. The optimal modality is unknown; prospective studies are needed before interventional oncology can be included in societal guidelines. <b>Meaning:</b> a balanced starting point on the place of IR in breast cancer, without own data.",
         202301, "Deipolyi et al.", {"d": "review", "t": "B"}],
    ),
]
for rn, re_ in nieuw:
    bestaand = {norm(r[2]) for L in ('core', 'latest') for r in nl[L]}
    titels = {r[0].lower().rstrip('.') for L in ('core', 'latest') for r in nl[L]}
    if norm(rn[2]) not in bestaand and rn[0].lower().rstrip('.') not in titels:
        nl['latest'].append(rn)
        en['latest'].append(re_)


# ---------- 2. Literatuursamenvattingen: getallen die niet in het abstract staan ----------
def vervang_in_rij(lijst, url, oud, nieuw_):
    for r in lijst:
        if norm(r[2]) == norm(url):
            if oud in r[3]:
                r[3] = r[3].replace(oud, nieuw_)
                return True
            if nieuw_ in r[3]:
                return True
    print('NIET GEVONDEN in samenvatting:', url, oud[:60])
    return False


EICH = 'https://pubmed.ncbi.nlm.nih.gov/24055389/'
CIRT = 'https://link.springer.com/article/10.1007/s44343-026-00039-1'
SUN = 'https://doi.org/10.3389/fsurg.2021.751906'
ROU = 'https://link.springer.com/article/10.1007/s44343-025-00006-2'

# (taak 227e6b290c) Eichler: 7% en 44% waren afgeleid, niet letterlijk
vervang_in_rij(nl['core'], EICH, " patiënten, dus een objectieve respons van 7% en ziektecontrole van 44%;", " patiënten;")
vervang_in_rij(nl['core'], EICH, "(10,2 tegen 18,5 maanden overleving en 7% tegen 13% respons)", "(10,2 tegen 18,5 maanden overleving, en partiële respons bij 3 van 43 patiënten tegen 13%)")
vervang_in_rij(en['core'], EICH, " patients, giving an objective response of 7% and disease control of 44%;", " patients;")
vervang_in_rij(en['core'], EICH, "(10.2 versus 18.5 months survival and 7% versus 13% response)", "(10.2 versus 18.5 months survival, and partial response in 3 of 43 patients versus 13%)")

# (taak 42fe2d4a30) CIRT: progressievrije overleving mammagroep staat niet in het abstract
vervang_in_rij(nl['core'], CIRT, "; in de mammagroep was de mediane progressievrije overleving 5,3 maanden (95 procent BI 3,5 tot 7,4).", ".")
vervang_in_rij(en['core'], CIRT, "; in the breast group median progression-free survival was 5.3 months (95 percent CI 3.5 to 7.4).", ".")

# (taak 441c38919b) Sun: hazard ratio's en aantal patiënten staan niet in het abstract
SUN_NL = "<b>Opzet:</b> systematische review en meta-analyse van 9 retrospectieve studies met 13 cohorten (7 ongematchte en 6 gematchte) naar chirurgische behandeling toegevoegd aan systemische therapie bij geïsoleerde levermetastasen van mammacarcinoom; kwaliteit beoordeeld met de Newcastle-Ottawa-schaal en publicatiebias onderzocht. <b>Resultaten:</b> de chirurgische cohorten hadden een betere totale overleving dan de systemische cohorten in de gepoolde analyse van alle 9 studies, in de subgroep leverresectie en in de 6 gematchte cohorten. <b>Kanttekening:</b> alle studies zijn retrospectief en wie geopereerd wordt is sterk geselecteerd; de gepoolde hazard ratio's en het aantal patiënten staan niet in het abstract."
SUN_EN = "<b>Design:</b> systematic review and meta-analysis of 9 retrospective studies with 13 cohorts (7 unmatched and 6 matched) on adding surgical treatment to systemic therapy for isolated breast cancer liver metastases; quality assessed with the Newcastle-Ottawa scale and publication bias evaluated. <b>Results:</b> the surgical cohorts had better overall survival than the systemic cohorts in the pooled analysis of all 9 studies, in the liver resection subgroup and in the 6 matched cohorts. <b>Caveat:</b> all studies are retrospective and patients who undergo surgery are highly selected; the pooled hazard ratios and the number of patients are not given in the abstract."
for taal, tekst in ((nl, SUN_NL), (en, SUN_EN)):
    for r in taal['core']:
        if norm(r[2]) == norm(SUN):
            r[3] = tekst
            if isinstance(r[6], dict):
                r[6].pop('n', None)

# (taak 7604b1d11a) Rouientan: tweejaarsoverleving per groep en bijwerkingen staan niet in het abstract
vervang_in_rij(nl['latest'], ROU, "cohortstudie bij 59 patienten met levermetastasen", "cohortstudie bij patienten met levermetastasen")
vervang_in_rij(nl['latest'], ROU, " (p=0,330); de tweejaarsoverleving was 60,6 procent bij uitsluitend leverziekte tegenover 30,8 procent bij extrahepatische metastasen. Bijwerkingen traden op bij 54,2 procent (32 van 59), zonder behandelingsgerelateerde sterfte.", " (p=0,330).")
vervang_in_rij(nl['latest'], ROU, "in een retrospectief cohort van 59 patienten", "in een retrospectief cohort van 30 tegen 29 patienten")
vervang_in_rij(en['latest'], ROU, "cohort study in 59 patients with", "cohort study in patients with")
vervang_in_rij(en['latest'], ROU, " (p=0.330); two-year survival was 60.6 percent for liver-only disease versus 30.8 percent with extrahepatic metastases. Adverse events occurred in 54.2 percent (32 of 59), with no treatment-related deaths.", " (p=0.330).")
vervang_in_rij(en['latest'], ROU, "in a retrospective cohort of 59 patients", "in a retrospective cohort of 30 versus 29 patients")

# Lopende studie BOOMBOX: registratiedatum volgens data/bronnen/trials.json (laatste_update 2026-12-01)
vervang_in_rij(nl['ongoing'], 'https://clinicaltrials.gov/study/NCT06486454', "laatste registratie-update 6 november 2026", "laatste registratie-update 1 december 2026")
vervang_in_rij(en['ongoing'], 'https://clinicaltrials.gov/study/NCT06486454', "last registry update 6 November 2026", "last registry update 1 December 2026")


# ---------- 3. Tekstwijzigingen (4) ----------
def vervang_lijst(lst, oud, nieuw_):
    for i, s in enumerate(lst):
        if s == oud:
            lst[i] = nieuw_
            return True
        if s == nieuw_:
            return True
    print('NIET GEVONDEN:', oud[:80])
    return False


# (a) results[2]: grootste cohort intra-arterieel mitomycine-C erbij
vervang_lijst(nl['results'],
    "<b>Trans-arteriële chemotherapie</b>: mediane overleving 18,5 maanden in een niet-gerandomiseerde serie (208 patiënten; Vogl et al., Eur Radiol 2010), maar <b>10,2 maanden</b> in de prospectieve fase 2-studie van hetzelfde centrum (Eichler et al., Eur J Radiol 2013) en <b>7 maanden</b> in twee onafhankelijke centra (Maes et al., Breast Cancer Res Treat 2008; Tewes et al., J Cancer Res Clin Oncol 2017).",
    "<b>Trans-arteriële chemotherapie</b>: mediane overleving 18,5 maanden in een niet-gerandomiseerde serie (208 patiënten; Vogl et al., Eur Radiol 2010), maar <b>10,2 maanden</b> in de prospectieve fase 2-studie van hetzelfde centrum (Eichler et al., Eur J Radiol 2013) en <b>7 maanden</b> in twee onafhankelijke centra (Maes et al., Breast Cancer Res Treat 2008; Tewes et al., J Cancer Res Clin Oncol 2017); in het grootste cohort met intra-arterieel mitomycine-C <b>7,8 maanden</b> (176 patiënten; Aarts et al., Breast Cancer Res Treat 2019).")
vervang_lijst(en['results'],
    "<b>Transarterial chemotherapy</b>: median survival 18.5 months in a non-randomised series (208 patients; Vogl et al., Eur Radiol 2010), but <b>10.2 months</b> in the prospective phase 2 study from the same centre (Eichler et al., Eur J Radiol 2013) and <b>7 months</b> in two independent centres (Maes et al., Breast Cancer Res Treat 2008; Tewes et al., J Cancer Res Clin Oncol 2017).",
    "<b>Transarterial chemotherapy</b>: median survival 18.5 months in a non-randomised series (208 patients; Vogl et al., Eur Radiol 2010), but <b>10.2 months</b> in the prospective phase 2 study from the same centre (Eichler et al., Eur J Radiol 2013) and <b>7 months</b> in two independent centres (Maes et al., Breast Cancer Res Treat 2008; Tewes et al., J Cancer Res Clin Oncol 2017); in the largest cohort with intra-arterial mitomycin C <b>7.8 months</b> (176 patients; Aarts et al., Breast Cancer Res Treat 2019).")


def groep(taal, gid):
    for g in taal['res_groepen']:
        if g['id'] == gid:
            return g
    raise SystemExit('groep ontbreekt: ' + gid)


# (b) res_groepen tace: Frankfurtse update (549 patiënten) en Aarts 2019 in de regels
for taal, m1, oud1, nieuw1, m3, g3, b3 in (
    (nl, "Mediane overleving, niet-gerandomiseerde serie",
     "208 patiënten, één centrum; 13,3 maanden met mitomycine-C alleen (Vogl et al., Eur Radiol 2010)",
     "208 patiënten, één centrum; 13,3 maanden met mitomycine-C alleen (Vogl et al., Eur Radiol 2010); in de update van hetzelfde centrum 0,8 jaar bij 549 patiënten met alleen chemo-embolisatie (Vogl et al., Int J Hyperthermia 2023)",
     "Mediane overleving, onafhankelijke centra", "7 tot 7,8 maanden",
     "7 maanden bij 30 en 70 patiënten (Maes et al., Breast Cancer Res Treat 2008; Tewes et al., J Cancer Res Clin Oncol 2017); 7,8 maanden bij 176 patiënten (Aarts et al., Breast Cancer Res Treat 2019)"),
    (en, "Median survival, non-randomised series",
     "208 patients, one centre; 13.3 months with mitomycin C alone (Vogl et al., Eur Radiol 2010)",
     "208 patients, one centre; 13.3 months with mitomycin C alone (Vogl et al., Eur Radiol 2010); in the same centre's update 0.8 years in 549 patients with chemoembolisation alone (Vogl et al., Int J Hyperthermia 2023)",
     "Median survival, independent centres", "7 to 7.8 months",
     "7 months in 30 and 70 patients (Maes et al., Breast Cancer Res Treat 2008; Tewes et al., J Cancer Res Clin Oncol 2017); 7.8 months in 176 patients (Aarts et al., Breast Cancer Res Treat 2019)"),
):
    g = groep(taal, 'tace')
    for r in g['regels']:
        if r['m'] == m1 and r['b'] == oud1:
            r['b'] = nieuw1
        if r['m'] == m3:
            r['g'] = g3
            r['b'] = b3

# (c) vergelijking chirurgie+systemisch|systemisch: Sadot et al. (ongunstig) erbij
P1 = 'chirurgie+systemisch|systemisch'
nl['vgl_sam'][P1] = "Een meta-analyse van 9 retrospectieve studies vond een betere overleving wanneer chirurgie aan systemische therapie werd toegevoegd, ook in gematchte cohorten (Sun et al., Front Surg 2021). Een case-controlstudie vond na resectie en/of ablatie geen verschil: mediaan 50 tegen 45 maanden (Sadot et al., Ann Surg 2016). Gerandomiseerde gegevens ontbreken en geopereerde patiënten zijn sterk geselecteerd."
en['vgl_sam'][P1] = "A meta-analysis of 9 retrospective studies found better survival when surgery was added to systemic therapy, also in matched cohorts (Sun et al., Front Surg 2021). A case-control study found no difference after resection and/or ablation: median 50 versus 45 months (Sadot et al., Ann Surg 2016). Randomised data are lacking and operated patients are highly selected."
groep(nl, 'beperkt')['vgl_sam'][P1] = {
    "k": "Een meta-analyse van retrospectieve studies wijst op een betere overleving wanneer chirurgie aan systemische therapie wordt toegevoegd; een case-controlstudie vond geen verschil.",
    "o": "Betere totale overleving in alle studies samen, in de subgroep leverresectie en in de gematchte cohorten (Sun et al., Front Surg 2021); na resectie en/of ablatie mediaan 50 tegen 45 maanden, 5-jaarsoverleving 38% tegen 39% (Sadot et al., Ann Surg 2016).",
    "n": "Meta-analyse van 9 retrospectieve studies en één case-controlstudie (69 tegen 98 patiënten); wie geopereerd wordt, is sterk geselecteerd."}
groep(en, 'beperkt')['vgl_sam'][P1] = {
    "k": "A meta-analysis of retrospective studies points to better survival when surgery is added to systemic therapy; a case-control study found no difference.",
    "o": "Better overall survival across all studies, in the liver resection subgroup and in the matched cohorts (Sun et al., Front Surg 2021); after resection and/or ablation median 50 versus 45 months, 5-year survival 38% versus 39% (Sadot et al., Ann Surg 2016).",
    "n": "Meta-analysis of 9 retrospective studies and one case-control study (69 versus 98 patients); patients who undergo surgery are highly selected."}
nl['vgl_res'][norm(SADOT)] = "Geen overlevingsverschil na resectie en/of ablatie tegen medicamenteuze behandeling: mediaan 50 tegen 45 maanden, 5-jaarsoverleving 38% tegen 39%; de chirurgische groep had een lagere tumorlast."
en['vgl_res'][norm(SADOT)] = "No survival difference after resection and/or ablation versus medical therapy: median 50 versus 45 months, 5-year survival 38% versus 39%; the surgical group had a lower tumour burden."
nl['vgl_pop'][norm(SADOT)] = 'beperkt'
en['vgl_pop'][norm(SADOT)] = 'beperkt'

# (d) vergelijking tare|tace: Chang et al. erbij
P2 = 'tare|tace'
nl['vgl_sam'][P2] = "In Amerikaanse dossiers was de mediane overleving 36 maanden na radio-embolisatie tegen 25 maanden na chemo-embolisatie (p=0,04), met meer bijwerkingen na chemo-embolisatie (J Clin Interv Radiol ISVIR 2025). Een kleinere studie vond 12,9 tegen 4,6 maanden (p=0,2349) en bijwerkingen bij 44% tegen 71% (p=0,02) (Chang et al., Anticancer Res 2018). Beide zijn retrospectief, zonder gegevens over tumorlast."
en['vgl_sam'][P2] = "In US health records, median survival was 36 months after radioembolisation versus 25 months after chemoembolisation (p=0.04), with more adverse events after chemoembolisation (J Clin Interv Radiol ISVIR 2025). A smaller study found 12.9 versus 4.6 months (p=0.2349) and adverse events in 44% versus 71% (p=0.02) (Chang et al., Anticancer Res 2018). Both are retrospective, without data on tumour burden."
groep(nl, 'tare')['vgl_sam'][P2] = {
    "k": "Langere overleving en minder bijwerkingen na radio-embolisatie dan na chemo-embolisatie in twee retrospectieve studies; het overlevingsverschil was alleen in de grootste significant.",
    "o": "Mediaan 36 tegen 25 maanden (p=0,04) (J Clin Interv Radiol ISVIR 2025); 12,9 tegen 4,6 maanden (p=0,2349) (Chang et al., Anticancer Res 2018).",
    "b": "<span class=\"irplus\">Minder leverenzymstijging en bijwerkingen na radio-embolisatie</span> (J Clin Interv Radiol ISVIR 2025); bijwerkingen van elke graad 44% tegen 71% (p=0,02) (Chang et al., Anticancer Res 2018).",
    "n": "Twee retrospectieve studies (334 tegen 84 en 30 tegen 17 patiënten); tumorlast en de reden voor de keuze zijn niet bekend."}
groep(en, 'tare')['vgl_sam'][P2] = {
    "k": "Longer survival and fewer adverse events after radioembolisation than after chemoembolisation in two retrospective studies; the survival difference was significant only in the larger one.",
    "o": "Median 36 versus 25 months (p=0.04) (J Clin Interv Radiol ISVIR 2025); 12.9 versus 4.6 months (p=0.2349) (Chang et al., Anticancer Res 2018).",
    "b": "<span class=\"irplus\">Less liver enzyme elevation and fewer adverse events after radioembolisation</span> (J Clin Interv Radiol ISVIR 2025); all-grade adverse events 44% versus 71% (p=0.02) (Chang et al., Anticancer Res 2018).",
    "n": "Two retrospective studies (334 versus 84 and 30 versus 17 patients); tumour burden and the reason for the choice are unknown."}
nl['vgl_res'][norm(CHANG)] = "Mediane overleving 12,9 tegen 4,6 maanden na radio-embolisatie tegen chemo-embolisatie (p=0,2349, niet significant); bijwerkingen van elke graad <span class=\"irplus\">44% tegen 71%</span> (p=0,02)."
en['vgl_res'][norm(CHANG)] = "Median survival 12.9 versus 4.6 months after radioembolisation versus chemoembolisation (p=0.2349, not significant); all-grade adverse events <span class=\"irplus\">44% versus 71%</span> (p=0.02)."
nl['vgl_pop'][norm(CHANG)] = 'tare'
en['vgl_pop'][norm(CHANG)] = 'tare'

d['bijgewerkt'] = DATUM
schrijf('content.json', d)

# ---------- 4. gezien.json ----------
G = laad('pipeline/gezien.json')
al = {(x.get('doi') or '').lower() for x in G if x.get('doi')}


def gz(doi, titel, besluit, reden, bron='archief', kaart=K, pmid=None):
    if doi.lower() in al:
        return
    e = {"doi": doi, "titel": titel, "datum": DATUM, "kaart": kaart, "besluit": besluit, "reden": reden, "bron": bron}
    if pmid:
        e["pmid"] = pmid
    G.append(e)
    al.add(doi.lower())


BLIST = [
    (1, '10.3390/jcm15114045', '42278907', 'Local Ablative Therapy in Breast Cancer Liver Metastases: Survival Outcomes and Prognostic Factors-A Single-Center Retrospective Study.'),
    (2, '10.3390/cancers18132026', '42449572', 'Microwave Ablation for the Treatment of Non-Colorectal Cancer Liver Metastasis.'),
    (3, '10.3390/cancers18121997', '42352529', 'Thermal Ablation of Breast Cancer Liver Metastases Is Associated with Durable Local Control and Chemotherapy-Free Intervals in Selected Patients.'),
    (4, '10.3390/cancers18050822', '41827756', 'From Feasibility to Individualization: Surgery for Breast Cancer Liver and Lung Metastases.'),
    (5, '10.1002/mp.70530', '42535474', 'Knowledge-distilled diffusion models for improving cone-beam CT image quality with meta-learning under imbalanced data.'),
    (6, '10.1148/ryai.240370', '40136025', 'Pseudo-Contrast-enhanced US via Enhanced Generative Adversarial Networks for Evaluating Tumor Ablation Efficacy.'),
    (7, '10.1038/s41598-025-23565-z', '41238571', 'Comparative analysis of solvent and advanced extraction techniques for optimizing phytochemical yield and bioactivity of Matthiola ovatifolia (Boiss.) Aerial parts.'),
    (8, '10.1016/j.jvir.2025.08.045', '40939652', 'Tumor-Absorbed Dose, Metabolic Response, and Survival after Yttrium-90 Radioembolization in Patients with Breast Cancer Liver Metastases.'),
    (9, '10.1016/j.jvir.2024.12.162', None, 'Abstract No. 123 Chemoembolization versus Radioembolization for Breast Cancer Liver Metastasis: Retrospective Multi-institution Observational Study'),
    (10, '10.3390/cancers16132409', '39001471', 'Ablation of Small Liver Metastases Presenting as Foci of Diffusion Restriction on MRI-Results from the Prospective Minimally Invasive Thermal Ablation (MITA) Study.'),
    (11, '10.1080/02656736.2023.2200582', '37121606', 'Interventional oncological treatment of breast cancer liver metastasis (BCLM): single center long-term evaluation over 26 years using thermoablation techniques like LITT, MWA and TACE in a multimodal application.'),
    (12, '10.2214/ajr.23.29454', '37377360', 'Locoregional Therapies for Primary and Metastatic Breast Cancer: AJR Expert Panel Narrative Review.'),
    (13, '10.1148/radiol.220158', '35972356', 'Prospective Evaluation of Immune Activation Associated with Response to Radioembolization Assessed with PET/CT in Women with Breast Cancer Liver Metastasis.'),
    (14, '10.5152/dir.2022.20911', '35748208', 'Interventional oncology procedures for breast cancer metastatic disease: current role and clinical applications.'),
    (15, '10.1016/j.breast.2022.12.035', '36709639', 'Systemic treatment with or without ablative therapies in oligometastatic breast cancer: A single institution analysis of patient outcomes.'),
    (16, '10.1016/j.ijbiomac.2021.12.030', '34923000', 'The anticancer activity of doxorubicin-loaded levan-functionalized gold nanoparticles synthesized by laser ablation.'),
    (17, '10.1016/j.adro.2021.100838', '35071835', 'Transarterial Yttrium-90 Glass Microsphere Radioembolization of Chemotherapy-Refractory Breast Cancer Liver Metastases: Results of a Single Institution Retrospective Study.'),
    (18, '10.1007/s00270-020-02612-4', '32808201', 'Intra-hepatic Abscopal Effect Following Radioembolization of Hepatic Metastases.'),
    (19, '10.1002/cam4.3117', '32396284', 'The role of surgical intervention for isolated breast cancer liver metastasis: Results of case-control study with comparison to medical treatment.'),
    (20, '10.2478/raon-2020-0002', '31967966', 'Sequential intra-arterial infusion of 90Y-resin microspheres and mitomycin C in chemo refractory liver metastatic breast cancer patients: a single centre pilot study.'),
    (21, '10.1097/mnm.0000000000001345', None, 'Yttrium-90 dosimetry and implications on tumour response and survival after radioembolisation of chemo-refractory hepatic metastases from breast cancer'),
    (22, '10.1186/s12889-018-6350-4', '30606132', 'A pilot study to evaluate home-based screening for the common non-communicable diseases by a dedicated cadre of community health workers in a rural setting in India.'),
    (23, '10.1016/j.ejso.2019.10.016', '31677938', 'Extended time interval between diagnosis and surgery does not improve the outcome in patients operated for resection or ablation of breast cancer liver metastases.'),
    (24, '10.1007/s10549-019-05254-4', '31065871', 'Intra-arterial Mitomycin C infusion in a large cohort of advanced liver metastatic breast cancer patients: safety, efficacy and factors influencing survival.'),
    (25, '10.21873/anticanres.12563', '29715141', 'Liver-dominant Breast Cancer Metastasis: A Comparative Outcomes Study of Chemoembolization Versus Radioembolization.'),
    (26, '10.1097/aog.0000000000002166', '28796675', 'Long-term Follow-up After Endometrial Ablation in Finland: Cancer Risks and Later Hysterectomies.'),
    (27, '10.1177/0300060517704141', '28425822', 'Association of hepatic vein Lipiodol tram-track sign during transcatheter arterial chemoembolization with perioperative death.'),
    (28, '10.1016/j.lfs.2017.06.017', '28642073', 'Synthesis of biogenic Ag@Pd Core-shell nanoparticles having anti-cancer/anti-microbial functions.'),
    (29, '10.1016/j.jvir.2017.09.027', '29273283', 'Stereotactic Radiofrequency Ablation for Breast Cancer Liver Metastases.'),
    (30, '10.1016/j.ijsu.2017.06.049', '28645556', 'Breast cancer liver metastases in a UK tertiary centre: Outcomes following referral to tumour board meeting.'),
    (31, '10.1097/sla.0000000000001371', '26445472', 'Hepatic Resection or Ablation for Isolated Breast Cancer Liver Metastasis: A Case-control Study With Comparison to Medically Treated Patients.'),
    (32, '10.1007/s00270-016-1465-4', '27646519', 'Doxorubicin-Loaded 70-150 μm Microspheres for Liver-Dominant Metastatic Breast Cancer: Results and Outcomes of a Pilot Study.'),
    (33, '10.1097/md.0000000000003275', '27057887', 'Evaluation of a Simplified Intravoxel Incoherent Motion (IVIM) Analysis of Diffusion-Weighted Imaging for Prediction of Tumor Size Changes and Imaging Response in Breast Cancer Liver Metastases Undergoing Radioembolization: A Retrospective Single Center Analysis.'),
    (34, '10.1016/j.jvir.2016.04.018', '27402526', 'Intravoxel Incoherent Motion Diffusion-Weighted MR Imaging for Prediction of Early Arterial Blood Flow Stasis in Radioembolization of Breast Cancer Liver Metastases.'),
    (35, '10.1007/s00330-015-4076-6', '26560720', 'Incidence and risk factors of early arterial blood flow stasis during first radioembolization of primary and secondary liver malignancy using resin microspheres: an initial single-center analysis.'),
    (36, '10.1007/s11547-014-0489-6', '25572543', 'Clinical outcome of percutaneous RF-ablation of non-operable patients with liver metastasis from breast cancer.'),
    (37, '10.1016/j.jvir.2014.07.007', '25156827', 'Yttrium-90 radioembolization stops progression of targeted breast cancer liver metastases after failed chemotherapy.'),
    (38, '10.1016/j.jvir.2013.12.312', None, 'When all else fails: prospective evaluation of transarterial chemoembolization using doxorubicin eluting beads for the treatment of chemorefractory liver metastases from breast cancer'),
    (39, '10.3109/02656736.2013.845801', '24219799', 'Comparison of magnetic nanoparticle and microwave hyperthermia cancer treatment methodology and treatment effect in a rodent breast cancer model.'),
    (40, '10.1016/j.ejrad.2013.08.046', '24055389', 'Transarterial chemoembolisation (TACE) with gemcitabine: phase II study in patients with liver metastases of breast cancer.'),
    (41, '10.1200/jco.2013.31.15_suppl.e12017', None, 'Hepatic trans-arterial chemoembolization (TACE) in metastatic breast cancer.'),
    (42, '10.2967/jnumed.111.096230', '22331219', '18F-FDG PET/CT predicts survival after radioembolization of hepatic metastases from breast cancer.'),
    (43, '10.1016/j.ejso.2012.08.006', '22947631', 'Long-term outcome of breast cancer patients treated with radiofrequency ablation.'),
    (44, '10.1055/s-0032-1305102', '22760404', '[Hepatitis B reactivation following immunosuppressive therapy and screening adherence: a neglected problem?].'),
    (45, '10.1007/s00249-011-0679-2', '21312033', 'Synthesis, conformational analysis and biological properties of a dicarba derivative of the antimicrobial peptide, brevinin-1BYa.'),
    (46, '10.1155/2010/251621', '22312487', 'Transcatheter arterial chemoembolization is a feasible palliative locoregional therapy for breast cancer liver metastases.'),
    (47, '10.1007/s00270-009-9681-9', '19688366', 'Radiofrequency ablation of liver metastases-software-assisted evaluation of the ablation zone in MDCT: tumor-free follow-up versus local recurrent disease.'),
    (48, '10.1148/radiol.2512080905', '19304918', 'Small breast cancers: in vivo percutaneous US-guided radiofrequency ablation with dedicated cool-tip radiofrequency system.'),
    (49, '10.1007/s12282-009-0181-1', '19943129', 'Radiofrequency ablation of breast cancer: a comparative study of two needle designs.'),
    (50, '10.1016/j.breast.2009.09.005', '19800233', 'Ovarian ablation by radiation therapy: is it still an option for the ablation of ovarian function in endocrine responsive premenopausal breast cancer patients?'),
    (51, '10.1148/radiol.2533081968', '19709994', 'Breast cancer liver metastases: US-guided percutaneous radiofrequency ablation--intermediate and long-term survival rates.'),
    (52, '10.1055/s-0028-1102996', '21326582', 'Radiofrequency ablation as a treatment strategy for liver metastases from breast cancer.'),
    (53, '10.1016/j.jvir.2008.07.009', '18755600', 'Salvage radioembolization of liver-dominant metastases with a resin-based microsphere: initial outcomes.'),
    (54, '10.1016/j.jvir.2007.02.019', '17494843', '90Y radioembolization of metastatic breast cancer to the liver: toxicity, imaging response, survival.'),
    (55, '10.1016/j.jvir.2006.10.014', '17296706', 'Radiofrequency ablation of liver metastases from breast cancer: results in 14 patients.'),
    (56, '10.1016/j.jvir.2007.04.025', '17675611', 'Assessment of metastatic breast cancer response to chemoembolization with contrast agent enhanced and diffusion-weighted MR imaging.'),
    (57, '10.1016/j.ygyno.2006.08.049', '17070572', 'Radiofrequency ablation for minimally invasive treatment of breast carcinoma. A pilot study in elderly inoperable patients.'),
    (58, '10.1055/s-2005-858789', '16435249', '[Radiation dose of the radiologist and the assistant in transarterial hepatic chemoembolization--comparison with the dose limits].'),
    (59, '10.1148/radiology.220.1.r01jl01145', '11425987', 'Percutaneous radio-frequency ablation of liver metastases from breast cancer: initial experience in 24 patients.'),
]

GA, AF, OP = 'gezien_archief', 'afgewezen', 'opgenomen'
BESLUIT = {
    1: (GA, 'eencentrum, 20 patiënten met MWA en/of TACE; te klein naast Ahmed 2026 en Zou 2025 op de pagina', K),
    2: (GA, 'MWA bij niet-colorectale levermetastasen (138, acht histologieën); 5-jaarsoverleving mammagroep 44,7% zonder groepsgrootte in het abstract', K),
    3: (AF, 'dubbel: staat al op de pagina als mdpi.com/2072-6694/18/12/1997 (Ahmed et al., Cancers 2026)', K),
    4: (AF, 'zwak bewijs: narratieve review chirurgie bij lever- en longmetastasen', K),
    5: (AF, 'buiten IR: beeldreconstructie bij radiotherapie', None),
    6: (AF, 'buiten kaart: beeldvorming na ablatie, vooral schildklier', None),
    7: (AF, 'geen oncologie IR: plantenextract in vitro', None),
    8: (GA, 'TARE bij 26 patiënten, dosis en respons; mediane OS 6,1 mnd; klein, meta-analyses en CIRT op de pagina', K),
    9: (AF, 'congresabstract zonder abstracttekst', K),
    10: (AF, 'buiten kaart: gemengde kleine levermetastasen, 15 patiënten, 8% mammacarcinoom', K),
    11: (OP, 'grootste Frankfurtse serie (1993 tot 2020): TACE alleen 549 patiënten, mediane OS 0,8 jaar; groepen ongecorrigeerd, MWA 17 patiënten; latest en res_groepen tace', K),
    12: (OP, 'AJR-expertpanel, narratief overzicht locoregionale behandeling bij mammacarcinoom; latest als overzicht (review); referenties niet nagelopen (OpenAlex niet geprobeerd na eerdere 403)', K),
    13: (GA, 'translationeel immuunonderzoek na TARE bij 20 patiënten; geen klinische uitkomst voor de pagina', K),
    14: (GA, 'narratief overzicht zonder eigen data; AJR-expertpanel gekozen als overzicht', K),
    15: (GA, 'oligometastatisch mammacarcinoom, lokale behandeling vooral radiotherapie en chirurgie, niet leverspecifiek', K),
    16: (AF, 'diermodel of preklinisch (in vitro)', None),
    17: (GA, 'TARE met glasmicrosferen bij 31 patiënten, mediane OS 13 mnd; valt binnen de meta-analyses op de pagina', K),
    18: (AF, 'zwak bewijs: abscopaal effect bij één patiënt met mammacarcinoom', None),
    19: (GA, 'chirurgie (resectie of RFA) tegen geen bij geïsoleerde levermetastasen (95 tegen 53): PFS 11,17 tegen 10,10 mnd (p=0,092), niet gecorrigeerd; Sadot 2016 en Sun 2021 op de pagina dekken de vraag', K),
    20: (GA, 'pilot 16 patiënten SIRT gevolgd door mitomycine-C, alleen veiligheid', K),
    21: (GA, 'dosimetrie bij 20 patiënten, respons en OS; klein', K),
    22: (AF, 'geen oncologie IR: screening in de eerste lijn', None),
    23: (GA, 'chirurgische serie (72) over timing van leverchirurgie; geen IR-vergelijking', K),
    24: (OP, 'grootste cohort intra-arterieel mitomycine-C (176): mediane OS 7,8 mnd, graad 3 tot 4 bij 17,5%; latest, results en res_groepen tace', K),
    25: (OP, 'directe vergelijking TACE (17) tegen TARE (30): OS 4,6 tegen 12,9 mnd (p=0,2349), bijwerkingen 71% tegen 44% (p=0,02); ongecorrigeerd; latest en vgl tare|tace', K),
    26: (AF, 'buiten kaart: endometriumablatie', None),
    27: (AF, 'buiten kaart: complicatieteken bij TACE, gemengde levertumoren', None),
    28: (AF, 'diermodel of preklinisch (nanodeeltjes)', None),
    29: (AF, 'dubbel: eerdere serie stereotactische RFA uit Innsbruck (26 patiënten), opgevolgd door Schullian et al. 2021 (42 patiënten, 2003 tot 2019) op de pagina', K),
    30: (GA, 'ongecorrigeerde vergelijking resectie (23), RFA (11) en chemotherapie (27); te klein voor een vergelijkingsblok', K),
    31: (OP, 'case-controlstudie resectie en/of ablatie (69) tegen medicamenteus (98): geen OS-verschil (50 tegen 45 mnd); ongunstig tegenwicht; latest en vgl chirurgie+systemisch', K),
    32: (GA, 'prospectieve pilot DEB-TACE bij 23 patiënten, mediane OS 17 mnd; klein, binnen de spreiding van Aarts 2021', K),
    33: (AF, 'buiten kaart: beeldvorming (IVIM) zonder klinische uitkomst', K),
    34: (AF, 'buiten kaart: beeldvorming (IVIM) als voorspeller van stase', K),
    35: (AF, 'buiten kaart: techniek radio-embolisatie bij gemengde tumoren', None),
    36: (GA, 'RFA bij 32 patiënten (Kopenhagen), mediane OS 33,5 mnd; Ahmed 2026 en Schullian 2021 groter en recenter', K),
    37: (GA, 'TARE bij 75 patiënten, mediane OS 6,6 mnd, 30-dagenmortaliteit 4%; meta-analyses en CIRT op de pagina', K),
    38: (AF, 'congresabstract zonder abstracttekst', K),
    39: (AF, 'diermodel (muis)', None),
    40: (AF, 'dubbel: staat al op de pagina als pubmed.ncbi.nlm.nih.gov/24055389 (Eichler et al. 2013)', K),
    41: (AF, 'congresabstract, 14 patiënten', K),
    42: (GA, 'PET-respons na SIRT bij 58 patiënten, mediane OS 47 weken; prognostisch, Fendler 2016 op de pagina', K),
    43: (AF, 'buiten kaart: ablatie van primair mammacarcinoom', None),
    44: (AF, 'geen oncologie IR: hepatitis B-screening', None),
    45: (AF, 'diermodel of preklinisch (peptide)', None),
    46: (AF, 'zwak bewijs: 10 patiënten', K),
    47: (AF, 'buiten kaart: beeldanalyse na RFA', None),
    48: (AF, 'buiten kaart: ablatie van primair mammacarcinoom', None),
    49: (AF, 'buiten kaart: ablatie van primair mammacarcinoom', None),
    50: (AF, 'buiten IR: ovariële suppressie met radiotherapie', None),
    51: (GA, 'RFA bij 52 patiënten (2009), mediane OS 29,9 mnd na ablatie, lokale progressie 25%; historisch, Ahmed 2026 en Schullian 2021 dekken dit met recentere techniek', K),
    52: (AF, 'zwak bewijs: narratieve review', K),
    53: (AF, 'buiten kaart: gemengde tumoren, 7 met mammacarcinoom', None),
    54: (GA, 'fase 2 TARE bij 27 patiënten (2007); historisch, meta-analyses op de pagina', K),
    55: (GA, 'RFA bij 14 patiënten (2007); klein en historisch', K),
    56: (AF, 'buiten kaart: beeldvorming responsmeting, 14 patiënten', K),
    57: (AF, 'buiten kaart: ablatie van primair mammacarcinoom', None),
    58: (AF, 'buiten kaart: stralingsdosis personeel', None),
    59: (GA, 'RFA bij 24 patiënten (2001); historisch', K),
}
for i, doi, pmid, titel in BLIST:
    b, r, kaart = BESLUIT[i]
    gz(doi, titel, b, r, bron='archief', kaart=kaart, pmid=pmid)

# nieuw.json en kandidaten
gz('10.1016/j.suronc.2026.102569', 'Surgical treatment of breast cancer liver metastases - A study from the Danish Liver Cancer Group.', OP, 'landelijk Deens register, 46 patiënten resectie of ablatie: mediane OS 42 mnd, geen verschil resectie tegen ablatie; klein, zonder controlegroep; latest', bron='nieuw', pmid='42767104')
gz('10.1016/j.jvir.2026.108819', 'Impact of Genetic Mutations on Response and Time to Progression after Radioembolization of Breast Cancer Liver Metastases', GA, 'retrospectief 110 patiënten, exploratieve genetische subgroepen zonder correctie voor meervoudig toetsen; mediane OS 32,8 mnd ver boven andere series', bron='nieuw', pmid='42025916')
gz('10.4103/jcrt.jcrt_707_25', 'Advancements in selective internal radiotherapy: Efficacy, safety, and future directions.', AF, 'zwak bewijs: narratief overzicht SIRT, vooral HCC en cholangiocarcinoom', bron='nieuw', pmid='42241154')
gz('10.1038/s41467-026-69060-5', 'Paclitaxel drives TREM2+ macrophage expansion underlying its inferior therapeutic efficacy compared to Nab-paclitaxel.', AF, 'buiten IR: systemische therapie en diermodel', bron='nieuw', kaart=None, pmid='41629331')
gz('10.1007/s40199-026-00602-4', 'Engineering microspheres for breast cancer: integrating tumor modeling, diagnostics, and targeted treatment.', AF, 'zwak bewijs: narratief overzicht, vooral preklinisch', bron='nieuw', kaart=None, pmid='42071161')
gz('10.1016/j.jvir.2026.108482', 'Abstract No. 574 Efficacy of Radiation Segmentectomy for Treatment of Breast Cancer Liver Metastases', AF, 'congresabstract zonder abstracttekst', bron='nieuw')
gz('10.3389/fonc.2026.1804977', 'Progression-free survival exceeding four years after transarterial embolization for liver metastases from triple-negative breast cancer: a case report', AF, 'case report', bron='nieuw')
gz('10.1016/j.jvir.2008.01.009', 'Radioembolization in Patients with Hepatic Metastases from Breast Cancer', 'wacht_op_index', 'abstract ontbreekt', bron='kandidaten')
gz('10.1016/j.ijrobp.2007.03.056', 'Use of Yttrium-90 Microspheres in the Treatment of Unresectable Hepatic Metastases From Breast Cancer', 'wacht_op_index', 'abstract ontbreekt', bron='kandidaten')
schrijf('pipeline/gezien.json', G)

# ---------- 5. taken-afgehandeld.json ----------
TA = laad('pipeline/taken-afgehandeld.json')
klaar = {x['id'] for x in TA}
for i, r in [
    ('814a2a1f84', "10,7 komt niet uit Liu et al. (Front Oncol 2022) maar uit het CIRT-register (Arnold et al., CVIR Oncology 2026, 10.1007/s44343-026-00039-1), abstract in data/bronnen/abstracts.json: 'Median overall survival (OS) was 33.3 (22.4-NA), 10.7 (7.7–16.3) ... for the NET, breast cancer ...'. De regel noemt beide bronnen."),
    ('1757bcca53', "10,2 komt uit Eichler et al. (Eur J Radiol 2013, PMID 24055389), abstract in data/bronnen/abstracts.json onder pmid:24055389: 'The resulting estimate of the total survival rate amounts to a median of 10.2 months'. De taak koppelde het getal aan Maes et al."),
    ('13408db620', "'10% of minder' komt uit Fendler et al. (J Nucl Med 2016, PMID 26742710), abstract in data/archief/screening/2016.json: 'A toxicity grade of 3 or more ... occurred in 10% or less of patients. Two patients eventually died from radioembolization-induced liver disease.' De taak koppelde het getal aan Maes et al."),
    ('227e6b290c', "43 staat uitgeschreven ('Forty-three patients were enrolled'); 13, 18,5 en 208 staan in het abstract van Vogl et al. (Eur Radiol 2010, 10.1007/s00330-009-1525-0) waarmee de samenvatting vergelijkt; de afgeleide percentages 7% en 44% zijn uit de samenvatting gehaald (nu 3 van 43)."),
    ('42fe2d4a30', "Progressievrije overleving 5,3 maanden (3,5 tot 7,4) staat niet in het abstract; volledige tekst (Springer) niet op te halen in deze ronde, dus de zin is uit de samenvatting gehaald (nl en en). 95 hoorde bij dat interval."),
    ('441c38919b', "Gepoolde HR's (0,50; 0,42 tot 0,60; 0,49; 0,46) en circa 7778 patiënten staan niet in het abstract; volledige tekst (Frontiers) niet op te halen in deze ronde. Samenvatting herschreven naar het abstract (9 studies, 13 cohorten, 6 gematcht) en n uit het bewijskrachtveld gehaald; een volgende ronde kan HR's en n uit de volledige tekst terugzetten."),
    ('7604b1d11a', "Tweejaarsoverleving 60,6% tegen 30,8% en bijwerkingen 54,2% (32 van 59) staan niet in het abstract; volledige tekst (Springer) niet op te halen. Die zinnen zijn uit de samenvatting gehaald; 59 is vervangen door de letterlijke groepsgroottes 30 en 29."),
    ('276d4498eb', "Geen nieuwe publicatie: 10.3390/cancers18121997 is dezelfde publicatie als mdpi.com/2072-6694/18/12/1997 (Ahmed et al., Cancers 2026) in core; in gezien.json als dubbel."),
    ('d26082b9fa', "13 en 15 komen niet uit Tapping et al. maar uit Soliman et al. (Clin Radiol 2022, PMID 35550302), abstract in data/bronnen/abstracts.json: 'successful in 13/15 (86.6%) attempts'. De regel noemt beide bronnen; 90% (18 of 20) en 100% (70 of 70) staan in het abstract van Tapping et al. (PMID 24698196)."),
    ('6be30c4aec', "p=0,012, p=0,023 en p=0,032 staan letterlijk in het abstract van Tapping et al. (PMID 24698196) als 'P = .012', 'P = .023' en 'P = .032' (de controle mist ze door de notatie zonder voorloopnul); 8,2% komt uit Alago et al. (AJR 2008, PMID 18941097): 'Delayed complications ... were seen in four patients (8.2%)'."),
]:
    if i not in klaar:
        TA.append({"id": i, "datum": DATUM, "reden": r})
schrijf('pipeline/taken-afgehandeld.json', TA)

# ---------- 6. populatie-correcties.json ----------
P = laad('pipeline/populatie-correcties.json')
door = 'ronde ' + DATUM
for u, v in [
    ('mdpi.com/2072-6694/18/12/1997', {"gmed": 1.9, "bewijs": ["median tumor size 19 mm, interquartile range [IQR] 13-27 mm"]}),
    ('jnm.snmjournals.org/content/57/4/517', {"geen": True}),
    (norm(AARTS), {"geen": True}),
    (norm(SADOT), {"geen": True}),
    (norm(CHANG), {"geen": True}),
    (norm(VOGL23), {"geen": True}),
    (norm(DK), {"geen": True}),
    (norm(AJR), {"geen": True}),
]:
    if u not in P['pubs']:
        v = dict(v)
        v['door'] = door
        P['pubs'][u] = v
schrijf('pipeline/populatie-correcties.json', P)

# ---------- 7. vergelijkingen-correcties.json ----------
V = laad('pipeline/vergelijkingen-correcties.json')
for u, v in [
    (norm(SADOT), {"vs": ["chirurgie+systemisch", "systemisch"], "reden": "resectie en/of ablatie naast systemische therapie tegenover alleen medicamenteus; case-control, ongecorrigeerd; ablatie niet apart gerapporteerd"}),
    (norm(CHANG), {"vs": ["tare", "tace"], "reden": "radio-embolisatie tegenover chemo-embolisatie, ongecorrigeerd"}),
    (norm(AARTS), {"vs": [], "reden": "eenarmig cohort intra-arterieel mitomycine-C"}),
    (norm(VOGL23), {"vs": [], "reden": "groepen per behandeling naast elkaar, niet gecorrigeerd vergeleken"}),
    (norm(DK), {"vs": [], "reden": "cohort na resectie of ablatie; vergelijking resectie tegen ablatie zonder getallen in het abstract"}),
    (norm(AJR), {"vs": [], "reden": "narratief overzicht"}),
]:
    if u not in V['pubs']:
        v = dict(v)
        v['door'] = 'handmatig ' + DATUM
        V['pubs'][u] = v
schrijf('pipeline/vergelijkingen-correcties.json', V)
print('klaar')
