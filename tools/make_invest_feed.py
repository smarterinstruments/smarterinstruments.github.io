"""Follow-on investment feed for the GR Investment tab (monitoring pack for Chips JU, part b).

Collects investment, financing, fab and expansion items from every public radar (country radars in the
hub + Saxony and Bavaria), attaches the organisation's public programme links (IPCEI public lists,
Chips Act pilot-line participants from CORDIS, Chips competence centres, first-of-a-kind facilities,
Silicon Europe clusters) and writes tools/data/invest_feed.json. Each item keeps its radar source URL
and date; nothing is estimated and no persons are named (items come from the radars, which already
exclude person names).
"""
import json, re, datetime, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
HUB = HERE.parent
DATA = HERE / 'data'
sys.path.insert(0, str(HERE))
from make_orgs_index import embedded, SIBLINGS

TYPES = {'invest', 'finance', 'fab', 'expansion', 'funding'}
FOAK = {'esmc': 'ESMC Dresden (OEF)', 'european-semiconductor-manufacturing-com': 'ESMC Dresden (OEF)', 'infineon-technologies-dresden-ag-co-kg': 'Infineon Dresden Smart Power Fab (IPF)',
        'ams-osram': 'ams-OSRAM Premstätten (IPF)', 'ams-osram-ag': 'ams-OSRAM Premstätten (IPF)', 'stmicroelectronics': 'STMicroelectronics Catania (IPF)', 'stmicroelectronics-srl': 'STMicroelectronics Catania (IPF)'}


def norm(s):
    s = (s or '').lower()
    s = re.sub(r'\(.*?\)', ' ', s)
    s = re.sub(r'\b(gmbh|ag|se|kg|co|b\.?v\.?|n\.?v\.?|s\.?a\.?|s\.?p\.?a\.?|oy|ab|ltd|inc|llc|e\.?v\.?|ggmbh|s\.?r\.?o\.?|a\.?s\.?|sp\. z o\.o\.|srl|sas|plc|the)\b', ' ', s)
    s = re.sub(r'[^a-z0-9äöüßéèàçñ]+', ' ', s)
    return ' '.join(s.split())


def key_set(name):
    n = norm(name)
    toks = [t for t in n.split() if len(t) > 2]
    return n, set(toks)


RESULTS = re.compile(r'\b(revenue|results?|quarter(ly)?|dividend|profit|guidance|EBITDA|earnings|net income|sales of|turnover|fiscal|FY ?20|Q[1-4]\b|H[12] 20|umsatz|ergebnis|tržb|výsledk|čtvrtlet)', re.I)
FUNDING = re.compile(r'\b(raised|funding round|round|series [a-d]|seed|pre-seed|grant|loan|EIB|venture|investors?|capital|financing|funding of|secured|closed|IPO|crowdfunding|EIC)\b', re.I)
INVEST = re.compile(r'\b(invest|expan|fab|plant|facility|factory|site|capacity|opened|opening|groundbreaking|broke ground|construction|build|acqui|takeover|merger|cleanroom|production line|new (?:headquarters|office|centre|center)|million|billion|bn|mil\.|mld\.)\b', re.I)


def kind_of(ty, text):
    if ty in ('invest', 'fab', 'expansion'): return 'invest'
    if RESULTS.search(text) and not re.search(r'\b(invest|expan|groundbreaking|broke ground|acqui|new fab|capacity)', text, re.I): return 'results'
    if FUNDING.search(text) and not INVEST.search(text): return 'funding'
    if FUNDING.search(text): return 'funding'
    if INVEST.search(text): return 'invest'
    return 'results'


def match(name, pool, cc=None):
    """pool: list of (normname, tokenset, label). Exact normalised name, else first-two-token containment."""
    n, toks = key_set(name)
    if not n: return None
    pool = [x for x in pool if cc is None or x[3] is None or x[3] == cc]
    for pn, pt, lab, a2 in pool:
        if pn == n: return lab
    head = ' '.join(n.split()[:2])
    if len(head) >= 6:
        for pn, pt, lab, a2 in pool:
            if pn.startswith(head) or (len(pn.split()) >= 2 and ' '.join(pn.split()[:2]) == head): return lab
    return None


def main():
    idx = json.loads((HUB / 'global_index.json').read_text(encoding='utf-8'))
    pl = json.loads((DATA / 'pl_sites_src.json').read_text(encoding='utf-8'))
    pil = json.loads((DATA / 'pillar_src.json').read_text(encoding='utf-8'))
    ipc = json.loads((DATA / 'ipcei.json').read_text(encoding='utf-8'))
    pl_pool = []
    for lid, line in pl['lines'].items():
        for p in line.get('parts', []):
            n, t = key_set(p['n']); pl_pool.append((n, t, line.get('acronym') or lid.upper(), p.get('a2')))
    ccc_pool = [(key_set(p.get('host') or p['n'])[0], key_set(p.get('host') or p['n'])[1], p['n'], p.get('a2')) for p in pil['points'] if p.get('l') == 'ccc']
    se_pool = [(key_set(p['n'])[0], key_set(p['n'])[1], 'Silicon Europe', p.get('a2')) for p in pil['points'] if p.get('l') == 'se']
    ip_pool = [(key_set(o['n'])[0], key_set(o['n'])[1], ' · '.join(sorted({x['p'] for x in o.get('p', [])})), o.get('a2')) for o in ipc['participants']]
    items, stats = [], {'radars': 0, 'items': 0, 'linked': 0}
    for r in idx['regions']:
        if not r.get('public'): continue
        rid = r['id']
        src = SIBLINGS.get(rid) or (HUB / rid.lower() / 'index.html')
        if not src.exists(): continue
        d = embedded(src); stats['radars'] += 1
        members = {m['id']: m for m in d.get('members', [])}
        for n in d.get('news', []):
            if (n.get('ty') or '') not in TYPES: continue
            try: datetime.date.fromisoformat(n['d'])
            except Exception: continue
            for mid in (n.get('m') or [])[:3]:
                m = members.get(mid)
                if not m: continue
                links = []
                ip = m.get('ipcei') or []
                if ip: links.append({'k': 'ipcei', 'l': ' · '.join(sorted({x.get('p', 'IPCEI') for x in ip if isinstance(x, dict)}) or ['IPCEI'])})
                else:
                    lab = match(m['n'], ip_pool, m.get('cc') or rid[:2])
                    if lab: links.append({'k': 'ipcei', 'l': lab})
                lab = match(m['n'], pl_pool, m.get('cc') or rid[:2])
                if lab: links.append({'k': 'pl', 'l': lab})
                lab = match(m['n'], ccc_pool, m.get('cc') or rid[:2])
                if lab: links.append({'k': 'ccc', 'l': lab})
                lab = match(m['n'], se_pool, m.get('cc') or rid[:2])
                if lab: links.append({'k': 'se', 'l': lab})
                if mid in FOAK: links.append({'k': 'foak', 'l': FOAK[mid]})
                items.append({'d': n['d'], 'r': rid, 'cc': m.get('cc') or rid[:2], 'id': mid, 'n': m['n'], 'short': m.get('short') or m['n'], 'city': m.get('city') or '',
                              'code': m.get('code') or '', 'ty': n.get('ty'), 'kind': kind_of(n.get('ty'), n.get('en') or n.get('cs') or ''), 'src': n.get('src') or '', 'u': n.get('u') or '', 'card': f"{r['url']}#member-{mid}",
                              'cs': n.get('cs') or n.get('en') or '', 'en': n.get('en') or n.get('cs') or '', 'de': n.get('de') or n.get('en') or '', 'links': links})
                stats['items'] += 1; stats['linked'] += bool(links)
    # no persons in the hub feed: reword listed phrases, then assert the listed names are gone
    rw = json.loads((DATA / 'feed_rewords.json').read_text(encoding='utf-8'))
    for it in items:
        for L in ('cs', 'en', 'de'):
            for old, new in rw['subs']:
                it[L] = it[L].replace(old, new)
    bad = [(it['r'], it['id'], nm) for it in items for nm in rw['names'] if any(nm in it[L] for L in ('cs', 'en', 'de'))]
    assert not bad, f'person names left in feed texts: {bad}'
    items.sort(key=lambda x: (x['d'], x['n']), reverse=True)
    out = {'read': datetime.date.today().isoformat(), 'types': sorted(TYPES), 'stats': stats, 'items': items,
           'note': 'Items of type investment/financing/fab/expansion from the public radars; programme links from public lists only (IPCEI ME 2018 / ME-CT 2023 / AST earmarked, Chips Act pilot-line participants per CORDIS, Chips competence centres per acccess.eu, FOAK status decisions, Silicon Europe members). No estimates, no persons.'}
    (DATA / 'invest_feed.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    by = {}
    for it in items: by[it['r']] = by.get(it['r'], 0) + 1
    print(f"invest_feed.json: {stats['items']} items from {stats['radars']} radars, {stats['linked']} with a programme link; per radar " + ', '.join(f'{k} {v}' for k, v in sorted(by.items(), key=lambda kv: -kv[1])))


if __name__ == '__main__':
    main()
