# Silicon Atlas critical nodes → data/atlas.json (nodes, arcs, scenarios). Source: data/atlas_src.xlsx (CNSC workbook, Silicon Atlas export)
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
ids = {n['id'] for n in nodes}
bad = [a['id'] for a in arcs if a['from'] not in ids or a['to'] not in ids]
assert not bad, bad
out = {'read': '2026-11-29', 'src': 'Silicon Atlas (CNSC) – critical nodes & routes workbook, 29 Nov 2026', 'url': 'https://silicon-atlas.ai.studio/', 'nodes': nodes, 'arcs': arcs, 'scenarios': scen}
(HERE / 'data/atlas.json').write_text(json.dumps(out, ensure_ascii=False), encoding='utf-8')
print('nodes', len(nodes), 'arcs', len(arcs), 'scenarios', len(scen), 'unknown a2', [n['id'] for n in nodes if n['a2']=='??'])
