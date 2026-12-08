#!/usr/bin/env python3
"""Batch 2 (8 Dec 2026): reconciliation with the owner-source lists in Drive _____RADAR/Capacity/Capacity.xlsx (Gemini research,
13 documents; Micron / GlobalFoundries / UMC sheets missing). Only rows whose source is the owner's own site, filing or dated
release are taken; nothing estimated. New: group-level lines ('GRP:<group>') for sites in countries without a radar organisation
(KR, SG, TH, HU, ID, MX, VN, CR, MT, MA, PH) so the owner's whole list is covered; they sit on the map and in the OECD counts,
not in the Organisations tab."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(HERE, 'data', 'fab_lines.json')
FL = json.load(open(P, encoding='utf-8')); G = FL['groups']; L_ = FL['lines']
def find(grp, line):
    r = [l for l in L_ if l['grp'] == grp and l['line'] == line]; assert len(r) == 1, (grp, line, len(r)); return r[0]
def drop(grp, line): L_.remove(find(grp, line))
def L(org, grp, line, kind, city, a2, lat, lon, place, src, oecd='in-production', wafer=None, node=None, model=None, chip=None, year=None, abroad=False):
    d = {'org': org, 'grp': grp, 'line': line, 'kind': kind, 'city': city, 'a2': a2, 'lat': lat, 'lon': lon, 'place': place, 'oecd': oecd, 'src': src}
    for k, v in (('wafer', wafer), ('node', node), ('model', model), ('chip', chip), ('year', year)):
        if v is not None: d[k] = v
    if abroad: d['abroad'] = True
    L_.append(d); return d
NEW0 = len(L_)
# ---------------- Samsung ----------------
SAM = 'https://semiconductor.samsung.com/foundry/manufacturing/manufacturing-sites/'; SAM_NET = 'https://semiconductor.samsung.com/about-us/global-network/'
G['Samsung'].update({'hq_a2': 'KR', 'pending': 'Hwaseong memory fabs are listed by the owner as one campus (one record); Korean sites are group-level lines until the KR radar exists', 'src': SAM})
find('Samsung', 'Taylor Fab 1')['src'] = 'https://semiconductor.samsung.com/sas/local-news/building-a-community-inside-samsungs-taylor-campus/'
find('Samsung', 'Taylor Fab 2')['src'] = 'https://semiconductor.samsung.com/sas/company/taylor/'
find('Samsung', "Xi'an NAND fab (X1)")['src'] = 'https://news.samsung.com/global/samsung-announces-operation-of-its-memory-facility-in-xian-china'
L('CN:samsung-china-semiconductor-co-ltd-xi-an', 'Samsung', "Xi'an NAND fab (X2)", 'fab', "Xi'an", 'CN', 34.1300, 108.9900, "Xi'an High-tech Zone", 'https://www.samsungena.com/en/business/project-template?idx=77', wafer=300, model='IDM', chip='memory')
GI = (37.2300, 127.1200, 'Giheung campus'); HW = (37.2000, 127.0700, 'Hwaseong campus'); PT = (37.0200, 127.0500, 'Pyeongtaek campus (Godeok)')
L('GRP:Samsung', 'Samsung', 'Giheung 6 Line', 'fab', 'Yongin', 'KR', *GI, SAM, wafer=200, model='foundry', chip='others')
L('GRP:Samsung', 'Samsung', 'Giheung S1', 'fab', 'Yongin', 'KR', *GI, SAM, wafer=300, model='foundry', chip='logic')
L('GRP:Samsung', 'Samsung', 'Giheung NRD-K (R&D fab)', 'research', 'Yongin', 'KR', *GI, 'https://news.samsung.com/global/samsung-reaches-key-milestone-at-new-semiconductor-rd-complex', model='IDM', year=2025)
L('GRP:Samsung', 'Samsung', 'Hwaseong S3', 'fab', 'Hwaseong', 'KR', *HW, SAM, wafer=300, model='foundry', chip='logic')
L('GRP:Samsung', 'Samsung', 'Hwaseong V1 (EUV)', 'fab', 'Hwaseong', 'KR', *HW, 'https://semiconductor.samsung.com/news-events/tech-blog/samsung-electronics-begins-mass-production-at-new-euv-manufacturing-line/', wafer=300, node='7 nm (EUV)', model='foundry', chip='logic', year=2020)
L('GRP:Samsung', 'Samsung', 'Hwaseong memory fabs (campus)', 'fab', 'Hwaseong', 'KR', *HW, SAM_NET, wafer=300, model='IDM', chip='memory')
L('GRP:Samsung', 'Samsung', 'Pyeongtaek P1', 'fab', 'Pyeongtaek', 'KR', *PT, 'https://news.samsung.com/global/samsung-electronics-begins-mass-production-at-new-semiconductor-plant-in-pyeongtaek-south-korea', wafer=300, model='IDM', chip='memory', year=2017)
L('GRP:Samsung', 'Samsung', 'Pyeongtaek P2', 'fab', 'Pyeongtaek', 'KR', *PT, 'https://news.samsung.com/global/samsung-announces-new-nand-flash-facility-to-address-future-data-center-and-mobile-demands', wafer=300, model='IDM', chip='memory')
L('GRP:Samsung', 'Samsung', 'Pyeongtaek P3 (incl. S5)', 'fab', 'Pyeongtaek', 'KR', *PT, 'https://news.samsung.com/global/samsung-electronics-to-boost-investment-in-logic-chip-businesses-to-krw-171-trillion-by-2030', wafer=300, model='IDM', chip='memory')
L('GRP:Samsung', 'Samsung', 'Pyeongtaek P4', 'fab', 'Pyeongtaek', 'KR', *PT, 'https://www.samsungcnt.com/file/down.do?id=c16f8a26-e935-4520-8132-68c100cdac27', oecd='under construction', model='IDM')
L('GRP:Samsung', 'Samsung', 'Pyeongtaek P5', 'fab', 'Pyeongtaek', 'KR', *PT, 'https://www.samsungcnt.com/file/down.do?id=c16f8a26-e935-4520-8132-68c100cdac27', oecd='under construction', model='IDM')
L('GRP:Samsung', 'Samsung', 'Onyang back-end (TSP)', 'osat', 'Asan', 'KR', 36.7900, 127.0000, 'Onyang campus', SAM_NET, model='IDM')
L('GRP:Samsung', 'Samsung', 'Cheonan back-end (TSP)', 'osat', 'Cheonan', 'KR', 36.8700, 127.1700, 'Cheonan campus', SAM_NET, model='IDM')
L('GRP:Samsung', 'Samsung', 'Suzhou back-end (SESS)', 'osat', 'Suzhou', 'CN', 31.2700, 120.6300, 'Wuzhong District', SAM_NET, model='IDM')
# ---------------- SK hynix ----------------
HX = 'https://news.skhynix.com/en/one-team-spirit-vision-for-a-tech-revolution/'; HX_INV = 'https://news.skhynix.com/en/fab-facility-investment-2026/'; HX_NET = 'https://www.skhynix.com/company/UI-FR-CP06/'
G['SK hynix'].update({'hq_a2': 'KR', 'pending': 'Dalian Fab 2: construction resumption reported by Korean press only, not confirmed by the owner (fact page 1 Oct 2026) – not counted; Korean sites are group-level lines until the KR radar exists', 'src': HX_NET})
w = find('SK hynix', 'Wuxi DRAM fab'); w['line'] = 'Wuxi C2'; w['src'] = 'https://news.skhynix.com/en/sk-hynix-completes-expanded-fab-c2f-in-wuxi-china/'
L('CN:sk-hynix-semiconductor-china-ltd-wuxi-dr', 'SK hynix', 'Wuxi C2F', 'fab', 'Wuxi', 'CN', 31.5200, 120.3600, 'Wuxi New District', 'https://news.skhynix.com/en/sk-hynix-completes-expanded-fab-c2f-in-wuxi-china/', wafer=300, model='IDM', chip='memory', year=2019)
find('SK hynix', 'Dalian NAND fab 1')['src'] = 'https://news.skhynix.com/en/sk-hynix-completes-the-first-phase-of-intel-nand-and-ssd-business-acquisition/'
find('SK hynix', 'West Lafayette advanced packaging')['src'] = 'https://news.skhynix.com/en/groundbreaking-ceremony-in-indiana/'
IC = (37.2700, 127.4300, 'Icheon campus'); CJ = (36.6300, 127.4300, 'Cheongju campus'); YI = (37.1800, 127.3600, 'Yongin semiconductor cluster')
for ln, yr in (('Icheon M10', 2004), ('Icheon M14', 2014), ('Icheon M16', 2021)):
    L('GRP:SK hynix', 'SK hynix', ln, 'fab', 'Icheon', 'KR', *IC, HX if ln != 'Icheon M16' else 'https://news.skhynix.com/en/semiconductor-101-sk-hynix-on-where-chips-are-made-and-used/', wafer=300, model='IDM', chip='memory', year=yr)
L('GRP:SK hynix', 'SK hynix', 'Icheon P&T (back-end)', 'osat', 'Icheon', 'KR', *IC, HX_NET, model='IDM')
for ln, yr in (('Cheongju M11', 2008), ('Cheongju M12', 2012), ('Cheongju M15', 2018)):
    L('GRP:SK hynix', 'SK hynix', ln, 'fab', 'Cheongju', 'KR', *CJ, HX, wafer=300, model='IDM', chip='memory', year=yr)
L('GRP:SK hynix', 'SK hynix', 'Cheongju M15X', 'fab', 'Cheongju', 'KR', *CJ, 'https://news.skhynix.com/en/q3-2026-business-results/', wafer=300, model='IDM', chip='memory', year=2026)
L('GRP:SK hynix', 'SK hynix', 'Cheongju M17', 'fab', 'Cheongju', 'KR', *CJ, HX_INV, oecd='planned', wafer=300, model='IDM', chip='memory', year=2026)
L('GRP:SK hynix', 'SK hynix', 'Yongin Y1', 'fab', 'Yongin', 'KR', *YI, HX_INV, oecd='under construction', wafer=300, model='IDM', chip='memory')
L('GRP:SK hynix', 'SK hynix', 'Yongin Y2', 'fab', 'Yongin', 'KR', *YI, HX_INV, oecd='planned', wafer=300, model='IDM', chip='memory', year=2026)
L('GRP:SK hynix', 'SK hynix', 'Chongqing back-end', 'osat', 'Chongqing', 'CN', 29.6000, 106.3000, 'Xiyong Comprehensive Bonded Zone', HX_NET, model='IDM')
# ---------------- Intel ----------------
IN_GM = 'https://www.intel.com/content/www/us/en/newsroom/resources/global-manufacturing.html'; IN_AZ = 'https://www.intel.com/content/www/us/en/newsroom/resources/press-kit-intel-builds-arizona.html'
IN_IE = 'https://www.intel.com/content/www/us/en/newsroom/news/co-invest-program-news-2024.html'; IN_IL = 'https://www.intel.com/content/www/us/en/corporate-responsibility/intel-in-israel.html'
IN_F9 = 'https://download.intel.com/newsroom/archive/2025/en-us-2024-01-24-intel-opens-fab-9-in-new-mexico.pdf'; IN_FM = 'https://www.intel.com/content/www/us/en/foundry/manufacturing.html'
IN_CSR = 'https://www.intel.com/content/dam/www/central-libraries/us/en/documents/2026-08/csr-2025-26-full-report.pdf'
G['Intel'].update({'hq_a2': 'US', 'pending': 'Jerusalem is an R&D centre, not a fab (owner); Magdeburg and Wroclaw cancelled 24 Jul 2025; Costa Rica assembly/test being consolidated into Vietnam and Malaysia by end 2026', 'src': IN_GM})
OR = (45.5400, -122.9600, 'Ronler Acres, Hillsboro'); AZ = (33.2420, -111.8850, 'Ocotillo campus, Chandler'); OH = (40.1150, -82.7650, 'Ohio One campus, Licking County')
for ln in ('D1X Oregon', 'D1D Oregon'): find('Intel', ln)['src'] = IN_GM
L('US:intel-corporation', 'Intel', 'D1C Oregon', 'fab', 'Hillsboro', 'US', *OR, IN_GM, wafer=300, model='IDM', chip='logic')
for ln in ('Fab 12 Arizona', 'Fab 22 Arizona', 'Fab 32 Arizona', 'Fab 42 Arizona', 'Fab 62 Arizona'): find('Intel', ln)['src'] = IN_AZ
find('Intel', 'Fab 52 Arizona')['src'] = 'https://www.intel.com/content/www/us/en/newsroom/news/client-computing/intel-unveils-panther-lake-architecture-first-ai-pc-platform-built-on-18a.html'
L('US:intel-corporation', 'Intel', 'ATTD Chandler (assembly & test development)', 'osat', 'Chandler', 'US', *AZ, IN_AZ, model='IDM')
f9 = find('Intel', 'Fab 9 New Mexico'); f9.update({'kind': 'osat', 'line': 'Fab 9 New Mexico (advanced packaging)', 'src': IN_F9, 'year': 2024}); f9.pop('wafer', None); f9.pop('chip', None)
find('Intel', 'Fab 11X New Mexico')['src'] = IN_F9
drop('Intel', 'Ohio One')
L('US:intel-corporation', 'Intel', 'Ohio One Mod 1', 'fab', 'New Albany', 'US', *OH, 'https://www.intel.com/content/www/us/en/newsroom/news/corporate/ohio-one-construction-timeline-update.html', oecd='under construction', wafer=300, model='IDM', chip='logic')
L('US:intel-corporation', 'Intel', 'Ohio One Mod 2', 'fab', 'New Albany', 'US', *OH, 'https://www.intel.com/content/www/us/en/newsroom/news/corporate/ohio-one-construction-timeline-update.html', oecd='under construction', wafer=300, model='IDM', chip='logic')
f24 = find('Intel', 'Fab 24 Leixlip'); f24.update({'src': IN_IE, 'node': '14 nm'})
f34 = find('Intel', 'Fab 34 Leixlip'); f34.update({'src': IN_IE, 'node': 'Intel 4 / Intel 3'})
f28 = find('Intel', 'Fab 28 Kiryat Gat'); f28.update({'src': IN_IL, 'node': 'Intel 7'})
f38 = find('Intel', 'Fab 38 Kiryat Gat'); f38.update({'oecd': 'planned', 'line': 'Fab 38 Kiryat Gat (paused)', 'src': 'https://www.intel.com/content/www/us/en/newsroom/news/updates-intel-10-largest-construction-projects.html'})
drop('Intel', 'Jerusalem fab')
for ln in ('Penang assembly & test', 'Chengdu assembly & test'): find('Intel', ln)['src'] = IN_FM
L('US:intel-corporation', 'Intel', 'Ho Chi Minh City assembly & test (IPV)', 'osat', 'Ho Chi Minh City', 'VN', 10.8500, 106.7900, 'Saigon Hi-Tech Park', IN_FM, model='IDM', abroad=True)
L('US:intel-corporation', 'Intel', 'Costa Rica assembly & test (closing by end 2026)', 'osat', 'Belén', 'CR', 9.9900, -84.1900, 'Belén, Heredia', IN_CSR, model='IDM', abroad=True)
# ---------------- SMIC (statuses from HKEX annual / ESG reports) ----------------
AR25 = 'https://www.hkexnews.hk/listedco/listconews/sehk/2026/0408/2026040801181.pdf'; ESG25 = 'https://www.hkexnews.hk/listedco/listconews/sehk/2026/0326/2026032601632.pdf'
G['SMIC'].update({'hq_a2': 'CN', 'src': AR25})
for ln in ('Shanghai 300 mm fab', 'Shanghai 200 mm fab', 'Shanghai JV 300 mm fab (SMSC)', 'Tianjin 200 mm fab', 'Shenzhen 200 mm fab'): find('SMIC', ln)['src'] = AR25
for ln in ('Beijing 300 mm fab (B1)', 'Beijing majority-owned 300 mm fab (SMNC)'): find('SMIC', ln)['src'] = ESG25
x = find('SMIC', 'Shanghai Lingang 300 mm fab'); x.update({'line': 'Shanghai Lingang 300 mm fab (SMOC)', 'oecd': 'in-production', 'src': ESG25, 'node': '28 nm and above'})
x = find('SMIC', 'Beijing new 300 mm fab (SMBC)'); x.update({'oecd': 'in-production', 'src': ESG25, 'node': '28 nm and above'})
x = find('SMIC', 'Shenzhen 300 mm fab'); x.update({'oecd': 'in-production', 'src': 'https://www.hkexnews.hk/listedco/listconews/sehk/2025/0409/2025040900322.pdf', 'node': '28 nm and above'})
x = find('SMIC', 'Tianjin 300 mm fab'); x.update({'line': 'Tianjin 300 mm fab (SMTC)', 'src': 'https://www1.hkexnews.hk/listedco/listconews/sehk/2022/0826/2022082601080.pdf', 'node': '28–180 nm'})
# ---------------- Infineon ----------------
IFX_AR = 'https://www.infineon.com/assets/row/public/documents/corporate/investors/annual-reports/2026/2026-annual-report-v01-00-en.pdf'
IFX_BR = 'https://www.infineon.com/assets/row/public/documents/corporate/company/sustainability/2025-07-empowering-resilience-brochure.pdf'
IFX_DIP = 'https://www.infineon.com/assets/row/public/documents/corporate/investors/fixed-income/infineon-dip-update-2025-base-prospectus-final-5-february-2025-v01-00-en.pdf'
G['Infineon']['orgs'] += ['DE-BY:infineon-technologies-ag', 'CN:infineon-technologies-china-co-ltd-wuxi-', 'US:infineon-technologies-americas-corp']
G['Infineon'].update({'hq_a2': 'DE', 'pending': 'Mesa (US) appears in one version of the Q4 FY2026 presentation and not in the other – not counted; Tijuana back-end being transferred (2 Jun 2026); Austin Fab 25 sold to SkyWater 30 Jun 2025, Cheonan and Cavite sold to ASE 1 Aug 2024', 'src': IFX_AR})
find('Infineon', 'Smart Power Fab Dresden')['src'] = 'https://www.infineon.com/press-release/2026/ifxpr202607-117'
find('Infineon', 'Villach 300 mm thin-wafer fab')['src'] = IFX_AR
v = find('Infineon', 'Villach SiC / GaN fab'); v.update({'src': 'https://www.infineon.com/press-release/2026/infpr202611-028', 'wafer': 200})
k = find('Infineon', 'Kulim 200 mm fab'); k.update({'line': 'Kulim 200 mm fab (modules 1–2)', 'src': IFX_DIP})
k3 = find('Infineon', 'Kulim 3 SiC power fab'); k3.update({'line': 'Kulim 3 SiC power fab (phase 1)', 'src': 'https://www.infineon.com/press-release/2025/infxx202502-055'})
L('MY:infineon-technologies-kulim-sdn-bhd', 'Infineon', 'Kulim 3 SiC power fab (phase 2)', 'fab', 'Kulim', 'MY', 5.3900, 100.5500, 'Kulim Hi-Tech Park', 'https://www.infineon.com/assets/row/public/documents/corporate/media-book-kulim-3.pdf', oecd='planned', wafer=200, model='IDM', chip='analog')
find('Infineon', 'Melaka back-end')['src'] = IFX_BR
L('DE-BY:infineon-technologies-ag', 'Infineon', 'Regensburg fab (front-end + back-end)', 'fab', 'Regensburg', 'DE', 49.0300, 12.1000, 'Regensburg', IFX_BR, model='IDM', chip='analog')
L('DE-BY:infineon-technologies-ag', 'Infineon', 'Warstein back-end (power modules)', 'osat', 'Warstein', 'DE', 51.4500, 8.3500, 'Warstein', IFX_AR, model='IDM')
L('DE-BY:infineon-technologies-ag', 'Infineon', 'Cegléd back-end', 'osat', 'Cegléd', 'HU', 47.1700, 19.8000, 'Cegléd', IFX_AR, model='IDM', abroad=True)
L('DE-BY:infineon-technologies-ag', 'Infineon', 'Batam back-end', 'osat', 'Batam', 'ID', 1.1200, 104.0300, 'Batam', IFX_BR, model='IDM', abroad=True)
L('DE-BY:infineon-technologies-ag', 'Infineon', 'Singapore back-end (test)', 'osat', 'Singapore', 'SG', 1.3300, 103.8800, 'Kallang', IFX_BR, model='IDM', abroad=True)
L('DE-BY:infineon-technologies-ag', 'Infineon', 'Samut Prakan back-end (Bangkok)', 'osat', 'Samut Prakan', 'TH', 13.6000, 100.7500, 'Samut Prakan', 'https://www.infineon.com/press-release/2026/infpr202610-144', model='IDM', year=2026, abroad=True)
L('DE-BY:infineon-technologies-ag', 'Infineon', 'Tijuana back-end (being transferred)', 'osat', 'Tijuana', 'MX', 32.5000, -116.9500, 'Tijuana', 'https://www.infineon.com/press-release/2026/infxx202606-105', model='IDM', abroad=True)
L('CN:infineon-technologies-china-co-ltd-wuxi-', 'Infineon', 'Wuxi back-end', 'osat', 'Wuxi', 'CN', 31.5200, 120.3600, 'Wuxi New District', IFX_BR, model='IDM')
L('US:infineon-technologies-americas-corp', 'Infineon', 'Leominster back-end', 'osat', 'Leominster', 'US', 42.5300, -71.7600, 'Leominster, Massachusetts', IFX_BR, model='IDM')
# ---------------- ST ----------------
ST_PR = 'https://newsroom.st.com/media-center/press-item.html/c3330.html'; ST_SIC = 'https://newsroom.st.com/media-center/press-item.html/c3262.html'
ST_6K = 'https://www.sec.gov/Archives/edgar/data/932787/000093278726000094/stm-6k_q3x2026.htm'; ST_20F = 'https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm'
ST_PROG = 'https://www.st.com/content/st_com/en/about/manufacturing-at-st/our-strategic-programs.html'
G['ST'].update({'hq_a2': 'CH', 'pending': 'Chongqing SiC JV (49 % ST / 51 % Sanan) not counted as an ST line; Crolles 200 mm is being converted to EWS and advanced packaging (programme of 10 Apr 2025); Tours 150 mm lines moving to Ang Mo Kio', 'src': ST_PR})
for ln in ('Crolles 300 mm fab', 'Tours 200 mm fab', 'Agrate 200 mm fab (MEMS)', 'Agrate 300 mm fab (R3)', 'Catania 150 mm SiC fab'): find('ST', ln)['src'] = ST_PR
c2 = find('ST', 'Crolles 200 mm fab'); c2.update({'line': 'Crolles 200 mm fab (converting to EWS / advanced packaging)', 'src': ST_PR})
find('ST', 'Rousset 200 mm fab')['src'] = ST_PROG
r3 = find('ST', 'Agrate 300 mm fab (R3)'); r3['year'] = 2023
sic = find('ST', 'Catania Silicon Carbide Campus (200 mm)'); sic.update({'oecd': 'in-production', 'src': ST_6K, 'year': 2026})
L('IT:stmicroelectronics-s-r-l-italy', 'ST', 'Catania SiC substrates facility', 'wafer', 'Catania', 'IT', 37.4480, 15.0280, 'Catania, Zona Industriale', ST_SIC, model='IDM')
L('SE:stmicroelectronics-silicon-carbide-ab', 'ST', 'Norrköping SiC substrates (R&D / industrialisation)', 'wafer', 'Norrköping', 'SE', 58.5900, 16.1800, 'Norrköping', ST_SIC, model='IDM')
find('ST', 'Rennes back-end')['src'] = 'https://www.st.com/content/st_com/en/about/innovation-and-technology/space-asic.html'
for ln in ('Shenzhen back-end', 'Muar back-end'): find('ST', ln)['src'] = ST_20F
L('GRP:ST', 'ST', 'Ang Mo Kio fab', 'fab', 'Singapore', 'SG', 1.3800, 103.8500, 'Ang Mo Kio', ST_PROG, wafer=200, model='IDM', chip='analog')
L('GRP:ST', 'ST', 'Kirkop back-end', 'osat', 'Kirkop', 'MT', 35.8400, 14.4800, 'Kirkop', ST_20F, model='IDM')
L('GRP:ST', 'ST', 'Bouskoura back-end', 'osat', 'Bouskoura', 'MA', 33.4500, -7.6500, 'Bouskoura', ST_SIC, model='IDM')
L('GRP:ST', 'ST', 'Calamba back-end', 'osat', 'Calamba', 'PH', 14.2000, 121.1500, 'Calamba, Laguna', 'https://worldmanufacturing.org/wp-content/uploads/25/6-ST-profile.pdf', model='IDM')
# ---------------- NXP ----------------
NXP_CSR = 'https://www.nxp.com/docs/en/supporting-information/Corporate-Sustainability-Report-2024.pdf'; NXP_AR = 'https://www.nxp.com/docs/en/supporting-information/NXPFRS2025.pdf'
G['NXP']['orgs'] = [o for o in G['NXP']['orgs'] if o != 'DE-SN:nxp-semiconductors-germany-gmbh']
G['NXP'].update({'hq_a2': 'NL', 'pending': 'Hamburg is an R&D centre (the former fab went to Nexperia in 2017) – no line; VSMC Singapore (40 % NXP) not counted; Chandler fab sold to Nokia (closing 1Q 2029), products transferring to Nijmegen (PCN 202608012A)', 'src': NXP_AR})
drop('NXP', 'Hamburg fab')
find('NXP', 'Nijmegen fab')['src'] = NXP_CSR
oh = find('NXP', 'Oak Hill fab Austin'); oh['src'] = NXP_CSR
L('US:nxp-semiconductors-usa-inc-austin', 'NXP', 'ATMC fab Austin (Ed Bluestein)', 'fab', 'Austin', 'US', 30.2800, -97.6900, 'Ed Bluestein Blvd, Austin', NXP_CSR, wafer=200, model='IDM', chip='analog')
ch = find('NXP', 'Chandler RF GaN fab'); ch.update({'line': 'Chandler fab (RF GaN; sold to Nokia, closing 1Q 2029)', 'src': 'https://www.nokia.com/newsroom/nokia-corporation-report-for-q2-and-half-year-2026/'})
for ln in ('Kaohsiung A&T', 'Tianjin A&T'): find('NXP', ln)['src'] = NXP_CSR
L('NL:nxp-semiconductors-n-v', 'NXP', 'SSMC Singapore (61.2 % NXP)', 'fab', 'Singapore', 'SG', 1.3800, 103.9300, 'Pasir Ris', NXP_AR, wafer=200, model='IDM', chip='analog', abroad=True)
L('NL:nxp-semiconductors-n-v', 'NXP', 'Bangkok A&T', 'osat', 'Bangkok', 'TH', 13.7100, 100.5900, 'Bangkok', NXP_CSR, model='IDM', abroad=True)
# ---------------- Bosch ----------------
BO_RT = 'https://www.bosch-semiconductors.com/about-us/where-we-produce/reutlingen/'; BO_SIC = 'https://www.bosch-semiconductors.com/stories-and-events/two-fabs-one-goal-reliable-sic-supply/'
BO_PR = 'https://www.bosch-presse.de/pressportal/de/en/focus-on-promising-markets-bosch-is-strengthening-its-semiconductor-business-with-a-dedicated-division-286784.html'
G['Bosch'].update({'hq_a2': 'DE', 'pending': 'Reutlingen is run as one integrated site (the owner lists no line count); Roseville: sample production, commercial production not announced by 12/2026', 'src': 'https://www.bosch-semiconductors.com/about-us/where-we-produce/'})
r = find('Bosch', 'Reutlingen 200 mm fab'); r.update({'line': 'Reutlingen 200 mm fab (ICs, MEMS, power)', 'src': BO_RT})
s = find('Bosch', 'Reutlingen 150 mm SiC fab'); s.update({'line': 'Reutlingen SiC fab (200 mm)', 'wafer': 200, 'src': BO_SIC})
find('Bosch', 'Dresden 300 mm fab')['src'] = 'https://www.bosch-semiconductors.com/about-us/where-we-produce/dresden/'
rv = find('Bosch', 'Roseville SiC fab'); rv['src'] = BO_PR
L('MY:bosch-penang-semiconductor-test-centre', 'Bosch', 'Penang semiconductor test centre', 'test', 'Bayan Lepas', 'MY', 5.3000, 100.2800, 'Penang', 'https://www.bosch-semiconductors.com/about-us/where-we-produce/penang/', model='IDM', year=2023)
L('GRP:Bosch', 'Bosch', 'Hatvan test & power modules', 'test', 'Hatvan', 'HU', 47.6700, 19.6800, 'Hatvan', 'https://www.bosch-semiconductors.com/media/stories/bosch_sic_webinar_recording_part_1/final_sic_webinar_oct_2025_24102025_sendout.pdf', model='IDM')
L('GRP:Bosch', 'Bosch', 'Suzhou test centre (Plant 1)', 'test', 'Suzhou', 'CN', 31.3200, 120.6600, 'Suzhou Industrial Park', 'https://www.bosch-semiconductors.com/about-us/where-we-produce/suzhou/', model='IDM')
# ---------------- X-FAB (confirmed; Lubbock stays 150 mm) ----------------
G['X-FAB'].update({'hq_a2': 'DE', 'src': 'https://www.xfab.com/manufacturing/our-fabs'})
find('X-FAB', 'Lubbock fab (SiC)')['src'] = 'https://www.xfab.com/technology/sic-gan'
find('X-FAB', 'Dresden fab (GaN-on-Si)')['src'] = 'https://www.xfab.com/news/details/article/x-fab-now-offers-gan-on-si-foundry-services'
# ---------------- GlobalFoundries / UMC: Singapore fabs from the owners' pages (Gemini sheets missing) ----------------
G['GlobalFoundries'].update({'hq_a2': 'US', 'src': 'https://gf.com/manufacturing/'}); G['GlobalFoundries'].pop('pending', None)
L('GRP:GlobalFoundries', 'GlobalFoundries', 'Fab 7 Singapore', 'fab', 'Singapore', 'SG', 1.4360, 103.7660, 'Woodlands', 'https://gf.com/manufacturing/', wafer=300, model='foundry', chip='analog')
L('GRP:GlobalFoundries', 'GlobalFoundries', 'Singapore new fab (first tool 2022)', 'fab', 'Singapore', 'SG', 1.4360, 103.7660, 'Woodlands', 'https://gf.com/news-events/media-kit-and-digital-assets', wafer=300, model='foundry', chip='analog', year=2022)
G['UMC'].update({'hq_a2': 'TW', 'src': 'https://www.umc.com/en/Html/fab_information'}); G['UMC'].pop('pending', None)
L('GRP:UMC', 'UMC', 'Fab 12i Singapore', 'fab', 'Singapore', 'SG', 1.3700, 103.9500, 'Pasir Ris', 'https://www.umc.com/en/Html/fab_information', wafer=300, model='foundry', chip='logic')
G['Micron'].update({'hq_a2': 'US'})
# ---------------- TSMC confirmations (Gemini doc 13) ----------------
G['TSMC'].update({'hq_a2': 'TW', 'src': 'https://www.tsmc.com/english/aboutTSMC/TSMC_Fabs'})
j2 = find('TSMC', 'JASM Fab 2 Kikuyo'); j2.update({'node': '3 nm', 'src': 'https://investor.tsmc.com/sites/ir/shareholders-meeting/2026-06-04/2026AGM_Minutes_wmn_0.pdf'})
p2 = find('TSMC', 'Fab 21 phase 2 Phoenix'); p2['src'] = 'https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/eba4fac72873bf546b669bd2b5d973df5c93215d/TSMC%203Q26%20Transcript.pdf'
ap8 = find('TSMC', 'AP8 Tainan (ex-Innolux)'); ap8['src'] = 'https://investor.tsmc.com/sites/ir/sec-filings/2025_20F%20Report.pdf'
# group-level organisation names
FL['grp_names'] = {'Samsung': 'Samsung Electronics', 'SK hynix': 'SK hynix', 'ST': 'STMicroelectronics', 'Bosch': 'Bosch', 'GlobalFoundries': 'GlobalFoundries', 'UMC': 'UMC'}
FL['read'] = '2026-12-08'; FL.setdefault('src', []).append(['Owner-source reconciliation 8 Dec 2026 (Drive _____RADAR/Capacity/Capacity.xlsx: 13 documents, owner URLs per row)', ''])
json.dump(FL, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
import collections
print('lines', NEW0, '->', len(L_), dict(collections.Counter(l['grp'] for l in L_)), collections.Counter(l['oecd'] for l in L_), collections.Counter(l['kind'] for l in L_), 'GRP lines', sum(1 for l in L_ if l['org'].startswith('GRP:')))
