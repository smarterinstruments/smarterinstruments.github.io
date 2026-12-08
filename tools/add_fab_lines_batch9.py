#!/usr/bin/env python3
"""Batch 9 (8 Dec 2026): section C3 – Japan, second row (Capacity.xlsx Sheet24–25): Fuji Electric, DENSO, Sanken Electric, Shindengen,
Nisshinbo Micro Devices, Seiko Epson, Murata (SAW filters, MEMS, silicon capacitors) and the former Sharp Fukuyama fab (Foxconn Fukuyama
Technologies since 29 Sep 2025). Owner strategy decks, certification registers, site lists, integrated reports and owner PR channels, each
opened 8 Dec 2026; DENSO Iwate's wafer-fab role from the owner's 2017 release and the 2012 transfer news. Not counted: DENSO's co-invested
USJC line (UMC record) and JASM stake (TSMC record), Coherent SiC LLC stake (materials), Sanken's Polar (section C4) and Allegro (associate),
Shindengen India plan (no location), Epson Fujimi (design centre), Sharp Semiconductor Indonesia (not confirmed in opened sources), United Fuji
Semiconductors (no location in owner sources), Murata's ceramic plants."""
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
# ---------------- Fuji Electric (C3-1) ----------------
FE_STRAT = 'https://www.fujielectric.com/common-resource-gl/ir/data/20260527_4a.pdf'
FE_Q = 'https://www.fujielectric.com/products/semiconductors_devices/semiconductor/product_series/qeg_quality.html'
FE_CO = 'https://www.fujielectric.com/about/company/detail/index.html'
G['Fuji Electric'] = {'name': 'Fuji Electric (semiconductors)', 'hq': 'JP', 'hq_a2': 'JP', 'model': 'IDM', 'src': FE_STRAT, 'year': 2026,
    'orgs': ['JP:fuji-electric-co-ltd-semiconductors', 'MY:fuji-electric-malaysia-sdn-bhd-kulim'],
    'note': 'Semiconductor business strategy FY2026 (27 May 2026) + quality register: front-end Matsumoto (8-inch Si; 6-inch SiC from 3Q FY2026, 8-inch SiC in preparation, small-diameter Si line being downsized), Yamanashi (8-inch Si, 8th-gen IGBT from 2Q FY2026), Tsugaru Semiconductor Goshogawara (SiC devices, capacity 2.5× in FY2025), Malaysia Kulim (8-inch; small-diameter line closed FY2025); '
            'back-end Fuji Electric Power Semiconductor Omachi, Iiyama, Hokuriku, plus Kulim, Philippines Canlubang and Shenzhen; United Fuji Semiconductors (certified, location not given by the owner) not placed; no WSPM published'}
JP_FE = 'JP:fuji-electric-co-ltd-semiconductors'; MY_FE = 'MY:fuji-electric-malaysia-sdn-bhd-kulim'; GF = 'GRP:Fuji Electric'
L(JP_FE, 'Fuji Electric', 'Matsumoto Factory (mother fab; 8-inch Si IGBT, 6-inch SiC from 3Q FY2026, 8-inch SiC line in preparation)', 'fab', 'Matsumoto', 'JP', 36.24, 137.97, 'Matsumoto, Nagano', FE_STRAT, wafer=200, model='IDM', chip='analog')
L(JP_FE, 'Fuji Electric', 'Yamanashi Factory (8-inch Si; industrial and 8th-generation IGBT chips)', 'fab', 'Yamanashi (prefecture)', 'JP', 35.61, 138.47, 'Yamanashi Prefecture', FE_STRAT, wafer=200, model='IDM', chip='analog')
L(JP_FE, 'Fuji Electric', 'Fuji Electric Tsugaru Semiconductor, Goshogawara (SiC device fab; capacity 2.5× in FY2025)', 'fab', 'Goshogawara', 'JP', 40.81, 140.44, 'Goshogawara, Aomori', FE_STRAT, model='IDM', chip='analog')
L(MY_FE, 'Fuji Electric', 'Fuji Electric (Malaysia) Kulim front-end (8-inch Si; small-diameter line closed FY2025)', 'fab', 'Kulim', 'MY', 5.39, 100.55, 'Kulim Hi-Tech Park', FE_STRAT, wafer=200, model='IDM', chip='analog')
L(JP_FE, 'Fuji Electric', 'Fuji Electric Power Semiconductor Omachi Factory (mother base for power modules; SiC and 8th-gen IGBT modules from 3Q FY2026)', 'osat', 'Omachi', 'JP', 36.50, 137.86, 'Omachi, Nagano', FE_Q, model='IDM')
L(JP_FE, 'Fuji Electric', 'Fuji Electric Power Semiconductor Iiyama Factory (power module assembly & test)', 'osat', 'Iiyama', 'JP', 36.85, 138.37, 'Iiyama, Nagano', FE_Q, model='IDM')
L(JP_FE, 'Fuji Electric', 'Fuji Electric Power Semiconductor Hokuriku Factory (power module assembly & test)', 'osat', 'Toyama (prefecture)', 'JP', 36.70, 137.21, 'Toyama Prefecture', FE_Q, model='IDM')
L(MY_FE, 'Fuji Electric', 'Fuji Electric (Malaysia) Kulim back-end (discrete devices and air-conditioner modules)', 'osat', 'Kulim', 'MY', 5.40, 100.56, 'Kulim Hi-Tech Park', FE_STRAT, model='IDM')
L(GF, 'Fuji Electric', 'Fuji Electric Philippines, Canlubang (industrial IGBT modules for the US and Europe)', 'osat', 'Calamba', 'PH', 14.19, 121.11, 'Carmelray Industrial Park I, Canlubang, Laguna', FE_CO, model='IDM')
L(GF, 'Fuji Electric', 'Fuji Electric (Shenzhen) (industrial IGBT modules for China; 7th-gen capacity +30 % in FY2026)', 'osat', 'Shenzhen', 'CN', 22.54, 114.06, 'Shenzhen, Guangdong', FE_STRAT, model='IDM')
# ---------------- DENSO (C3-2) ----------------
DN_JP = 'https://www.denso.com/global/en/corporate-info/global-network/japan/'
DN_IWATE = 'https://www.denso-am.eu/news/may-2017-newsletter-denso-to-increase-semiconductor-manufacturing-capacity-at-iwate-plant'
G['DENSO'] = {'name': 'DENSO (semiconductor plants)', 'hq': 'JP', 'hq_a2': 'JP', 'model': 'IDM', 'src': DN_JP, 'year': 2026, 'orgs': ['JP:denso-corporation-semiconductor-kota-fab'],
    'note': 'Owner Japan network list: Kota Plant (semiconductor wafers, ICs, electronic control components), Hirose Plant (power semiconductors, inverters, ECUs), DENSO Iwate Kanegasaki (automotive semiconductors; ex-Fujitsu wafer fab taken over 1 Oct 2012, wafers per the owner\'s 2017 release), DENSO Hokkaido Chitose (semiconductor sensors – process stage not stated by the owner); '
            'co-invested IGBT line at USJC Fab 12M (10 000 WSPM target) is counted under UMC, the JASM stake under TSMC, the Coherent Silicon Carbide LLC stake (12.5 %, 10/2023) is materials – none counted here; no WSPM published'}
JP_DN = 'JP:denso-corporation-semiconductor-kota-fab'
L(JP_DN, 'DENSO', 'Kota Plant (semiconductor wafers, ICs and electronic control components; since 1987)', 'fab', 'Kota', 'JP', 34.87, 137.17, 'Kota-cho, Nukata-gun, Aichi', DN_JP, model='IDM', chip='analog', year=1987)
L(JP_DN, 'DENSO', 'Hirose Plant, Toyota (power semiconductors incl. SiC, inverters, ECUs)', 'fab', 'Toyota', 'JP', 35.08, 137.19, 'Nishihirose-cho, Toyota, Aichi', DN_JP, model='IDM', chip='analog')
L(JP_DN, 'DENSO', 'DENSO Iwate, Kanegasaki (semiconductor wafers and sensors; ex-Fujitsu fab since 10/2012)', 'fab', 'Kanegasaki', 'JP', 39.19, 141.12, 'Kanegasaki-cho, Iwate', DN_IWATE, model='IDM', chip='analog', year=2012)
L(JP_DN, 'DENSO', 'DENSO Hokkaido, Chitose (automotive semiconductor sensors and electronic components; stage not stated by the owner)', 'osat', 'Chitose', 'JP', 42.82, 141.65, 'Chitose, Hokkaido', DN_JP, model='IDM')
# ---------------- Sanken Electric (C3-3) ----------------
SK_PROF = 'https://www.sanken-ele.co.jp/corp/en/pdf/sankenprofile2026en.pdf'
G['Sanken'] = {'name': 'Sanken Electric', 'hq': 'JP', 'hq_a2': 'JP', 'model': 'IDM', 'src': SK_PROF, 'year': 2026, 'orgs': ['JP:sanken-electric-co-ltd-power-modules-all'],
    'note': 'Corporate profile 6/2026: Yamagata Sanken Higashine = front-end chip manufacturing, Fukushima Sanken Nihonmatsu = chip inspection (front-end/back-end link) + LEDs, Ishikawa Sanken Shika = main assembly base, Niigata Sanken Ojiya = new plant 5/2023 for EV power modules, Dalian Sanken = main overseas assembly; '
            'Polar Semiconductor deconsolidated 9/2024 (own record in section C4), Allegro MicroSystems an equity-method affiliate since 7/2024 – not counted; no wafer sizes or WSPM published'}
JP_SK = 'JP:sanken-electric-co-ltd-power-modules-all'
L(JP_SK, 'Sanken', 'Yamagata Sanken, Higashine (front-end chip manufacturing: ICs, transistors, diodes)', 'fab', 'Higashine', 'JP', 38.43, 140.39, 'Higashine, Yamagata', SK_PROF, model='IDM', chip='analog')
L(JP_SK, 'Sanken', 'Fukushima Sanken, Nihonmatsu (chip inspection between front-end and back-end; LEDs)', 'test', 'Nihonmatsu', 'JP', 37.58, 140.43, 'Nihonmatsu, Fukushima', SK_PROF, model='IDM')
L(JP_SK, 'Sanken', 'Ishikawa Sanken, Shika (main assembly base; earthquake-damaged Shika plant closure and line transfers completed 3/2026)', 'osat', 'Shika', 'JP', 37.00, 136.78, 'Shikamachi, Hakui-gun, Ishikawa', SK_PROF, model='IDM')
L(JP_SK, 'Sanken', 'Niigata Sanken, Ojiya (EV power module assembly; new plant 5/2023)', 'osat', 'Ojiya', 'JP', 37.31, 138.80, 'Ojiya, Niigata', SK_PROF, model='IDM', year=2023)
L('GRP:Sanken', 'Sanken', 'Dalian Sanken Electric (assembly; white-goods and automotive ICs)', 'osat', 'Dalian', 'CN', 38.91, 121.60, 'Dalian, Liaoning', SK_PROF, model='IDM')
# ---------------- Shindengen (C3-4) ----------------
SD_PROD = 'https://www.shindengen.com/company/production/'; SD_IR = 'https://www.shindengen.com/csr/report/files/docs/2026IntegratedReport_EN.pdf'
G['Shindengen'] = {'name': 'Shindengen Electric Manufacturing', 'hq': 'JP', 'hq_a2': 'JP', 'model': 'IDM', 'src': SD_PROD, 'year': 2026, 'orgs': [],
    'note': 'Owner production-bases page: semiconductor bases Akita Shindengen Yurihonjo (front-end at Asuka Plant), Higashine Shindengen (MOSFETs, ICs, power modules), Lumphun Shindengen (power modules since 2018), Shindengen Philippines Calamba (diode back-end); integrated report 2026: Tsukuba Factory closes by 6/2027 with its 8-inch-compatible equipment moving to Higashine, Kyocera power-device business acquired 1/2026 (Hadano Shindengen with its subsidiary Kaohsiung Shindengen Electronics), part of module back-end to be moved to India (no site – not placed); '
            'power-supply and ECU plants (Okabe, Three E, Indonesia, Vietnam, Thailand, India, Guangzhou) are not semiconductor plants; no radar organisation yet; no WSPM published'}
GS = 'GRP:Shindengen'
L(GS, 'Shindengen', 'Akita Shindengen, Yurihonjo (Oora & Asuka plants; 8-inch-compatible chip line + assembly; since 1970)', 'fab', 'Yurihonjo', 'JP', 39.39, 140.05, 'Yurihonjo, Akita', SD_PROD, wafer=200, model='IDM', chip='analog', year=1970)
L(GS, 'Shindengen', 'Higashine Shindengen (8-inch-compatible chip line + MOSFET, IC and power module assembly; receives Tsukuba equipment by 6/2027)', 'fab', 'Higashine', 'JP', 38.43, 140.40, 'Higashine, Yamagata', SD_IR, wafer=200, model='IDM', chip='analog', year=1981)
L(GS, 'Shindengen', 'Tsukuba Factory (8-inch-compatible chip line; closure scheduled by 6/2027)', 'fab', 'Tsukuba', 'JP', 36.08, 140.08, 'Tsukuba, Ibaraki', SD_IR, wafer=200, model='IDM', chip='analog')
L(GS, 'Shindengen', 'Hadano Shindengen (ex-Kyocera power device business; IGBT modules, stacks; acquired 1/2026)', 'osat', 'Hadano', 'JP', 35.37, 139.22, 'Hadano, Kanagawa', SD_IR, model='IDM', year=2026)
L(GS, 'Shindengen', 'Kaohsiung Shindengen Electronics (subsidiary of Hadano Shindengen; discrete devices and diode modules)', 'osat', 'Kaohsiung', 'TW', 22.63, 120.30, 'Kaohsiung', SD_IR, model='IDM', year=2026)
L(GS, 'Shindengen', 'Lumphun Shindengen (semiconductor assembly; power modules since 2018)', 'osat', 'Lamphun', 'TH', 18.58, 99.01, 'Northern Region Industrial Estate, Lamphun', SD_PROD, model='IDM')
L(GS, 'Shindengen', 'Shindengen Philippines, Calamba (diode back-end)', 'osat', 'Calamba', 'PH', 14.21, 121.16, 'Carmelray Industrial Park 1, Laguna', SD_PROD, model='IDM')
# ---------------- Nisshinbo Micro Devices (C3-5) ----------------
NM_COT = 'https://www.nisshinbo-microdevices.co.jp/en/products/foundry-service/cot/'; NM_OFF = 'https://www.nisshinbo-microdevices.co.jp/en/about/office/'
G['Nisshinbo Micro Devices'] = {'name': 'Nisshinbo Micro Devices', 'hq': 'JP', 'hq_a2': 'JP', 'model': 'IDM', 'src': NM_COT, 'year': 2026, 'orgs': [],
    'note': 'Owner foundry page: Kawagoe (5-inch Si, 4-inch GaAs, 4-inch SAW), Yashiro (6- and 8-inch, down to 0.18 µm), Fukuoka (5- and 6-inch); assembly at Nisshinbo Micro Devices AT (Saga) and Nisshinbo Micro Devices (Thailand) Lamphun; addresses from the owner office list; no radar organisation yet; no WSPM published'}
GN = 'GRP:Nisshinbo Micro Devices'
L(GN, 'Nisshinbo Micro Devices', 'Kawagoe Plant, Fujimino (5-inch Si analog/RF/sensors, 4-inch GaAs, 4-inch SAW)', 'fab', 'Fujimino', 'JP', 35.88, 139.52, 'Fujimino, Saitama', NM_COT, wafer=125, model='IDM', chip='analog')
L(GN, 'Nisshinbo Micro Devices', 'Yashiro Plant, Kato (6- and 8-inch; power ICs, image sensors, 0.18 µm and above)', 'fab', 'Kato', 'JP', 34.92, 134.97, 'Kato, Hyogo', NM_COT, wafer=200, model='IDM', chip='analog')
L(GN, 'Nisshinbo Micro Devices', 'Nisshinbo Micro Devices Fukuoka (5- and 6-inch; analog, power, protection devices, sensors)', 'fab', 'Fukuoka', 'JP', 33.58, 130.30, 'Nishi-ku, Fukuoka', NM_COT, wafer=150, model='IDM', chip='analog')
L(GN, 'Nisshinbo Micro Devices', 'Nisshinbo Micro Devices AT, Yoshinogari (assembly & test: SOP, QFP, LQFP, ESON/EQFN)', 'osat', 'Yoshinogari', 'JP', 33.32, 130.40, 'Kanzaki-gun, Saga', NM_OFF, model='IDM')
L(GN, 'Nisshinbo Micro Devices', 'Nisshinbo Micro Devices (Thailand), Lamphun (assembly & test: DIP, SSOP, SOT-23, TO-252, microwave)', 'osat', 'Lamphun', 'TH', 18.58, 99.00, 'Lamphun', NM_OFF, model='IDM')
# ---------------- Seiko Epson (C3-6) ----------------
EP_FAQ = 'https://global.epson.com/products_and_drivers/semicon/information/silicon_foundry_faq.html'; EP_NET = 'https://global.epson.com/products_and_drivers/semicon/information/network.html'
G['Seiko Epson'] = {'name': 'Seiko Epson (semiconductor operations)', 'hq': 'JP', 'hq_a2': 'JP', 'model': 'IDM', 'src': EP_FAQ, 'year': 2026, 'orgs': [],
    'note': 'Owner Silicon Foundry FAQ: 6-inch and 8-inch fabs in Sakata (Tohoku Epson) with about 24 000 and 25 000 wafers per month, WLCSP at Suwa Minami (Nagano); semiconductor network page: Fujimi = design centre (not counted), Singapore Epson Industrial = manufacturing plant; Chitose plant is not in the semiconductor network (part leased to Rapidus); no radar organisation yet'}
GE = 'GRP:Seiko Epson'
L(GE, 'Seiko Epson', 'Tohoku Epson Sakata 6-inch line (about 24 000 WSPM; low-power MOS, HV MOSFET/JFET, SOI, Si-MEMS)', 'fab', 'Sakata', 'JP', 38.91, 139.84, 'Jurizuka, Sakata, Yamagata', EP_FAQ, wafer=150, model='IDM', chip='analog')
L(GE, 'Seiko Epson', 'Tohoku Epson Sakata 8-inch line (about 25 000 WSPM; driver ICs, MCUs, analog, NV memory, power diodes/IGBT)', 'fab', 'Sakata', 'JP', 38.92, 139.85, 'Jurizuka, Sakata, Yamagata', EP_FAQ, wafer=200, model='IDM', chip='analog')
L(GE, 'Seiko Epson', 'Suwa Minami Plant, Fujimi (WLCSP wafer-level packaging)', 'osat', 'Fujimi', 'JP', 35.91, 138.24, 'Fujimi-machi, Suwa-gun, Nagano', EP_NET, model='IDM')
L(GE, 'Seiko Epson', 'Singapore Epson Industrial (semiconductor back-end manufacturing plant)', 'osat', 'Singapore', 'SG', 1.35, 103.82, 'Singapore', EP_NET, model='IDM')
# ---------------- Murata (C3-7) ----------------
MU_LOC = 'https://www.murata.com/support/contactinformation?main=%7BD12D74D7-6D19-4E64-98DD-36E299B2A30B%7D&sub=%7B38AED114-1953-4A5C-9DC8-E1B37D8B3CFF%7D'
MU_SAW = 'https://note.com/murata_pr/n/na899bd83c2e4?hl=en'; MU_EU = 'https://recruit.murata.com/en-eu/careers/'
G['Murata'] = {'name': 'Murata Manufacturing (SAW filters, MEMS, silicon capacitors)', 'hq': 'JP', 'hq_a2': 'JP', 'model': 'IDM', 'src': MU_LOC, 'year': 2026,
    'orgs': ['JP:murata-manufacturing-co-ltd', 'FI:murata-electronics-oy-vantaa-mems-fab', 'FR:murata-integrated-passive-solutions'],
    'note': 'Owner PR channel (9 Oct 2024): SAW filters made at Kanazawa Murata (Hakusan office + Nomi plant) and Sendai Murata; owner location register with addresses; Murata Europe careers page: Vantaa = MEMS sensor R&D and manufacturing site, Caen = production site of Murata Integrated Passive Solutions (silicon capacitors); ceramic component plants (MLCC, inductors, batteries) out of scope; no wafer sizes or WSPM published'}
JP_MU = 'JP:murata-manufacturing-co-ltd'
L(JP_MU, 'Murata', 'Kanazawa Murata, Hakusan (SAW filter wafer processing, bumping, dicing)', 'fab', 'Hakusan', 'JP', 36.51, 136.57, 'Sodanimachi, Hakusan, Ishikawa', MU_SAW, model='IDM', chip='others')
L(JP_MU, 'Murata', 'Kanazawa Murata Nomi Plant (SAW filters)', 'fab', 'Nomi', 'JP', 36.45, 136.55, 'Akaimachi, Nomi, Ishikawa', MU_LOC, model='IDM', chip='others')
L(JP_MU, 'Murata', 'Sendai Murata (SAW filters)', 'fab', 'Sendai', 'JP', 38.33, 140.86, 'Izumi-ku, Sendai, Miyagi', MU_SAW, model='IDM', chip='others')
L('FI:murata-electronics-oy-vantaa-mems-fab', 'Murata', 'Murata Electronics Oy, Vantaa (3D MEMS sensor fab and packaging)', 'fab', 'Vantaa', 'FI', 60.28, 24.84, 'Martinlaakso, Vantaa', MU_EU, model='IDM', chip='others')
L('FR:murata-integrated-passive-solutions', 'Murata', 'Murata Integrated Passive Solutions, Caen (silicon capacitor wafer production, ex-IPDiA)', 'fab', 'Caen', 'FR', 49.18, -0.37, 'Caen, Normandy', MU_EU, model='IDM', chip='others')
# ---------------- Foxconn Fukuyama Technologies – ex-Sharp (C3-8) ----------------
FFT_INFO = 'https://www.fft-foxconn.com/info/'; FFT_SEMI = 'https://www.fft-foxconn.com/semiconductor/'
G['Foxconn Fukuyama'] = {'name': 'Foxconn Fukuyama Technologies (ex-Sharp Fukuyama Laser)', 'hq': 'JP', 'hq_a2': 'JP', 'model': 'foundry', 'src': FFT_INFO, 'year': 2026, 'orgs': [],
    'note': 'Owner pages: former Sharp Fukuyama Laser, 100 % subsidiary of Hon Hai\'s investment company since 29 Sep 2025, renamed after the change; foundry service at Fukuyama No. 4 plant – 8-inch, 0.35–0.13 µm HV/BCD/mixed-signal, 24 000 wafers per month; laser diodes; Mihara factory closed 2017; '
            'Sharp keeps no semiconductor plant (Sharp Semiconductor Innovation = fabless); P.T. Sharp Semiconductor Indonesia transfer not confirmed in the opened owner pages – not counted; no radar organisation yet'}
L('GRP:Foxconn Fukuyama', 'Foxconn Fukuyama', 'Fukuyama No. 4 plant (8-inch foundry, 0.35–0.13 µm HV/BCD/mixed-signal, 24 000 WSPM; laser diodes; Foxconn since 29 Sep 2025)', 'fab', 'Fukuyama', 'JP', 34.49, 133.36, 'Daimon-cho, Fukuyama, Hiroshima', FFT_SEMI, wafer=200, node='0.35–0.13 µm', model='foundry', chip='analog', year=2025)
FL['grp_names'].update({'Fuji Electric': 'Fuji Electric', 'DENSO': 'DENSO', 'Sanken': 'Sanken Electric', 'Shindengen': 'Shindengen', 'Nisshinbo Micro Devices': 'Nisshinbo Micro Devices', 'Seiko Epson': 'Seiko Epson', 'Murata': 'Murata', 'Foxconn Fukuyama': 'Foxconn Fukuyama Technologies (ex-Sharp)'})
FL['src'].append(['Owner-source research C3-1 to C3-8 (Japan, second row), 8 Dec 2026 (Capacity.xlsx Sheet24–25): owner strategy decks, certification registers, site lists, integrated reports and owner PR channels per row, each opened 8 Dec 2026', ''])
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
