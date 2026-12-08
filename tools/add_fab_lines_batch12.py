#!/usr/bin/env python3
"""Batch 12 (8 Dec 2026): section C6 – India, Korea and Asian OSATs (Capacity.xlsx Sheet32–33): Tata Electronics, CG Semi, Kaynes Semicon,
UTAC, Nepes, SFA Semicon, LB Semicon. Owner site pages and dated releases, India Semiconductor Mission / PIB and PM India notices, each opened
8 Dec 2026 (LB Semicon and SFA Semicon owner pages read through the search index – the sites refused direct fetches). Not counted: Tata EMS plants,
Jiangsu nepes (associate per the work list, share not verified in opened owner sources), nepes materials campuses, SFA Semicon Suzhou (sold 7/2024),
UTAC sales offices and the former Malaysian plant, LB Semicon overseas offices. Capacities only where the owner or the public programme states them."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(HERE, 'data', 'fab_lines.json')
FL = json.load(open(P, encoding='utf-8')); G = FL['groups']; L_ = FL['lines']
def L(org, grp, line, kind, city, a2, lat, lon, place, src, oecd='in-production', wafer=None, node=None, model=None, chip=None, year=None, abroad=False):
    d = {'org': org, 'grp': grp, 'line': line, 'kind': kind, 'city': city, 'a2': a2, 'lat': lat, 'lon': lon, 'place': place, 'oecd': oecd, 'src': src}
    for k, v in (('wafer', wafer), ('node', node), ('model', model), ('chip', chip), ('year', year)):
        if v is not None: d[k] = v
    if abroad: d['abroad'] = True
    L_.append(d); return d
N0 = len(L_)
# ---------------- Tata Electronics (C6-1) ----------------
TE_FAB = 'https://tataelectronics.com/semiconductor-foundry'; TE_OSAT = 'https://www.tataelectronics.com/osat'
G['Tata Electronics'] = {'name': 'Tata Electronics (Tata Sons)', 'hq': 'IN', 'hq_a2': 'IN', 'model': 'foundry', 'src': TE_OSAT, 'year': 2026, 'orgs': ['IN:tata-electronics-private-limited-dholera'],
    'note': 'Owner foundry page: Dholera fab (Gujarat) – 300 mm, 28–110 nm analog and logic, planned 50 000 wafers per month, technology partner PSMC, being built; owner OSAT page: Vemgal (Karnataka) first commercial assembly & test facility operational since 12/2023 (ISO 9001), Jagiroad (Assam) high-volume greenfield facility on 171 acres, USD 3 bn+, construction progressing (pilot output reported 10/2026 in dated press); ISM / PIB approvals of 29 Feb 2024 (fab ₹91 000 crore, OSAT ₹27 000 crore – wire bond, flip chip, integrated systems packaging); EMS plants (Hosur, Narasapura) are not semiconductor sites; capacities only as stated by the owner and the programme'}
IT_TE = 'IN:tata-electronics-private-limited-dholera'
L(IT_TE, 'Tata Electronics', 'Dholera semiconductor fab (300 mm, 28–110 nm; planned 50 000 WSPM; partner PSMC)', 'fab', 'Dholera', 'IN', 22.25, 72.19, 'Dholera Special Investment Region, Gujarat', TE_FAB, oecd='under construction', wafer=300, node='28–110 nm', model='foundry', chip='logic')
L(IT_TE, 'Tata Electronics', 'Vemgal assembly & test – first commercial OSAT facility (operational since 12/2023)', 'osat', 'Vemgal', 'IN', 13.15, 78.05, 'Vemgal, Kolar district, Karnataka', TE_OSAT, model='OSAT', year=2023)
L(IT_TE, 'Tata Electronics', 'Jagiroad – TSAT high-volume greenfield OSAT (171 acres; wire bond, flip chip, ISP; construction progressing)', 'osat', 'Jagiroad', 'IN', 26.10, 92.22, 'Jagiroad, Morigaon district, Assam', TE_OSAT, oecd='under construction', model='OSAT')
# ---------------- CG Semi (C6-2) ----------------
CG_PIB = 'https://pib.gov.in/PressReleasePage.aspx?PRID=2281174'; CG_BW = 'https://www.businesswire.com/news/home/20250828997549/en'
G['CG Semi'] = {'name': 'CG Semi (CG Power, Renesas, Stars Microelectronics)', 'hq': 'IN', 'hq_a2': 'IN', 'model': 'OSAT', 'src': CG_BW, 'year': 2026, 'orgs': ['IN:cg-semi-private-limited-cg-power-osat'],
    'note': 'Owner release of 28 Aug 2025: G1 OSAT facility in Sanand launched (peak about 0.5 million units per day), G2 about 3 km away under construction with completion expected end of 2026 and 14.5 million units per day; PIB notice of 4 Jul 2026: commercial production commenced at G1; investment over ₹7 600 crore over five years; no WSPM published'}
IN_CG = 'IN:cg-semi-private-limited-cg-power-osat'
L(IN_CG, 'CG Semi', 'Sanand G1 OSAT (end-to-end assembly, packaging and test; about 0.5 M units/day; commercial production from 4 Jul 2026)', 'osat', 'Sanand', 'IN', 22.99, 72.38, 'Sanand GIDC, Gujarat', CG_PIB, model='OSAT', year=2026)
L(IN_CG, 'CG Semi', 'Sanand G2 high-volume OSAT (about 14.5 M units/day; completion expected end of 2026)', 'osat', 'Sanand', 'IN', 23.00, 72.41, 'Sanand, Gujarat', CG_BW, oecd='under construction', model='OSAT')
# ---------------- Kaynes Semicon (C6-3) ----------------
KS_PM = 'https://www.pmindia.gov.in/?p=16821372'
G['Kaynes Semicon'] = {'name': 'Kaynes Semicon (Kaynes Technology)', 'hq': 'IN', 'hq_a2': 'IN', 'model': 'OSAT', 'src': KS_PM, 'year': 2026, 'orgs': ['IN:kaynes-semicon-private-limited'],
    'note': 'PM India notice: Kaynes Semicon OSAT facility in Sanand inaugurated 31 Mar 2026 with commencement of production (₹3 300 crore ISM project; about 6.3 million chips per day at full capacity per the programme); first multi-chip modules shipped 10/2025; binding term sheet with Vishay Intertechnology of 12 Nov 2026 for a 49 % stake in Kaynes Semicon and a captive line (dated press); owner pages not opened in this session; no WSPM published'}
L('IN:kaynes-semicon-private-limited', 'Kaynes Semicon', 'Sanand OSAT (assembly, test, multi-chip modules; production from 31 Mar 2026; Vishay JV agreed 11/2026)', 'osat', 'Sanand', 'IN', 22.98, 72.40, 'Industrial Area II, Sanand, Gujarat', KS_PM, model='OSAT', year=2026)
# ---------------- UTAC (C6-4) ----------------
UT_GP = 'https://utacgroup.com/global-presence-excellence/'
G['UTAC'] = {'name': 'UTAC Group (UTAC Holdings)', 'hq': 'SG', 'hq_a2': 'SG', 'model': 'OSAT', 'src': UT_GP, 'year': 2026, 'orgs': [],
    'note': 'Owner Global Presence page: 10 manufacturing facilities – Singapore (Ang Mo Kio Street 65, Serangoon North Avenue 5, Ang Mo Kio Industrial Park 2), Thailand (UTAC Thai Bangkok and two Wellgrow Industrial Estate sites, Chachoengsao), China (Jinshan Shanghai, Yantai, Dongguan), Indonesia (Karawang); Pudong Shanghai, Taiwan, Japan, Korea, Switzerland and US entries are sales offices; the former Malaysian plant is no longer listed; privately held (Wise Road Capital since 2020), no radar organisation yet; no WSPM published'}
GU = 'GRP:UTAC'
L(GU, 'UTAC', 'United Test and Assembly Center – Ang Mo Kio Street 65 (assembly & test)', 'osat', 'Singapore', 'SG', 1.372, 103.846, 'Ang Mo Kio Street 65', UT_GP, model='OSAT')
L(GU, 'UTAC', 'United Test and Assembly Center – Serangoon North (assembly & test)', 'osat', 'Singapore', 'SG', 1.372, 103.872, 'Serangoon North Avenue 5', UT_GP, model='OSAT')
L(GU, 'UTAC', 'UTAC Manufacturing Services Singapore – Ang Mo Kio Industrial Park 2 (assembly & test; group headquarters)', 'osat', 'Singapore', 'SG', 1.381, 103.859, 'Ang Mo Kio Industrial Park 2', UT_GP, model='OSAT')
L(GU, 'UTAC', 'UTAC Thai – Bangkok (Bangna; assembly & test)', 'osat', 'Bangkok', 'TH', 13.67, 100.63, 'Lasalle Road, Bangna', UT_GP, model='OSAT')
L(GU, 'UTAC', 'UTAC Thai – Wellgrow Industrial Estate site 1, Chachoengsao (assembly & test)', 'osat', 'Bang Pakong', 'TH', 13.59, 100.95, 'Wellgrow Industrial Estate, Chachoengsao', UT_GP, model='OSAT')
L(GU, 'UTAC', 'UTAC Thai – Wellgrow Industrial Estate site 2, Chachoengsao (assembly & test)', 'osat', 'Bang Pakong', 'TH', 13.592, 100.96, 'Wellgrow Industrial Estate, Chachoengsao', UT_GP, model='OSAT')
L(GU, 'UTAC', 'UTAC Shanghai – Jinshan (assembly & test)', 'osat', 'Shanghai', 'CN', 30.74, 121.34, 'Jinshan District, Shanghai', UT_GP, model='OSAT')
L(GU, 'UTAC', 'UTAC Yantai (assembly & test)', 'osat', 'Yantai', 'CN', 37.52, 121.42, 'Economic and Technological Development Area, Yantai', UT_GP, model='OSAT')
L(GU, 'UTAC', 'UTAC Dongguan – Chang\'an (assembly & test)', 'osat', 'Dongguan', 'CN', 22.80, 113.80, 'Zhen An Hi-Tech Industrial Park, Chang\'an', UT_GP, model='OSAT')
L(GU, 'UTAC', 'PT UTAC Manufacturing Services Indonesia – Karawang (assembly & test; security and automotive)', 'osat', 'Karawang', 'ID', -6.35, 107.30, 'KIIC, Karawang, West Java', UT_GP, model='OSAT')
# ---------------- Nepes (C6-5) ----------------
NP_LOC = 'https://www.nepes.co.kr/en/company/place_local.php'; NP_CA = 'https://www.nepes.co.kr/en/company/place_chungan.php'
G['Nepes'] = {'name': 'Nepes Corporation (incl. nepes Laweh, nepes Ark, nepes hayyim)', 'hq': 'KR', 'hq_a2': 'KR', 'model': 'OSAT', 'src': NP_LOC, 'year': 2026, 'orgs': [],
    'note': 'Owner plants page: Cheongju Campus 1 Ochang (8-inch gold and solder bump, WLP), Cheongju Campus 2 Ochang HQ (12-inch solder bump, WLP; wafer and final test by nepes Ark; R&D), Cheongan Campus Goesan – nepes Laweh (600 mm FOPLP, world\'s first 600 mm panel fab, 2020–2021) and nepes Ark (test); overseas nepes hayyim Biñan, Philippines (FOWLP/PLP); Jiangsu nepes Huai\'an listed in the network but an associate per the work list (share not verified in opened owner sources) – not counted; Eumseong and Cheongan EM BU, iridos Cheongju 3 / Onsan = materials, nepes yahad = battery lead tabs – not counted; San Diego, San Jose, Jakarta = offices; strategic packaging partnership with HANA Micron announced 11/2026 (work list); no radar organisation yet; no WSPM published'}
GN = 'GRP:Nepes'
L(GN, 'Nepes', 'Cheongju Campus 1, Ochang – 8-inch gold and solder bumping, WLP', 'osat', 'Cheongju', 'KR', 36.72, 127.43, 'Gwahaksaneop 3-ro, Ochang', NP_LOC, model='OSAT')
L(GN, 'Nepes', 'Cheongju Campus 2, Ochang (HQ) – 12-inch solder bumping, WLP/FOWLP, wafer and final test (nepes Ark), R&D', 'osat', 'Cheongju', 'KR', 36.73, 127.44, 'Gwahaksaneop 2-ro, Ochang', NP_LOC, model='OSAT')
L(GN, 'Nepes', 'Cheongan Campus – nepes Laweh 600 mm FOPLP fab (volume production from 12/2021)', 'osat', 'Goesan', 'KR', 36.76, 127.72, 'Nepes-ro, Cheongan-myeon, Goesan', NP_CA, model='OSAT', year=2021)
L(GN, 'Nepes', 'Cheongan Campus – nepes Ark test site', 'test', 'Goesan', 'KR', 36.762, 127.73, 'Nepes-ro, Cheongan-myeon, Goesan', NP_LOC, model='OSAT')
L(GN, 'Nepes', 'nepes hayyim – Biñan, Laguna (fan-out wafer and panel level packaging)', 'osat', 'Biñan', 'PH', 14.30, 121.07, 'Laguna Technopark, Biñan', NP_LOC, model='OSAT')
# ---------------- SFA Semicon (C6-6) ----------------
SF_GN = 'https://www.sfasemicon.com.ph/global_network.php'; SF_CLK = 'https://tribune.net.ph/2026/12/06/semicon-firm-pours-p100-b-clark-expansion'
G['SFA Semicon'] = {'name': 'SFA Semicon', 'hq': 'KR', 'hq_a2': 'KR', 'model': 'OSAT', 'src': SF_GN, 'year': 2026, 'orgs': [],
    'note': 'Owner global network page (Philippine subsidiary site, read through the search index – direct fetch loops): Factory 1 Cheonan (headquarters; assembly & test), Factory 2 Cheonan (bumping, EDS, DPS), SFA Semicon Philippines Clark Freeport Zone (assembly & test, memory modules; delisted from PSE 12/2024, Phase 2 expansion in production 3/2026 per dated press); Clark expansion of over PHP 100 bn announced by Clark Development Corporation 6 Dec 2026 (dated press) – recorded as planned; SFA Semicon Suzhou sold 7/2024 – not counted; no radar organisation yet; no WSPM published'}
GS = 'GRP:SFA Semicon'
L(GS, 'SFA Semicon', 'Factory 1, Cheonan (headquarters; assembly & test)', 'osat', 'Cheonan', 'KR', 36.84, 127.13, 'Baekseokgongdan 7-ro, Seobuk-gu, Cheonan', SF_GN, model='OSAT')
L(GS, 'SFA Semicon', 'Factory 2, Cheonan (wafer bumping, EDS, die preparation)', 'osat', 'Cheonan', 'KR', 36.86, 127.12, '2gongdan 7-gil, Seobuk-gu, Cheonan', SF_GN, model='OSAT')
L(GS, 'SFA Semicon', 'SFA Semicon Philippines – Clark Freeport Zone (memory assembly & test, modules)', 'osat', 'Clark', 'PH', 15.19, 120.54, 'Panday Pira Avenue, Clark Freeport Zone, Pampanga', SF_GN, model='OSAT')
L(GS, 'SFA Semicon', 'Clark expansion (over PHP 100 bn; announced 6 Dec 2026)', 'osat', 'Clark', 'PH', 15.192, 120.542, 'Clark Freeport Zone, Pampanga', SF_CLK, oecd='planned', model='OSAT')
# ---------------- LB Semicon (C6-7) ----------------
LB_CO = 'https://www.lbsemicon.com/eng/company.lb'; LB_LU = 'https://www.lblusem.com/eng/company/location.html'
G['LB Semicon'] = {'name': 'LB Semicon (incl. former LB Lusem)', 'hq': 'KR', 'hq_a2': 'KR', 'model': 'OSAT', 'src': LB_CO, 'year': 2026, 'orgs': [],
    'note': 'Owner company page (read through the search index – site refused direct fetch): bumping, probe test, back-end and WLCSP for DDI, CIS, PMIC; Pyeongtaek headquarters plant (Cheongbuk) and Anseong plant (Gongdan 1-ro); LB Lusem location page: Gumi plant (4gongdan-ro 7-gil; driver IC bump, probe test, COF) – LB Lusem merged into LB Semicon 1 Feb 2025 (work list); US sales office and overseas offices not counted; no radar organisation yet; no WSPM published'}
GL = 'GRP:LB Semicon'
L(GL, 'LB Semicon', 'Pyeongtaek plant (headquarters; wafer bumping, RDL, WLCSP, probe test)', 'osat', 'Pyeongtaek', 'KR', 37.02, 127.02, 'Cheongbuksandan-ro, Cheongbuk-eup, Pyeongtaek', LB_CO, model='OSAT')
L(GL, 'LB Semicon', 'Anseong plant (bumping, probe test, back-end)', 'osat', 'Anseong', 'KR', 37.01, 127.19, 'Gongdan 1-ro, Anseong', LB_CO, model='OSAT')
L(GL, 'LB Semicon', 'Gumi plant – former LB Lusem (driver IC bumping, probe test, COF packaging)', 'osat', 'Gumi', 'KR', 36.11, 128.42, '4gongdan-ro 7-gil, Gumi', LB_LU, model='OSAT')
# cross-notes
G['HANA Micron']['note'] = (G['HANA Micron'].get('note') or '') + '; packaging partnership with Nepes announced 11/2026 (Nepes recorded as its own group, batch 12)'
G['Vishay']['note'] = (G['Vishay'].get('note') or '') + '; Kaynes Semicon JV (term sheet 12 Nov 2026, 49 % stake, captive line in Sanand) recorded under Kaynes Semicon'
FL['grp_names'].update({'Tata Electronics': 'Tata Electronics', 'CG Semi': 'CG Semi', 'Kaynes Semicon': 'Kaynes Semicon', 'UTAC': 'UTAC Group', 'Nepes': 'Nepes', 'SFA Semicon': 'SFA Semicon', 'LB Semicon': 'LB Semicon'})
FL['src'].append(['Owner-source research C6-1 to C6-7 (India, Korea and Asian OSATs), 8 Dec 2026 (Capacity.xlsx Sheet32–33): owner site pages, dated releases and India Semiconductor Mission / PIB notices per row, each opened 8 Dec 2026', ''])
keys = set()
for l in L_:
    k = (l['grp'], l['line']); assert k not in keys, k; keys.add(k)
    assert l['oecd'] in ('in-production', 'under construction', 'planned'), l
    assert l['kind'] in ('fab', 'osat', 'test', 'wafer', 'research'), l
    assert l['src'].startswith('https://'), l
    assert l['grp'] in G, l
json.dump(FL, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines', N0, '->', len(L_), '; groups', len(G))
from collections import Counter
print(Counter(l['oecd'] for l in L_), Counter(l['kind'] for l in L_), sum(1 for l in L_ if l['org'].startswith('GRP:')), 'GRP lines')
