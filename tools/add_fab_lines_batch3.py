#!/usr/bin/env python3
"""Batch 3 (8 Dec 2026): section B of the owner-source research in Drive _____RADAR/Capacity/Capacity.xlsx (Gemini; sheets 5-6,
documents B1-B8: Texas Instruments, onsemi, Renesas, Kioxia, Sony Semiconductor, ROHM, Toshiba, Mitsubishi Electric).
Only rows backed by the owner's own facility list, filing or dated release are taken; every URL below was opened on 8 Dec 2026.
Nothing estimated: wafer size / node only where the owner states it; WSPM nowhere (none of the eight owners publishes it)."""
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
# ---------------- Texas Instruments ----------------
TI_WW = 'https://www.ti.com/en-us/about-ti/worldwide-manufacturing'; TI_RI = 'https://www.ti.com/en-us/about-ti/worldwide-manufacturing/richardson'
TI_CERT = 'https://www.ti.com/en-us/quality-reliability/certifications-standards/certifications'; TI_10K = 'https://investor.ti.com/static-files/7a676084-0b6d-479d-80bb-b193f27135f4'
TI_GAN = 'https://www.ti.com/en-us/about-ti/newsroom/news-releases/2024/2024-10-24-texas-instruments-expands-internal-manufacturing-for-gallium-nitride-gan-semiconductors-quadrupling-capacity'
G['Texas Instruments'] = {'name': 'Texas Instruments', 'hq': 'US', 'hq_a2': 'US', 'model': 'IDM', 'src': TI_WW, 'year': 2026,
    'orgs': ['US:texas-instruments-incorporated', 'DE-BY:texas-instruments-deutschland-gmbh-ffab', 'MY:texas-instruments-malaysia-melaka-and-ku'],
    'note': 'Sherman SM3/SM4: the owner states the site has room for four fabs (plan of 18 Jun 2025); Dallas DMOS5/DFAB not counted (Form 10-K 2025: the two remaining 150 mm factories are being closed); Chengdu, Japan, Philippines, Taiwan and Mexico as group-level lines'}
US_TI = 'US:texas-instruments-incorporated'
L(US_TI, 'Texas Instruments', 'Richardson RFAB1', 'fab', 'Richardson', 'US', 32.9900, -96.7000, 'Richardson, Texas', TI_RI, wafer=300, model='IDM', chip='analog', year=2009)
L(US_TI, 'Texas Instruments', 'Richardson RFAB2', 'fab', 'Richardson', 'US', 32.9900, -96.7000, 'Richardson, Texas', TI_RI, wafer=300, model='IDM', chip='analog', year=2022)
L(US_TI, 'Texas Instruments', 'Sherman SM1', 'fab', 'Sherman', 'US', 33.6357, -96.6089, 'Sherman, Texas', TI_WW, wafer=300, model='IDM', chip='analog', year=2025)
L(US_TI, 'Texas Instruments', 'Sherman SM2 (construction complete)', 'fab', 'Sherman', 'US', 33.6357, -96.6089, 'Sherman, Texas', TI_WW, oecd='under construction', wafer=300, model='IDM')
L(US_TI, 'Texas Instruments', 'Sherman SM3', 'fab', 'Sherman', 'US', 33.6357, -96.6089, 'Sherman, Texas', TI_WW, oecd='planned', wafer=300, model='IDM')
L(US_TI, 'Texas Instruments', 'Sherman SM4', 'fab', 'Sherman', 'US', 33.6357, -96.6089, 'Sherman, Texas', TI_WW, oecd='planned', wafer=300, model='IDM')
L(US_TI, 'Texas Instruments', 'Lehi LFAB1', 'fab', 'Lehi', 'US', 40.3916, -111.8508, 'Lehi, Utah', TI_WW, wafer=300, model='IDM', chip='analog', year=2022)
L(US_TI, 'Texas Instruments', 'Lehi LFAB2', 'fab', 'Lehi', 'US', 40.3916, -111.8508, 'Lehi, Utah', TI_WW, oecd='under construction', wafer=300, model='IDM')
L(US_TI, 'Texas Instruments', 'Dallas DMOS6', 'fab', 'Dallas', 'US', 32.9100, -96.7500, 'North Texas campus', TI_CERT, model='IDM', chip='analog')
L(US_TI, 'Texas Instruments', 'South Portland MaineFab', 'fab', 'South Portland', 'US', 43.6415, -70.2409, 'South Portland, Maine', TI_CERT, model='IDM', chip='analog')
L('DE-BY:texas-instruments-deutschland-gmbh-ffab', 'Texas Instruments', 'Freising FFAB', 'fab', 'Freising', 'DE', 48.4028, 11.7489, 'Freising', TI_CERT, model='IDM', chip='analog')
L('GRP:Texas Instruments', 'Texas Instruments', 'Miho fab', 'fab', 'Miho', 'JP', 36.0100, 140.3200, 'Miho-mura, Ibaraki', TI_CERT, model='IDM', chip='analog')
L('GRP:Texas Instruments', 'Texas Instruments', 'Aizu fab (GaN, 200 mm)', 'fab', 'Aizuwakamatsu', 'JP', 37.4947, 139.9298, 'Aizuwakamatsu, Fukushima', TI_GAN, wafer=200, model='IDM', chip='analog', year=2024)
L('GRP:Texas Instruments', 'Texas Instruments', 'Chengdu CFAB', 'fab', 'Chengdu', 'CN', 30.5700, 104.0600, 'Chengdu Hi-tech Zone', TI_CERT, model='IDM', chip='analog')
L('GRP:Texas Instruments', 'Texas Instruments', 'Chengdu assembly & test (CDAT)', 'osat', 'Chengdu', 'CN', 30.5700, 104.0600, 'Chengdu Hi-tech Zone', TI_CERT, model='IDM')
MY_TI = 'MY:texas-instruments-malaysia-melaka-and-ku'
L(MY_TI, 'Texas Instruments', 'Melaka TIEM assembly & test (plant 1)', 'osat', 'Melaka', 'MY', 2.2500, 102.2800, 'Melaka', TI_WW, model='IDM')
L(MY_TI, 'Texas Instruments', 'Melaka TIEM assembly & test (plant 2)', 'osat', 'Melaka', 'MY', 2.2500, 102.2800, 'Melaka', TI_WW, model='IDM', year=2025)
L(MY_TI, 'Texas Instruments', 'Kuala Lumpur TIM assembly & test', 'osat', 'Kuala Lumpur', 'MY', 3.0800, 101.6800, 'Kuala Lumpur', TI_CERT, model='IDM')
L('GRP:Texas Instruments', 'Texas Instruments', 'Baguio TIPI assembly & test', 'osat', 'Baguio', 'PH', 16.4023, 120.5960, 'Baguio City', TI_CERT, model='IDM')
L('GRP:Texas Instruments', 'Texas Instruments', 'Clark assembly & test', 'osat', 'Angeles', 'PH', 15.1850, 120.5500, 'Clark Freeport, Pampanga', TI_CERT, model='IDM')
L('GRP:Texas Instruments', 'Texas Instruments', 'New Taipei TITL assembly & test', 'osat', 'New Taipei', 'TW', 24.9930, 121.4990, 'New Taipei City', TI_CERT, model='IDM')
L('GRP:Texas Instruments', 'Texas Instruments', 'Aguascalientes TMEX assembly & test', 'osat', 'Aguascalientes', 'MX', 21.8853, -102.2916, 'Aguascalientes', TI_CERT, model='IDM')
# ---------------- onsemi ----------------
ON_RBA = 'https://www.onsemi.com/company/corporate-responsibilities/social-responsibility'; ON_PCN = 'https://www.onsemi.com/pcn/public/final-document/M1Guq-9Iur3GRi9hyPBlzg'
ON_CZ = 'https://www.onsemi.com/company/newsroom/news-and-insights/onsemi-and-czech-ministry-of-industry-and-trade-agree-to-conclude-sic-expansion-project-reaffirm-partnership'
ON_KR = 'https://www.onsemi.com/company/newsroom/news-and-insights/onsemi-completes-expansion-of-silicon-carbide-production-facility-in-bucheon-south-korea'
G['onsemi'] = {'name': 'onsemi', 'hq': 'US', 'hq_a2': 'US', 'model': 'IDM', 'src': ON_RBA, 'year': 2026,
    'orgs': ['US:on-semiconductor-corporation-onsemi', 'CZ:onsemi-czech-republic-s-r-o-roznov', 'MY:onsemi-seremban'],
    'nofab': ['DE-BY:onsemi-semiconductor-components-industri'],
    'note': 'Rožnov SiC expansion (up to USD 2 bn, announced 6/2024) concluded by owner and MPO on 6 Nov 2026 – no line; existing Si/SiC production in Rožnov continues; Hudson NH (SiC substrates) is not on the owner list of manufacturing sites; fabs sold in 2022 (Oudenaarde, South Portland, Pocatello, Niigata) not counted; Korea, Japan, Philippines, Vietnam and China as group-level lines'}
US_ON = 'US:on-semiconductor-corporation-onsemi'
L(US_ON, 'onsemi', 'East Fishkill fab (300 mm)', 'fab', 'East Fishkill', 'US', 41.5400, -73.8000, 'East Fishkill, New York', ON_PCN, wafer=300, model='IDM', chip='analog', year=2022)
L(US_ON, 'onsemi', 'Gresham fab', 'fab', 'Gresham', 'US', 45.4980, -122.4300, 'Gresham, Oregon', ON_RBA, model='IDM', chip='analog')
L(US_ON, 'onsemi', 'Mountain Top fab', 'fab', 'Mountain Top', 'US', 41.1200, -75.9000, 'Mountain Top, Pennsylvania', ON_RBA, model='IDM', chip='others')
L(US_ON, 'onsemi', 'Nampa fab', 'fab', 'Nampa', 'US', 43.5400, -116.5600, 'Nampa, Idaho', ON_RBA, model='IDM', chip='analog')
L('CZ:onsemi-czech-republic-s-r-o-roznov', 'onsemi', 'Rožnov fab (Si and SiC)', 'fab', 'Rožnov pod Radhoštěm', 'CZ', 49.4580, 18.1430, 'Rožnov pod Radhoštěm', ON_CZ, model='IDM', chip='others')
L('GRP:onsemi', 'onsemi', 'Bucheon SiC fab', 'fab', 'Bucheon', 'KR', 37.4990, 126.7830, 'Bucheon, Gyeonggi', ON_KR, model='IDM', chip='others', year=2023)
L('GRP:onsemi', 'onsemi', 'Aizu fab (200 mm)', 'fab', 'Aizuwakamatsu', 'JP', 37.4947, 139.9298, 'Aizuwakamatsu, Fukushima', ON_PCN, wafer=200, model='IDM', chip='others')
L('MY:onsemi-seremban', 'onsemi', 'Seremban wafer fab', 'fab', 'Seremban', 'MY', 2.7100, 101.9400, 'Seremban, Negeri Sembilan', ON_RBA, model='IDM', chip='others')
L('MY:onsemi-seremban', 'onsemi', 'Seremban assembly & test (probe, backgrind)', 'osat', 'Seremban', 'MY', 2.7100, 101.9400, 'Seremban, Negeri Sembilan', ON_RBA, model='IDM')
for ln, city, lat, lon, pl in (('Carmona assembly & test', 'Carmona', 14.3150, 121.0570, 'Carmona, Cavite'), ('Cebu assembly & test', 'Cebu', 10.3157, 123.8854, 'Cebu'), ('Tarlac assembly & test', 'Tarlac', 15.4800, 120.5900, 'Tarlac City')):
    L('GRP:onsemi', 'onsemi', ln, 'osat', city, 'PH', lat, lon, pl, ON_RBA, model='IDM')
L('GRP:onsemi', 'onsemi', 'Bien Hoa assembly & test', 'osat', 'Bien Hoa', 'VN', 10.9500, 106.8200, 'Bien Hoa, Dong Nai', ON_RBA, model='IDM')
for ln, city, lat, lon in (('Leshan assembly & test', 'Leshan', 29.5700, 103.7600), ('Shenzhen assembly & test', 'Shenzhen', 22.5400, 114.0600), ('Suzhou assembly & test', 'Suzhou', 31.2990, 120.5850)):
    L('GRP:onsemi', 'onsemi', ln, 'osat', city, 'CN', lat, lon, city, ON_RBA, model='IDM')
# ---------------- Renesas ----------------
RN_RSMC = 'https://www.renesas.com/en/about/profile/global/rsmc'; RN_QA = 'https://www.renesas.com/en/document/ppt/renesas-electronics-quality-assurance-system'
RN_KOFU = 'https://www.renesas.com/en/about/newsroom/renesas-commences-operations-kofu-factory-dedicated-300-mm-wafer-fab-power-semiconductors'
RN_TAK = 'https://www.renesas.com/en/about/newsroom/renesas-takasaki-factory-073126'
G['Renesas'] = {'name': 'Renesas Electronics', 'hq': 'JP', 'hq_a2': 'JP', 'model': 'IDM', 'src': RN_RSMC, 'year': 2026,
    'orgs': ['JP:renesas-electronics-corporation', 'MY:renesas-semiconductor-malaysia-penang'],
    'nofab': ['DE-BY:renesas-electronics-europe-gmbh-pobocka', 'DE-SN:renesas-electronics-germany-gmbh'],
    'note': 'Takasaki: production phase-out within 2-3 years announced 31 Jul 2026 (6-inch lines), R&D stays – counted as in production; Shiga no longer on the RSMC list; former Transphorm GaN lines not listed by the owner; wafer sizes only where the owner states them (Kofu 300 mm, Takasaki 150 mm); Palm Bay, China and Kuala Lumpur as group-level lines'}
JP_RN = 'JP:renesas-electronics-corporation'
L(JP_RN, 'Renesas', 'Naka Factory', 'fab', 'Hitachinaka', 'JP', 36.3960, 140.5340, 'Hitachinaka, Ibaraki', RN_RSMC, model='IDM', chip='logic')
L(JP_RN, 'Renesas', 'Kofu Factory (300 mm power)', 'fab', 'Kai', 'JP', 35.6600, 138.5200, 'Kai, Yamanashi', RN_KOFU, wafer=300, model='IDM', chip='others', year=2024)
L(JP_RN, 'Renesas', 'Kawashiri Factory', 'fab', 'Kumamoto', 'JP', 32.7500, 130.6900, 'Minami-ku, Kumamoto', RN_RSMC, model='IDM', chip='logic')
L(JP_RN, 'Renesas', 'Saijo Factory', 'fab', 'Saijo', 'JP', 33.9200, 133.1800, 'Saijo, Ehime', RN_RSMC, model='IDM', chip='analog')
L(JP_RN, 'Renesas', 'Takasaki Factory (phase-out announced 7/2026)', 'fab', 'Takasaki', 'JP', 36.3220, 139.0030, 'Takasaki, Gunma', RN_TAK, wafer=150, model='IDM', chip='analog')
L('GRP:Renesas', 'Renesas', 'Palm Bay fab', 'fab', 'Palm Bay', 'US', 28.0345, -80.5887, 'Palm Bay, Florida', RN_QA, model='IDM', chip='analog')
for ln, city, lat, lon, pl in (('Yonezawa Factory (back-end)', 'Yonezawa', 37.9220, 140.1170, 'Yonezawa, Yamagata'), ('Oita Factory (back-end)', 'Oita', 33.2400, 131.6100, 'Oita'), ('Nishiki Factory (back-end)', 'Nishiki', 32.2300, 130.8400, 'Nishiki, Kumamoto')):
    L(JP_RN, 'Renesas', ln, 'osat', city, 'JP', lat, lon, pl, RN_QA, model='IDM')
L('GRP:Renesas', 'Renesas', 'Beijing back-end (RSB)', 'osat', 'Beijing', 'CN', 39.7900, 116.5100, 'Beijing Economic-Technological Development Area', RN_QA, model='IDM')
L('GRP:Renesas', 'Renesas', 'Suzhou back-end (RSC)', 'osat', 'Suzhou', 'CN', 31.2990, 120.5850, 'Suzhou', RN_QA, model='IDM')
L('MY:renesas-semiconductor-malaysia-penang', 'Renesas', 'Penang back-end', 'osat', 'Penang', 'MY', 5.3000, 100.2800, 'Bayan Lepas, Penang', RN_QA, model='IDM')
L('GRP:Renesas', 'Renesas', 'Kuala Lumpur back-end (RSKL)', 'osat', 'Kuala Lumpur', 'MY', 3.1390, 101.6869, 'Kuala Lumpur', RN_QA, model='IDM')
# ---------------- Kioxia ----------------
KX_Y = 'https://www.kioxia.com/en-jp/about/yokkaichi.html'; KX_AD = 'https://www.kioxia-holdings.com/content/dam/kioxia-hd/en-jp/ir/event/asset/Kioxia-Analyst-Day-202509-en.pdf'
KX_K2 = 'https://www.kioxia.com/en-jp/about/news/2026/20260703-2.html'; SD_424 = 'https://investor.sandisk.com/static-files/20342379-a881-47e0-9b09-a5f44eaed483'
G['Kioxia'] = {'name': 'Kioxia', 'hq': 'JP', 'hq_a2': 'JP', 'model': 'IDM', 'src': KX_Y, 'year': 2026, 'orgs': ['JP:kioxia-holdings-corporation'],
    'note': 'Flash Ventures JV with Sandisk (Kioxia controls 100 % of wafer manufacturing; output 60/40): six fabs in Yokkaichi and two in Kitakami (Sandisk 424B7, 17 Feb 2026); the owner names only Fab 7, K1 and K2 – the five older Yokkaichi fabs are one record; Sandisk Penang back-end belongs to Sandisk, not counted here; SSD assembly in Yokkaichi is module production, not counted'}
JP_KX = 'JP:kioxia-holdings-corporation'; YK = (34.9650, 136.6250, 'Yokkaichi, Mie'); KT = (39.2870, 141.1130, 'Kitakami, Iwate')
L(JP_KX, 'Kioxia', 'Yokkaichi Fab 2–6 (five fabs, no per-fab breakdown by the owner)', 'fab', 'Yokkaichi', 'JP', *YK, SD_424, wafer=300, model='IDM', chip='memory')
L(JP_KX, 'Kioxia', 'Yokkaichi Fab 7', 'fab', 'Yokkaichi', 'JP', *YK, KX_Y, wafer=300, model='IDM', chip='memory', year=2022)
L(JP_KX, 'Kioxia', 'Kitakami K1', 'fab', 'Kitakami', 'JP', *KT, KX_AD, wafer=300, model='IDM', chip='memory')
L(JP_KX, 'Kioxia', 'Kitakami K2', 'fab', 'Kitakami', 'JP', *KT, KX_K2, wafer=300, model='IDM', chip='memory', year=2025)
# ---------------- Sony Semiconductor ----------------
SN_BASE = 'https://www.sony-semicon.com/en/company/base/index.html'; SN_OV = 'https://www.sony-semicon.com/en/company/base/overseas.html'
SN_JV = 'https://www.sony-semicon.com/en/news/2026/2026081101.html'; SN_TH = 'https://www.sony-semicon.com/en/news/2024/2024032801.html'
G['Sony'] = {'name': 'Sony Semiconductor Solutions', 'hq': 'JP', 'hq_a2': 'JP', 'model': 'IDM', 'src': SN_BASE, 'year': 2026, 'orgs': ['JP:sony-semiconductor-solutions-corporation'],
    'note': 'Owner lists its nine Japanese sites only as manufacturing bases (no wafer size or process per site); Koshi fab contributed to the JV with TSMC (Advanced Vision Semiconductor Manufacturing, Sony sole controlling shareholder, volume production expected 2029) counted under Sony; Thailand as group-level line'}
JP_SN = 'JP:sony-semiconductor-solutions-corporation'
for ln, city, lat, lon, pl in (('Kumamoto Technology Center', 'Kikuyo', 32.8810, 130.8250, 'Kikuyo, Kumamoto'), ('Nagasaki Technology Center', 'Isahaya', 32.8440, 130.0530, 'Isahaya, Nagasaki'),
                               ('Yamagata Technology Center', 'Tsuruoka', 38.7270, 139.8270, 'Tsuruoka, Yamagata'), ('Oita Technology Center', 'Oita', 33.2400, 131.6100, 'Oita'),
                               ('Oita Technology Center – Kunisaki Satellite', 'Kunisaki', 33.5650, 131.7320, 'Kunisaki, Oita'), ('Kagoshima Technology Center', 'Kirishima', 31.7410, 130.7630, 'Kirishima, Kagoshima')):
    L(JP_SN, 'Sony', ln, 'fab', city, 'JP', lat, lon, pl, SN_BASE, model='IDM', chip='others')
L(JP_SN, 'Sony', 'Shiroishi-Zao Technology Center (laser diodes)', 'fab', 'Shiroishi', 'JP', 38.0030, 140.6200, 'Shiroishi, Miyagi', SN_BASE, model='IDM', chip='others')
L(JP_SN, 'Sony', 'Higashiura Satellite (microdisplays)', 'fab', 'Higashiura', 'JP', 34.9770, 136.9660, 'Higashiura, Aichi', SN_BASE, model='IDM', chip='others')
L(JP_SN, 'Sony', 'Koshi fab (JV with TSMC, Advanced Vision Semiconductor Manufacturing)', 'fab', 'Koshi', 'JP', 32.8800, 130.7900, 'Koshi, Kumamoto', SN_JV, oecd='under construction', model='IDM', chip='others', year=2029)
L('GRP:Sony', 'Sony', 'Bangkadi assembly (Sony Device Technology Thailand, incl. Building 4)', 'osat', 'Pathum Thani', 'TH', 13.9700, 100.5500, 'Bangkadi Industrial Park', SN_TH, model='IDM', year=2024)
# ---------------- ROHM ----------------
RH_LOC = 'https://www.rohm.com/company/about/branch'; RH_RDM = 'https://micro.rohm.com/en/rdm/company/index.html'; RH_RAM = 'https://micro.rohm.com/en/ram/company/index.html'
RH_1H = 'https://fscdn.rohm.com/en/financial/account/2609_presentation_en.pdf'
G['ROHM'] = {'name': 'ROHM', 'hq': 'JP', 'hq_a2': 'JP', 'model': 'IDM', 'src': RH_LOC, 'year': 2026, 'orgs': ['JP:rohm-co-ltd'], 'nofab': ['DE-BY:rohm-semiconductor-gmbh-pobocka-mnichov'],
    'note': 'Domestic plants reorganised 1 Apr 2026 into ROHM Device Manufacturing (front-end) and ROHM Assembly Manufacturing (back-end); Chikugo 6→8-inch SiC conversion to FY2028; Miyazaki Plant No. 2 FAB line to start FY2027 (1H FY2026 presentation); ROHM Mechatech (dies, lead frames) not counted; SiCrystal Nuremberg = SiC substrates (kind wafer); Asia back-ends as group-level lines'}
JP_RH = 'JP:rohm-co-ltd'
L(JP_RH, 'ROHM', 'Kyoto Plant', 'fab', 'Kyoto', 'JP', 34.9700, 135.7400, 'Ukyo-ku, Kyoto', RH_LOC, model='IDM', chip='analog')
L(JP_RH, 'ROHM', 'Shiga Plant', 'fab', 'Otsu', 'JP', 35.0100, 135.8600, 'Otsu, Shiga', RH_LOC, model='IDM', chip='others')
L(JP_RH, 'ROHM', 'Chikugo Plant (Si and SiC)', 'fab', 'Chikugo', 'JP', 33.2000, 130.5000, 'Chikugo, Fukuoka', RH_RDM, model='IDM', chip='others')
L(JP_RH, 'ROHM', 'Hamamatsu Plant (incl. GaN)', 'fab', 'Hamamatsu', 'JP', 34.7100, 137.7300, 'Hamamatsu, Shizuoka', RH_RDM, model='IDM', chip='analog')
L(JP_RH, 'ROHM', 'Kasaoka Plant (front-end)', 'fab', 'Kasaoka', 'JP', 34.5070, 133.5070, 'Kasaoka, Okayama', RH_RDM, model='IDM', chip='analog')
L(JP_RH, 'ROHM', 'LAPIS Miyazaki Plant', 'fab', 'Miyazaki', 'JP', 31.8600, 131.3900, 'Kiyotake, Miyazaki', RH_LOC, model='IDM', chip='others')
L(JP_RH, 'ROHM', 'LAPIS Miyazaki Plant No. 2 (8-inch SiC)', 'fab', 'Kunitomi', 'JP', 31.9800, 131.3200, 'Kunitomi, Miyazaki', RH_1H, oecd='under construction', wafer=200, model='IDM', chip='others', year=2027)
L(JP_RH, 'ROHM', 'LAPIS Miyagi Plant', 'fab', 'Ohira', 'JP', 38.4300, 140.9100, 'Kurokawa-gun, Miyagi', RH_LOC, model='IDM', chip='logic')
L(JP_RH, 'ROHM', 'Kasaoka Plant (back-end)', 'osat', 'Kasaoka', 'JP', 34.5070, 133.5070, 'Kasaoka, Okayama', RH_RAM, model='IDM')
L(JP_RH, 'ROHM', 'Hirokawa Plant (back-end)', 'osat', 'Hirokawa', 'JP', 33.2300, 130.5500, 'Hirokawa, Fukuoka', RH_RAM, model='IDM')
L(JP_RH, 'ROHM', 'Yukuhashi Plant (back-end)', 'osat', 'Yukuhashi', 'JP', 33.7300, 130.9800, 'Yukuhashi, Fukuoka', RH_RAM, model='IDM')
L('GRP:ROHM', 'ROHM', 'Pathum Thani back-end (ROHM Integrated Systems Thailand)', 'osat', 'Pathum Thani', 'TH', 14.1200, 100.6300, 'Navanakorn Industrial Zone', RH_LOC, model='IDM')
L('GRP:ROHM', 'ROHM', 'Carmona back-end (ROHM Electronics Philippines)', 'osat', 'Carmona', 'PH', 14.3150, 121.0570, 'Carmona, Cavite', RH_LOC, model='IDM')
L('GRP:ROHM', 'ROHM', 'Kota Bharu back-end (ROHM Electronics Malaysia)', 'osat', 'Kota Bharu', 'MY', 6.1250, 102.2400, 'Kota Bharu, Kelantan', RH_LOC, model='IDM')
L('GRP:ROHM', 'ROHM', 'Daejeon back-end (ROHM Korea)', 'osat', 'Daejeon', 'KR', 36.3500, 127.3850, 'Daejeon', RH_LOC, model='IDM')
L('GRP:ROHM', 'ROHM', 'Tianjin back-end (ROHM Semiconductor China)', 'osat', 'Tianjin', 'CN', 39.0850, 117.2000, 'Tianjin', RH_LOC, model='IDM')
L('GRP:ROHM', 'ROHM', 'Dalian back-end (ROHM Electronics Dalian)', 'osat', 'Dalian', 'CN', 38.9140, 121.6150, 'Dalian', RH_LOC, model='IDM')
L('GRP:ROHM', 'ROHM', 'Nuremberg SiC substrates (SiCrystal)', 'wafer', 'Nuremberg', 'DE', 49.4521, 11.0767, 'Nuremberg', RH_LOC, model='IDM')
# ---------------- Toshiba ----------------
TS_SUB = 'https://toshiba.semicon-storage.com/ap-en/company/about/subsidiary.html'; TS_K23 = 'https://toshiba.semicon-storage.com/ap-en/company/news/news-topics/2023/04/corporate-20230424-1.html'
TS_K25 = 'https://toshiba.semicon-storage.com/ap-en/company/news/news-topics/2025/06/corporate-20250617-1.html'; TS_HM = 'https://toshiba.semicon-storage.com/ap-en/company/news/news-topics/2025/03/corporate-20250305-1.html'
TS_JSC = 'https://www.jsemicon.co.jp/eng/company/about.htm'; TS_TST = 'https://toshiba.semicon-storage.com/ap-en/company/about/omc/tst.html'
G['Toshiba'] = {'name': 'Toshiba Electronic Devices & Storage', 'hq': 'JP', 'hq_a2': 'JP', 'model': 'IDM', 'src': TS_SUB, 'year': 2026, 'orgs': ['JP:toshiba-electronic-devices-storage-corpo'],
    'note': 'Kaga new 300 mm fab phase 1 in mass production since 2/2025 (owner release 17 Jun 2025); phase 2 construction depends on market (release 23 May 2024) – planned; Japan Semiconductor Corporation (100 % subsidiary) sites counted; Toshiba Information Equipment Philippines (HDD/SSD) not a chip site; Thailand as group-level line'}
JP_TS = 'JP:toshiba-electronic-devices-storage-corpo'; KG = (36.4500, 136.5500, 'Nomi, Ishikawa'); HM = (34.8200, 134.6000, 'Taishi, Hyogo')
L(JP_TS, 'Toshiba', 'Kaga Toshiba Electronics – existing lines (200/300 mm)', 'fab', 'Nomi', 'JP', *KG, TS_K23, model='IDM', chip='others')
L(JP_TS, 'Toshiba', 'Kaga Toshiba Electronics – new 300 mm fab, phase 1', 'fab', 'Nomi', 'JP', *KG, TS_K25, wafer=300, model='IDM', chip='others', year=2025)
L(JP_TS, 'Toshiba', 'Kaga Toshiba Electronics – new 300 mm fab, phase 2', 'fab', 'Nomi', 'JP', *KG, 'https://toshiba.semicon-storage.com/ap-en/company/news/news-topics/2024/05/corporate-20240523-1.html', oecd='planned', wafer=300, model='IDM', chip='others')
L(JP_TS, 'Toshiba', 'Himeji Operations – front-end (Si discrete, SiC)', 'fab', 'Taishi', 'JP', *HM, TS_K25, model='IDM', chip='others')
L(JP_TS, 'Toshiba', 'Japan Semiconductor – Iwate Operations', 'fab', 'Kitakami', 'JP', 39.2870, 141.1130, 'Kitakami, Iwate', TS_JSC, model='foundry', chip='others')
L(JP_TS, 'Toshiba', 'Japan Semiconductor – Oita Operations', 'fab', 'Oita', 'JP', 33.2400, 131.6100, 'Oita', TS_JSC, model='foundry', chip='others')
L(JP_TS, 'Toshiba', 'Himeji Operations – back-end (new building 2025)', 'osat', 'Taishi', 'JP', *HM, TS_HM, model='IDM', year=2025)
L(JP_TS, 'Toshiba', 'Himeji Toshiba E.P. (back-end)', 'osat', 'Himeji', 'JP', 34.8200, 134.6000, 'Hyogo', TS_SUB, model='IDM')
L(JP_TS, 'Toshiba', 'Buzen Toshiba Electronics (back-end)', 'osat', 'Buzen', 'JP', 33.6100, 131.1300, 'Buzen, Fukuoka', TS_SUB, model='IDM')
L('GRP:Toshiba', 'Toshiba', 'Prachinburi back-end (Toshiba Semiconductor Thailand)', 'osat', 'Prachinburi', 'TH', 13.9500, 101.6300, '304 Industrial Park', TS_TST, model='IDM', year=2013)
# ---------------- Mitsubishi Electric ----------------
ME_LOC = 'https://www.mitsubishielectric.com/semiconductors/powerdevices/network/location/'; ME_TOP = 'https://www.mitsubishielectric.com/semiconductors/topics/2023/01.html'; ME_ALL = 'https://www.mitsubishielectric.com/en/about/locations/'
G['Mitsubishi Electric'] = {'name': 'Mitsubishi Electric', 'hq': 'JP', 'hq_a2': 'JP', 'model': 'IDM', 'src': ME_LOC, 'year': 2026, 'orgs': ['JP:mitsubishi-electric-corporation-semicond'],
    'nofab': ['DE-BY:semikron-vincotech-gmbh-mitsubishi-elect'],
    'note': 'Shisui Plant (8-inch SiC) completed 1 Oct 2025, pilot production 2026 – counted as in production; Fukuoka new assembly building completed 15 Apr 2026, operation from 10/2026; Vincotech Unterhaching is development/HQ, production in Bicske (group-level line); Hefei as group-level line'}
JP_ME = 'JP:mitsubishi-electric-corporation-semicond'; KS = (32.8800, 130.7900, 'Koshi, Kumamoto'); FK = (33.5700, 130.2700, 'Imajuku, Nishi-ku, Fukuoka')
L(JP_ME, 'Mitsubishi Electric', 'Power Device Works Kumamoto (Koshi) – wafer processing', 'fab', 'Koshi', 'JP', *KS, ME_LOC, model='IDM', chip='others')
L(JP_ME, 'Mitsubishi Electric', 'Melco Power Semiconductor Chip Corp. (Koshi) – wafer processing', 'fab', 'Koshi', 'JP', *KS, ME_LOC, model='IDM', chip='others')
L(JP_ME, 'Mitsubishi Electric', 'Shisui Plant (8-inch SiC)', 'fab', 'Kikuchi', 'JP', 32.9100, 130.8700, 'Shisui, Kikuchi, Kumamoto', ME_TOP, wafer=200, model='IDM', chip='others', year=2026)
L(JP_ME, 'Mitsubishi Electric', 'Fukuyama Factory (12-inch Si power)', 'fab', 'Fukuyama', 'JP', 34.4900, 133.3600, 'Fukuyama, Hiroshima', ME_TOP, wafer=300, model='IDM', chip='others', year=2024)
L(JP_ME, 'Mitsubishi Electric', 'High Frequency & Optical Device Works (Itami)', 'fab', 'Itami', 'JP', 34.7840, 135.4010, 'Itami, Hyogo', ME_ALL, model='IDM', chip='others')
L(JP_ME, 'Mitsubishi Electric', 'Power Device Works Fukuoka – assembly & inspection (new building 2026)', 'osat', 'Fukuoka', 'JP', *FK, ME_TOP, model='IDM', year=2026)
L(JP_ME, 'Mitsubishi Electric', 'Melco Power Device – Fukuoka Plant', 'osat', 'Fukuoka', 'JP', *FK, ME_LOC, model='IDM')
L(JP_ME, 'Mitsubishi Electric', 'Melco Power Device – Hikami Plant', 'osat', 'Tanba', 'JP', 35.1700, 135.0400, 'Tanba, Hyogo', ME_LOC, model='IDM')
L(JP_ME, 'Mitsubishi Electric', 'Melco Power Device – Toyooka Plant', 'osat', 'Toyooka', 'JP', 35.5400, 134.8200, 'Toyooka, Hyogo', ME_LOC, model='IDM')
L(JP_ME, 'Mitsubishi Electric', 'Melco Power Device – Nijo Plant', 'osat', 'Itoshima', 'JP', 33.5100, 130.1200, 'Itoshima, Fukuoka', ME_LOC, model='IDM')
L(JP_ME, 'Mitsubishi Electric', 'Melco Power Device – Shimane Plant', 'osat', 'Masuda', 'JP', 34.6700, 131.8400, 'Masuda, Shimane', ME_LOC, model='IDM')
L('GRP:Mitsubishi Electric', 'Mitsubishi Electric', 'Hefei assembly (Mitsubishi Electric GEM Power Device)', 'osat', 'Hefei', 'CN', 31.8200, 117.2300, 'Hefei, Anhui', ME_LOC, model='IDM')
L('GRP:Mitsubishi Electric', 'Mitsubishi Electric', 'Bicske assembly (Vincotech Hungary)', 'osat', 'Bicske', 'HU', 47.4900, 18.6400, 'Bicske', ME_LOC, model='IDM')
# ---------------- names, sources ----------------
FL['grp_names'].update({'Texas Instruments': 'Texas Instruments', 'onsemi': 'onsemi', 'Renesas': 'Renesas Electronics', 'Kioxia': 'Kioxia', 'Sony': 'Sony Semiconductor Solutions', 'ROHM': 'ROHM', 'Toshiba': 'Toshiba Electronic Devices & Storage', 'Mitsubishi Electric': 'Mitsubishi Electric'})
FL['src'].append(['Owner-source research section B, 8 Dec 2026 (Drive _____RADAR/Capacity/Capacity.xlsx docs B1-B8: TI, onsemi, Renesas, Kioxia, Sony, ROHM, Toshiba, Mitsubishi Electric; owner URLs per row, each opened 8 Dec 2026)', ''])
FL['read'] = '2026-12-08'
# sanity
keys = set()
for l in L_:
    k = (l['grp'], l['line']); assert k not in keys, k; keys.add(k)
    assert l['oecd'] in ('in-production', 'under construction', 'planned'), l
    assert l['kind'] in ('fab', 'osat', 'test', 'wafer', 'research'), l
    assert l['src'].startswith('https://'), l
json.dump(FL, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines', N0, '->', len(L_), '; groups', len(G))
from collections import Counter
print(Counter(l['grp'] for l in L_ if l['grp'] in ('Texas Instruments', 'onsemi', 'Renesas', 'Kioxia', 'Sony', 'ROHM', 'Toshiba', 'Mitsubishi Electric')))
print(Counter(l['oecd'] for l in L_), Counter(l['kind'] for l in L_), sum(1 for l in L_ if l['org'].startswith('GRP:')), 'GRP lines')
