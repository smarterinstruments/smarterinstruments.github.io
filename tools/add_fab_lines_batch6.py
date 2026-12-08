#!/usr/bin/env python3
"""Batch 6 (8 Dec 2026): section C1 (OSAT), first four owners – ASE Technology Holding (ASE, SPIL, USI SiP plants), Amkor Technology,
JCET Group (incl. STATS ChipPAC) and Powertech Technology (PTI Group) – delivered on Sheet18 of Drive _____RADAR/Capacity/Capacity.xlsx.
Owner filings, site registers and dated owner releases only (ASE 20-F 2025 PP&E table + ISO registers + press room; Amkor 10-K 2025 +
factory pages + Arizona releases; JCET ESG report 2023 + owner releases 4/2025, 4/2026, 8/2026; PTI locations page), each opened 8 Dec 2026.
Also: onsemi divestiture notice of 7 Jul 2026 (Tarlac -> Greatek, Mountain Top -> Silex) carried into the onsemi lines."""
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
# ---------------- ASE Technology Holding (C1-1) ----------------
ASE_20F = 'https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm'
ASE_ISO = 'https://www.aseglobal.com/csr/green-transformation/environmental-management-system'
SPIL_PR = 'https://www.aseglobal.com/press-room/spil-hosts-nvidia-founder-and-ceo-at-new-factory-site/'
ASE_P5 = 'https://www.aseglobal.com/press-room/asem-launch-p5/'
ASE_ADI = 'https://www.aseglobal.com/press-room/ase-and-analog-devices-announce-strategic-collaboration'
ISE_MX = 'https://www.aseglobal.com/press-room/ise-new-site-in-mexico/'
K18B = 'https://www.aseglobal.com/press-room/k18b-groundbreaking-ceremony'
NZ3 = 'https://aseglobal.com/press-room/ase-breaks-ground-on-new-high-tech-facility-in-kaohsiung'
USI_HIST = 'https://www.usiglobal.com/en/our-history'
SPIL_MY = 'https://www.mida.gov.my/media-release/spil-breaks-ground-on-new-rm6-billion-semiconductor-packaging-and-testing-facility/'
G['ASE'] = {'name': 'ASE Technology Holding (ASE, SPIL, USI SiP plants)', 'hq': 'TW', 'hq_a2': 'TW', 'model': 'OSAT', 'src': ASE_20F, 'year': 2026,
    'orgs': ['TW:ase-technology-holding-co-ltd', 'MY:ase-malaysia-advanced-semiconductor-engi', 'MY:siliconware-precision-industries-spil-ma'], 'nofab': ['DE-SN:ase-group'],
    'note': 'Form 20-F 2025, property table as of 31 Jan 2026: 13 packaging and test sites, all in operation (SPIL counted as Taichung, Changhua, Yunlin and Hsinchu); ASE Shanghai = packaging materials, not counted; '
            'ISE Labs China is listed without a city in the owner registers – not placed; Kitakyushu land (159 899 m², 7/2024) only in a TWSE material-information notice, no construction announced – not counted; '
            'K28 Kaohsiung (groundbreaking 10/2024, completion scheduled 2026) sits inside the main-campus record; USI only with its SiP module plants (Nantou, Zhangjiang, Jinqiao, Hai Phong), EMS plants not counted; '
            'SPIL Malaysia P1 Batu Kawan from the joint MIDA / InvestPenang / SPIL statement of 24 May 2024; the ASE Group record of the Saxony radar is the group head office, no Saxon site; no WSPM published'}
TW_ASE = 'TW:ase-technology-holding-co-ltd'; MY_ASE = 'MY:ase-malaysia-advanced-semiconductor-engi'; MY_SPIL = 'MY:siliconware-precision-industries-spil-ma'; GA = 'GRP:ASE'
KH = (22.73, 120.29, 'Nanzih District, Kaohsiung')
L(TW_ASE, 'ASE', 'Kaohsiung main campus (ASE Inc. + ASE Test; bumping, 2.5D/3D, FOCoS, final test)', 'osat', 'Kaohsiung', 'TW', *KH, ASE_20F, model='OSAT')
L(TW_ASE, 'ASE', 'Kaohsiung K18B (CoWoS / SiP advanced packaging; groundbreaking 10/2025, completion 1Q 2028)', 'osat', 'Kaohsiung', 'TW', *KH, K18B, oecd='under construction', model='OSAT', year=2028)
L(TW_ASE, 'ASE', 'Kaohsiung Nanzih Technology Industrial Park III – high-end packaging & test building (groundbreaking 3/2026, completion 2Q 2028)', 'osat', 'Kaohsiung', 'TW', 22.74, 120.30, 'Nanzih Technology Industrial Park III', NZ3, oecd='under construction', model='OSAT', year=2028)
L(TW_ASE, 'ASE', 'Chungli campus (integrated packaging & test)', 'osat', 'Taoyuan', 'TW', 24.95, 121.22, 'Zhongli District', ASE_20F, model='OSAT')
L(TW_ASE, 'ASE', 'SPIL Taichung campuses (Da Fong, Chung Shan, Zhong Ke, Zhong Ke II, Zhong Kong, Tan Ke – Tan Ke opened 1/2025)', 'osat', 'Taichung', 'TW', 24.21, 120.70, 'Tanzi District / Central Taiwan Science Park', ASE_ISO, model='OSAT')
L(TW_ASE, 'ASE', 'SPIL Hsinchu', 'osat', 'Hsinchu', 'TW', 24.80, 120.97, 'Hsinchu', ASE_ISO, model='OSAT')
L(TW_ASE, 'ASE', 'SPIL Changhua (incl. Erlin expansion)', 'osat', 'Changhua', 'TW', 24.08, 120.54, 'Changhua / Erlin', SPIL_PR, model='OSAT')
L(TW_ASE, 'ASE', 'SPIL Huwei Hu Ke Plant (equipment installation from 2025; Yunlin listed as operating in the 20-F of 1/2026)', 'osat', 'Huwei', 'TW', 23.71, 120.43, 'Huwei, Yunlin County', ASE_20F, model='OSAT', year=2026)
L(TW_ASE, 'ASE', 'SPIL Douliu new site (planning announced 1/2025)', 'osat', 'Douliu', 'TW', 23.71, 120.54, 'Douliu, Yunlin County', SPIL_PR, oecd='planned', model='OSAT')
L(TW_ASE, 'ASE', 'USI Nantou SiP modules (Caotun)', 'osat', 'Caotun', 'TW', 23.98, 120.68, 'Caotun, Nantou County', ASE_ISO, model='OSAT')
L(GA, 'ASE', 'ASE Wuxi (Wuxi Tongzhi)', 'osat', 'Wuxi', 'CN', 31.49, 120.31, 'Wuxi, Jiangsu', ASE_20F, model='OSAT')
L(GA, 'ASE', 'SPIL Suzhou', 'osat', 'Suzhou', 'CN', 31.30, 120.58, 'Suzhou, Jiangsu', ASE_20F, model='OSAT')
L(GA, 'ASE', 'USI Shanghai Zhangjiang SiP modules', 'osat', 'Shanghai', 'CN', 31.20, 121.60, 'Zhangjiang, Pudong', ASE_ISO, model='OSAT')
L(GA, 'ASE', 'USI Shanghai Jinqiao SiP modules', 'osat', 'Shanghai', 'CN', 31.26, 121.60, 'Jinqiao, Pudong', ASE_ISO, model='OSAT')
L(MY_ASE, 'ASE', 'Penang plants 1–5 (Plant 5 launched 2/2025; site growing from 1 to 3.4 million sq ft)', 'osat', 'Bayan Lepas', 'MY', 5.30, 100.27, 'Bayan Lepas Free Industrial Zone', ASE_P5, model='OSAT', year=2025)
L(MY_ASE, 'ASE', 'Penang ex-Analog Devices plant (680 000 sq ft; sale completed 5/2026)', 'osat', 'Bayan Lepas', 'MY', 5.31, 100.28, 'Bayan Lepas', ASE_ADI, model='OSAT', year=2026)
L(MY_SPIL, 'ASE', 'SPIL Malaysia P1 Batu Kawan (RM 6 bn; groundbreaking 24 May 2024; bumping, WLCSP, flip chip, test)', 'osat', 'Batu Kawan', 'MY', 5.24, 100.43, 'Bandar Cassia Technology Park', SPIL_MY, oecd='under construction', model='OSAT')
L(GA, 'ASE', 'ASE Singapore', 'osat', 'Singapore', 'SG', 1.35, 103.82, 'Singapore', ASE_20F, model='OSAT')
L(GA, 'ASE', 'ASE Philippines Cavite (ex-Infineon, 8/2024)', 'osat', 'General Trias', 'PH', 14.39, 120.88, 'Cavite', ASE_20F, model='OSAT')
L(GA, 'ASE', 'ASE Korea Paju', 'osat', 'Paju', 'KR', 37.76, 126.78, 'Paju, Gyeonggi', ASE_20F, model='OSAT')
L(GA, 'ASE', 'ASE Cheonan (ex-Infineon, 8/2024; power packaging & test)', 'osat', 'Cheonan', 'KR', 36.81, 127.15, 'Cheonan', ASE_20F, model='OSAT')
L(GA, 'ASE', 'ASE Japan Takahata (Yamagata)', 'osat', 'Takahata', 'JP', 38.00, 140.19, 'Takahata, Yamagata', ASE_20F, model='OSAT')
L(GA, 'ASE', 'USI Hai Phong plant 1 SiP modules (mass production 7/2021; second-plant expansion plan 2025)', 'osat', 'Hai Phong', 'VN', 20.86, 106.68, 'Hai Phong', USI_HIST, model='OSAT', year=2021)
L(GA, 'ASE', 'ISE Labs Fremont (engineering test, qualification, final test)', 'test', 'Fremont', 'US', 37.55, -121.99, 'Fremont, California', ASE_20F, model='OSAT')
L(GA, 'ASE', 'ISE Labs Tonalá (Guadalajara) packaging & test site – land bought 11/2024', 'osat', 'Tonalá', 'MX', 20.62, -103.23, 'Axis 2 Industrial Park, Jalisco', ISE_MX, oecd='planned', model='OSAT')
# ---------------- Amkor Technology (C1-2) ----------------
AMK_10K = 'https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm'
AMK_SITES = 'https://amkor.com/kr/test-services'; AMK_AZ2 = 'https://ir.amkor.com/node/24686'; AMK_MY = 'https://amkor.com/careers/malaysia'
G['Amkor'] = {'name': 'Amkor Technology', 'hq': 'US', 'hq_a2': 'US', 'model': 'OSAT', 'src': AMK_10K, 'year': 2026,
    'orgs': ['US:amkor-technology-inc', 'PT:amkor-technology-portugal-s-a'],
    'note': 'Form 10-K 2025 (Item 2) lists the plants by country only (China, Japan, Korea, Malaysia, Philippines, Portugal, Taiwan, Vietnam; 12.6 million sq ft); cities from the owner factory pages – '
            'ATJ = the seven Japanese factories as the owner lists them (Kumamoto/Shisui, Fukuoka, Kitakami, Usuki, Oita, Fukui, Hakodate), ATM in Telok Panglima Garang FIZ (owner careers page); '
            'Arizona: phase 1 groundbreaking 6 Oct 2025, manufacturing expected 1H 2028 (10-K), phase 2 announced 8 Sep 2026 (construction late 2027, completion end 2029); no WSPM published'}
US_AMK = 'US:amkor-technology-inc'; GM = 'GRP:Amkor'; PE = (33.58, -112.24, 'Peoria, Arizona')
L(US_AMK, 'Amkor', 'Arizona campus Peoria – phase 1 (33 000 m² cleanroom; manufacturing from 1H 2028)', 'osat', 'Peoria', 'US', *PE, AMK_10K, oecd='under construction', model='OSAT', year=2028)
L(US_AMK, 'Amkor', 'Arizona campus Peoria – phase 2 (60 000 m² cleanroom; construction late 2027, completion end 2029)', 'osat', 'Peoria', 'US', *PE, AMK_AZ2, oecd='planned', model='OSAT', year=2029)
L(GM, 'Amkor', 'ATK3 Bupyeong (Incheon)', 'osat', 'Incheon', 'KR', 37.51, 126.72, 'Bupyeong', AMK_SITES, model='OSAT')
L(GM, 'Amkor', 'ATK4 Gwangju', 'osat', 'Gwangju', 'KR', 35.16, 126.85, 'Gwangju', AMK_SITES, model='OSAT')
L(GM, 'Amkor', 'ATK5 Songdo (Incheon) – advanced packaging and global R&D centre', 'osat', 'Incheon', 'KR', 37.38, 126.65, 'Songdo', AMK_SITES, model='OSAT')
L(GM, 'Amkor', 'ATT1 & ATT6 Taoyuan (bumping, WLP, flip chip, SiP, test)', 'osat', 'Taoyuan', 'TW', 25.00, 121.30, 'Taoyuan City', AMK_SITES, model='OSAT')
L(GM, 'Amkor', 'ATT3 Hukou (Hsinchu County)', 'osat', 'Hukou', 'TW', 24.90, 121.04, 'Hukou Township', AMK_SITES, model='OSAT')
L(GM, 'Amkor', 'ATJ3 Shisui (Kumamoto)', 'osat', 'Shisui', 'JP', 32.86, 130.72, 'Shisui, Kumamoto', AMK_SITES, model='OSAT')
L(GM, 'Amkor', 'ATJ4 Fukuoka', 'osat', 'Fukuoka', 'JP', 33.59, 130.40, 'Fukuoka', AMK_SITES, model='OSAT')
L(GM, 'Amkor', 'ATJ4 Kitakami (Iwate)', 'osat', 'Kitakami', 'JP', 39.29, 141.11, 'Kitakami, Iwate', AMK_SITES, model='OSAT')
L(GM, 'Amkor', 'ATJ5 Usuki (Oita)', 'osat', 'Usuki', 'JP', 33.13, 131.80, 'Usuki, Oita', AMK_SITES, model='OSAT')
L(GM, 'Amkor', 'ATJ5 Oita', 'osat', 'Oita', 'JP', 33.24, 131.61, 'Oita', AMK_SITES, model='OSAT')
L(GM, 'Amkor', 'ATJ6 Fukui', 'osat', 'Fukui', 'JP', 36.06, 136.22, 'Fukui', AMK_SITES, model='OSAT')
L(GM, 'Amkor', 'ATJ7 Hakodate', 'osat', 'Hakodate', 'JP', 41.77, 140.73, 'Hakodate, Hokkaido', AMK_SITES, model='OSAT')
L(GM, 'Amkor', 'ATC1 Shanghai (Waigaoqiao Free Trade Zone)', 'osat', 'Shanghai', 'CN', 31.35, 121.58, 'Waigaoqiao, Pudong', AMK_SITES, model='OSAT')
L(GM, 'Amkor', 'ATP P1 Muntinlupa (leadframe)', 'osat', 'Muntinlupa', 'PH', 14.41, 121.04, 'Muntinlupa City', AMK_SITES, model='OSAT')
L(GM, 'Amkor', 'ATP P3/P4 Biñan (Laguna; P4 = test)', 'osat', 'Biñan', 'PH', 14.33, 121.08, 'Biñan, Laguna', AMK_SITES, model='OSAT')
L(GM, 'Amkor', 'ATM Telok Panglima Garang (Selangor; power & discrete packaging and test)', 'osat', 'Telok Panglima Garang', 'MY', 2.95, 101.47, 'Free Industrial Zone, Kuala Langat', AMK_MY, model='OSAT')
L(GM, 'Amkor', 'ATV Bac Ninh (opened 10/2023; SiP, memory, SLT)', 'osat', 'Bac Ninh', 'VN', 21.19, 106.07, 'Bac Ninh', AMK_SITES, model='OSAT', year=2023)
L('PT:amkor-technology-portugal-s-a', 'Amkor', 'ATEP Vila do Conde (Porto) – advanced packaging, bumping & test', 'osat', 'Vila do Conde', 'PT', 41.35, -8.74, 'Vila do Conde', AMK_SITES, model='OSAT')
# ---------------- JCET Group (C1-3) ----------------
JCET_ESG = 'https://jcetglobal.com/uploads/2023&e5&b9&b4&e9&95&bf&e7&94&b5&e7&a7&91&e6&8a&80ESG&e6&8a&a5&e5&91&8a-EN.PDF'
JCET_AR25 = 'https://www.prnewswire.com/apac/news-releases/jcet-releases-2025-annual-report-posts-record-high-full-year-revenue-and-higher-profit-before-tax-302738488.html'
JCET_AR24 = 'https://tools.prnewswire.com/en-us/live/20813/release/20250420EN68417'; JCET_H1 = 'https://kyodonewsprwire.jp/release/202608214495'
G['JCET'] = {'name': 'JCET Group (incl. STATS ChipPAC)', 'hq': 'CN', 'hq_a2': 'CN', 'model': 'OSAT', 'src': JCET_AR25, 'year': 2026, 'orgs': ['CN:jcet-group-co-ltd'],
    'note': 'Owner releases of 4/2025, 4/2026 and 8/2026: eight manufacturing facilities in China, Korea and Singapore; six production bases per the 2023 ESG report (Jiangyin City East, Jiangyin Binjiang, Suqian, Chuzhou, Singapore Yishun, Korea Incheon) '
            'plus JCET Microelectronics Jiangyin (operating 2024), SanDisk Semiconductor Shanghai (80 %, consolidated 4Q 2024) and JCET Automotive Electronics Shanghai (line readiness 2025); '
            'Lingang RMB 7.8 bn advanced packaging & test plant announced 6/2026 with a wholly owned project subsidiary (7/2026) – planned; no WSPM published'}
CN_J = 'CN:jcet-group-co-ltd'; GJ = 'GRP:JCET'
L(CN_J, 'JCET', 'Jiangyin City East (Chengdong) base – JCET IC business unit & JSCC (leadframe, substrate, flip chip, SiP, test)', 'osat', 'Jiangyin', 'CN', 31.91, 120.28, 'Jiangyin, Jiangsu', JCET_ESG, model='OSAT')
L(CN_J, 'JCET', 'Jiangyin Binjiang base – JCAP (bumping, wafer-level packaging, test)', 'osat', 'Jiangyin', 'CN', 31.93, 120.25, 'Binjiang, Jiangyin', JCET_ESG, model='OSAT')
L(CN_J, 'JCET', 'JCET Microelectronics Jiangyin (2.5D/3D XDFOI, fan-out; operating since 2024)', 'osat', 'Jiangyin', 'CN', 31.90, 120.30, 'Jiangyin, Jiangsu', JCET_AR24, model='OSAT', year=2024)
L(GJ, 'JCET', 'Suqian base (D8; leadframe and discrete packaging & test)', 'osat', 'Suqian', 'CN', 33.96, 118.28, 'Suqian Industrial Park, Jiangsu', JCET_ESG, model='OSAT')
L(GJ, 'JCET', 'Chuzhou base (D9; wafer-level packaging, eWLB, test)', 'osat', 'Chuzhou', 'CN', 32.30, 118.32, 'Chuzhou, Anhui', JCET_ESG, model='OSAT')
L(GJ, 'JCET', 'SanDisk Semiconductor (Shanghai) – SDSS, 80 % (memory assembly & test; consolidated 4Q 2024)', 'osat', 'Shanghai', 'CN', 31.20, 121.59, 'Pudong', JCET_AR24, model='OSAT', year=2024)
L(GJ, 'JCET', 'JCET Automotive Electronics (Shanghai) Lingang – JSAC (line readiness 2025)', 'osat', 'Shanghai', 'CN', 30.90, 121.93, 'Lingang Special Area', JCET_AR25, model='OSAT', year=2025)
L(GJ, 'JCET', 'Shanghai Lingang new advanced packaging & test plant (RMB 7.8 bn; announced 6/2026)', 'osat', 'Shanghai', 'CN', 30.92, 121.90, 'Lingang Special Area', JCET_H1, oecd='planned', model='OSAT')
L(GJ, 'JCET', 'STATS ChipPAC Korea Incheon (SCK / JSCK; advanced packaging, SiP, bumping, test)', 'osat', 'Incheon', 'KR', 37.46, 126.71, 'Incheon', JCET_ESG, model='OSAT')
L(GJ, 'JCET', 'STATS ChipPAC Singapore Yishun (eWLB fan-out, flip chip, bumping, test)', 'osat', 'Singapore', 'SG', 1.43, 103.84, 'Yishun', JCET_ESG, model='OSAT')
# ---------------- Powertech Technology – PTI Group (C1-4) ----------------
PTI_LOC = 'https://www.pti.com.tw/en/about/location'; PTI_HIST = 'https://www.pti.com.tw/en/about/histories'
G['PTI'] = {'name': 'Powertech Technology (PTI Group: PTI, TeraPower, Greatek, Tera Probe)', 'hq': 'TW', 'hq_a2': 'TW', 'model': 'OSAT', 'src': PTI_LOC, 'year': 2026, 'orgs': ['TW:powertech-technology-inc-pti'],
    'note': 'Owner locations page: PTI, TeraPower and Greatek plants in Taiwan and Tera Probe in Japan – nothing else; closed or sold and not counted: Akita (closed), Suzhou (70 % sold to Longsys 10/2023), Xi\'an (equipment to Micron), Tera Probe Aizu (merged 7/2022), Singapore (holding company only); '
            'XCIP Technologies Singapore FOPLP joint venture with Broadcom (PTI 30 %, USD 400 m, board approval 16 Jul 2026) = minority JV, not counted; Greatek\'s purchase of onsemi\'s Tarlac plant (agreed 7/2026, closing within 3–6 months) stays under onsemi until closing; '
            'Greatek (43 % PTI) and Tera Probe (c. 59 %) are consolidated group companies; no WSPM published'}
TW_PTI = 'TW:powertech-technology-inc-pti'; GP = 'GRP:PTI'
L(TW_PTI, 'PTI', 'Plant 1 Xinpu (Hsinchu County)', 'osat', 'Xinpu', 'TW', 24.82, 121.07, 'Xinpu Township', PTI_LOC, model='OSAT')
L(TW_PTI, 'PTI', 'Hukou plants (Plant 2, 3A, 3C HQ, 3D, 3E, 9, 10 – Hsinchu Industrial Park; memory & logic assembly, test, bumping)', 'osat', 'Hukou', 'TW', 24.90, 121.04, 'Hsinchu Industrial Park, Hukou', PTI_LOC, model='OSAT')
L(TW_PTI, 'PTI', 'Hsinchu Science Park plants (Plant 8/HSP1, 11A/HSP2, 11B/HSP3 FOPLP, 12/HSP5; FOPLP factory added 11/2025)', 'osat', 'Hsinchu', 'TW', 24.78, 121.01, 'Hsinchu Science Park', PTI_HIST, model='OSAT')
L(TW_PTI, 'PTI', 'TeraPower Hukou plants 1–3 (wafer probing & final test; 49 % PTI / 51 % Tera Probe, consolidated)', 'test', 'Hukou', 'TW', 24.91, 121.05, 'Hsinchu Industrial Park, Hukou', PTI_LOC, model='OSAT')
L(GP, 'PTI', 'Greatek Zhunan plants (1, 2, WT1, WT2; logic assembly, bumping & test; 43 % PTI, consolidated)', 'osat', 'Zhunan', 'TW', 24.69, 120.87, 'Zhunan, Miaoli County', PTI_LOC, model='OSAT')
L(GP, 'PTI', 'Greatek Toufen plants (3, 5)', 'osat', 'Toufen', 'TW', 24.68, 120.91, 'Toufen, Miaoli County', PTI_LOC, model='OSAT')
L(GP, 'PTI', 'Tera Probe Kyushu Operation Center Ashikita (Kumamoto) – wafer & final test', 'test', 'Ashikita', 'JP', 32.30, 130.49, 'Ashikita, Kumamoto', PTI_LOC, model='OSAT')
# ---------------- onsemi: divestiture notice of 7 Jul 2026 ----------------
ON_DIV = 'https://www.onsemi.com/company/newsroom/news-and-insights/onsemi-advances-fab-right-strategy-with-agreements-to-divest-two-manufacturing-facilities'
for l in L_:
    if l['grp'] == 'onsemi' and l['line'] == 'Mountain Top fab':
        l['line'] = 'Mountain Top fab (sale to Silex Microsystems agreed 7/2026, closing 1/2028; products moving to other onsemi sites)'; l['src'] = ON_DIV
    if l['grp'] == 'onsemi' and l['line'] == 'Tarlac assembly & test':
        l['line'] = 'Tarlac assembly & test (sale to Greatek agreed 7/2026, closing within 3–6 months; long-term supply agreement)'; l['src'] = ON_DIV
G['onsemi']['note'] = (G['onsemi'].get('note') or '') + '; 7 Jul 2026: Tarlac to be sold to Greatek (PTI Group) and Mountain Top to Silex Microsystems (closing 1/2028) – both stay here until closing'
FL['grp_names'].update({'ASE': 'ASE Technology Holding (ASE, SPIL, USI)', 'Amkor': 'Amkor Technology', 'JCET': 'JCET Group (incl. STATS ChipPAC)', 'PTI': 'Powertech Technology (PTI Group)'})
FL['src'].append(['Owner-source research C1-1 to C1-4 (OSAT), 8 Dec 2026 (Capacity.xlsx Sheet18: ASE, Amkor, JCET, PTI): owner filings, site registers and dated releases per row, each opened 8 Dec 2026', ''])
keys = set()
for l in L_:
    k = (l['grp'], l['line']); assert k not in keys, k; keys.add(k)
    assert l['oecd'] in ('in-production', 'under construction', 'planned'), l
    assert l['kind'] in ('fab', 'osat', 'test', 'wafer', 'research'), l
    assert l['src'].startswith('https://'), l
json.dump(FL, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines', N0, '->', len(L_), '; groups', len(G))
from collections import Counter
print(Counter(l['oecd'] for l in L_), Counter(l['kind'] for l in L_), sum(1 for l in L_ if l['org'].startswith('GRP:')), 'GRP lines')
