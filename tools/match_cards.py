"""Deep links from hub map markers to organisation cards in the country and regional radars.

Every marker that is an organisation, or lists organisations (pilot-line sites, IPCEI participants,
actors of a critical node), is matched by name against the cross-radar organisation index
(tools/data/orgs_index.json) within the same country.  A match gives the card link
<radar url>#member-<id>; without a match the marker links to the country radar with the search
pre-filled (<radar url>?q=<name>) so nobody has to type the name again.  Names only, same country,
exact normalised name first, then a guarded containment – nothing is guessed across countries.
"""
import json, re, unicodedata
from pathlib import Path

DATA = Path(__file__).resolve().parent / 'data'

LEGAL = r'(?:\s|,)(gmbh|ag|s\.?r\.?o\.?|a\.?s\.?|sa|sas|sasu|sarl|s\.?l\.?|sau|lda|srl|s\.?p\.?a\.?|spa|ltd|limited|inc|corp|corporation|kg|bv|b\.v\.|nv|n\.v\.|vzw|asbl|a\.s\.b\.l\.|plc|se|oy|oyj|ab|aps|ou|o\.?\u00fc\.?|ltda|llc|lp|mbh|e\.?v\.?|z\.?s\.?|z\.?\u00fa\.?|o\.?p\.?s\.?|d\.?o\.?o\.?|sp\.? z o\.?o\.?|kft|zrt|nyrt|pvt|s\.?r\.?l\.?|pte|pty|sdn|bhd|kk|k\.k\.|co\.?|co\. kg|and co\.? kg)(?=\s|,|$)'

def norm(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'\([^)]*\)', ' ', s)                 # parentheses: (HQ), (CUDA / Blackwell), (SAL)
    s = s.replace('&', ' and ')
    for _ in range(3): s = re.sub(LEGAL, ' ', s)   # legal forms at the end: "gmbh and co kg" needs several passes
    s = re.sub(r'\s+(and|und|et|y|en)\s*$', ' ', s)
    s = re.sub(r'[^a-z0-9]+', ' ', s).strip()
    return re.sub(r'\s+', ' ', s)

def _core(s):   # the first token(s) before a dash / colon: "ESMC – Open EU Foundry" → "ESMC"
    return re.split(r'\s[–\-:]\s', s or '', maxsplit=1)[0]

class Matcher:
    def __init__(self, orgs, regions):
        self.reg = {r['id']: r for r in regions if r.get('url')}
        self.by_cc = {}; self.alias = {}; self.brand = {}
        for o in orgs:
            r = self.reg.get(o.get('r'))
            if not r: continue
            n, sh = norm(o.get('n')), norm(o.get('short'))
            self.by_cc.setdefault(o.get('cc'), []).append((n, sh, norm(o.get('city')), o))
            # acronyms and alternative names in parentheses: "United Microelectronics Corporation (UMC)", "BE Semiconductor Industries N.V. (Besi)"
            for grp in re.findall(r'\(([^)]*)\)', o.get('n') or ''):
                for a in re.split(r'\s[–\-]\s|,|;| / ', grp):
                    a = norm(a)
                    if 2 <= len(a) <= 40 and 1 <= len(a.split()) <= 4 and not a.isdigit(): self.alias.setdefault((o.get('cc'), a), []).append(o)
            for b in {n.split()[0] if n else '', sh.split()[0] if sh else ''}:
                if len(b) >= 3: self.brand.setdefault((o.get('cc'), b), []).append(o)
        self.country_radar = {}   # cc → the one country-level radar (None when several regional radars share the country)
        for r in self.reg.values():
            cc = r.get('a2')
            if r.get('level', 'country') == 'country' and r.get('public'):
                self.country_radar[cc] = r if cc not in self.country_radar else None

    def card(self, o):
        r = self.reg[o['r']]
        return {'u': r['url'] + '#member-' + o['id'], 'r': o['r'], 'n': o.get('n')}

    def find(self, name, cc, city=None):
        """exact normalised name or short name within the country; then containment of a long enough name
        (≥ 2 tokens or ≥ 7 characters) in one direction; several hits → prefer the same city, then the longest name"""
        k = norm(name); kc = norm(_core(name)); cands = self.by_cc.get(cc, [])
        if not k: return None
        for key in (k, kc):
            if len(key) < 3: continue
            hits = [o for (n, s, c, o) in cands if n == key or (s and s == key)] or self.alias.get((cc, key), [])
            if hits: return self._pick(hits, city)
        if len(kc.split()) == 1 and len(kc) >= 3:   # a brand alone ("ASML", "Amkor", "Bosch"): the organisation whose name starts with it
            hits = self.brand.get((cc, kc), [])
            if len(hits) == 1: return hits[0]
            if hits: return self._pick(hits, city, brand=True)
        def strong(x): return len(x) >= 10 or (len(x.split()) >= 2 and len(x) >= 7)   # long enough to be distinctive
        if strong(k):
            hits = [o for (n, s, c, o) in cands if (strong(n) and (n in k or k in n)) or (s and strong(s) and (s in k or k in s))]
            if hits: return self._pick(hits, city)
        return None

    def _pick(self, hits, city, brand=False):
        if len(hits) == 1: return hits[0]
        home = [o for o in hits if self.reg[o['r']].get('a2') == o.get('cc')]   # the organisation's home radar before a regional radar that lists it as a foreign member
        if home: hits = home
        if len(hits) == 1: return hits[0]
        kc = norm(city)
        same = [o for o in hits if kc and norm(o.get('city')) == kc]
        if len(same) == 1: return same[0]
        if brand:   # several organisations of one brand and no city match: only a plainly generic entry (brand + at most one word) is safe
            gen = [o for o in hits if len(norm(o.get('n')).split()) <= 2]
            return gen[0] if len(gen) == 1 else None
        pool = same or hits
        return sorted(pool, key=lambda o: -len(o.get('n') or ''))[0]

    def q(self, name, cc):
        r = self.country_radar.get(cc)
        if not r or not name: return None
        from urllib.parse import quote
        return {'u': r['url'] + '?q=' + quote(re.sub(r'\s*\([^)]*\)', '', _core(name)).strip()), 'r': r['id']}

def apply(pts, orgs, regions, atlas_nodes, stats=None):
    """annotate the point list in place: p.card / p.q, site.card / site.q, member.card, p.actors; returns stats"""
    M = Matcher(orgs, regions)
    st = {} if stats is None else stats
    def mark(obj, names, cc, city=None, layer=''):
        for nm in names:
            if not nm: continue
            o = M.find(nm, cc, city)
            if o:
                obj['card'] = M.card(o); st[layer + ':card'] = st.get(layer + ':card', 0) + 1; return True
        q = M.q(names[0] if names else '', cc)
        if q: obj['q'] = q; st[layer + ':q'] = st.get(layer + ':q', 0) + 1
        return False
    nodes = {n['id']: n for n in atlas_nodes}
    for p in pts['points']:
        l = p['l']
        if l == 'cap': continue
        if l == 'cn':
            n = nodes.get(p.get('nid')); acts = []
            for a in re.split(r',|;| / ', re.sub(r'\([^)]*\)', '', (n or {}).get('actorsEn') or (n or {}).get('actors') or '')):
                a = a.strip(' .')
                if len(a) < 3: continue
                o = M.find(a, p.get('a2'), p.get('city'))
                acts.append({'n': a, **({'card': M.card(o)} if o else {})})
            if acts: p['actors'] = acts; st['cn:actors'] = st.get('cn:actors', 0) + sum(1 for a in acts if 'card' in a); st['cn:actorsAll'] = st.get('cn:actorsAll', 0) + len(acts)
            continue
        if l == 'ipcei':
            for m in p.get('members') or []:
                o = M.find(m['n'], p.get('a2'), p.get('city'))
                if o: m['card'] = M.card(o); st['ipcei:card'] = st.get('ipcei:card', 0) + 1
                else: st['ipcei:none'] = st.get('ipcei:none', 0) + 1
            continue
        names = [p.get('n')]
        if l in ('ccc', 'det', 'pl', 'sea') and p.get('host'): names += [h.strip() for h in re.split(r',| / ', p['host']) if h.strip()]
        if l == 'foak': names = [_core(p.get('n'))] + [h.strip() for h in re.split(r',', p.get('host') or '') if h.strip()]
        if l == 'corp': names = [p.get('n')]
        mark(p, names, p.get('a2'), p.get('city'), l)
        for s in p.get('sites') or []:
            mark(s, [s.get('n')], s.get('a2'), s.get('city'), 'plsite')
    return st

if __name__ == '__main__':
    pts = json.loads((DATA / 'points.json').read_text(encoding='utf-8'))
    orgs = json.loads((DATA / 'orgs_index.json').read_text(encoding='utf-8'))['orgs']
    regions = json.loads((DATA / 'global_index_src.json').read_text(encoding='utf-8'))['regions']
    nodes = json.loads((DATA / 'atlas.json').read_text(encoding='utf-8'))['nodes']
    st = apply(pts, orgs, regions, nodes)
    print(json.dumps(st, indent=1))
    for p in pts['points']:
        if p['l'] in ('cap',): continue
        if p['l'] == 'cn': print('CN', p['n'][:40], '→', [(a['n'], a.get('card', {}).get('n')) for a in p.get('actors', [])]); continue
        if p['l'] == 'ipcei': print('IP', p['city'], p['a2'], '→', [(m['n'][:30], m.get('card', {}).get('n', '-')[:30]) for m in (p.get('members') or [])[:4]]); continue
        print(p['l'], p['a2'], (p.get('n') or '')[:34], '→', (p.get('card') or {}).get('n') or ('q:' + p['q']['u'][-30:] if p.get('q') else '-'))
        for s in p.get('sites') or []: print('    site', s['a2'], s['n'][:30], '→', (s.get('card') or {}).get('n') or ('q' if s.get('q') else '-'))
