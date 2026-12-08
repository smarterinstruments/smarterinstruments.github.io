#!/usr/bin/env python3
"""Batch 7 (8 Dec 2026): section C1 (OSAT), owners C1-5 to C1-12 – Tongfu Microelectronics (TFME, incl. TF-AMD), Tianshui Huatian Technology
(Hua Tian, incl. consolidated Unisem), King Yuan Electronics (KYEC), ChipMOS Technologies, Inari Amertron, HANA Micron and Carsem (Malaysian Pacific
Industries) – delivered on Sheet19 and Sheet20 of Drive _____RADAR/Capacity/Capacity.xlsx.
Owner filings, site registers and dated owner releases only, each opened 8 Dec 2026: TFME annual report 2025 (cninfo, 17 Apr 2026), 1H 2026 report
(29 Aug 2026), owner contact page and TF-AMD Penang page; Hua Tian annual report 2025 (31 Mar 2026) and investor-relations record (10 Apr 2026); Unisem
operations pages, 3Q 2026 analyst briefing (6 Nov 2026) and the UAT certificate on the owner site; KYEC About and Factories pages; ChipMOS quality-system
page; Inari annual report FY2025 (23 Oct 2025; the FY2026 report could not be opened); HANA Micron brochure 2026 and sustainability report 2026;
Carsem contact and manufacturing-sites pages; Infineon release of 9 Feb 2026 on the Bangkok/Nonthaburi sale. Gemini's sheets are the work list, never a source."""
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
# ---------------- Tongfu Microelectronics – TFME (C1-5) ----------------
TF_CONTACT = 'https://en.tfme.com/contact.html'
TF_AR25 = 'https://static.cninfo.com.cn/finalpage/2026-04-17/1225112762.PDF'
TF_H1 = 'https://static.cninfo.com.cn/finalpage/2026-08-29/1225527098.PDF'
TF_PG = 'https://tf-amd.com.my/tongfu-microelectronics-honours-28-years-of-experience-with-state-of-art-facilities-at-batu-kawan-penang-malaysia/'
G['TFME'] = {'name': 'Tongfu Microelectronics (TFME, incl. TF-AMD)', 'hq': 'CN', 'hq_a2': 'CN', 'model': 'OSAT', 'src': TF_AR25, 'year': 2026,
    'orgs': ['CN:tongfu-microelectronics-co-ltd-tfme', 'MY:tongfu-microelectronics-penang-tf-amd'],
    'note': 'Annual report 2025 (17 Apr 2026): production bases Nantong Chongchuan, Nantong Sutong, Nantong North High-tech Zone (Tongke), Hefei (73.6 %), Xiamen (63.17 %), Suzhou (TF-AMD, 85 %) and Penang (TF-AMD, 85 %); '
            '1H 2026 report (29 Aug 2026) speaks of nine bases in Nantong, Hefei, Xiamen, Suzhou and Penang – Tongfu Tongda and TFME Technology (Nantong), wholly owned, have no separate address in the owner sources and sit inside the Nantong records; '
            'King Long Technology (Suzhou) 26 % (bought from KYEC 13 Feb 2025) = equity investment, not counted; no WSPM published'}
CN_TF = 'CN:tongfu-microelectronics-co-ltd-tfme'; MY_TF = 'MY:tongfu-microelectronics-penang-tf-amd'
L(CN_TF, 'TFME', 'Nantong Chongchuan plant (head office; AI/HPC, memory, DDIC, automotive packaging & test)', 'osat', 'Nantong', 'CN', 31.98, 120.89, 'Chongchuan District', TF_CONTACT, model='OSAT')
L(CN_TF, 'TFME', 'Nantong Sutong plant (Nantong Tongfu Microelectronics, wholly owned)', 'osat', 'Nantong', 'CN', 31.92, 121.00, 'Sutong Technology Industrial Park', TF_CONTACT, model='OSAT')
L(CN_TF, 'TFME', 'Nantong North High-tech Zone plant (Tongfu Tongke)', 'osat', 'Nantong', 'CN', 32.05, 120.90, 'Nantong North High-tech Zone', TF_AR25, model='OSAT')
L(CN_TF, 'TFME', 'Hefei plant (Hefei Tongfu Microelectronics, 73.6 %; memory & DDIC packaging and test)', 'osat', 'Hefei', 'CN', 31.84, 117.15, 'Hefei, Anhui', TF_CONTACT, model='OSAT')
L(CN_TF, 'TFME', 'Xiamen Haicang plant (Xiamen Tongfu Microelectronics, 63.17 %)', 'osat', 'Xiamen', 'CN', 24.49, 118.03, 'Haicang District', TF_CONTACT, model='OSAT')
L(CN_TF, 'TFME', 'TF-AMD Suzhou (85 % TFME / 15 % AMD; FCBGA & chiplet packaging and test for CPU/GPU)', 'osat', 'Suzhou', 'CN', 31.32, 120.72, 'Suzhou Industrial Park', TF_CONTACT, model='OSAT')
L(MY_TF, 'TFME', 'TF-AMD Penang Bayan Lepas (85 % TFME; assembly, burn-in, final test, SLT)', 'osat', 'Bayan Lepas', 'MY', 5.30, 100.28, 'Free Industrial Zone Phase 3', TF_CONTACT, model='OSAT')
L(MY_TF, 'TFME', 'TF-AMD Penang Batu Kawan (1.5 million sq ft; completed 2023, production from mid-2024; bumping, fan-out, wafer sort, assembly, test)', 'osat', 'Batu Kawan', 'MY', 5.24, 100.43, 'Batu Kawan Industrial Park', TF_PG, model='OSAT', year=2024)
# ---------------- Tianshui Huatian Technology – Hua Tian, incl. Unisem (C1-6, C1-9) ----------------
HT_IR = 'https://static.cninfo.com.cn/finalpage/2026-04-10/1225091662.PDF'
HT_AR25 = 'https://static.cninfo.com.cn/finalpage/2026-03-31/1225059982.PDF'
UN_IPOH = 'https://www.unisemgroup.com/operations/ipoh/'; UN_UAT = 'https://www.unisemgroup.com/operations/uat/'
UN_3Q = 'https://www.unisemgroup.com/wp-content/uploads/2026/11/analyst-briefing-3Q26-final.pdf'
UN_UATCERT = 'https://www.unisemgroup.com/wp-content/uploads/2024/07/Unisem-Advanced-Technologies-UAT-Certificate-ISO9001-RC-24.pdf'
G['Hua Tian'] = {'name': 'Tianshui Huatian Technology (Hua Tian, incl. Unisem)', 'hq': 'CN', 'hq_a2': 'CN', 'model': 'OSAT', 'src': HT_AR25, 'year': 2026,
    'orgs': ['CN:tianshui-huatian-technology-co-ltd-ht-te', 'MY:unisem-m-berhad'],
    'note': 'Investor-relations record of 10 Apr 2026 and annual report 2025 (31 Mar 2026): bases Tianshui, Xi\'an, Kunshan, Nanjing (Huatian Nanjing and Huatian Jiangsu), Shaoguan, Shanghai test site, plus Jiangsu Pangu FOPLP (in production per the 2025 report); '
            'Nanjing Huatian Advanced Packaging (registered 9/2025) is a project company without a plant – not counted; Huayi Microelectronics acquisition (filed 3/2026) not closed – not counted; '
            'Unisem (M) Berhad is a consolidated, separately listed subsidiary – its Ipoh, UAT, Gopeng and Chengdu plants are counted here; PT Unisem Batam discontinued (2020) – not counted; '
            'Unisem Gopeng Phase 2 (RM 396 m, proposed 10/2026) appears only in press reports, no owner document opened – not counted; group wafer-level packaging volume 2.12 million wafers in 2025 per the annual report, no per-plant WSPM'}
CN_HT = 'CN:tianshui-huatian-technology-co-ltd-ht-te'; MY_UN = 'MY:unisem-m-berhad'
L(CN_HT, 'Hua Tian', 'Tianshui base (head office; leadframe packages DIP/SOT/SOP/QFP)', 'osat', 'Tianshui', 'CN', 34.58, 105.72, 'Qinzhou District, Gansu', HT_IR, model='OSAT')
L(CN_HT, 'Hua Tian', 'Huatian Xi\'an (substrate BGA/LGA, flip chip, SiP, QFN/DFN)', 'osat', 'Xi\'an', 'CN', 34.37, 108.92, 'Xi\'an Economic & Technological Development Zone', HT_IR, model='OSAT')
L(CN_HT, 'Hua Tian', 'Huatian Kunshan (wafer-level: TSV, bumping, WLCSP, fan-out)', 'osat', 'Kunshan', 'CN', 31.39, 120.95, 'Kunshan, Jiangsu', HT_IR, model='OSAT')
L(CN_HT, 'Hua Tian', 'Huatian Nanjing (memory incl. ePoP, RF, MEMS, automotive FCBGA)', 'osat', 'Nanjing', 'CN', 32.00, 118.55, 'Jiangbei New Area (Qiaolin)', HT_IR, model='OSAT')
L(CN_HT, 'Hua Tian', 'Huatian Jiangsu, Nanjing (bumping, WLCSP, fan-out; production from 2024)', 'osat', 'Nanjing', 'CN', 32.02, 118.60, 'Jiangbei New Area', HT_AR25, model='OSAT', year=2024)
L(CN_HT, 'Hua Tian', 'Jiangsu Pangu Semiconductor, Nanjing (fan-out panel-level packaging; in production per the 2025 annual report)', 'osat', 'Nanjing', 'CN', 32.03, 118.62, 'Jiangbei New Area', HT_AR25, model='OSAT')
L(CN_HT, 'Hua Tian', 'Huatian Shaoguan (leadframe packaging)', 'osat', 'Shaoguan', 'CN', 24.81, 113.59, 'Shaoguan, Guangdong', HT_IR, model='OSAT')
L(CN_HT, 'Hua Tian', 'Shanghai Huatian IC (wafer test & final test; from 2024)', 'test', 'Shanghai', 'CN', 31.23, 121.47, 'Shanghai', HT_IR, model='OSAT', year=2024)
L(MY_UN, 'Hua Tian', 'Unisem Ipoh (Simpang Pulai / Pulai Jaya; full turnkey assembly & test, 63 000 sq ft test floor)', 'osat', 'Ipoh', 'MY', 4.55, 101.13, 'Pulai Jaya Industrial Estate', UN_IPOH, model='OSAT')
L(MY_UN, 'Hua Tian', 'Unisem Advanced Technologies (UAT) Ipoh – wafer bumping 100/150/200 mm (22 000 sq ft class 1K; since 2006; same premises as Unisem Ipoh)', 'osat', 'Ipoh', 'MY', 4.55, 101.14, 'Pulai Jaya Industrial Estate', UN_UATCERT, model='OSAT', year=2006)
L(MY_UN, 'Hua Tian', 'Unisem Gopeng (groundbreaking 3/2022; assembly & test volume production increasing per the 3Q 2026 briefing)', 'osat', 'Gopeng', 'MY', 4.47, 101.17, 'Gopeng Industrial Area, Perak', UN_3Q, model='OSAT', year=2026)
L(MY_UN, 'Hua Tian', 'Unisem Chengdu (full turnkey assembly, test & wafer bumping; since 2006)', 'osat', 'Chengdu', 'CN', 30.72, 103.95, 'Chengdu Hi-tech Zone', UN_3Q, model='OSAT', year=2006, abroad=True)
# ---------------- King Yuan Electronics – KYEC (C1-7) ----------------
KY_TRAFFIC = 'https://www.kyec.com.tw/en/About/Traffic'; KY_ABOUT = 'https://www.kyec.com.tw/en/About'
KY_SG = 'https://www.edb.gov.sg/news-and-insights/kyec-opens-singapore-facility-marking-global-expansion'
G['KYEC'] = {'name': 'King Yuan Electronics (KYEC)', 'hq': 'TW', 'hq_a2': 'TW', 'model': 'OSAT', 'src': KY_TRAFFIC, 'year': 2026, 'orgs': ['TW:king-yuan-electronics-co-ltd-kyec'],
    'note': 'Pure-play test house (wafer probing, final test, burn-in, system-level test) – all lines are kind "test"; owner Factories page: Hsinchu head office, Chunan, Tongluo, Toufen 1 & 2, Yangmei 1 & 2, Singapore; '
            'Tongluo Plant 5 (building bought 1H 2026 for AI test, ramp 2027) is not on the owner pages – not counted; US test plant (investment frame up to USD 1.4 bn approved 10 Jul 2026) has no published location – not placed; '
            'King Long Technology Suzhou fully sold (26 % to TFME 13 Feb 2025) – not counted; no WSPM published'}
TW_KY = 'TW:king-yuan-electronics-co-ltd-kyec'; GK = 'GRP:KYEC'
L(TW_KY, 'KYEC', 'Hsinchu factory (head office; test services, test & burn-in equipment development)', 'test', 'Hsinchu', 'TW', 24.80, 120.98, 'Gongdao 5th Road, Hsinchu', KY_TRAFFIC, model='OSAT')
L(TW_KY, 'KYEC', 'Chunan factory (Fab I–V; probing, final test, burn-in, SLT)', 'test', 'Zhunan', 'TW', 24.69, 120.88, 'Zhunan, Miaoli County', KY_TRAFFIC, model='OSAT')
L(TW_KY, 'KYEC', 'Tongluo factory (Fab I–III; AI GPU/ASIC test)', 'test', 'Tongluo', 'TW', 24.49, 120.78, 'Tongluo Science Park, Miaoli County', KY_TRAFFIC, model='OSAT')
L(TW_KY, 'KYEC', 'Toufen factories 1 & 2', 'test', 'Toufen', 'TW', 24.69, 120.91, 'Toufen, Miaoli County', KY_TRAFFIC, model='OSAT')
L(TW_KY, 'KYEC', 'Yangmei factories 1 & 2 (Taoyuan)', 'test', 'Taoyuan', 'TW', 24.92, 121.15, 'Yangmei District', KY_TRAFFIC, model='OSAT')
L(GK, 'KYEC', 'KYEC Singapore (Ang Mo Kio; probing, final test, burn-in, SLT; operations from 5/2026, opened 3 Dec 2026)', 'test', 'Singapore', 'SG', 1.38, 103.85, 'Ang Mo Kio Avenue 5', KY_SG, model='OSAT', year=2026)
# ---------------- ChipMOS Technologies (C1-8) ----------------
CM_Q = 'https://www.chipmos.com/english/about/detail.aspx?AID=9'
G['ChipMOS'] = {'name': 'ChipMOS Technologies', 'hq': 'TW', 'hq_a2': 'TW', 'model': 'OSAT', 'src': CM_Q, 'year': 2026, 'orgs': ['TW:chipmos-technologies-inc'],
    'note': 'Owner quality-system page (IATF 16949 certificates valid to 7 Oct 2029): Hsinchu, Chupei I, Chupei II, Hukou and Tainan plants; all capacity in Taiwan since the remaining 45 % of Unimos Shanghai was sold (5/2024) – not counted; no WSPM published'}
TW_CM = 'TW:chipmos-technologies-inc'
L(TW_CM, 'ChipMOS', 'Hsinchu plant (head office; memory & mixed-signal assembly, wafer sort, final test)', 'osat', 'Hsinchu', 'TW', 24.78, 121.01, 'Hsinchu Science Park', CM_Q, model='OSAT')
L(TW_CM, 'ChipMOS', 'Chupei plants I & II (gold & wafer bumping, wafer sort, assembly & test)', 'osat', 'Zhubei', 'TW', 24.84, 121.01, 'Zhubei, Hsinchu County', CM_Q, model='OSAT')
L(TW_CM, 'ChipMOS', 'Hukou plant (Fab 1 & 2; memory & mixed-signal assembly and test)', 'osat', 'Hukou', 'TW', 24.90, 121.04, 'Hsinchu Industrial Park, Hukou', CM_Q, model='OSAT')
L(TW_CM, 'ChipMOS', 'Tainan plant (display-driver COG/COF, probing, final test, memory assembly & test; third building bought 5/2024)', 'osat', 'Tainan', 'TW', 23.10, 120.27, 'Southern Taiwan Science Park', CM_Q, model='OSAT')
# ---------------- Inari Amertron (C1-10) ----------------
IN_AR25 = 'https://www.inari-amertron.com/wp-content/uploads/2025/10/FY2025-Inari-Annual-Report-2025.pdf'
IN_YSIC = 'https://mida.gov.my/?p=115030'
G['Inari'] = {'name': 'Inari Amertron', 'hq': 'MY', 'hq_a2': 'MY', 'model': 'OSAT', 'src': IN_AR25, 'year': 2025, 'orgs': ['MY:inari-amertron-berhad'],
    'note': 'Annual report FY2025 (23 Oct 2025; the FY2026 report could not be opened): Bayan Lepas plants P1, P3, P5, P8, P13 (340 000 sq ft), P21 (260 000 sq ft), P55 (49 000 sq ft), Batu Kawan P34 (688 000 sq ft, three six-storey buildings), '
            'Clark CK1/CK2/CK2.1, Amertron Technology Kunshan and Yiwu Semiconductor International (YSIC, 54.5 %, consolidated; capacity utilisation described as low); a new facility adjacent to P34 is under construction (function not stated); '
            'group built-up production floor over 2.15 million sq ft; P2/P3 fine-pitch SMT lines are EMS and sit inside the Bayan Lepas record; no WSPM published'}
MY_IN = 'MY:inari-amertron-berhad'; GI = 'GRP:Inari'
L(MY_IN, 'Inari', 'Bayan Lepas plants P1, P3, P5, P8, P13, P21, P55 (RF front-end SiP, optoelectronics, wafer processing, RF test)', 'osat', 'Bayan Lepas', 'MY', 5.29, 100.27, 'Free Industrial Zone Phase 4', IN_AR25, model='OSAT')
L(MY_IN, 'Inari', 'Batu Kawan P34 (688 000 sq ft; completed 2019)', 'osat', 'Batu Kawan', 'MY', 5.23, 100.44, 'Batu Kawan Industrial Park', IN_AR25, model='OSAT', year=2019)
L(MY_IN, 'Inari', 'Batu Kawan new facility adjacent to P34 (under construction per the FY2025 annual report; function not stated)', 'osat', 'Batu Kawan', 'MY', 5.23, 100.45, 'Batu Kawan Industrial Park', IN_AR25, oecd='under construction', model='OSAT')
L(GI, 'Inari', 'Amertron Clark CK1, CK2 and CK2.1 (optical transceivers, SiC packages; CK2.1 completed 2025)', 'osat', 'Clark Freeport Zone', 'PH', 15.19, 120.54, 'Clark Freeport Zone, Pampanga', IN_AR25, model='OSAT')
L(GI, 'Inari', 'Amertron Technology Kunshan (optoelectronic assembly & test; held 54.5 % via YSIC)', 'osat', 'Kunshan', 'CN', 31.37, 120.98, 'Kunshan Comprehensive Bonded Zone', IN_AR25, model='OSAT')
L(GI, 'Inari', 'Yiwu Semiconductor International (YSIC; 54.5 % Inari, joint venture with CFTC; OSAT for the Chinese market, utilisation low)', 'osat', 'Yiwu', 'CN', 29.31, 120.08, 'Yiwu, Zhejiang', IN_YSIC, model='OSAT')
# ---------------- HANA Micron (C1-11) ----------------
HM_BRO = 'https://hanamicron.com/pdf/Brochure_HANA%20Micron_2026.pdf'
HM_SR = 'https://htmicron.com.br/wp-content/uploads/2026/10/260730_HANAMicronSR2026EInteractive.pdf'
G['HANA Micron'] = {'name': 'HANA Micron', 'hq': 'KR', 'hq_a2': 'KR', 'model': 'OSAT', 'src': HM_BRO, 'year': 2026, 'orgs': [],
    'note': 'No radar organisation yet (Korea in data collection) – all lines are group lines; owner brochure 2026 and sustainability report 2026: Asan head-office plant (23 000 m²), HANA WLS Asan (bump & test), HANA Micron Vietnam Bac Ninh (9 000 m²), '
            'HANA Micron VINA Bac Giang (60 000 m²), HT Micron (Porto Alegre area / São Leopoldo); HANA Electronics Manaus assembles memory and SSD modules (board level) – not counted; HANA Materials Cheonan makes parts for equipment – not counted; Pangyo = R&D and sales; no WSPM published'}
GH = 'GRP:HANA Micron'
L(GH, 'HANA Micron', 'Asan plant (head office; flip chip, 2.5D, RDL interposer, laminate & leadframe packages, test; 23 000 m²)', 'osat', 'Asan', 'KR', 36.86, 127.02, 'Eumbong-myeon, Asan', HM_BRO, model='OSAT')
L(GH, 'HANA Micron', 'HANA WLS Asan (wafer bumping, RDL & test)', 'osat', 'Asan', 'KR', 36.86, 127.03, 'Eumbong-myeon, Asan', HM_SR, model='OSAT')
L(GH, 'HANA Micron', 'HANA Micron Vietnam Bac Ninh (FBGA, QFN, SiP, FCCSP; 9 000 m²)', 'osat', 'Bac Ninh', 'VN', 21.21, 105.98, 'Yen Phong Industrial Zone', HM_BRO, model='OSAT')
L(GH, 'HANA Micron', 'HANA Micron VINA Bac Giang (BGA, FCCSP assembly & test, memory modules; 60 000 m²)', 'osat', 'Bac Giang', 'VN', 21.25, 106.10, 'Van Trung Industrial Zone', HM_BRO, model='OSAT')
L(GH, 'HANA Micron', 'HT Micron São Leopoldo (Porto Alegre area; MCP, BGA packaging & test)', 'osat', 'São Leopoldo', 'BR', -29.76, -51.15, 'Rio Grande do Sul', HM_SR, model='OSAT')
# ---------------- Carsem – Malaysian Pacific Industries (C1-12) ----------------
CS_CONTACT = 'https://carsem.com/contact-us/'; CS_SITES = 'https://carsem.com/about-us/manufacturing-sites/'
IFX_TH = 'https://www.infineon.com/press-release/2026/infxx202602-044'
G['Carsem'] = {'name': 'Carsem (Malaysian Pacific Industries)', 'hq': 'MY', 'hq_a2': 'MY', 'model': 'OSAT', 'src': CS_SITES, 'year': 2026, 'orgs': ['MY:malaysian-pacific-industries-berhad-mpi-'],
    'note': 'Owner manufacturing-sites and contact pages (2026): M-Site Ipoh (436 000 sq ft), S-Site Ipoh (640 000 sq ft), Suzhou SZ-Site (600 000 sq ft, 2004), Suxiang CSX-Site (Phase I: 77 000 m² built, 35 000 m² cleanroom; production from 5/2025) and Bangkok CSB-Site (ex-Infineon Nonthaburi, sale closed 4 Feb 2026); '
            'the US$65 m power-module / wide-bandgap capacity added in Ipoh (FY2026) sits inside the Ipoh sites – the owner lists no separate WBG site; Dynacraft Industries (leadframes, Bayan Lepas) = materials, not counted; no WSPM published'}
MY_CS = 'MY:malaysian-pacific-industries-berhad-mpi-'; GC = 'GRP:Carsem'
L(MY_CS, 'Carsem', 'Carsem M-Site Ipoh (assembly; 436 000 sq ft; since 1972)', 'osat', 'Ipoh', 'MY', 4.57, 101.09, 'Jalan Lapangan Terbang', CS_SITES, model='OSAT')
L(MY_CS, 'Carsem', 'Carsem S-Site Ipoh (assembly & final test incl. power / SiC packages; 640 000 sq ft; since 1992)', 'osat', 'Ipoh', 'MY', 4.64, 101.05, 'Taman Meru Industrial Estate, Jelapang', CS_SITES, model='OSAT')
L(GC, 'Carsem', 'Carsem Suzhou SZ-Site (MLP/QFN & laminate assembly and test; 600 000 sq ft; since 7/2004)', 'osat', 'Suzhou', 'CN', 31.33, 120.72, 'Suzhou Industrial Park', CS_SITES, model='OSAT')
L(GC, 'Carsem', 'Carsem Suxiang CSX-Site (Carsem Advanced Technology Suzhou; SOP, QFP, TO, flip chip, IPM, MLP; production from 5/2025)', 'osat', 'Suzhou', 'CN', 31.45, 120.65, 'Caohu, Xiangcheng District', CS_SITES, model='OSAT', year=2025)
L(GC, 'Carsem', 'Carsem Semiconductor (Bangkok) CSB-Site, Pakkred/Nonthaburi (ex-Infineon back-end; memory, MCU, IoT assembly & test; acquired 4 Feb 2026)', 'osat', 'Nonthaburi', 'TH', 13.91, 100.52, 'Pakkred, Nonthaburi', CS_CONTACT, model='OSAT', year=2026)
# ---------------- Infineon: Bangkok/Nonthaburi sale ----------------
G['Infineon']['note'] = (G['Infineon'].get('note') or '') + '; Bangkok/Nonthaburi back-end sold to Malaysian Pacific Industries (Carsem) 4 Feb 2026 (' + IFX_TH + ') – counted under Carsem; Samut Prakan is the new Infineon site'
FL['grp_names'].update({'TFME': 'Tongfu Microelectronics (TFME, TF-AMD)', 'Hua Tian': 'Tianshui Huatian Technology (incl. Unisem)', 'KYEC': 'King Yuan Electronics (KYEC)', 'ChipMOS': 'ChipMOS Technologies',
                        'Inari': 'Inari Amertron', 'HANA Micron': 'HANA Micron', 'Carsem': 'Carsem (Malaysian Pacific Industries)'})
FL['src'].append(['Owner-source research C1-5 to C1-12 (OSAT), 8 Dec 2026 (Capacity.xlsx Sheet19–20: TFME, Hua Tian/Unisem, KYEC, ChipMOS, Inari, HANA Micron, Carsem): owner filings, site registers and dated releases per row, each opened 8 Dec 2026', ''])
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
