#!/usr/bin/env python3
"""Capacity layer of the hub map: the facilities of every public radar (global/<id>/facilities.json, built by
global/tools/make_facilities.py) with a position – the approximate site from site_coords (industrial park / campus
from the public address) where known, otherwise the centre of the organisation's city (GeoNames via the radar's geo.json).
Same kinds and statuses as the "Capacity and facilities" block of the country radars; nothing is estimated.
Output: data/capacities_src.json (projected into both map views by gen_points.mjs)."""
import json, os, re, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
GLOBAL = os.path.normpath(os.path.join(HERE, '..', '..', 'global'))
IDX = json.load(open(os.path.join(HERE, 'data', 'global_index_src.json'), encoding='utf-8'))
KINDS = ('fab', 'osat', 'test', 'wafer', 'research')
STATUS = ('announced', 'construction', 'ramp', 'production', 'operating')
NAMES = {'cs': {}, 'en': {}, 'de': {}}   # person names never appear in facility texts (checked by the radar builders); kept for a final assert below

ALIAS = {'roma': 'rome', 'milano': 'milan', 'torino': 'turin', 'wien': 'vienna', 'münchen': 'munich', 'köln': 'cologne', 'praha': 'prague', 'warszawa': 'warsaw', 'lisboa': 'lisbon'}   # pilot-line seats keep the local spelling, GeoNames the English one

def city_key(c):
    k = re.sub(r'\s*\([A-Z]{2}\)$', '', c or '').split('(')[0].strip().lower()
    return ALIAS.get(k, k)

items, miss, per, ORG = [], [], {}, {}
for r in IDX['regions']:
    if not r.get('public') or r.get('status') not in ('preview', 'live', 'pilot'):
        continue
    d = os.path.join(GLOBAL, r['id'])
    fp, gp = os.path.join(d, 'facilities.json'), os.path.join(d, 'geo.json')
    if not (os.path.exists(fp) and os.path.exists(gp)):
        print('skip', r['id'], '(no facilities/geo)'); continue
    F = json.load(open(fp, encoding='utf-8')); G = json.load(open(gp, encoding='utf-8'))
    short = {}
    rp = os.path.join(d, 'radar.json')
    if os.path.exists(rp):
        for m in json.load(open(rp, encoding='utf-8')).get('members', []):
            short[m['id']] = m.get('short') or m.get('n')
            ORG[(r['id'], m['id'])] = (short[m['id']], r['a2'], m.get('url'))   # for fab lines of organisations whose profile derived no facility
    cities = {city_key(c['name']): c for c in G.get('cities', [])}
    sites = G.get('sites') or {}
    n = 0
    for f in F['facilities']:
        st = sites.get(f['id']); c = cities.get(city_key(f.get('city')))
        if not st and not c:
            miss.append((r['id'], f['id'], f.get('city'))); continue
        it = {'id': 'cap-%s-%s' % (r['id'].lower(), f['id']), 'rid': r['id'], 'a2': r['a2'],   # organisation id (#member-<id> deep link) = id without the 'cap-<rid>-' prefix
              'n': short.get(f['id']) or f['name'], '_full': f['name'], 'city': (c['name'] if c else re.sub(r'\s*\([A-Z]{2}\)$', '', f.get('city') or '')),
              'lat': round(st['lat'] if st else c['lat'], 4), 'lon': round(st['lon'] if st else c['lon'], 4),
              'kind': f['kind'] if f['kind'] in KINDS else 'fab', 'status': f['status'] if f['status'] in STATUS else 'operating',
              'date': f.get('date') or None, 'tech': (f.get('tech') or [])[:3],
              'u': f.get('src') or None, 'prog': [p for p in (f.get('prog') or []) if isinstance(p, str)][:3]}
        if st:
            it['place'] = st.get('place') or ''; it['conf'] = st.get('conf') or ''
        if f.get('text'):
            t = f['text'].strip(); it['t'] = (t[:137].rsplit(' ', 1)[0] + '…') if len(t) > 140 else t
        if f.get('ipcei'):
            it['ipcei'] = True
        for k in ('date', 'u', 'tech', 'prog'):
            if not it.get(k):
                it.pop(k, None)
        items.append(it); n += 1
    per[r['id']] = n

# the hub's own Pillar I points (FOAK fabs, pilot lines) are facilities of their radars too ("hub-*" ids): keep them – the layer
# is the full capacity picture of each radar – but mark them so the tooltip can say that the FOAK / pilot-line marker is the same site
for it in items:
    if it['id'].startswith('cap-%s-hub-' % it['rid'].lower()):
        it['hub'] = True

# Fab lines in the OECD sense (data/fab_lines.json): where an organisation's fabs are listed one by one from the owner's public
# facility list (TSMC: 21 fabs + 6 advanced-backend fabs), those lines replace the single facility derived from the radar profile –
# one record per fab with wafer size, node (where the owner states it), business model and OECD status. Organisations without
# lines keep their derived facility, so the fab count stays a lower bound. Lines abroad (a2 ≠ radar country) are placed at their
# own site and counted for that country; the card link still goes to the owning organisation's radar card.
FL = json.load(open(os.path.join(HERE, 'data', 'fab_lines.json'), encoding='utf-8'))
OECD_ST = {'in-production': 'operating', 'under construction': 'construction', 'planned': 'announced'}
GRP = {}
for g, gd in FL['groups'].items():
    for ok in gd['orgs']: GRP[ok] = g
by_org = {}
for ln in FL['lines']:
    by_org.setdefault(ln['org'], []).append(ln)
resolved, n_lines = 0, 0
for g, gd in FL['groups'].items():          # 'nofab': the owner's public list has no fab at this organisation (office, design centre) – drop the derived facility
    for ok in gd.get('nofab', []):
        rid, oid = ok.split(':', 1)
        for b in [it for it in items if it['rid'] == rid and it['id'] == 'cap-%s-%s' % (rid.lower(), oid)]:
            items.remove(b); print('fab_lines: derived facility dropped (not on the owner\'s list)', ok)
for ok, lines in by_org.items():
    rid, oid = ok.split(':', 1)
    base = [it for it in items if it['rid'] == rid and it['id'] == 'cap-%s-%s' % (rid.lower(), oid)]
    if rid == 'GRP':   # group-level line: site in a country without a radar organisation of the group (KR, SG, TH, HU, …); map + OECD counts only
        gd = FL['groups'][oid]; slug = re.sub(r'[^a-z0-9]+', '-', oid.lower()).strip('-')
        b = {'id': 'cap-grp-%s' % slug, 'rid': 'GRP', 'a2': gd.get('hq_a2') or '', 'n': FL.get('grp_names', {}).get(oid, gd.get('name') or oid), 'u': gd.get('src')}
    elif base:
        b = base[0]; items.remove(b)
    elif (rid, oid) in ORG:   # organisation coded as design / HQ in its radar, but the owner's list places fabs at it
        nm, a2, url = ORG[(rid, oid)]; b = {'id': 'cap-%s-%s' % (rid.lower(), oid), 'rid': rid, 'a2': a2, 'n': nm, 'u': url}
        print('fab_lines: organisation had no derived facility - lines attached from the owner list', ok)
    else:
        print('fab_lines: organisation not in the radar', ok); continue
    resolved += 1
    for ln in lines:
        slug = re.sub(r'[^a-z0-9]+', '-', ln['line'].lower()).strip('-')
        tech = ([('%d mm' % ln['wafer']) if ln.get('wafer') else None, ln.get('node'), ln.get('model')])
        it = {'id': '%s-%s' % (b['id'], slug), 'oid': (re.sub(r'[^a-z0-9]+', '-', oid.lower()).strip('-') if rid == 'GRP' else oid), 'rid': rid, 'a2': ln.get('a2') or b['a2'], 'n': '%s · %s' % (b['n'], ln['line']), 'line': ln['line'],
              'city': ln['city'], 'lat': ln['lat'], 'lon': ln['lon'], 'place': ln.get('place') or '', 'conf': 'park',
              'kind': ln['kind'], 'status': OECD_ST.get(ln['oecd'], 'operating'), 'oecd': ln['oecd'],
              'tech': [x for x in tech if x], 'u': ln.get('src') or b.get('u'), 'grp': ln.get('grp') or GRP.get(ok)}
        for k in ('wafer', 'node', 'model', 'chip', 'year', 'wspm'):
            if ln.get(k) is not None: it[k] = ln[k]
        if ln.get('abroad'): it['abroad'] = True
        if b.get('date') and ln['oecd'] != 'in-production': it['date'] = b['date']
        if b.get('t') and ln['oecd'] != 'in-production': it['t'] = b['t']
        items.append(it); n_lines += 1
# FOAK sites of the hub (Pillar II points, 'hub' items) that an owner group now lists as a line of its own (ESMC Dresden = TSMC line,
# Infineon Smart Power Fab, ams-OSRAM Premstaetten, ST Catania): keep the line, drop the hub duplicate so the site is one record (8 Dec 2026)
def _norm(s): return re.sub(r'[^a-z0-9]+', '', (s or '').lower())
_dup = set()
for it in items:
    if not (it.get('hub') and 'foak' in (it.get('prog') or [])): continue
    tok = _norm(re.split(r'[\s–-]+', it['n'].strip())[0])
    if len(tok) < 3: continue
    for ln in items:
        if ln.get('line') and ln.get('grp') and ln['a2'] == it['a2'] and _norm(ln.get('city')) == _norm(it.get('city')) and tok in _norm(ln['n']):
            _dup.add(it['id']); break
if _dup:
    print('fab_lines: hub FOAK duplicates dropped (line of the owner group exists):', sorted(_dup))
    items = [i for i in items if i['id'] not in _dup]
for it in items:   # group membership also on facilities that have no line record (e.g. a design centre of the group)
    g = GRP.get('%s:%s' % (it['rid'], it['id'].split('cap-%s-' % it['rid'].lower(), 1)[-1]))
    if g and not it.get('grp'): it['grp'] = g
print('fab_lines: %d organisations resolved into %d lines (groups: %s)' % (resolved, n_lines, ', '.join(FL['groups'])))

stats = {'kinds': {k: sum(1 for i in items if i['kind'] == k) for k in KINDS},
         'status': {s: sum(1 for i in items if i['status'] == s) for s in STATUS}, 'radars': per, 'n': len(items),
         'sites': sum(1 for i in items if i.get('place') is not None),
         'lines': {'n': n_lines, 'orgs': resolved, 'groups': {g: sum(1 for i in items if i.get('grp') == g and i.get('line')) for g in FL['groups']},
                   'fab': sum(1 for i in items if i.get('line') and i['kind'] == 'fab'), 'osat': sum(1 for i in items if i.get('line') and i['kind'] == 'osat')}}
out = {'read': datetime.date.today().isoformat(), 'n': len(items), 'stats': stats, 'items': items,
       'src': 'facilities.json of each public radar (CNSC research data: organisation profiles, dated public news; positions = site from the public address or the city centre per GeoNames)',
       'layer': {'en': 'Capacities – fabs · OSAT · test · wafers · research (from the radars, optional)',
                 'cs': 'Kapacity – faby · OSAT · test · wafery · výzkum (z radarů, volitelné)',
                 'de': 'Kapazitäten – Fabs · OSAT · Test · Wafer · Forschung (aus den Radaren, optional)'}}
# several institutes of one body (TU Dresden …) share a short name inside one radar and city: keep the full name only for those, the tooltip lists them by it
from collections import Counter
_dups = Counter((it['rid'], it['city'], it['n']) for it in items)
for it in items:
    full = it.pop('_full', None)
    if _dups[(it['rid'], it['city'], it['n'])] > 1 and full and full != it['n']: it['full'] = full
json.dump(out, open(os.path.join(HERE, 'data', 'capacities_src.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('capacities', len(items), stats['kinds'], stats['status'], 'sites', stats['sites'])
print('per radar', per)
if miss:
    print('no position (skipped)', len(miss), miss[:12])
