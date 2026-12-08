#!/usr/bin/env python3
"""EU vs the tracked world – summary for the hub page (data/eu_summary.json).

Two views, both plain counts from the public radars (nothing estimated, no market shares):
  * capacities: facilities of the public radars (data/capacities_src.json) per kind and for new capacity
    (announced · construction · ramp) – EU-27 count, tracked-world count, EU share of the tracked world;
  * taxonomy: organisations of the public radars (data/orgs_index.json) per taxonomy code in the phase order of the
    country radars' gap chart – EU-27 distribution vs tracked-world distribution, EU share per code and its weight
    relative to the EU's overall share of the tracked organisations.
"Tracked world" = the public radars of the hub (EU-27 countries incl. Saxony and Bavaria for Germany, plus the non-EU
radars); it is not the world market. The page says so next to the charts.
"""
import json, sys, datetime
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / 'data'
# the same phase order and stage names as the radars' gap chart (global/tools/make_gap.py – not imported: that script runs on import)
STAGES = [('1', ['1.1', '1.2', '1.3', '1.4']), ('2', ['2.1', '2.2', '2.3']), ('2.4', ['2.4.1', '2.4.2', '2.4.3', '2.4.4', '2.4.5', '2.4.6', '2.5', 'F']),
          ('3', ['3.1', '3.2']), ('4', ['4.2', '4.3', '4.4', '4.5', '4.6']), ('5', ['5.1', '5.2', '5.3']), ('6', ['6.1', '6.2', '6.3', '6.4', '6.5', '6.6', 'D']), ('7', ['7.1', '7.2', '7.3'])]
STAGE_T = {'1': {'cs': 'Návrh a software', 'en': 'Design & software', 'de': 'Design & Software'}, '2': {'cs': 'Zařízení a metrologie', 'en': 'Equipment & metrology', 'de': 'Anlagen & Messtechnik'},
           '2.4': {'cs': 'Subsystémy, služby, infrastruktura', 'en': 'Subsystems, services & fab infrastructure', 'de': 'Subsysteme, Dienstleistungen, Fab-Infrastruktur'}, '3': {'cs': 'Materiály', 'en': 'Materials', 'de': 'Materialien'},
           '4': {'cs': 'Výroba čipů', 'en': 'Chip manufacturing', 'de': 'Chipfertigung'}, '5': {'cs': 'Pouzdření a test', 'en': 'Packaging & test', 'de': 'Packaging & Test'},
           '6': {'cs': 'Aplikace a distribuce', 'en': 'Applications & distribution', 'de': 'Anwendungen & Distribution'}, '7': {'cs': 'Výzkum, vzdělávání, politika', 'en': 'Research, skills & policy', 'de': 'Forschung, Bildung, Politik'}}

EU27 = {'AT', 'BE', 'BG', 'HR', 'CY', 'CZ', 'DK', 'EE', 'FI', 'FR', 'DE', 'GR', 'HU', 'IE', 'IT', 'LV', 'LT', 'LU', 'MT', 'NL', 'PL', 'PT', 'RO', 'SK', 'SI', 'ES', 'SE'}
KINDS = ['fab', 'osat', 'test', 'wafer', 'research']
NEW = {'announced', 'construction', 'ramp'}

oi = json.load(open(DATA / 'orgs_index.json', encoding='utf-8'))
cap = json.load(open(DATA / 'capacities_src.json', encoding='utf-8'))
gi = json.load(open(DATA / 'global_index_src.json', encoding='utf-8'))
pub = {r['id']: r for r in gi['regions'] if r.get('public')}
eu_radars = sorted(r for r, x in pub.items() if x['a2'] in EU27)
non_eu_radars = sorted(r for r, x in pub.items() if x['a2'] not in EU27)

# ---- organisations by taxonomy code ----
orgs = [o for o in oi['orgs'] if o.get('r') in pub]
is_eu = lambda o: (o.get('cc') or pub[o['r']]['a2']) in EU27
world_n = len(orgs); eu_n = sum(1 for o in orgs if is_eu(o))
cw = Counter(o.get('code') for o in orgs); ce = Counter(o.get('code') for o in orgs if is_eu(o))
eu_weight = eu_n / world_n
rows = []; stages = []
for st, codes in STAGES:
    sn = 0
    for c in codes:
        w = cw.get(c, 0); e = ce.get(c, 0)
        if w == 0: continue
        share = e / w
        rel = (share / eu_weight) if eu_weight else 0
        status = 'missing' if e == 0 else ('thin' if (e <= 2 or rel < 0.85) else 'present')
        strong = e > 0 and rel >= 1.15
        nm = oi['codes'].get(c) or {}
        rows.append({'code': c, 'stage': st, 'name': {k: nm.get(k, c) for k in ('cs', 'en', 'de')}, 'eu': e, 'world': w,
                     'euShare': round(share, 4), 'euDist': round(e / eu_n, 4), 'worldDist': round(w / world_n, 4), 'rel': round(rel, 3), 'status': status, 'strong': strong})
        sn += w
    stages.append({'id': st, 'name': STAGE_T[st], 'n': sn})
unclassified = sum(1 for o in orgs if o.get('code') not in {c for _, cs in STAGES for c in cs})
# full taxonomy legend for the hub (every code of CNSC v1.2 in phase order, with names – also codes without organisations)
codes_all = [{'code': c, 'stage': st, 'name': {k: (oi['codes'].get(c) or {}).get(k, c) for k in ('cs', 'en', 'de')}, 'eu': ce.get(c, 0), 'world': cw.get(c, 0)}
             for st, cs in STAGES for c in cs]

# ---- capacities by kind and new capacity ----
items = [i for i in cap['items'] if i.get('rid') in pub or i.get('rid') == 'GRP']   # GRP = group-level fab lines (owner's list, country without a radar organisation)
# row order on the hub (8 Dec 2026, "rozdělení na front-end a back-end"): front-end = fab, back-end = osat + test as one aggregate row
# with osat and test under it, then wafers, research, new capacity, all facilities
KSEL = {'be': lambda i: i['kind'] in ('osat', 'test'), 'new': lambda i: i['status'] in NEW, 'all': lambda i: True}
ROWS = ['fab', 'be', 'osat', 'test', 'wafer', 'research', 'new', 'all']
kinds = []
for k in ROWS:
    sel = [i for i in items if (i['kind'] == k if k in KINDS else KSEL[k](i))]
    e = sum(1 for i in sel if i['a2'] in EU27); w = len(sel)
    kinds.append({'kind': k, 'eu': e, 'world': w, 'euShare': round(e / w, 4) if w else None})
newk = []
for k in KINDS + ['be']:   # new capacity per kind (for the tooltip)
    sel = [i for i in items if (i['kind'] == k if k in KINDS else KSEL[k](i)) and i['status'] in NEW]
    newk.append({'kind': k, 'eu': sum(1 for i in sel if i['a2'] in EU27), 'world': len(sel)})

# ---- fabs counted the OECD way (8 Dec 2026): one record per fab line where the owner lists its fabs one by one (data/fab_lines.json),
# the single derived facility elsewhere (lower bound); the hub's own FOAK / pilot-line points are left out so a site is not counted twice.
fabs = [i for i in items if i['kind'] == 'fab' and not i.get('hub')]
lines = [i for i in fabs if i.get('line')]
fl = json.load(open(DATA / 'fab_lines.json', encoding='utf-8'))
fab_lines = {'eu': sum(1 for i in fabs if i['a2'] in EU27), 'world': len(fabs),
             'lines': {'eu': sum(1 for i in lines if i['a2'] in EU27), 'world': len(lines)},
             'resolvedOrgs': len({(i['rid'], i.get('oid')) for i in lines}), 'groups': sorted(fl['groups']),
             'byWafer': {str(w): sum(1 for i in lines if i.get('wafer') == w) for w in (300, 200, 150)},
             'byStatus': {st: sum(1 for i in lines if i.get('oecd') == st) for st in ('in-production', 'under construction', 'planned')},
             # coverage note (8 Dec 2026): no EU share of the world is derived from this layer – the world side is incomplete until every
             # owner's list is in and the KR / SG radars exist; 'pending' lists what each group's public list still holds outside the radars
             'coverage': {'complete': sorted(g for g, gd in fl['groups'].items() if not gd.get('pending')),
                          'pending': {g: gd['pending'] for g, gd in fl['groups'].items() if gd.get('pending')}},
             'oecdRef': {'n': 1433, 'what': 'front-end fabs in the OECD Semiconductor Production Database (incl. 145 R&D / pilot lines; SEMI World Fab Watch Q3 2025 + TechInsights)',
                         'date': '2025-12-01', 'url': 'https://www.oecd.org/en/publications/the-chip-landscape_02dbd028-en.html'}}
# back-end lines the OECD way (8 Dec 2026, section C of the owner research): OSAT and test lines listed one by one by the owner – counts only,
# no EU share for the same reason as the fabs (only owners with a public plant list are covered)
be = [i for i in items if i.get('line') and i['kind'] in ('osat', 'test') and not i.get('hub')]
fab_lines['beLines'] = {'eu': sum(1 for i in be if i['a2'] in EU27), 'world': len(be),
                        'byKind': {k: sum(1 for i in be if i['kind'] == k) for k in ('osat', 'test')},
                        'byStatus': {st: sum(1 for i in be if i.get('oecd') == st) for st in ('in-production', 'under construction', 'planned')},
                        'groups': sorted({i.get('grp') for i in be if i.get('grp')})}
out = {'read': datetime.date.today().isoformat(),
       'radars': {'eu': eu_radars, 'nonEu': non_eu_radars},
       'orgs': {'eu': eu_n, 'world': world_n, 'euWeight': round(eu_weight, 4), 'unclassified': unclassified},
       'facilities': {'eu': sum(1 for i in items if i['a2'] in EU27), 'world': len(items)},
       'cap': {'kinds': kinds, 'newByKind': newk, 'fabLines': fab_lines},
       'tax': {'stages': stages, 'rows': rows, 'codes': codes_all}}
json.dump(out, open(DATA / 'eu_summary.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('eu_summary: radars EU %d / non-EU %d · orgs EU %d of %d (%.1f %%) · facilities EU %d of %d · codes %d' % (
    len(eu_radars), len(non_eu_radars), eu_n, world_n, 100 * eu_weight, out['facilities']['eu'], out['facilities']['world'], len(rows)))
for k in kinds: print('  %-8s EU %3d / %3d  %s' % (k['kind'], k['eu'], k['world'], ('%.0f %%' % (100 * k['euShare'])) if k['euShare'] is not None else '–'))
print('  strong (EU weight ≥ 1.15×):', [r['code'] for r in rows if r['strong']], '· thin:', [r['code'] for r in rows if r['status'] == 'thin'], '· missing:', [r['code'] for r in rows if r['status'] == 'missing'])
