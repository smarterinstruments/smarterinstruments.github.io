#!/usr/bin/env python3
"""Public hub of the Global and EU Semiconductor Value Chain Radar.
map template (global/map/template.html) + world/europe geometry + global_index.json (+ per-region meta.json) -> hub/index.html
Public rules: no private (claude.ai) links; click = country card when one exists, else public radar; regions without a public page show numbers only."""
import json, pathlib, re, sys, urllib.request
HUB = pathlib.Path(__file__).resolve().parent.parent
DATA = HUB / 'tools' / 'data'                      # world.json, europe.json, esra.json (gen_eu.mjs / gen_esra.mjs in the sandbox global/map), global_index_src.json
BRAND = 'Global and EU Semiconductor Value Chain Radar'
CARDS = {}   # 29 Nov 2026: region cards and map clicks open the live radar directly; the Saxony one-pager stays reachable at /sn/ (LinkedIn card QR) but is no longer the hub's click target
META = {'DE-SN': '/home/claude/saxony-radar/meta.json'}                 # per-region meta.json written by the radar builds (local path or URL)

# ESRA – European Semiconductor Regions Alliance, member regions per country (esra-org.eu, read 17 Nov 2026; 44 regions)
ESRA_URL = 'https://www.esra-org.eu/'
ESRA = {
 'DE': ['Baden-Württemberg', 'Bavaria', 'Hamburg', 'Hesse', 'Lower Saxony', 'North Rhine-Westphalia', 'Saarland', 'Saxony', 'Saxony-Anhalt', 'Schleswig-Holstein', 'Thuringia'],
 'ES': ['Andalusia', 'Basque Country', 'Catalonia', 'Madrid', 'Valencia'],
 'FR': ['Auvergne-Rhône-Alpes', 'Île-de-France', 'Occitanie', 'Région SUD – Provence-Alpes-Côte d\'Azur'],
 'NL': ['Flevoland', 'Gelderland', 'North Brabant', 'Overijssel'],
 'IT': ['Lombardy', 'Piemonte', 'Sicily'], 'CZ': ['South Moravia', 'Pilsen', 'Zlín'], 'FI': ['Helsinki', 'Tampere', 'Oulu'],
 'AT': ['Carinthia', 'Styria'], 'PT': ['Centro', 'Norte'], 'SE': ['Östergötland', 'Skåne'],
 'BE': ['Flanders'], 'SK': ['Bratislava'], 'PL': ['Pomerania'], 'IE': ['Ireland'], 'GB': ['Wales'],
}
ESRA_STATE = {'DE-SN': {'member': True, 'since': 2023, 'role': 'initiator'}, 'DE-BY': {'member': True, 'since': 2023}, 'DE-BW': {'member': True, 'since': 2023}}
idx = json.loads((DATA / 'global_index_src.json').read_text(encoding='utf-8'))
idx['esra'] = {'url': ESRA_URL, 'total': sum(len(v) for v in ESRA.values()), 'chair2026': 'Catalonia', 'byCountry': ESRA}
for r in idx['regions']:
    u = r.get('url') or ''
    if 'claude.ai' in u or not r.get('public'):            # private artifacts / internal previews: numbers only
        r['url'] = None; r.pop('preview', None)
    r['card'] = CARDS.get(r['id'])
    if r.get('level') == 'state': r['esra'] = ESRA_STATE.get(r['id'], {'member': False})
    else: r['esra'] = {'n': len(ESRA.get(r['a2'], [])), 'regions': ESRA.get(r['a2'], [])}
    m = META.get(r['id'])
    if m:                                                   # refresh counts from the radar's own meta.json
        mj = json.loads(pathlib.Path(m).read_text(encoding='utf-8')) if not m.startswith('http') else json.load(urllib.request.urlopen(m))
        for k in ('edition', 'updated', 'orgs', 'verified', 'active31', 'news', 'events', 'ipcei', 'ipcei_ast', 'chipsact', 'seg'):
            if k in mj: r[k] = mj[k]
        if mj.get('url'): r['url'] = mj['url']
_ogi_regs = json.loads((DATA / 'orgs_index.json').read_text(encoding='utf-8'))['regions']   # FTE aggregates per radar (tools/make_orgs_index.py)
for r in idx['regions']:
    q = _ogi_regs.get(r['id'])
    if q and q.get('fteN'): r['fte'], r['fteN'], r['fteE'] = q['fte'], q['fteN'], q.get('fteE', 0)
idx['brand'] = BRAND
(HUB / 'global_index.json').write_text(json.dumps(idx, ensure_ascii=False, indent=1), encoding='utf-8')

T = (HUB / 'tools' / 'template.html').read_text(encoding='utf-8')
def J(o): return json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
for tok, f in [('/*__WORLD__*/', 'world.json'), ('/*__EUROPE__*/', 'europe.json'), ('/*__ESRA__*/', 'esra.json')]:
    assert T.count(tok) == 1, tok; T = T.replace(tok, J(json.loads((DATA / f).read_text(encoding='utf-8'))))
# markers → organisation cards in the radars (tools/match_cards.py): p.card / p.q, pilot-line sites, IPCEI participants, actors of critical nodes
import match_cards
_pts = json.loads((DATA / 'points.json').read_text(encoding='utf-8'))
_cardStats = match_cards.apply(_pts, json.loads((DATA / 'orgs_index.json').read_text(encoding='utf-8'))['orgs'], idx['regions'], json.loads((DATA / 'atlas.json').read_text(encoding='utf-8'))['nodes'])
# FOAK markers → owner group (8 Dec 2026, workflow "from the map straight to the whole network"): a FOAK point gets grp when a capacity
# line of a group sits in the same city and carries the FOAK's first name token (ESMC → TSMC, Infineon Dresden → Infineon, …)
def _nrm(s): return re.sub(r'[^a-z0-9]+', '', (s or '').lower())
_capp = [q for q in _pts['points'] if q.get('l') == 'cap' and q.get('grp')]
for _p in _pts['points']:
    if _p.get('l') != 'foak': continue
    _tok = _nrm(re.split(r'[\s–-]+', (_p.get('n') or '').strip())[0])
    if len(_tok) < 3: continue
    for _q in _capp:
        if _q.get('a2') == _p.get('a2') and _nrm(_q.get('city')) == _nrm(_p.get('city')) and _tok in _nrm(_q.get('n')):
            _p['grp'] = _q['grp']; break
print('FOAK → group:', {q['id']: q['grp'] for q in _pts['points'] if q.get('l') == 'foak' and q.get('grp')})
print('cards:', ' '.join(f'{k}={v}' for k, v in sorted(_cardStats.items())))
assert T.count('/*__POINTS__*/') == 1; T = T.replace('/*__POINTS__*/', J(_pts))
assert T.count('/*__INDEX__*/') == 1; T = T.replace('/*__INDEX__*/', J(idx))

# GR tabs (overview, event calendar, main players, SVC start-ups, top movers, sources) – block from tools/gr_block.html, data from tools/data/gr_data.json
GRB = (HUB / 'tools' / 'gr_block.html').read_text(encoding='utf-8')
def seg(name):
    m = re.search(r'<!--%s-->\n?(.*?)<!--/%s-->' % (name, name), GRB, re.S); assert m, name; return m.group(1)
gr = json.loads((DATA / 'gr_data.json').read_text(encoding='utf-8'))
gr['atlas'] = json.loads((DATA / 'atlas.json').read_text(encoding='utf-8'))   # Silicon Atlas critical nodes, routes, scenarios (tools/make_atlas.py)
gr['ipcei'] = json.loads((DATA / 'ipcei.json').read_text(encoding='utf-8'))   # IPCEI participants from public lists (tools/make_ipcei.py)
gr['calls'] = json.loads((DATA / 'calls.json').read_text(encoding='utf-8'))
ogi = json.loads((DATA / 'orgs_index.json').read_text(encoding='utf-8'))   # cross-radar organisation index (tools/make_orgs_index.py)
# ---- partner search (2 Dec 2026): ESRA member region per organisation where the seat is known – CZ/NL from the NUTS mapping of
# make_regions.py, Saxony / Bavaria radars by seat city (lists below); everything else stays empty ("–") until the country radars map
# cities to NUTS. The served copy <hub>/orgs_index.json carries the field; tools/data/orgs_index.json stays as make_orgs_index.py wrote it.
_regs = json.loads((DATA / 'regions.json').read_text(encoding='utf-8'))
_ESRA = {e['id'] for e in _regs['esra']}
_org_reg = {}
for _c in _regs.get('countries', []):
    for _g in _c['regions']:
        if _g['id'] in _ESRA:
            for _o in _g['orgs']: _org_reg[(_c['cc'], _o['id'])] = _g['id']
SAXON_CITIES = {'Dresden', 'Chemnitz', 'Leipzig', 'Freiberg', 'Radebeul', 'Görlitz', 'Zwickau', 'Plauen', 'Bautzen', 'Meißen', 'Meissen', 'Pirna', 'Riesa', 'Coswig', 'Freital', 'Moritzburg',
    'Ottendorf-Okrilla', 'Radeberg', 'Großröhrsdorf', 'Kamenz', 'Hoyerswerda', 'Zittau', 'Löbau', 'Mittweida', 'Limbach-Oberfrohna', 'Hartha', 'Dippoldiswalde', 'Glashütte', 'Rabenau', 'Wilsdruff',
    'Kesselsdorf', 'Kreischa', 'Malschwitz', 'Oederan', 'Rossau', 'Annaberg-Buchholz', 'Aue', 'Schwarzenberg', 'Markkleeberg', 'Taucha', 'Torgau', 'Wurzen', 'Grimma', 'Delitzsch', 'Eilenburg',
    'Weinböhla', 'Niederau', 'Klipphausen', 'Nossen', 'Döbeln', 'Roßwein', 'Lichtenstein', 'Stollberg', 'Oelsnitz', 'Reichenbach', 'Auerbach', 'Treuen', 'Falkenstein', 'Thalheim', 'Penig',
    'Burgstädt', 'Frankenberg', 'Flöha', 'Olbernhau', 'Marienberg', 'Sebnitz', 'Bischofswerda', 'Radeburg', 'Ebersbach', 'Heidenau', 'Dohna', 'Königsbrück', 'Großenhain', 'Arnsdorf',
    'Bannewitz', 'Hohenstein-Ernstthal', 'Markranstädt', 'Waldheim', 'Boxdorf', 'Ottendorf', 'Wildenfels', 'Crimmitschau', 'Werdau', 'Glauchau', 'Meerane', 'Oschatz', 'Borna', 'Schkeuditz'}
BAVARIAN_CITIES = {'München', 'Munich', 'Regensburg', 'Nürnberg', 'Nuremberg', 'Erlangen', 'Augsburg', 'Ingolstadt', 'Würzburg', 'Fürth', 'Landshut', 'Freising', 'Garching', 'Unterhaching',
    'Oberhaching', 'Neubiberg', 'Ottobrunn', 'Taufkirchen', 'Hallbergmoos', 'Ismaning', 'Aschheim', 'Kirchheim', 'Puchheim', 'Germering', 'Gilching', 'Starnberg', 'Martinsried', 'Planegg',
    'Gräfelfing', 'Grünwald', 'Unterföhring', 'Dachau', 'Olching', 'Fürstenfeldbruck', 'Wasserburg', 'Rosenheim', 'Traunstein', 'Burghausen', 'Deggendorf', 'Passau', 'Straubing', 'Kempten',
    'Memmingen', 'Lindau', 'Neu-Ulm', 'Bamberg', 'Bayreuth', 'Coburg', 'Hof', 'Schweinfurt', 'Aschaffenburg', 'Kahl am Main', 'Erding', 'Ebersberg', 'Poing', 'Vaterstetten', 'Haar', 'Weßling',
    'Wessling', 'Oberpfaffenhofen', 'Gauting', 'Penzberg', 'Weilheim', 'Landsberg', 'Kaufbeuren', 'Günzburg', 'Donauwörth', 'Neuburg', 'Pfaffenhofen', 'Kelheim', 'Amberg', 'Weiden', 'Schwandorf',
    'Cham', 'Wackersdorf', 'Regenstauf', 'Neumarkt', 'Ansbach', 'Schwabach', 'Roth', 'Herzogenaurach', 'Forchheim', 'Lauf', 'Hersbruck', 'Feucht', 'Zirndorf', 'Pullach', 'Sauerlach',
    'Holzkirchen', 'Miesbach', 'Geretsried', 'Wolfratshausen', 'Oberschleißheim', 'Unterschleißheim', 'Eching', 'Neufahrn', 'Moosburg', 'Dingolfing', 'Altötting', 'Mühldorf', 'Waldkraiburg',
    'Burgkirchen', 'Trostberg', 'Vilshofen', 'Plattling', 'Regen', 'Zwiesel', 'Eggenfelden', 'Pfarrkirchen', 'Landau an der Isar', 'Kaufering', 'Feldkirchen', 'Kolbermoor', 'Prien',
    'Traunreut', 'Bad Reichenhall', 'Berchtesgaden', 'Schongau', 'Peißenberg', 'Murnau', 'Garmisch-Partenkirchen', 'Oberammergau', 'Füssen', 'Marktoberdorf', 'Immenstadt', 'Sonthofen',
    'Oberstdorf', 'Nördlingen', 'Dillingen', 'Lauingen', 'Friedberg', 'Königsbrunn', 'Bobingen', 'Schwabmünchen', 'Gersthofen', 'Neusäß', 'Stadtbergen', 'Meitingen', 'Wertingen', 'Diedorf'}
def _city(o):
    return re.sub(r'\s*\(\w+\)$', '', o.get('city') or '').strip()
for _o in ogi['orgs']:
    e = _org_reg.get((_o['r'], _o['id'])) or _org_reg.get((_o['cc'], _o['id']))
    if not e and _o['r'] == 'DE-SN' and _city(_o) in SAXON_CITIES: e = 'DED'
    if not e and _o['r'] == 'DE-BY' and _city(_o) in BAVARIAN_CITIES: e = 'DE2'
    if e: _o['esra'] = e
print('ESRA region set for', sum(1 for o in ogi['orgs'] if o.get('esra')), 'organisations')
# ---- capacities per organisation (7 Dec 2026): facilities of the capacity layer (tools/make_capacities.py) joined by radar + organisation id –
# ck = kinds (fab · osat · test · wafer · research), cn = facilities, cnw = at least one new facility (announced · construction · ramp).
# The Organisations tab filters on them (#tab=orgs&ok=<kind>); the Pillar I points of the hub ('hub-*') have no organisation record and stay out.
_capi = json.loads((DATA / 'capacities_src.json').read_text(encoding='utf-8'))['items']
_byo = {(o['r'], o['id']): o for o in ogi['orgs']}
_capn = 0
_fl = json.loads((DATA / 'fab_lines.json').read_text(encoding='utf-8'))
_grp = {ok: g for g, gd in _fl['groups'].items() for ok in gd['orgs']}   # organisation → group (fab lines in the OECD sense, 8 Dec 2026)
for _it in _capi:
    _pre = 'cap-' + _it['rid'].lower() + '-'
    _o = _byo.get((_it['rid'], _it.get('oid') or _it['id'][len(_pre):])) if _it['id'].startswith(_pre) else None   # oid = owning organisation of a fab line
    if not _o: continue
    _o.setdefault('ck', []); _o['cn'] = _o.get('cn', 0) + 1; _capn += 1
    if _it['kind'] not in _o['ck']: _o['ck'].append(_it['kind'])
    if _it['status'] in ('announced', 'construction', 'ramp'): _o['cnw'] = 1
    if _it.get('line'):   # cl = fab lines listed one by one (OECD sense); fl = the lines themselves for the expandable list in the Organisations tab (8 Dec 2026)
        _o['cl'] = _o.get('cl', 0) + 1
        _ln = {'l': _it['line'], 'c': _it['city'], 'a2': _it['a2'], 'k': _it['kind'], 'st': _it.get('oecd') or ''}
        for _k, _v in (('w', _it.get('wafer')), ('nd', _it.get('node')), ('u', _it.get('u'))):
            if _v: _ln[_k] = _v
        _o.setdefault('fl', []).append(_ln)
for (_r, _i), _o in _byo.items():
    if (_r + ':' + _i) in _grp: _o['grp'] = _grp[_r + ':' + _i]
print('capacities joined:', _capn, 'facilities on', sum(1 for o in ogi['orgs'] if o.get('ck')), 'organisations;', sum(1 for o in ogi['orgs'] if o.get('cl')), 'with fab lines,', sum(1 for o in ogi['orgs'] if o.get('grp')), 'in groups')
# ---- groups view (8 Dec 2026, "pohled po skupinách"): every group of fab_lines.json with ALL its lines, including the group-level lines
# (GRP:<group>) that have no organisation in the radars and therefore no row in the Organisations list – the only text view of the whole layer.
_ST = {'in-production': 0, 'under construction': 1, 'planned': 2}; _KO = {'fab': 0, 'osat': 1, 'test': 2, 'wafer': 3, 'research': 4}
ogi['groups'] = []
for _g, _gd in _fl['groups'].items():
    _ls = []
    for _ln in _fl['lines']:
        if _ln.get('grp') != _g: continue
        _rid, _oid = _ln['org'].split(':', 1)
        _e = {'l': _ln['line'], 'c': _ln['city'], 'a2': _ln['a2'], 'k': _ln['kind'], 'st': _ln['oecd']}
        for _k, _v in (('w', _ln.get('wafer')), ('nd', _ln.get('node')), ('u', _ln.get('src')), ('y', _ln.get('year'))):
            if _v: _e[_k] = _v
        if _rid != 'GRP' and (_rid, _oid) in _byo: _e['o'] = _rid + '/' + _oid
        _ls.append(_e)
    _ls.sort(key=lambda e: (_ST.get(e['st'], 9), _KO.get(e['k'], 9), e['a2'], e['c'], e['l']))
    _orgs = [{'r': _r, 'id': _i, 'n': _byo[(_r, _i)]['n']} for _r, _i in (ok.split(':', 1) for ok in _gd.get('orgs', [])) if (_r, _i) in _byo]
    ogi['groups'].append({'g': _g, 'n': _fl.get('grp_names', {}).get(_g) or _gd.get('name') or _g, 'hq': _gd.get('hq_a2') or _gd.get('hq') or '', 'model': _gd.get('model') or '',
                          'src': _gd.get('src') or '', 'year': _gd.get('year'), 'note': _gd.get('note') or '', 'orgs': _orgs, 'nofab': len(_gd.get('nofab') or []), 'lines': _ls})
ogi['groups'].sort(key=lambda x: (-len(x['lines']), x['n']))
print('groups view:', len(ogi['groups']), 'groups,', sum(len(x['lines']) for x in ogi['groups']), 'lines,', sum(1 for x in ogi['groups'] for e in x['lines'] if not e.get('o')), 'without a radar organisation')
(HUB / 'orgs_index.json').write_text(json.dumps(ogi, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
FTE_N = sum(1 for o in ogi['orgs'] if o.get('fte') is not None)
gr['regions'] = json.loads((DATA / 'regions.json').read_text(encoding='utf-8'))   # ESRA regional footprint (tools/make_regions.py)
gr['regions']['countries'] = []   # country region cards (CZ, NL) withdrawn 2 Dec 2026 – not shown and not embedded
gr['segments'] = [{'id': k, 'cs': v[0], 'en': v[1], 'de': v[2]} for k, v in {'design': ('Návrh čipů a IP', 'Chip design & IP', 'Chipdesign & IP'), 'software': ('Software pro čipy', 'Software for chips', 'Software für Chips'), 'equipment': ('Zařízení', 'Equipment', 'Anlagen'), 'metrology': ('Metrologie', 'Metrology', 'Metrologie'), 'subsystems': ('Subsystémy a služby', 'Subsystems & services', 'Subsysteme & Dienstleistungen'), 'materials': ('Materiály', 'Materials', 'Materialien'), 'fab': ('Výroba a pouzdření', 'Fab & packaging', 'Fertigung & Packaging'), 'distribution': ('Distribuce', 'Distribution', 'Distribution'), 'downstream': ('Aplikace a systémy', 'Applications & systems', 'Anwendungen & Systeme'), 'ecosystem': ('Výzkum, dovednosti, klastry', 'Research, skills & clusters', 'Forschung, Kompetenzen & Cluster')}.items()]   # calls, cut-offs and tenders with deadlines (programme pages, call documents, TED)
# newsletters generated by tools/build_newsletter.py into <hub>/newsletter/<id>/<edition>.{json,<lang>.html,<lang>.md} – listed in the Newsletter tab
_nls = []
for _j in sorted((HUB / 'newsletter').glob('*/*.json')):
    _n = json.loads(_j.read_text(encoding='utf-8')); _ed = _j.stem
    _langs = [l for l in ('cs', 'en', 'de') if (_j.parent / f'{_ed}.{l}.html').exists()]
    _rid = {'cz': 'CZ', 'nl': 'NL', 'de-by': 'DE-BY', 'de-sn': 'DE-SN'}.get(_n['radar'], _n['radar'].upper())
    _reg = next((r for r in idx['regions'] if r['id'] == _rid), None)
    _scope = _n.get('scope')
    _nls.append({'id': _n['radar'], 'scope': _scope, 'rid': '' if _scope else _rid, 'nRadars': len(_n.get('radars') or []), 'name': _n.get('name') or (_reg or {}).get('name') or {'cs': _rid, 'en': _rid, 'de': _rid}, 'edition': _n['edition'], 'updated': _n['updated'], 'days': _n['period_days'],
                 'radarUrl': _n.get('radar_url') or '', 'langs': _langs, 'base': f'newsletter/{_j.parent.name}/{_ed}', 'top': len(_n.get('top') or []), 'items': sum(len(v) for v in (_n.get('segments') or {}).values()),
                 'calls': len(_n.get('calls') or []), 'cal': len(_n.get('calendar') or []), 'segs': len(_n.get('segments') or {}), 'topFirst': ((_n.get('top') or [{}])[0].get('lang') or {}), 'topOrg': (_n.get('top') or [{}])[0].get('org') or ''})
_ORDER = {'world': 0, 'europe': 1, 'americas': 2, 'asia': 3}
gr['newsletters'] = sorted(_nls, key=lambda n: (0 if n['scope'] else 1, _ORDER.get(n['scope'], 9), n['updated'] and -int(n['updated'].replace('-', ''))))
gr['subscribeUrl'] = gr['meta'].get('subscribeUrl', '')

# ---- bottlenecks, phase 1 (2 Dec 2026): indication per taxonomy code from the Silicon Atlas critical nodes (global share in the node's
# own category, lead time, utilisation, chokepoint text) joined with the EU27 supplier presence of the organisation index. Transparent rule,
# no scoring model: red = dominant non-EU node >= 60 % and (fewer than 20 EU27 organisations in the index, or >= 50 % of them branches of
# foreign groups, or no EU node in the Atlas) and no EU node >= 50 % in the same code; amber = dominant non-EU node 30-59 % or >= 60 % with EU alternatives; low = below 30 %; eu = European chokepoint (EU27 node
# >= 50 %, no non-EU node >= 30 %). Shares are per node category, not per code (two EU nodes of 2.1 add up above 100 %). Nothing is estimated.
EU27 = {'AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE'}
_eu_orgs = [o for o in ogi['orgs'] if o['cc'] in EU27]
_ix = {}
for _o in _eu_orgs:
    _c = _o.get('code') or ''
    if not _c: continue
    _b = _ix.setdefault(_c, {'n': 0, 'cc': set(), 'foreign': 0, 'typed': 0, 'fte': 0})
    _b['n'] += 1; _b['cc'].add(_o['cc'])
    if _o.get('otype'): _b['typed'] += 1
    if _o.get('otype') == 'branch of foreign group': _b['foreign'] += 1
    _b['fte'] += _o.get('fte') or 0
def _nd(n):
    return {'id': n['id'], 'n': n['n'], 'a2': n['a2'], 'eu': n['a2'] in EU27, 'share': n.get('share'), 'lead': n.get('lead'), 'util': n.get('util'), 'choke': n.get('choke'), 'cat': n.get('cat'), 'city': n.get('city'), 'cityEn': n.get('cityEn')}
_bt = []
_atl = [n for n in gr['atlas']['nodes'] if n.get('st', 'atlas') != 'cand']   # bottleneck signal: Atlas nodes + CNSC extension only – candidates from the radars carry no share
for _code in sorted({n['seg'] for n in _atl}, key=lambda c: [int(x) if x.isdigit() else 99 for x in c.split('.')]):
    _ns = [n for n in _atl if n['seg'] == _code]
    _non = sorted([n for n in _ns if n['a2'] not in EU27], key=lambda n: -(n.get('share') or 0))
    _eu = sorted([n for n in _ns if n['a2'] in EU27], key=lambda n: -(n.get('share') or 0))
    _dom = _non[0] if _non else None
    _i = _ix.get(_code, {'n': 0, 'cc': set(), 'foreign': 0, 'typed': 0, 'fte': 0})
    _fp = round(_i['foreign'] / _i['typed'] * 100) if _i['typed'] else None   # share of foreign-group branches among organisations with a stated type
    _ds = (_dom or {}).get('share') or 0
    _euStrong = bool(_eu) and (_eu[0].get('share') or 0) >= 50   # the EU holds a chokepoint of its own in the same code (another product of the category)
    if _dom and _ds >= 60 and (_i['n'] < 20 or (_fp or 0) >= 50 or not _eu) and not _euStrong: _flag = 'red'
    elif _dom and _ds >= 30: _flag = 'amber'
    elif _dom: _flag = 'low'
    elif _eu and (_eu[0].get('share') or 0) >= 50: _flag = 'eu'
    else: _flag = 'none'
    _bt.append({'code': _code, 'flag': _flag, 'dom': _nd(_dom) if _dom else None, 'nonEU': [_nd(n) for n in _non[1:]], 'euNodes': [_nd(n) for n in _eu],
                'ix': {'n': _i['n'], 'countries': len(_i['cc']), 'foreign': _i['foreign'], 'typed': _i['typed'], 'foreignPct': _fp, 'fte': _i['fte']}})
_ORDER_F = {'red': 0, 'amber': 1, 'low': 2, 'none': 3, 'eu': 4}
_bt.sort(key=lambda r: (_ORDER_F[r['flag']], -((r['dom'] or {}).get('share') or 0), r['code']))
_thin = []
for _code, _i in sorted(_ix.items(), key=lambda kv: kv[1]['n']):
    _fp = round(_i['foreign'] / _i['typed'] * 100) if _i['typed'] else None
    if _i['n'] < 20 or (_fp or 0) >= 50:
        _thin.append({'code': _code, 'n': _i['n'], 'countries': len(_i['cc']), 'foreign': _i['foreign'], 'typed': _i['typed'], 'foreignPct': _fp, 'fte': _i['fte']})
_euChoke = sorted([_nd(n) for n in _atl if (n.get('share') or 0) >= 30 and (n['a2'] in EU27 or n['a2'] in ('GB', 'CH', 'NO'))], key=lambda n: -(n['share'] or 0))
_sria = json.loads((DATA / 'sria_coverage.json').read_text(encoding='utf-8'))
_flag_of = {r['code']: r['flag'] for r in _bt}
_thin_codes = {t['code'] for t in _thin}
_ORDER_W = {'red': 0, 'amber': 1, 'eu': 2, 'low': 3, 'none': 4}
for _ch in _sria['chapters']:
    _ch['flags'] = {c: _flag_of.get(c, '') for c in _ch['codes']}
    _ch['thin'] = [c for c in _ch['codes'] if c in _thin_codes]
    _fl = [f for f in _ch['flags'].values() if f]
    _ch['worst'] = min(_fl, key=lambda f: _ORDER_W.get(f, 9)) if _fl else ''
    _ch['ix'] = sum(_ix.get(c, {'n': 0})['n'] for c in _ch['codes'])
gr['sria'] = _sria
_feed = json.loads((DATA / 'invest_feed.json').read_text(encoding='utf-8'))   # follow-on investment feed (tools/make_invest_feed.py) – served as <hub>/invest_feed.json, loaded on demand
(HUB / 'invest_feed.json').write_text(json.dumps(_feed, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
gr['investFeedMeta'] = {'read': _feed.get('read'), 'n': len(_feed.get('items', [])), 'linked': _feed.get('stats', {}).get('linked', 0)}
gr['bottle'] = {'codes': ogi.get('codes', {}), 'rows': _bt, 'thin': _thin, 'euChoke': _euChoke, 'euOrgs': len(_eu_orgs), 'euCountries': len({o['cc'] for o in _eu_orgs}),
                'untyped': sum(1 for o in _eu_orgs if not o.get('otype')), 'collecting': sum(1 for r in idx['regions'] if r.get('status') == 'collecting'),
                'atlasRead': gr['atlas'].get('read'), 'atlasUrl': gr['atlas'].get('url'), 'indexRead': ogi.get('read')}
print('bottlenecks:', {f: sum(1 for r in _bt if r['flag'] == f) for f in _ORDER_F}, 'thin', len(_thin), 'EU chokepoints', len(_euChoke))
js = seg('GR_JS'); assert js.count('/*__GR__*/') == 1; js = js.replace('/*__GR__*/', J(gr))

# "How to read" – newest data per layer (period / source / date read), generated from the data files so the table cannot drift from the page
def _rd(f, k='read'):
    return json.loads((DATA / f).read_text(encoding='utf-8')).get(k)
pts = json.loads((DATA / 'points.json').read_text(encoding='utf-8'))
nP = {}
for q in pts['points']: nP[q['l']] = nP.get(q['l'], 0) + 1
capS = pts['layers'].get('cap', {}).get('stats', {}); capN = sum(capS.get('status', {}).get(k, 0) for k in ('announced', 'construction', 'ramp'))
regs = [r for r in idx['regions'] if r.get('status') in ('live', 'preview', 'pilot')]
eds = sorted({r.get('edition') for r in regs if r.get('edition')}); latest_reg = max(r.get('updated', '') for r in regs)
coll = [r for r in idx['regions'] if r.get('status') == 'collecting']
ipc = gr['ipcei']; nIp = len({q['id'] for q in ipc.get('participants', [])}); nSites = len(ipc.get('participants', [])); nAst = len(ipc.get('astNoSite', []))
su = gr['startups']; nEic = sum(1 for s in su if s.get('eic'))
evs = gr['events']; evMax = max(e.get('d', '') for e in evs)[:4]
L3 = lambda cs, en, de=None: {'cs': cs, 'en': en, 'de': de or en}
_ac = gr['atlas'].get('counts') or {}
_al = gr['atlas'].get('live') or {}; _cand = gr['atlas'].get('cand') or {}
_cx = lambda f: f.format(_ac.get('cnsc', 0)) if _ac.get('cnsc') else ''
_nr = sum(1 for a in (gr['atlas'].get('arcs') or []) if a.get('st', 'atlas') == 'atlas')
def _dp(d):
    y, m, dd = (d or '').split('-') if d and d.count('-') == 2 else ('', '', '')
    return y, m, dd
_d_cs = lambda d: (lambda y, m, dd: f"{int(dd)}. {int(m)}. {y}" if y else '')(*_dp(d))
_d_en = lambda d: (lambda y, m, dd: f"{int(dd)} {['', 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][int(m)]} {y}" if y else '')(*_dp(d))
_d_de = lambda d: (lambda y, m, dd: f"{int(dd)}.{int(m)}.{y}" if y else '')(*_dp(d))
HOWTO = [
 {'layer': L3('Regionální radary – karty a KPI lišta', 'Regional radars – cards and KPI strip', 'Regionale Radare – Karten und KPI-Leiste'),
  'period': L3(f"edice {' · '.join(eds)}; {len(coll)} zemí ve sběru dat", f"editions {' · '.join(eds)}; {len(coll)} countries in data collection", f"Ausgaben {' · '.join(eds)}; {len(coll)} Länder in der Datenerhebung"),
  'src': L3('Regionální radary CNSC (Sasko, Bavorsko, pilot ČR; náhledy NL, SE, FR) – veřejné kanály organizací', 'CNSC regional radars (Saxony, Bavaria, Czech pilot; NL, SE, FR previews) – organisations\' public channels', 'CNSC-Regionalradare (Sachsen, Bayern, Pilot CZ; Vorschauen NL, SE, FR) – öffentliche Kanäle der Organisationen'),
  'read': latest_reg},
 {'layer': L3(f"Chips Act pilíř I: {nP.get('ccc',0)} kompetenčních center, {nP.get('pl',0)} pilotních linek, {nP.get('det',0)} DET, {nP.get('foak',0)} FOAK fabriky, {nP.get('sea',0)} klastrů Silicon Europe", f"Chips Act Pillar I: {nP.get('ccc',0)} competence centres, {nP.get('pl',0)} pilot lines, {nP.get('det',0)} DETs, {nP.get('foak',0)} first-of-a-kind fabs, {nP.get('sea',0)} Silicon Europe clusters", f"Chips Act Säule I: {nP.get('ccc',0)} Kompetenzzentren, {nP.get('pl',0)} Pilotlinien, {nP.get('det',0)} DETs, {nP.get('foak',0)} First-of-a-kind-Fabs, {nP.get('sea',0)} Silicon-Europe-Cluster"),
  'period': L3('stav 2026 (FOAK: statusy IPF/OEF z 16. 10. 2025)', 'status 2026 (FOAK: IPF/OEF status grants of 16 Oct 2025)', 'Stand 2026 (FOAK: IPF/OEF-Status vom 16.10.2025)'),
  'src': L3('acccess.eu/network, weby institucí, eurocdp.eu, rozhodnutí Komise, silicon-europe.eu', 'acccess.eu/network, institute websites, eurocdp.eu, Commission decisions, silicon-europe.eu', 'acccess.eu/network, Institutswebsites, eurocdp.eu, Kommissionsbeschlüsse, silicon-europe.eu'),
  'read': _rd('pillar_src.json')},
 {'layer': L3('Účastníci pilotních linek (po rozkliknutí linky)', 'Pilot-line participants (expanded on click)', 'Teilnehmer der Pilotlinien (per Klick ausgeklappt)'),
  'period': L3('grantové dohody Chips JU 2024–2025', 'Chips JU grant agreements 2024–2025', 'Chips-JU-Finanzhilfevereinbarungen 2024–2025'),
  'src': L3('CORDIS – karty projektů (právní sídla účastníků)', 'CORDIS project fact sheets (participants\' legal seats)', 'CORDIS-Projektdatenblätter (Rechtssitze der Teilnehmer)'),
  'read': _rd('pl_sites_src.json')},
 {'layer': L3(f"IPCEI – {nIp} organizací / {nSites} míst, ME 2018 · ME/CT 2023 · AST", f"IPCEI – {nIp} organisations / {nSites} sites, ME 2018 · ME/CT 2023 · AST", f"IPCEI – {nIp} Organisationen / {nSites} Standorte, ME 2018 · ME/KT 2023 · AST"),
  'period': L3(f"ME schváleno 12/2018, ME/CT 6/2023, AST: národní výběry 2026 ({nAst} bez uvedeného místa)", f"ME approved Dec 2018, ME/CT Jun 2023, AST: national selections 2026 ({nAst} without a published site)", f"ME genehmigt 12/2018, ME/KT 6/2023, AST: nationale Auswahl 2026 ({nAst} ohne veröffentlichten Standort)"),
  'src': L3('Tiskové zprávy Komise, seznamy BMWK/BMWE a národní seznamy; neveřejná matchmakingová data se nepoužívají', 'Commission press releases, BMWK/BMWE and national lists; non-public matchmaking data are not used', 'Pressemitteilungen der Kommission, BMWK/BMWE- und nationale Listen; nicht-öffentliche Matchmaking-Daten werden nicht genutzt'),
  'read': ipc.get('read')},
 {'layer': L3('Regiony ESRA (šrafovaná vrstva)', 'ESRA regions (hatched layer)', 'ESRA-Regionen (schraffierte Ebene)'),
  'period': L3(f"{idx['esra']['total']} členských regionů, 2026", f"{idx['esra']['total']} member regions, 2026", f"{idx['esra']['total']} Mitgliedsregionen, 2026"),
  'src': L3('esra-org.eu; hranice NUTS (Eurostat GISCO)', 'esra-org.eu; NUTS boundaries (Eurostat GISCO)', 'esra-org.eu; NUTS-Grenzen (Eurostat GISCO)'),
  'read': _rd('esra.json')},
 {'layer': L3(f"Pobočky non‑EU korporací v EU ({nP.get('corp',0)}) a startupy EU ({nP.get('su',0)}) – volitelné vrstvy", f"Non-EU corporation sites in the EU ({nP.get('corp',0)}) and EU start-ups ({nP.get('su',0)}) – optional layers", f"Standorte außereuropäischer Konzerne in der EU ({nP.get('corp',0)}) und EU-Start-ups ({nP.get('su',0)}) – optionale Ebenen"),
  'period': L3('stav 2026', 'status 2026', 'Stand 2026'),
  'src': L3('Stránky firem (lokality), tiskové zprávy o investicích a kolech financování', 'Company location pages, investment and funding-round press releases', 'Standortseiten der Unternehmen, Pressemitteilungen zu Investitionen und Finanzierungsrunden'),
  'read': pts.get('read')},
 {'layer': L3(f"Kapacity z radarů ({nP.get('cap',0)} provozů: faby, OSAT, test, wafery, výzkum) – volitelná vrstva", f"Capacities from the radars ({nP.get('cap',0)} facilities: fabs, OSAT, test, wafers, research) – optional layer", f"Kapazitäten aus den Radaren ({nP.get('cap',0)} Standorte: Fabs, OSAT, Test, Wafer, Forschung) – optionale Ebene"),
  'period': L3(f"{capS.get('kinds',{}).get('fab',0)} fab · {capS.get('kinds',{}).get('osat',0)} OSAT · {capS.get('kinds',{}).get('wafer',0)} wafery · {capS.get('kinds',{}).get('research',0)} výzkum; stav z datovaných zpráv: {capN} nových (oznámeno · stavba · náběh)", f"{capS.get('kinds',{}).get('fab',0)} fab · {capS.get('kinds',{}).get('osat',0)} OSAT · {capS.get('kinds',{}).get('wafer',0)} wafers · {capS.get('kinds',{}).get('research',0)} research; status from dated news: {capN} new (announced · construction · ramp)", f"{capS.get('kinds',{}).get('fab',0)} Fab · {capS.get('kinds',{}).get('osat',0)} OSAT · {capS.get('kinds',{}).get('wafer',0)} Wafer · {capS.get('kinds',{}).get('research',0)} Forschung; Status aus datierten Meldungen: {capN} neue (angekündigt · Bau · Hochlauf)"),
  'src': L3('Datasety veřejných radarů (profily organizací, datované veřejné zprávy); poloha = areál podle veřejné adresy, jinak střed města (GeoNames); nic se neodhaduje', 'Datasets of the public radars (organisation profiles, dated public news); position = site from the public address, otherwise the city centre (GeoNames); nothing is estimated', 'Datensätze der öffentlichen Radare (Organisationsprofile, datierte öffentliche Meldungen); Position = Areal laut öffentlicher Adresse, sonst Stadtmitte (GeoNames); nichts wird geschätzt'),
  'read': pts['layers'].get('cap', {}).get('read')},
 {'layer': L3(f"Kritické uzly globálního řetězce ({_ac.get('atlas',0)} uzlů Silicon Atlas{_cx(' + {} rozšíření CNSC')} + {_ac.get('cand',0)} kandidátů) a scénáře „Co kdyby?“", f"Critical nodes of the global chain ({_ac.get('atlas',0)} Silicon Atlas nodes{_cx(' + {} CNSC extension')} + {_ac.get('cand',0)} candidates) and what-if scenarios", f"Kritische Knoten der globalen Kette ({_ac.get('atlas',0)} Silicon-Atlas-Knoten{_cx(' + {} CNSC-Erweiterung')} + {_ac.get('cand',0)} Kandidaten) und Was-wäre-wenn-Szenarien"),
  'period': L3(f"živý Silicon Atlas {_d_cs(_al.get('read'))} ({_nr} tras · {len(gr['atlas'].get('scenarios') or [])} scénářů); kandidáti z datasetů {_d_cs(_cand.get('read'))}", f"live Silicon Atlas {_d_en(_al.get('read'))} ({_nr} routes · {len(gr['atlas'].get('scenarios') or [])} scenarios); candidates from the datasets {_d_en(_cand.get('read'))}", f"Live-Silicon-Atlas {_d_de(_al.get('read'))} ({_nr} Routen · {len(gr['atlas'].get('scenarios') or [])} Szenarien); Kandidaten aus den Datensätzen {_d_de(_cand.get('read'))}"),
  'src': L3('Silicon Atlas (CNSC) – živá aplikace (karty uzlů a tabulka Nodes / Routes), čteno přímo ze stránky; kandidáti = města s koncentrací organizací v kritických segmentech GR datasetů (podíl, lhůta, vytížení se neodhadují)', 'Silicon Atlas (CNSC) – live application (node cards and the Nodes / Routes table), read from the page; candidates = cities with a concentration of organisations in critical segments of the GR datasets (share, lead time, utilisation not estimated)', 'Silicon Atlas (CNSC) – Live-Anwendung (Knotenkarten und Tabelle Nodes / Routes), direkt von der Seite gelesen; Kandidaten = Städte mit einer Konzentration von Organisationen in kritischen Segmenten der GR-Datensätze (Anteil, Lieferzeit, Auslastung nicht geschätzt)'),
  'read': _al.get('read') or _rd('atlas.json')},
 {'layer': L3('Trh a investice EU (záložka Investice)', 'Market and EU investment (Investment tab)', 'Markt und EU-Investitionen (Tab Investitionen)'),
  'period': L3('trh 2025 (finální) + výhled 2026; Chips Act 1.0, Chips JU, IPCEI', 'market 2025 (final) + 2026 outlook; Chips Act 1.0, Chips JU, IPCEI', 'Markt 2025 (final) + Ausblick 2026; Chips Act 1.0, Chips JU, IPCEI'),
  'src': L3('WSTS, Gartner, SEMI; Komise a Chips JU (u každé dlaždice odkaz)', 'WSTS, Gartner, SEMI; Commission and Chips JU (link on every tile)', 'WSTS, Gartner, SEMI; Kommission und Chips JU (Link auf jeder Kachel)'),
  'read': gr['meta']['updated']},
 {'layer': L3(f"Hlavní hráči ({len(gr['players'])}) – ekonomika a lokality", f"Main players ({len(gr['players'])}) – economics and sites", f"Hauptakteure ({len(gr['players'])}) – Wirtschaftsdaten und Standorte"),
  'period': L3('tržby FY2025, kroky 2025–2026', 'FY2025 revenue, moves 2025–2026', 'Umsatz GJ2025, Schritte 2025–2026'),
  'src': L3('Výroční zprávy a newsroomy firem, Gartner 2025; souřadnice sídel OSM', 'Company annual reports and newsrooms, Gartner 2025; HQ coordinates from OSM', 'Geschäftsberichte und Newsrooms der Unternehmen, Gartner 2025; Sitzkoordinaten aus OSM'),
  'read': gr['meta']['updated']},
 {'layer': L3(f"Startupy SVC ({len(su)}), z toho {nEic} s podporou EIC", f"SVC start-ups ({len(su)}), {nEic} of them EIC-backed", f"SVC-Start-ups ({len(su)}), davon {nEic} EIC-gefördert"),
  'period': L3('kola financování do 11/2026; EIC Accelerator / Transition / STEP Scale Up 2021–2026', 'funding rounds to Nov 2026; EIC Accelerator / Transition / STEP Scale Up 2021–2026', 'Finanzierungsrunden bis 11/2026; EIC Accelerator / Transition / STEP Scale Up 2021–2026'),
  'src': L3('Tiskové zprávy o kolech, eic.ec.europa.eu, CORDIS (u každé položky odkaz)', 'Funding-round press releases, eic.ec.europa.eu, CORDIS (link on every item)', 'Pressemitteilungen zu Runden, eic.ec.europa.eu, CORDIS (Link bei jedem Eintrag)'),
  'read': gr['meta']['updated']},
 {'layer': L3(f"Index organizací ({len(ogi['orgs'])}) napříč {len(ogi['regions'])} veřejnými radary – hledání podle kódu taxonomie (export dat = placená služba)", f"Organisation index ({len(ogi['orgs'])}) across {len(ogi['regions'])} public radars – search by taxonomy code (data export = paid service)", f"Organisationsindex ({len(ogi['orgs'])}) über {len(ogi['regions'])} öffentliche Radare – Suche nach Taxonomie-Code (Datenexport = kostenpflichtig)"),
  'period': L3('edice jednotlivých radarů (viz karty)', 'editions of the individual radars (see cards)', 'Ausgaben der einzelnen Radare (siehe Karten)'),
  'src': L3('Data zveřejněná v radarech (veřejné kanály organizací, výzkum CNSC)', 'Data published in the radars (organisations\' public channels, CNSC research)', 'In den Radaren veröffentlichte Daten (öffentliche Kanäle der Organisationen, CNSC-Recherche)'),
  'read': ogi.get('read')},
 {'layer': L3(f"Regiony ESRA ({len(gr['regions']['esra'])}) – stopa Chips Act", f"ESRA regions ({len(gr['regions']['esra'])}) – Chips Act footprint", f"ESRA-Regionen ({len(gr['regions']['esra'])}) – Chips-Act-Fußabdruck"),
  'period': L3('vrstvy mapy 2026', 'map layers 2026', 'Kartenebenen 2026'),
  'src': L3('esra-org.eu, hranice NUTS (Eurostat GISCO), vrstvy mapy (acccess.eu, eurocdp.eu, Komise, veřejné seznamy IPCEI)', 'esra-org.eu, NUTS boundaries (Eurostat GISCO), map layers (acccess.eu, eurocdp.eu, Commission, public IPCEI lists)', 'esra-org.eu, NUTS-Grenzen (Eurostat GISCO), Kartenebenen (acccess.eu, eurocdp.eu, Kommission, öffentliche IPCEI-Listen)'),
  'read': gr['regions'].get('read')},
 {'layer': L3(f"Výzvy a tendry ({len(gr['calls']['items'])} položek) – uzávěrky Chips JU, EuroCDP Grant, EIC, TED, MPO, TA ČR", f"Calls & tenders ({len(gr['calls']['items'])} items) – deadlines of Chips JU, EuroCDP Grant, EIC, TED, MPO, TA ČR", f"Ausschreibungen ({len(gr['calls']['items'])} Einträge) – Fristen von Chips JU, EuroCDP Grant, EIC, TED, MPO, TA ČR"),
  'period': L3('otevřené a plánované výzvy 12/2026–2027', 'open and planned calls Dec 2026–2027', 'offene und geplante Aufrufe 12/2026–2027'),
  'src': L3('Stránky programů a zadávací dokumentace (Chips JU, eurocdp.eu, eic.ec.europa.eu, mpo.gov.cz, tacr.gov.cz), TED', 'Programme pages and call documents (Chips JU, eurocdp.eu, eic.ec.europa.eu, mpo.gov.cz, tacr.gov.cz), TED', 'Programmseiten und Ausschreibungsunterlagen (Chips JU, eurocdp.eu, eic.ec.europa.eu, mpo.gov.cz, tacr.gov.cz), TED'),
  'read': gr['calls'].get('read')},
 {'layer': L3('FTE – zaměstnanci organizací (indikace; součty v KPI liště, kartách regionů a Organizacích)', 'FTE – headcount of organisations (indication; sums in the KPI strip, region cards and Organisations)', 'FTE – Beschäftigte der Organisationen (Indikation; Summen in KPI-Leiste, Regionskarten und Organisationen)'),
  'period': L3(f"{FTE_N} z {len(ogi['orgs'])} organizací s údajem; stav podle ekonomického bloku radarů (většinou odhady ze zdrojů, u skupin celkové počty)", f"{FTE_N} of {len(ogi['orgs'])} organisations with a figure; as per the radars' economics blocks (mostly estimates from the sources, group totals for groups)", f"{FTE_N} von {len(ogi['orgs'])} Organisationen mit Angabe; laut Wirtschaftsblock der Radare (meist Schätzungen aus den Quellen, bei Konzernen Gesamtzahlen)"),
  'src': L3('Výroční zprávy, obchodní rejstříky a firemní stránky, jak je nesou ekonomické bloky radarů; index nic neodhaduje, organizace bez údaje = pomlčka', 'Annual reports, company registers and company pages as carried in the radars\' economics blocks; the index estimates nothing, no figure = dash', 'Geschäftsberichte, Handelsregister und Unternehmensseiten laut Wirtschaftsblock der Radare; der Index schätzt nichts, ohne Angabe = Strich'),
  'read': ogi.get('read')},
 {'layer': L3('Top movers (regiony podle investic) a kalendář akcí', 'Top movers (regions by investment) and event calendar', 'Top Movers (Regionen nach Investitionen) und Veranstaltungskalender'),
  'period': L3(f"oznámené investice 2020–2026; akce do {evMax}", f"announced investment 2020–2026; events to {evMax}", f"angekündigte Investitionen 2020–2026; Veranstaltungen bis {evMax}"),
  'src': L3('Vládní a firemní oznámení, SEMI; weby pořadatelů', 'Government and company announcements, SEMI; organisers\' websites', 'Regierungs- und Unternehmensankündigungen, SEMI; Websites der Veranstalter'),
  'read': gr['meta']['updated']},
]
assert T.count('/*__HOWTO__*/') == 1; T = T.replace('/*__HOWTO__*/', J(HOWTO))
_eus = json.loads((HUB / 'tools' / 'data' / 'eu_summary.json').read_text(encoding='utf-8'))   # tools/make_eu_summary.py (EU-27 vs the tracked world)
assert T.count('/*__EUSUM__*/') == 1; T = T.replace('/*__EUSUM__*/', J(_eus))
for anchor, ins, before in [('</head>', seg('GR_CSS'), True), ('</header>', seg('GR_NAV'), False),
                            ('<section class="strip" id="strip"></section>', '<div class="gtab on" id="gt-map">\n<nav class="jump" id="jump"></nav>\n', True),
                            ('<footer id="foot"></footer>', '</div>\n' + seg('GR_SECTIONS'), True), ('</body>', js, True)]:
    assert T.count(anchor) == 1, anchor
    T = T.replace(anchor, (ins + anchor) if before else (anchor + '\n' + ins))
import re as _re
assert not _re.search(r'chipdiplo|\bceias\b|claude\.ai', T, _re.I), 'forbidden string in hub page'
(HUB / 'index.html').write_text(T, encoding='utf-8')
print('hub written', (HUB / 'index.html').stat().st_size, 'bytes;', sum(1 for r in idx['regions'] if r.get('url')), 'public radars,', sum(1 for r in idx['regions'] if r.get('card')), 'cards')
