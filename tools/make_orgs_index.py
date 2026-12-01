#!/usr/bin/env python3
"""Cross-radar organisation index for the GR tab "Organisations" (search by taxonomy code across every public radar, CSV export).

Reads the data embedded in the published radar pages (<script id="radar-data">), so the index cannot drift from what is live:
  - country radars inside the hub: <hub>/<cc>/index.html (records with public: true in global_index.json)
  - Saxony and Bavaria: sibling clones ../saxony-radar/index.html and ../bavaria-radar/index.html (skipped with a warning if absent;
    the committed data/orgs_index.json then keeps their last rows)
Writes tools/data/orgs_index.json: {read, regions: {id: {name, edition, updated, url}}, codes: {code: {cs,en,de,seg}}, orgs: [...]}.
Public data only: organisation names, cities, websites, LinkedIn company pages, YouTube channels, taxonomy codes, IPCEI programmes from
public lists, last public activity date – no personal data.
"""
import json, re, sys, datetime, pathlib

HUB = pathlib.Path(__file__).resolve().parents[1]
DATA = HUB / 'tools' / 'data'
OUT = DATA / 'orgs_index.json'
SIBLINGS = {'DE-SN': HUB.parent / 'saxony-radar' / 'index.html', 'DE-BY': HUB.parent / 'bavaria-radar' / 'index.html'}

sys.path.insert(0, str(HUB.parent / 'bavaria-radar' / 'tools'))
try:
    from shared_taxonomy import CODE, DE_CODE
except Exception:  # fall back to the codes stored in the previous index
    CODE, DE_CODE = None, None

def embedded(path):
    html = path.read_text(encoding='utf-8')
    m = re.search(r'<script[^>]*id="radar-data"[^>]*>(.*?)</script>', html, re.S)
    if not m: raise SystemExit(f'no radar-data in {path}')
    return json.loads(m.group(1).replace('<\\/', '</'))

def main():
    idx = json.loads((HUB / 'global_index.json').read_text(encoding='utf-8'))
    prev = json.loads(OUT.read_text(encoding='utf-8')) if OUT.exists() else {'regions': {}, 'orgs': [], 'codes': {}}
    regions, orgs, missing = {}, [], []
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
            orgs.append({'r': rid, 'cc': m.get('cc') or rid[:2], 'id': m['id'], 'n': m['n'], **({'nn': nn} if nn else {}), 'short': m.get('short') or m['n'], 'city': m.get('city') or '',
                         'code': m.get('code') or '', 'codes2': m.get('codes2') or '', 's': m.get('s') or '', 'url': m.get('url') or '',
                         'li': li, 'yt': yt, 'ipcei': ' · '.join(dict.fromkeys(ip)), 'otype': m.get('otype') or '',
                         'ver': bool(m.get('verified')), 'last': last.get(m['id'], ''), 'n31': n31.get(m['id'], 0)})
    if CODE:
        codes = {k: {'cs': v[0], 'en': v[1], 'de': DE_CODE.get(k, v[1]), 'seg': v[2]} for k, v in CODE.items()}
    else:
        codes = prev.get('codes', {})
    orgs.sort(key=lambda o: (o['r'], o['n'].lower()))
    out = {'read': datetime.date.today().isoformat(), 'regions': regions, 'codes': codes, 'orgs': orgs}
    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    print(f'orgs_index.json: {len(orgs)} organisations in {len(regions)} regions, {OUT.stat().st_size // 1024} KB' + (f'; kept previous rows for {missing}' if missing else ''))

if __name__ == '__main__':
    main()
