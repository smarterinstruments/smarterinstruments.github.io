#!/usr/bin/env python3
"""Silicon Atlas – candidate nodes and routes derived from the GR country datasets (global/*/normalized.json).
Output: a workbook in the atlas_src.xlsx format (sheets Klicove_uzly, Propojeni_trasy + Skupiny, Mesta, Poznamky) with status "kandidát".
Nodes: city-level concentration score over critical segments; routes: group networks (parent group parsed from the legal-form field) → HQ node.
Everything here is a candidate for the Atlas owner's review; commodities, lead times, utilisation and criticality are model parameters, not derived."""
import json, glob, re, collections, pathlib, sys, datetime
import openpyxl
from openpyxl.styles import Font
HUB = pathlib.Path(__file__).resolve().parent
GLOBAL = pathlib.Path('/home/claude/global')
sys.path.insert(0, '/home/claude/bavaria-radar/tools')
import shared_taxonomy as st
CODE = st.CODE
TODAY = datetime.date.today().isoformat()

atlas = json.load(open(HUB / 'data/atlas.json', encoding='utf-8'))
extra = GLOBAL / 'MY/Silicon_Atlas_MY_nodes_2026-12-05.json'
nodes = atlas['nodes'] + (json.load(open(extra, encoding='utf-8'))['nodes'] if extra.exists() else [])
NODE = {n['id']: n for n in nodes}
ARCS = {(a['from'], a['to']) for a in atlas['arcs']}
src = openpyxl.load_workbook(HUB / 'data/atlas_src.xlsx', data_only=True)
H = {ws.title: [c.value for c in ws[1]] for ws in src.worksheets}
SRCNODE = {}
for r in src['Klicove_uzly'].iter_rows(min_row=2, values_only=True):
    if r[0]: SRCNODE[r[0]] = {'cs': r[1], 'city': r[3], 'country': r[4], 'seg': r[10], 'region': r[5]}
for n in nodes:
    SRCNODE.setdefault(n['id'], {'cs': n['n']['cs'], 'city': n['city'], 'country': n['country'], 'seg': n['seg'], 'region': n['region']['cs']})

# ---- weights of critical segments (CNSC v1.2) and phase names
W = {'4.1': 3, '4.2': 3, '4.3': 3, '4.4': 2.5, '4.5': 1.5, '4.6': 1.5, '2.1': 3, '2.2': 2, '2.3': 1.5, '3.1': 3, '3.2': 2, '5.2': 2.5, '5.1': 2,
     '1.1': 2, '1.2': 1.5, '1.3': 1, '1.4': 2, '2.4.1': 1, '2.4.2': 1, '2.4.3': 1.5, '2.4.4': 0.5, '2.4.5': 0.5, '2.4.6': 0.5, 'F': 0.5, '2.5': 0.5}
PHASE = {'1': ('Návrh čipů a IP', 'design'), '2': ('Zařízení a subsystémy', 'equipment'), '3': ('Materiály a wafery', 'materials'), '4': ('Front-end výroba', 'frontend'),
         '5': ('Pouzdření a test', 'osat'), '6': ('Aplikace a systémy', 'downstream'), '7': ('Výzkum, dovednosti a politika', 'eco'), 'D': ('Distribuce', 'downstream'), 'F': ('Fab infrastruktura', 'equipment')}
SECTOR = {'1': '01 Návrh čipů', '2': '03 Zařízení a subsystémy', '3': '05 Materiály', '4': '07 Výroba a pouzdření', '5': '07 Výroba a pouzdření', '6': '09 Aplikace', '7': '10 Ekosystém', 'D': '09 Aplikace', 'F': '03 Zařízení a subsystémy'}
COUNTRY = {'US': 'USA', 'GB': 'Velká Británie', 'TW': 'Tchaj-wan', 'KR': 'Jižní Korea', 'JP': 'Japonsko', 'CN': 'Čína', 'MY': 'Malajsie', 'SG': 'Singapur', 'DE': 'Německo', 'BE': 'Belgie', 'FR': 'Francie', 'IT': 'Itálie',
           'IE': 'Irsko', 'AT': 'Rakousko', 'CZ': 'Česko', 'NL': 'Nizozemsko', 'FI': 'Finsko', 'SE': 'Švédsko', 'HU': 'Maďarsko', 'IN': 'Indie', 'VN': 'Vietnam', 'IL': 'Izrael', 'PL': 'Polsko', 'ES': 'Španělsko',
           'RO': 'Rumunsko', 'EE': 'Estonsko', 'SK': 'Slovensko', 'SI': 'Slovinsko', 'PT': 'Portugalsko', 'BALT': 'Pobaltí', 'DK': 'Dánsko', 'NO': 'Norsko', 'CH': 'Švýcarsko', 'GR': 'Řecko', 'LT': 'Litva', 'LV': 'Lotyšsko', 'HR': 'Chorvatsko', 'BG': 'Bulharsko', 'LU': 'Lucembursko'}
REGION = {'US': 'Severní Amerika', 'CA': 'Severní Amerika', 'TW': 'Východní Asie', 'KR': 'Východní Asie', 'JP': 'Východní Asie', 'CN': 'Východní Asie', 'MY': 'Jihovýchodní Asie', 'SG': 'Jihovýchodní Asie', 'VN': 'Jihovýchodní Asie', 'IN': 'Jižní Asie', 'IL': 'Blízký východ'}
EU_CC = set('DE BE FR IT IE AT CZ NL FI SE HU PL ES RO EE SK SI PT LT LV DK GR HR BG LU BALT'.split())
# dataset city → existing node (synonyms; city names as they appear in the datasets)
SYN = {('NL', 'eindhoven'): 'veldhoven', ('FR', 'grenoble'): 'crolles', ('FR', 'montbonnot-saint-martin'): 'crolles', ('FR', 'meylan'): 'crolles', ('MY', 'bayan lepas'): 'penang', ('MY', 'batu kawan'): 'penang', ('MY', 'george town'): 'penang',
       ('US', 'santa clara'): 'silicon-valley', ('US', 'san jose'): 'silicon-valley', ('US', 'sunnyvale'): 'silicon-valley', ('US', 'palo alto'): 'silicon-valley', ('US', 'mountain view'): 'silicon-valley', ('US', 'milpitas'): 'fremont',
       ('CZ', 'rožnov pod radhoštěm'): 'roznov', ('CZ', 'praha'): 'prague', ('BE', 'leuven'): 'leuven-imec', ('BE', 'heverlee'): 'leuven-imec', ('KR', 'icheon'): 'seoul', ('KR', 'hwaseong'): 'seoul', ('KR', 'suwon'): 'seoul', ('KR', 'pyeongtaek'): 'seoul',
       ('AT', 'wien'): 'vienna', ('DE', 'münchen'): 'munich', ('DE', 'neubiberg'): 'munich', ('SE', 'kista'): 'stockholm', ('US', 'chandler'): 'phoenix', ('US', 'tempe'): 'phoenix', ('US', 'scottsdale'): 'phoenix', ('US', 'taylor'): 'austin',
       ('US', 'auburn hills'): 'detroit', ('DE', 'hannover'): 'wolfsburg', ('DE', 'regensburg'): 'wolfsburg', ('US', 'redmond'): 'seattle', ('US', 'kirkland'): 'seattle', ('JP', 'tokio'): 'tokyo', ('JP', 'akishima'): 'tokyo', ('KR', 'gyeonggi'): 'seoul', ('KR', 'seongnam'): 'seoul', ('KR', 'yongin'): 'seoul', ('KR', 'cheonan'): 'seoul', ('CN', 'šanghaj'): 'shanghai', ('AT', 'vídeň'): 'vienna', ('DE', 'drážďany'): 'dresden', ('DE', 'hamburk'): 'hamburg', ('DE', 'mnichov'): 'munich', ('KR', 'soul'): 'seoul', ('JP', 'kjóto'): 'kyoto', ('FR', 'paříž'): 'paris', ('HU', 'budapešť'): 'budapest', ('US', 'ashburn'): 'ashburn'}
CITY_XY = {('TW', 'Taoyuan'): (24.99, 121.31), ('IN', 'Bengaluru'): (12.97, 77.59), ('CN', 'Beijing'): (39.9, 116.4), ('CN', 'Shenzhen'): (22.54, 114.06), ('CN', 'Wuhan'): (30.59, 114.31), ('CN', 'Hefei'): (31.82, 117.23), ('CN', 'Suzhou'): (31.3, 120.58), ('CN', 'Wuxi'): (31.49, 120.31),
           ('SE', 'Linköping'): (58.41, 15.62), ('BALT', 'Vilnius'): (54.69, 25.28), ('GB', 'Newport'): (51.59, -2.99), ('JP', 'Yokohama'): (35.44, 139.64), ('JP', 'Kawasaki'): (35.53, 139.7), ('FI', 'Vantaa'): (60.29, 25.04), ('VN', 'Ho Či Minovo Město'): (10.78, 106.7),
           ('IL', 'Tel Aviv'): (32.08, 34.78), ('TW', 'Taipei'): (25.03, 121.56), ('SE', 'Gothenburg'): (57.71, 11.97), ('SE', 'Lund'): (55.7, 13.19), ('IE', 'Dublin'): (53.35, -6.26), ('IT', 'Milan'): (45.46, 9.19), ('ES', 'Madrid'): (40.42, -3.7), ('PL', 'Warsaw'): (52.23, 21.01),
           ('SK', 'Bratislava'): (48.15, 17.11), ('RO', 'Bucharest'): (44.43, 26.1), ('EE', 'Tallinn'): (59.44, 24.75), ('SI', 'Ljubljana'): (46.06, 14.51), ('AT', 'Graz'): (47.07, 15.44), ('AT', 'Leoben'): (47.38, 15.09), ('CN', 'Chengdu'): (30.57, 104.07), ('CN', 'Xiamen'): (24.48, 118.09),
           ('IL', 'Kiryat Gat'): (31.61, 34.77), ('IN', 'Hyderabad'): (17.39, 78.49), ('IN', 'Dholera'): (22.25, 72.19), ('IN', 'Sanand'): (22.99, 72.38), ('US', 'Portland'): (45.52, -122.68), ('US', 'Hillsboro'): (45.52, -122.99), ('US', 'Dallas'): (32.78, -96.8), ('US', 'Sherman'): (33.64, -96.61), ('US', 'Albany'): (42.65, -73.75), ('US', 'Malta'): (42.98, -73.79), ('US', 'Syracuse'): (43.05, -76.15), ('PL', 'Kraków'): (50.06, 19.94), ('PT', 'Lisbon'): (38.72, -9.14), ('ES', 'Barcelona'): (41.39, 2.17), ('IT', 'Agrate Brianza'): (45.58, 9.35), ('IT', 'Turin'): (45.07, 7.69), ('DE', 'Erfurt'): (50.98, 11.03), ('DE', 'Regensburg'): (49.01, 12.1), ('DE', 'Stuttgart'): (48.78, 9.18), ('DE', 'Reutlingen'): (48.49, 9.21), ('FR', 'Tours'): (47.39, 0.69), ('FR', 'Rousset'): (43.48, 5.62), ('NL', 'Nijmegen'): (51.84, 5.85), ('BE', 'Hasselt'): (50.93, 5.34), ('BE', 'Oudenaarde'): (50.85, 3.6), ('DK', 'Copenhagen'): (55.68, 12.57), ('CH', 'Zurich'): (47.38, 8.54), ('GB', 'Bristol'): (51.45, -2.59), ('GB', 'Durham'): (54.78, -1.58), ('JP', 'Hiroshima'): (34.39, 132.46), ('JP', 'Kitakami'): (39.29, 141.11), ('JP', 'Yokkaichi'): (34.97, 136.62), ('JP', 'Nagoya'): (35.18, 136.91), ('KR', 'Cheongju'): (36.64, 127.49), ('TW', 'Tainan'): (23.0, 120.21), ('TW', 'Taichung'): (24.15, 120.67), ('TW', 'Kaohsiung'): (22.63, 120.3), ('SG', 'Singapore'): (1.35, 103.82), ('IN', 'Noida'): (28.54, 77.39), ('IL', 'Migdal HaEmek'): (32.68, 35.24), ('JP', 'Osaka'): (34.69, 135.5), ('PT', 'Maia'): (41.23, -8.62), ('IL', 'Rehovot'): (31.89, 34.81), ('NO', 'Oslo'): (59.91, 10.75), ('MT', 'Malta'): (35.9, 14.5), ('IN', 'Chennai'): (13.08, 80.27), ('IN', 'Pune'): (18.52, 73.86), ('IN', 'Gurugram'): (28.46, 77.03), ('CN', 'Nanjing'): (32.06, 118.8), ('CN', 'Xi\'an'): (34.34, 108.94), ('CN', 'Dalian'): (38.91, 121.6), ('CN', 'Chongqing'): (29.56, 106.55), ('CN', 'Hangzhou'): (30.27, 120.15), ('FR', 'Toulouse'): (43.6, 1.44), ('FR', 'Caen'): (49.18, -0.37), ('DE', 'Ulm'): (48.4, 9.99), ('DE', 'Freiburg'): (47.99, 7.85), ('DE', 'Jena'): (50.93, 11.59), ('CH', 'Neuchâtel'): (46.99, 6.93), ('CH', 'Marin'): (47.01, 6.99), ('AT', 'Villach'): (46.61, 13.86), ('GB', 'Cambridge'): (52.21, 0.12), ('GB', 'Edinburgh'): (55.95, -3.19), ('GB', 'Glasgow'): (55.86, -4.25), ('GB', 'Southampton'): (50.91, -1.4), ('GB', 'Oxford'): (51.75, -1.26), ('CA', 'Toronto'): (43.65, -79.38), ('CA', 'Ottawa'): (45.42, -75.7), ('CA', 'Montreal'): (45.5, -73.57), ('CA', 'Bromont'): (45.32, -72.65), ('CA', 'Vancouver'): (49.28, -123.12)}

# ---- group → HQ node (manual table; extend as needed)
GROUPS = {
 'infineon': 'munich', 'nxp': 'nijmegen', 'nexperia': 'nijmegen', 'intel': 'silicon-valley', 'applied materials': 'fremont', 'lam research': 'fremont', 'kla': 'fremont', 'asml': 'veldhoven', 'asm ': 'veldhoven', 'besi': 'veldhoven', 'vdl': 'veldhoven',
 'tokyo electron': 'tokyo', 'synopsys': 'silicon-valley', 'cadence': 'silicon-valley', 'nvidia': 'silicon-valley', 'advanced micro devices': 'silicon-valley', 'amd': 'silicon-valley', 'apple': 'silicon-valley', 'broadcom': 'silicon-valley', 'marvell': 'silicon-valley', 'keysight': 'silicon-valley', 'western digital': 'silicon-valley', 'sandisk': 'silicon-valley',
 'arm': 'cambridge', 'stmicroelectronics': 'crolles', 'samsung': 'seoul', 'sk hynix': 'seoul', 'micron': 'boise', 'tsmc': 'hsinchu', 'taiwan semiconductor manufacturing': 'hsinchu', 'umc': 'hsinchu', 'united microelectronics': 'hsinchu', 'mediatek': 'hsinchu', 'ase ': 'hsinchu', 'advanced semiconductor engineering': 'hsinchu', 'globalwafers': 'hsinchu',
 'robert bosch': 'dresden', 'bosch': 'dresden', 'soitec': 'bernin', 'imec': 'leuven-imec', 'merck': 'darmstadt', 'basf': 'darmstadt', 'air liquide': 'darmstadt', 'linde': 'darmstadt', 'carl zeiss': 'oberkochen', 'zeiss': 'oberkochen', 'trumpf': 'oberkochen',
 'on semiconductor': 'phoenix', 'onsemi': 'phoenix', 'microchip': 'phoenix', 'amkor': 'phoenix', 'renesas': 'tokyo', 'kioxia': 'tokyo', 'shin-etsu': 'tokyo', 'sumco': 'tokyo', 'jsr': 'tokyo', 'resonac': 'tokyo', 'sony': 'tokyo', 'hitachi high': 'tokyo', 'advantest': 'tokyo', 'fujifilm': 'tokyo', 'ferrotec': 'tokyo', 'hoya': 'tokyo', 'fujimi': 'tokyo', 'ibiden': 'tokyo', 'toshiba': 'tokyo',
 'rohm': 'kyoto', 'screen': 'kyoto', 'disco': 'kyoto', 'murata': 'kyoto', 'kyocera': 'kyoto', 'lasertec': 'kyoto', 'thermo fisher': 'brno', 'tescan': 'brno', 'texas instruments': 'austin', 'at&s': 'vienna', 'ams-osram': 'vienna', 'ams osram': 'vienna', 'ims nanofabrication': 'vienna',
 'arrow': 'munich', 'avnet': 'munich', 'rutronik': 'munich', 'siemens': 'munich', 'siltronic': 'munich', 'wacker': 'munich', 'fraunhofer': 'munich', 'atlas copco': 'stockholm', 'edwards': 'stockholm', 'ericsson': 'stockholm', 'hitachi energy': 'stockholm', 'abb': 'stockholm',
 'continental': 'wolfsburg', 'volkswagen': 'wolfsburg', 'vitesco': 'wolfsburg', 'schaeffler': 'wolfsburg', 'valeo': 'paris', 'forvia': 'paris', 'stellantis': 'paris', 'renault': 'paris', 'general motors': 'detroit', 'ford': 'detroit', 'aptiv': 'detroit', 'borgwarner': 'detroit', 'magna': 'detroit',
 'amazon': 'ashburn', 'aws': 'ashburn', 'microsoft': 'ashburn', 'google': 'ashburn', 'equinix': 'ashburn', 'vertiv': 'columbus', 'eaton': 'columbus', 'monolithic power': 'seattle', 'huatian': 'shanghai', 'tongfu': 'shanghai', 'jcet': 'shanghai', 'smic': 'shanghai', 'hua hong': 'shanghai', 'naura': 'shanghai', 'wingtech': 'dongguan',
 'kulicke': 'singapore', 'tdk': 'tokyo', 'nikon': 'tokyo', 'canon': 'tokyo', 'ulvac': 'tokyo', 'hon hai': 'hsinchu', 'foxconn': 'hsinchu', 'nanya': 'hsinchu', 'winbond': 'hsinchu', 'powerchip': 'hsinchu', 'vanguard': 'hsinchu', 'realtek': 'hsinchu', 'novatek': 'hsinchu', 'delta electronics': 'hsinchu', 'lg ': 'seoul', 'hanwha': 'seoul', 'doosan': 'seoul', 'hanmi': 'seoul', 'semes': 'seoul', 'huawei': 'dongguan', 'hisilicon': 'dongguan', 'byd': 'dongguan', 'amat': 'fremont', 'ichor': 'fremont', 'ultra clean': 'fremont', 'nordic semiconductor': 'stockholm', 'silex': 'stockholm', 'tata': 'in-bengaluru', 'hcl': 'in-bengaluru', 'wipro': 'in-bengaluru', 'infosys': 'in-bengaluru', 'tower semiconductor': 'il-migdal-haemek', 'nova ': 'il-tel-aviv', 'camtek': 'il-tel-aviv', 'mobileye': 'il-tel-aviv', 'vishay': 'phoenix', 'microchip': 'phoenix', 'first solar': 'phoenix', 'sandisk': 'silicon-valley', 'cisco': 'silicon-valley', 'hewlett': 'silicon-valley', 'hp ': 'silicon-valley', 'oracle': 'austin', 'dell': 'austin', 'samsung austin': 'austin', 'nxp austin': 'austin', 'ibm': 'ashburn', 'meta': 'silicon-valley', 'tesla': 'austin', 'skywater': 'boise', 'globalfoundries': 'singapore', 'corning': 'columbus', 'honeywell': 'columbus', 'ge ': 'columbus', 'cree': 'fremont', 'globalfoundries': 'singapore', 'cea': 'crolles', 'vtt': 'espoo', 'okmetic': 'espoo', 'iqm': 'espoo', 'picosun': 'espoo', 'x-fab': 'dresden', 'jenoptik': 'dresden', 'aixtron': 'munich', 'pfeiffer': 'munich', 'busch': 'munich', 'mks': 'fremont', 'entegris': 'fremont', 'coherent': 'fremont', 'teradyne': 'fremont', 'cohu': 'fremont', 'qualcomm': 'silicon-valley', 'analog devices': 'fremont', 'skyworks': 'silicon-valley', 'qorvo': 'fremont', 'wolfspeed': 'fremont', 'onto innovation': 'fremont', 'axcelis': 'fremont', 'veeco': 'fremont', 'nordson': 'fremont', 'formfactor': 'fremont',
}
DISPLAY = {'advanced micro devices': 'AMD', 'amd': 'AMD', 'taiwan semiconductor manufacturing': 'TSMC', 'tsmc': 'TSMC', 'united microelectronics': 'UMC', 'umc': 'UMC', 'advanced semiconductor engineering': 'ASE', 'ase ': 'ASE',
           'tokyo electron': 'Tokyo Electron', 'applied materials': 'Applied Materials', 'lam research': 'Lam Research', 'kla': 'KLA', 'asml': 'ASML', 'asm ': 'ASM', 'nxp': 'NXP', 'stmicroelectronics': 'STMicroelectronics', 'sk hynix': 'SK hynix', 'on semiconductor': 'onsemi', 'robert bosch': 'Bosch',
           'hitachi high': 'Hitachi High-Tech', 'carl zeiss': 'ZEISS', 'zeiss': 'ZEISS', 'at&s': 'AT&S', 'ams-osram': 'ams OSRAM', 'ams osram': 'ams OSRAM', 'ims nanofabrication': 'IMS Nanofabrication', 'analog devices': 'Analog Devices', 'monolithic power': 'MPS', 'texas instruments': 'Texas Instruments',
           'thermo fisher': 'Thermo Fisher', 'air liquide': 'Air Liquide', 'general motors': 'GM', 'hitachi energy': 'Hitachi Energy', 'atlas copco': 'Atlas Copco', 'western digital': 'Western Digital', 'onto innovation': 'Onto Innovation', 'hua hong': 'Hua Hong', 'x-fab': 'X-FAB', 'cea': 'CEA', 'vtt': 'VTT', 'aws': 'AWS', 'nvidia': 'NVIDIA', 'hoya': 'HOYA', 'jsr': 'JSR', 'mks': 'MKS', 'smic': 'SMIC', 'jcet': 'JCET', 'rohm': 'ROHM', 'disco': 'DISCO', 'screen': 'SCREEN', 'tdk': 'TDK', 'abb': 'ABB', 'imec': 'imec', 'ibiden': 'Ibiden', 'tongfu': 'Tongfu', 'huatian': 'Huatian', 'naura': 'NAURA', 'iqm': 'IQM', 'sumco': 'SUMCO', 'basf': 'BASF', 'besi': 'Besi', 'vdl': 'VDL', 'ams-osram': 'ams OSRAM'}
DIST = {'arrow', 'avnet', 'rutronik'}  # distributors: branch networks are sales, not supply routes
def disp(k): return DISPLAY.get(k, (k.strip().upper() if len(k.strip()) <= 4 else k.strip().title()) if k.islower() else k.strip())
def group_of(legal, name):
    s = (legal or '') + ' ' + (name or '')
    m = re.search(r'(?:subsidiary|Subsidiary|branch|Branch|part|owned|affiliate|member|company|division|Division|unit|Unit|site|Site) of (?:the )?([A-Z][^(;,]{3,50}?)(?:\s*\(|;|,|$)', legal or '')
    cand = (m.group(1) if m else '').strip()
    low = (cand or '').lower()
    for k, nid in GROUPS.items():
        if k in low: return disp(k), nid, k in DIST
    # fall back to the organisation name for well-known groups
    nl = (name or '').lower()
    for k, nid in GROUPS.items():
        if len(k) > 3 and nl.startswith(k): return disp(k), nid, k in DIST
    return cand, None, False

# ---- read datasets
orgs = []
for f in sorted(GLOBAL.glob('*/normalized.json')):
    cc = f.parent.name
    if cc in ('site', 'tools', 'atlas_candidates') or cc.endswith('_old'): continue
    try: data = json.load(open(f, encoding='utf-8'))
    except Exception: continue
    for o in data:
        o['_cc'] = o.get('cc') or cc; o['_city'] = (o.get('city') or '').split('(')[0].strip(); orgs.append(o)

def node_of(cc, city):
    if cc == 'SG': return 'singapore'
    k = (cc, city.lower())
    if k in SYN: return SYN[k]
    for n in nodes:
        if n['a2'] == cc and (n.get('cityEn') or n['city']).lower() == city.lower(): return n['id']
    return None

# ---- node candidates
def emp(v):
    m = re.search(r'(\d[\d,.\s]*)', str(v or '').replace('~', ''))
    try: return int(re.sub(r'[^\d]', '', m.group(1))) if m else 0
    except ValueError: return 0
agg = collections.defaultdict(lambda: {'n': 0, 'w': 0.0, 'codes': collections.Counter(), 'big': [], 'major': [], 'names': [], 'ev': 0, 'branch': 0, 'groups': collections.Counter()})
NONCO = ('research', 'university', 'public body', 'association', 'cluster', 'public', 'academic', 'ngo')
for o in orgs:
    if not o['_city']: continue
    a = agg[(o['_cc'], o['_city'])]; code = o.get('code') or ''
    w = W.get(code, 0.2); a['n'] += 1; a['w'] += w; a['codes'][code] += 1; a['ev'] += len(o.get('events', [])); a['names'].append((w * (1 + min(emp(o.get('emp_local')), 5000) / 1000), o['name']))
    ot = (o.get('org_type') or '').lower()
    if ot.startswith('branch'): a['branch'] += 1
    if w >= 2.5 and not any(k in ot for k in NONCO): a['big'].append(o['name'])
    if w >= 2 and emp(o.get('emp_local')) >= 500 and not any(k in ot for k in NONCO): a['major'].append(o['name'])
cands = []
for (cc, city), a in agg.items():
    if node_of(cc, city): continue
    if a['w'] < 11 and not (len(a['big']) >= 2 and a['n'] >= 4) and len(a['major']) < 2: continue
    a['tier'] = 'A' if len(a['major']) >= 2 and a['w'] >= 12 else 'B'
    cands.append((cc, city, a))
cands.sort(key=lambda x: (x[2]['tier'], -len(x[2]['major']), -x[2]['w']))
import unicodedata
def slug(cc, city): return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', cc + '-' + city).encode('ascii', 'ignore').decode().lower()).strip('-')
NEAR = {('JP', 'Yokohama'): 'tokyo', ('JP', 'Kawasaki'): 'tokyo', ('IT', 'Agrate Brianza'): 'it-milan', ('TW', 'Taoyuan'): 'hsinchu', ('TW', 'Taipei'): 'hsinchu', ('CN', 'Suzhou'): 'shanghai', ('CN', 'Wuxi'): 'shanghai', ('IE', 'Dublin'): 'leixlip', ('FI', 'Vantaa'): 'espoo', ('CN', 'Shenzhen'): 'dongguan', ('IL', 'Rehovot'): 'il-tel-aviv', ('IN', 'Noida'): None}
CAND_ID = {(cc, city): slug(cc, city) for cc, city, a in cands}
def seg_names(codes, lang, prim=None):
    out = []
    order = ([(prim, 0)] if prim else []) + [(c, k) for c, k in codes.most_common(8) if c != prim]
    for c, k in order:
        if c in CODE and c[0] in '12345' and (W.get(c, 0) >= 1.5 or c == prim):
            out.append(CODE[c][1] if lang == 'en' else CODE[c][0])
        if len(out) == 3: break
    return out
node_rows = []
for cc, city, a in cands:
    top = [c for c, k in a['codes'].most_common() if c in CODE and c[0] in '12345'] or [a['codes'].most_common(1)[0][0]]
    prim = max(top[:4], key=lambda c: W.get(c, 0) * a['codes'][c]); fam = prim[0]
    names_en = seg_names(a['codes'], 'en', prim); names_cs = seg_names(a['codes'], 'cs', prim)
    actors = ', '.join(n for w, n in sorted(a['names'], key=lambda x: -x[0])[:8])
    xy = CITY_XY.get((cc, city), (None, None))
    coord = f"{abs(xy[0]):.2f}° {'N' if xy[0]>=0 else 'S'} · {abs(xy[1]):.2f}° {'E' if xy[1]>=0 else 'W'}" if xy[0] is not None else '—'
    region = 'Evropa' if cc in EU_CC or cc in ('GB', 'CH', 'NO') else REGION.get(cc, '—')
    chips = 'kandidát – EU Chips Act: doplnit (CCC/PL/FOAK z radaru)' if cc in EU_CC else '—'
    near = NEAR.get((cc, city)); near_cs = f" Leží v aglomeraci uzlu „{near}“ – zvážit sloučení nebo samostatný uzel." if near else ''; near_en = f" Lies in the agglomeration of node \"{near}\" – consider merging or a separate node." if near else ''
    node_rows.append([CAND_ID[(cc, city)], f"{city}: {', '.join(names_cs) or 'polovodičový klastr'} (kandidát)", f"{city}: {', '.join(names_en) or 'semiconductor cluster'} (candidate)", city, COUNTRY.get(cc, cc), region,
                      f"Kandidát {a['tier']} – skóre {a['w']:.1f}, {a['n']} org., {len(a['major'])} velkých provozů (≥500 zam.)", chips, '—', PHASE[fam][0], prim, SECTOR[fam], ', '.join(c for c in top[1:4]), '—',
                      f"Kandidát {a['tier']}: {a['n']} organizací, {len(a['big'])} firem v kritických segmentech, {len(a['major'])} provozů ≥500 zam. ({', '.join(a['major'][:4])}), {a['branch']} poboček zahraničních skupin, {a['ev']} událostí v radaru", actors,
                      '—', '—', 0, '—', 0, '—', '—', '—', xy[0] if xy[0] is not None else '—', xy[1] if xy[1] is not None else '—', coord, '—',
                      f"Kandidát na kritický uzel odvozený z GR datasetu {cc} ({TODAY}): {a['n']} organizací, skóre kritičnosti {a['w']:.1f}; hlavní segmenty {', '.join(names_cs)}; klíčoví aktéři {actors}. Komodity, lhůty, vytížení a podíl doplní vlastník Atlasu.{near_cs}",
                      f"Candidate critical node derived from the GR dataset {cc} ({TODAY}): {a['n']} organisations, criticality score {a['w']:.1f}; main segments {', '.join(names_en)}; key actors {actors}. Commodities, lead times, utilisation and share to be set by the Atlas owner.{near_en}"])

# ---- route candidates (group networks)
routes = collections.defaultdict(lambda: {'n': 0, 'groups': collections.Counter(), 'ex': [], 'codes': collections.Counter()})
unmapped = collections.Counter()
for o in orgs:
    if not (o.get('org_type') or '').startswith('branch'): continue
    g, hq, dist = group_of(o.get('legal'), o.get('name'))
    if not hq:
        if g: unmapped[g[:40]] += 1
        continue
    if dist: continue
    tgt = node_of(o['_cc'], o['_city']) or CAND_ID.get((o['_cc'], o['_city']))
    if not tgt or tgt == hq: continue
    r = routes[(hq, tgt)]; r['n'] += 1; r['groups'][g] += 1; r['ex'].append(o['name']); r['codes'][o.get('code') or ''] += 1; r['w'] = max(r.get('w', 0), W.get(o.get('code') or '', 0.2))
def nodeinfo(nid):
    if nid in SRCNODE: return SRCNODE[nid]
    for row in node_rows:
        if row[0] == nid: return {'cs': row[1], 'city': row[3], 'country': row[4], 'seg': row[10]}
    return {'cs': nid, 'city': nid, 'country': '—', 'seg': '—'}
arc_rows = []
for (hq, tgt), r in sorted(routes.items(), key=lambda x: -x[1]['n']):
    if (hq, tgt) in ARCS or (r['n'] < 2 and r['w'] < 2.5): continue
    f, t = nodeinfo(hq), nodeinfo(tgt)
    fam = (r['codes'].most_common(1)[0][0] or 'D')[0]
    gl = ', '.join(g for g, k in r['groups'].most_common(4))
    arc_rows.append([f'cand-{hq}-{tgt}', hq, f['city'], f['country'], f['cs'], f['seg'], tgt, t['city'], t['country'], t['cs'], t['seg'],
                     f"Síť skupin {gl}: {r['n']} poboček ({', '.join(r['ex'][:3])})", f"Group network {gl}: {r['n']} sites ({', '.join(r['ex'][:3])})", PHASE.get(fam, ('', 'eco'))[1], '—', f"kandidát ({r['n']} provozů, max. váha {r['w']})"])

# fill route counts into candidate node rows (columns: inN 18, inList 19, outN 20, outList 21)
for row in node_rows:
    ins = [r for r in arc_rows if r[6] == row[0]]; outs = [r for r in arc_rows if r[1] == row[0]]
    row[18] = len(ins); row[19] = ', '.join(sorted({r[2] for r in ins})) or '—'; row[20] = len(outs); row[21] = ', '.join(sorted({r[7] for r in outs})) or '—'
# ---- write workbook
wb = openpyxl.Workbook(); wb.remove(wb.active)
ws = wb.create_sheet('Klicove_uzly'); ws.append(H['Klicove_uzly']); [ws.append(r) for r in node_rows]
wa = wb.create_sheet('Propojeni_trasy'); wa.append(H['Propojeni_trasy']); [wa.append(r) for r in arc_rows]
wg = wb.create_sheet('Skupiny'); wg.append(['Skupina (klíč)', 'Domovský uzel', 'Poboček v datasetech'])
cnt = collections.Counter()
for o in orgs:
    if (o.get('org_type') or '').startswith('branch'):
        g, hq, dist = group_of(o.get('legal'), o.get('name'))
        if hq: cnt[(g, hq + (' (distributor – bez tras)' if dist else ''))] += 1
for (g, hq), k in cnt.most_common(): wg.append([g, hq, k])
wu = wb.create_sheet('Skupiny_nezarazene'); wu.append(['Matka z právní formy (bez uzlu)', 'Poboček'])
for g, k in unmapped.most_common(80): wu.append([g, k])
wm = wb.create_sheet('Mesta_vsechna'); wm.append(['CC', 'Město', 'Organizací', 'Skóre', 'Událostí', 'Poboček', 'Provozy ≥500 zam.', 'Firmy v kritických segmentech', 'Stávající uzel', 'Kandidát'])
for (cc, city), a in sorted(agg.items(), key=lambda x: -x[1]['w']):
    wm.append([cc, city, a['n'], round(a['w'], 1), a['ev'], a['branch'], ', '.join(a['major'][:5]), ', '.join(a['big'][:5]), node_of(cc, city) or '', CAND_ID.get((cc, city), '')])
wn = wb.create_sheet('Poznamky')
for line in [f'Silicon Atlas – kandidáti uzlů a tras odvozené z GR datasetů ({len(orgs)} organizací, {TODAY}); generátor hub/tools/make_atlas_candidates.py.',
             'Uzly: kandidát A = ≥2 provozy s ≥500 zaměstnanci v kritickém segmentu a skóre ≥ 12; kandidát B = ostatní nad prahem. Skóre = součet vah kritických segmentů CNSC v1.2 na město (fab/paměti/foundry 3, front-end zařízení 3, wafery 3, výkonové 2,5, substráty 2,5, materiály/EDA/IP 2, OSAT 2, metrologie 2 …); práh skóre ≥ 11 nebo ≥ 2 velcí hráči a ≥ 4 organizace; města už pokrytá stávajícím uzlem (vč. synonym Eindhoven→Veldhoven, Grenoble→Crolles, Bayan Lepas→Penang…) jsou vynechána.',
             'Trasy: distributoři (Arrow, Avnet, Rutronik) vynecháni – jejich pobočky jsou prodej, ne dodávky; trasa má ≥2 provozy nebo provoz v segmentu s váhou ≥2,5. Síť skupin – matka pobočky (sloupec právní forma) → domovský uzel skupiny (list Skupiny); cílem je uzel města pobočky (stávající nebo kandidát). Stávající trasy Atlasu jsou vynechány. Komodita je popisná („síť skupiny“), dny a kritičnost = „kandidát“ k doplnění.',
             'Co datasety nedávají: komoditní toky mezi uzly, dny přepravy, vytížení, podíly – zůstávají parametry modelu. Souřadnice vyplněny jen u měst v tabulce CITY_XY; ostatní „—“.',
             'Stav: kandidát – ke schválení vlastníkem Atlasu; po schválení přenést do atlas_src.xlsx (stejné hlavičky) a doplnit CS/EN texty.']:
    wn.append([line])
for w in wb.worksheets:
    for c in w[1]: c.font = Font(bold=True)
    for col in w.columns: w.column_dimensions[col[0].column_letter].width = 26
out = GLOBAL / 'atlas_candidates'; out.mkdir(exist_ok=True)
fn = out / f'Silicon_Atlas_kandidati_{TODAY}.xlsx'; wb.save(fn)
json.dump({'read': TODAY, 'nodes': node_rows, 'arcs': arc_rows}, open(out / f'atlas_candidates_{TODAY}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(fn, len(node_rows), 'node candidates', len(arc_rows), 'route candidates', 'orgs', len(orgs))
for r in node_rows: print(' ', r[0], '|', r[2][:50], '|', r[6][:70])
print('top routes:'); [print(' ', r[0], '|', r[12][:90]) for r in arc_rows[:25]]
print('unmapped groups:', unmapped.most_common(15))
