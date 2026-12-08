#!/usr/bin/env python3
"""Batch 5 (8 Dec 2026): section B documents B13-B16 (Analog Devices, Skyworks incl. Qorvo, Vanguard VIS) delivered on Sheet17
of Drive _____RADAR/Capacity/Capacity.xlsx. Owner filings and pages only (ADI 10-K FY2025 + ESG report 2025; Skyworks 10-K FY2026;
VIS fab-capacity page + VSMC opening release on nxp.com), opened 8 Dec 2026."""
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
# ---------------- Analog Devices (B13) ----------------
ADI_10K = 'https://www.sec.gov/Archives/edgar/data/6281/000000628125000153/adi-20251101.htm'; ADI_ESG = 'https://www.analog.com/media/en/company-csr/2025-esg-report.pdf'
G['Analog Devices'] = {'name': 'Analog Devices', 'hq': 'US', 'hq_a2': 'US', 'model': 'IDM', 'src': ADI_10K, 'year': 2026,
    'orgs': ['US:analog-devices-inc-adi', 'IE:analog-devices-international-adi-limeric'], 'nofab': ['DE-BY:analog-devices-gmbh-nemecka-centrala', 'MY:analog-devices-adi-penang'],
    'note': 'Form 10-K FY2025: four internal wafer fabs (Wilmington, Camas, Beaverton, Limerick), wafer sort & test in the Philippines and Thailand; Penang (assembly, sort, test) sold in May 2026 (ESG Report 2025) – not counted; Chelmsford = assembly & test per the ESG footprint map; more than half of wafers from foundries; Asia as group-level lines'}
US_ADI = 'US:analog-devices-inc-adi'
L(US_ADI, 'Analog Devices', 'Wilmington wafer fab', 'fab', 'Wilmington', 'US', 42.56, -71.17, 'Wilmington, Massachusetts', ADI_10K, model='IDM', chip='analog')
L(US_ADI, 'Analog Devices', 'Camas wafer fab', 'fab', 'Camas', 'US', 45.59, -122.42, 'Camas, Washington', ADI_10K, model='IDM', chip='analog')
L(US_ADI, 'Analog Devices', 'Beaverton wafer fab', 'fab', 'Beaverton', 'US', 45.49, -122.80, 'Beaverton, Oregon', ADI_10K, model='IDM', chip='analog')
L(US_ADI, 'Analog Devices', 'Chelmsford assembly & test', 'osat', 'Chelmsford', 'US', 42.60, -71.37, 'Chelmsford, Massachusetts', ADI_ESG, model='IDM')
L('IE:analog-devices-international-adi-limeric', 'Analog Devices', 'Limerick wafer fab', 'fab', 'Limerick', 'IE', 52.64, -8.66, 'Raheen Business Park', ADI_10K, model='IDM', chip='analog')
L('GRP:Analog Devices', 'Analog Devices', 'Cavite wafer sort & test', 'test', 'General Trias', 'PH', 14.39, 120.88, 'Gateway Business Park, Cavite', ADI_10K, model='IDM')
L('GRP:Analog Devices', 'Analog Devices', 'Chonburi wafer sort & test', 'test', 'Chonburi', 'TH', 13.32, 101.10, 'Amata City Chonburi', ADI_10K, model='IDM')
# ---------------- Skyworks incl. Qorvo (B14 + B15) ----------------
SW_10K = 'https://www.sec.gov/Archives/edgar/data/4127/000000412726000055/swks-20261002.htm'
G['Skyworks'] = {'name': 'Skyworks Solutions (incl. Qorvo from 5 Oct 2026)', 'hq': 'US', 'hq_a2': 'US', 'model': 'IDM', 'src': SW_10K, 'year': 2026,
    'orgs': ['US:skyworks-solutions-inc', 'US:qorvo-inc'],
    'note': 'Form 10-K FY2026 (after the Qorvo combination of 5 Oct 2026): fabs Newbury Park, Woburn (closure planned, consolidation into Newbury Park), Osaka (filter wafer processing), Hillsboro and Richardson (ex-Qorvo); packaging & test Mexicali, Singapore (sublease to 7/2030), Nuremberg (ex-Qorvo); sold or closed and not counted: Greensboro NC fab (sold 4Q FY2026), Apopka, Costa Rica, Beijing and Dezhou'}
US_SW = 'US:skyworks-solutions-inc'; US_QV = 'US:qorvo-inc'
L(US_SW, 'Skyworks', 'Newbury Park wafer fab', 'fab', 'Newbury Park', 'US', 34.18, -118.91, 'Newbury Park, California', SW_10K, model='IDM', chip='analog')
L(US_SW, 'Skyworks', 'Woburn wafer fab (closure planned, consolidation into Newbury Park)', 'fab', 'Woburn', 'US', 42.48, -71.15, 'Woburn, Massachusetts', SW_10K, model='IDM', chip='analog')
L('GRP:Skyworks', 'Skyworks', 'Osaka wafer processing (SAW/TC-SAW/BAW filters)', 'fab', 'Osaka', 'JP', 34.69, 135.50, 'Osaka', SW_10K, model='IDM', chip='others')
L('GRP:Skyworks', 'Skyworks', 'Mexicali packaging, assembly & test', 'osat', 'Mexicali', 'MX', 32.62, -115.45, 'Mexicali, Baja California', SW_10K, model='IDM')
L('GRP:Skyworks', 'Skyworks', 'Singapore packaging, assembly & test (filters)', 'osat', 'Singapore', 'SG', 1.35, 103.82, 'Singapore', SW_10K, model='IDM')
L(US_QV, 'Skyworks', 'Hillsboro wafer fab (ex-Qorvo)', 'fab', 'Hillsboro', 'US', 45.52, -122.99, 'Hillsboro, Oregon', SW_10K, model='IDM', chip='analog')
L(US_QV, 'Skyworks', 'Richardson wafer fab (ex-Qorvo; BAW, RF GaN, GaAs)', 'fab', 'Richardson', 'US', 32.95, -96.73, 'Richardson, Texas', SW_10K, model='IDM', chip='analog')
L('GRP:Skyworks', 'Skyworks', 'Nuremberg packaging & test (ex-Qorvo)', 'osat', 'Nuremberg', 'DE', 49.45, 11.08, 'Nuremberg', SW_10K, model='IDM')
# ---------------- Vanguard (VIS) (B16) ----------------
VIS_CAP = 'https://www.vis.com.tw/en/tech_manufacturing_fab'; VSMC = 'https://www.nxp.com/company/about-nxp/newsroom/NW-VSMC-V4'
G['VIS'] = {'name': 'Vanguard International Semiconductor (VIS)', 'hq': 'TW', 'hq_a2': 'TW', 'model': 'foundry', 'src': VIS_CAP, 'year': 2026, 'orgs': ['TW:vanguard-international-semiconductor-cor'],
    'note': 'Owner fab-capacity page: five 8-inch fabs (four in Taiwan, one in Singapore), 3.30 million 8-inch wafers in 2026; VSMC Tampines (JV 60 % VIS / 40 % NXP, 300 mm): grand opening 28 Sep 2026, risk production, volume production from 1Q 2027, 44 000 wafers/month by 2029 – counted here (majority owner), not under NXP'}
TW_VIS = 'TW:vanguard-international-semiconductor-cor'; HS = (24.7785, 121.0121, 'Hsinchu Science Park')
L(TW_VIS, 'VIS', 'Fab 1 Hsinchu', 'fab', 'Hsinchu', 'TW', *HS, VIS_CAP, wafer=200, model='foundry', chip='analog')
L(TW_VIS, 'VIS', 'Fab 2 Hsinchu', 'fab', 'Hsinchu', 'TW', *HS, VIS_CAP, wafer=200, model='foundry', chip='analog')
L(TW_VIS, 'VIS', 'Fab 3 Taoyuan (Luzhu)', 'fab', 'Taoyuan', 'TW', 25.05, 121.29, 'Luzhu, Taoyuan', VIS_CAP, wafer=200, model='foundry', chip='analog')
L(TW_VIS, 'VIS', 'Fab 5 Hsinchu', 'fab', 'Hsinchu', 'TW', *HS, VIS_CAP, wafer=200, model='foundry', chip='analog', year=2023)
L('GRP:VIS', 'VIS', 'Fab VS1 Singapore (ex-Fab 3E)', 'fab', 'Singapore', 'SG', 1.37, 103.94, 'Tampines', VIS_CAP, wafer=200, model='foundry', chip='analog')
L('GRP:VIS', 'VIS', 'VSMC Tampines 300 mm fab (JV with NXP; risk production 9/2026, volume 1Q 2027)', 'fab', 'Singapore', 'SG', 1.37, 103.94, 'Tampines', VSMC, wafer=300, node='130–40 nm', model='foundry', chip='analog', year=2027)
# NXP note: VSMC now counted under VIS
G['NXP']['note'] = (G['NXP'].get('note') or '').replace('VSMC 40 % nepočítán', 'VSMC (40 %) counted under VIS').replace('VSMC', 'VSMC (40 %, counted under VIS)') if 'VSMC' in (G['NXP'].get('note') or '') else (G['NXP'].get('note') or '') + '; VSMC Singapore (40 %) counted under VIS'
FL['grp_names'].update({'Analog Devices': 'Analog Devices', 'Skyworks': 'Skyworks Solutions (incl. Qorvo)', 'VIS': 'Vanguard International Semiconductor'})
FL['src'].append(['Owner-source research B13-B16, 8 Dec 2026 (Capacity.xlsx Sheet17: Analog Devices, Skyworks, Qorvo, VIS)', ''])
keys = set()
for l in L_:
    k = (l['grp'], l['line']); assert k not in keys, k; keys.add(k)
    assert l['oecd'] in ('in-production', 'under construction', 'planned'), l
    assert l['kind'] in ('fab', 'osat', 'test', 'wafer', 'research'), l
    assert l['src'].startswith('https://'), l
json.dump(FL, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines', N0, '->', len(L_), '; groups', len(G)); print('NXP note:', G['NXP']['note'][:300])
from collections import Counter
print(Counter(l['oecd'] for l in L_), Counter(l['kind'] for l in L_), sum(1 for l in L_ if l['org'].startswith('GRP:')), 'GRP lines')
