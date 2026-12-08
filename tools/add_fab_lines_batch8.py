#!/usr/bin/env python3
"""Batch 8 (8 Dec 2026): section C2 – Chinese owners outside SMIC / Hua Hong / Nexchip / YMTC / CXMT (Capacity.xlsx Sheet21–23): XMC, SiEn,
CanSemi, GTA Semiconductor, Hua Hong Group outside the listed company (HH Fab 6, ICRD), Silan, CR Micro, Sanan (incl. the ST joint venture),
BYD Semiconductor, InnoScience, WingSkySemi (Wingtech's controlling shareholder). Owner filings (SSE/SZSE/cninfo/HKEX), owner site registers and dated
public news only, each opened 8 Dec 2026. Gemini's sheets are the work list, never a source. Not counted (no owner confirmation or minority stake):
SiEn 12-inch line, Silan Jike and Jihong (associates), CR Micro Runxi and Runpeng (associates), CR Micro Dalian and Shenzhen Semico (no owner description),
BYD Changsha / Xi'an / Chengdu / Shaoxing / Yangzhou (entities without a stated production status), Hua Hong Group "Company B" (undisclosed)."""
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
# ---------------- XMC – Wuhan Xinxin (C2-1) ----------------
XMC_ABOUT = 'https://www.xmcwh.com/en/site/about-XMC'
XMC_PROSP = 'https://static.sse.com.cn/stock/disclosure/announcement/c/202509/002044_20250929_SM99.pdf'
G['XMC'] = {'name': 'XMC – Wuhan Xinxin Semiconductor Manufacturing', 'hq': 'CN', 'hq_a2': 'CN', 'model': 'foundry', 'src': XMC_PROSP, 'year': 2025, 'orgs': ['CN:xmc-wuhan-xinxin-semiconductor-manufactu'],
    'note': 'Owner page: two 12-inch fabs in mass production (founded 2006); STAR Market prospectus (9/2025): plants at Gaoxin 4th Road 18 and FAB12B at Gaoxin 4th Road 17, output 605 800 wafers in 2024, utilisation 91.6 %; '
            'Phase III 12-inch line = main use of IPO proceeds (RMB 4.3 bn), described as a future project – planned; YMTC Holding filing (21 Aug 2026) lists XMC as a 29.19 % associate; no WSPM published'}
L('CN:xmc-wuhan-xinxin-semiconductor-manufactu', 'XMC', 'Wuhan 12-inch fabs (two fabs incl. FAB12B; 3D IC, specialty memory, digital & analog)', 'fab', 'Wuhan', 'CN', 30.47, 114.42, 'East Lake High-tech Development Zone', XMC_ABOUT, wafer=300, model='foundry', chip='memory', year=2006)
L('CN:xmc-wuhan-xinxin-semiconductor-manufactu', 'XMC', 'Wuhan 12-inch line Phase III (IPO project, RMB 4.3 bn)', 'fab', 'Wuhan', 'CN', 30.48, 114.43, 'East Lake High-tech Development Zone', XMC_PROSP, oecd='planned', wafer=300, model='foundry', chip='memory')
# ---------------- SiEn (Qingdao) (C2-2) ----------------
SIEN_NEWS = 'https://www.scmp.com/tech/tech-war/article/3143964/smic-founder-timely-comeback-his-new-china-fab-ramps-amid-surging'
G['SiEn'] = {'name': 'SiEn (Qingdao) Integrated Circuits', 'hq': 'CN', 'hq_a2': 'CN', 'model': 'foundry', 'src': SIEN_NEWS, 'year': 2021, 'orgs': [],
    'note': 'Unlisted CIDM foundry controlled by Qingdao state assets (67 %); no owner facility list or annual report is public – 8-inch line production start of 8/2021 from dated press (SCMP, JW Insights); '
            'the 12-inch line (EIA modification approved by the Qingdao authority 3/2024 per the work list) has no owner or dated confirmation of production that could be opened – not counted; photomask line = materials; no WSPM published'}
L('GRP:SiEn', 'SiEn', 'Qingdao West Coast 8-inch line (power & mixed-signal; production from 8/2021)', 'fab', 'Qingdao', 'CN', 35.93, 120.05, 'West Coast New Area (Huangdao)', SIEN_NEWS, wafer=200, model='foundry', chip='analog', year=2021)
# ---------------- CanSemi (Guangzhou) (C2-3) ----------------
CAN_LIST = 'https://static.cninfo.com.cn/finalpage/2026-10-12/1225600521.PDF'
G['CanSemi'] = {'name': 'CanSemi Technology (Guangzhou)', 'hq': 'CN', 'hq_a2': 'CN', 'model': 'foundry', 'src': CAN_LIST, 'year': 2026, 'orgs': ['CN:cansemi-technology-inc'],
    'note': 'ChiNext listing announcement (12 Oct 2026): two 12-inch fabs at Fenghuang 5th Road 28, Huangpu (first factory = Phases I–II, second factory = Phase III, ramping 2023–2025), planned 80 000 WSPM combined; third factory (Phase IV) under construction since 1Q 2026, planned 40 000 WSPM; nodes 180–55 nm, 40/28/22 nm in development; silicon photonics'}
CN_CAN = 'CN:cansemi-technology-inc'
L(CN_CAN, 'CanSemi', 'Guangzhou first factory (Phases I–II; 180–55 nm analog & mixed-signal)', 'fab', 'Guangzhou', 'CN', 23.30, 113.55, 'Sino-Singapore Knowledge City, Huangpu', CAN_LIST, wafer=300, node='180–55 nm', model='foundry', chip='analog')
L(CN_CAN, 'CanSemi', 'Guangzhou second factory (Phase III; production from 2025)', 'fab', 'Guangzhou', 'CN', 23.31, 113.56, 'Huangpu District', CAN_LIST, wafer=300, node='180–55 nm', model='foundry', chip='analog', year=2025)
L(CN_CAN, 'CanSemi', 'Guangzhou third factory (Phase IV; construction from 1Q 2026, 40 000 WSPM planned)', 'fab', 'Guangzhou', 'CN', 23.32, 113.57, 'Huangpu District', CAN_LIST, oecd='under construction', wafer=300, model='foundry', chip='analog')
# ---------------- GTA Semiconductor (C2-4) ----------------
GTA_FABS = 'https://www.gtasemi.com.cn/manufacturing/fab-info'; GTA_OV = 'https://www.gtasemi.com.cn/about-gta/overview'; GTA_EV = 'https://www.gtasemi.com.cn/news/gta-events'
G['GTA'] = {'name': 'GTA Semiconductor (Shanghai)', 'hq': 'CN', 'hq_a2': 'CN', 'model': 'foundry', 'src': GTA_FABS, 'year': 2026, 'orgs': [],
    'note': 'Owner fab register: Xuhui campus (Fab 2, Fab 3; Hongcao Road 385) and Lingang Free-Trade-Zone campus (Fab 5, 6, 7; Yunshui Road 600); overview: about 300 000 WSPM (8-inch equivalent) built and under construction – 6-inch 70 000, 8-inch 120 000, 12-inch 60 000, SiC 10 000 – no split per fab; 12-inch line commissioned 28 Jun 2023; no radar organisation yet'}
L('GRP:GTA', 'GTA', 'Xuhui campus Fab 2 & Fab 3 (6- and 8-inch; PMIC, BCD, IGBT/FRD, TVS, bipolar, MEMS)', 'fab', 'Shanghai', 'CN', 31.17, 121.41, 'Hongcao Road, Xuhui', GTA_FABS, wafer=200, model='foundry', chip='analog')
L('GRP:GTA', 'GTA', 'Lingang campus Fab 5, 6 & 7 (8-inch, 12-inch from 6/2023 and SiC; automotive MCU, FeRAM, IGBT, SiC JBS/MOSFET; expansion within built-plus-under-construction capacity)', 'fab', 'Shanghai', 'CN', 30.90, 121.85, 'Yunshui Road, Lingang Special Area', GTA_EV, wafer=300, model='foundry', chip='analog', year=2023)
# ---------------- Hua Hong Group outside the listed company (C2-5) ----------------
HHG_FABS = 'https://www.huahong.com.cn/?m=channel&id=9'; HHG_MEM = 'https://www.huahong.com.cn/?m=channel&id=62'
HHG_HKEX = 'https://www.hkexnews.hk/listedco/listconews/sehk/2026/0529/2026052902664_c.pdf'; ICRD = 'https://www.icrd.com.cn/serviesDetail.aspx?id=24&tid=11'
G['Huahong Group'] = {'name': 'Shanghai Huahong (Group) – units outside the listed Hua Hong Semiconductor', 'hq': 'CN', 'hq_a2': 'CN', 'model': 'foundry', 'src': HHG_HKEX, 'year': 2026, 'orgs': [],
    'note': 'Hua Hong Semiconductor HKEX filing (29 May 2026): Shanghai Huali Integrated Circuit Manufacturing (HH Fab 6) and an undisclosed "Company B" are wafer foundries controlled by Hua Hong Group outside the listed company (status 31 Dec 2025); '
            'group site: Fab 6 = 12-inch, wafer production from 10/2018 (Shanghai Huali at Liangteng Road 6, Kangqiao); ICRD = open 12-inch R&D pilot line (4 500 m² cleanroom building, copper interconnect) + test labs at Gaosi Road 497; '
            'Company B not counted (no name or site disclosed); Fab 5 (Huali Micro) is in the listed Hua Hong group; no WSPM published'}
L('GRP:Huahong Group', 'Huahong Group', 'HH Fab 6 – Shanghai Huali Integrated Circuit Manufacturing, Kangqiao (12-inch; production from 10/2018; outside the listed company)', 'fab', 'Shanghai', 'CN', 31.11, 121.57, 'Liangteng Road, Kangqiao, Pudong', HHG_FABS, wafer=300, model='foundry', chip='logic', year=2018)
L('GRP:Huahong Group', 'Huahong Group', 'ICRD – Shanghai IC R&D Center, Zhangjiang (open 12-inch process pilot line, test laboratories)', 'research', 'Shanghai', 'CN', 31.20, 121.60, 'Gaosi Road, Zhangjiang', ICRD, wafer=300, model='research')
G['Hua Hong']['note'] = G['Hua Hong']['note'].replace('Huali Fab 6 stayed outside the listed company – not counted', 'Huali Fab 6 stayed outside the listed company – counted under the group "Huahong Group"')
# ---------------- Silan (C2-6) ----------------
SILAN_AR = 'https://static.cninfo.com.cn/finalpage/2026-04-25/1225190078.PDF'
G['Silan'] = {'name': 'Hangzhou Silan Microelectronics', 'hq': 'CN', 'hq_a2': 'CN', 'model': 'IDM', 'src': SILAN_AR, 'year': 2026, 'orgs': ['CN:hangzhou-silan-microelectronics-co-ltd'],
    'note': 'Annual report 2025 (23 Apr 2026): subsidiaries Silan Integrated (5/6-inch, 2.771 million wafers 2025), Silan Jixin (8/12-inch, 819 500 wafers), Silan Minggallium (6-inch SiC 10 000 WSPM + LED chips), Chengdu Silan / Chengdu Jijia (power packaging & test), Meikale (LED packaging); '
            'second 12-inch line (Xiamen Silan Jihua, phase 1 RMB 10 bn, 240 000 wafers/year) under construction; Xiamen Silan Jike (12-inch, 637 400 wafers 2025) is an equity investee and Xiamen Silan Jihong (8-inch SiC, 5 000 WSPM, line connected 4Q 2025) is not in the subsidiary list – both not counted; nominal WSPM not published except SiC'}
CN_SI = 'CN:hangzhou-silan-microelectronics-co-ltd'
L(CN_SI, 'Silan', 'Hangzhou Silan Integrated Circuit (5- and 6-inch; analog ICs, power & discrete devices)', 'fab', 'Hangzhou', 'CN', 30.30, 120.35, 'Hangzhou Economic & Technological Development Zone', SILAN_AR, wafer=150, model='IDM', chip='analog')
L(CN_SI, 'Silan', 'Hangzhou Silan Jixin Microelectronics (8- and 12-inch; MEMS, MOSFET, IGBT, ICs)', 'fab', 'Hangzhou', 'CN', 30.31, 120.36, 'Hangzhou Economic & Technological Development Zone', SILAN_AR, wafer=300, model='IDM', chip='analog')
L(CN_SI, 'Silan', 'Xiamen Silan Minggallium (6-inch SiC MOSFET 10 000 WSPM + LED chips)', 'fab', 'Xiamen', 'CN', 24.49, 118.03, 'Haicang District', SILAN_AR, wafer=150, model='IDM', chip='analog')
L(CN_SI, 'Silan', 'Xiamen Silan Jihua 12-inch high-end analog line (phase 1, 240 000 wafers/year; construction from 2026)', 'fab', 'Xiamen', 'CN', 24.50, 118.04, 'Haicang District', SILAN_AR, oecd='under construction', wafer=300, model='IDM', chip='analog')
L(CN_SI, 'Silan', 'Chengdu Silan Semiconductor Manufacturing / Chengdu Jijia (power module & discrete packaging and test)', 'osat', 'Chengdu', 'CN', 30.72, 103.95, 'Chengdu', SILAN_AR, model='IDM')
L(CN_SI, 'Silan', 'Hangzhou Meikale Optoelectronics (LED packaging incl. flip-chip LED)', 'osat', 'Hangzhou', 'CN', 30.29, 120.34, 'Hangzhou', SILAN_AR, model='IDM')
# ---------------- CR Micro (C2-7) ----------------
CRM_H1 = 'https://static.cninfo.com.cn/finalpage/2026-08-25/1225497330.PDF'; CRM_AR = 'https://static.cninfo.com.cn/finalpage/2026-04-25/1225190439.PDF'
G['CR Micro'] = {'name': 'China Resources Microelectronics (CR Micro)', 'hq': 'CN', 'hq_a2': 'CN', 'model': 'IDM', 'src': CRM_H1, 'year': 2026, 'orgs': ['CN:china-resources-microelectronics-limited'],
    'note': 'Half-year report 2026: group capacity about 230 000 WSPM 6-inch and 140 000 WSPM 8-inch (no split between Wuxi and Chongqing); subsidiaries Wuxi CR Huajing / CSMC Shanghua (wafer manufacturing), CR Micro Chongqing (discrete devices), Wuxi AnSheng (packaging & test), Run\'an Chongqing (advanced power packaging base, IPM modules), Silicon-Pan Chongqing (packaging & test), Jiequn Dongguan (controlled); '
            'Runxi Chongqing (12-inch, about 30 000 WSPM) and Runpeng Shenzhen (12-inch, ramping) are equity-accounted associates – not counted; Runxin Dalian and Semico Shenzhen appear only in tax lists without a plant description – not counted; Wuxi CR Micro Mask = photomasks'}
CN_CR = 'CN:china-resources-microelectronics-limited'
L(CN_CR, 'CR Micro', 'Wuxi wafer fabs (CSMC Shanghua & CR Huajing; 6- and 8-inch power, BCD, MEMS, SiC – part of 230 000 WSPM 6-inch and 140 000 WSPM 8-inch group capacity)', 'fab', 'Wuxi', 'CN', 31.52, 120.40, 'Wuxi High-tech Zone', CRM_H1, wafer=200, model='IDM', chip='analog')
L(CN_CR, 'CR Micro', 'CR Micro Chongqing wafer fab (discrete power devices)', 'fab', 'Chongqing', 'CN', 29.60, 106.33, 'Xiyong Microelectronics Park', CRM_AR, model='IDM', chip='analog')
L(CN_CR, 'CR Micro', 'Wuxi CR AnSheng Technology (packaging & test)', 'osat', 'Wuxi', 'CN', 31.53, 120.41, 'Wuxi High-tech Zone', CRM_H1, model='IDM')
L(CN_CR, 'CR Micro', 'Chongqing Run\'an advanced power packaging & test base (IPM and automotive IGBT modules)', 'osat', 'Chongqing', 'CN', 29.61, 106.34, 'Xiyong Microelectronics Park', CRM_AR, model='IDM')
L(CN_CR, 'CR Micro', 'Silicon-Pan Microelectronics Chongqing (panel-level packaging & test subsidiary)', 'osat', 'Chongqing', 'CN', 29.62, 106.35, 'Chongqing', CRM_AR, model='IDM')
L(CN_CR, 'CR Micro', 'Jiequn Electronics Dongguan (packaging & test, controlled)', 'osat', 'Dongguan', 'CN', 23.02, 113.75, 'Dongguan', CRM_AR, model='IDM')
# ---------------- Sanan Optoelectronics (C2-8) ----------------
SANAN_H1 = 'https://static.cninfo.com.cn/finalpage/2026-08-26/1225501696.PDF'
G['Sanan'] = {'name': 'Sanan Optoelectronics (incl. Hunan Sanan and the Sanan–ST joint venture)', 'hq': 'CN', 'hq_a2': 'CN', 'model': 'IDM', 'src': SANAN_H1, 'year': 2026, 'orgs': ['CN:sanan-optoelectronics-co-ltd-hunan-sanan'],
    'note': 'Half-year report 2026 (24 Aug 2026): Hunan Sanan Changsha 6-inch SiC 16 000 WSPM, 8-inch SiC 1 000 WSPM, GaN-on-Si 2 000 WSPM; An Yi Fa Chongqing = joint venture of Hunan Sanan (51 %) with STMicroelectronics (49 %), 8-inch SiC epitaxy & chips 104 000 wafers/year today, 480 000 planned, 4 products qualified; '
            'Chongqing Sanan = wholly owned 8-inch SiC substrate plant (60 000/year, expanding to 480 000); GaAs RF foundry 18 000 WSPM and optical chips 2 750 WSPM (Quanzhou Sanan Optical Communication) stated company-wide; Hubei Ezhou LED chips 150 000 WSPM with the Mini/Micro-LED project due 6/2028; LED chip subsidiaries Xiamen, Anhui (Wuhu), Tianjin, Quanzhou reported with revenues; Wuhu Anrui (automotive lamps) not counted; the ST group note refers here'}
CN_SA = 'CN:sanan-optoelectronics-co-ltd-hunan-sanan'
L(CN_SA, 'Sanan', 'Hunan Sanan Changsha SiC & GaN-on-Si fab (6-inch SiC 16 000 WSPM, 8-inch SiC 1 000 WSPM, GaN-on-Si 2 000 WSPM)', 'fab', 'Changsha', 'CN', 28.22, 112.87, 'Changsha High-tech Zone', SANAN_H1, wafer=150, model='IDM', chip='analog')
L(CN_SA, 'Sanan', 'An Yi Fa Semiconductor Chongqing – Sanan 51 % / ST 49 % (8-inch SiC epitaxy & chips; 104 000 wafers/year, 480 000 planned; products in customer qualification)', 'fab', 'Chongqing', 'CN', 29.72, 106.63, 'Liangjiang New Area', SANAN_H1, wafer=200, model='IDM', chip='analog')
L(CN_SA, 'Sanan', 'Chongqing Sanan Semiconductor – 8-inch SiC substrates (60 000/year, expanding to 480 000)', 'wafer', 'Chongqing', 'CN', 29.73, 106.64, 'Liangjiang New Area', SANAN_H1, wafer=200, model='IDM')
L(CN_SA, 'Sanan', 'Xiamen Sanan Integrated Circuit (GaAs RF foundry & filters; company-wide GaAs RF capacity 18 000 WSPM)', 'fab', 'Xiamen', 'CN', 24.62, 118.25, 'Xiang\'an District', SANAN_H1, model='IDM', chip='analog')
L(CN_SA, 'Sanan', 'Quanzhou Sanan (GaAs/GaN LED and Mini/Micro-LED chips, LED packaging; optical chips 2 750 WSPM via Quanzhou Sanan Optical Communication)', 'fab', 'Quanzhou', 'CN', 24.96, 118.39, 'Nan\'an, Quanzhou', SANAN_H1, model='IDM', chip='others')
L(CN_SA, 'Sanan', 'Hubei Sanan Ezhou (Mini/Micro-LED chips, 150 000 WSPM; project completion due 6/2028)', 'fab', 'Ezhou', 'CN', 30.49, 114.73, 'Gedian Development Zone, Ezhou', SANAN_H1, model='IDM', chip='others')
L(CN_SA, 'Sanan', 'Xiamen Sanan Optoelectronics (LED epitaxy & chips)', 'fab', 'Xiamen', 'CN', 24.60, 118.20, 'Xiamen', SANAN_H1, model='IDM', chip='others')
L(CN_SA, 'Sanan', 'Anhui Sanan Wuhu (LED epitaxy & chips)', 'fab', 'Wuhu', 'CN', 31.35, 118.43, 'Wuhu, Anhui', SANAN_H1, model='IDM', chip='others')
L(CN_SA, 'Sanan', 'Tianjin Sanan Optoelectronics (LED epitaxy & chips)', 'fab', 'Tianjin', 'CN', 39.08, 117.20, 'Tianjin', SANAN_H1, model='IDM', chip='others')
G['ST']['note'] = G['ST']['note'].replace('not counted as an ST line', 'not counted as an ST line – counted under Sanan')
# ---------------- BYD Semiconductor (C2-9) ----------------
BYD_LIST = 'https://static.cninfo.com.cn/finalpage/2026-08-28/1225533293.PDF'; BYD_REPLY = 'https://pdf.dfcfw.com/pdf/H2_AN202204291562313513_1.pdf'
BYD_H1 = 'https://static.cninfo.com.cn/finalpage/2025-08-30/1224626653.PDF'
G['BYD Semiconductor'] = {'name': 'BYD Semiconductor', 'hq': 'CN', 'hq_a2': 'CN', 'model': 'IDM', 'src': BYD_LIST, 'year': 2026, 'orgs': ['CN:byd-semiconductor-co-ltd'],
    'note': 'Not separately listed – BYD\'s reports give no per-plant capacity. IPO reply letter (4/2022): Ningbo wafers for the IGBT business; Jinan 8-inch power fab ramp to 30 000 WSPM by 3/2023; BYD half-year report 2025 lists Jinan BYD Semiconductor among environmental-disclosure plants; '
            'BYD guarantee notice (28 Aug 2026) lists Ningbo, Changsha, Shaoxing, Chengdu and Yangzhou BYD Semiconductor as wholly owned entities without business or status – Changsha and Xi\'an were "not yet producing" in the 2022 prospectus and no later owner statement was opened, Chengdu (12-inch) and Shaoxing appear only in third-party registers – not counted; Huizhou = LED lighting & modules, not counted'}
CN_BYD = 'CN:byd-semiconductor-co-ltd'
L(CN_BYD, 'BYD Semiconductor', 'Ningbo BYD Semiconductor wafer fab (IGBT and SiC power wafers)', 'fab', 'Ningbo', 'CN', 29.88, 121.62, 'Ningbo', BYD_REPLY, model='IDM', chip='analog')
L(CN_BYD, 'BYD Semiconductor', 'Jinan BYD Semiconductor 8-inch power fab (30 000 WSPM at full capacity from 3/2023 per the owner\'s IPO reply)', 'fab', 'Jinan', 'CN', 36.68, 117.13, 'Jinan High-tech Zone', BYD_H1, wafer=200, model='IDM', chip='analog', year=2022)
# ---------------- InnoScience (C2-10) ----------------
INNO_AR = 'https://www.hkexnews.hk/listedco/listconews/sehk/2026/0430/2026043003656.pdf'; INNO_IR = 'https://www.hkexnews.hk/listedco/listconews/sehk/2025/0912/2025091200353.pdf'
G['InnoScience'] = {'name': 'InnoScience (Suzhou) Technology', 'hq': 'CN', 'hq_a2': 'CN', 'model': 'IDM', 'src': INNO_AR, 'year': 2026, 'orgs': ['CN:innoscience-suzhou-technology-holding-co'],
    'note': 'Annual report 2025 (HKEX, 4/2026): 8-inch GaN-on-Si IDM, group capacity 20 000 WSPM at end-2025 (13 000 at 30 Jun 2025), yield over 95 %; interim report 2025: two chip manufacturing factories in Suzhou and Zhuhai, use-of-proceeds target 70 000 WSPM by end-2029; no split per site'}
CN_IN = 'CN:innoscience-suzhou-technology-holding-co'
L(CN_IN, 'InnoScience', 'Suzhou Wujiang 8-inch GaN-on-Si fab (head office; part of 20 000 WSPM group capacity)', 'fab', 'Suzhou', 'CN', 31.00, 120.80, 'Lili Town, Wujiang District', INNO_AR, wafer=200, model='IDM', chip='analog')
L(CN_IN, 'InnoScience', 'Zhuhai 8-inch GaN-on-Si fab (Inno Zhuhai; part of 20 000 WSPM group capacity)', 'fab', 'Zhuhai', 'CN', 22.36, 113.58, 'Tangjiawan, Gaoxin District', INNO_IR, wafer=200, model='IDM', chip='analog')
# ---------------- WingSkySemi – Wingtech's controlling shareholder (C2-11) ----------------
WT_SSE = 'https://static.cninfo.com.cn/finalpage/2025-07-10/1224119487.PDF'
G['WingSkySemi'] = {'name': 'Shanghai WingSkySemi (Wingtech controlling shareholder)', 'hq': 'CN', 'hq_a2': 'CN', 'model': 'foundry', 'src': WT_SSE, 'year': 2025, 'orgs': [],
    'note': 'Wingtech reply to the SSE (10 Jul 2025): the listed company has no wafer line in China; its controlling shareholder built WingSkySemi (Dingtai Jiangxin), a 12-inch automotive-grade wafer fab in Shanghai Lingang – capacity above 20 000 WSPM in 4Q 2024, 291 000 wafers capacity and 180 150 output in 2024; '
            'Nexperia\'s Dongguan back-end stays under the Nexperia group record with the owner note; no radar organisation for WingSkySemi'}
L('GRP:WingSkySemi', 'WingSkySemi', 'Shanghai Lingang 12-inch automotive power wafer fab (above 20 000 WSPM in 4Q 2024; owned by Wingtech\'s controlling shareholder)', 'fab', 'Shanghai', 'CN', 30.89, 121.88, 'Lingang Special Area', WT_SSE, wafer=300, model='foundry', chip='analog', year=2023)
FL['grp_names'].update({'XMC': 'XMC – Wuhan Xinxin', 'SiEn': 'SiEn (Qingdao)', 'CanSemi': 'CanSemi (Guangzhou)', 'GTA': 'GTA Semiconductor', 'Huahong Group': 'Huahong Group (outside the listed company)', 'Silan': 'Silan Microelectronics',
                        'CR Micro': 'CR Micro', 'Sanan': 'Sanan Optoelectronics', 'BYD Semiconductor': 'BYD Semiconductor', 'InnoScience': 'InnoScience', 'WingSkySemi': 'WingSkySemi (Wingtech shareholder)'})
FL['src'].append(['Owner-source research C2-1 to C2-11 (China outside SMIC / Hua Hong / Nexchip / YMTC / CXMT), 8 Dec 2026 (Capacity.xlsx Sheet21–23): owner filings on SSE/SZSE/cninfo/HKEX, owner site registers and dated public news per row, each opened 8 Dec 2026', ''])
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
