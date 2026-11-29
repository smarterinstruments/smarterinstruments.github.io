#!/usr/bin/env python3
"""Build data/ipcei.json – public IPCEI participants (ME 2018, ME/CT 2023, AST 2026) with sites.
Sources: public lists only (Commission press releases / ecosystem figure, BMWK press paper 18 Sep 2023,
BMWE AST list 30 Jun 2026, FFG/BKA Austria, DGE France, MIMIT/press Italy, RVO/Rijksoverheid NL,
MINTUR/AMETIC Spain, Lupa.cz Czechia). Never b2match data; no personal data.
Site rule: 's' = sites named in the public source; 'approx' = source names no site → main site of the
legal entity in that country (flagged in the tooltip).
"""
import json, pathlib, re, unicodedata
D = pathlib.Path(__file__).resolve().parent / 'data'

SRC = {
 'ec18': 'https://ec.europa.eu/commission/presscorner/detail/en/IP_18_6862',
 'ec23': 'https://ec.europa.eu/commission/presscorner/detail/en/ip_23_3087',
 'ecfig': 'https://competition-policy.ec.europa.eu/system/files/2023-06/2023_IPCEI_ME_CT_ecosystem_en_0.pdf',
 'ecpage': 'https://competition-policy.ec.europa.eu/state-aid/ipcei/approved-ipceis/microelectronics-value-chain_en',
 'bmwk23': 'https://www.bundeswirtschaftsministerium.de/Redaktion/DE/Downloads/M-O/20230918-mikroelektronik-bmwk-pressepapier.html',
 'bmwe_ast': 'https://www.bundeswirtschaftsministerium.de/Redaktion/DE/Artikel/Industrie/mikroelektronik.html',
 'bmwe_ast_pr': 'https://www.bundeswirtschaftsministerium.de/Redaktion/EN/Pressemitteilungen/2026/07/20260701-ipcei-projekte-fuer-europa.html',
 'bmwe_ast_38': 'https://www.bundeswirtschaftsministerium.de/Redaktion/DE/Pressemitteilungen/2026/03/20260319-ipcei-halbleiter-38-deutsche-projekte-fuer-europaeisches-schluesselprogramm-ausgewaehlt.html',
 'sn23': 'https://www.medienservice.sachsen.de/medien/news/1069594',
 'ffg23': 'https://www.ffg.at/news/startschuss-fuer-groesste-europaeische-mikroelektronik-initiative-unter-oesterreichischer',
 'bka23': 'https://www.bundeskanzleramt.gv.at/eu-aufbauplan/aktuelles/start-der-groessten-europaeischen-mikroelektronik-initiative.html',
 'ffg21': 'https://www.ffg.at/news/mikroelektronik-startschuss-oesterreich-tritt-groesster-europaeischer-initiative-bei-und-setzt',
 'ffg_ast': 'https://www.ffg.at/en/IPCEI-AST-1',
 'fr23': 'https://www.entreprises.gouv.fr/priorites-et-actions/autonomie-strategique/developper-les-secteurs-strategiques-lechelle-europeenne',
 'fr23pr': 'https://info.gouv.fr/upload/media/organization/0001/01/sites_default_files_contenu_piece-jointe_2023_06_cp_-_12_projets_francais_structurants_en_microelectronique_et_connectivite_ont_ete_valides_par_la_commission_europeenne.pdf',
 'fr18': 'https://www.igf.finances.gouv.fr/files/live/sites/igf/files/contributed/Rapports%20de%20mission/2026/NANO%20rapport%20et%20annexes',
 'it23': 'https://www.corrierecomunicazioni.it/?p=270384',
 'mimit': 'https://www.mimit.gov.it/it/incentivi/ipcei-microelettronica-2',
 'mimit18': 'https://www.mimit.gov.it/it/incentivi/ipcei-microelettronica-importante-progetto-di-comune-interesse-europeo-nel-settore-della-microelettronica',
 'nl23': 'https://www.rijksoverheid.nl/actueel/nieuws/2023/11/08/nederland-versterkt-verschillende-micro--en-nano-elektronica-innovaties',
 'rvo': 'https://www.rvo.nl/subsidies-financiering/ipcei/ipcei-me2',
 'es23': 'https://ametic.es/wp-content/uploads/2023/06/NdP-AMETIC-Microelectronica-DEF.docx',
 'es24': 'https://www.mintur.gob.es/es-es/gabineteprensa/notasprensa/2024/documents/20240514%20np%20perte%20chip.pdf',
 'cz23': 'https://www.lupa.cz/clanky/konkurence-pro-arm-ci-radiacni-cipy-cesko-uspelo-v-miliardovem-evropskem-projektu/',
 'mpo_ast': 'https://mpo.gov.cz/cz/prumysl/zpracovatelsky-prumysl/vyzva-k_vyjadreni-zajmu-o-ucast-v_evropskych-projektech-ipcei-ast-_-v_oblasti-pokrocilych-polovodicovych-technologii---prodlouzena-do-31--1--2026---290441/',
 'semi25': 'https://www.semi.org/sites/semi.org/files/2025-11/SEMI_Chips_Act_Report_Full_Report.pdf',
}

# city -> (lat, lon)
C = {
 'Dresden': (51.05, 13.74), 'Chemnitz': (50.83, 12.92), 'Freiberg': (50.91, 13.34), 'Nünchritz': (51.30, 13.40), 'Glauchau': (50.82, 12.54),
 'Jena': (50.93, 11.59), 'Erfurt': (50.98, 11.03), 'Meiningen': (50.57, 10.41),
 'München': (48.14, 11.58), 'Neubiberg': (48.08, 11.66), 'Regensburg': (49.01, 12.10), 'Nürnberg': (49.45, 11.08), 'Feldkirchen': (48.15, 11.73),
 'Burghausen': (48.17, 12.83), 'Rosenheim': (47.86, 12.12), 'Memmingen': (47.98, 10.18), 'Teisnach': (49.04, 12.99), 'Ansbach': (49.30, 10.57),
 'Blaichach': (47.51, 10.26), 'Martinsried': (48.11, 11.46), 'Heimstetten': (48.15, 11.75), 'Erlangen': (49.60, 11.00),
 'Reutlingen': (48.49, 9.21), 'Oberkochen': (48.78, 10.10), 'Ulm': (48.40, 9.99), 'Bruchsal': (49.12, 8.60), 'Abstatt': (49.07, 9.29),
 'Leonberg': (48.80, 9.01), 'Freiburg': (47.99, 7.85), 'Donaueschingen': (47.95, 8.50), 'Heilbronn': (49.14, 9.22), 'Ditzingen': (48.83, 9.07),
 'Heidelberg': (49.40, 8.69), 'Schwetzingen': (49.38, 8.57), 'Karlsruhe': (49.01, 8.40), 'Ludwigsburg': (48.90, 9.19), 'Bietigheim-Bissingen': (48.96, 9.13),
 'Gütenbach': (48.04, 8.14), 'Roßdorf': (49.86, 8.76), 'Gernsheim': (49.75, 8.49), 'Wettenberg': (50.62, 8.65), 'Frankfurt am Main': (50.11, 8.68),
 'Dortmund': (51.51, 7.47), 'Köln': (50.94, 6.96), 'Aachen': (50.78, 6.08), 'Herzogenrath': (50.87, 6.09), 'Baesweiler': (50.91, 6.19),
 'Warstein': (51.45, 8.35), 'Duisburg': (51.43, 6.76), 'Bonn': (50.74, 7.10), 'Bochum': (51.48, 7.22), 'Leverkusen': (51.03, 6.98),
 'Berlin': (52.52, 13.40), 'Frankfurt (Oder)': (52.35, 14.55), 'Hamburg': (53.55, 9.99), 'Itzehoe': (53.92, 9.52), 'Ensdorf': (49.30, 6.78),
 'Halle (Saale)': (51.48, 11.97),
 'Villach': (46.61, 13.85), 'Leoben': (47.38, 15.09), 'Graz': (47.07, 15.44), 'Gratkorn': (47.13, 15.35), 'Leonding': (48.28, 14.25),
 'Crolles': (45.28, 5.88), 'Bernin': (45.27, 5.86), 'Grenoble': (45.19, 5.72), 'Veurey-Voroize': (45.27, 5.62), 'Corbeil-Essonnes': (48.61, 2.48),
 'Caen': (49.18, -0.37), 'Villebon-sur-Yvette': (48.70, 2.23), 'Toulouse': (43.60, 1.44), 'Châtillon': (48.80, 2.29), 'Guyancourt': (48.77, 2.07),
 'Créteil': (48.79, 2.46), 'Champagnier': (45.11, 5.73), 'Tours': (47.39, 0.69),
 'Agrate Brianza': (45.58, 9.35), 'Catania': (37.50, 15.09), 'Novara': (45.45, 8.62), 'Merano': (46.67, 11.16), 'Castel Maggiore': (44.58, 11.36),
 'Cologno Monzese': (45.53, 9.28), 'Trento': (46.07, 11.12), 'Roma': (41.90, 12.50), 'Avezzano': (42.03, 13.43),
 'Eindhoven': (51.44, 5.47), 'Nijmegen': (51.84, 5.85), 'Veldhoven': (51.42, 5.40), 'Rotterdam': (51.92, 4.48),
 'Málaga': (36.72, -4.42), 'Tres Cantos': (40.60, -3.71), 'Barcelona': (41.39, 2.17), 'Valencia': (39.47, -0.38), 'Ontón': (43.33, -3.19),
 'San Cristóbal de La Laguna': (28.49, -16.32), 'Madrid': (40.42, -3.70),
 'Brno': (49.20, 16.61), 'Praha': (50.08, 14.42), 'Rožnov pod Radhoštěm': (49.46, 18.14),
 'Bratislava': (48.15, 17.11), 'Bučany': (48.42, 17.70),
 'Vantaa': (60.29, 25.04), 'Espoo': (60.21, 24.66), 'Oulu': (65.01, 25.47),
 'Limerick': (52.66, -8.63), 'Kirkop': (35.84, 14.49), 'Ożarów Mazowiecki': (52.21, 20.80), 'Bucharest': (44.43, 26.10),
 'Athens': (37.98, 23.73), 'Xanthi': (41.14, 24.89), 'Riga': (56.95, 24.11), 'Ljubljana': (46.06, 14.51), 'Oudenaarde': (50.85, 3.60),
 'Trondheim': (63.43, 10.40), 'Budapest': (47.50, 19.04), 'Vila do Conde': (41.35, -8.74), 'Aveiro': (40.64, -8.65),
}

def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

P = []   # participants
def add(n, a2, city, prog, role, src, sites=None, approx=False, note=None, short=None):
    """prog: ME | MECT | AST ; role: direct | assoc | planned ; sites: text of sites named in the source"""
    key = (slug(n), city)
    for p in P:
        if (p['id'], p['city']) == key:
            p['p'].append({'p': prog, 'role': role, 's': sites, 'src': src}); return
    lat, lon = C[city]
    P.append({'id': slug(n), 'n': n, 'short': short or n, 'a2': a2, 'city': city, 'lat': lat, 'lon': lon, 'approx': approx, 'note': note,
              'p': [{'p': prog, 'role': role, 's': sites, 'src': src}]})

# ---------------- Germany – IPCEI ME (2018), Abb. 1 of the BMWK press paper (18 participants) ----------------
b = SRC['bmwk23']
for n, city, s in [
 ('AP&S International GmbH', 'Donaueschingen', 'Donaueschingen'), ('AZUR SPACE Solar Power GmbH', 'Heilbronn', 'Heilbronn'),
 ('Carl Zeiss SMT GmbH', 'Oberkochen', 'Oberkochen'), ('Cologne Chip AG', 'Köln', 'Köln'), ('CorTec GmbH', 'Freiburg', 'Freiburg'),
 ('Elmos Semiconductor SE', 'Dortmund', 'Dortmund'), ('GlobalFoundries Dresden Module One LLC & Co. KG', 'Dresden', 'Dresden'),
 ('Infineon Technologies AG', 'Regensburg', 'Regensburg; Warstein'), ('Infineon Technologies AG', 'Warstein', 'Regensburg; Warstein'),
 ('Infineon Technologies Dresden GmbH & Co. KG', 'Dresden', 'Dresden'), ('ams-OSRAM (OSRAM Opto Semiconductors GmbH)', 'Regensburg', 'Regensburg'),
 ('Racyics GmbH', 'Dresden', 'Dresden'), ('Robert Bosch GmbH', 'Reutlingen', 'Reutlingen'), ('Robert Bosch Semiconductor Manufacturing Dresden GmbH', 'Dresden', 'Dresden'),
 ('SEMIKRON Elektronik GmbH & Co. KG', 'Nürnberg', 'Nürnberg'), ('TDK-Micronas GmbH', 'Freiburg', 'Freiburg'),
 ('X-FAB Dresden GmbH & Co. KG', 'Dresden', 'Dresden'), ('X-FAB MEMS Foundry GmbH', 'Erfurt', 'Erfurt')]:
    add(n, 'DE', city, 'ME', 'direct', b, s)
for n, city in [('Advanced Mask Technology Center GmbH & Co. KG', 'Dresden'), ('3D-Micromac AG', 'Chemnitz')]:
    add(n, 'DE', city, 'ME', 'assoc', SRC['ec18'], city)

# ---------------- Germany – IPCEI ME/CT (2023), 31 projects, BMWK press paper + Saxony release ----------------
for n, cities, s in [
 ('ADVA Optical Networking SE (Adtran)', ['Martinsried', 'Berlin', 'Meiningen'], 'Martinsried; Berlin; Meiningen'),
 ('Applied Materials GmbH', ['Feldkirchen'], 'Feldkirchen b. München'),
 ('Black Semiconductor GmbH', ['Aachen'], 'Aachen'),
 ('Carl Zeiss SMT GmbH', ['Oberkochen', 'Roßdorf', 'Jena'], 'Oberkochen; Roßdorf; Jena'),
 ('Cologne Chip AG', ['Köln'], 'Köln'),
 ('Elmos Semiconductor SE', ['Bruchsal', 'Berlin', 'Frankfurt (Oder)', 'Dortmund'], 'Bruchsal; Berlin; Frankfurt (Oder); Dortmund'),
 ('Ericsson Antenna Technology Germany GmbH', ['Rosenheim'], 'Rosenheim'),
 ('Ferroelectric Memory GmbH', ['Dresden'], 'Dresden'),
 ('Freiberger Compound Materials GmbH', ['Freiberg'], 'Freiberg'),
 ('GlobalFoundries Dresden Module One LLC & Co. KG', ['Dresden'], 'Dresden'),
 ('Infineon Technologies AG', ['München', 'Regensburg', 'Warstein'], 'München; Regensburg; Warstein'),
 ('Infineon Technologies Dresden GmbH & Co. KG', ['Dresden'], 'Dresden'),
 ('Siltectra GmbH (Infineon)', ['Dresden'], 'Dresden'),
 ('mi2-factory GmbH', ['Jena'], 'Jena'),
 ('Nokia Solutions and Networks GmbH & Co. KG', ['Ulm', 'Nürnberg'], 'Ulm; Nürnberg'),
 ('NXP Semiconductors Germany GmbH', ['München', 'Hamburg', 'Dresden'], 'München; Hamburg; Dresden'),
 ('ams-OSRAM International GmbH', ['Regensburg'], 'Regensburg'),
 ('Robert Bosch GmbH', ['Abstatt', 'Leonberg', 'Reutlingen', 'Ansbach', 'Blaichach', 'Dresden'], 'Abstatt; Leonberg; Reutlingen; Ansbach; Blaichach; Dresden'),
 ('Robert Bosch Semiconductor Manufacturing Dresden GmbH', ['Dresden'], 'Dresden'),
 ('Bosch Sensortec GmbH', ['Reutlingen', 'München', 'Dresden'], 'Reutlingen; München; Dresden'),
 ('Rohde & Schwarz GmbH & Co. KG', ['Memmingen', 'München', 'Teisnach', 'Duisburg'], 'Memmingen; München; Teisnach; Duisburg'),
 ('SEMIKRON Elektronik GmbH & Co. KG (Semikron Danfoss)', ['Nürnberg'], 'Nürnberg'),
 ('SGL Carbon GmbH', ['Bonn'], 'Bonn'),
 ('Swissbit Germany AG', ['Berlin'], 'Berlin'),
 ('TRUMPF Photonic Components GmbH', ['Ulm', 'Aachen'], 'Ulm; Aachen'),
 ('United Monolithic Semiconductors GmbH', ['Ulm'], 'Ulm'),
 ('Wacker Chemie AG', ['Burghausen'], 'Burghausen'),
 ('X-FAB MEMS Foundry GmbH', ['Erfurt'], 'Erfurt'),
 ('X-FAB MEMS Foundry Itzehoe GmbH', ['Itzehoe'], 'Itzehoe'),
 ('ZF NewCo IV GmbH (ZF Friedrichshafen)', ['Nürnberg'], 'Nürnberg'),
 ('Wolfspeed Germany GmbH', ['Ensdorf'], 'Ensdorf (Saarland)')]:
    for c in cities:
        add(n, 'DE', c, 'MECT', 'direct', SRC['bmwk23'], s, note={'cs': 'závod 2024 zrušen', 'en': 'plant cancelled 2024'} if n.startswith('Wolfspeed') else None)

# ---------------- Germany – IPCEI AST (BMWE list of companies planned for funding, 30 Jun 2026; no sites in the source) ----------------
a = SRC['bmwe_ast']
for n, city in [
 ('ams-OSRAM International GmbH', 'Regensburg'), ('AUMOVIO Germany GmbH', 'Frankfurt am Main'), ('Elmos Semiconductor SE', 'Leverkusen'),
 ('GlobalFoundries Dresden Module One LLC & Co. KG', 'Dresden'), ('Last Mile Semiconductor GmbH', 'Dresden'),
 ('Nokia Solutions and Networks GmbH & Co. KG', 'Ulm'), ('Robert Bosch GmbH', 'Reutlingen'),
 ('Robert Bosch Semiconductor Manufacturing Dresden GmbH', 'Dresden'), ('Bosch Sensortec GmbH', 'Reutlingen'), ('Bosch Quantum Sensing GmbH', 'Ludwigsburg'),
 ('SiCrystal GmbH', 'Nürnberg'), ('Valeo eAutomotive GmbH', 'Erlangen'), ('Valeo Schalter und Sensoren GmbH', 'Bietigheim-Bissingen'),
 ('Vishay Siliconix Itzehoe GmbH', 'Itzehoe'), ('VON ARDENNE GmbH', 'Dresden'), ('X-FAB Dresden GmbH & Co. KG', 'Dresden'), ('X-FAB MEMS Foundry GmbH', 'Erfurt'),
 ('ELEMENT 3-5 GmbH', 'Baesweiler'), ('Ferroelectric Memory GmbH', 'Dresden'), ('Infineon Technologies AG', 'Neubiberg'),
 ('LAB14 GmbH', 'Heidelberg'), ('Lidrotec GmbH', 'Bochum'), ('Spiketronix GmbH', 'Dresden'), ('Swissbit Germany AG', 'Berlin'),
 ('AIXTRON SE', 'Herzogenrath'), ('Carl Zeiss SMT GmbH', 'Oberkochen'), ('ICT Integrated Circuit Testing GmbH', 'Heimstetten'),
 ('Infineon Technologies Dresden GmbH & Co. KG', 'Dresden'), ('Heidelberg Instruments Mikrotechnik GmbH', 'Heidelberg'),
 ('Notion Systems GmbH', 'Schwetzingen'), ('Nanoscribe GmbH & Co. KG', 'Karlsruhe'), ('mi2-factory GmbH', 'Jena'), ('NanoWired GmbH', 'Gernsheim'),
 ('NXP Semiconductors Germany GmbH', 'Hamburg'), ('port industrial automation GmbH', 'Halle (Saale)'), ('PVA TePla AG', 'Wettenberg'),
 ('Quintauris GmbH', 'München'), ('RENA Technologies GmbH', 'Gütenbach'), ('Rohde & Schwarz GmbH & Co. KG', 'München'),
 ('Siltronic AG', 'München'), ('TRUMPF Lasersystems for Semiconductor Manufacturing SE', 'Ditzingen'), ('Wacker Chemie AG', 'München')]:
    add(n, 'DE', city, 'AST', 'planned', a, None, approx=True)
AST_NOSITE = ['POLDI microelectronics GmbH', 'Indigo Optical Systems GmbH', 'Infineon Technologies Semiconductor GmbH', 'TrustMotion Germany GmbH', 'Carl Zeiss Grundstücks GmbH & Co. KG']   # on the BMWE list, no verifiable site → table only

# ---------------- Austria ----------------
for n, city in [('Infineon Technologies Austria AG', 'Villach'), ('AT&S Austria Technologie & Systemtechnik AG', 'Leoben'), ('NXP Semiconductors Austria GmbH & Co KG', 'Gratkorn')]:
    add(n, 'AT', city, 'ME', 'direct', SRC['ffg21'], city, note={'cs': 'Rakousko přistoupilo 2021', 'en': 'Austria joined 2021'})
for n, city in [('AT&S Austria Technologie & Systemtechnik AG', 'Leoben'), ('AVL List GmbH', 'Graz'), ('EEMCO GmbH (Ebner Group)', 'Leonding'),
                ('Infineon Technologies Austria AG', 'Villach'), ('NXP Semiconductors Austria GmbH & Co KG', 'Gratkorn')]:
    add(n, 'AT', city, 'MECT', 'direct', SRC['ffg23'], city)
add('Silicon Austria Labs GmbH', 'AT', 'Graz', 'MECT', 'assoc', SRC['bka23'], 'Graz (Villach, Linz)')

# ---------------- France ----------------
for n, city, s in [('STMicroelectronics', 'Crolles', 'Crolles; Tours'), ('STMicroelectronics', 'Tours', 'Crolles; Tours'), ('Soitec', 'Bernin', 'Bernin'),
                   ('Lynred', 'Veurey-Voroize', 'Veurey-Voroize'), ('X-FAB France', 'Corbeil-Essonnes', 'Corbeil-Essonnes'),
                   ('Murata Integrated Passive Solutions', 'Caen', 'Caen'), ('United Monolithic Semiconductors (UMS)', 'Villebon-sur-Yvette', 'Villebon-sur-Yvette')]:
    add(n, 'FR', city, 'ME', 'direct', SRC['fr18'], s, approx=True)
for n, city, ap in [('Airbus', 'Toulouse', True), ('Aledia', 'Champagnier', True), ('Continental Automotive France', 'Toulouse', True), ('Lynred', 'Veurey-Voroize', True),
                    ('Orange', 'Châtillon', True), ('Renault Group', 'Guyancourt', True), ('Teledyne e2v Semiconductors', 'Grenoble', True), ('Soitec', 'Bernin', True),
                    ('STMicroelectronics', 'Crolles', True), ('Valeo', 'Créteil', True), ('Vitesco Technologies France', 'Toulouse', True), ('X-FAB France', 'Corbeil-Essonnes', True)]:
    add(n, 'FR', city, 'MECT', 'direct', SRC['fr23'], None, approx=ap)
add('CEA', 'FR', 'Grenoble', 'MECT', 'assoc', SRC['ecfig'], None, approx=True)

# ---------------- Italy ----------------
add('STMicroelectronics', 'IT', 'Agrate Brianza', 'ME', 'direct', SRC['mimit18'], 'Agrate Brianza; Catania', approx=True)
add('STMicroelectronics', 'IT', 'Catania', 'ME', 'direct', SRC['mimit18'], 'Agrate Brianza; Catania', approx=True)
for n, city in [('STMicroelectronics', 'Agrate Brianza'), ('STMicroelectronics', 'Catania'), ('MEMC Electronic Materials (GlobalWafers)', 'Novara'),
                ('Menarini Silicon Biosystems', 'Castel Maggiore'), ('SIAE Microelettronica', 'Cologno Monzese')]:
    add(n, 'IT', city, 'MECT', 'direct', SRC['it23'], None, approx=True)
for n, city in [('Fondazione Bruno Kessler', 'Trento'), ('OPTOI', 'Trento'), ('CNR', 'Roma')]:
    add(n, 'IT', city, 'MECT', 'assoc', SRC['ecfig'], None, approx=True)

# ---------------- Netherlands ----------------
for n, city in [('NXP Semiconductors', 'Eindhoven'), ('NXP Semiconductors', 'Nijmegen'), ('ASML', 'Veldhoven'), ('Nearfield Instruments', 'Rotterdam'), ('Thermo Fisher Scientific', 'Eindhoven')]:
    add(n, 'NL', city, 'MECT', 'direct', SRC['nl23'], None, approx=True)

# ---------------- Spain ----------------
for n, city in [('Innova IRV Microelectronics', 'Málaga'), ('KDPOF', 'Tres Cantos'), ('Semidynamics Technology Services', 'Barcelona'), ('Openchip & Software Technologies', 'Barcelona')]:
    add(n, 'ES', city, 'MECT', 'direct', SRC['es23'], None, approx=True)
for n, city in [('DAS Photonics', 'Valencia'), ('Derivados del Flúor', 'Ontón'), ('iPronics Programmable Photonics', 'Valencia'), ('VLC Photonics', 'Valencia'),
                ('Vodafone España', 'Madrid'), ('Wooptix', 'San Cristóbal de La Laguna')]:
    add(n, 'ES', city, 'MECT', 'assoc', SRC['es23'], None, approx=True)

# ---------------- Czechia ----------------
for n, city in [('Codasip', 'Brno'), ('Mycroft Mind (TTC Group)', 'Brno')]:
    add(n, 'CZ', city, 'MECT', 'direct', SRC['cz23'], None, approx=True)
for n, city in [('NXP Semiconductors Czech Republic', 'Rožnov pod Radhoštěm'), ('UJP PRAHA', 'Praha')]:
    add(n, 'CZ', city, 'MECT', 'assoc', SRC['cz23'], None, approx=True)

# ---------------- other ME/CT member states – Commission ecosystem figure (no sites in the source) ----------------
F = SRC['ecfig']
for n, a2, city, role in [
 ('Tachyum', 'SK', 'Bratislava', 'direct'), ('Bizzcom', 'SK', 'Bučany', 'direct'),
 ('Murata Electronics Oy', 'FI', 'Vantaa', 'direct'), ('Nokia', 'FI', 'Espoo', 'direct'),
 ('Analog Devices International', 'IE', 'Limerick', 'direct'), ('STMicroelectronics (Malta)', 'MT', 'Kirkop', 'direct'),
 ('VIGO Photonics', 'PL', 'Ożarów Mazowiecki', 'direct'), ('IMT Bucharest', 'RO', 'Bucharest', 'direct'),
 ('Ansys Hellas', 'GR', 'Athens', 'direct'), ('Nanometrisis', 'GR', 'Athens', 'direct'), ('Sunlight Group', 'GR', 'Xanthi', 'direct'),
 # associated participants outside the 14 notifying member states
 ('Latvijas Mobilais Telefons (LMT)', 'LV', 'Riga', 'assoc'), ('Beyond Semiconductor', 'SI', 'Ljubljana', 'assoc'), ('Elaphe Propulsion Technologies', 'SI', 'Ljubljana', 'assoc'),
 ('BelGaN', 'BE', 'Oudenaarde', 'assoc'), ('SINTEF', 'NO', 'Trondheim', 'assoc'), ('Nordic Semiconductor', 'NO', 'Trondheim', 'assoc'),
 ('Tungsram', 'HU', 'Budapest', 'assoc'), ('Amkor Technology Portugal (ATEP)', 'PT', 'Vila do Conde', 'assoc'), ('PICadvanced', 'PT', 'Aveiro', 'assoc')]:
    add(n, a2, city, 'MECT', role, F, None, approx=True)

PROG = {
 'ME': {'n': {'cs': 'IPCEI Mikroelektronika (2018)', 'en': 'IPCEI Microelectronics (2018)'}, 'short': 'ME 2018', 'approved': '2018-12-18', 'end': '2024',
        'ms': ['DE', 'FR', 'IT', 'UK', 'AT'], 'msText': {'cs': '4 členské státy + Spojené království', 'en': '4 member states + United Kingdom'}, 'msNote': {'cs': 'DE, FR, IT, UK; Rakousko přistoupilo 23. 3. 2021 (3 firmy, až 146,5 mil. EUR)', 'en': 'DE, FR, IT, UK; Austria joined 23 Mar 2021 (3 companies, up to €146.5 M)'},
        'public': {'cs': 'až 1,75 mld. EUR veřejné podpory', 'en': 'up to €1.75 bn public support'}, 'private': {'cs': '≈ 6 mld. EUR soukromých investic', 'en': '≈ €6 bn private investment'},
        'companies': 32, 'projects': None, 'src': [SRC['ec18'], SRC['ecpage']]},
 'MECT': {'n': {'cs': 'IPCEI ME/CT – mikroelektronika a komunikační technologie (2023)', 'en': 'IPCEI ME/CT – microelectronics and communication technologies (2023)'}, 'short': 'ME/CT 2023', 'approved': '2023-06-08', 'end': '2032',
        'ms': ['AT', 'CZ', 'FI', 'FR', 'DE', 'GR', 'IE', 'IT', 'MT', 'NL', 'PL', 'RO', 'SK', 'ES'], 'msText': {'cs': '14 členských států', 'en': '14 member states'}, 'msNote': {'cs': 'Německo koordinuje; pracovní proudy SENSE · THINK · ACT · COMMUNICATE', 'en': 'Germany coordinates; workstreams SENSE · THINK · ACT · COMMUNICATE'},
        'public': {'cs': 'až 8,1 mld. EUR veřejné podpory', 'en': 'up to €8.1 bn public support'}, 'private': {'cs': '≈ 13,7 mld. EUR soukromých investic', 'en': '≈ €13.7 bn private investment'},
        'companies': 56, 'projects': 68, 'assoc': 30, 'src': [SRC['ec23'], SRC['ecfig'], SRC['bmwk23']]},
 'AST': {'n': {'cs': 'IPCEI AST – pokročilé polovodičové technologie (v přípravě)', 'en': 'IPCEI AST – advanced semiconductor technologies (in preparation)'}, 'short': 'AST 2026', 'approved': None, 'end': '2031',
        'ms': ['AT', 'BE', 'CZ', 'FI', 'FR', 'DE', 'IE', 'IT', 'MT', 'NL', 'PL', 'PT', 'RO', 'SK', 'SI', 'ES', 'SE'], 'msText': {'cs': '17 členských států', 'en': '17 member states'}, 'msNote': {'cs': 'koordinují DE, NL, FR; 9 technologických polí ve třech proudech GROW · CHALLENGE · ENABLE; prenotifikace Komisi od 30. 6. 2026, schválení čeká', 'en': 'coordinated by DE, NL, FR; 9 technology fields in three streams GROW · CHALLENGE · ENABLE; pre-notification to the Commission from 30 Jun 2026, approval pending'},
        'public': {'cs': 'DE až 3,8 mld. EUR (35 firem); AT 80 mil. EUR (rozhodnutí 11/2026); CZ výzva MPO do 31. 1. 2026', 'en': 'DE up to €3.8 bn (35 companies); AT €80 M (decision Nov 2026); CZ MPO call to 31 Jan 2026'}, 'private': {'cs': 'celkový rámec EU zatím nezveřejněn', 'en': 'EU-wide envelope not yet published'},
        'companies': None, 'projects': None, 'src': [SRC['bmwe_ast'], SRC['bmwe_ast_pr'], SRC['ffg_ast'], SRC['mpo_ast']]},
}

out = {'read': '2026-11-29', 'programmes': PROG, 'participants': P, 'astNoSite': AST_NOSITE,
       'src': [['European Commission – IPCEI ME press release (Dec 2018)', SRC['ec18']], ['European Commission – IPCEI ME/CT press release (8 Jun 2023)', SRC['ec23']],
               ['European Commission – IPCEI ME/CT ecosystem figure', SRC['ecfig']], ['BMWK press paper 18 Sep 2023 – German ME (Abb. 1) and ME/KT participants with sites', SRC['bmwk23']],
               ['BMWE – IPCEI AST: German companies planned for funding (30 Jun 2026)', SRC['bmwe_ast']], ['FFG / BKA Austria – ME/CT participants', SRC['ffg23']],
               ['DGE France – 12 French ME/CT companies', SRC['fr23']], ['IGF/NANO report – French IPCEI ME participants', SRC['fr18']],
               ['Italy – four ME/CT companies (MIMIT, press)', SRC['it23']], ['Rijksoverheid NL – Dutch ME/CT projects', SRC['nl23']],
               ['AMETIC / MINTUR – Spanish direct and associated participants', SRC['es23']], ['Lupa.cz – Czech ME/CT participants', SRC['cz23']],
               ['FFG – IPCEI AST Austria (decision Nov 2026)', SRC['ffg_ast']], ['MPO – IPCEI AST call (CZ)', SRC['mpo_ast']]]}
(D / 'ipcei.json').write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding='utf-8')
cnt = {}
for p in P:
    for q in p['p']: cnt[q['p'] + ':' + q['role']] = cnt.get(q['p'] + ':' + q['role'], 0) + 1
orgs = {p['id'] for p in P}
print('participants (org×site)', len(P), 'orgs', len(orgs), cnt, 'countries', sorted({p['a2'] for p in P}))
