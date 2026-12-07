#!/usr/bin/env python3
"""Regional cards for the GR tab "ESRA regions": Chips Act footprint of the 44 ESRA member regions (points of the map layers inside each
region's polygon) and full cards for the 14 Czech regions (kraje) with the organisations of the Czech country radar (city → kraj).
Reads tools/data/esra.json (regions with map-space polygons), points.json (map layers with x/y), orgs_index.json (organisation index)
→ writes tools/data/regions.json. Organisation-level counts exist for Czechia only until other countries' cities are mapped to NUTS
(partner validation step); the other regions carry the Chips Act points only.
"""
import json, re, pathlib, datetime, collections

DATA = pathlib.Path(__file__).resolve().parent / 'data'
CZ_CITY = {'Prague': 'CZ010', 'Praha': 'CZ010', 'Brno': 'CZ064', 'Rožnov pod Radhoštěm': 'CZ072', 'Zlín': 'CZ072', 'Ostrava': 'CZ080', 'Liberec': 'CZ051',
           'Plzeň': 'CZ032', 'Jablonec nad Nisou': 'CZ051', 'Valašské Meziříčí': 'CZ072', 'Turnov': 'CZ051', 'Olomouc': 'CZ071', 'Dolní Březany': 'CZ020',
           'Pardubice': 'CZ053', 'Ústí nad Labem': 'CZ042', 'Opava': 'CZ080', 'Děčín': 'CZ042', 'Trutnov': 'CZ052', 'Jeřmanice': 'CZ051',
           'Kralupy nad Vltavou': 'CZ020', 'Brandýs nad Labem': 'CZ020', 'Povrly': 'CZ042', 'Lutín': 'CZ071', 'Žatec': 'CZ042', 'Nové Město nad Metují': 'CZ052',
           'Česká Lípa': 'CZ051', 'Ústí nad Labem region': 'CZ042', 'Chrudim': 'CZ053', 'Přerov': 'CZ071', 'Louny': 'CZ042', 'České Budějovice': 'CZ031',
           'Vimperk': 'CZ031', 'Nová Paka': 'CZ052', 'Hradec Králové': 'CZ052', 'Klášterec nad Ohří': 'CZ042', 'Kuřim': 'CZ064', 'Vsetín': 'CZ072',
           'Jihlava': 'CZ063', 'Karlovy Vary': 'CZ041', 'Frýdek-Místek': 'CZ080', 'Třinec': 'CZ080', 'Mladá Boleslav': 'CZ020', 'Kolín': 'CZ020',
           'Lanškroun': 'CZ053', 'Šumperk': 'CZ071', 'Prostějov': 'CZ071', 'Uherské Hradiště': 'CZ072', 'Kroměříž': 'CZ072', 'Otrokovice': 'CZ072',
           'Nový Jičín': 'CZ080', 'Havířov': 'CZ080', 'Blansko': 'CZ064', 'Vyškov': 'CZ064', 'Břeclav': 'CZ064', 'Znojmo': 'CZ064', 'Hodonín': 'CZ064',
           'Modřice': 'CZ064', 'Třebíč': 'CZ063', 'Žďár nad Sázavou': 'CZ063', 'Tábor': 'CZ031', 'Písek': 'CZ031', 'Cheb': 'CZ041', 'Chomutov': 'CZ042',
           'Most': 'CZ042', 'Teplice': 'CZ042', 'Litoměřice': 'CZ042', 'Kladno': 'CZ020', 'Beroun': 'CZ020', 'Příbram': 'CZ020', 'Kutná Hora': 'CZ020',
           'Hranice': 'CZ071', 'Kopřivnice': 'CZ080', 'Krnov': 'CZ080', 'Humpolec': 'CZ063', 'Letovice': 'CZ064', 'Boskovice': 'CZ064'}
KRAJE = [('CZ010', 'Hlavní město Praha', 'Prague', 'Prag'), ('CZ020', 'Středočeský kraj', 'Central Bohemia', 'Mittelböhmen'), ('CZ031', 'Jihočeský kraj', 'South Bohemia', 'Südböhmen'),
         ('CZ032', 'Plzeňský kraj', 'Pilsen', 'Pilsen'), ('CZ041', 'Karlovarský kraj', 'Karlovy Vary', 'Karlsbad'), ('CZ042', 'Ústecký kraj', 'Ústí nad Labem', 'Ústí nad Labem'),
         ('CZ051', 'Liberecký kraj', 'Liberec', 'Liberec'), ('CZ052', 'Královéhradecký kraj', 'Hradec Králové', 'Hradec Králové'), ('CZ053', 'Pardubický kraj', 'Pardubice', 'Pardubice'),
         ('CZ063', 'Kraj Vysočina', 'Vysočina', 'Vysočina'), ('CZ064', 'Jihomoravský kraj', 'South Moravia', 'Südmähren'), ('CZ071', 'Olomoucký kraj', 'Olomouc', 'Olomouc'),
         ('CZ072', 'Zlínský kraj', 'Zlín', 'Zlín'), ('CZ080', 'Moravskoslezský kraj', 'Moravia-Silesia', 'Mährisch-Schlesien')]
NL_CITY = {'Eindhoven': 'NL41', 'Veldhoven': 'NL41', 'Son': 'NL41', 'Helmond': 'NL41', 'Breda': 'NL41', 'Tilburg': 'NL41', 'Hapert': 'NL41', 'Best': 'NL41',
           'Enschede': 'NL21', 'Almelo': 'NL21', 'Borne': 'NL21', 'Zwolle': 'NL21', 'Haaksbergen': 'NL21', 'Hengelo': 'NL21', 'Deventer': 'NL21',
           'Delft': 'NL33', 'Rotterdam': 'NL33', 'Schiedam': 'NL33', 'Den Haag': 'NL33', 'The Hague': 'NL33', 'Barendrecht': 'NL33', 'Rijswijk': 'NL33',
           'Zwijndrecht': 'NL33', 'Alblasserdam': 'NL33', 'Leiden': 'NL33', 'Dordrecht': 'NL33',
           'Nijmegen': 'NL22', 'Duiven': 'NL22', 'Culemborg': 'NL22', 'Ruurlo': 'NL22', 'Apeldoorn': 'NL22', 'Vaassen': 'NL22', 'Arnhem': 'NL22', 'Ede': 'NL22', 'Wageningen': 'NL22',
           'Almere': 'NL23', 'Lelystad': 'NL23', 'Utrecht': 'NL31', 'Houten': 'NL31', 'Amersfoort': 'NL31', 'Amsterdam': 'NL32', 'Alkmaar': 'NL32', 'Haarlem': 'NL32',
           'Groningen': 'NL11', 'Leeuwarden': 'NL12', 'Assen': 'NL13', 'Emmen': 'NL13', 'Middelburg': 'NL34', 'Maastricht': 'NL42', 'Venlo': 'NL42', 'Heerlen': 'NL42', 'Sittard': 'NL42'}
PROVINCES = [('NL11', 'Groningen', 'Groningen', 'Groningen'), ('NL12', 'Frísko', 'Friesland', 'Friesland'), ('NL13', 'Drenthe', 'Drenthe', 'Drenthe'),
             ('NL21', 'Overijssel', 'Overijssel', 'Overijssel'), ('NL22', 'Gelderland', 'Gelderland', 'Gelderland'), ('NL23', 'Flevoland', 'Flevoland', 'Flevoland'),
             ('NL31', 'Utrecht', 'Utrecht', 'Utrecht'), ('NL32', 'Severní Holandsko', 'North Holland', 'Nordholland'), ('NL33', 'Jižní Holandsko', 'South Holland', 'Südholland'),
             ('NL34', 'Zeeland', 'Zeeland', 'Zeeland'), ('NL41', 'Severní Brabantsko', 'North Brabant', 'Nordbrabant'), ('NL42', 'Limburg', 'Limburg', 'Limburg')]
COUNTRIES = [('CZ', KRAJE, CZ_CITY, 'CZ'), ('NL', PROVINCES, NL_CITY, 'NL')]   # (country code, regions, city → region, radar id)
ESRA_CS = {'DE1': 'Bádensko-Württembersko', 'DE2': 'Bavorsko', 'DE6': 'Hamburk', 'DE7': 'Hesensko', 'DE9': 'Dolní Sasko', 'DEA': 'Severní Porýní-Vestfálsko', 'DEC': 'Sársko', 'DED': 'Sasko',
           'DEE': 'Sasko-Anhaltsko', 'DEF': 'Šlesvicko-Holštýnsko', 'DEG': 'Durynsko', 'ES61': 'Andalusie', 'ES21': 'Baskicko', 'ES51': 'Katalánsko', 'ES30': 'Madrid', 'ES52': 'Valencie',
           'FRK': 'Auvergne-Rhône-Alpes', 'FR1': 'Île-de-France', 'FRJ': 'Occitanie', 'FRL': 'Région SUD – Provence-Alpes-Côte d\'Azur', 'NL23': 'Flevoland', 'NL22': 'Gelderland',
           'NL41': 'Severní Brabantsko', 'NL21': 'Overijssel', 'ITC4': 'Lombardie', 'ITC1': 'Piemont', 'ITG1': 'Sicílie', 'CZ064': 'Jihomoravský kraj', 'CZ032': 'Plzeňský kraj',
           'CZ072': 'Zlínský kraj', 'FI1B': 'Helsinki (Uusimaa)', 'FI197': 'Tampere (Pirkanmaa)', 'FI1D9': 'Oulu (Severní Pohjanmaa)', 'AT21': 'Korutany', 'AT22': 'Štýrsko',
           'PT16': 'Centro', 'PT11': 'Norte', 'SE123': 'Östergötland', 'SE224': 'Skåne', 'BE2': 'Flandry', 'SK01': 'Bratislavský kraj', 'PL63': 'Pomořansko', 'IE': 'Irsko', 'UKL': 'Wales'}
ESRA_DE = {'DE1': 'Baden-Württemberg', 'DE2': 'Bayern', 'DE6': 'Hamburg', 'DE7': 'Hessen', 'DE9': 'Niedersachsen', 'DEA': 'Nordrhein-Westfalen', 'DEC': 'Saarland', 'DED': 'Sachsen',
           'DEE': 'Sachsen-Anhalt', 'DEF': 'Schleswig-Holstein', 'DEG': 'Thüringen', 'ES61': 'Andalusien', 'ES21': 'Baskenland', 'ES51': 'Katalonien', 'ES30': 'Madrid', 'ES52': 'Valencia',
           'FRK': 'Auvergne-Rhône-Alpes', 'FR1': 'Île-de-France', 'FRJ': 'Okzitanien', 'FRL': 'Région SUD – Provence-Alpes-Côte d\'Azur', 'NL23': 'Flevoland', 'NL22': 'Gelderland',
           'NL41': 'Nordbrabant', 'NL21': 'Overijssel', 'ITC4': 'Lombardei', 'ITC1': 'Piemont', 'ITG1': 'Sizilien', 'CZ064': 'Südmähren', 'CZ032': 'Pilsen', 'CZ072': 'Zlín',
           'FI1B': 'Helsinki (Uusimaa)', 'FI197': 'Tampere (Pirkanmaa)', 'FI1D9': 'Oulu (Nordösterbotten)', 'AT21': 'Kärnten', 'AT22': 'Steiermark', 'PT16': 'Centro', 'PT11': 'Norte',
           'SE123': 'Östergötland', 'SE224': 'Skåne', 'BE2': 'Flandern', 'SK01': 'Bratislava', 'PL63': 'Pommern', 'IE': 'Irland', 'UKL': 'Wales'}
LAYERS = ['ccc', 'pl', 'det', 'foak', 'ipcei', 'su', 'corp', 'cn', 'sea']

def rings(d):
    out = []
    for part in re.split(r'(?=M)', d):
        part = part.strip()
        if not part: continue
        pts = [tuple(float(v) for v in m.split(',')) for m in re.findall(r'[-\d.]+,[-\d.]+', part)]
        if len(pts) >= 3: out.append(pts)
    return out

def inside(x, y, ring):
    n, j, ok = len(ring), len(ring) - 1, False
    for i in range(n):
        xi, yi = ring[i]; xj, yj = ring[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / ((yj - yi) or 1e-12) + xi: ok = not ok
        j = i
    return ok

def in_region(x, y, rr):
    return sum(1 for r in rr if inside(x, y, r)) % 2 == 1   # holes cancel out

def main():
    esra = json.loads((DATA / 'esra.json').read_text(encoding='utf-8'))
    pts = json.loads((DATA / 'points.json').read_text(encoding='utf-8'))['points']
    ogi = json.loads((DATA / 'orgs_index.json').read_text(encoding='utf-8'))
    def pt_rec(q):
        return {'n': q['n'], 'host': q.get('host') or '', 'city': q.get('city') or '', 'u': q.get('u') or ''}
    regions = []
    for r in esra['regions']:
        rr = rings(r['d']); lay = {k: [] for k in LAYERS}
        for q in pts:
            if q['l'] == 'cn' and q.get('st') == 'cand': continue   # candidate critical nodes (from the GR datasets) are not part of a region's Chips Act footprint until the Atlas owner confirms them
            if q['l'] in lay and q.get('x') is not None and in_region(q['x'], q['y'], rr):
                if not any(z['n'] == q['n'] and z['city'] == (q.get('city') or '') for z in lay[q['l']]): lay[q['l']].append(pt_rec(q))
        regions.append({'id': r['id'], 'a2': r['a2'], 'name': {'cs': ESRA_CS.get(r['id'], r['name']), 'en': r['name'], 'de': ESRA_DE.get(r['id'], r['name'])}, 'nuts': r.get('nuts') or '',
                        'pts': {k: v for k, v in lay.items() if v}})
    esra_ids = {r['id'] for r in esra['regions']}
    countries, unknown = [], collections.Counter()
    for cc, REGS, CITY, rid in COUNTRIES:
        cards = []
        for kid, cs, en, de in REGS:
            orgs = []
            for o in ogi['orgs']:
                if o['r'] != rid: continue
                city = re.sub(r'\s*\(' + cc + r'\)$', '', o['city'])
                k = CITY.get(city)
                if not k: unknown[cc + ':' + city] += 1; continue
                if k == kid: orgs.append({'id': o['id'], 'n': o['n'], 's': o['s'], 'code': o['code'], 'n31': o['n31'], 'last': o['last'], 'li': bool(o['li']), 'ipcei': o['ipcei'], **({'fte': o['fte'], **({'fteE': 1} if o.get('fteE') else {})} if o.get('fte') is not None else {})})
            lay = {k: [] for k in LAYERS}
            for q in pts:
                if q.get('a2') == cc and q['l'] in lay and CITY.get(q.get('city') or '') == kid:
                    if not any(z['n'] == q['n'] for z in lay[q['l']]): lay[q['l']].append(pt_rec(q))
            seg = collections.Counter(o['s'] for o in orgs)
            orgs.sort(key=lambda o: (-o['n31'], '' if o['last'] else '~', (o['last'] and ''.join(chr(255 - ord(c)) for c in o['last'])) or '', o['n']))   # most items first, then latest activity, then name
            cards.append({'id': kid, 'name': {'cs': cs, 'en': en, 'de': de}, 'esra': kid in esra_ids, 'orgs': orgs, 'seg': dict(seg), 'active': sum(1 for o in orgs if o['n31'] > 0),
                          'li': sum(1 for o in orgs if o['li']), 'ipcei': sum(1 for o in orgs if o['ipcei']), 'fte': sum(o['fte'] for o in orgs if o.get('fte') is not None), 'fteN': sum(1 for o in orgs if o.get('fte') is not None), 'pts': {k: v for k, v in lay.items() if v}})
        reg = ogi['regions'].get(rid, {})
        countries.append({'cc': cc, 'name': reg.get('name', {'cs': cc, 'en': cc, 'de': cc}), 'edition': reg.get('edition'), 'updated': reg.get('updated'), 'url': reg.get('url'), 'regions': cards})
    cz = countries[0]['regions']
    out = {'read': datetime.date.today().isoformat(), 'esraRead': esra.get('read'), 'esraUrl': esra.get('url'), 'esra': regions, 'countries': countries}
    (DATA / 'regions.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    nz = sum(1 for r in regions if r['pts'])
    print(f"regions.json: {len(regions)} ESRA regions ({nz} with Chips Act points); " + '; '.join(f"{c['cc']}: {sum(1 for r in c['regions'] if r['orgs'])} regions with {sum(len(r['orgs']) for r in c['regions'])} organisations" for c in countries) + f"; unmapped cities: {dict(unknown)}")
    for r in regions:
        if r['pts']: print(' ', r['id'], r['name']['en'], {k: len(v) for k, v in r['pts'].items()})

if __name__ == '__main__':
    main()
