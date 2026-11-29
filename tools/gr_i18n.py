#!/usr/bin/env python3
"""Add English variants to the Czech-only plain-string fields of data/gr_data.json (idempotent).
Fields become {cs, en} objects rendered with gL() in gr_block.html: eufund.org, events.n/where, movers.r,
movers.projects[].c/v, players.hq, startups.city/last.stage/last.lead/eu[], sources[0]."""
import json, pathlib, re
D = pathlib.Path(__file__).resolve().parent / 'data'
CITY = {'Drážďany': 'Dresden', 'Ženeva': 'Geneva', 'Vídeň': 'Vienna', 'Katánie': 'Catania', 'Paříž': 'Paris', 'Budapešť': 'Budapest', 'Šanghaj': 'Shanghai',
        'Soul': 'Seoul', 'Tokio': 'Tokyo', 'Kjóto': 'Kyoto', 'Hamburk': 'Hamburg', 'Mnichov': 'Munich', 'Norimberk': 'Nuremberg', 'Berlín': 'Berlin', 'Brusel': 'Brussels',
        'Praha': 'Prague', 'Londýn': 'London', 'Antverpy': 'Antwerp', 'Singapur': 'Singapore', 'Hirošima': 'Hiroshima', 'Hokkaidó': 'Hokkaido', 'Evropa': 'Europe', 'Indie': 'India'}
T = {
 # eufund.org
 'Chips JU – pilotní linky': 'Chips JU – pilot lines', 'Chips JU – výzvy 2026': 'Chips JU – calls 2026', 'IPCEI AST (v přípravě)': 'IPCEI AST (in preparation)',
 'Státní podpora (čl. 107(3)(c)) – FOAK': 'State aid (Art. 107(3)(c)) – FOAK', 'Chips Act 2.0 – COM(2026) 504 (3. 6. 2026)': 'Chips Act 2.0 – COM(2026) 504 (3 Jun 2026)', 'Chips JU – kvantové čipy': 'Chips JU – quantum chips',
 # events.n
 'Chips JU – uzávěrka AI chip demonstrators (AI1-SG, 70 M€)': 'Chips JU – deadline AI chip demonstrators (AI1-SG, €70 M)', 'Chips JU – uzávěrka AI compute evaluation platform (AI-GfP, 10 M€)': 'Chips JU – deadline AI compute evaluation platform (AI-GfP, €10 M)',
 'Chips JU výzvy 2027 – jednostupňové (skills, quantum…)': 'Chips JU calls 2027 – single-stage (skills, quantum…)', 'ENCCC Annual Meeting (síť CCC)': 'ENCCC Annual Meeting (CCC network)',
 'Chips JU ECS R&I výzvy 2027 – otevření': 'Chips JU ECS R&I calls 2027 – opening', 'EuroCDP Grant – výsledky 1. cut-offu': 'EuroCDP Grant – results of the 1st cut-off',
 'Chips JU Chips for Europe + Resilience 2027 – otevření': 'Chips JU Chips for Europe + Resilience 2027 – opening', 'Industrial Alliance for Semiconductors – plenární zasedání / workshopy': 'Industrial Alliance for Semiconductors – plenary / workshops',
 # events.where
 'online (portál EuroCDP)': 'online (EuroCDP portal)', 'ověřit': 'to verify',
 # movers.r
 'Jižní Korea': 'South Korea', 'Tchaj-wan': 'Taiwan', 'Čína': 'China', 'Japonsko': 'Japan', 'Evropa – Sasko (DE)': 'Europe – Saxony (DE)', 'Evropa – Itálie': 'Europe – Italy', 'Evropa – Francie': 'Europe – France',
 'Evropa – zrušené / pozastavené': 'Europe – cancelled / paused', 'Evropa + Blízký východ (agregát SEMI)': 'Europe + Middle East (SEMI aggregate)', 'Evropa – Irsko': 'Europe – Ireland', 'Evropa – Německo mimo Sasko': 'Europe – Germany outside Saxony',
 # movers.projects c / v
 '265 mld. USD, 12 zařízení': '$265 bn, 12 facilities', '250+ mld. USD do 2035': '$250 bn+ by 2035', '100+ mld. USD; Ohio 2030–31': '$100 bn+; Ohio 2030–31', '~37 mld. USD, 2nm': '~$37 bn, 2 nm', '16 mld. USD': '$16 bn', '~4 mld. USD': '~$4 bn',
 'první fab zpoždění na 2027': 'first fab delayed to 2027', 'Stát: 14,7 GW pro Yongin do 2041': 'State: 14.7 GW for Yongin by 2041', 'program ~700 mil. USD pro dodavatele': '~$700 M programme for suppliers',
 'capex 2026 doplnit z výroční zprávy': 'capex 2026 – add from the annual report', '3. paměťová fab': '3rd memory fab', 'cíl 5nm': 'target 5 nm',
 '2nm GAA prototyp 2025, výroba 2027': '2 nm GAA prototype 2025, production 2027', 'fab 1 v provozu, fab 2': 'fab 1 operating, fab 2', 'Micron Hirošima': 'Micron Hiroshima', 'pokročilá paměťová fab s podporou vlády': 'advanced memory fab with government support',
 '~11 mld. USD, 50k wafer/měs., 28–110 nm, 2028; 50 % civil 3/2026; úvěr 735 mil. USD': '~$11 bn, 50k wafers/month, 28–110 nm, 2028; civil works 50% Mar 2026; $735 M loan', '2,75 mld. USD, otevřeno 28. 2. 2026': '$2.75 bn, opened 28 Feb 2026',
 '5 mld. USD plán (SEMICON India 2026)': '$5 bn plan (SEMICON India 2026)', 'ISM: 12 schválených projektů': 'ISM: 12 approved projects', '3 v komerční výrobě (Micron, Kaynes, CG Semi)': '3 in commercial production (Micron, Kaynes, CG Semi)',
 'OEF; hrubá stavba 1/2026, zařízení 2H 2026, 480k wafer/rok do 2029': 'OEF; shell Jan 2026, tool move-in 2H 2026, 480k wafers/yr by 2029', '5 mld. EUR, ~1 mld. EUR podpora, 1 000 míst': '€5 bn, ~€1 bn aid, 1,000 jobs',
 'rozšíření Fab 1 · SPRINT: 1,1 mld. EUR, 1,1 mil. plátků/rok do 2028': 'Fab 1 expansion · SPRINT: €1.1 bn, 1.1 M wafers/yr by 2028',
 '200 mm SiC, 5 mld. EUR (2 mld. IPCEI), provoz 2032': '200 mm SiC, €5 bn (€2 bn IPCEI), full operation 2032', '3,2 mld. EUR, státní podpora 1,3 mld. EUR, provoz 2028': '€3.2 bn, state aid €1.3 bn, operation 2028', '300 mm wafery, 103 mil. EUR IPCEI': '300 mm wafers, €103 M IPCEI',
 'rozšíření 300 mm, FD-SOI 18 nm': '300 mm expansion, FD-SOI 18 nm', 'Soitec, FAMES pilotní linka (CEA-Leti)': 'Soitec, FAMES pilot line (CEA-Leti)',
 '30 mld. EUR – definitivně zrušeno': '€30 bn – definitively cancelled', 'pozastaveno': 'paused', 'onsemi Rožnov – SiC end‑to‑end rozšíření': 'onsemi Rožnov – SiC end‑to‑end expansion', 'až 2 mld. USD (plán 2024) – ukončeno 6. 11. 2026': 'up to $2 bn (2024 plan) – ended 6 Nov 2026',
 'Intel Leixlip – Fab 34 rozšíření pro Intel 3': 'Intel Leixlip – Fab 34 expansion for Intel 3', '5 mld. EUR (2026)': '€5 bn (2026)', 'Analog Devices Limerick – R&D + výroba': 'Analog Devices Limerick – R&D + manufacturing', '630 mil. EUR, 600 míst': '€630 M, 600 jobs',
 '125 mil. EUR (1/2026)': '€125 M (Jan 2026)', '135 mil. USD (2023–27)': '$135 M (2023–27)',
 '~325 mil. EUR; dotace BMWE ~215 mil. EUR (30. 10. 2026)': '~€325 M; BMWE grant ~€215 M (30 Oct 2026)', 'SiCrystal (ROHM) Norimberk – nová budova SiC': 'SiCrystal (ROHM) Nuremberg – new SiC building', 'kapacita 3× do 2027': 'capacity 3× by 2027',
 'Nexperia Hamburk – SiC/GaN linky': 'Nexperia Hamburg – SiC/GaN lines', '200 mil. USD (6/2024)': '$200 M (Jun 2024)', 'Apple Mnichov – European Silicon Design Centre': 'Apple Munich – European Silicon Design Centre', '1 + 1 mld. EUR (2021, 2023)': '€1 bn + €1 bn (2021, 2023)',
 'TSMC Mnichov – EU Design Centre': 'TSMC Munich – EU Design Centre', 'otevřeno 3Q 2025': 'opened Q3 2025',
 # startups
 'Series A (celkem)': 'Series A (total)', 'Series B (3,3 mld. USD)': 'Series B ($3.3 bn)', 'státní podpora': 'state aid', 'stát IT': 'Italian state',
 'Innovation Industries; BlackRock, SiteGround (noví); EIC Fund, Samsung Catalyst, Invest-NL': 'Innovation Industries; BlackRock, SiteGround (new); EIC Fund, Samsung Catalyst, Invest-NL',
 'Ardian (7/2026); 2025: 46 mil. USD – Otium, EIC Fund': 'Ardian (Jul 2026); 2025: $46 M – Otium, EIC Fund', 'IPCEI (žádost)': 'IPCEI (application)', 'EuroCDP Grant – kandidát': 'EuroCDP Grant – candidate',
 # sources
 'Registr zdrojů CNSC (interní Sheet) – Kalendář akcí': 'CNSC source registry (internal sheet) – event calendar',
}
CZ = re.compile(r'[ěščřžýáíéůúňťď]', re.I)
def en(s):
    if s in T: return T[s]
    o = s
    for a, b in CITY.items(): o = o.replace(a, b)
    return o
def bi(s):
    if s is None or isinstance(s, dict): return s
    e = en(s)
    return {'cs': s, 'en': e} if e != s else s
d = json.loads((D / 'gr_data.json').read_text(encoding='utf-8'))
for k in d['eufund']: k['org'] = bi(k['org'])
for e in d['events']: e['n'] = bi(e['n']); e['where'] = bi(e['where'])
for m in d['movers']:
    m['r'] = bi(m['r'])
    for p in m['projects']: p['c'] = bi(p['c']); p['v'] = bi(p['v'])
for p in d['players']: p['hq'] = bi(p['hq'])
for s in d['startups']:
    s['city'] = bi(s['city'])
    if s.get('last'): s['last']['stage'] = bi(s['last'].get('stage')); s['last']['lead'] = bi(s['last'].get('lead'))
    s['eu'] = [bi(x) for x in (s.get('eu') or [])]
d['sources'] = [[bi(n), u] for n, u in d['sources']]
(D / 'gr_data.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
# report remaining Czech in plain strings of the touched fields
left = []
def walk(o, path=''):
    if isinstance(o, str):
        if CZ.search(o): left.append((path, o))
    elif isinstance(o, dict):
        if 'cs' in o and 'en' in o:
            if isinstance(o['en'], str) and CZ.search(o['en']) and not re.search(r'Rožnov|Praha|Bučany|Flúor|Málaga|Ontón|Cristóbal|Châtillon|Créteil', o['en']): left.append((path + '.en', o['en']))
            return
        for k, v in o.items():
            if k in ('cs', 'valueEn'): continue
            walk(v, path + '.' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, f'{path}[{i}]')
walk({k: v for k, v in d.items() if k != 'meta'})
for p, s in left: print('LEFT', p, s[:100])
print('done', len(left))
