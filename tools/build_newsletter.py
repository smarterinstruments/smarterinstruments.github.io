#!/usr/bin/env python3
"""Newsletter export of a radar edition (spec: "Newsletter jako výstup radaru", v0.1, 28 Nov 2026).

The radar stays the single source of truth; the newsletter is its export for a period. One generator for every radar of the family
(country radars in the hub, Saxony, Bavaria, member radar): parameters differ, the template does not.

usage: build_newsletter.py --radar <index.html or radar.json> [--id cz]
       build_newsletter.py --scope world|europe|americas|asia [--to 2026-12-01]   (standard newsletters: every public radar of the scope merged) [--days 7|31] [--lang cs,en,de] [--max 5] [--segment fab,design]
                           [--calls tools/data/calls.json] [--events tools/data/gr_data.json] [--out out/newsletter]
Outputs <out>/<id>/<edition>.<lang>.{md,html} and <edition>.json (newsletter_items.json model of the spec) + a checklist report.
Rules baked in: items in our own words from the radar (no quotes), organisations and domains only (no personal data), forbidden-word
check (the research aid that must never appear, matchmaking data), every item with a link and a date, calls with deadline, calendar
with confirmed / typical-date marks, EN/DE diacritics check. Editor's intro is a placeholder – a person writes it before sending.
"""
import argparse, json, re, datetime, pathlib, html, collections, sys

T = {
 'cs': {'subject': '[CNSC Radar – {radar}] {period} · {top}', 'intro': 'Úvod editora (3 věty: co je nového a proč je to důležité pro ČR – doplní editor).',
        'top': 'TOP OBDOBÍ', 'seg': 'AKTIVITA PODLE SEGMENTŮ', 'calls': 'VÝZVY A TERMÍNY (do 60 dní)', 'cal': 'KALENDÁŘ (8 týdnů)', 'src': 'ZDROJE ČÍSLA',
        'period_w': 'týden do {d}', 'period_m': '31 dní do {d}', 'items': 'položek', 'orgs': 'organizací', 'deadline': 'uzávěrka', 'confirmed': 'potvrzeno',
        'typical': 'typický termín – ověřit', 'ongoing': 'průběžně', 'verify': 'ověřit', 'footer': 'Vydává CNSC z.s. · nástroj Smarter Instruments s.r.o. · edice radaru {ed} ({url}) · odhlásit: {unsub} · zásady zpracování údajů: {privacy} · kontakt: info@semicz.cz',
        'unsub': '[odkaz doplní mailingový nástroj]', 'privacy': 'https://www.semicz.cz', 'also': 'také', 'more': 'celý radar', 'none': 'V tomto období nejsou položky.'},
 'en': {'subject': '[CNSC Radar – {radar}] {period} · {top}', 'intro': 'Editor’s intro (3 sentences: what is new and why it matters – written by the editor).',
        'top': 'TOP OF THE PERIOD', 'seg': 'ACTIVITY BY SEGMENT', 'calls': 'CALLS AND DEADLINES (next 60 days)', 'cal': 'CALENDAR (8 weeks)', 'src': 'SOURCES OF THIS ISSUE',
        'period_w': 'week to {d}', 'period_m': '31 days to {d}', 'items': 'items', 'orgs': 'organisations', 'deadline': 'deadline', 'confirmed': 'confirmed',
        'typical': 'typical date – verify', 'ongoing': 'ongoing', 'verify': 'verify', 'footer': 'Published by CNSC z.s. · tool by Smarter Instruments s.r.o. · radar edition {ed} ({url}) · unsubscribe: {unsub} · privacy notice: {privacy} · contact: info@semicz.cz',
        'unsub': '[link inserted by the mailing tool]', 'privacy': 'https://www.semicz.cz', 'also': 'also', 'more': 'full radar', 'none': 'No items in this period.'},
 'de': {'subject': '[CNSC Radar – {radar}] {period} · {top}', 'intro': 'Editorial (3 Sätze: was neu ist und warum es wichtig ist – schreibt die Redaktion).',
        'top': 'TOP DES ZEITRAUMS', 'seg': 'AKTIVITÄT NACH SEGMENTEN', 'calls': 'AUSSCHREIBUNGEN UND FRISTEN (60 Tage)', 'cal': 'KALENDER (8 Wochen)', 'src': 'QUELLEN DIESER AUSGABE',
        'period_w': 'Woche bis {d}', 'period_m': '31 Tage bis {d}', 'items': 'Einträge', 'orgs': 'Organisationen', 'deadline': 'Frist', 'confirmed': 'bestätigt',
        'typical': 'typischer Termin – prüfen', 'ongoing': 'laufend', 'verify': 'prüfen', 'footer': 'Herausgeber CNSC z.s. · Werkzeug Smarter Instruments s.r.o. · Radar-Ausgabe {ed} ({url}) · abmelden: {unsub} · Datenschutz: {privacy} · Kontakt: info@semicz.cz',
        'unsub': '[Link fügt das Mailing-Tool ein]', 'privacy': 'https://www.semicz.cz', 'also': 'auch', 'more': 'ganzer Radar', 'none': 'Keine Einträge in diesem Zeitraum.'},
}
BLOCK_W = {'invest': 3, 'finance': 3, 'project': 3, 'policy': 3, 'launch': 2, 'partner': 2, 'award': 2, 'event': 1, 'people': 1, 'media': 1, 'news': 1}
SRC_W = {'press': 3, 'web': 3, 'cnsc': 3, 'member': 3, 'youtube': 2, 'linkedin': 2, 'chippening': 2, 'fair': 2}
FORBIDDEN = re.compile(r'chipdiplo|\bceias\b|b2match', re.I)
# names of persons are not allowed in radar items / newsletters (rule 1 Dec 2026): rough detector for the checklist – a title or role next to a capitalised name
PERSON = re.compile(r'\b(?i:CEO|CFO|CTO|COO|CMO|chairman|chairwoman|president|vice[- ]president|managing director|director|founder|co-founder|professor|prof\.|dr\.|ing\.|ředitel|jednatel|předseda|Geschäftsführer|Vorstand)\b[^.;]{0,25}?\b((?:[A-ZÁ-Ž]\.\s+)?[A-ZÁ-Ž][a-zá-ž]+(?:-[A-ZÁ-Ž][a-zá-ž]+)?(?:\s+(?:van|von|de|da|del|di|le|la|du)\s+)?\s+[A-ZÁ-Ž][a-zá-ž]+)|\b((?:[A-ZÁ-Ž]\.\s+)?[A-ZÁ-Ž][a-zá-ž]+\s+(?:van|von|de|da|del|di|le|la|du)\s+[A-ZÁ-Ž][a-zá-ž]+),\s*(?i:former|interim|new|chief|head|VP|senior)')
EUR_A2 = {'AT','BE','BG','CY','CZ','DE','DK','EE','ES','FI','FR','GR','HR','HU','IE','IT','LT','LU','LV','MT','NL','PL','PT','RO','SE','SI','SK','CH','NO','IS','LI','GB','UA','MD','RS','BA','ME','MK','AL','TR','DE-BY','DE-SN','DE-BW'}
AMER_A2 = {'US','CA','MX','BR','AR','CL','CO'}
ASIA_A2 = {'CN','JP','TW','KR','IN','IL','SG','MY','VN','TH','PH','ID','SA','AE','QA'}
SCOPES = {
 'world':    {'name': {'cs': 'Svět', 'en': 'World', 'de': 'Welt'}, 'in': lambda a2: True, 'calls': True, 'ev': lambda w, sc: True},
 'europe':   {'name': {'cs': 'Evropa', 'en': 'Europe', 'de': 'Europa'}, 'in': lambda a2: a2 in EUR_A2, 'calls': True, 'ev': lambda w, sc: sc == 'EU' or any(w.endswith(', ' + c) for c in EUR_A2) or w == 'Europe'},
 'americas': {'name': {'cs': 'Amerika', 'en': 'Americas', 'de': 'Amerika'}, 'in': lambda a2: a2 in AMER_A2, 'calls': False, 'ev': lambda w, sc: any(x in w for x in ('USA', ', US', 'Canada', ', CA', 'Mexico', 'Brazil'))},
 'asia':     {'name': {'cs': 'Asie', 'en': 'Asia', 'de': 'Asien'}, 'in': lambda a2: a2 in ASIA_A2, 'calls': False, 'ev': lambda w, sc: any(w.endswith(', ' + c) or w == n for c, n in (('JP', 'Japan'), ('TW', 'Taiwan'), ('CN', 'China'), ('KR', 'Korea'), ('IN', 'India'), ('IL', 'Israel'), ('SG', 'Singapore'), ('MY', 'Malaysia')))},
}
SCOPE_TITLE = {'cs': 'Global and EU Semiconductor Value Chain Radar – {s}', 'en': 'Global and EU Semiconductor Value Chain Radar – {s}', 'de': 'Global and EU Semiconductor Value Chain Radar – {s}'}

def load_scope(scope, hub, to):
    """Merge every public radar of the scope (hub/global_index.json) into one radar-like dict: members, news, events, segments, types,
    with a country code on every member; the sibling clones ../saxony-radar and ../bavaria-radar stand in for the two German radars."""
    idx = json.loads((hub / 'global_index.json').read_text(encoding='utf-8'))
    sib = {'DE-SN': hub.parent / 'saxony-radar' / 'index.html', 'DE-BY': hub.parent / 'bavaria-radar' / 'index.html'}
    D = {'meta': {'edition': f"W{to.isocalendar()[1]:02d}/{to.year}", 'updated': to.isoformat(), 'title': {k: v.format(s=SCOPES[scope]['name'][k]) for k, v in SCOPE_TITLE.items()}, 'region': scope},
         'members': [], 'news': [], 'events': [], 'segments': [], 'types': [], 'radars': []}
    segs, types = {}, {}
    for r in idx['regions']:
        if not r.get('public') or not SCOPES[scope]['in'](r['id'] if r['id'].startswith('DE-') else r['a2']): continue
        src = sib.get(r['id']) or (hub / r['id'].lower() / 'index.html')
        if not src.exists(): continue
        d = load_radar(src); rid = r['id']
        D['radars'].append({'id': rid, 'edition': d['meta'].get('edition'), 'updated': d['meta'].get('updated'), 'url': r.get('url') or ''})
        for m in d['members']:
            m = dict(m); m['id'] = f"{rid}:{m['id']}"; m.setdefault('cc', r['a2']); D['members'].append(m)
        for n in d.get('news', []):
            n = dict(n); n['m'] = [f"{rid}:{x}" for x in (n.get('m') or [])]; D['news'].append(n)
        for e in d.get('events', []):
            e = dict(e); e['m'] = [f"{rid}:{x}" for x in (e.get('m') or [])]; D['events'].append(e)
        for sg in d.get('segments', []): segs.setdefault(sg['id'], sg)
        for ty in d.get('types', []): types.setdefault(ty['id'], ty)
    order = ['design', 'software', 'equipment', 'metrology', 'subsystems', 'materials', 'fab', 'distribution', 'downstream', 'ecosystem']
    D['segments'] = [segs[k] for k in order if k in segs] + [v for k, v in segs.items() if k not in order]
    D['types'] = list(types.values())
    return D

def L(o, lang):
    return (o.get(lang) or o.get('en') or o.get('cs') or '') if isinstance(o, dict) else (o or '')

def fdate(iso, lang):
    if not iso: return ''
    y, m, d = (int(x) for x in iso.split('-'))
    return f'{d}. {m}. {y}' if lang in ('cs', 'de') else datetime.date(y, m, d).strftime('%-d %b %Y')

def load_radar(path):
    p = pathlib.Path(path); txt = p.read_text(encoding='utf-8')
    if p.suffix == '.html':
        m = re.search(r'<script[^>]*id="radar-data"[^>]*>(.*?)</script>', txt, re.S); txt = m.group(1).replace('<\\/', '</')
    return json.loads(txt)

def title_of(text, n=12):
    s = re.split(r'(?<=[.!?:;])\s', text.strip(), maxsplit=1)[0]
    w = s.split()
    return (' '.join(w[:n]) + ('…' if len(w) > n else '')).rstrip('.:;')

def domain(u):
    m = re.match(r'https?://([^/]+)', u or ''); d = m.group(1).lower() if m else ''
    return re.sub(r'^www\.', '', d)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--radar', default=None); ap.add_argument('--scope', default=None, choices=list(SCOPES)); ap.add_argument('--to', default=None); ap.add_argument('--id', default=None); ap.add_argument('--days', type=int, default=31)
    ap.add_argument('--lang', default='cs,en'); ap.add_argument('--max', type=int, default=5); ap.add_argument('--segment', default='')
    ap.add_argument('--calls', default=str(pathlib.Path(__file__).parent / 'data' / 'calls.json')); ap.add_argument('--events', default=str(pathlib.Path(__file__).parent / 'data' / 'gr_data.json'))
    ap.add_argument('--out', default=str(pathlib.Path(__file__).parents[1] / 'out' / 'newsletter')); ap.add_argument('--radar-url', default='')
    a = ap.parse_args()
    if not a.radar and not a.scope: ap.error('--radar or --scope is required')
    HUB = pathlib.Path(__file__).parents[1]
    if a.scope:
        to = datetime.date.fromisoformat(a.to) if a.to else datetime.date.today()
        D = load_scope(a.scope, HUB, to); a.radar_url = a.radar_url or 'https://smarterinstruments.github.io/'
    else:
        D = load_radar(a.radar)
    meta = D['meta']; rid = a.id or (meta.get('region') or 'radar').lower().replace('-', '_')
    SC = SCOPES.get(a.scope) if a.scope else None
    upd = datetime.date.fromisoformat(meta['updated']); since = upd - datetime.timedelta(days=a.days)
    radar_url = a.radar_url or (meta.get('hub', {}).get('card') if isinstance(meta.get('hub'), dict) else '') or ''
    members = {m['id']: m for m in D['members']}; segs = {s['id']: s for s in D['segments']}
    seg_filter = set(x for x in a.segment.split(',') if x)
    # items from news[] of the period: score = block weight × source priority × freshness (ring 1 = 2, ring 2 = 1)
    items, seen, excluded = [], set(), []
    for n in D.get('news', []):
        try: d = datetime.date.fromisoformat(n['d'])
        except Exception: continue
        if not (since < d <= upd): continue
        mids = [x for x in (n.get('m') or []) if x in members]
        if not mids: continue
        m0 = members[mids[0]]
        if seg_filter and m0.get('s') not in seg_filter: continue
        if any(PERSON.search(n.get(k) or '') for k in ('cs', 'en', 'de')): excluded.append((m0['n'], n['d'], (n.get('en') or n.get('cs') or '')[:70])); continue
        key = (n.get('en') or n.get('cs') or '')[:80].lower(); key2 = (n.get('u') or '', n['d']) if n.get('u') else None
        if key in seen or (key2 and key2 in seen):
            prev = next((x for x in items if x['_k'] in (key, key2)), None)
            if prev:
                for x in mids:
                    if members[x]['n'] not in prev['orgs']: prev['orgs'].append(members[x]['n'])
            continue
        seen.add(key); seen.add(key2) if key2 else None
        fresh = 2 if (upd - d).days <= 7 else 1
        items.append({'_k': key2 or key, 'id': f"{rid}-{meta['edition']}-{len(items)+1:03d}".replace('/', '-').replace(' ', '-'), 'radar': rid, 'date': n['d'], 'block': n.get('ty', 'news'),
                      'org': m0['n'], 'orgs': [members[x]['n'] for x in mids], 'country': (m0.get('cc') or ''), 'seg': m0.get('s'), 'url': n.get('u') or m0.get('url') or '',
                      'source_kind': n.get('src', ''), 'source_name': n.get('sn', ''), 'score': BLOCK_W.get(n.get('ty'), 1) * SRC_W.get(n.get('src'), 1) * fresh, 'top': bool(n.get('top')),
                      'lang': {k: (n.get(k) or n.get('en') or n.get('cs') or '') for k in ('cs', 'en', 'de')}})
    for x in items: x.pop('_k', None)
    items.sort(key=lambda x: (-(x['score'] + (5 if x['top'] else 0)), x['date']))
    top = items[:a.max]; top_ids = {x['id'] for x in top}
    by_seg = collections.OrderedDict()
    for s in D['segments']:
        rows = [x for x in items if x['seg'] == s['id'] and x['id'] not in top_ids][:a.max]
        if rows: by_seg[s['id']] = rows
    # calls (60 days) and calendar (8 weeks) from the hub data; CZ calls only for the Czech radar
    calls, cal = [], []
    if pathlib.Path(a.calls).exists():
        C = json.loads(pathlib.Path(a.calls).read_text(encoding='utf-8'))
        for c in C['items']:
            if c.get('scope') == 'CZ' and rid != 'cz': continue
            if SC and not SC['calls']: continue
            if c.get('d'):
                dd = datetime.date.fromisoformat(c['d'])
                if dd < upd or (dd - upd).days > 60: continue
            calls.append(c)
        calls.sort(key=lambda c: (c['d'] is None, c['d'] or ''))
    if pathlib.Path(a.events).exists():
        G = json.loads(pathlib.Path(a.events).read_text(encoding='utf-8'))
        for e in G['events']:
            if e.get('type') == 'call' or not e.get('d') or e.get('status') == 'Zrušeno': continue
            if SC and not SC['ev'](L(e.get('where'), 'en') if isinstance(e.get('where'), dict) else (e.get('where') or ''), e.get('scope')): continue
            dd = datetime.date.fromisoformat(e['d'])
            if dd < upd or (dd - upd).days > 56: continue
            cal.append(e)
        cal.sort(key=lambda e: e['d'])
    for e in D.get('events', []):   # the radar's own events of the organisations
        try: dd = datetime.date.fromisoformat(e['d'])
        except Exception: continue
        if upd <= dd <= upd + datetime.timedelta(days=56):
            cal.append({'n': {k: L(e, k) for k in ('cs', 'en', 'de')}, 'd': e['d'], 'where': '', 'org': ', '.join(members[x]['n'] for x in e.get('m', []) if x in members), 'status': 'Potvrzen', 'src': e.get('u', ''), 'own': True})
    cal.sort(key=lambda e: e['d'])
    # sources of the issue: organisations + domains (no persons)
    srcs = collections.OrderedDict()
    for x in top + [r for rows in by_seg.values() for r in rows]:
        for o in x['orgs']:
            mm = next((m for m in members.values() if m['n'] == o), None)
            srcs.setdefault(o, domain((mm or {}).get('url') or x['url']))
    out_dir = pathlib.Path(a.out) / rid; out_dir.mkdir(parents=True, exist_ok=True)
    ed = meta['edition'].replace('/', '-').replace(' ', '-')
    nl = {'radar': rid, 'scope': a.scope, 'name': (SC['name'] if SC else None), 'radars': D.get('radars', []), 'edition': meta['edition'], 'updated': meta['updated'], 'period_days': a.days, 'radar_url': radar_url, 'top': top, 'segments': {k: v for k, v in by_seg.items()}, 'calls': calls, 'calendar': cal, 'sources': srcs}
    (out_dir / f'{ed}.json').write_text(json.dumps(nl, ensure_ascii=False, indent=1), encoding='utf-8')
    report = []
    for lang in a.lang.split(','):
        t = T[lang]; radar_name = L(meta.get('title'), lang)
        period = (t['period_w'] if a.days <= 7 else t['period_m']).format(d=fdate(meta['updated'], lang))
        subj = t['subject'].format(radar=radar_name, period=f"{meta['edition']} · {period}", top=(top[0]['org'].split(' (')[0] + ': ' + title_of(top[0]['lang'][lang])) if top else '')
        utm = f"?utm_source=newsletter&utm_medium=email&utm_campaign={rid}-{ed}" if radar_url else ''
        def item_md(x):
            tag = L(next((ty for ty in D['types'] if ty['id'] == x['block']), {}), lang) or x['block']
            others = ', '.join(x['orgs'][1:])
            return f"- **{x['org']} ({x['country']})** – {x['lang'][lang]} {fdate(x['date'], lang)}{(' · ' + t['also'] + ': ' + others) if others else ''}. [{x['source_name'] or 'link'}]({x['url']}) [{tag}]"
        def call_md(c):
            st = {'Potvrzen': t['confirmed'], 'Typický termín – ověřit': t['typical'], 'Ověřit': t['verify'], 'Průběžně': t['ongoing']}.get(c['status'], c['status'])
            when = f"{t['deadline']} {fdate(c['d'], lang)}{(' ' + c['time']) if c.get('time') else ''}" if c.get('d') else t['ongoing']
            return f"- **{L(c['n'], lang)}** – {when} ({st}). {L(c.get('amount'), lang)}. [{domain(c['src'])}]({c['src']})"
        def cal_md(e):
            st = {'Potvrzen': t['confirmed'], 'Typický termín – ověřit': t['typical'], 'Ověřit': t['verify'], 'Průběžně': t['ongoing']}.get(e['status'], e['status'])
            where = L(e.get('where'), lang); org = e.get('org', '')
            return f"- {fdate(e['d'], lang)}{('–' + fdate(e['end'], lang)) if e.get('end') else ''} **{L(e['n'], lang)}**{(', ' + where) if where else ''}{(' · ' + org) if org else ''} ({st}){(' [' + domain(e['src']) + '](' + e['src'] + ')') if e.get('src') else ''}"
        md = [f"# {subj}", '', f"_{t['intro']}_", '']
        md += [f"## {t['top']}", ''] + ([item_md(x) for x in top] or [t['none']]) + ['']
        if by_seg:
            md += [f"## {t['seg']}", '']
            for sid, rows in by_seg.items():
                md += [f"### {L(segs[sid], lang)} ({len(rows)} {t['items']})", ''] + [item_md(x) for x in rows] + ['']
        if calls: md += [f"## {t['calls']}", ''] + [call_md(c) for c in calls] + ['']
        if cal: md += [f"## {t['cal']}", ''] + [cal_md(e) for e in cal] + ['']
        md += [f"## {t['src']}", '', ' · '.join(f"{o} ({d})" if d else o for o, d in srcs.items()), '']
        md += ['---', t['footer'].format(ed=meta['edition'], url=(radar_url + utm) if radar_url else '–', unsub=t['unsub'], privacy=t['privacy']), '']
        text = '\n'.join(md); (out_dir / f'{ed}.{lang}.md').write_text(text, encoding='utf-8')
        # e-mail HTML: inline styles only, one column, no external resources
        def inl(s):
            s = html.escape(s); s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s); s = re.sub(r'_(.+?)_', r'<em>\1</em>', s)
            return re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2" style="color:#0b57d0">\1</a>', s)
        h = [f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{html.escape(subj)}</title></head><body style="margin:0;padding:24px;background:#f4f6f8;font-family:Arial,Helvetica,sans-serif;color:#1d2433;font-size:15px;line-height:1.45"><div style="max-width:680px;margin:0 auto;background:#fff;border-radius:10px;padding:28px 32px">']
        for line in md:
            if line.startswith('# '): h.append(f'<h1 style="font-size:22px;margin:0 0 12px">{inl(line[2:])}</h1>')
            elif line.startswith('## '): h.append(f'<h2 style="font-size:13px;letter-spacing:.08em;color:#5b6472;margin:22px 0 8px;text-transform:uppercase">{inl(line[3:])}</h2>')
            elif line.startswith('### '): h.append(f'<h3 style="font-size:15px;margin:14px 0 6px">{inl(line[4:])}</h3>')
            elif line.startswith('- '): h.append(f'<p style="margin:0 0 10px;padding-left:14px;border-left:3px solid #dfe5ee">{inl(line[2:])}</p>')
            elif line == '---': h.append('<hr style="border:0;border-top:1px solid #dfe5ee;margin:20px 0">')
            elif line.strip(): h.append(f'<p style="margin:0 0 10px;{"font-size:12.5px;color:#5b6472" if line.startswith(("Vydává", "Published", "Herausgeber")) else ""}">{inl(line)}</p>')
        h.append('</div></body></html>'); (out_dir / f'{ed}.{lang}.html').write_text('\n'.join(h), encoding='utf-8')
        # checklist
        bad_mail = [m for m in re.findall(r'[\w.+-]+@[\w-]+\.[\w.]+', text) if m != 'info@semicz.cz']
        diacr = len(re.findall(r'[ěščřžůťďň]', text)) if lang != 'cs' else 0
        missing = [x['id'] for x in top + [r for rows in by_seg.values() for r in rows] if not x['url'] or not x['date']]
        persons = [m.group(0) for m in PERSON.finditer(text)]
        report.append(f"{lang}: subject='{subj}' · top {len(top)} · segments {len(by_seg)} · calls {len(calls)} · calendar {len(cal)} · sources {len(srcs)} · forbidden {len(FORBIDDEN.findall(text))} · personal e-mails {len(bad_mail)} · items without link/date {len(missing)} · diacritics(EN/DE) {diacr} · names of persons (check) {len(persons)}" + (f" → {persons[:3]}" if persons else ''))
    print(f"newsletter {rid} {meta['edition']} → {out_dir}"); print('\n'.join(report))
    if excluded: print(f"excluded {len(excluded)} item(s) naming persons (rule: organisations only): " + ' | '.join(f"{o} {d}: {t}" for o, d, t in excluded))

if __name__ == '__main__':
    main()
