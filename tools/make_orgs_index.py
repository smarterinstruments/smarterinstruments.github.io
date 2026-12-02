#!/usr/bin/env python3
"""Cross-radar organisation index for the GR tab "Organisations" (search by taxonomy code across every public radar, CSV export).

Reads the data embedded in the published radar pages (<script id="radar-data">), so the index cannot drift from what is live:
  - country radars inside the hub: <hub>/<cc>/index.html (records with public: true in global_index.json)
  - Saxony and Bavaria: sibling clones ../saxony-radar/index.html and ../bavaria-radar/index.html (skipped with a warning if absent;
    the committed data/orgs_index.json then keeps their last rows)
  A size class instead of a figure ("<50 or <10 million EUR", Silicon Saxony profile bands) gives no headcount; a band with a lower
  bound ("10–19", "200–500") gives the lower bound.
Writes tools/data/orgs_index.json: {read, regions: {id: {name, edition, updated, url}}, codes: {code: {cs,en,de,seg}}, orgs: [...]}.
Public data only: organisation names, cities, websites, LinkedIn company pages, YouTube channels, taxonomy codes, IPCEI programmes from
public lists, last public activity date, headcount (fte = in the radar's region, fteG = global; from the radar's economics block, estimates flagged) – no personal data.
"""
import json, re, sys, datetime, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from otype_derive import derive_otype

HUB = pathlib.Path(__file__).resolve().parents[1]
DATA = HUB / 'tools' / 'data'
OUT = DATA / 'orgs_index.json'
SIBLINGS = {'DE-SN': HUB.parent / 'saxony-radar' / 'index.html', 'DE-BY': HUB.parent / 'bavaria-radar' / 'index.html'}

sys.path.insert(0, str(HUB.parent / 'bavaria-radar' / 'tools'))
try:
    from shared_taxonomy import CODE, DE_CODE
except Exception:  # fall back to the codes stored in the previous index
    CODE, DE_CODE = None, None

FTE_NUM = re.compile(r'(?<![\d.,])(\d{1,3}(?:[ \u00a0,.]\d{3})+|\d+(?:[.,]\d+)?)\s*(k\b|tis\.?|thousand|mil\.?|million|mio\.?|mld\.?|billion)?', re.I)
YEAR = re.compile(r'^(19|20)\d\d$')
def fte_of(v):
    """First headcount figure of an economics text ("~350 (estimate)", "~120 (Bavaria) / ~400 (DE)", "1,600", "3 500", "1.5k") → int or None.
    Text before the first "/" only (the regional figure); figures inside parentheses are skipped (years, group totals); words only ("several
    thousand") give None – nothing is estimated here, the organisation is shown without a figure."""
    if isinstance(v, dict): v = v.get('en') or v.get('cs') or v.get('de') or ''
    if not v: return None
    v = v.split('/')[0]
    if re.match(r'\s*<', v): return None                                   # "<50" – an upper bound only
    if re.match(r'\s*>', v) and re.search(r'size class|Größenklasse|pásmo', v, re.I): return None   # ">250 or >50 million EUR" – a size class, not a headcount
    if re.search(r'planned|geplant|plánován|not published|nicht veröffentlicht|nezveřejněn', re.sub(r'\([^)]*\)', ' ', v), re.I): return None   # planned jobs / no figure
    v = re.sub(r'\([^)]*\)', ' ', v)
    for m in FTE_NUM.finditer(v):
        raw, unit = m.group(1), (m.group(2) or '').lower()
        num = raw.replace('\u00a0', ' ')
        if re.fullmatch(r'\d{1,3}(?:[ ,.]\d{3})+', num): n = float(re.sub(r'[ ,.]', '', num))
        else: n = float(num.replace(',', '.'))
        if unit.startswith(('k', 'tis', 'thousand')): n *= 1000
        elif unit.startswith(('mil', 'mio')): n *= 1_000_000
        elif unit.startswith(('mld', 'billion')): return None
        if YEAR.match(raw) and not unit: continue
        n = int(round(n))
        return n if n > 0 else None
    return None

def embedded(path):
    html = path.read_text(encoding='utf-8')
    m = re.search(r'<script[^>]*id="radar-data"[^>]*>(.*?)</script>', html, re.S)
    if not m: raise SystemExit(f'no radar-data in {path}')
    return json.loads(m.group(1).replace('<\\/', '</'))

def fte_fields(m):
    """fte = headcount in the radar's region/country (eco.emp_by), fteG = global (eco.emp_g); fteE = marked as an estimate in the source text or
    the economics block is not verified. Figures come from the radar's economics block (annual reports, registers, company pages as collected
    in the research batches) – never estimated by the index."""
    e = m.get('eco') or {}
    if not isinstance(e, dict): return {}
    out = {}
    a, g = fte_of(e.get('emp_by')), fte_of(e.get('emp_g'))
    if a is None and g is None: return out
    if a is not None: out['fte'] = a
    if g is not None: out['fteG'] = g
    txt = ' '.join(str((x.get('en') if isinstance(x, dict) else x) or '') for x in (e.get('emp_by'), e.get('emp_g')))
    if '~' in txt or re.search(r'estim|est\.|approx|odhad|ca\.|cca', txt, re.I) or (e.get('rel') and e.get('rel') != 'verified'): out['fteE'] = 1
    return out

def main():
    idx = json.loads((HUB / 'global_index.json').read_text(encoding='utf-8'))
    prev = json.loads(OUT.read_text(encoding='utf-8')) if OUT.exists() else {'regions': {}, 'orgs': [], 'codes': {}}
    regions, orgs, missing = {}, [], []
    derived = {rid: [] for rid in SIBLINGS}
    for r in idx['regions']:
        if not r.get('public'): continue
        rid = r['id']
        src = SIBLINGS.get(rid) or (HUB / rid.lower() / 'index.html')
        if not src.exists():
            missing.append(rid)
            if rid in prev['regions']:
                regions[rid] = prev['regions'][rid]; orgs += [o for o in prev['orgs'] if o['r'] == rid]
            continue
        d = embedded(src)
        meta = d['meta']
        regions[rid] = {'name': r['name'], 'edition': meta.get('edition'), 'updated': meta.get('updated'), 'url': r['url']}
        upd = datetime.date.fromisoformat(meta['updated'])
        last, n31 = {}, {}
        for n in d.get('news', []):
            try: dt = datetime.date.fromisoformat(n['d'])
            except Exception: continue
            for mid in (n.get('m') or []):
                if n['d'] > last.get(mid, ''): last[mid] = n['d']
                if 0 <= (upd - dt).days <= 31: n31[mid] = n31.get(mid, 0) + 1
        for m in d['members']:
            ip = [str(x.get('p') or x) for x in (m.get('ipcei') or []) if x]
            yt = m.get('ytUrl') or (('https://www.youtube.com/' + m['yt']) if m.get('yt') else '')
            li = m.get('li') or ''
            if li and not li.startswith('http'): li = 'https://www.linkedin.com/' + li.strip('/') + '/'
            nn = m.get('nn') if isinstance(m.get('nn'), dict) else {}
            nn = {k: v for k, v in nn.items() if k in ('en', 'de') and v and v != m['n']}
            ff = fte_fields(m)
            otype, oflag = m.get('otype') or '', {}
            if not otype and rid in SIBLINGS:   # Saxony / Bavaria W46 carry no organisation type – derive it from public profile, legal form and code
                otype, rule = derive_otype(m, rid[:2], fte=ff.get('fte'))
                if otype: oflag = {'otypeD': 1}; derived[rid].append({'id': m['id'], 'n': m['n'], 'otype': otype, 'rule': rule})
            orgs.append({'r': rid, 'cc': m.get('cc') or rid[:2], 'id': m['id'], 'n': m['n'], **({'nn': nn} if nn else {}), 'short': m.get('short') or m['n'], 'city': m.get('city') or '',
                         'code': m.get('code') or '', 'codes2': m.get('codes2') or '', 's': m.get('s') or '', 'url': m.get('url') or '',
                         'li': li, 'yt': yt, 'ipcei': ' · '.join(dict.fromkeys(ip)), 'otype': otype, **oflag,
                         'ver': bool(m.get('verified')), 'last': last.get(m['id'], ''), 'n31': n31.get(m['id'], 0), **ff})
    if CODE:
        codes = {k: {'cs': v[0], 'en': v[1], 'de': DE_CODE.get(k, v[1]), 'seg': v[2]} for k, v in CODE.items()}
    else:
        codes = prev.get('codes', {})
    for rid, reg in regions.items():
        rows = [o for o in orgs if o['r'] == rid]
        with_fte = [o for o in rows if o.get('fte') is not None]
        reg['fte'] = sum(o['fte'] for o in with_fte); reg['fteN'] = len(with_fte); reg['fteE'] = sum(1 for o in with_fte if o.get('fteE'))
    orgs.sort(key=lambda o: (o['r'], o['n'].lower()))
    out = {'read': datetime.date.today().isoformat(), 'regions': regions, 'codes': codes, 'orgs': orgs}
    (DATA / 'otype_derived.json').write_text(json.dumps({'note': 'Organisation types derived for radars without a stated type (rule per record, for partner validation); the public index carries otype + otypeD=1 only', 'read': datetime.date.today().isoformat(), 'regions': derived}, ensure_ascii=False, indent=0), encoding='utf-8')
    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    print(f'orgs_index.json: {len(orgs)} organisations in {len(regions)} regions, {OUT.stat().st_size // 1024} KB; derived types ' + ', '.join(f'{k} {len(v)}' for k, v in derived.items()) + (f'; kept previous rows for {missing}' if missing else ''))

if __name__ == '__main__':
    main()
