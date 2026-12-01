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
for tok, f in [('/*__WORLD__*/', 'world.json'), ('/*__EUROPE__*/', 'europe.json'), ('/*__ESRA__*/', 'esra.json'), ('/*__POINTS__*/', 'points.json')]:
    assert T.count(tok) == 1, tok; T = T.replace(tok, J(json.loads((DATA / f).read_text(encoding='utf-8'))))
assert T.count('/*__INDEX__*/') == 1; T = T.replace('/*__INDEX__*/', J(idx))

# GR tabs (overview, event calendar, main players, SVC start-ups, top movers, sources) – block from tools/gr_block.html, data from tools/data/gr_data.json
GRB = (HUB / 'tools' / 'gr_block.html').read_text(encoding='utf-8')
def seg(name):
    m = re.search(r'<!--%s-->\n?(.*?)<!--/%s-->' % (name, name), GRB, re.S); assert m, name; return m.group(1)
gr = json.loads((DATA / 'gr_data.json').read_text(encoding='utf-8'))
gr['atlas'] = json.loads((DATA / 'atlas.json').read_text(encoding='utf-8'))   # Silicon Atlas critical nodes, routes, scenarios (tools/make_atlas.py)
gr['ipcei'] = json.loads((DATA / 'ipcei.json').read_text(encoding='utf-8'))   # IPCEI participants from public lists (tools/make_ipcei.py)
gr['calls'] = json.loads((DATA / 'calls.json').read_text(encoding='utf-8'))
import shutil; shutil.copyfile(DATA / 'orgs_index.json', HUB / 'orgs_index.json')   # cross-radar organisation index, fetched by the Organisations tab on first use (tools/make_orgs_index.py)
ogi = json.loads((DATA / 'orgs_index.json').read_text(encoding='utf-8'))
FTE_N = sum(1 for o in ogi['orgs'] if o.get('fte') is not None)
gr['regions'] = json.loads((DATA / 'regions.json').read_text(encoding='utf-8'))   # ESRA regional footprint + Czech regional cards (tools/make_regions.py)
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
js = seg('GR_JS'); assert js.count('/*__GR__*/') == 1; js = js.replace('/*__GR__*/', J(gr))

# "How to read" – newest data per layer (period / source / date read), generated from the data files so the table cannot drift from the page
def _rd(f, k='read'):
    return json.loads((DATA / f).read_text(encoding='utf-8')).get(k)
pts = json.loads((DATA / 'points.json').read_text(encoding='utf-8'))
nP = {}
for q in pts['points']: nP[q['l']] = nP.get(q['l'], 0) + 1
regs = [r for r in idx['regions'] if r.get('status') in ('live', 'preview', 'pilot')]
eds = sorted({r.get('edition') for r in regs if r.get('edition')}); latest_reg = max(r.get('updated', '') for r in regs)
coll = [r for r in idx['regions'] if r.get('status') == 'collecting']
ipc = gr['ipcei']; nIp = len({q['id'] for q in ipc.get('participants', [])}); nSites = len(ipc.get('participants', [])); nAst = len(ipc.get('astNoSite', []))
su = gr['startups']; nEic = sum(1 for s in su if s.get('eic'))
evs = gr['events']; evMax = max(e.get('d', '') for e in evs)[:4]
L3 = lambda cs, en, de=None: {'cs': cs, 'en': en, 'de': de or en}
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
 {'layer': L3(f"Kritické uzly globálního řetězce ({nP.get('cn',0)}) a scénáře „Co kdyby?“", f"Critical nodes of the global chain ({nP.get('cn',0)}) and what-if scenarios", f"Kritische Knoten der globalen Kette ({nP.get('cn',0)}) und Was-wäre-wenn-Szenarien"),
  'period': L3('model 2026', 'model 2026', 'Modell 2026'),
  'src': L3('Silicon Atlas (CNSC) – sešit kritických uzlů a tras', 'Silicon Atlas (CNSC) – critical nodes & routes workbook', 'Silicon Atlas (CNSC) – Arbeitsmappe kritische Knoten und Routen'),
  'read': _rd('atlas.json')},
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
 {'layer': L3(f"Regiony ESRA ({len(gr['regions']['esra'])}) – stopa Chips Act; karty členských regionů ESRA v ČR a NL ({sum(1 for c in gr['regions']['countries'] for r in c['regions'] if r['orgs'] and r['esra'])} regionů)", f"ESRA regions ({len(gr['regions']['esra'])}) – Chips Act footprint; ESRA member-region cards CZ and NL ({sum(1 for c in gr['regions']['countries'] for r in c['regions'] if r['orgs'] and r['esra'])} regions)", f"ESRA-Regionen ({len(gr['regions']['esra'])}) – Chips-Act-Fußabdruck; Karten der ESRA-Mitgliedsregionen CZ und NL ({sum(1 for c in gr['regions']['countries'] for r in c['regions'] if r['orgs'] and r['esra'])} Regionen)"),
  'period': L3('vrstvy mapy 2026; ČR a NL podle edice zemského radaru', 'map layers 2026; Czechia and the Netherlands per the country-radar edition', 'Kartenebenen 2026; Tschechien und Niederlande nach Ausgabe des Länderradars'),
  'src': L3('esra-org.eu, hranice NUTS (Eurostat GISCO), vrstvy mapy (acccess.eu, eurocdp.eu, Komise, veřejné seznamy IPCEI), zemské radary ČR a NL', 'esra-org.eu, NUTS boundaries (Eurostat GISCO), map layers (acccess.eu, eurocdp.eu, Commission, public IPCEI lists), country radars CZ and NL', 'esra-org.eu, NUTS-Grenzen (Eurostat GISCO), Kartenebenen (acccess.eu, eurocdp.eu, Kommission, öffentliche IPCEI-Listen), Länderradare CZ und NL'),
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
for anchor, ins, before in [('</head>', seg('GR_CSS'), True), ('</header>', seg('GR_NAV'), False),
                            ('<section class="strip" id="strip"></section>', '<div class="gtab on" id="gt-map">\n<nav class="jump" id="jump"></nav>\n', True),
                            ('<footer id="foot"></footer>', '</div>\n' + seg('GR_SECTIONS'), True), ('</body>', js, True)]:
    assert T.count(anchor) == 1, anchor
    T = T.replace(anchor, (ins + anchor) if before else (anchor + '\n' + ins))
import re as _re
assert not _re.search(r'chipdiplo|\bceias\b|claude\.ai', T, _re.I), 'forbidden string in hub page'
(HUB / 'index.html').write_text(T, encoding='utf-8')
print('hub written', (HUB / 'index.html').stat().st_size, 'bytes;', sum(1 for r in idx['regions'] if r.get('url')), 'public radars,', sum(1 for r in idx['regions'] if r.get('card')), 'cards')
