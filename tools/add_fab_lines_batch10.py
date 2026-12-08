#!/usr/bin/env python3
"""Batch 10 (8 Dec 2026): section C4 – USA and Europe, second row (Capacity.xlsx Sheet26–28): SkyWater (IonQ), Polar Semiconductor, Diodes,
Vishay, Littelfuse, Coherent, Silex Microsystems, Pragmatic, Clas-SiC, LFoundry, Magnachip, WIN Semiconductors, AWSC, Episil. Owner SEC filings,
owner site pages, certificates and dated releases, each opened 8 Dec 2026. Kind rule for this batch: "fab" only where the owner names a wafer fab
or wafer size; sites the owner lists only as manufacturing of diodes / devices without a stated stage are recorded as back-end with a note.
Not counted: Silex's Mountain Top purchase (stays under onsemi until closing 1/2028), Coherent Newton Aycliffe (sold to the UK government 27 Sep 2024)
and Champaign epitaxy (intent to sell, materials), Coherent sites named only by country, Episil-Precision epitaxy (materials), Episil's 8-inch SiC line
at VIS (partner fab), Vishay Selb (capacitors / sales), Littelfuse non-semiconductor plants."""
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
# ---------------- SkyWater Technology (IonQ) (C4-1) ----------------
SW_ABOUT = 'https://www.skywatertechnology.com/why-skywater/about-us/'
G['SkyWater'] = {'name': 'SkyWater Technology (IonQ subsidiary)', 'hq': 'US', 'hq_a2': 'US', 'model': 'foundry', 'src': SW_ABOUT, 'year': 2026, 'orgs': ['US:ionq-inc'],
    'note': 'Owner About page: Bloomington MN flagship 200 mm fab (91 000 sq ft class-10 cleanroom, 90 nm and above), Austin TX Fab 25 acquired 2025 (200 mm, 114 000 sq ft class-1 cleanroom + 30 000 sq ft probe and test, 65 nm and above; ex-Infineon per the Infineon record), Kissimmee FL advanced packaging (200/300 mm tools, 36 000 sq ft); wholly owned subsidiary of IonQ (the US radar organisation); the 2022 Purdue/Indiana project is not on the owner\'s site list – not counted; no WSPM published'}
US_IQ = 'US:ionq-inc'
L(US_IQ, 'SkyWater', 'Bloomington fab (200 mm pure-play foundry; mixed-signal, rad-hard, MEMS, superconducting and photonic ICs; 90 nm and above)', 'fab', 'Bloomington', 'US', 44.84, -93.30, 'Bloomington, Minnesota', SW_ABOUT, wafer=200, node='≥ 90 nm', model='foundry', chip='analog')
L(US_IQ, 'SkyWater', 'Austin Fab 25 (200 mm; ex-Infineon, acquired 2025; HV mixed-signal, 65 nm and above; probe & test)', 'fab', 'Austin', 'US', 30.27, -97.74, 'Austin, Texas', SW_ABOUT, wafer=200, node='≥ 65 nm', model='foundry', chip='analog', year=2025)
L(US_IQ, 'SkyWater', 'Kissimmee advanced packaging & heterogeneous integration (200/300 mm tools)', 'osat', 'Kissimmee', 'US', 28.30, -81.41, 'Kissimmee, Florida', SW_ABOUT, model='foundry')
# ---------------- Polar Semiconductor (C4-2) ----------------
PL_MFG = 'https://polarsemi.com/service/manufacturing/'
G['Polar'] = {'name': 'Polar Semiconductor', 'hq': 'US', 'hq_a2': 'US', 'model': 'foundry', 'src': PL_MFG, 'year': 2026, 'orgs': ['US:polar-semiconductor-llc'],
    'note': 'Owner manufacturing page: single 8-inch fab in Bloomington MN (BCD, MOSFET, IGBT, BiCMOS, MEMS, GaN), up to 21 000 wafers per month today, expansion to 40 000 WSPM (IC + discrete) or 70 000 discrete WSPM under implementation with full deployment in 2027 – same building, so one record; independent foundry since the 9/2024 investor entry (Sanken and Allegro minority holders)'}
L('US:polar-semiconductor-llc', 'Polar', 'Bloomington 8-inch fab (up to 21 000 WSPM; expansion to 40 000 WSPM in implementation, full deployment 2027)', 'fab', 'Bloomington', 'US', 44.86, -93.26, 'Old Shakopee Road, Bloomington, Minnesota', PL_MFG, wafer=200, model='foundry', chip='analog')
# ---------------- Diodes Incorporated (C4-3) ----------------
DI_10K = 'https://www.sec.gov/Archives/edgar/data/29002/000119312526044918/diod-20251231.htm'
G['Diodes'] = {'name': 'Diodes Incorporated', 'hq': 'US', 'hq_a2': 'US', 'model': 'IDM', 'src': DI_10K, 'year': 2026, 'orgs': ['GB:diodes-zetex-semiconductors-limited-oldh'],
    'note': 'Form 10-K 2025: wafer fabs in Shanghai and Wuxi (China), Oldham and Greenock (UK), Hsinchu (Taiwan) and South Portland (Maine; SPFAB and GFAB are 200 mm); assembly & test in Shanghai, Chengdu and Wuxi, Neuhaus am Rennweg (Germany) and Chongli (Taiwan); Keelung is no longer among the fabs; only the UK fabs have a radar organisation; no WSPM published'}
GB_DI = 'GB:diodes-zetex-semiconductors-limited-oldh'; GD = 'GRP:Diodes'
L(GD, 'Diodes', 'South Portland wafer fab SPFAB (200 mm; ex-onsemi 2022)', 'fab', 'South Portland', 'US', 43.64, -70.26, 'South Portland, Maine', DI_10K, wafer=200, model='IDM', chip='analog')
L(GB_DI, 'Diodes', 'Greenock wafer fab GFAB (200 mm; ex-Texas Instruments 2019)', 'fab', 'Greenock', 'GB', 55.95, -4.76, 'Greenock, Scotland', DI_10K, wafer=200, model='IDM', chip='analog')
L(GB_DI, 'Diodes', 'Oldham wafer fab OFAB (Zetex heritage)', 'fab', 'Oldham', 'GB', 53.54, -2.11, 'Oldham, England', DI_10K, model='IDM', chip='analog')
L(GD, 'Diodes', 'Shanghai wafer fab SFAB (Zizhu Park)', 'fab', 'Shanghai', 'CN', 31.03, 121.44, 'Zizhu Park, Minhang', DI_10K, model='IDM', chip='analog')
L(GD, 'Diodes', 'Wuxi wafer fab (Lite-On Semiconductor heritage)', 'fab', 'Wuxi', 'CN', 31.49, 120.31, 'Wuxi, Jiangsu', DI_10K, model='IDM', chip='analog')
L(GD, 'Diodes', 'Hsinchu wafer fab (Lite-On Semiconductor heritage)', 'fab', 'Hsinchu', 'TW', 24.78, 121.01, 'Hsinchu Science Park', DI_10K, model='IDM', chip='analog')
L(GD, 'Diodes', 'Shanghai assembly & test (SAT)', 'osat', 'Shanghai', 'CN', 31.05, 121.46, 'Shanghai', DI_10K, model='IDM')
L(GD, 'Diodes', 'Chengdu assembly & test (CAT)', 'osat', 'Chengdu', 'CN', 30.57, 104.07, 'Chengdu, Sichuan', DI_10K, model='IDM')
L(GD, 'Diodes', 'Wuxi assembly & test', 'osat', 'Wuxi', 'CN', 31.50, 120.32, 'Wuxi, Jiangsu', DI_10K, model='IDM')
L(GD, 'Diodes', 'Neuhaus am Rennweg assembly & test (NAT)', 'osat', 'Neuhaus am Rennweg', 'DE', 50.51, 11.14, 'Neuhaus am Rennweg, Thuringia', DI_10K, model='IDM')
L(GD, 'Diodes', 'Chongli (Zhongli) assembly & test', 'osat', 'Taoyuan', 'TW', 24.95, 121.22, 'Zhongli District', DI_10K, model='IDM')
# ---------------- Vishay Intertechnology (C4-4) ----------------
VS_10K = 'https://www.sec.gov/Archives/edgar/data/103730/000010373026000019/form10k.htm'
G['Vishay'] = {'name': 'Vishay Intertechnology (semiconductor segments)', 'hq': 'US', 'hq_a2': 'US', 'model': 'IDM', 'src': VS_10K, 'year': 2026,
    'orgs': ['GB:vishay-newport-limited-newport-wafer-fab', 'IT:vishay-semiconductor-italiana-s-p-a'], 'nofab': ['DE-BY:vishay-electronic-gmbh-vishay-intertechn'],
    'note': 'Form 10-K 2025 (Item 2): MOSFETs – Itzehoe (8-inch; a 12-inch fab is being built next to it), Newport (439 000 sq ft), Kaohsiung, Shanghai; Diodes – Turin, Vöcklabruck, Taipei, Kaohsiung, Tianjin, Shanghai, Xi\'an, Heilbronn; Optoelectronic Components – Heilbronn, Melaka, Manila; capacity projects name the Itzehoe 12-inch fab, the Newport expansion and "expanded 8-inch diode manufacturing in Taiwan and Turin" – only these are recorded as fabs, the other sites as back-end with the stage not stated; '
            'Selb (resistors/capacitors, European sales headquarters = Bavarian radar record) is not a semiconductor plant; three site closures announced 9/2024 are not named in the opened filing; no WSPM published'}
GV = 'GRP:Vishay'
L(GV, 'Vishay', 'Itzehoe 8-inch MOSFET wafer fab (Vishay Siliconix Itzehoe)', 'fab', 'Itzehoe', 'DE', 53.93, 9.52, 'Itzehoe, Schleswig-Holstein', VS_10K, wafer=200, model='IDM', chip='analog')
L(GV, 'Vishay', 'Itzehoe 12-inch MOSFET wafer fab (being built adjacent to the 8-inch fab)', 'fab', 'Itzehoe', 'DE', 53.94, 9.53, 'Itzehoe, Schleswig-Holstein', VS_10K, oecd='under construction', wafer=300, model='IDM', chip='analog')
L('GB:vishay-newport-limited-newport-wafer-fab', 'Vishay', 'Newport wafer fab (MOSFETs & SiC; ex-Nexperia 3/2024; expansion under way)', 'fab', 'Newport', 'GB', 51.59, -2.99, 'Newport, Wales', VS_10K, wafer=200, model='IDM', chip='analog', year=2024)
L('IT:vishay-semiconductor-italiana-s-p-a', 'Vishay', 'Turin (Borgaro Torinese) 8-inch diode manufacturing', 'fab', 'Borgaro Torinese', 'IT', 45.15, 7.65, 'Borgaro Torinese, Turin', VS_10K, wafer=200, model='IDM', chip='analog')
L(GV, 'Vishay', 'Taipei 8-inch diode manufacturing (Diodes segment, 366 000 sq ft)', 'fab', 'Taipei', 'TW', 25.03, 121.57, 'Taipei', VS_10K, wafer=200, model='IDM', chip='analog')
L(GV, 'Vishay', 'Heilbronn (diodes & optoelectronic components; stage not stated by the owner)', 'osat', 'Heilbronn', 'DE', 49.14, 9.22, 'Heilbronn, Baden-Württemberg', VS_10K, model='IDM')
L(GV, 'Vishay', 'Vöcklabruck (diodes; stage not stated by the owner)', 'osat', 'Vöcklabruck', 'AT', 48.01, 13.66, 'Vöcklabruck, Upper Austria', VS_10K, model='IDM')
L(GV, 'Vishay', 'Kaohsiung (MOSFETs and diodes; stage not stated by the owner)', 'osat', 'Kaohsiung', 'TW', 22.63, 120.30, 'Kaohsiung', VS_10K, model='IDM')
L(GV, 'Vishay', 'Tianjin (diodes, 397 000 sq ft; stage not stated by the owner)', 'osat', 'Tianjin', 'CN', 39.08, 117.20, 'Tianjin', VS_10K, model='IDM')
L(GV, 'Vishay', 'Shanghai (diodes and MOSFETs; stage not stated by the owner)', 'osat', 'Shanghai', 'CN', 31.23, 121.47, 'Shanghai', VS_10K, model='IDM')
L(GV, 'Vishay', 'Xi\'an (diodes; stage not stated by the owner)', 'osat', 'Xi\'an', 'CN', 34.34, 108.94, 'Xi\'an, Shaanxi', VS_10K, model='IDM')
L(GV, 'Vishay', 'Melaka (optoelectronic components)', 'osat', 'Melaka', 'MY', 2.25, 102.27, 'Melaka', VS_10K, model='IDM')
L(GV, 'Vishay', 'Manila (optoelectronic components)', 'osat', 'Manila', 'PH', 14.60, 120.98, 'Metro Manila', VS_10K, model='IDM')
# ---------------- Littelfuse (C4-5) ----------------
LF_10K = 'https://www.sec.gov/Archives/edgar/data/889331/000162828026009585/lfus-20251227.htm'
LF_WUXI = 'https://www.littelfuse.com/assetdocs/2027-07-28-iatf-16949-lf-semiconductor-wuxi?assetguid=6b1ce1db-c270-49d1-a8df-59c7feaa1813'
LF_BEV = 'https://www.littelfuse.com/assetdocs/2026-08-02-iatf-16949-2016-ixys-integrated-circuits-division-beverly-ma-revised?assetguid=9475f80f-eb9c-4374-83c9-794f7f3d3fb5'
LF_LAMP = 'https://www.littelfuse.com/assetdocs/2027-08-21-iatf-16949-ixys-semiconductor-gmbh?assetguid=152a20a5-c45c-4725-ace7-1920497482a0'
LF_PH = 'https://investor.littelfuse.com/news/news-details/2019/Littelfuse-Breaks-Ground-on-New-Power-Semiconductor-Assembly-Facility-06-25-2019/default.aspx'
G['Littelfuse'] = {'name': 'Littelfuse (semiconductor business)', 'hq': 'US', 'hq_a2': 'US', 'model': 'IDM', 'src': LF_10K, 'year': 2026, 'orgs': ['GB:littelfuse-ixys-uk-westcode-ltd-chippenh'],
    'note': 'Form 10-K FY2025: 200 mm wafer fab in Dortmund acquired from Elmos on 31 Dec 2024 (Elmos keeps its Dortmund back-end/test record); the company fabricates wafers for certain applications and uses external foundries and subcontractors for part of the business; owner certificates: Littelfuse Semiconductor (Wuxi) – design and manufacture of TVS diodes, thyristors and SIDACtors, IXYS Integrated Circuits Division Beverly MA, IXYS Semiconductor GmbH Lampertheim; owner release 2019: power-semiconductor assembly plant in Lipa City (Philippines); IXYS UK Westcode Chippenham = press-pack assembly (UK radar organisation); sites other than Dortmund are recorded as back-end because the owner does not state the wafer stage per site; fuse, relay and sensor plants are out of scope'}
GL = 'GRP:Littelfuse'
L(GL, 'Littelfuse', 'Dortmund 200 mm wafer fab (Dortmund Semiconductor / DoSemi; ex-Elmos, acquired 31 Dec 2024; supply to Elmos)', 'fab', 'Dortmund', 'DE', 51.49, 7.41, 'Dortmund, North Rhine-Westphalia', LF_10K, wafer=200, model='IDM', chip='analog', year=2024)
L(GL, 'Littelfuse', 'Littelfuse Semiconductor (Wuxi) – TVS diodes, thyristors, SIDACtors (stage not stated by the owner)', 'osat', 'Wuxi', 'CN', 31.47, 120.42, 'Shuofang, Wuxi New District', LF_WUXI, model='IDM')
L(GL, 'Littelfuse', 'IXYS Integrated Circuits Division, Beverly (semiconductor products; stage not stated by the owner)', 'osat', 'Beverly', 'US', 42.57, -70.86, 'Cherry Hill Drive, Beverly, Massachusetts', LF_BEV, model='IDM')
L(GL, 'Littelfuse', 'IXYS Semiconductor GmbH, Lampertheim (power devices, modules, DBC substrates; stage not stated by the owner)', 'osat', 'Lampertheim', 'DE', 49.60, 8.47, 'Lampertheim, Hesse', LF_LAMP, model='IDM')
L(GL, 'Littelfuse', 'Littelfuse Philippines, Lipa City (power semiconductor module and discrete assembly & test; new plant groundbreaking 6/2019)', 'osat', 'Lipa City', 'PH', 13.94, 121.16, 'LIMA Technology Center, Batangas', LF_PH, model='IDM')
L('GB:littelfuse-ixys-uk-westcode-ltd-chippenh', 'Littelfuse', 'IXYS UK Westcode, Chippenham (press-pack thyristors, diodes and IGBT modules)', 'osat', 'Chippenham', 'GB', 51.46, -2.12, 'Langley Park, Chippenham, Wiltshire', LF_10K, model='IDM')
# ---------------- Coherent (C4-6) ----------------
CO_TIB = 'https://ir.coherent.com/static-files/4d17c747-58b8-4ed4-8a97-968c65aa2112'; CO_10K = 'https://ir.coherent.com/static-files/268405dc-6938-44c0-9e35-ad8a7f93ef5e'
CO_MD = 'https://www.sec.gov/Archives/edgar/data/820318/000119312523237086/d527715dex991.htm'; CO_UK = 'https://www.sec.gov/Archives/edgar/data/820318/000119312524246233/filename1.htm'
G['Coherent'] = {'name': 'Coherent (compound semiconductor fabs and optical back-end)', 'hq': 'US', 'hq_a2': 'US', 'model': 'IDM', 'src': CO_TIB, 'year': 2026,
    'orgs': ['US:coherent-corp', 'SE:coherent-jarfalla-ab'], 'nofab': ['GB:coherent-uk-newton-aycliffe-compound-fab'],
    'note': 'Technology Innovation Briefing (17 Mar 2026): InP production sites Fremont CA, Zurich, Sherman TX and Järfälla; 6-inch InP ramping in Texas and Sweden, 6-inch InP capacity being added in Switzerland, InP output doubling in 2026 and again by 4Q 2027; Form 10-K FY2026: Sherman expansion with a USD 50 m CHIPS preliminary memorandum of terms; Markets Day 2023: back-end Ipoh (transceiver assembly, 640 000 sq ft), Wuxi (1.53 million sq ft), Shenzhen, Fuzhou – Vietnam, Philippines and Thailand named only by country, not placed; '
            'Newton Aycliffe GaAs fab sold 27 Sep 2024 (SEC correspondence) – the UK radar record keeps no fab; Champaign epitaxy (intent to sell 3/2025) = materials; Kista = SiC materials; no WSPM published'}
US_CO = 'US:coherent-corp'; SE_CO = 'SE:coherent-jarfalla-ab'; GC = 'GRP:Coherent'
L(US_CO, 'Coherent', 'Sherman wafer fab (6-inch InP ramping; GaAs VCSEL; expansion with CHIPS Act support)', 'fab', 'Sherman', 'US', 33.64, -96.61, 'Sherman, Texas', CO_TIB, wafer=150, model='IDM', chip='others')
L(SE_CO, 'Coherent', 'Järfälla wafer fab (6-inch InP; EML, CW lasers, photodiodes)', 'fab', 'Järfälla', 'SE', 59.42, 17.84, 'Järfälla, Stockholm County', CO_TIB, wafer=150, model='IDM', chip='others')
L(GC, 'Coherent', 'Zurich wafer fab (GaAs VCSEL and pump lasers; 6-inch InP capacity being added)', 'fab', 'Zurich', 'CH', 47.38, 8.54, 'Zurich', CO_TIB, model='IDM', chip='others')
L(US_CO, 'Coherent', 'Fremont wafer fab (InP; first InP site)', 'fab', 'Fremont', 'US', 37.55, -121.99, 'Fremont, California', CO_TIB, model='IDM', chip='others')
L(GC, 'Coherent', 'Ipoh optical transceiver assembly (640 000 sq ft)', 'osat', 'Ipoh', 'MY', 4.60, 101.09, 'Ipoh, Perak', CO_MD, model='IDM')
L(GC, 'Coherent', 'Wuxi optical components and transceiver assembly (1.53 million sq ft)', 'osat', 'Wuxi', 'CN', 31.49, 120.31, 'Wuxi, Jiangsu', CO_MD, model='IDM')
L(GC, 'Coherent', 'Shenzhen optical components assembly', 'osat', 'Shenzhen', 'CN', 22.54, 114.06, 'Shenzhen, Guangdong', CO_MD, model='IDM')
L(GC, 'Coherent', 'Fuzhou optical components assembly', 'osat', 'Fuzhou', 'CN', 26.07, 119.30, 'Fuzhou, Fujian', CO_MD, model='IDM')
# ---------------- Silex Microsystems (C4-7) ----------------
SX_IPO = 'https://www.silexmicrosystems.com/en/wp-content/uploads/sites/2/2026/04/press-release-silex-intends-to-list-its-shares-on-nasdaq-stockholm.pdf'
G['Silex'] = {'name': 'Silex Microsystems', 'hq': 'SE', 'hq_a2': 'SE', 'model': 'foundry', 'src': SX_IPO, 'year': 2026, 'orgs': ['SE:silex-microsystems-ab'], 'nofab': ['US:silex-microsystems-usa-pennsylvania-fab'],
    'note': 'IPO intention release (4/2026): one 200 mm MEMS fab in Järfälla, 4 000 m² cleanroom, expansion by about 1 500 m² to 5 500 m² (about +35 % capacity, c. SEK 500 m over 2027–2029); first use of proceeds = acquiring and converting a US East Coast IC fab subject to CFIUS – that is onsemi\'s Mountain Top fab (agreement 7/2026, closing 1/2028), which stays under onsemi until closing, so the US radar record carries no fab here; listed on Nasdaq Stockholm 7 May 2026; no WSPM published'}
L('SE:silex-microsystems-ab', 'Silex', 'Järfälla 200 mm MEMS foundry (4 000 m² cleanroom; expansion to 5 500 m² planned 2027–2029)', 'fab', 'Järfälla', 'SE', 59.41, 17.83, 'Bruttovägen, Järfälla', SX_IPO, wafer=200, model='foundry', chip='others')
# ---------------- Pragmatic Semiconductor (C4-8) ----------------
PR_CO = 'https://www.pragmaticsemi.com/company/'; PR_OPEN = 'https://www.pragmaticsemi.com/pragmatic-welcomes-hrh-the-princess-royal-to-pragmatic-park-for-the-opening-of-the-uks-first-300mm-semiconductor-wafer-manufacturing-facility/'
PR_CAR = 'https://www.pragmaticsemi.com/company/careers/'
G['Pragmatic'] = {'name': 'Pragmatic Semiconductor', 'hq': 'GB', 'hq_a2': 'GB', 'model': 'IDM', 'src': PR_CO, 'year': 2026, 'orgs': ['GB:pragmatic-semiconductor-limited'],
    'note': 'Owner pages: Pragmatic Park (Meadowfield, County Durham) opened 27 Mar 2024 with the UK\'s first 300 mm line (flexible ICs, billions of chips per year per line; room for up to nine lines), construction of the latest line on the 2025 timeline; NETPark Sedgefield production facility (first 200 mm fab opened 2018); Cambridge = headquarters; capacity stated in chips, no WSPM'}
GB_PR = 'GB:pragmatic-semiconductor-limited'
L(GB_PR, 'Pragmatic', 'Pragmatic Park line 1 (300 mm flexible-IC fab; opened 3/2024)', 'fab', 'Durham', 'GB', 54.76, -1.63, 'Meadowfield, County Durham', PR_OPEN, wafer=300, model='IDM', chip='others', year=2024)
L(GB_PR, 'Pragmatic', 'Pragmatic Park further line (under construction per the owner\'s 2025 timeline; site for up to nine lines)', 'fab', 'Durham', 'GB', 54.77, -1.64, 'Meadowfield, County Durham', PR_CO, oecd='under construction', wafer=300, model='IDM', chip='others')
L(GB_PR, 'Pragmatic', 'NETPark Sedgefield production facility (first 200 mm flexible-IC fab, 2018)', 'fab', 'Sedgefield', 'GB', 54.65, -1.45, 'NETPark, Sedgefield, County Durham', PR_CAR, wafer=200, model='IDM', chip='others', year=2018)
# ---------------- Clas-SiC Wafer Fab (C4-9) ----------------
CS_ABOUT = 'https://clas-sic.com/about/'
G['Clas-SiC'] = {'name': 'Clas-SiC Wafer Fab', 'hq': 'GB', 'hq_a2': 'GB', 'model': 'foundry', 'src': CS_ABOUT, 'year': 2026, 'orgs': ['GB:clas-sic-wafer-fab-limited'],
    'note': 'Owner About page: dedicated open SiC power foundry in Lochgelly (Fife), ISO class-5 cleanroom, 150 mm equipment, low-to-medium-scale capacity, over 50 staff; GBP 12 m equipment expansion announced by Scottish Enterprise 8/2026 per the work list (not opened); no WSPM published'}
L('GB:clas-sic-wafer-fab-limited', 'Clas-SiC', 'Lochgelly 150 mm SiC open foundry (low-to-medium-scale capacity)', 'fab', 'Lochgelly', 'GB', 56.13, -3.31, 'Lochgelly, Fife', CS_ABOUT, wafer=150, model='foundry', chip='analog')
# ---------------- LFoundry (C4-10) ----------------
LFO = 'https://www.lfoundry.com/en/company'
G['LFoundry'] = {'name': 'LFoundry (Avezzano)', 'hq': 'IT', 'hq_a2': 'IT', 'model': 'foundry', 'src': LFO, 'year': 2026, 'orgs': ['IT:lfoundry-s-r-l'],
    'note': 'Owner company page: 200 mm plant in Avezzano, 40 000 wafers per month, 1 300+ employees, 150/110 nm CMOS, CIS down to 90 nm, smallest critical dimension 65 nm; owner page does not name the shareholder; the EUR 100 m investment plan of 10/2026 appears only in a union release – not recorded'}
L('IT:lfoundry-s-r-l', 'LFoundry', 'Avezzano 200 mm specialty foundry (40 000 WSPM; 150/110 nm CMOS, CIS to 90 nm, smart power)', 'fab', 'Avezzano', 'IT', 42.03, 13.43, 'Avezzano, Abruzzo', LFO, wafer=200, node='150–90 nm', model='foundry', chip='analog')
# ---------------- Magnachip (C4-11) ----------------
MX_10K = 'https://www.sec.gov/Archives/edgar/data/1325702/000119312526108435/mx-20251231.htm'
G['Magnachip'] = {'name': 'Magnachip Semiconductor', 'hq': 'KR', 'hq_a2': 'KR', 'model': 'IDM', 'src': MX_10K, 'year': 2026, 'orgs': [],
    'note': 'Form 10-K 2025 (Item 2): Gumi fab = the only manufacturing site, about 36 000 eight-inch-equivalent wafers per month, 0.13–0.35 µm, 41 022 m² building for manufacturing, test and packaging; assembly and test outsourced in Korea and China; Cheongju Fab 4 sold to SK keyfoundry 1 Sep 2020 (SK keyfoundry record); display business wound down (MMS liquidated 29 Oct 2025); no radar organisation (Korea in data collection)'}
L('GRP:Magnachip', 'Magnachip', 'Gumi 8-inch power fab (about 36 000 WSPM 8-inch equivalent; MOSFET, IGBT; 0.13–0.35 µm)', 'fab', 'Gumi', 'KR', 36.12, 128.34, 'Gumi, Gyeongsangbuk-do', MX_10K, wafer=200, node='0.35–0.13 µm', model='IDM', chip='analog')
# ---------------- WIN Semiconductors (C4-12) ----------------
WIN_HOME = 'https://www.winfoundry.com/en-US'; WIN_FABC = 'https://microwavejournal.com/articles/26549-win-semiconductors-commences-volume-production-at-fab-c'
WIN_KH = 'https://www.taipeitimes.com/News/biz/archives/2022/04/29/2003777384'
G['WIN'] = {'name': 'WIN Semiconductors', 'hq': 'TW', 'hq_a2': 'TW', 'model': 'foundry', 'src': WIN_HOME, 'year': 2026, 'orgs': ['TW:win-semiconductors-corp'],
    'note': 'Owner site: three 6-inch GaAs wafer fabs (first pure-play 6-inch GaAs foundry); Fab A and Fab B in Hwaya Technology Park and Fab C in Guishan per the owner\'s 2015 Fab C release (initial 3 000 WSPM, 5 500 after phase 2); Kaohsiung (Luzhu) Science Park fab approved 5/2021, construction continuing per 4/2022 statement – equipment installation pending per the work list, recorded as under construction; the owner\'s investor deck could not be opened, so no total WSPM is recorded'}
TW_WIN = 'TW:win-semiconductors-corp'
L(TW_WIN, 'WIN', 'Fab A, Hwaya Technology Park (6-inch GaAs HBT/pHEMT; head office)', 'fab', 'Taoyuan', 'TW', 25.05, 121.37, 'Hwaya Technology Park, Guishan', WIN_HOME, wafer=150, model='foundry', chip='analog')
L(TW_WIN, 'WIN', 'Fab B, Hwaya Technology Park (6-inch GaAs; opened 2007)', 'fab', 'Taoyuan', 'TW', 25.05, 121.38, 'Hwaya Technology Park, Guishan', WIN_HOME, wafer=150, model='foundry', chip='analog')
L(TW_WIN, 'WIN', 'Fab C, Guishan (6-inch GaAs; volume production from 2015, phased build-out of a 706 000 sq ft building)', 'fab', 'Taoyuan', 'TW', 25.06, 121.36, 'Guishan District', WIN_FABC, wafer=150, model='foundry', chip='analog', year=2015)
L(TW_WIN, 'WIN', 'Kaohsiung Science Park fab, Luzhu (6-inch compound; construction continuing per 4/2022, equipment pending)', 'fab', 'Kaohsiung', 'TW', 22.84, 120.28, 'Kaohsiung Science Park, Luzhu', WIN_KH, oecd='under construction', wafer=150, model='foundry', chip='analog')
# ---------------- AWSC and Episil (C4-13) ----------------
AW_HOME = 'https://www.awsc.com.tw'; EP_FAB = 'https://www.episil.com/en-US/about/about_fab'
G['AWSC'] = {'name': 'Advanced Wireless Semiconductor Company (AWSC)', 'hq': 'TW', 'hq_a2': 'TW', 'model': 'foundry', 'src': AW_HOME, 'year': 2026, 'orgs': [],
    'note': 'Owner site: headquarters and fab at Dali 1st Road, Southern Taiwan Science Park (Tainan); InGaP HBT, pHEMT, BiHEMT, VCSEL/optical, Cu pillar bump; the two fab buildings and the c. 20 000 WSPM figure come from investor calls in the work list – not opened, so one record without WSPM; no radar organisation yet'}
L('GRP:AWSC', 'AWSC', 'Tainan Science Park GaAs fab (Fab 1 & Fab 2; HBT, pHEMT, BiHEMT, VCSEL)', 'fab', 'Tainan', 'TW', 23.10, 120.27, 'Southern Taiwan Science Park, Xinshi', AW_HOME, model='foundry', chip='analog')
G['Episil'] = {'name': 'Episil Technologies', 'hq': 'TW', 'hq_a2': 'TW', 'model': 'foundry', 'src': EP_FAB, 'year': 2026, 'orgs': [],
    'note': 'Owner fab page: Device Foundry (4- and 5-inch, 1 000 m² class-10 cleanroom, Innovation Road I No. 3), Device Foundry 6A (6-inch, 2 000 m², Creation Road II No. 5), Device Foundry 6B (6-inch, 6 300 m² class 1, Innovation Road I No. 18), all in Hsinchu Science Park; processes bipolar, GaN, SiC, TVS, FRED, FRMOS not mapped per fab; Episil-Precision (epitaxial wafers) = materials and the 8-inch SiC line at VIS = partner fab – not counted; no radar organisation yet; no WSPM published'}
GEP = 'GRP:Episil'
L(GEP, 'Episil', 'Device Foundry, Hsinchu Science Park (4- and 5-inch; bipolar, SiC; 1 000 m² class-10 cleanroom)', 'fab', 'Hsinchu', 'TW', 24.78, 121.00, 'Innovation Road I, Hsinchu Science Park', EP_FAB, wafer=125, model='foundry', chip='analog')
L(GEP, 'Episil', 'Device Foundry 6A, Hsinchu Science Park (6-inch; 2 000 m² cleanroom)', 'fab', 'Hsinchu', 'TW', 24.79, 121.01, 'Creation Road II, Hsinchu Science Park', EP_FAB, wafer=150, model='foundry', chip='analog')
L(GEP, 'Episil', 'Device Foundry 6B, Hsinchu Science Park (6-inch; 6 300 m² class-1 cleanroom; Si power, SiC, GaN)', 'fab', 'Hsinchu', 'TW', 24.78, 121.02, 'Innovation Road I, Hsinchu Science Park', EP_FAB, wafer=150, model='foundry', chip='analog')
# cross-notes
G['Nexperia']['note'] = G['Nexperia']['note'].replace('Newport fab sold to Vishay (2024) and the Tata Electronics partnership (9/2026) not counted', 'Newport fab sold to Vishay (2024; counted under Vishay) and the Tata Electronics partnership (9/2026) not counted')
G['Infineon']['note'] = G['Infineon']['note'].replace('Austin Fab 25 sold to SkyWater 30 Jun 2025', 'Austin Fab 25 sold to SkyWater 30 Jun 2025 (counted under SkyWater)')
G['Elmos']['note'] = (G['Elmos'].get('note') or '') + '; the Dortmund wafer fab is counted under Littelfuse'
FL['grp_names'].update({'SkyWater': 'SkyWater Technology (IonQ)', 'Polar': 'Polar Semiconductor', 'Diodes': 'Diodes Incorporated', 'Vishay': 'Vishay Intertechnology', 'Littelfuse': 'Littelfuse', 'Coherent': 'Coherent', 'Silex': 'Silex Microsystems',
                        'Pragmatic': 'Pragmatic Semiconductor', 'Clas-SiC': 'Clas-SiC Wafer Fab', 'LFoundry': 'LFoundry', 'Magnachip': 'Magnachip', 'WIN': 'WIN Semiconductors', 'AWSC': 'AWSC', 'Episil': 'Episil Technologies'})
FL['src'].append(['Owner-source research C4-1 to C4-13 (USA and Europe, second row), 8 Dec 2026 (Capacity.xlsx Sheet26–28): owner SEC filings, site pages, certificates and dated releases per row, each opened 8 Dec 2026', ''])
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
