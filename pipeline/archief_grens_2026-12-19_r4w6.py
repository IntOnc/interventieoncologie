#!/usr/bin/env python3
# Archiefronde 2026-12-19, werker 6 (run 4): 60 grensgevallen uit data/archief/grens.json,
# "sterke opzet maar geen kaart op regels", nieuwste eerst (de laatste 49 van 2020 en 11 van 2019),
# na aftrek van pipeline/gezien.json.
# Herhaalbaar: items die al in gezien.json staan (doi of pmid) worden overgeslagen.
# Geen opnames en geen tekstwijzigingen in deze run: content.json blijft onaangeroerd.
# Let op: de pagina prostaat-ablatie bestaat; focale therapie bij prostaatcarcinoom hoort daar.
import json, sys

DATUM = '2026-12-19'

RJ = 'buiten IR: radiojodium bij schildkliercarcinoom'
RT = 'buiten IR: radiotherapie'
EUS = 'geen kaart: EUS-geleide behandeling van pancreaslaesies (endoscopisch)'
TAVO = 'geen kaart: intratumorale elektroporatie van plasmide-IL-12 (tavokinogene telseplasmid, gentherapie) bij melanoom; geen elektrochemotherapie'
LAP = 'buiten IR: vrije-lapreconstructie bij hoofd-halskanker'
RFID = 'geen kaart: RFID-lokalisatie van borstlaesies of okselklieren voor chirurgie'
CONGRES = 'geen getallen: congresabstract zonder abstracttekst'

# sleutel (doi, of pmid:NUMMER zonder doi) -> (pmid, kaart, besluit, reden)
BESLUITEN = {
 # 2020
 '10.1111/den.13552': ('31580507', None, 'afgewezen', EUS + ' (ethanolinjectie bij pNET, pilot)'),
 '10.1186/s13014-020-01540-4': ('32375814', None, 'afgewezen', 'geen kaart: chemo-embolisatie van de rectumarterie bij lokaal gevorderd rectumcarcinoom (niet-gerandomiseerd, 95 patienten, primair eindpunt TRG0 niet significant)'),
 '10.1158/2326-6066.cir-19-0359': ('31852717', None, 'afgewezen', TAVO),
 '10.1002/micr.30587': ('32271497', None, 'afgewezen', LAP),
 '10.1016/j.hpb.2019.07.002': ('31447392', None, 'afgewezen', 'geen kaart: resectie of ablatie van levermetastasen van bijnierschorscarcinoom (selectiestudie, 62 patienten, resectie en ablatie niet gescheiden)'),
 '10.2967/jnumed.119.232751': ('31601696', 'crc-tare', 'gezien_archief', 'dosis-responsanalyse holmium-166-radio-embolisatie (HEPAR I en II, 36 patienten, gemengde levermetastasen); dosis-respons bij radio-embolisatie staat al beter op de pagina (systematische review 2021 en CRC-dosimetriestudie 2026)'),
 '10.1007/s10585-019-10006-1': ('31732841', 'crc-tare', 'gezien_archief', 'kwaliteit van leven na holmium-166-radio-embolisatie (HEPAR I en II, 53 salvagepatienten, gemengde tumoren, zonder vergelijkingsarm); populatie niet colorectaal-specifiek, HEPAR II eerder al als gezien_archief beoordeeld'),
 '10.1016/j.ejso.2020.04.037': ('32387070', None, 'afgewezen', 'geen kaart: intraoperatieve elektrochemotherapie van colorectale levermetastasen (open chirurgie, fase 2, 39 patienten)'),
 '10.3390/cancers12123778': ('33333941', None, 'afgewezen', 'geen kaart: intraoperatieve elektrochemotherapie van HCC (open chirurgie, fase 2, 24 patienten)'),
 '10.1080/21681805.2020.1814857': ('32897169', 'prostaat-ablatie', 'afgewezen', 'zwak bewijs: palliatieve MRI-geleide transurethrale ultrageluidablatie (TULSA), fase 1 met 10 patienten'),
 '10.1097/01.ju.0000614896.40156.e4': ('31710553', 'prostaat-ablatie', 'afgewezen', 'geen getallen: commentaar (Re:) zonder eigen data; de besproken studie (focale IRE, Eur Urol Oncol 2019) is al beoordeeld'),
 '10.23736/s0393-2249.20.03840-0': ('32638576', 'prostaat-ablatie', 'wacht_op_index', 'prospectieve studie focale IRE bij gelokaliseerd prostaatcarcinoom; geen abstract in grens.json, screening, gemist.json of abstracts.json en geen volledige tekst'),
 '10.1158/1078-0432.ccr-20-1695': ('32665297', None, 'afgewezen', 'buiten IR: neoadjuvante pembrolizumab bij hoofd-halscarcinoom'),
 '10.1186/s13044-020-0075-z': ('31938042', None, 'afgewezen', RJ + ' (AMH na radiojodium)'),
 '10.1007/s10147-020-01627-8': ('32040781', 'prostaat-ablatie', 'gezien_archief', 'narratief overzicht focale therapie en MRI-gestuurde biopsie (2020) zonder eigen gepoolde getallen; recentere systematische reviews en meta-analyses staan al op de pagina'),
 '10.1016/j.annonc.2019.12.008': ('32147213', None, 'afgewezen', TAVO),
 '10.1158/1078-0432.ccr-19-2217': ('32376655', None, 'afgewezen', TAVO + ' (met pembrolizumab)'),
 '10.1080/00016489.2020.1804614': ('32808843', None, 'afgewezen', 'buiten IR: submentale eilandlap na resectie hypofarynxcarcinoom'),
 '10.1055/s-0040-1720949': ('33328708', 'bc-lever', 'gezien_archief', 'narratief overzicht (Semin Intervent Radiol 2020) zonder eigen getallen; de meta-analyses van intra-arteriele therapie en radio-embolisatie staan al op de pagina'),
 '10.4174/astr.2020.98.6.307': ('32528910', None, 'afgewezen', 'buiten IR: robot- tegen endoscopische thyreoidectomie'),
 '10.1007/s10549-020-05814-z': ('32737712', None, 'afgewezen', 'geen kaart: beeldgeleide percutane excisie van kleine borsttumoren (BLES), haalbaarheid bij 22 patienten; geen ablatie'),
 '10.2967/jnumed.119.230870': ('31481579', 'leverperfusie', 'afgewezen', 'zwak bewijs: eerstelijns radio-embolisatie bij levermetastasen van uveamelanoom, 22 patienten, retrospectief eenarmig; vergelijkende studies SIRT tegen chemosaturatie staan al op de pagina'),
 '10.1002/micr.30635': ('33464653', None, 'afgewezen', LAP),
 '10.1038/s41598-020-78461-5': ('33288819', None, 'afgewezen', 'geen kaart: embolisatie voorafgaand aan laparoscopische partiele nefrectomie (nierfunctie na chirurgie)'),
 '10.1159/000504266': ('31801153', None, 'afgewezen', 'buiten IR: transrectale prostaatbiopsie (urologisch biopsieschema)'),
 '10.1007/s00330-019-06399-y': ('31489472', 'hcc-ablatie', 'gezien_archief', 'retrospectieve eencentrische case-control (177 tegen 177, propensity-gematcht) stereotactische RFA van subdiafragmatische koepeltumoren, gemengd HCC en metastasen: lokaal recidief 8,8% per tumor, majeure complicaties 10,7%, geen verschil met controles; technische niche, stereotactische ablatie staat al op de pagina\'s (o.a. registerstudie JVIR 2026)'),
 '10.1007/s11894-020-00767-1': ('32350629', None, 'afgewezen', EUS + ' (overzicht)'),
 '10.1016/j.asjsur.2019.09.002': ('31629637', None, 'afgewezen', 'buiten IR: hechttechniek bij laparoscopische partiele nefrectomie'),
 '10.1007/s11864-020-0725-3': ('32193784', 'hcc-ablatie', 'gezien_archief', 'narratief overzicht curatieve behandeling van gelokaliseerd HCC zonder eigen getallen; de RCT\'s en meta-analyses ablatie tegen resectie staan al op de pagina'),
 '10.1055/a-1221-9879': ('33043122', None, 'afgewezen', EUS + ' (HybridTherm-ablatie lokaal gevorderd pancreascarcinoom)'),
 '10.1016/j.crad.2020.08.014': ('32919756', None, 'afgewezen', RFID),
 '10.3390/biology9040080': ('32325664', None, 'afgewezen', 'buiten IR: preklinisch overzicht matrixmetalloproteasen bij pancreascarcinoom'),
 '10.4103/lungindia.lungindia_385_19': ('32643640', 'effusie-drainage', 'afgewezen', 'geen oncologie: overwegend infectieuze gelokuleerde pleurale collecties (30 patienten, maligne collecties slechts een kleine subgroep)'),
 '10.1016/j.tipsro.2019.11.008': ('32128455', None, 'afgewezen', RT + ' (bij metastatische myelumcompressie)'),
 '10.4103/jfmpc.jfmpc_89_20': ('32984126', 'biopsie', 'afgewezen', 'zwak bewijs: CT-geleide FNAC van longlaesies, 42 patienten, geen complicaties of referentiestandaard'),
 '10.21037/tcr-20-1833': ('35117874', None, 'afgewezen', RT + ' (SBRT bij levermetastasen van mammacarcinoom, overzicht)'),
 '10.1089/end.2019.0434': ('31588795', None, 'afgewezen', 'buiten IR: complicaties na robotische partiele nefrectomie'),
 '10.21037/atm-20-1999': ('33313193', None, 'afgewezen', 'buiten IR: ICG-fluorescentie bij resectie van colorectale levermetastasen'),
 '10.1007/s12149-020-01494-3': ('32602032', None, 'afgewezen', 'buiten IR: 68Ga-DOTATATE-PET bij medullair schildkliercarcinoom'),
 '10.1007/s10354-019-00713-5': ('31797245', None, 'afgewezen', RJ + ' (overzicht risicogestuurde behandeling)'),
 '10.3389/fonc.2020.617793': ('33415080', None, 'afgewezen', 'geen getallen: narratief overzicht oligometastasen bij hoofd-halscarcinoom'),
 '10.1007/s00345-019-02861-0': ('31263944', 'prostaat-ablatie', 'afgewezen', 'geen klinische uitkomst: T-celinfiltraat na hemi-cryoablatie bij 10 patienten'),
 '10.1093/ejcts/ezaa158': ('32448904', None, 'afgewezen', 'geen kaart: richtlijn maligne pleuramesothelioom (dezelfde richtlijn als de ERJ-versie, eerder afgewezen)'),
 '10.1016/j.clon.2020.06.018': ('32718762', None, 'afgewezen', RT + ' (SRS en SBRT bij oligometastasen, overzicht)'),
 '10.1016/j.hoc.2019.08.017': ('31739952', None, 'afgewezen', RT + ' (prostaatcarcinoom, overzicht)'),
 '10.1002/ijc.33020': ('32319676', None, 'afgewezen', RJ),
 '10.21873/invivo.11894': ('32354911', None, 'afgewezen', RFID + ' (10 patienten)'),
 '10.3389/fonc.2020.00040': ('32117714', None, 'afgewezen', 'buiten IR: vaatresectie bij pancreascarcinoom (Franse aanbevelingen)'),
 'pmid:32517394': ('32517394', None, 'afgewezen', 'geen kaart: cordotomie bij kankerpijn (narratief overzicht)'),
 # 2019
 '10.1097/mnm.0000000000001018': ('31095043', None, 'afgewezen', RJ + ' (meta-analyse bij microcarcinoom)'),
 '10.1016/j.jvir.2018.12.151': (None, 'net-embolisatie', 'afgewezen', CONGRES + ' (eerste veiligheidsrapport RETNET; RETNET staat al op de pagina)'),
 '10.1016/j.wneu.2019.05.209': ('31154101', None, 'afgewezen', 'geen kaart: preoperatieve embolisatie van glomus caroticumtumoren (meta-analyse)'),
 '10.1016/j.jvir.2018.12.345': (None, None, 'afgewezen', CONGRES + ' (systematische review RFA bij lokaal gevorderd pancreascarcinoom)'),
 '10.1177/0300060519834447': ('30898061', None, 'afgewezen', 'geen kaart: embolisatie van renaal angiomyolipoom (benigne)'),
 '10.1016/j.lungcan.2019.09.009': ('31593894', 'long-ablatie', 'gezien_archief', 'NCDB-analyse SBRT tegen percutane ablatie bij vroeg NSCLC (15.792, propensity-gewogen): langere OS na SBRT bij tumoren >2,0 cm (HR 0,72), geen verschil bij ≤2,0 cm (HR 0,90; p=0,227); abstract afgekapt (totale HR ontbreekt). Hetzelfde beeld staat al op de pagina via de meta-analyse (Chin Med J 2022, SBRT beter boven 2 cm) en drie NCDB-analyses (Radiology 2018, JNCCN 2019, JTCVS 2020)'),
 '10.3390/medicina55120755': ('31766671', 'bot-consolidatie', 'gezien_archief', 'systematische review en bayesiaanse meta-analyse van 12 ongecontroleerde cohorten (255 patienten) ter preventie van pathologische heupfractuur: cumulatief fractuurrisico 5,5%, bijwerkingen 17,4%; de grotere review over cementoplastiek van het proximale femur (12 studies, 343 patienten, 2020) staat al op de pagina'),
 '10.1097/meg.0000000000001297': ('30394944', None, 'afgewezen', 'geen kaart: EUS-geleide ablatie van pancreascysten (endoscopisch)'),
 '10.1016/j.jss.2019.04.036': ('31103828', None, 'afgewezen', 'buiten IR: lobectomie tegen totale thyreoidectomie'),
 '10.1007/s00270-019-02346-y': (None, 'hcc-tace', 'wacht_op_index', 'systematische review 125I-stent bij HCC met tumortrombus in de hoofdstam van de poortader (CVIR 2019); geen abstract en geen PMID in de bestanden'),
 '10.1016/j.cgh.2019.04.046': ('31042578', None, 'afgewezen', 'geen kaart: EUS-geleide plaatsing van fiducials (endoscopisch)'),
}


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
        if k in BESLUITEN:
            titels.setdefault(k, it['titel'])
    ontbreekt = [k for k in BESLUITEN if k not in titels]
    if ontbreekt:
        sys.exit(f'NIET IN grens.json: {ontbreekt}')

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
        rec.update({'titel': titels[k].rstrip('.'), 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(rec); nieuw += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', nieuw, 'al gezien (overgeslagen):', overgeslagen)


if __name__ == '__main__':
    main()
