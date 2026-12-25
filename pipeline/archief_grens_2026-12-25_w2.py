#!/usr/bin/env python3
# Archiefronde 2026-12-25, werker 2 (grensgevallen): 40 items uit data/archief/grens.json, jaar 2026,
# "opzet onbekend" met kaarthint (alle open items van "sterke opzet maar geen kaart op regels" en
# "n rond de grens A/B" stonden al in gezien.json). Volgorde: eerst items met een kaart in kaarten_tekst,
# dan vergelijkend, dan n. Eerst beoordeeld: de 40 klinisch meest plausibele; de overige 336 uit 2026 zijn
# voornamelijk preklinisch, bioinformatica of onderzoek zonder IR-component en blijven open.
# Een opname: NASIT-standpunt over thermale ablatie bij laag-risico PTC (thyroid-ablatie, guides + gl_kort).
# Een tekstwijziging: gl_kort (nl en en) voor dat standpunt. Alle tekst volgt het abstract in grens.json.
# Herhaalbaar: elke stap controleert of hij al gedaan is.
import json, re, sys

DATUM = '2026-12-25'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


KAART = 'thyroid-ablatie'
DOI = '10.1016/j.eprac.2026.05.037'
URL = 'https://doi.org/' + DOI
TITEL = 'North American Society for Interventional Thyroidology Statement on Directed Ablative Therapy for the Management of Low Risk Papillary Thyroid Carcinoma'
ROW_NL = ('<b>Bron:</b> standpunt van de North American Society for Interventional Thyroidology over thermale ablatie bij laag-risico papillair schildkliercarcinoom. '
          '<b>Standpunt:</b> succes en veiligheid hangen af van zorgvuldige patientselectie en de ervaring van de behandelaar; als techniek wordt een kleine actieve ablatiezone met laag vermogen via de transisthmische benadering aanbevolen. '
          'Volgens de auteurs is thermale ablatie kosteneffectief, geeft ze uitstekende oncologische uitkomsten met weinig complicaties (zenuwletsel, hypothyreoïdie), is de werkzaamheid bij geselecteerde patienten vergelijkbaar met chirurgische resectie en blijft het recidief laag bij lange follow-up; bekwame follow-up met registratie van uitroeiing, complicaties en recidief is nodig. '
          '<b>Betekenis:</b> een Noord-Amerikaanse vakverklaring die thermale ablatie naast het internationale consensus (2024) en de ATA-richtlijn 2025 plaatst. Deze formuleringen komen uit het abstract, niet uit de volledige tekst; het abstract noemt geen cijfers of gegradeerde aanbevelingen.')
ROW_EN = ('<b>Source:</b> statement of the North American Society for Interventional Thyroidology on thermal ablation for low-risk papillary thyroid carcinoma. '
          '<b>Position:</b> success and safety depend on careful patient selection and the expertise of the treating physician; the recommended technique is a small active ablation zone with low power via the transisthmic approach. '
          'According to the authors, thermal ablation is cost effective, gives excellent oncologic outcomes with few complications (nerve injury, hypothyroidism), has efficacy comparable to surgical resection in selected patients and keeps recurrence low over extended follow-up; skilled follow-up that reports eradication, complications and recurrence is needed. '
          '<b>Meaning:</b> a North American professional statement that places thermal ablation alongside the international consensus (2024) and the 2025 ATA guideline. These formulations come from the abstract, not the full text; the abstract gives no figures or graded recommendations.')
GL_NL = 'Volgens de auteurs bij geselecteerde patiënten vergelijkbaar met chirurgie, met weinig complicaties en een laag recidief; aanbevolen techniek: kleine ablatiezone, laag vermogen, transisthmische benadering. Geen cijfers of gegradeerde aanbevelingen in het abstract.'
GL_EN = 'According to the authors comparable to surgery in selected patients, with few complications and low recurrence; recommended technique: small ablation zone, low power, transisthmic approach. No figures or graded recommendations in the abstract.'
POP = {'geen': True, 'bewijs': ['Thermal ablation (TA) has emerged as a minimally invasive and therapeutic management strategy for low-risk thyroid cancers (LRTCs).'], 'door': DOOR}

NK = 'geen kaart: '
# doi -> (kaart, besluit, reden)
B = {
 '10.1007/s12672-026-05280-x': ('hcc-ablatie', 'afgewezen', 'zwak bewijs: bibliometrische analyse van publicaties over recidief na thermale ablatie (969 artikelen), geen patientgegevens'),
 '10.1007/s00586-025-09733-9': ('biopsie', 'afgewezen', 'zwak bewijs: zelf aangepast hulpmiddel (cementduwer) voor botbiopsie, 60 tegen 60 patienten in een centrum zonder duidelijke randomisatie, eindpunten zijn punctietijd en opbrengst'),
 '10.1080/02656736.2026.2732510': (None, 'afgewezen', NK + 'hyperthermie met re-bestraling bij locoregionaal recidief mammacarcinoom (112 patienten), temperatuurmeting; geen ablatie'),
 '10.1186/s12885-026-16322-6': ('hcc-tace', 'afgewezen', 'zwak bewijs: retrospectieve vergelijking van 21 tegen 28 patienten met slechte performance status, zonder correctie voor verschillen; eindpunten ORR en PFS'),
 '10.1002/cnr2.70666': (None, 'afgewezen', 'buiten IR: dynamische leverfunctietests bij HCC, 13 patienten, vooral voor resectie'),
 '10.1016/j.compmedimag.2026.102714': ('hcc-ablatie', 'afgewezen', 'zwak bewijs: haalbaarheidsstudie van een mixed-reality navigatiesysteem bij 11 patienten, geen klinische uitkomsten'),
 '10.1007/s00261-026-05556-4': ('hcc-tace', 'afgewezen', 'buiten de kaartvraag: responsbeoordeling (LI-RADS TRA tegen mRECIST) bij 105 patienten na TACE, retrospectief; zegt niets over het effect van TACE zelf'),
 '10.57264/cer-2025-0144': ('hcc-tace', 'afgewezen', 'zwak bewijs: claimsgegevens (603 tegen 16.210 patienten), uitkomsten zijn gecodeerde bijwerkingen en kosten, geen overleving; belangen niet uit het abstract te beoordelen'),
 '10.3390/curroncol33050285': ('hcc-tare', 'afgewezen', 'geen uitkomsten: enquete onder CIRSE-leden over de praktijk van radio-embolisatie'),
 '10.1016/j.aohep.2026.102458': (None, 'afgewezen', NK + 'toegang tot HCC-behandelingen in Latijns-Amerika (enquete, 245 centra)'),
 '10.1245/s10434-026-19451-1': (None, 'afgewezen', NK + 'metastasegerichte therapie (metastasectomie, SBRT of RFA gepoold) bij oligometastatisch niercelcarcinoom, 133 patienten, retrospectief'),
 '10.1016/j.dld.2025.12.018': ('hcc-ablatie', 'afgewezen', 'buiten IR: serummarker (ASAP-score) voor vroeg recidief na complete respons op ablatie of TACE, 127 patienten, eencentrum, gepoold'),
 '10.1111/apt.70355': ('hcc-ablatie', 'afgewezen', 'buiten IR: serummetabolietsignaturen voor recidief na resectie of ablatie, 78 patienten, gepoold'),
 '10.1245/s10434-025-18696-6': ('crc-ablatie', 'afgewezen', 'buiten de kaartvraag: ctDNA als prognostische marker na resectie of ablatie bij 78 patienten uit CAIRO5, lokale behandelingen gepoold'),
 '10.4103/sjg.sjg_396_25': (None, 'afgewezen', NK + 'levertransplantatie bij HCC boven 65 jaar (244 patienten), ablatie of TACE alleen als voorbehandeling'),
 '10.1016/j.crad.2025.107124': ('rcc-ablatie', 'afgewezen', 'zwak bewijs: eenarmige serie van 30 patienten met als hoofdvraag stralingsdosis bij ultralage-dosis-CT; een jaar follow-up'),
 '10.1111/den.70241': ('tumorbloeding', 'afgewezen', 'zwak bewijs: pilot van 12 patienten met endo-echografisch geleide embolisatie van bloedende duodenumtumoren; endoscopisch en geen kaartinterventie'),
 '10.3389/fimmu.2026.1760329': ('hcc-ablatie', 'afgewezen', 'buiten IR: multi-omics van perifeer bloed bij 12 patienten na RFA'),
 DOI: (KAART, 'opgenomen', 'standpunt van de North American Society for Interventional Thyroidology (2026) over thermale ablatie bij laag-risico papillair schildkliercarcinoom; nieuwe vakverklaring naast het internationale consensus (2024) en ATA 2025; abstract zonder cijfers'),
 '10.1159/000546693': ('hcc-tace', 'afgewezen', 'geen klinische uitkomsten: voorkeursonderzoek (discrete keuze) bij 85 patienten en artsen over TACE plus systemische therapie'),
 '10.21037/hbsn-24-545': ('hcc-tace', 'afgewezen', 'narratief overzicht: concept van precision TACE door een expertpanel, geen eigen uitkomstgegevens'),
 '10.1007/s11604-026-01961-3': ('neurolyse', 'afgewezen', 'geen uitkomsten: enquete onder 1.087 IR-artsen in Japan over palliatieve procedures bij pijn'),
 '10.1007/s13193-026-02533-7': (None, 'afgewezen', 'case report: miltarterie-embolisatie bij refractair ascites na hemihepatectomie'),
 '10.1002/mp.70465': ('hcc-tare', 'afgewezen', 'zwak bewijs: dosimetrievergelijking bij 10 patienten, geen klinische uitkomsten'),
 '10.1007/s11912-026-01822-2': ('net-embolisatie', 'uitgesteld', 'narratief overzicht 2026 over interventie-oncologie bij neuro-endocriene levermetastasen; als overzichtsartikel mogelijk, referenties nog niet nagelopen op primaire studies die de kaart mist'),
 '10.11152/mu-4537': ('hcc-ablatie', 'afgewezen', 'zwak bewijs: RFA plus ethanolinjectie bij poorttrombus, 25 patienten, retrospectief, eenarmig'),
 '10.3389/fonc.2026.1776305': ('hcc-ablatie', 'afgewezen', 'zwak bewijs: TACE plus microwaveablatie bij 55 patienten, eenarmig, zonder vergelijkingsarm'),
 '10.3390/cancers18030514': ('hcc-tace', 'afgewezen', 'geen abstract: redactioneel voorwoord van een speciale uitgave over TACE'),
 '10.1177/13860291261491824': ('crc-ablatie', 'afgewezen', 'zwak bewijs: voorstudie van 20 patienten met contrastecho tijdens microwaveablatie, vooral technische beoordeling'),
 '10.7759/cureus.102262': ('hcc-ablatie', 'afgewezen', 'zwak bewijs: initiele ervaring met cone-beam-CT bij echogeleide microwaveablatie, kleine serie in een centrum'),
 '10.3760/cma.j.cn112138-20260604-00342': ('bot-ablatie', 'afgewezen', 'zwak bewijs: Chinese expertconsensus over een eigen apparaat (composite co-ablation) bij pijnlijke botmetastasen, zonder uitkomstgegevens in het abstract'),
 '10.1053/j.sult.2025.12.003': ('crc-ablatie', 'afgewezen', 'zwak bewijs: relatie tussen ablatiezone en energie bij microwaveablatie van colorectale levermetastasen (81 patienten), geen klinische uitkomst'),
 '10.3760/cma.j.cn112138-20260603-00338': ('sarcoom-lokaal', 'afgewezen', 'zwak bewijs: Chinese expertconsensus over co-ablation bij bot- en wekedelentumoren, perioperatieve begeleiding, zonder uitkomstgegevens'),
 '10.3760/cma.j.cn112138-20251230-00801': ('adrenal-ablatie', 'afgewezen', 'zwak bewijs: Chinese expertconsensus over een eigen co-ablationsysteem bij bijniertumoren, zonder uitkomstgegevens'),
 '10.3760/cma.j.cn501113-20260403-00138': ('hcc-ablatie', 'afgewezen', 'narratief overzicht van indicatie-uitbreiding van echogeleide ablatie bij levertumoren, geen eigen gegevens'),
 '10.1080/1750743x.2026.2775766': ('hcc-tace', 'afgewezen', 'buiten IR: immuunpopulaties in leverbiopten bij 13 patienten met TACE plus tremelimumab en durvalumab'),
 '10.1007/s00423-026-04106-2': (None, 'afgewezen', NK + 'chirurgische resectie van perihilair cholangiocarcinoom (53 patienten, gemodificeerde Nagoya-benadering); geen embolisatie'),
 '10.1016/j.neuchi.2026.101803': (None, 'afgewezen', NK + 'en-bloc chirurgie voor wervelmetastasen (overzicht)'),
 '10.17116/hirurgia202603149': (None, 'afgewezen', NK + 'endoscopische behandeling van ampulaire adenomen (86 patienten), benigne'),
 '10.1186/s13244-025-02179-z': (None, 'afgewezen', NK + 'stabiliteit van radiomics op CT bij longnodules'),
}


def schrijf(obj, pad):
    with open(pad, 'w') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write('\n')


def main():
    for k, (_, _, r) in B.items():
        if '\u2013' in r or '\u2014' in r:
            sys.exit('DASH IN REDEN ' + k)
    for t in (ROW_NL, ROW_EN, GL_NL, GL_EN):
        if '\u2013' in t or '\u2014' in t:
            sys.exit('DASH IN TEKST')
    items = {}
    for it in json.load(open('data/archief/grens.json'))['items']:
        if it.get('doi') and it['doi'].lower() in B:
            items.setdefault(it['doi'].lower(), it)
    miss = [k for k in B if k not in items]
    if miss:
        sys.exit('NIET IN grens.json: %s' % miss)

    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    vorige = {norm(r[2]) for r in c['nl']['guides']}
    if norm(URL) not in vorige:
        venue = 'Endocrine Practice · 2026'
        for lang, tekst in (('nl', ROW_NL), ('en', ROW_EN)):
            c[lang]['guides'].append([TITEL, venue, URL, tekst, 202605, 'Baldwin et al.'])
        print('guide toegevoegd')
    if URL not in c['nl']['gl_kort']:
        c['nl']['gl_kort'][URL] = GL_NL
        c['en']['gl_kort'][URL] = GL_EN
        print('gl_kort toegevoegd')
    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw = 0
    for doi, (kaart, besluit, reden) in B.items():
        it = items[doi]
        if doi in al_doi or (it.get('pmid') and str(it['pmid']) in al_pmid):
            continue
        rec = {'doi': doi}
        if it.get('pmid'):
            rec['pmid'] = str(it['pmid'])
        rec.update({'titel': it['titel'].rstrip('.'), 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(rec); nieuw += 1
    schrijf(g, 'pipeline/gezien.json')
    print('besluiten', len(B), 'nieuw', nieuw)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    pc['pubs'].setdefault(norm(URL), POP)
    schrijf(pc, 'pipeline/populatie-correcties.json')
    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    vc['pubs'].setdefault(norm(URL), {'vs': [], 'reden': 'standpunt zonder vergelijking', 'door': DOOR})
    schrijf(vc, 'pipeline/vergelijkingen-correcties.json')


if __name__ == '__main__':
    main()
