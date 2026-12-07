# Silicon Atlas critical nodes → data/atlas.json (nodes, arcs, scenarios). Sources: data/atlas_src.xlsx (CNSC workbook, Silicon Atlas export of 29 Nov 2026, 43 nodes)
# + data/atlas_live_2026-12-07.json (live Atlas of 7 Dec 2026: 28 more nodes, 57 more routes, Malaysia scenario) + data/atlas_cand_src.json (candidates from the GR datasets)
import json, openpyxl, pathlib, re
HERE = pathlib.Path(__file__).parent
wb = openpyxl.load_workbook(HERE / 'data/atlas_src.xlsx', data_only=True)
A2 = {'USA':'US','Velká Británie':'GB','Tchaj-wan':'TW','Jižní Korea':'KR','Japonsko':'JP','Čína':'CN','Malajsie':'MY','Singapur':'SG','Německo':'DE','Belgie':'BE','Francie':'FR','Itálie':'IT','Irsko':'IE','Rakousko':'AT','Česko':'CZ','Nizozemsko':'NL','Finsko':'FI','Švédsko':'SE','Maďarsko':'HU','Německo / Francie':'DE'}
EU_REG = {'Evropa'}
def S(v): return '' if v is None else str(v).strip()
def N(v):
    try: return None if v in (None, '', '—') else float(v)
    except: return None
def split(v):
    v = S(v); return [] if v in ('', '—') else [x.strip() for x in re.split(r'\s*\|\s*|;\s*', v) if x.strip()]
ws = wb['Klicove_uzly']; rows = list(ws.iter_rows(min_row=2, values_only=True))
nodes = []
for r in rows:
    if not r[0]: continue
    nodes.append({'id': S(r[0]), 'n': {'cs': S(r[1]), 'en': S(r[2])}, 'city': S(r[3]), 'country': S(r[4]), 'a2': A2.get(S(r[4]), '??'), 'region': S(r[5]), 'eu': S(r[5]) in EU_REG,
        'cat': S(r[6]), 'chipsact': S(r[7]), 'invest': S(r[8]), 'phase': S(r[9]), 'seg': S(r[10]), 'sector': S(r[11]), 'seg2': S(r[12]), 'share': N(r[13]), 'choke': S(r[14]),
        'actors': S(r[15]), 'inputs': split(r[16]), 'outputs': split(r[17]), 'inN': int(N(r[18]) or 0), 'inList': split(r[19]), 'outN': int(N(r[20]) or 0), 'outList': split(r[21]),
        'lead': N(r[22]), 'util': N(r[23]), 'lat': N(r[24]), 'lon': N(r[25]), 'equip': S(r[27]), 'desc': {'cs': S(r[28]), 'en': S(r[29])}})
ws = wb['Propojeni_trasy']; arcs = []
for r in ws.iter_rows(min_row=2, values_only=True):
    if not r[0]: continue
    arcs.append({'id': S(r[0]), 'from': S(r[1]), 'to': S(r[6]), 'cargo': {'cs': S(r[11]), 'en': S(r[12])}, 'phase': S(r[13]), 'days': N(r[14]), 'crit': S(r[15])})
ws = wb['Scenare_vypadku']; scen = []
for r in ws.iter_rows(min_row=2, values_only=True):
    if not r[0]: continue
    scen.append({'id': S(r[0]), 'short': S(r[1]), 'name': S(r[2]), 'severity': S(r[3]), 'lead': N(r[4]), 'cap': N(r[5]), 'disrupted': split(r[6]) if S(r[6]) not in ('—','') else [], 'strained': split(r[7]) if S(r[7]) not in ('—','') else [], 'desc': S(r[8]), 'insight': S(r[9])})
EN = json.loads((HERE / 'data/atlas_en.json').read_text(encoding='utf-8'))   # English texts for CS-only workbook fields
def bi(cs, table): return {'cs': cs, 'en': table.get(cs, cs)}
for n in nodes:
    e = EN['nodes'].get(n['id'], {})
    n['cat'] = bi(n['cat'], EN['cat']); n['region'] = bi(n['region'], EN['region']); n['sector'] = bi(n['sector'], EN['sector'])
    n['chipsact'] = bi(n['chipsact'], EN['chipsact']); n['invest'] = bi(n['invest'], EN['invest'])
    n['choke'] = {'cs': n['choke'], 'en': e.get('choke', n['choke'])}; n['equip'] = {'cs': n['equip'], 'en': e.get('equip', n['equip'])}
    n['inputs'] = {'cs': n['inputs'], 'en': e.get('inputs', n['inputs'])}; n['outputs'] = {'cs': n['outputs'], 'en': e.get('outputs', n['outputs'])}
CITY_EN = {'Drážďany': 'Dresden', 'Vídeň': 'Vienna', 'Katánie': 'Catania', 'Paříž': 'Paris', 'Budapešť': 'Budapest', 'Šanghaj': 'Shanghai', 'Soul': 'Seoul', 'Tokio': 'Tokyo', 'Kjóto': 'Kyoto', 'Hamburk': 'Hamburg', 'Mnichov': 'Munich', 'Praha': 'Prague', 'Singapur': 'Singapore', 'Rožnov p. R.': 'Rožnov p. R.'}
TERM_EN = {'IC substráty': 'IC substrates', 'České polovodičové centrum': 'Czech Semiconductor Centre', 'partneři': 'partners'}
def city_en(s):
    for a, b in CITY_EN.items(): s = s.replace(a, b)
    return s
for n in nodes:
    n['cityEn'] = city_en(n['city']); ae = n['actors']
    for a, b in TERM_EN.items(): ae = ae.replace(a, b)
    n['actorsEn'] = city_en(ae)
for z in scen:
    z['disruptedEn'] = [city_en(x) for x in z['disrupted']]; z['strainedEn'] = [city_en(x) for x in z['strained']]
for z in scen:
    e = EN['scenarios'].get(z['id'], {})
    for k in ('short', 'name', 'severity', 'desc', 'insight'): z[k] = {'cs': z[k], 'en': e.get(k, z[k])}
for n in nodes: n['st'] = 'atlas'            # st = status: atlas (in the Silicon Atlas workbook) · cnsc (CNSC extension, ready for import) · cand (candidate derived from the GR datasets)
for a in arcs: a['st'] = 'atlas'
for z in scen: z['st'] = 'atlas'
N_ATLAS = (len(nodes), len(arcs), len(scen))

# ---- 1. Live Silicon Atlas, 7 Dec 2026 (71 nodes · 119 routes · 12 scenarios): data/atlas_live_2026-12-07.json from tools/make_atlas_live.py –
#         the 28 nodes added since the workbook (+ Penang updated), the 57 new routes and the Malaysia scenario; all status "atlas" (the Atlas owner
#         adopted the CNSC Malaysia extension of 5 Dec 2026 and the candidates Bengaluru, Sanand, HCMC, Tel Aviv, Malta, Porto) ---------------------------
LIVE = json.loads((HERE / 'data/atlas_live_2026-12-07.json').read_text(encoding='utf-8'))
for n in LIVE['nodes']:
    n['st'] = 'atlas'; nodes = [x for x in nodes if x['id'] != n['id']] + [n]
_pairs = {(a['from'], a['to']) for a in arcs}
for a in LIVE['arcs']:
    assert (a['from'], a['to']) not in _pairs, a['id']
    a['st'] = 'atlas'; arcs.append(a); _pairs.add((a['from'], a['to']))
for z in LIVE['scenarios']:
    z['st'] = 'atlas'; scen.append(z)
N_LIVE = (len(LIVE['nodes']), len(LIVE['arcs']), len(LIVE['scenarios']))
# status "cnsc" (CNSC extension prepared for import into the Atlas) stays in the data model for the next extension round; no node carries it at present
CAND_COVERED = {'in-bengaluru': 'bengaluru', 'in-sanand': 'dholera-sanand', 'vn-ho-ci-minovo-mesto': 'hcmc-hanoi', 'il-tel-aviv': 'haifa-tel-aviv', 'mt-malta': 'kirkop', 'pt-maia': 'porto'}   # candidates of 6 Dec now covered by a live node

# ---- 2. Candidate nodes and routes derived from the GR datasets (tools/make_atlas_candidates.py, 6 Dec 2026): data/atlas_cand_src.json –
#         rows in the atlas_src.xlsx column order; no share / lead / utilisation (not estimated), coordinates = city ----------------------------------
CAND = json.loads((HERE / 'data/atlas_cand_src.json').read_text(encoding='utf-8'))
A2.update({'Indie': 'IN', 'Izrael': 'IL', 'Polsko': 'PL', 'Portugalsko': 'PT', 'Slovensko': 'SK', 'Vietnam': 'VN', 'Španělsko': 'ES', 'Norsko': 'NO', 'Malta': 'MT', 'MT': 'MT',
           'Estonsko': 'EE', 'Rumunsko': 'RO', 'Litva': 'LT', 'Slovinsko': 'SI', 'Thajsko': 'TH', 'Filipíny': 'PH', 'Kanada': 'CA', 'Švýcarsko': 'CH', 'Dánsko': 'DK', 'Lotyšsko': 'LV', 'Lucembursko': 'LU', 'Řecko': 'GR'})
CAND_FIX = {'lt-vilnius': {'lat': 54.69, 'lon': 25.28}, 'mt-malta': {'country': 'Malta', 'region': 'Evropa'}}   # GeoNames city centre / country fields missing in the generator table
REG_EN = {'Blízký východ': 'Middle East', 'Jižní Asie': 'South Asia', 'Evropa': 'Europe', 'Východní Asie': 'East Asia', 'Jihovýchodní Asie': 'South-East Asia', 'Severní Amerika': 'North America'}
SEC_EN = {'01 Návrh čipů': '01 Chip design', '03 Zařízení a subsystémy': '03 Equipment & subsystems', '05 Materiály': '05 Materials', '07 Výroba a pouzdření': '07 Manufacturing & packaging', '02 Software': '02 Software', '04 Metrologie': '04 Metrology', '06 Materiály': '06 Materials', '08 Distribuce': '08 Distribution', '09 Aplikace': '09 Applications', '10 Výzkum a politika': '10 R&D & policy'}
CITY_EN.update({'Ho Či Minovo Město': 'Ho Chi Minh City', 'Mnichov': 'Munich', 'Soul': 'Seoul', 'Tokio': 'Tokyo', 'Šanghaj': 'Shanghai'})
def cat_en(s):   # "Kandidát A – skóre 48.8, 38 org., 5 velkých provozů (≥500 zam.)"
    m = re.match(r'Kandidát (\w) – skóre ([\d.]+), (\d+) org\., (\d+) velkých provozů', s)
    return f'Candidate {m[1]} – score {m[2]}, {m[3]} orgs, {m[4]} large sites (≥500 staff)' if m else s
def choke_en(s):   # "Kandidát A: 38 organizací, 7 firem v kritických segmentech, 5 provozů ≥500 zam. (…), 20 poboček zahraničních skupin, 17 událostí v radaru"
    m = re.match(r'Kandidát (\w): (\d+) organizací, (\d+) firem v kritických segmentech, (\d+) provozů ≥500 zam\.(?: \((.*)\))?, (\d+) poboček zahraničních skupin, (\d+) událostí v radaru$', s, re.S)
    if not m: return s
    big = f' ({m[5]})' if (m[5] or '').strip() else ''
    return f'Candidate {m[1]}: {m[2]} organisations, {m[3]} firms in critical segments, {m[4]} sites ≥500 staff{big}, {m[6]} branches of foreign groups, {m[7]} events in the radar'
def crit_en(s):   # "kandidát (7 provozů, max. váha 2.5)"
    m = re.match(r'kandidát \((\d+) provozů, max\. váha ([\d.]+)\)', s)
    return f'candidate ({m[1]} sites, max. weight {m[2]})' if m else s
ids = {n['id'] for n in nodes}
cand_nodes = []
for r in CAND['nodes']:
    fx = CAND_FIX.get(S(r[0]), {}); country = fx.get('country', S(r[4])); region = fx.get('region', S(r[5]))
    if S(r[0]) in ids or S(r[0]) in CAND_COVERED: continue   # a city that became a confirmed node since the candidate run is not listed twice
    ch = S(r[14]).replace(' ()', '')
    cand_nodes.append({'id': S(r[0]), 'n': {'cs': S(r[1]), 'en': city_en(S(r[2]))}, 'city': S(r[3]), 'country': country, 'a2': A2.get(country, '??'), 'region': {'cs': region, 'en': REG_EN.get(region, region)}, 'eu': region in EU_REG,
        'cat': {'cs': S(r[6]), 'en': cat_en(S(r[6]))}, 'chipsact': {'cs': '—', 'en': '—'}, 'invest': {'cs': '—', 'en': '—'}, 'phase': S(r[9]), 'seg': S(r[10]), 'sector': {'cs': S(r[11]), 'en': SEC_EN.get(S(r[11]), S(r[11]))}, 'seg2': S(r[12]),
        'share': None, 'choke': {'cs': ch, 'en': choke_en(ch)}, 'actors': S(r[15]), 'inputs': {'cs': split(r[16]), 'en': split(r[16])}, 'outputs': {'cs': split(r[17]), 'en': split(r[17])},
        'inN': int(N(r[18]) or 0), 'inList': split(r[19]), 'outN': int(N(r[20]) or 0), 'outList': split(r[21]), 'lead': None, 'util': None, 'lat': fx.get('lat', N(r[24])), 'lon': fx.get('lon', N(r[25])),
        'equip': {'cs': S(r[27]), 'en': S(r[27])}, 'desc': {'cs': S(r[28]), 'en': S(r[29])}, 'st': 'cand', 'cityEn': city_en(S(r[3])), 'actorsEn': city_en(S(r[15]))})
nodes += cand_nodes
ids = {n['id'] for n in nodes}
cand_arcs = []
for r in CAND['arcs']:
    f, t = CAND_COVERED.get(S(r[1]), S(r[1])), CAND_COVERED.get(S(r[6]), S(r[6]))   # candidate routes of an adopted city attach to its live node
    if f == t or (f, t) in _pairs or f not in ids or t not in ids: continue
    cand_arcs.append({'id': f'cand-{f}-{t}', 'from': f, 'to': t, 'cargo': {'cs': S(r[11]), 'en': S(r[12])}, 'phase': S(r[13]), 'days': None, 'crit': 'kandidát', 'note': {'cs': S(r[15]), 'en': crit_en(S(r[15]))}, 'st': 'cand'})
    _pairs.add((f, t))
arcs += cand_arcs
# route counts and lists per node from the merged route list (confirmed routes; candidate routes counted separately)
_byid = {n['id']: n for n in nodes}
for n in nodes:
    _in = [a for a in arcs if a['st'] != 'cand' and a['to'] == n['id']]; _out = [a for a in arcs if a['st'] != 'cand' and a['from'] == n['id']]
    n['inN'] = len(_in); n['outN'] = len(_out)
    n['inList'] = [f"{_byid[a['from']]['city']} ({a['cargo']['cs']})" for a in _in]; n['outList'] = [f"{_byid[a['to']]['city']} ({a['cargo']['cs']})" for a in _out]
    n['inC'] = sum(1 for a in arcs if a['st'] == 'cand' and a['to'] == n['id']); n['outC'] = sum(1 for a in arcs if a['st'] == 'cand' and a['from'] == n['id'])
bad = [a['id'] for a in arcs if a['from'] not in ids or a['to'] not in ids]
assert not bad, bad
assert not [n['id'] for n in nodes if n['lat'] is None or n['lon'] is None], 'node without coordinates'
cnt = {s: sum(1 for n in nodes if n['st'] == s) for s in ('atlas', 'cnsc', 'cand')}
out = {'read': LIVE['read'], 'src': LIVE['src'], 'url': 'https://silicon-atlas.ai.studio/', 'workbook': {'read': '2026-11-29', 'src': 'Silicon Atlas (CNSC) – critical nodes & routes workbook, 29 Nov 2026', 'n': N_ATLAS},
       'live': {'read': LIVE['read'], 'src': LIVE['src'], 'note': LIVE.get('note'), 'n': N_LIVE}, 'cand': {'read': CAND.get('read'), 'src': 'CNSC – candidate nodes and routes derived from the GR country datasets (tools/make_atlas_candidates.py)', 'n': (len(cand_nodes), len(cand_arcs))},
       'counts': cnt, 'nodes': nodes, 'arcs': arcs, 'scenarios': scen}
(HERE / 'data/atlas.json').write_text(json.dumps(out, ensure_ascii=False), encoding='utf-8')
print('nodes', len(nodes), cnt, 'arcs', len(arcs), {s: sum(1 for a in arcs if a['st'] == s) for s in ('atlas', 'cnsc', 'cand')}, 'scenarios', len(scen), 'unknown a2', [n['id'] for n in nodes if n['a2']=='??'])
