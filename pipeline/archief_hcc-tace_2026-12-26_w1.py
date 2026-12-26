#!/usr/bin/env python3
# Archiefronde 2026-12-26 (werker 1), kaart hcc-tace: 40 open niveau-A-items, 2012 (22 items) en 2011 (18 items).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2012.json en 2011.json; voor geen van deze
# items is volledige tekst beschikbaar in data/archief/volledig (index bevat 13 artikelen, geen daarvan hier).
# Sorteersleutel: maand niet in de bestanden, geschat. Auteurs en instituten niet opgehaald (netwerk geweigerd).
# Populatie: de bestaande publicaties op de kaart hebben al een handmatig nagekeken populatie; alleen de nieuwe zijn toegevoegd.
# Dubbel: PMID 22008737 (J Hepatol 2011) draagt in het screeningbestand het abstract van de Cochrane-review 21412886.
import json, re, sys

DATUM = '2026-12-26'
KAART = 'hcc-tace'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='latest', groep='b', doi='10.1002/14651858.cd004787.pub2', sk=201103, auteur='Oliveri et al.',
         titel='Transarterial (chemo)embolisation for unresectable hepatocellular carcinoma',
         tijdschrift='Cochrane Database of Systematic Reviews', jaar=2011,
         score={'d': 'meta_rct', 'n': 645, 'cmp': 1},
         vs=['tace', 'conservatief'], vsreden='TACE of TAE tegenover placebo, schijnbehandeling of geen behandeling (meta-analyse van RCT\'s)',
         nl='<b>Opzet:</b> Cochrane-meta-analyse van gerandomiseerde trials die TACE of TAE vergeleken met placebo, schijnbehandeling of geen behandeling bij niet-resectabel HCC (literatuur tot september 2010); negen trials met 645 deelnemers, zes naar TACE en drie naar TAE; trial sequential analysis. <b>Resultaten:</b> zeven trials hadden een laag risico op selectiebias, maar alle hadden andere risico\'s op bias en drie werden vroegtijdig gestopt, één wegens trage inclusie. In de trials met laag risico op selectiebias gaf TACE of TAE geen significant langere overleving (HR 0,88; 95%-BI 0,71 tot 1,10); in twee trials zonder vroegtijdige stop en zonder co-interventie HR 1,22 (95%-BI 0,82 tot 1,83; p=0,33). Eén trial onderzocht kwaliteit van leven zonder significant verschil; postembolisatiesyndroom en ernstige complicaties werden gemeld. <b>Betekenis:</b> de auteurs vinden geen vaststaand bewijs vóór of tegen TACE of TAE; het overlevingsvoordeel dat op de pagina uit de trial van Llovet et al. komt, is dus niet in een meta-analyse met laag risico op bias bevestigd. Oude trials (inclusie voor 2003) en wisselende respons- en toedieningsschema\'s beperken de doorvertaling naar de huidige selectieve TACE.',
         en='<b>Design:</b> Cochrane meta-analysis of randomised trials comparing TACE or TAE with placebo, sham or no intervention in unresectable HCC (literature up to September 2010); nine trials with 645 participants, six on TACE and three on TAE; trial sequential analysis. <b>Results:</b> seven trials had a low risk of selection bias, but all had other risks of bias and three were stopped early, one because of slow accrual. In the trials with low risk of selection bias, TACE or TAE did not significantly increase survival (HR 0.88; 95% CI 0.71 to 1.10); in two trials without early stopping and without co-intervention HR 1.22 (95% CI 0.82 to 1.83; p=0.33). One trial investigated quality of life without a significant difference; post-embolisation syndrome and serious complications were reported. <b>Meaning:</b> the authors find no firm evidence to support or refute TACE or TAE; the survival benefit that the page derives from the trial of Llovet et al. has therefore not been confirmed in a meta-analysis restricted to trials with low risk of bias. Old trials and varying response and delivery schedules limit translation to current selective TACE.',
         vgl_nl='Negen RCT\'s, 645 patiënten: HR 0,88 (95%-BI 0,71 tot 1,10) voor TACE of TAE tegen controle bij trials met laag risico op selectiebias; geen firm bewijs vóór of tegen.',
         vgl_en='Nine RCTs, 645 patients: HR 0.88 (95% CI 0.71 to 1.10) for TACE or TAE versus control in trials with low risk of selection bias; no firm evidence for or against.',
         pop={'geen': True, 'bewijs': ['We included nine trials with 645 participants. Six trials assessed TACE versus control and three trials assessed TAE versus control.'], 'door': DOOR}),
    dict(lijst='latest', groep='b', doi='10.1016/j.ejca.2011.05.007', sk=201109, auteur='Kudo et al.',
         titel='Phase III study of sorafenib after transarterial chemoembolisation in Japanese and Korean patients with unresectable hepatocellular carcinoma',
         tijdschrift='European Journal of Cancer', jaar=2011,
         score={'d': 'rct3', 'n': 458, 'mc': 1, 'cmp': 1},
         vs=['tace+systemisch', 'tace'], vsreden='sorafenib tegenover placebo na een respons op TACE',
         nl='<b>Opzet:</b> gerandomiseerde, placebogecontroleerde fase 3-trial in Japan en Zuid-Korea bij 458 patiënten met niet-resectabel HCC, Child-Pugh A, met minstens 25% tumornecrose of krimp 1 tot 3 maanden na 1 of 2 TACE-sessies: sorafenib 400 mg tweemaal daags of placebo tot progressie, recidief of onaanvaardbare toxiciteit; primair eindpunt tijd tot progressie of recidief (TTP). <b>Resultaten:</b> mediane TTP <b>5,4 tegen 3,7 maanden</b> (HR 0,87; 95%-BI 0,70 tot 1,09; p=0,252); totale overleving HR 1,06 (95%-BI 0,69 tot 1,64; p=0,790). Bij meer dan 50% van de patiënten startte sorafenib meer dan 9 weken na TACE; mediane dagdosis 386 mg, bij 73% dosisverlaging en bij 91% onderbreking. <b>Betekenis:</b> negatief voor het primaire eindpunt; de auteurs wijzen op de late start en lage dosis, en de studie liep vóór de registratietrials van sorafenib.',
         en='<b>Design:</b> randomised, placebo-controlled phase 3 trial in Japan and South Korea in 458 patients with unresectable HCC, Child-Pugh A, with at least 25% tumour necrosis or shrinkage 1 to 3 months after 1 or 2 TACE sessions: sorafenib 400 mg twice daily or placebo until progression, recurrence or unacceptable toxicity; primary endpoint time to progression or recurrence (TTP). <b>Results:</b> median TTP <b>5.4 versus 3.7 months</b> (HR 0.87; 95% CI 0.70 to 1.09; p=0.252); overall survival HR 1.06 (95% CI 0.69 to 1.64; p=0.790). In more than 50% of patients sorafenib started more than 9 weeks after TACE; median daily dose 386 mg, with dose reductions in 73% and interruptions in 91%. <b>Meaning:</b> negative for the primary endpoint; the authors point to the late start and low dose, and the study ran before the registration trials of sorafenib.',
         vgl_nl='Fase 3, 458 patiënten met respons op TACE: tijd tot progressie 5,4 met sorafenib tegen 3,7 maanden met placebo (HR 0,87; p=0,252); totale overleving HR 1,06 (p=0,790).',
         vgl_en='Phase 3, 458 patients responding to TACE: time to progression 5.4 with sorafenib versus 3.7 months with placebo (HR 0.87; p=0.252); overall survival HR 1.06 (p=0.790).',
         pop={'geen': True, 'bewijs': ['Patients (n=458) with unresectable HCC, Child-Pugh class A cirrhosis and \u226525% tumour necrosis/shrinkage 1-3 months after 1 or 2 TACE sessions were randomised 1:1 to sorafenib 400mg bid or placebo'], 'door': DOOR}),
    dict(lijst='latest', groep=None, doi='10.1148/radiol.11110552', sk=201203, auteur='Zhou et al.',
         titel='Liver cancer: effects, safety, and cost-effectiveness of controlled-release oxycodone for pain control after transarterial chemoembolization',
         tijdschrift='Radiology', jaar=2012,
         score={'d': 'rct', 'n': 210, 'cmp': 1},
         vs=[], vsreden='pijnstilling na TACE (oxycodon tegenover placebo), geen vergelijking tussen behandelingen van HCC',
         nl='<b>Opzet:</b> gerandomiseerde, dubbelblinde, placebogecontroleerde studie bij 210 patiënten met leverkanker voor TACE, in drie groepen van 70: 20 mg oxycodon met vertraagde afgifte, 10 mg of placebo, een uur voor TACE en 12 en 24 uur erna; eindpunten pijnscore (numerieke schaal), kwaliteit van leven, bijwerkingen, kosten van pijnstilling en opnameduur. <b>Resultaten:</b> pijnscores in beide oxycodongroepen significant lager dan met placebo in elk van de drie tijdvakken tot 48 uur (p<0,001); 20 mg lager dan 10 mg in de eerste 12 uur (p<0,001) maar niet daarna (p=0,68 en p=0,10). Kosten van pijnstilling en opnameduur waren significant lager in de behandelde groepen; geen significant verschil in kwaliteit van leven of bijwerkingen. <b>Betekenis:</b> ondersteunende zorg bij het postembolisatiesyndroom; de studie zegt niets over tumoruitkomst en komt uit één land.',
         en='<b>Design:</b> randomised, double-blind, placebo-controlled study in 210 patients with liver cancer undergoing TACE, in three groups of 70: 20 mg controlled-release oxycodone, 10 mg or placebo, one hour before TACE and 12 and 24 hours after; endpoints pain score (numeric rating scale), quality of life, adverse reactions, analgesic costs and hospital stay. <b>Results:</b> pain scores in both oxycodone groups were significantly lower than with placebo in each of the three periods up to 48 hours (p<0.001); 20 mg lower than 10 mg in the first 12 hours (p<0.001) but not afterwards (p=0.68 and p=0.10). Analgesic costs and hospital stay were significantly lower in the treated groups; no significant difference in quality of life or adverse events. <b>Meaning:</b> supportive care for post-embolisation syndrome; the study says nothing about tumour outcome and comes from a single country.',
         vgl_nl=None, vgl_en=None,
         pop={'geen': True, 'bewijs': ['210 patients with liver cancer were randomized into three groups of 70 patients.'], 'door': DOOR}),
]

# (groep-id, vgl-paar, veld, taal, oude tekst (deel), nieuwe tekst (deel))
VERVANG = [
    # 1. tace|conservatief: Cochrane-meta-analyse (o en n)
    ('b', 'tace|conservatief', 'o', 'nl', 'Llovet et al., Lancet 2002).',
     "Llovet et al., Lancet 2002); in de Cochrane-meta-analyse van negen RCT's (645 patiënten) bij de trials met laag risico op selectiebias HR 0,88 (95%-BI 0,71 tot 1,10; Oliveri et al., Cochrane Database Syst Rev 2011)."),
    ('b', 'tace|conservatief', 'o', 'en', 'Llovet et al., Lancet 2002).',
     'Llovet et al., Lancet 2002); in the Cochrane meta-analysis of nine RCTs (645 patients) HR 0.88 in the trials with low risk of selection bias (95% CI 0.71 to 1.10; Oliveri et al., Cochrane Database Syst Rev 2011).'),
    ('b', 'tace|conservatief', 'n', 'nl', 'met streng geselecteerde patiënten.',
     "met streng geselecteerde patiënten. De Cochrane-review vond geen vaststaand bewijs vóór of tegen TACE of TAE: alle negen trials hadden risico's op bias en drie werden vroegtijdig gestopt."),
    ('b', 'tace|conservatief', 'n', 'en', 'in stringently selected patients.',
     'in stringently selected patients. The Cochrane review found no firm evidence for or against TACE or TAE: all nine trials carried risks of bias and three were stopped early.'),
    # 2. tace+systemisch|tace: Kudo et al., sorafenib na respons op TACE (n)
    ('b', 'tace+systemisch|tace', 'n', 'nl', 'BMC Cancer 2015) waren negatief.',
     'BMC Cancer 2015) waren negatief. Sorafenib na een respons op TACE verlengde de tijd tot progressie niet significant (5,4 tegen 3,7 maanden; HR 0,87; p=0,252; 458 patiënten; Kudo et al., Eur J Cancer 2011).'),
    ('b', 'tace+systemisch|tace', 'n', 'en', 'BMC Cancer 2015) were negative.',
     'BMC Cancer 2015) were negative. Sorafenib after a response to TACE did not significantly prolong time to progression (5.4 versus 3.7 months; HR 0.87; p=0.252; 458 patients; Kudo et al., Eur J Cancer 2011).'),
]

AFKORTINGEN = {'Cochrane Database of Systematic Reviews': 'Cochrane Database Syst Rev', 'European Journal of Cancer': 'Eur J Cancer'}

OP, GA, AF = 'opgenomen', 'gezien_archief', 'afgewezen'
# (doi, pmid, besluit, reden); doi volgens het overzicht, None als het overzicht geen doi heeft
BESLUITEN = [
    (None, '23111978', AF, 'narratief overzicht van radiotherapie bij HCC zonder eigen getallen (screening rct onjuist); buiten IR'),
    ('10.7314/apjcp.2012.13.3.1039', '22631634', AF, 'zwak bewijs: prospectieve eencentrumserie (326, Zhejiang) met TACE als enige behandeling, geen vergelijkingsarm; 5-jaarsoverleving 42% en univariate Cox-analyse; geen bruikbare vergelijking'),
    ('10.1016/j.jvir.2012.10.025', '23261143', GA, 'niet-gerandomiseerde eencentrumvergelijking van drie regimes (122 patiënten: 59 doxorubicine met lipiodol, 30 cisplatine, doxorubicine en mitomycine, 33 DEB): respons 51% tegen 84% en 82% (p=0,003 en p=0,004); de gerandomiseerde DEB-tegen-cTACE-trials (PRECISION V en PRECISION ITALIA) en de meta-analyse in Dig Liver Dis 2016 staan op de pagina'),
    ('10.1159/000337402', '22488088', GA, 'registeronderzoek DEBDOX (176, waarvan 42 met 10 of meer laesies): respons 56% tegen 57% en mediane overleving 7,6 tegen 15 maanden (p=0,08), zonder vergelijkingsarm en met historische controles; ondersteunt de grens bij uitgebreid HCC maar voegt niets toe aan de sterkere gegevens op de pagina'),
    ('10.5754/hge10730', '23435144', GA, 'retrospectief (69 met preoperatieve TACE tegen 158 met alleen resectie): 5-jaarsoverleving 29% tegen 69%, met meer vasculaire invasie en positieve marge in de TACE-groep (selectie); de RCT\'s en meta-analyses over preoperatieve TACE staan op de pagina (o.a. Scand J Gastroenterol 2016)'),
    ('10.3892/etm.2012.569', '23139708', AF, 'zwak bewijs: sorafenib met of zonder lokale therapie (TACE met of zonder cryoablatie) bij 110 patiënten met gevorderd HCC, niet gerandomiseerd en met confounding by indication; geen TACE-vergelijking'),
    ('10.1159/000343830', '24159581', AF, 'narratief overzicht van studieopzet voor TACE plus moleculair doelgerichte therapie (screening meta onjuist), geen eigen getallen'),
    ('10.1016/j.jhep.2012.07.017', '22824821', GA, 'niet-gerandomiseerde vergelijking DEB-TACE (60) met conventionele TACE (69), respons en tijd tot progressie beter met DEB; de gerandomiseerde PRECISION V en PRECISION ITALIA en de meta-analyse in Dig Liver Dis 2016 staan op de pagina; mogelijk zelfde cohort als latere publicaties van dit centrum'),
    (None, '23155276', AF, 'zwak bewijs: vergelijking van miriplatine met epirubicine (48) tegen miriplatine alleen (51), respons 91% tegen 74% (p=0,024), surrogaateindpunt en geen overleving; de RCT van Ikeda et al. (J Gastroenterol 2017) staat op de pagina'),
    ('10.3892/or.2012.1651', '22294036', AF, 'zwak bewijs: fase 2 met 35 patiënten (DEB-TACE) en historische controles (70) voor de vergelijking van toxiciteit; geen gerandomiseerde vergelijking'),
    ('10.1007/s11604-011-0043-6', '22223074', GA, 'retrospectieve vergelijking van drie cytostaticaregimes bij 129 HCC (superselectieve TACE): lokaal recidief na 15 maanden 26,2%, 72,9% en 63,9% (epirubicine met mitomycine C tegen miriplatine); kleine groepen en korte follow-up; de gerandomiseerde cytostaticavergelijkingen (ACE 500 en Ikeda et al. 2017) staan op de pagina'),
    ('10.1016/j.jvir.2012.04.002', '22609290', AF, 'zwak bewijs: retrospectieve techniekstudie (77 patiënten, 87 HCC) eenzijdige tegenover tweezijdige TACE in de watershed-zone; klein en geen overleving'),
    ('10.1148/radiol.11110552', '22357901', OP, 'gerandomiseerde, dubbelblinde, placebogecontroleerde studie (210) oxycodon met vertraagde afgifte bij TACE: pijnscores lager met 20 mg en 10 mg dan met placebo (p<0,001), lagere kosten van pijnstilling en kortere opname; de pagina bevat nog geen gerandomiseerde gegevens over pijnbestrijding na TACE (postembolisatiesyndroom); latest, geen tekstwijziging'),
    ('10.1002/ijc.27925', '23129123', GA, 'tussentijdse analyse van de eenarmige fase 2-trial START (147, TACE gevolgd door sorafenib): geen vergelijkingsarm; de gerandomiseerde TACE-2, SPACE en TACTICS staan op de pagina; eindanalyse 10.1002/ijc.29126 staat niet op de pagina'),
    ('10.3892/ijo.2012.1711', '23174998', GA, 'retrospectief (235; 110 preoperatieve TACE tegen 125 controles): 5-jaarsoverleving 62,5% tegen 57,8% (p=0,674), recidiefvrij 33,2% tegen 16,3% (p=0,062); sluit aan bij de bestaande regel dat preoperatieve TACE geen langere overleving geeft (RCT\'s en meta-analyses op de pagina)'),
    ('10.1111/j.1440-1746.2011.06888.x', '21871026', AF, 'buiten kaart: reactivatie van hepatitis B na leverresectie (164 patiënten, antivirale profylaxe), geen TACE-uitkomst'),
    ('10.1007/s00280-012-1993-9', '23079897', AF, 'zwak bewijs: eenarmige serie van 30 patiënten (chemoradiotherapie voor poortadertrombus plus TACE voor intrahepatische metastasen), respons 30,0% en mediane overleving 9,8 maanden'),
    ('10.1002/cncr.27533', '22570179', GA, 'eenarmige fase 2-trial (47 evaluabel) SBRT na onvolledige TACE: lokale controle na 2 jaar 94,6%, overleving 68,7%, graad 4 maagperforatie bij 4,3%; geen vergelijking met voortgezette TACE; de RCT\'s over radiotherapie tegen TACE staan op de pagina'),
    ('10.1016/j.jvir.2012.06.028', '22922041', GA, 'fase 1 en 2 van JIVROSG-0401 (46): TACE met fijn cisplatinepoeder en gelatinepartikels zonder lipiodol, eenarmig; geen vergelijking met de standaard'),
    (None, '23157899', AF, 'zwak bewijs: Chinees tijdschrift, HIFU met of zonder TACE tegen TACE (72 plus 40 controles), niet gerandomiseerde groepen; HIFU is geen onderdeel van de pagina'),
    ('10.1007/s00270-012-0476-z', '22996589', AF, 'mechanistische meting (druk in de geoccludeerde arterie en lipiodolaccumulatie, 43 tumoren), geen behandeluitkomst'),
    ('10.1002/cncr.27705', '22736425', AF, 'geen TACE-uitkomst: genetische voorspelling van hand-voetreactie na sorafenib (59 patiënten), niet over de behandeling van de kaart'),
    ('10.1002/14651858.cd004787.pub2', '21412886', OP, 'Cochrane-meta-analyse van negen RCT\'s (645) TACE of TAE tegen placebo of geen behandeling: HR 0,88 (95%-BI 0,71 tot 1,10) in de trials met laag risico op selectiebias, geen vaststaand bewijs vóór of tegen; er stond voor deze vraag nog geen meta-analyse op de pagina; nuanceert het overlevingsvoordeel dat op één kleine RCT (Llovet 2002) berust; latest, vgl_res en tekstwijziging tace|conservatief'),
    ('10.1016/j.ultrasmedbio.2011.03.003', '21640479', AF, 'geen getallen: meta-analyse van de Chinese literatuur (9 gecontroleerde studies, 736 patiënten) TACE plus HIFU tegen TACE alleen, het abstract noemt geen effectmaten en de auteurs vragen zelf om RCT\'s; HIFU is geen onderdeel van de pagina'),
    ('10.1016/j.ejca.2011.05.007', '21664811', OP, 'gerandomiseerde, placebogecontroleerde fase 3-trial (458, Japan en Korea) sorafenib na respons op TACE: tijd tot progressie 5,4 tegen 3,7 maanden (HR 0,87; p=0,252), overleving HR 1,06; negatief, late start en lage dosis; vult de negatieve TACE-2, SPACE en ORIENTAL aan; latest, vgl_res en tekstwijziging tace+systemisch|tace'),
    ('10.1016/j.jhep.2011.08.017', '22008737', AF, 'dubbel: in het screeningbestand draagt dit J Hepatol-commentaar het abstract van de Cochrane-review (21412886, opgenomen); geen eigen gegevens'),
    (None, '21830407', GA, 'meta-analyse van drie RCT\'s (257) preoperatieve TACE: 5-jaarsoverleving HR 0,73 (95%-BI 0,23 tot 2,34) en ziektevrije overleving HR 1,08 (95%-BI 0,66 tot 1,77), geen verschil; de recentere meta-analyse van RCT\'s (Scand J Gastroenterol 2016, 430 patiënten) staat op de pagina'),
    ('10.2214/ajr.10.4379', '21940527', GA, 'toxiciteitsanalyse van de PRECISION V-trial (212): ALAT-stijging 50% lager met DEB (p<0,001) en leverbijwerkingen 16,1% tegen 25%; de hoofdpublicatie (Lammer et al., CVIR 2010) staat op de pagina'),
    ('10.1007/s00432-011-1117-7', '22179199', GA, 'meta-analyse van 13 overwegend niet-gerandomiseerde studies (597 microsferen tegen 1233 TACE): voordeel voor microsferen zonder effectmaten in het abstract; de meta-analyse DEB tegen cTACE (Dig Liver Dis 2016, 1449 patiënten) en de RCT\'s staan op de pagina'),
    ('10.1016/j.jamcollsurg.2011.07.010', '21856182', GA, 'eenarmig multicenterregister DEBDOX (118): mediane overleving 14,2 maanden, ernstige leverbijwerkingen na 4% van de behandelingen; geen vergelijkingsarm (screening rct onjuist)'),
    ('10.1159/000329602', '21734423', AF, 'zwak bewijs: gerandomiseerde fase 2 met 30 patiënten (16 tegen 14), farmacokinetiek van doxorubicine en veiligheid; geen overleving'),
    ('10.1016/j.dld.2011.06.016', '21802381', AF, 'zwak bewijs: gerandomiseerde fase 2 met 27 patiënten (13 tegen 14) amiodaron bij TACE, brede betrouwbaarheidsintervallen en geen verschil in toxiciteit'),
    ('10.1016/j.jvir.2011.07.002', '21849247', GA, 'RCT (67) conventionele TACE tegen DEB-TACE bij HCC dat niet geschikt is voor ablatie: ALAT 24 uur na de ingreep 216 tegen 101 (p=0,007); klein, en de grotere RCT\'s PRECISION V en PRECISION ITALIA staan op de pagina'),
    (None, '21661431', AF, 'surrogaat: expressie van nm23-H1 en TIMP-2 in tumorweefsel na preoperatieve TACE (72 patiënten), geen klinische vergelijking'),
    ('10.1007/s12072-011-9322-7', '26201524', AF, 'zwak bewijs: retrospectieve propensity-analyse (105 patiënten met extrahepatische metastasen, 46 TACE tegen 59 ondersteunende zorg), mediane overleving 6,6 tegen 3,2 maanden en na matching 4,0 tegen 3,0 maanden (p=0,029); klein en buiten de BCLC B-indicatie'),
    ('10.1111/j.1872-034x.2010.00770.x', '21276151', GA, 'historisch cohort (131) cisplatine tegen epirubicine in de eerste TACE: respons 62,5% tegen 51,5%, gecorrigeerde odds ratio 1,72 (95%-BI 0,70 tot 4,48); de gerandomiseerde ACE 500-trial (Aramaki et al., Eur J Cancer 2021) staat op de pagina'),
    (None, '22333546', AF, 'zwak bewijs: Chinees tijdschrift, 3D-conformele radiotherapie met TACE tegen chirurgie bij portale tumortrombus (145), randomisatie onduidelijk en geen significante verschillen'),
    ('10.1007/s00270-011-0287-7', '22009576', AF, 'technische aanbevelingen voor DEBDOX (screening meta_rct onjuist), geen eigen gegevens in het abstract'),
    ('10.1007/s10585-011-9442-4', '22173728', AF, 'buiten kaart: retrospectieve serie van 13 patiënten met palliatieve radiotherapie op longmetastasen van HCC'),
    ('10.1016/j.canrad.2010.11.011', '21237691', AF, 'narratief overzicht van uitwendige radiotherapie bij HCC (screening rct onjuist), zonder eigen getallen'),
]


def titels_ophalen():
    t = {}
    bronnen = [json.load(open(f'data/archief/screening/{j}.json'))['items'] for j in (2012, 2011)]
    bronnen.append(json.load(open('data/archief/gemist.json'))['items'])
    ov = json.load(open('data/archief/overzicht.json'))['kaarten'][KAART]['kandidaten']
    bronnen.append(ov)
    for items in bronnen:
        for it in items:
            tt = re.sub(r'^\[(.*)\]$', r'\1', it['titel'].rstrip('.'))
            if it.get('doi'):
                t.setdefault(it['doi'].lower(), tt)
            if it.get('pmid'):
                t.setdefault('pmid:' + str(it['pmid']), tt)
    return t


def main():
    titels = titels_ophalen()

    def titel(doi, pmid):
        return (doi and titels.get(doi.lower())) or (pmid and titels.get('pmid:' + str(pmid)))
    ontbreekt = [b for b in BESLUITEN if not titel(b[0], b[1])]
    if ontbreekt:
        sys.exit(f'TITEL NIET GEVONDEN: {ontbreekt}')
    d = json.load(open('content.json'))
    tijdschr = d.get('tijdschriften', {})
    c = d['cards'][KAART]
    wijz = []
    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    bestaand_t = {r[0].lower().rstrip('.') for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        sc = dict(p['score'])
        sc['t'] = 'A' if p['tijdschrift'] in tijdschr.get('A', []) else 'B' if p['tijdschrift'] in tijdschr.get('B', []) else 'C'
        if norm(url) not in bestaand and p['titel'].lower() not in bestaand_t:
            venue = f"{p['tijdschrift']} \u00b7 {p['jaar']}"
            for taal in ('nl', 'en'):
                c[taal][p['lijst']].append([p['titel'], venue, url, p[taal], p['sk'], p['auteur'], sc])
            wijz.append('pub ' + p['doi'])
        if p['groep']:
            c['nl']['vgl_res'].setdefault(norm(url), p['vgl_nl'])
            c['en']['vgl_res'].setdefault(norm(url), p['vgl_en'])
        for taal in ('nl', 'en'):
            c[taal]['vgl_pop'].setdefault(norm(url), p['groep'] or 'alg')

    for gid, paar, veld, taal, oud, nieuw in VERVANG:
        groep = next(g for g in c[taal]['res_groepen'] if g['id'] == gid)
        vs = groep['vgl_sam'][paar]
        cur = vs[veld]
        if nieuw in cur:
            continue
        if cur.count(oud) != 1:
            sys.exit(f'ANKER NIET EENDUIDIG: {gid}/{paar}/{veld}/{taal}: {oud[:60]}')
        vs[veld] = cur.replace(oud, nieuw, 1)
        wijz.append(f'res_groepen/{gid}/vgl_sam/{paar}/{veld}/{taal}')

    for a, b in AFKORTINGEN.items():
        d['afkortingen'].setdefault(a, b)
    d['bijgewerkt'] = DATUM
    with open('content.json', 'w') as f:
        json.dump(d, f, ensure_ascii=False, indent=1); f.write('\n')

    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw = 0
    for doi, pmid, besluit, reden in BESLUITEN:
        if (doi and doi.lower() in al_doi) or (pmid and pmid in al_pmid):
            continue
        e = {}
        if doi:
            e['doi'] = doi
        if pmid:
            e['pmid'] = pmid
        e.update({'titel': titel(doi, pmid), 'datum': DATUM, 'kaart': KAART,
                  'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(e)
        nieuw += 1
    with open('pipeline/gezien.json', 'w') as f:
        json.dump(g, f, ensure_ascii=False, indent=1); f.write('\n')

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

    from collections import Counter
    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), dict(Counter(b[2] for b in BESLUITEN)), 'nieuw in gezien:', nieuw)


if __name__ == '__main__':
    main()
