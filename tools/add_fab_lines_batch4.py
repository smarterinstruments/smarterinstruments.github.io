#!/usr/bin/env python3
"""Batch 4 (8 Dec 2026): the rest of the owner-source research in Drive _____RADAR/Capacity/Capacity.xlsx (Gemini):
section A documents 4-6 (Micron, GlobalFoundries, UMC) and section B documents B9-B32 (Nexperia, Tower, Wolfspeed, Microchip,
PSMC, Winbond, Nanya, Macronix, Hua Hong, YMTC, CXMT, Nexchip, Rapidus, DB HiTek, SK keyfoundry, SilTerra, ams-OSRAM, Elmos,
IHP; SiCrystal = substrates, already a wafer line of ROHM). B13-B16 (Analog Devices, Skyworks, Qorvo, VIS) are missing from the
file. Owner pages, filings and dated releases only; the URLs used below were opened on 8 Dec 2026 or are the owner's filing
quoted by the research. WSPM figures the owners publish are not stored (no field in the model); nothing estimated."""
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
N0 = len(L_)
# ---------------- Micron (doc 4) ----------------
MU_10K = 'https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm'; MU_Q4 = 'https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-FY26-Prepared-Remarks.pdf'
MU_CERT = 'https://www.micron.com/about/company/quality/quality-certifications'; MU_PROF = 'https://www.micron.com/about/company/corporate-profile'
G['Micron'].pop('pending', None)
G['Micron']['note'] = 'Owner list complete (Form 10-K FY2026, Q4 FY26 prepared remarks 30 Sep 2026, certification register); Tainan is listed by the owner as a manufacturing location without a stated function – not counted as a line; Clay NY: up to four fabs over 20+ years, only the first counted as a line plus one planned record'
US_MU = 'US:micron-technology-inc'; BO = (43.525, -116.244, 'Micron Boise campus'); CL = (43.187, -76.189, 'Clay, Onondaga County'); HI = (34.41, 132.73, 'Yoshikawa Industrial Park'); SG = (1.44, 103.79, 'Woodlands, Singapore')
find('Micron', 'Boise ID1')['src'] = MU_10K; find('Micron', 'Boise ID1')['year'] = 2027
d = find('Micron', 'Boise ID2'); d['oecd'] = 'under construction'; d['src'] = MU_10K; d['year'] = 2028
d = find('Micron', 'Clay, New York fab 1'); d['src'] = MU_10K; d['year'] = 2030
L(US_MU, 'Micron', 'Clay, New York – further fabs (up to four on the site)', 'fab', 'Clay', 'US', *CL, MU_10K, oecd='planned', wafer=300, model='IDM', chip='memory')
find('Micron', 'Manassas Fab 6')['src'] = MU_10K
d = find('Micron', 'Hiroshima new fab (HBM)'); d['line'] = 'Hiroshima new cleanroom (DRAM, groundbreaking 7/2026)'; d['src'] = MU_10K; d['year'] = 2028
d = find('Micron', 'Taichung fab (Houli)'); d['line'] = 'Taichung Fab 16 (Houli)'; d['src'] = MU_CERT
d = find('Micron', 'Taoyuan fab'); d['line'] = 'Taoyuan Fab 11'; d['src'] = MU_CERT
L(US_MU, 'Micron', 'Taichung back-end (MTB)', 'osat', 'Taichung', 'TW', 24.31, 120.73, 'Houli, Taichung', MU_CERT, model='IDM', abroad=True)
L(US_MU, 'Micron', 'Tongluo fab (ex-PSMC P5, acquired 3/2026)', 'fab', 'Tongluo', 'TW', 24.49, 120.78, 'Tongluo, Miaoli', MU_10K, oecd='under construction', wafer=300, model='IDM', chip='memory', year=2027, abroad=True)
L(US_MU, 'Micron', 'Tongluo second cleanroom', 'fab', 'Tongluo', 'TW', 24.49, 120.78, 'Tongluo, Miaoli', MU_10K, oecd='under construction', wafer=300, model='IDM', chip='memory', abroad=True)
find('Micron', "Xi'an assembly & test")['src'] = MU_CERT
L('GRP:Micron', 'Micron', 'Singapore Fab 10 (NAND)', 'fab', 'Singapore', 'SG', *SG, MU_CERT, wafer=300, model='IDM', chip='memory')
L('GRP:Micron', 'Micron', 'Singapore new NAND fab (groundbreaking 1/2026)', 'fab', 'Singapore', 'SG', *SG, MU_10K, oecd='under construction', wafer=300, model='IDM', chip='memory', year=2028)
L('GRP:Micron', 'Micron', 'Singapore assembly & test (MSB)', 'osat', 'Singapore', 'SG', *SG, MU_CERT, model='IDM')
L('GRP:Micron', 'Micron', 'Singapore HBM advanced packaging (groundbreaking 1/2025)', 'osat', 'Singapore', 'SG', *SG, MU_10K, oecd='under construction', model='IDM', year=2027)
find('Micron', 'Batu Kawan assembly & test')['src'] = MU_CERT; find('Micron', 'Muar assembly & test')['src'] = MU_CERT; find('Micron', 'Sanand ATMP')['src'] = MU_10K
# ---------------- GlobalFoundries (doc 5) ----------------
GF_MALTA = 'https://gf.com/manufacturing/malta/'; GF_DD = 'https://gf.com/manufacturing/dresden/'; GF_MFG = 'https://gf.com/manufacturing/'
GF_NEW1 = 'https://gf.com/news-and-events/news/globalfoundries-breaks-ground-on-first-new-semiconductor-fab-under-landmark-us-japan-initiative/'
GF_INT = 'https://gf.com/news-and-events/news/globalfoundries-reaches-agreement-to-establish-us-based-supply-of-silicon-interposers-for-advanced-ai-packaging/'
GF_AUD = 'https://gf.com/wp-content/uploads/2026/05/Conflict-minerals-audit-report-04-23-2026.pdf'
GF_AMF = 'https://gf.com/news-and-events/news/globalfoundries-acquires-advanced-micro-foundry-accelerating-silicon-photonics-global-leadership-and-expanding-ai-infrastructure-portfolio/'
G['GlobalFoundries']['note'] = 'Owner list complete (manufacturing pages, audit report 23 Apr 2026, releases 2025-2026); Guangzhou is a local manufacturing partner, not an owned fab – not counted; Malta new fab 2 of the U.S.-Japan initiative planned (release 13 Nov 2026)'
US_GF = 'US:globalfoundries-inc'; MA = (42.97, -73.756, 'Luther Forest Technology Campus'); WD = (1.436, 103.766, 'Woodlands')
find('GlobalFoundries', 'Fab 8 Malta')['src'] = GF_MALTA
L(US_GF, 'GlobalFoundries', 'Malta new fab 1 (U.S.-Japan initiative, groundbreaking 13 Nov 2026)', 'fab', 'Malta', 'US', *MA, GF_NEW1, oecd='under construction', wafer=300, model='foundry', year=2029)
L(US_GF, 'GlobalFoundries', 'Malta new fab 2 (U.S.-Japan initiative)', 'fab', 'Malta', 'US', *MA, GF_NEW1, oecd='planned', wafer=300, model='foundry')
L(US_GF, 'GlobalFoundries', 'Malta silicon interposers / advanced packaging (ramp 1H 2028)', 'osat', 'Malta', 'US', *MA, GF_INT, oecd='under construction', model='foundry', year=2028)
d = find('GlobalFoundries', 'Fab 1 Dresden'); d['src'] = GF_DD
L('DE-SN:globalfoundries-dresden', 'GlobalFoundries', 'Dresden expansion (SPRINT, construction started 2026)', 'fab', 'Dresden', 'DE', 51.125, 13.716, 'Wilschdorf, Dresden', GF_DD, oecd='under construction', wafer=300, model='foundry')
d = find('GlobalFoundries', 'Singapore new fab (first tool 2022)'); d['line'] = 'Singapore Fab 7H (expansion of Fab 7, limited production 2023)'; d['src'] = 'https://www.sec.gov/Archives/edgar/data/1709048/000170904824000013/gfs-20231231.htm'; d['year'] = 2023
for f in ('Fab 2', 'Fab 3', 'Fab 5'):
    L('GRP:GlobalFoundries', 'GlobalFoundries', 'Singapore %s (200 mm)' % f, 'fab', 'Singapore', 'SG', *WD, GF_AUD, wafer=200, model='foundry')
L('GRP:GlobalFoundries', 'GlobalFoundries', 'Singapore silicon photonics foundry (Advanced Micro Foundry, acquired 11/2025)', 'fab', 'Singapore', 'SG', 1.30, 103.79, 'Singapore Science Park', GF_AMF, wafer=200, model='foundry', chip='others')
L('GRP:GlobalFoundries', 'GlobalFoundries', 'Singapore advanced packaging center', 'osat', 'Singapore', 'SG', *WD, GF_MFG, model='foundry')
# ---------------- UMC (doc 6) ----------------
UMC_FI = 'https://www.umc.com/en/Html/fab_information'; UMC_OV = 'https://www.umc.com/en/About/about_overview'; UMC_P6 = 'https://www.umc.com/en/News/press_release/Content/corporate/20210428-2'; UMC_MS = 'https://www.umc.com/en/Milestone/UMC_milestone/Index/2020-Now'
G['UMC']['note'] = 'Owner list complete (12 fabs: 4 × 300 mm, 7 × 200 mm, 1 × 150 mm); Fab 12A phases P5 and P6 as separate records (release 28 Apr 2021); Intel 12 nm collaboration uses Intel fabs – not counted'
TW_UMC = 'TW:united-microelectronics-corporation-umc'; TN = (23.1008, 120.274, 'Southern Taiwan Science Park')
d = find('UMC', 'Fab 12A'); d['line'] = 'Fab 12A P1–P4'; d['src'] = UMC_OV
L(TW_UMC, 'UMC', 'Fab 12A P5', 'fab', 'Tainan', 'TW', *TN, UMC_P6, wafer=300, node='28/22 nm', model='foundry', chip='logic', year=2021)
L(TW_UMC, 'UMC', 'Fab 12A P6', 'fab', 'Tainan', 'TW', *TN, UMC_P6, wafer=300, node='28/22 nm', model='foundry', chip='logic', year=2023)
d = find('UMC', 'Fab 12i Singapore'); d['line'] = 'Fab 12i P1/P2 Singapore'
L('GRP:UMC', 'UMC', 'Fab 12i P3 Singapore (22 nm, opened 4/2025)', 'fab', 'Singapore', 'SG', 1.37, 103.95, 'Pasir Ris', UMC_MS, wafer=300, node='22 nm', model='foundry', chip='logic', year=2025)
# ---------------- Nexperia (B9) ----------------
NX_MFG = 'https://www.nexperia.com/about/worldwide-locations/manufacturing'
G['Nexperia'] = {'name': 'Nexperia', 'hq': 'NL', 'hq_a2': 'NL', 'model': 'IDM', 'src': NX_MFG, 'year': 2026, 'orgs': ['NL:nexperia-b-v', 'MY:nexperia-malaysia-sdn-bhd', 'CN:nexperia-china-wingtech-dongguan-assembl'],
    'nofab': ['NL:nexperia-b-v', 'DE-BY:nexperia-germany-gmbh-r-d-a-pobocka-v-ba'],
    'note': 'Nijmegen = HQ/R&D (no fab); Newport fab sold to Vishay (2024) and the Tata Electronics partnership (9/2026) not counted; the owner states its Chinese subsidiaries (Dongguan) currently do not operate under Nexperia B.V. control – line kept with the owner note; Hamburg, Manchester and Cabuyao as group-level lines'}
L('GRP:Nexperia', 'Nexperia', 'Hamburg wafer fab (150/200 mm, Si, SiC, GaN)', 'fab', 'Hamburg', 'DE', 53.59, 9.97, 'Stresemannallee, Hamburg', NX_MFG, model='IDM', chip='others')
L('GRP:Nexperia', 'Nexperia', 'Manchester wafer fab (150/200 mm)', 'fab', 'Stockport', 'GB', 53.38, -2.11, 'Hazel Grove, Stockport', NX_MFG, model='IDM', chip='others')
L('MY:nexperia-malaysia-sdn-bhd', 'Nexperia', 'Seremban assembly & test', 'osat', 'Seremban', 'MY', 2.69, 101.94, 'Tuanku Jaafar Industrial Park', NX_MFG, model='IDM')
L('GRP:Nexperia', 'Nexperia', 'Cabuyao assembly & test', 'osat', 'Cabuyao', 'PH', 14.25, 121.13, 'Light Industry Science Park, Laguna', NX_MFG, model='IDM')
L('CN:nexperia-china-wingtech-dongguan-assembl', 'Nexperia', 'Dongguan assembly & test (not under Nexperia B.V. control per owner)', 'osat', 'Dongguan', 'CN', 22.97, 114.00, 'Huangjiang Town', NX_MFG, model='IDM')
# ---------------- Tower Semiconductor (B10) ----------------
TW_20F = 'https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm'; TW_JP = 'https://ir.towersemi.com/news-releases/news-release-details/tower-semiconductor-announces-plans-expand-300mm-capacity-japan/'; TW_TPS = 'https://towersemi.com/tpsco-manufacturing-facilities/'
G['Tower'] = {'name': 'Tower Semiconductor', 'hq': 'IL', 'hq_a2': 'IL', 'model': 'foundry', 'src': TW_20F, 'year': 2026,
    'orgs': ['IL:tower-semiconductor-ltd', 'IT:tower-semiconductor-agrate-300mm-fab', 'JP:tower-partners-semiconductor-co-ltd-tpsc'],
    'note': 'Fab 1 Migdal Haemek operated until 2025 (Form 20-F) – not counted; Fab 10 Agrate is the ST-managed R3 fab shared with ST (also a line of ST); TPSCo (51 % Tower / 49 % NTCJ) restructuring targeted 1 Apr 2027: Fab 7 Uozu to Tower, Fab 5 Tonami to NTCJ; Arai (Niigata) operated through mid-2022 – not counted; Intel New Mexico capacity agreement not a Tower fab; US fabs as group-level lines'}
L('IL:tower-semiconductor-ltd', 'Tower', 'Fab 2 Migdal Haemek', 'fab', 'Migdal HaEmek', 'IL', 32.67, 35.24, 'Migdal HaEmek', TW_20F, model='foundry', chip='analog', year=2003)
L('IT:tower-semiconductor-agrate-300mm-fab', 'Tower', 'Fab 10 Agrate (300 mm, shared with STMicroelectronics R3)', 'fab', 'Agrate Brianza', 'IT', 45.57, 9.35, 'Agrate Brianza', TW_20F, wafer=300, model='foundry', chip='analog')
L('GRP:Tower', 'Tower', 'Fab 3 Newport Beach', 'fab', 'Newport Beach', 'US', 33.65, -117.86, 'Newport Beach, California', TW_20F, wafer=200, model='foundry', chip='analog')
L('GRP:Tower', 'Tower', 'Fab 9 San Antonio', 'fab', 'San Antonio', 'US', 29.42, -98.49, 'San Antonio, Texas', TW_20F, wafer=200, model='foundry', chip='analog', year=2016)
JP_TP = 'JP:tower-partners-semiconductor-co-ltd-tpsc'
L(JP_TP, 'Tower', 'Fab 7 Uozu (TPSCo, 300 mm)', 'fab', 'Uozu', 'JP', 36.82, 137.41, 'Uozu, Toyama', TW_20F, wafer=300, node='65 nm', model='foundry', chip='analog')
L(JP_TP, 'Tower', 'Fab 5 Tonami (TPSCo, 200 mm)', 'fab', 'Tonami', 'JP', 36.65, 136.96, 'Tonami, Toyama', TW_20F, wafer=200, model='foundry', chip='analog')
L(JP_TP, 'Tower', 'Uozu 300 mm expansion (photonics; land purchase pending METI subsidy)', 'fab', 'Uozu', 'JP', 36.82, 137.41, 'Uozu, Toyama', TW_JP, oecd='planned', wafer=300, model='foundry', chip='others')
# ---------------- Wolfspeed (B11) ----------------
WS_10K = 'https://www.sec.gov/Archives/edgar/data/895419/000089541926000054/wolf-20260628.htm'
G['Wolfspeed'] = {'name': 'Wolfspeed', 'hq': 'US', 'hq_a2': 'US', 'model': 'IDM', 'src': WS_10K, 'year': 2026, 'orgs': ['US:wolfspeed-inc'],
    'note': 'Durham 150 mm device fab closed (Form 10-K FY2026); Saarland (Ensdorf) project not in the FY2026 properties list – not counted; Farmers Branch sold FY2025; substrate sites counted as wafer lines (Siler City, Durham materials)'}
US_WS = 'US:wolfspeed-inc'
L(US_WS, 'Wolfspeed', 'Mohawk Valley Fab (200 mm SiC)', 'fab', 'Marcy', 'US', 43.17, -75.29, 'Marcy, New York', WS_10K, wafer=200, model='IDM', chip='others', abroad=False)
L(US_WS, 'Wolfspeed', 'Siler City SiC materials (John Palmour Manufacturing Center)', 'wafer', 'Siler City', 'US', 35.72, -79.46, 'Siler City, North Carolina', WS_10K, model='IDM')
L(US_WS, 'Wolfspeed', 'Durham SiC substrate manufacturing', 'wafer', 'Durham', 'US', 35.90, -78.82, 'Silicon Drive, Durham', WS_10K, model='IDM')
L(US_WS, 'Wolfspeed', 'Fayetteville power modules (R&D/production)', 'osat', 'Fayetteville', 'US', 36.08, -94.16, 'Fayetteville, Arkansas', WS_10K, model='IDM')
# ---------------- Microchip (B12) ----------------
MC_10K = 'https://www.sec.gov/Archives/edgar/data/827054/000082705426000016/mchp-20260331.htm'
G['Microchip'] = {'name': 'Microchip Technology', 'hq': 'US', 'hq_a2': 'US', 'model': 'IDM', 'src': MC_10K, 'year': 2026,
    'orgs': ['US:microchip-technology-incorporated', 'IE:microchip-technology-ireland-ennis-dubli', 'GB:microchip-technology-caldicot-ltd-wales'], 'nofab': ['DE-BY:microchip-technology-germany-gmbh'],
    'note': 'Fab 2 closed 5/2025 (Form 10-K FY2026); Fab 4 and Fab 5 expansions paused through FY2027; aerospace & defence test/assembly sites in DE, FR, IE, GB, PH, TH, US per 10-K – Ennis and Caldicot kept as the radar organisations; Thailand and Philippines as group-level lines'}
US_MC = 'US:microchip-technology-incorporated'
L(US_MC, 'Microchip', 'Fab 4 Gresham (200 mm)', 'fab', 'Gresham', 'US', 45.50, -122.43, 'Gresham, Oregon', MC_10K, wafer=200, model='IDM', chip='logic')
L(US_MC, 'Microchip', 'Fab 5 Colorado Springs (150 mm; 200 mm expansion paused)', 'fab', 'Colorado Springs', 'US', 38.83, -104.82, 'Colorado Springs, Colorado', MC_10K, wafer=150, model='IDM', chip='others')
L('IE:microchip-technology-ireland-ennis-dubli', 'Microchip', 'Ennis high-reliability assembly & test', 'osat', 'Ennis', 'IE', 52.84, -8.98, 'Ennis, County Clare', MC_10K, model='IDM')
L('GB:microchip-technology-caldicot-ltd-wales', 'Microchip', 'Caldicot high-reliability assembly & test', 'osat', 'Caldicot', 'GB', 51.59, -2.75, 'Caldicot, Monmouthshire', MC_10K, model='IDM')
L('GRP:Microchip', 'Microchip', 'Thailand assembly & test (near Bangkok)', 'osat', 'Chachoengsao', 'TH', 13.69, 101.07, 'Chachoengsao', MC_10K, model='IDM')
L('GRP:Microchip', 'Microchip', 'Calamba test facility', 'osat', 'Calamba', 'PH', 14.21, 121.16, 'Calamba, Laguna', MC_10K, model='IDM')
# ---------------- PSMC (B17) ----------------
PS_CT = 'https://www.powerchip.com/en-global/contact/psmc-contact-us'; PS_316 = 'https://www.powerchip.com/en-global/insights/press-releases/content/20260316'
G['PSMC'] = {'name': 'Powerchip Semiconductor Manufacturing (PSMC)', 'hq': 'TW', 'hq_a2': 'TW', 'model': 'foundry', 'src': PS_CT, 'year': 2026, 'orgs': ['TW:powerchip-semiconductor-manufacturing-co'],
    'note': 'Tongluo P5 sold to Micron (completed 16 Mar 2026) – counted under Micron; Tata Electronics Dholera and JSMC (Miyagi) are partnerships, not PSMC fabs; wafer sizes from the owner names (P = 12-inch, 8 = 8-inch)'}
TW_PS = 'TW:powerchip-semiconductor-manufacturing-co'; HS = (24.7785, 121.0121, 'Hsinchu Science Park')
L(TW_PS, 'PSMC', 'Fab P1/2 Hsinchu', 'fab', 'Hsinchu', 'TW', *HS, PS_CT, wafer=300, model='foundry', chip='logic')
L(TW_PS, 'PSMC', 'Fab P3 Hsinchu', 'fab', 'Hsinchu', 'TW', *HS, PS_316, wafer=300, model='foundry', chip='memory')
L(TW_PS, 'PSMC', 'Fab 8A Hsinchu', 'fab', 'Hsinchu', 'TW', *HS, PS_CT, wafer=200, model='foundry', chip='analog')
L(TW_PS, 'PSMC', 'Fab 8B Jhunan', 'fab', 'Zhunan', 'TW', 24.68, 120.90, 'Jhunan Science Park, Miaoli', PS_CT, wafer=200, model='foundry', chip='others')
# ---------------- Winbond (B18) ----------------
WB_AR = 'https://www.winbond.com/export/sites/winbond/about-winbond/investor/financial-information/annual-report/report/2025_Winbond_Annual_Report__EN.pdf?__locale=en'; NV_AR = 'https://www.nuvoton.com/export/sites/nuvoton/about-nuvoton/investors/2025-Nuvoton-annual-report-v3.pdf'
G['Winbond'] = {'name': 'Winbond Electronics (incl. Nuvoton)', 'hq': 'TW', 'hq_a2': 'TW', 'model': 'IDM', 'src': WB_AR, 'year': 2026, 'orgs': ['TW:winbond-electronics-corporation'],
    'note': 'Two 12-inch fabs (CTSP Taichung, STSP Kaohsiung) per Annual Report 2025; Nuvoton 6-inch fab (Hsinchu) per Nuvoton Annual Report 2025; TPSCo fabs (49 % NTCJ) counted under Tower; Infineon NOR/F-RAM acquisition (9/2026) carries no fab'}
TW_WB = 'TW:winbond-electronics-corporation'
L(TW_WB, 'Winbond', 'Taichung CTSP fab (12-inch)', 'fab', 'Taichung', 'TW', 24.21, 120.62, 'Central Taiwan Science Park', WB_AR, wafer=300, model='IDM', chip='memory')
L(TW_WB, 'Winbond', 'Kaohsiung fab (12-inch)', 'fab', 'Kaohsiung', 'TW', 22.80, 120.27, 'Southern Taiwan Science Park, Luzhu', WB_AR, wafer=300, model='IDM', chip='memory')
L(TW_WB, 'Winbond', 'Nuvoton 6-inch fab (Hsinchu)', 'fab', 'Hsinchu', 'TW', *HS, NV_AR, wafer=150, model='IDM', chip='analog')
# ---------------- Nanya (B19) ----------------
NY_TL = 'https://www.nanya.com/en/About/27/Corporate'
G['Nanya'] = {'name': 'Nanya Technology', 'hq': 'TW', 'hq_a2': 'TW', 'model': 'IDM', 'src': NY_TL, 'year': 2026, 'orgs': ['TW:nanya-technology-corporation'],
    'note': 'Corporate timeline: Fab 3A (full capacity 11/2008), Fab 3A-N (groundbreaking 7/2015), new fab 5A (groundbreaking 6/2022), 3D wafer packaging & testing fab (groundbreaking 11/2026); conventional packaging by Formosa group OSATs – not counted'}
TW_NY = 'TW:nanya-technology-corporation'; TS = (25.05, 121.42, 'Nanlin Technology Park, Taishan')
L(TW_NY, 'Nanya', 'Fab 3A', 'fab', 'New Taipei', 'TW', *TS, NY_TL, wafer=300, model='IDM', chip='memory', year=2008)
L(TW_NY, 'Nanya', 'Fab 3A-N', 'fab', 'New Taipei', 'TW', *TS, NY_TL, wafer=300, model='IDM', chip='memory')
L(TW_NY, 'Nanya', 'Fab 5A (groundbreaking 6/2022)', 'fab', 'New Taipei', 'TW', *TS, NY_TL, oecd='under construction', wafer=300, model='IDM', chip='memory')
L(TW_NY, 'Nanya', 'Pingtung 3D wafer packaging & testing fab (groundbreaking 11/2026)', 'osat', 'Pingtung', 'TW', 22.65, 120.49, 'Pingtung Science Park', NY_TL, oecd='under construction', model='IDM')
# ---------------- Macronix (B20) ----------------
MX_OV = 'https://www.mxic.com.tw/en-us/about/Pages/company-overview.aspx'; MX_CT = 'https://www.mxic.com.tw/en-us/about/contacts/Pages/default.aspx'
G['Macronix'] = {'name': 'Macronix International', 'hq': 'TW', 'hq_a2': 'TW', 'model': 'IDM', 'src': MX_OV, 'year': 2026, 'orgs': ['TW:macronix-international-co-ltd'],
    'note': 'Owner lists one 12-inch fab (Fab 5) and one 8-inch fab (Fab 2) plus the Test Building; Fab 1 (6-inch) sold in 2021 – not counted; packaging by external OSATs'}
TW_MX = 'TW:macronix-international-co-ltd'
L(TW_MX, 'Macronix', 'Fab 5 (12-inch)', 'fab', 'Hsinchu', 'TW', *HS, MX_OV, wafer=300, model='IDM', chip='memory')
L(TW_MX, 'Macronix', 'Fab 2 (8-inch)', 'fab', 'Hsinchu', 'TW', *HS, MX_OV, wafer=200, model='IDM', chip='memory')
L(TW_MX, 'Macronix', 'Test Building (Hsinchu)', 'test', 'Hsinchu', 'TW', *HS, MX_CT, model='IDM')
# ---------------- Hua Hong (B21) ----------------
HH_3Q = 'https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1105/2026110500668.pdf'
G['Hua Hong'] = {'name': 'Hua Hong Grace Semiconductor', 'hq': 'CN', 'hq_a2': 'CN', 'model': 'foundry', 'src': HH_3Q, 'year': 2026, 'orgs': ['CN:hua-hong-semiconductor-limited'],
    'note': '3Q 2026 announcement (5 Nov 2026): three 8-inch and one 12-inch fab in Shanghai (Jinqiao, Zhangjiang), two 12-inch fabs in Wuxi, Wuxi III 12-inch line under construction; Huali Micro (Fab 5) consolidated from 9/2026; Huali Fab 6 stayed outside the listed company – not counted'}
CN_HH = 'CN:hua-hong-semiconductor-limited'; ZJ = (31.19, 121.59, 'Zhangjiang, Pudong'); WX = (31.49, 120.35, 'Xinwu District, Wuxi')
L(CN_HH, 'Hua Hong', 'Fab 1 Jinqiao (8-inch)', 'fab', 'Shanghai', 'CN', 31.25, 121.60, 'Jinqiao, Pudong', HH_3Q, wafer=200, model='foundry', chip='analog')
L(CN_HH, 'Hua Hong', 'Fab 2 Zhangjiang (8-inch)', 'fab', 'Shanghai', 'CN', *ZJ, HH_3Q, wafer=200, model='foundry', chip='analog')
L(CN_HH, 'Hua Hong', 'Fab 3 Zhangjiang (8-inch)', 'fab', 'Shanghai', 'CN', *ZJ, HH_3Q, wafer=200, model='foundry', chip='analog')
L(CN_HH, 'Hua Hong', 'Fab 5 Zhangjiang (Huali Micro, 12-inch)', 'fab', 'Shanghai', 'CN', *ZJ, HH_3Q, wafer=300, model='foundry', chip='logic')
L(CN_HH, 'Hua Hong', 'Fab 7 Wuxi (12-inch)', 'fab', 'Wuxi', 'CN', *WX, HH_3Q, wafer=300, model='foundry', chip='analog')
L(CN_HH, 'Hua Hong', 'Fab 9A Wuxi phase II (12-inch)', 'fab', 'Wuxi', 'CN', *WX, HH_3Q, wafer=300, model='foundry', chip='analog')
L(CN_HH, 'Hua Hong', 'Wuxi III 12-inch line (Fab 9B)', 'fab', 'Wuxi', 'CN', *WX, HH_3Q, oecd='under construction', wafer=300, model='foundry')
# ---------------- YMTC (B22) ----------------
YM_PR = 'https://static.sse.com.cn/stock/disclosure/announcement/c/202608/002251_20260821_7075.pdf'
G['YMTC'] = {'name': 'YMTC (Yangtze Memory)', 'hq': 'CN', 'hq_a2': 'CN', 'model': 'IDM', 'src': YM_PR, 'year': 2026, 'orgs': ['CN:ymtc-yangtze-memory-technologies-corp'],
    'note': 'IPO prospectus (SSE STAR, 21 Aug 2026): Wuhan 3D NAND wafer base (phases 1-2 merged into the holding) as one record; Changcun Phase III (50.19 %) founded 9/2025 – construction; XMC (29.19 % associate) not counted; Hongmao Microelectronics Shanghai (50.94 %) packaging & test; Hongmao Wuhan founded 3/2025 – planned; wafer size not stated by the owner'}
CN_YM = 'CN:ymtc-yangtze-memory-technologies-corp'; WH = (30.46, 114.49, 'East Lake High-Tech Zone, Wuhan')
L(CN_YM, 'YMTC', 'Wuhan 3D NAND wafer base (phases 1–2)', 'fab', 'Wuhan', 'CN', *WH, YM_PR, model='IDM', chip='memory')
L(CN_YM, 'YMTC', 'Wuhan Phase III (Changcun Phase III)', 'fab', 'Wuhan', 'CN', *WH, YM_PR, oecd='under construction', model='IDM', chip='memory')
L(CN_YM, 'YMTC', 'Hongmao Microelectronics Shanghai (packaging & test)', 'osat', 'Shanghai', 'CN', 31.23, 121.47, 'Shanghai', YM_PR, model='IDM')
L(CN_YM, 'YMTC', 'Hongmao Microelectronics Wuhan (packaging & test, founded 3/2025)', 'osat', 'Wuhan', 'CN', *WH, YM_PR, oecd='planned', model='IDM')
# ---------------- CXMT (B23) ----------------
CX_AB = 'https://www.cxmt.com/en/about.html'; CX_PR = 'https://static.sse.com.cn/stock/disclosure/announcement/c/202605/002170_20260527_23QQ.pdf'
G['CXMT'] = {'name': 'CXMT (ChangXin Memory)', 'hq': 'CN', 'hq_a2': 'CN', 'model': 'IDM', 'src': CX_AB, 'year': 2026, 'orgs': ['CN:cxmt-changxin-memory-technologies-inc'],
    'note': 'Owner timeline: Fab A1 completed 1/2018, Fab A2 completed 6/2022, Fab C1 (Beijing) trial line 1/2022, Fab C2 construction from 12/2021; IPO prospectus (27 May 2026): three 12-inch DRAM fabs in Hefei and Beijing'}
CN_CX = 'CN:cxmt-changxin-memory-technologies-inc'; HF = (31.80, 117.09, 'Airport Industrial Park, Hefei'); BJ = (39.79, 116.51, 'Beijing')
L(CN_CX, 'CXMT', 'Hefei Fab A1', 'fab', 'Hefei', 'CN', *HF, CX_PR, wafer=300, model='IDM', chip='memory', year=2018)
L(CN_CX, 'CXMT', 'Hefei Fab A2', 'fab', 'Hefei', 'CN', *HF, CX_PR, wafer=300, model='IDM', chip='memory', year=2022)
L(CN_CX, 'CXMT', 'Beijing Fab C1', 'fab', 'Beijing', 'CN', *BJ, CX_PR, wafer=300, model='IDM', chip='memory', year=2022)
L(CN_CX, 'CXMT', 'Beijing Fab C2 (construction from 12/2021)', 'fab', 'Beijing', 'CN', *BJ, CX_AB, oecd='under construction', wafer=300, model='IDM', chip='memory')
# ---------------- Nexchip (B24) ----------------
NC_PR = 'https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0630/2026063000123.pdf'; NC_N4 = 'https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1105/2026110502131_c.pdf'
G['Nexchip'] = {'name': 'Nexchip Semiconductor', 'hq': 'CN', 'hq_a2': 'CN', 'model': 'foundry', 'src': NC_PR, 'year': 2026, 'orgs': ['CN:nexchip-semiconductor-corporation'],
    'note': 'HK prospectus (30 Jun 2026): one 12-inch manufacturing campus in Hefei (phases I-III) as one record; Phase IV (Hefei Jingyi, 63.96 %) under construction (announcement 5 Nov 2026); Ruijing Semiconductor Wuhu back-end (26.43 % associate) not counted'}
CN_NC = 'CN:nexchip-semiconductor-corporation'; HX = (31.92, 117.38, 'Xinzhan High-Tech Zone, Hefei')
L(CN_NC, 'Nexchip', 'Hefei campus (12-inch, phases I–III)', 'fab', 'Hefei', 'CN', *HX, NC_PR, wafer=300, node='150–40 nm', model='foundry', chip='logic')
L(CN_NC, 'Nexchip', 'Hefei Phase IV (Hefei Jingyi, 12-inch)', 'fab', 'Hefei', 'CN', *HX, NC_N4, oecd='under construction', wafer=300, node='40/28 nm', model='foundry', chip='logic')
# ---------------- Rapidus (B25) ----------------
RP_IIM = 'https://www.rapidus.inc/en/iim/'; RP_RCS = 'https://www.rapidus.inc/en/news_topics/information/rapidus-chiplet-solutions-en/'
G['Rapidus'] = {'name': 'Rapidus', 'hq': 'JP', 'hq_a2': 'JP', 'model': 'foundry', 'src': RP_IIM, 'year': 2026, 'orgs': ['JP:rapidus-corporation'],
    'note': 'IIM-1 Chitose: pilot line since 4/2025, mass production 2027 (owner page) – under construction; Rapidus Chiplet Solutions = back-end R&D pilot line (research); IIM-2 and a mass-production back-end line not formally decided – not counted'}
JP_RP = 'JP:rapidus-corporation'; CT = (42.80, 141.67, 'Bibi World, Chitose')
L(JP_RP, 'Rapidus', 'IIM-1 Chitose (2 nm GAA; pilot line 4/2025)', 'fab', 'Chitose', 'JP', *CT, RP_IIM, oecd='under construction', node='2 nm', model='foundry', chip='logic', year=2027)
L(JP_RP, 'Rapidus', 'Rapidus Chiplet Solutions (back-end R&D pilot line)', 'research', 'Chitose', 'JP', *CT, RP_RCS, model='foundry', year=2026)
# ---------------- DB HiTek (B26) ----------------
DB_NET = 'https://www.dbhitek.com/en/customer-support/network'
G['DB HiTek'] = {'name': 'DB HiTek', 'hq': 'KR', 'hq_a2': 'KR', 'model': 'foundry', 'src': DB_NET, 'year': 2026, 'orgs': [], 'note': 'Two 8-inch fabs (owner network page; wafer size per owner company profile); packaging by OSAT partners; no KR radar – group-level lines'}
L('GRP:DB HiTek', 'DB HiTek', 'Fab 1 Bucheon', 'fab', 'Bucheon', 'KR', 37.50, 126.78, 'Wonmi-gu, Bucheon', DB_NET, model='foundry', chip='analog', year=1997)
L('GRP:DB HiTek', 'DB HiTek', 'Fab 2 Sangwoo (Eumseong)', 'fab', 'Eumseong', 'KR', 37.00, 127.60, 'Gamgok-myeon, Eumseong', DB_NET, model='foundry', chip='analog')
# ---------------- SK keyfoundry (B27) ----------------
SK_CO = 'https://www.skkeyfoundry.com/en/company/company_sub02.html'; SK_PT = 'https://www.sk-inc.com/en/media/view.aspx?seq=258'; SK_ACQ = 'https://www.skkeyfoundry.com/en/ir/ir_sub02_view.html?seq=337&page=1'
G['SK keyfoundry'] = {'name': 'SK keyfoundry (SK hynix subsidiary)', 'hq': 'KR', 'hq_a2': 'KR', 'model': 'foundry', 'src': SK_CO, 'year': 2026, 'orgs': [], 'note': 'Cheongju fab (owner company page); SK powertech Busan SiC fab (commercial production 4/2023, acquired 11/2025); no KR radar – group-level lines'}
L('GRP:SK keyfoundry', 'SK keyfoundry', 'Cheongju fab', 'fab', 'Cheongju', 'KR', 36.63, 127.47, 'Heungdeok-gu, Cheongju', SK_CO, model='foundry', chip='analog')
L('GRP:SK keyfoundry', 'SK keyfoundry', 'Busan SiC fab (SK powertech)', 'fab', 'Busan', 'KR', 35.10, 129.04, 'Busan', SK_PT, model='foundry', chip='others', year=2023)
# ---------------- SilTerra (B28) ----------------
ST_DN = 'https://www.dnex.com.my/2022/silterra-to-invest-rm645-million-on-expansion-to-increase-capacity/'
G['SilTerra'] = {'name': 'SilTerra Malaysia', 'hq': 'MY', 'hq_a2': 'MY', 'model': 'foundry', 'src': ST_DN, 'year': 2026, 'orgs': ['MY:silterra-malaysia-sdn-bhd'], 'note': 'One 200 mm fab in Kulim (DNeX releases 24 Jan 2022, 8 Oct 2026); no second building announced'}
L('MY:silterra-malaysia-sdn-bhd', 'SilTerra', 'Kulim wafer fab (200 mm)', 'fab', 'Kulim', 'MY', 5.37, 100.56, 'Kulim Hi-Tech Park', ST_DN, wafer=200, model='foundry', chip='logic', year=2001)
# ---------------- ams-OSRAM (B29) ----------------
AO_MR = 'https://ams-osram.com/documents/d/ams-osram/ams-osram-en-management-report-and-group-financial-statement-2025'; AO_FND = 'https://ams-osram.com/products/full-service-foundry'; AO_SDC = 'https://ams-osram.com/news/press-releases/sdc-partnership'
G['ams-OSRAM'] = {'name': 'ams OSRAM', 'hq': 'AT', 'hq_a2': 'AT', 'model': 'IDM', 'src': AO_MR, 'year': 2026, 'orgs': ['AT:ams-osram-ag', 'DE-BY:ams-osram-ag-osram-opto-semiconductors', 'MY:ams-osram-kulim-and-penang'],
    'note': 'Management Report 2025: 16 production sites incl. lamp plants (Herbrechtingen, Nové Zámky …) – only semiconductor sites counted; new Premstaetten factory under construction (OS4EU, Chips Act IPF); Kulim 2 (8-inch) capacity corridor reserved for Samsung Display (release 25 Nov 2026) – under construction; Wuxi, Singapore and Calamba as group-level lines; Infineon took the non-optical sensor portfolio 1 Jul 2026 without fabs'}
L('AT:ams-osram-ag', 'ams-OSRAM', 'Premstaetten wafer fab (200 mm)', 'fab', 'Premstätten', 'AT', 46.98, 15.41, 'Premstätten', AO_FND, wafer=200, model='IDM', chip='analog')
L('AT:ams-osram-ag', 'ams-OSRAM', 'Premstaetten new fab (OS4EU, Chips Act IPF)', 'fab', 'Premstätten', 'AT', 46.98, 15.41, 'Premstätten', AO_MR, oecd='under construction', model='IDM', chip='others')
L('DE-BY:ams-osram-ag-osram-opto-semiconductors', 'ams-OSRAM', 'Regensburg optoelectronic fab', 'fab', 'Regensburg', 'DE', 49.01, 12.10, 'Regensburg', AO_MR, model='IDM', chip='others')
MY_AO = 'MY:ams-osram-kulim-and-penang'
L(MY_AO, 'ams-OSRAM', 'Kulim 1 LED fab', 'fab', 'Kulim', 'MY', 5.37, 100.56, 'Kulim Hi-Tech Park', AO_MR, model='IDM', chip='others', year=2017)
L(MY_AO, 'ams-OSRAM', 'Kulim 2 (8-inch LED/microLED; capacity corridor for Samsung Display)', 'fab', 'Kulim', 'MY', 5.37, 100.56, 'Kulim Hi-Tech Park', AO_SDC, oecd='under construction', wafer=200, model='IDM', chip='others')
L(MY_AO, 'ams-OSRAM', 'Penang LED chips & assembly', 'fab', 'Penang', 'MY', 5.30, 100.28, 'Bayan Lepas, Penang', AO_MR, model='IDM', chip='others')
L('GRP:ams-OSRAM', 'ams-OSRAM', 'Wuxi back-end', 'osat', 'Wuxi', 'CN', 31.49, 120.35, 'Wuxi', AO_MR, model='IDM')
L('GRP:ams-OSRAM', 'ams-OSRAM', 'Singapore plant (optical components, back-end)', 'osat', 'Singapore', 'SG', 1.37, 103.85, 'Ang Mo Kio', AO_MR, model='IDM')
L('GRP:ams-OSRAM', 'ams-OSRAM', 'Calamba test & assembly', 'osat', 'Calamba', 'PH', 14.21, 121.16, 'Calamba, Laguna', AO_MR, model='IDM')
# ---------------- Elmos (B30) ----------------
EL_OPS = 'https://www.elmos.com/english/about-elmos/company/elmos-semiconductor-dortmund-operations-gmbh.html'; EL_SALE = 'https://www.elmos.com/english/about-elmos/investor/financial-news/news/elmos-closing-of-the-sale-of-the-dortmund-wafer-fab.html'
G['Elmos'] = {'name': 'Elmos Semiconductor', 'hq': 'DE', 'hq_a2': 'DE', 'model': 'fabless', 'src': EL_SALE, 'year': 2026, 'orgs': [], 'nofab': ['DE-BY:elmos-semiconductor-se-munchen'],
    'note': 'Fabless since the sale of the Dortmund wafer fab to Littelfuse (closed 30 Dec 2024); Dortmund Operations GmbH = back-end production/test (group-level line, no Dortmund radar)'}
L('GRP:Elmos', 'Elmos', 'Dortmund back-end operations (test)', 'test', 'Dortmund', 'DE', 51.49, 7.41, 'Heinrich-Hertz-Straße, Dortmund', EL_OPS, model='fabless')
# ---------------- IHP (B31) ----------------
IHP_CR = 'https://www.ihp-microelectronics.com/about-us/cleanroom'
G['IHP'] = {'name': 'IHP – Leibniz-Institut für innovative Mikroelektronik', 'hq': 'DE', 'hq_a2': 'DE', 'model': 'research', 'src': IHP_CR, 'year': 2026, 'orgs': [], 'note': 'Research institute pilot line (SiGe BiCMOS), cleanroom 1 500 m² (owner page); no Brandenburg radar – group-level line'}
L('GRP:IHP', 'IHP', 'Frankfurt (Oder) R&D pilot line (SiGe BiCMOS, cleanroom 1 500 m²)', 'research', 'Frankfurt (Oder)', 'DE', 52.34, 14.53, 'Technologiepark Frankfurt (Oder)', IHP_CR, model='research')
# ---------------- names, sources ----------------
FL['grp_names'].update({'Nexperia': 'Nexperia', 'Tower': 'Tower Semiconductor', 'Wolfspeed': 'Wolfspeed', 'Microchip': 'Microchip Technology', 'PSMC': 'Powerchip (PSMC)', 'Winbond': 'Winbond Electronics', 'Nanya': 'Nanya Technology', 'Macronix': 'Macronix International',
    'Hua Hong': 'Hua Hong Grace Semiconductor', 'YMTC': 'YMTC', 'CXMT': 'CXMT', 'Nexchip': 'Nexchip Semiconductor', 'Rapidus': 'Rapidus', 'DB HiTek': 'DB HiTek', 'SK keyfoundry': 'SK keyfoundry', 'SilTerra': 'SilTerra Malaysia', 'ams-OSRAM': 'ams OSRAM', 'Elmos': 'Elmos Semiconductor', 'IHP': 'IHP Leibniz-Institut', 'Micron': 'Micron Technology'})
FL['src'].append(['Owner-source research, final delivery 8 Dec 2026 (Drive _____RADAR/Capacity/Capacity.xlsx docs 4-6 and B9-B32; B13-B16 missing from the file): owner pages, filings and dated releases per row', ''])
FL['read'] = '2026-12-08'
keys = set()
for l in L_:
    k = (l['grp'], l['line']); assert k not in keys, k; keys.add(k)
    assert l['oecd'] in ('in-production', 'under construction', 'planned'), l
    assert l['kind'] in ('fab', 'osat', 'test', 'wafer', 'research'), l
    assert l['src'].startswith('https://'), l
json.dump(FL, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines', N0, '->', len(L_), '; groups', len(G))
from collections import Counter
print(Counter(l['grp'] for l in L_))
print(Counter(l['oecd'] for l in L_), Counter(l['kind'] for l in L_), sum(1 for l in L_ if l['org'].startswith('GRP:')), 'GRP lines')
