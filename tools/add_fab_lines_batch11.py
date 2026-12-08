#!/usr/bin/env python3
"""Batch 11 (8 Dec 2026): section C5 – substrates and European pilot lines (Capacity.xlsx Sheet29–31): Siltronic, SUMCO, Shin-Etsu Handotai,
GlobalWafers, Soitec, Okmetic, IQE, SK siltron (kind "wafer" = wafer / substrate / epitaxy plants) and imec, CEA-Leti, Fraunhofer (IPMS, IZM,
IISB, EMFT), VTT (kind "research" = R&D / pilot cleanrooms). Owner site pages, filings, reports and dated releases, each opened 8 Dec 2026.
Not counted: Siltronic Burghausen small-diameter line (ended 2025), Formosa SUMCO (associate from 30 Sep 2026), SUMCO Yoshinogari new plant
(postponed 27 Mar 2026), polysilicon / quartz plants, Shin-Etsu photoresist and mask-blank sites, Simgui (Soitec partner fab), Okmetic Allen TX
(sales office), SK siltron CSS Auburn / Bay City (wind-down announced 7/2026), SK siltron overseas sales offices, VTT Oulu LTCC (no cleanroom data),
imec partner sites. Research cleanrooms carry no WSPM; the IPMS 200 mm MEMS figure is the owner's own."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(HERE, 'data', 'fab_lines.json')
FL = json.load(open(P, encoding='utf-8')); G = FL['groups']; L_ = FL['lines']
def L(org, grp, line, kind, city, a2, lat, lon, place, src, oecd='in-production', wafer=None, node=None, model=None, chip=None, year=None, abroad=False):
    d = {'org': org, 'grp': grp, 'line': line, 'kind': kind, 'city': city, 'a2': a2, 'lat': lat, 'lon': lon, 'place': place, 'oecd': oecd, 'src': src}
    for k, v in (('wafer', wafer), ('node', node), ('model', model), ('chip', chip), ('year', year)):
        if v is not None: d[k] = v
    if abroad: d['abroad'] = True
    L_.append(d); return d
N0 = len(L_); MAT = 'materials'; RES = 'research'
# ---------------- Siltronic (C5-1) ----------------
SI_SITES = 'https://www.siltronic.com/en/our-company/sites.html'
SI_SG = 'https://www.siltronic.com/en/press/press-releases/siltronic-ag-celebrates-the-inauguration-of-the-new-fab-in-singapore.html'
G['Siltronic'] = {'name': 'Siltronic AG', 'hq': 'DE', 'hq_a2': 'DE', 'model': MAT, 'src': SI_SITES, 'year': 2026, 'orgs': ['DE-BY:siltronic-ag', 'DE-SN:siltronic-ag'],
    'note': 'Owner sites page: Burghausen (crystal growing, 200 and 300 mm wafers, central R&D), Freiberg (300 mm; crystal-pulling halls 2016 and 2023), Portland (200 mm polished and epitaxial wafers from German crystals), Singapore – Siltronic Singapore (200 mm, since 1997), Siltronic Silicon Wafer SSW (300 mm; 78 % Siltronic, consolidated) and the second 300 mm fab inaugurated 12 Jun 2024 (commissioned early 2024, ramp over several years); the Burghausen small-diameter (≤150 mm) line ended in 2025 per the owner\'s 2025 report cited in the work list (not opened) – not counted; no WSPM per plant published'}
L('DE-BY:siltronic-ag', 'Siltronic', 'Burghausen – crystal growing, 200 and 300 mm polished and epitaxial wafers, central R&D', 'wafer', 'Burghausen', 'DE', 48.157, 12.831, 'Johannes-Hess-Straße, Burghausen', SI_SITES, wafer=300, model=MAT)
L('DE-SN:siltronic-ag', 'Siltronic', 'Freiberg – 300 mm crystal growing and wafers (crystal-pulling hall extension 2023)', 'wafer', 'Freiberg', 'DE', 50.912, 13.342, 'Berthelsdorfer Straße, Freiberg', SI_SITES, wafer=300, model=MAT)
GSI = 'GRP:Siltronic'
L(GSI, 'Siltronic', 'Portland – 200 mm polished and epitaxial wafers (Siltronic Corporation)', 'wafer', 'Portland', 'US', 45.60, -122.76, 'N.W. Front Avenue, Portland, Oregon', SI_SITES, wafer=200, model=MAT)
L(GSI, 'Siltronic', 'Singapore – 200 mm wafers (Siltronic Singapore Pte. Ltd., since 1997)', 'wafer', 'Singapore', 'SG', 1.369, 103.946, 'Tampines Industrial Avenue 5', SI_SITES, wafer=200, model=MAT)
L(GSI, 'Siltronic', 'Singapore – 300 mm crystal growing and wafers (Siltronic Silicon Wafer Pte. Ltd., 78 % Siltronic)', 'wafer', 'Singapore', 'SG', 1.371, 103.948, 'Tampines Wafer Fab Park', SI_SITES, wafer=300, model=MAT)
L(GSI, 'Siltronic', 'Singapore – second 300 mm fab (inaugurated 12 Jun 2024; commissioned early 2024, multi-year ramp)', 'wafer', 'Singapore', 'SG', 1.373, 103.950, 'Tampines Wafer Fab Park', SI_SG, wafer=300, model=MAT, year=2024)
# ---------------- SUMCO (C5-2) ----------------
SU_SITE = 'https://www.sumcosi.com/english/csr/sitedata.html'; SU_TNFD = 'https://www.sumcosi.com/english/csr/tnfd.html'
SU_AGM = 'https://www.sumcosi.com/english/pdf/ir/library/shareholders/26/pdf/nc_e_26.pdf'
G['SUMCO'] = {'name': 'SUMCO Corporation', 'hq': 'JP', 'hq_a2': 'JP', 'model': MAT, 'src': SU_SITE, 'year': 2026, 'orgs': ['JP:sumco-corporation'],
    'note': 'Owner site data and corporate profile: Kyushu Factory Imari (Nagahama and Kubara), Saga (Kohoku), Yonezawa, Chitose, SUMCO TECHXIV Nagasaki (Omura) and Miyazaki, SUMCO Technology Noda; overseas per the owner\'s TNFD disclosure: SUMCO Phoenix (Phoenix and Albuquerque) and PT. SUMCO Indonesia (Bekasi); Miyazaki ≤200 mm production ends at the end of 2026 per the 26th AGM notice – recorded as in production; Formosa SUMCO Technology (Mailiao, Taiwan) became a 45.05 % equity-method associate on 30 Sep 2026 – not counted; the Yoshinogari (Saga) new 300 mm plant was postponed on 27 Mar 2026 – not counted; polysilicon (High-Purity Silicon) and quartz-crucible plants excluded; wafer sizes only where the owner states them; no WSPM per plant published'}
JS = 'JP:sumco-corporation'; GSU = 'GRP:SUMCO'
L(JS, 'SUMCO', 'Kyushu Factory – Nagahama, Imari (300 mm wafers)', 'wafer', 'Imari', 'JP', 33.21, 129.90, 'Nagahama, Higashiyamashiro, Imari, Saga', SU_SITE, wafer=300, model=MAT)
L(JS, 'SUMCO', 'Kyushu Factory – Kubara, Imari (300 mm crystals and wafers)', 'wafer', 'Imari', 'JP', 33.30, 129.93, 'Kubara, Imari, Saga', SU_SITE, wafer=300, model=MAT)
L(JS, 'SUMCO', 'Saga plant, Kohoku (crystals and wafers)', 'wafer', 'Kohoku', 'JP', 33.22, 130.17, 'Kohoku, Saga', SU_SITE, model=MAT)
L(JS, 'SUMCO', 'Yonezawa plant (crystals and wafers)', 'wafer', 'Yonezawa', 'JP', 37.92, 140.12, 'Yonezawa, Yamagata', SU_SITE, model=MAT)
L(JS, 'SUMCO', 'Chitose plant (wafers)', 'wafer', 'Chitose', 'JP', 42.82, 141.65, 'Izumisawa, Chitose, Hokkaido', SU_SITE, model=MAT)
L(JS, 'SUMCO', 'SUMCO TECHXIV – Nagasaki plant, Omura (crystals and wafers)', 'wafer', 'Omura', 'JP', 32.90, 129.96, 'Omura, Nagasaki', SU_SITE, model=MAT)
L(JS, 'SUMCO', 'SUMCO TECHXIV – Miyazaki plant (≤200 mm; production ends end of 2026 per the 26th AGM notice)', 'wafer', 'Miyazaki', 'JP', 31.91, 131.42, 'Miyazaki', SU_AGM, wafer=200, model=MAT)
L(JS, 'SUMCO', 'SUMCO Technology – Noda plant (wafer processing)', 'wafer', 'Noda', 'JP', 35.95, 139.87, 'Noda, Chiba', SU_SITE, model=MAT)
L(GSU, 'SUMCO', 'SUMCO Phoenix – Phoenix plant (wafers)', 'wafer', 'Phoenix', 'US', 33.45, -112.07, 'Phoenix, Arizona', SU_TNFD, model=MAT)
L(GSU, 'SUMCO', 'SUMCO Phoenix – Albuquerque plant (wafers)', 'wafer', 'Albuquerque', 'US', 35.08, -106.65, 'Albuquerque, New Mexico', SU_TNFD, model=MAT)
L(GSU, 'SUMCO', 'PT. SUMCO Indonesia – Bekasi plant (wafers)', 'wafer', 'Bekasi', 'ID', -6.30, 107.15, 'Cikarang, Bekasi, West Java', SU_TNFD, model=MAT)
# ---------------- Shin-Etsu Handotai (C5-3) ----------------
SE_PLANT = 'https://www.shinetsu.co.jp/en/company/network/plant/'; SE_WW = 'https://www.shinetsu.co.jp/en/company/network/worldwide/'
SE_DOM = 'https://www.shinetsu.co.jp/en/company/network/domestic/'; SE_DATA = 'https://www.shinetsu.co.jp/wp-content/uploads/2024/07/Data-Section.pdf'
SE_AR = 'https://www.shinetsu.co.jp/wp-content/uploads/2026/08/Annual-Report_2026.pdf'; SE_GUNMA = 'https://www.pref.gunma.jp/uploaded/attachment/624694.pdf'
SEHE = 'https://sehe.com/'; SEHA = 'https://sehamerica.com/products/'
G['Shin-Etsu'] = {'name': 'Shin-Etsu Handotai (Shin-Etsu Chemical group)', 'hq': 'JP', 'hq_a2': 'JP', 'model': MAT, 'src': SE_DATA, 'year': 2026,
    'orgs': ['JP:shin-etsu-chemical-co-ltd-shin-etsu-hand'], 'nofab': ['DE-SN:shin-etsu-microsi-inc'],
    'note': 'Owner plants page: Isobe (Gunma Complex) and Takefu list "semiconductor silicon (Shin-Etsu Handotai)"; Annual Report 2026: Shirakawa Plant completed 1984 for integrated wafer production, first mass production of 300 mm wafers in 2001 (location Nishigo, Fukushima per the owner\'s 2024 presentation on the Gunma prefecture site); domestic group list: Naoetsu Electronics, Nagano Electronics Industrial and Mimasu Semiconductor Industry (wholly owned since the 2024 tender offer) = wafer processing, addresses from the owner\'s 2024 Data Section and tender-offer notice; overseas per the worldwide network page and 2024 Data Section: S.E.H. America (Vancouver WA; 300/200/150 mm polished, epi, SOI, annealed, FZ per the subsidiary site), S.E.H. Europe (Livingston; 150 and 200 mm polished and epitaxial per the subsidiary site), S.E.H. Malaysia (Ulu Klang) and S.E.H. (Shah Alam), Shin-Etsu Handotai Taiwan (Hsinchu Science Park); S.E.H. Singapore = sales; photoresist, mask-blank, quartz and silicone plants excluded; wafer sizes only where the owner states them; no WSPM published'}
JSE = 'JP:shin-etsu-chemical-co-ltd-shin-etsu-hand'; GSE = 'GRP:Shin-Etsu'
L(JSE, 'Shin-Etsu', 'Shirakawa Plant – integrated crystal-to-wafer production, 300 mm since 2001', 'wafer', 'Nishigo', 'JP', 37.14, 140.15, 'Nishigo (Shirakawa), Fukushima', SE_AR, wafer=300, model=MAT)
L(JSE, 'Shin-Etsu', 'Isobe Plant, Gunma Complex – semiconductor silicon (Shin-Etsu Handotai)', 'wafer', 'Annaka', 'JP', 36.33, 138.90, 'Isobe, Annaka, Gunma', SE_PLANT, model=MAT)
L(JSE, 'Shin-Etsu', 'Takefu Plant – semiconductor silicon (Shin-Etsu Handotai)', 'wafer', 'Echizen', 'JP', 35.90, 136.17, 'Kitago, Echizen, Fukui', SE_PLANT, model=MAT)
L(JSE, 'Shin-Etsu', 'Naoetsu Electronics – silicon wafer production and precision processing', 'wafer', 'Joetsu', 'JP', 37.15, 138.27, 'Kubiki, Joetsu, Niigata', SE_DATA, model=MAT)
L(JSE, 'Shin-Etsu', 'Nagano Electronics Industrial – silicon wafer production and precision processing', 'wafer', 'Chikuma', 'JP', 36.53, 138.12, 'Yashiro, Chikuma, Nagano', SE_DATA, model=MAT)
L(JSE, 'Shin-Etsu', 'Mimasu Semiconductor Industry – silicon wafer processing (wholly owned since 2024)', 'wafer', 'Takasaki', 'JP', 36.32, 139.00, 'Hodota, Takasaki, Gunma', SE_DOM, model=MAT)
L(GSE, 'Shin-Etsu', 'S.E.H. America – Vancouver WA (300/200/150 mm polished, epitaxial, SOI, annealed, FZ wafers)', 'wafer', 'Vancouver', 'US', 45.66, -122.54, 'NE 112th Avenue, Vancouver, Washington', SEHA, wafer=300, model=MAT)
L(GSE, 'Shin-Etsu', 'S.E.H. Europe – Livingston (150 and 200 mm polished and epitaxial wafers)', 'wafer', 'Livingston', 'GB', 55.89, -3.55, 'Eliburn, Livingston, West Lothian', SEHE, wafer=200, model=MAT)
L(GSE, 'Shin-Etsu', 'S.E.H. Malaysia – Ulu Klang Free Trade Zone (wafer production and processing)', 'wafer', 'Ampang', 'MY', 3.19, 101.76, 'Ulu Klang Free Trade Zone, Selangor', SE_WW, model=MAT)
L(GSE, 'Shin-Etsu', 'S.E.H. (Shah Alam) – wafer production and processing', 'wafer', 'Shah Alam', 'MY', 3.06, 101.52, 'Seksyen 27, Shah Alam, Selangor', SE_WW, model=MAT)
L(GSE, 'Shin-Etsu', 'Shin-Etsu Handotai Taiwan – Hsinchu Science Park (wafer production and processing)', 'wafer', 'Hsinchu', 'TW', 24.78, 121.00, 'Industry East Road 9, Hsinchu Science Park', SE_WW, model=MAT)
# ---------------- GlobalWafers (C5-4) ----------------
GW_AR = 'https://www.sas-globalwafers.com/wp-content/uploads/2026/04/GlobalWafers_2025-Annual-Report-EN.pdf'; GW_US = 'https://www.gw-semi.com/overview-locations/'
GW_TX = 'https://www.sas-globalwafers.com/en/gwc_news_en_20250516/'; GW_IT = 'https://www.sas-globalwafers.com/en/gwc_news_en_20251016/'
G['GlobalWafers'] = {'name': 'GlobalWafers Co., Ltd. (SAS group)', 'hq': 'TW', 'hq_a2': 'TW', 'model': MAT, 'src': GW_AR, 'year': 2026,
    'orgs': ['TW:globalwafers-co-ltd', 'US:globalwafers-america-llc', 'IT:memc-electronic-materials-s-p-a-globalwa'],
    'note': 'Annual Report 2025 (31 Mar 2026) plant list: Taiwan – Zhunan, Zhunan II, Duxing, Taisil HSP plant, Crystalwise Zhunan new plant; Japan – Niigata (Seiro), Tokuyama (Shunan), Sekikawa, Oguni Silicon Crystal Center, Utsunomiya; Korea – Cheonan; China – Kunshan, Shanghai (Jiading), Xinzhou; Malaysia – Kuala Lumpur plant (Petaling Jaya); USA – Texas plant (GlobiTech), Texas new plant (GlobalWafers America, opened 15 May 2025), Missouri plant (St. Peters); Italy – Novara (FAB300 inaugurated 10/2025) and Merano; Denmark – Copenhagen plant (Frederikssund); products per the owner\'s US site where stated (GlobiTech 150/200 mm epi, GWA 300 mm polished and epi, St. Peters 200/300 mm SOI, Utsunomiya 300 mm, Merano ingots); Chinese plants\' products not stated by the owner; Singapore = holding/sales; no WSPM per plant published'}
TGW = 'TW:globalwafers-co-ltd'; UGW = 'US:globalwafers-america-llc'; IGW = 'IT:memc-electronic-materials-s-p-a-globalwa'; GGW = 'GRP:GlobalWafers'
L(TGW, 'GlobalWafers', 'Zhunan plant (Kejung Road)', 'wafer', 'Zhunan', 'TW', 24.69, 120.90, 'Zhunan, Miaoli County', GW_AR, model=MAT)
L(TGW, 'GlobalWafers', 'Zhunan II plant (Kebei 5th Road)', 'wafer', 'Zhunan', 'TW', 24.70, 120.91, 'Zhunan, Miaoli County', GW_AR, model=MAT)
L(TGW, 'GlobalWafers', 'Duxing plant, Hsinchu', 'wafer', 'Hsinchu', 'TW', 24.79, 120.97, 'Duxing Road, Hsinchu City', GW_AR, model=MAT)
L(TGW, 'GlobalWafers', 'Taisil branch – HSP plant (300 and 200 mm polished and epitaxial wafers)', 'wafer', 'Hsinchu', 'TW', 24.77, 121.01, 'Creation Road 1, Hsinchu Science Park', GW_US, wafer=300, model=MAT)
L(TGW, 'GlobalWafers', 'Crystalwise – Zhunan new plant (subsidiary)', 'wafer', 'Zhunan', 'TW', 24.70, 120.92, 'Kebei 5th Road, Zhunan', GW_AR, model=MAT)
L(GGW, 'GlobalWafers', 'GlobalWafers Japan – Niigata plant (Seiro)', 'wafer', 'Seiro', 'JP', 37.98, 139.27, 'Higashiko, Seiro, Niigata', GW_AR, model=MAT)
L(GGW, 'GlobalWafers', 'GlobalWafers Japan – Tokuyama plant (Shunan)', 'wafer', 'Shunan', 'JP', 34.05, 131.80, 'Shunan, Yamaguchi', GW_AR, model=MAT)
L(GGW, 'GlobalWafers', 'GlobalWafers Japan – Sekikawa plant', 'wafer', 'Sekikawa', 'JP', 38.10, 139.55, 'Sekikawa, Iwafune District, Niigata', GW_AR, model=MAT)
L(GGW, 'GlobalWafers', 'GlobalWafers Japan – Oguni Silicon Crystal Center', 'wafer', 'Oguni', 'JP', 38.06, 139.74, 'Oguni, Nishiokitama District, Yamagata', GW_AR, model=MAT)
L(GGW, 'GlobalWafers', 'MEMC Japan – Utsunomiya plant (300 mm polished and epitaxial wafers)', 'wafer', 'Utsunomiya', 'JP', 36.56, 139.88, 'Utsunomiya, Tochigi', GW_US, wafer=300, model=MAT)
L(GGW, 'GlobalWafers', 'MEMC Korea – Cheonan plant (polished and epitaxial wafers)', 'wafer', 'Cheonan', 'KR', 36.90, 127.18, 'Seonggeo, Cheonan, Chungcheongnam-do', GW_AR, model=MAT)
L(GGW, 'GlobalWafers', 'Kunshan plant (products not stated by the owner)', 'wafer', 'Kunshan', 'CN', 31.39, 120.98, 'Kunshan, Jiangsu', GW_AR, model=MAT)
L(GGW, 'GlobalWafers', 'Shanghai plant, Jiading (products not stated by the owner)', 'wafer', 'Shanghai', 'CN', 31.38, 121.25, 'Jiading District, Shanghai', GW_AR, model=MAT)
L(GGW, 'GlobalWafers', 'Xinzhou plant, Shanxi (products not stated by the owner)', 'wafer', 'Xinzhou', 'CN', 38.42, 112.73, 'Xinzhou, Shanxi', GW_AR, model=MAT)
L(GGW, 'GlobalWafers', 'MEMC Malaysia – Kuala Lumpur plant, Petaling Jaya (polished wafers)', 'wafer', 'Petaling Jaya', 'MY', 3.09, 101.61, 'Sungai Way Free Industrial Zone, Selangor', GW_AR, model=MAT)
L(UGW, 'GlobalWafers', 'GlobiTech – Texas plant, Sherman (150 and 200 mm epitaxial wafers)', 'wafer', 'Sherman', 'US', 33.64, -96.62, 'F.M. 1417 West, Sherman, Texas', GW_US, wafer=200, model=MAT)
L(UGW, 'GlobalWafers', 'GlobalWafers America – Texas new plant, Sherman (300 mm polished and epitaxial; opened 15 May 2025; campus laid out for up to six phases)', 'wafer', 'Sherman', 'US', 33.66, -96.60, 'Northgate Drive, Sherman, Texas', GW_TX, wafer=300, model=MAT, year=2025)
L(UGW, 'GlobalWafers', 'MEMC LLC – Missouri plant, St. Peters (200 and 300 mm SOI substrates)', 'wafer', 'St. Peters', 'US', 38.78, -90.62, 'Pearl Drive, St. Peters, Missouri', GW_US, wafer=300, model=MAT)
L(IGW, 'GlobalWafers', 'MEMC Electronic Materials – Novara plant (polished and epitaxial wafers since 1976)', 'wafer', 'Novara', 'IT', 45.45, 8.62, 'Viale Gherzi, Novara', GW_AR, model=MAT)
L(IGW, 'GlobalWafers', 'MEMC Electronic Materials – Novara FAB300 (300 mm polished and epitaxial; inaugurated 10/2025, ramp ongoing)', 'wafer', 'Novara', 'IT', 45.46, 8.63, 'Viale Gherzi, Novara', GW_IT, wafer=300, model=MAT, year=2025)
L(IGW, 'GlobalWafers', 'MEMC Electronic Materials – Merano plant (single-crystal silicon ingots)', 'wafer', 'Merano', 'IT', 46.67, 11.16, 'Via Nazionale, Merano, Bolzano', GW_US, model=MAT)
L(GGW, 'GlobalWafers', 'Topsil GlobalWafers – Copenhagen plant, Frederikssund (float-zone silicon)', 'wafer', 'Frederikssund', 'DK', 55.84, 12.07, 'Siliciumvej, Frederikssund', GW_AR, model=MAT)
# ---------------- Soitec (C5-5) ----------------
SO_FABS = 'https://www.soitec.com/home/technology/manufacturing/semiconductor-fabs'
SO_H1 = 'https://www.soitec.com/home/group/corporate/newsroom/press-releases/content/2026/11/18/soitec-reports-second-quarter-revenue-and-half-year-results-of-fiscal-year-2027'
G['Soitec'] = {'name': 'Soitec', 'hq': 'FR', 'hq_a2': 'FR', 'model': MAT, 'src': SO_FABS, 'year': 2026, 'orgs': ['FR:soitec', 'BE:soitec-belgium-n-v-epigan'], 'nofab': ['US:soitec-usa-inc'],
    'note': 'Owner fabs page: Bernin 1 (200 mm SOI, capacity maximises at 1 M wafers/year), Bernin 2 (300 mm SOI, 0.75 M by end of FY25), Bernin 3 (POI, up to 0.7 M wafers/year, ramping), Bernin 4 (SmartSiC, up to 0.5 M), Pasir Ris PR1 (300 mm SOI, up to 1 M by end of FY25), PR1A extension (up to 1 M in line with demand), Hasselt (GaN epitaxial wafers, 60 k wafers/year), Simgui (China, partner – not counted); H1 FY27 release of 18 Nov 2026: Bernin 4 empty cleanroom space is being repurposed for 300 mm Photonics-SOI (€46 m SmartSiC impairment) and the cleanroom installation of the Singapore extension PR1A has been engaged; annual capacities are the owner\'s own figures (no WSPM)'}
L('FR:soitec', 'Soitec', 'Bernin 1 – 200 mm SOI (RF-SOI, Power-SOI, Photonics-SOI; capacity maximises at 1 M wafers/year)', 'wafer', 'Bernin', 'FR', 45.27, 5.86, 'Parc Technologique des Fontaines, Bernin', SO_FABS, wafer=200, model=MAT)
L('FR:soitec', 'Soitec', 'Bernin 2 – 300 mm SOI (RF-SOI, FD-SOI, Photonics-SOI, Imager-SOI; 0.75 M wafers/year by end of FY25)', 'wafer', 'Bernin', 'FR', 45.272, 5.862, 'Bernin, Isère', SO_FABS, wafer=300, model=MAT)
L('FR:soitec', 'Soitec', 'Bernin 3 – POI (piezoelectric-on-insulator; ramping to 0.7 M wafers/year)', 'wafer', 'Bernin', 'FR', 45.274, 5.864, 'Bernin, Isère', SO_FABS, model=MAT)
L('FR:soitec', 'Soitec', 'Bernin 4 – SmartSiC (up to 0.5 M wafers/year); empty cleanroom space being repurposed for 300 mm Photonics-SOI (18 Nov 2026)', 'wafer', 'Bernin', 'FR', 45.276, 5.866, 'Bernin, Isère', SO_H1, model=MAT)
L('GRP:Soitec', 'Soitec', 'Pasir Ris PR1 – 300 mm SOI (RF-SOI, FD-SOI, Photonics-SOI; up to 1 M wafers/year by end of FY25)', 'wafer', 'Singapore', 'SG', 1.37, 103.95, 'Pasir Ris Wafer Fab Park', SO_FABS, wafer=300, model=MAT)
L('GRP:Soitec', 'Soitec', 'Pasir Ris PR1A extension – 300 mm SOI (up to 1 M wafers/year; cleanroom installation engaged 11/2026)', 'wafer', 'Singapore', 'SG', 1.372, 103.952, 'Pasir Ris Wafer Fab Park', SO_H1, oecd='under construction', wafer=300, model=MAT)
L('BE:soitec-belgium-n-v-epigan', 'Soitec', 'Hasselt – RF-GaN and Power-GaN epitaxial wafers (60 k wafers/year)', 'wafer', 'Hasselt', 'BE', 50.93, 5.34, 'Hasselt, Limburg', SO_FABS, model=MAT)
# ---------------- Okmetic (C5-6) ----------------
OK_PROD = 'https://www.okmetic.com/silicon-wafers/production-and-capacity-expansion/'
G['Okmetic'] = {'name': 'Okmetic Oy (NSIG group)', 'hq': 'FI', 'hq_a2': 'FI', 'model': MAT, 'src': OK_PROD, 'year': 2026, 'orgs': ['FI:okmetic-oy'], 'nofab': ['DE-SN:okmetic-oy'],
    'note': 'Owner production page: headquarters and production site in Vantaa – crystal growing and 150 to 200 mm polished and bonded SOI wafers; fab expansion (200 mm polished wafers) produced first wafers in June 2025 and entered volume production in early 2026, more than doubling capacity; 300 mm and epi wafers via manufacturing partners (not counted); the Dresden record is a sales office; no WSPM published'}
L('FI:okmetic-oy', 'Okmetic', 'Vantaa fab – crystal growing, 150–200 mm polished and bonded SOI wafers', 'wafer', 'Vantaa', 'FI', 60.29, 25.04, 'Piitie, Vantaa', OK_PROD, wafer=200, model=MAT)
L('FI:okmetic-oy', 'Okmetic', 'Vantaa fab expansion – 200 mm polished wafers (first wafers 6/2025, volume production early 2026)', 'wafer', 'Vantaa', 'FI', 60.292, 25.042, 'Piitie, Vantaa', OK_PROD, wafer=200, model=MAT, year=2026)
# ---------------- IQE (C5-7) ----------------
IQ_SITES = 'https://www.iqep.com/about-us/sites/'
G['IQE'] = {'name': 'IQE plc', 'hq': 'GB', 'hq_a2': 'GB', 'model': MAT, 'src': IQ_SITES, 'year': 2026, 'orgs': ['GB:iqe-plc'],
    'note': 'Owner sites page: epitaxy at Cardiff (MOCVD; HQ), Newport (MOCVD), Taunton MA (MOCVD), Greensboro NC (MBE) and Hsinchu (MOCVD and MBE); substrate sites Milton Keynes (IQE Wafer Technology) and Spokane WA (IQE Galaxy Compound Semiconductors); strategic review concluded 27 Apr 2026 with a MACOM-anchored fundraise – footprint "UK, US and Taiwan" retained; no capacity figures published'}
GBI = 'GB:iqe-plc'; GIQ = 'GRP:IQE'
L(GBI, 'IQE', 'Cardiff – compound semiconductor epitaxy (MOCVD; wireless, photonics, power, display)', 'wafer', 'Cardiff', 'GB', 51.52, -3.10, 'Pascal Close, St Mellons, Cardiff', IQ_SITES, model=MAT)
L(GBI, 'IQE', 'Newport – compound semiconductor epitaxy (MOCVD; photonics, power, display)', 'wafer', 'Newport', 'GB', 51.53, -3.08, 'Celtic Way, Marshfield, Newport', IQ_SITES, model=MAT)
L(GBI, 'IQE', 'Milton Keynes – compound semiconductor substrates (IQE Wafer Technology)', 'wafer', 'Milton Keynes', 'GB', 52.06, -0.71, 'Maryland Road, Tongwell, Milton Keynes', IQ_SITES, model=MAT)
L(GIQ, 'IQE', 'Taunton MA – epitaxy (MOCVD; wireless, power, display)', 'wafer', 'Taunton', 'US', 41.90, -71.09, 'John Hancock Road, Taunton, Massachusetts', IQ_SITES, model=MAT)
L(GIQ, 'IQE', 'Greensboro NC – epitaxy (MBE; wireless, photonics)', 'wafer', 'Greensboro', 'US', 36.10, -79.94, 'Gallimore Dairy Road, Greensboro, North Carolina', IQ_SITES, model=MAT)
L(GIQ, 'IQE', 'Spokane WA – compound semiconductor substrates (IQE Galaxy)', 'wafer', 'Spokane', 'US', 47.67, -117.21, 'East Montgomery Avenue, Spokane Valley, Washington', IQ_SITES, model=MAT)
L(GIQ, 'IQE', 'Hsinchu – epitaxy (MOCVD and MBE; wireless, photonics)', 'wafer', 'Hsinchu', 'TW', 24.78, 121.00, 'Li-Hsin Road, Hsinchu Science Park', IQ_SITES, model=MAT)
# ---------------- SK siltron (C5-8) ----------------
SK_OFF = 'https://www.sksiltron.com/en/company/office01.do'; SK_SR = 'https://www.sksiltron.com/en/download/2026_SKSiltron_Sustainabiliytreport.pdf'
G['SK siltron'] = {'name': 'SK siltron', 'hq': 'KR', 'hq_a2': 'KR', 'model': MAT, 'src': SK_OFF, 'year': 2026, 'orgs': [],
    'note': 'Owner offices page: Gumi Plant 3 (head office; 300 mm growing and wafering, 200/300 mm epitaxy), Gumi Plant 1 (200 mm growing, R&D centre), Gumi Plant 2 (200 mm wafering; SiC 150 mm wafering and epitaxy per the 2026 sustainability report); the 2026 sustainability report adds the Cheongju plant (300 mm epitaxy) and states mass production is starting at the new plant (the 300 mm plant in the Gumi 3rd industrial complex, mass production from 7/2026 per dated press reports – recorded with the owner\'s report as source); SK siltron CSS (Auburn and Bay City, Michigan; SiC) wind-down announced 7/2026 – not counted; Paris, Shanghai, Nagoya, Hsinchu = offices; SK Inc. signed the sale of its 70.6 % stake to Doosan on 31 Jul 2026 (closing pending); no radar organisation yet; no WSPM published'}
GSK = 'GRP:SK siltron'
L(GSK, 'SK siltron', 'Gumi Plant 3 (head office) – 300 mm crystal growing and wafering, 200/300 mm epitaxy', 'wafer', 'Gumi', 'KR', 36.12, 128.40, '3gongdan 3-ro, Gumi, Gyeongsangbuk-do', SK_OFF, wafer=300, model=MAT)
L(GSK, 'SK siltron', 'Gumi – new 300 mm wafer plant (3rd industrial complex; mass production starting 2026)', 'wafer', 'Gumi', 'KR', 36.11, 128.41, 'Gumi 3rd industrial complex', SK_SR, wafer=300, model=MAT, year=2026)
L(GSK, 'SK siltron', 'Gumi Plant 1 – 200 mm crystal growing, R&D centre', 'wafer', 'Gumi', 'KR', 36.12, 128.37, 'Suchul-daero, Gumi', SK_OFF, wafer=200, model=MAT)
L(GSK, 'SK siltron', 'Gumi Plant 2 – 200 mm wafering; 150 mm SiC wafering and epitaxy', 'wafer', 'Gumi', 'KR', 36.10, 128.42, 'Imsu-ro, Gumi', SK_OFF, wafer=200, model=MAT)
L(GSK, 'SK siltron', 'Cheongju plant – 300 mm epitaxy', 'wafer', 'Cheongju', 'KR', 36.64, 127.49, 'Cheongju, Chungcheongbuk-do', SK_SR, wafer=300, model=MAT)
# ---------------- imec (C5-9) ----------------
IM_PR = 'https://www.imec-int.com/en/press/imec-inaugurates-nanoic-pilot-line-accelerating-innovation-sub-2nm-systems-chip'
IM_ES = 'https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/transformacion-digital-y-funcion-publica/paginas/2025/170125-gobierno-imec-malaga.aspx'
G['imec'] = {'name': 'imec', 'hq': 'BE', 'hq_a2': 'BE', 'model': RES, 'src': IM_PR, 'year': 2026, 'orgs': ['BE:imec-vzw', 'ES:imec-spain-malaga-300mm-r-d-fab-project'],
    'nofab': ['BE:nanoic-pilot-line-eu-chips-act-hosted-by', 'DE-SN:imec', 'NL:imec-nl-holst-centre-oneplanet'],
    'note': 'Owner release 9 Feb 2026: 2 000 m² cleanroom extension for the NanoIC pilot line inaugurated at Leuven, total cleanroom over 12 000 m² (300 mm advanced CMOS plus 200 mm), ASML High-NA EUV arriving mid-March 2026, construction of a further 4 000 m² cleanroom to begin soon (recorded as planned); Málaga 300 mm R&D fab (Málaga TechPark) per the Spanish government release of 17 Jan 2025 – land rights and roadmap signed, €500 m public contribution of €615 m total, no operation date (recorded as planned); partner sites of the pilot lines are not imec plants; no WSPM (research)'}
L('BE:imec-vzw', 'imec', 'Leuven – 300 and 200 mm R&D cleanrooms incl. the NanoIC pilot-line extension (over 12 000 m²; High-NA EUV)', 'research', 'Leuven', 'BE', 50.864, 4.679, 'Kapeldreef, Leuven', IM_PR, wafer=300, model=RES)
L('BE:imec-vzw', 'imec', 'Leuven – new 4 000 m² cleanroom (construction to begin per the 9 Feb 2026 release)', 'research', 'Leuven', 'BE', 50.866, 4.681, 'Kapeldreef, Leuven', IM_PR, oecd='planned', model=RES)
L('ES:imec-spain-malaga-300mm-r-d-fab-project', 'imec', 'Málaga – 300 mm R&D fab, Málaga TechPark (Spanish government / imec project)', 'research', 'Málaga', 'ES', 36.74, -4.55, 'Parque Tecnológico de Andalucía, Málaga', IM_ES, oecd='planned', wafer=300, model=RES)
# ---------------- CEA-Leti (C5-10) ----------------
CL_FAMES = "https://www.cea.fr/cea-tech/leti/english/Pages/What's-On/News/a-new-era-for-european-semiconductors-begins-in-grenoble.aspx"
G['CEA-Leti'] = {'name': 'CEA-Leti', 'hq': 'FR', 'hq_a2': 'FR', 'model': RES, 'src': CL_FAMES, 'year': 2026, 'orgs': ['FR:cea-leti'], 'nofab': ['FR:cea-list'],
    'note': 'Owner news 30 Jan 2026: FAMES pilot line inaugurated in Grenoble – building 41.03 adds 2 000 m² of cleanroom tailored to 300 mm (about 80 new tools), total cleanroom 14 000 m² with an existing base of more than 700 tools (200 and 300 mm platforms); no WSPM (research)'}
L('FR:cea-leti', 'CEA-Leti', 'Grenoble campus – 200 and 300 mm R&D cleanrooms (12 000 m², more than 700 tools)', 'research', 'Grenoble', 'FR', 45.20, 5.71, 'MINATEC campus, Grenoble', CL_FAMES, wafer=300, model=RES)
L('FR:cea-leti', 'CEA-Leti', 'Grenoble – building 41.03, FAMES pilot line (2 000 m², 300 mm; inaugurated 30 Jan 2026)', 'research', 'Grenoble', 'FR', 45.202, 5.712, 'MINATEC campus, Grenoble', CL_FAMES, wafer=300, model=RES, year=2026)
# ---------------- Fraunhofer microelectronics institutes (C5-11) ----------------
FH_IPMS = 'https://ipms.fraunhofer.de/en/cleanrooms.html'; FH_IZMB = 'https://www.izm.fraunhofer.de/en/abteilungen/wafer-level-system-integration/ausstattung/wafer_level_packagingline.html'
FH_ASSID = 'https://www.izm.fraunhofer.de/en/news_events/tech_news/15-years-of-fraunhofer-izm-assid.html'; FH_IISB = 'https://iisb.fraunhofer.de/sic'
FH_EMFT = 'https://www.emft.fraunhofer.de/en/technologies-microelectronics-microsystem-technology/cmos-line.html'
G['Fraunhofer'] = {'name': 'Fraunhofer microelectronics institutes (IPMS, IZM, IISB, EMFT)', 'hq': 'DE', 'hq_a2': 'DE', 'model': RES, 'src': FH_IPMS, 'year': 2026,
    'orgs': ['DE-SN:fraunhofer-institut-fur-photonische-mikr', 'DE-SN:fraunhofer-institut-fur-zuverlassigkeit-', 'DE-BY:fraunhofer-iisb-integrierte-systeme-und', 'DE-BY:fraunhofer-emft-einrichtung-fur-mikrosys'],
    'note': 'Owner pages: IPMS Dresden – 2 700 m² 300 mm CMOS cleanroom (Center Nanoelectronic Technologies, An der Bartlake), 1 500 m² 200 mm MEMS cleanroom (about 1 000 wafer starts per month per the owner) and 300 m² microdisplay cleanroom (Maria-Reiche-Straße); IZM Berlin – wafer-level packaging line (800 m² cleanroom, 4/6/8 inch, some 300 mm); IZM-ASSID Dresden-Moritzburg – 300 mm 3D wafer-level integration line, part of CEASAX with IPMS (new 4 000 m² cleanroom) and the APECS pilot line; IISB Erlangen – qualified 150 mm SiC line and 200 mm SiC demo lab; EMFT Munich – 200 mm CMOS cleanroom (150/200 mm) and MEMS line; the four institutes named in the work list only – other FMD institutes not recorded; no WSPM except the owner\'s own IPMS MEMS figure'}
L('DE-SN:fraunhofer-institut-fur-photonische-mikr', 'Fraunhofer', 'IPMS Dresden – 300 mm CMOS cleanroom, Center Nanoelectronic Technologies (2 700 m²; FEoL/BEoL; FAMES, APECS, NanoIC)', 'research', 'Dresden', 'DE', 51.12, 13.73, 'An der Bartlake, Dresden', FH_IPMS, wafer=300, model=RES)
L('DE-SN:fraunhofer-institut-fur-photonische-mikr', 'Fraunhofer', 'IPMS Dresden – 200 mm MEMS cleanroom (1 500 m², about 1 000 wafer starts per month) and 200 mm microdisplay cleanroom (300 m²)', 'research', 'Dresden', 'DE', 51.13, 13.76, 'Maria-Reiche-Straße, Dresden', FH_IPMS, wafer=200, model=RES)
L('GRP:Fraunhofer', 'Fraunhofer', 'IZM Berlin – wafer-level packaging line (800 m² cleanroom; 4/6/8 inch, some 300 mm)', 'research', 'Berlin', 'DE', 52.54, 13.39, 'Gustav-Meyer-Allee, Berlin', FH_IZMB, model=RES)
L('DE-SN:fraunhofer-institut-fur-zuverlassigkeit-', 'Fraunhofer', 'IZM-ASSID Dresden-Moritzburg – 300 mm 3D wafer-level integration line (CEASAX, APECS)', 'research', 'Moritzburg', 'DE', 51.16, 13.68, 'Ringstraße, Moritzburg', FH_ASSID, wafer=300, model=RES)
L('DE-BY:fraunhofer-iisb-integrierte-systeme-und', 'Fraunhofer', 'IISB Erlangen – qualified 150 mm SiC line and 200 mm SiC demo lab (WBG pilot line)', 'research', 'Erlangen', 'DE', 49.57, 11.03, 'Schottkystraße, Erlangen', FH_IISB, wafer=150, model=RES)
L('DE-BY:fraunhofer-emft-einrichtung-fur-mikrosys', 'Fraunhofer', 'EMFT Munich – 200 mm CMOS cleanroom (150/200 mm) and MEMS line (APECS)', 'research', 'Munich', 'DE', 48.14, 11.52, 'Hansastraße, Munich', FH_EMFT, wafer=200, model=RES)
# ---------------- VTT (C5-12) ----------------
VT_INFRA = 'https://www.vttresearch.com/en/technology-infrastructures/nano-and-microelectronics-infrastructure'
G['VTT'] = {'name': 'VTT Technical Research Centre of Finland', 'hq': 'FI', 'hq_a2': 'FI', 'model': RES, 'src': VT_INFRA, 'year': 2026, 'orgs': ['FI:vtt-technical-research-centre-of-finland'],
    'note': 'Owner infrastructure page: Micronova cleanroom in Espoo (2 600 m², ISO 4–6, 200 mm, the largest R&D cleanroom in the Nordics) and the coming Kvanttinova hub with 300 mm capabilities; VTT release of 4 Dec 2026: VTT Kvanttinova Hub (5 000 m² cleanroom next to Micronova, about €500 m, completion 2029) – earthworks began in autumn 2026, recorded as under construction; Oulu LTCC packaging not recorded (no facility data); no WSPM (research)'}
L('FI:vtt-technical-research-centre-of-finland', 'VTT', 'Micronova Espoo – 2 600 m² R&D cleanroom (200 mm; micro-, nano-, photonics and quantum technology)', 'research', 'Espoo', 'FI', 60.18, 24.82, 'Tietotie, Otaniemi, Espoo', VT_INFRA, wafer=200, model=RES)
L('FI:vtt-technical-research-centre-of-finland', 'VTT', 'VTT Kvanttinova Hub, Otaniemi – 5 000 m² cleanroom, 200 and 300 mm (completion 2029)', 'research', 'Espoo', 'FI', 60.182, 24.826, 'Otaniemi, Espoo', VT_INFRA, oecd='under construction', wafer=300, model=RES)
# cross-notes
G['ST']['note'] = (G['ST'].get('note') or '') + '; Soitec SmartSiC and the substrate makers are recorded as their own groups (batch 11)'
FL['grp_names'].update({'Siltronic': 'Siltronic', 'SUMCO': 'SUMCO', 'Shin-Etsu': 'Shin-Etsu Handotai', 'GlobalWafers': 'GlobalWafers', 'Soitec': 'Soitec', 'Okmetic': 'Okmetic', 'IQE': 'IQE',
                        'SK siltron': 'SK siltron', 'imec': 'imec', 'CEA-Leti': 'CEA-Leti', 'Fraunhofer': 'Fraunhofer (IPMS, IZM, IISB, EMFT)', 'VTT': 'VTT'})
FL['src'].append(['Owner-source research C5-1 to C5-12 (substrates and European pilot lines), 8 Dec 2026 (Capacity.xlsx Sheet29–31): owner site pages, filings, reports and dated releases per row, each opened 8 Dec 2026', ''])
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
