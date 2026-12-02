"""Derive the organisation type for radar members whose dataset carries none (Saxony W46, Bavaria W46).

The v2 country datasets state the type per organisation; the older Saxony and Bavaria
editions do not. This module infers it from public data already in the radar record:
taxonomy code, legal name, the public profile text (DE) and the economics block
(legal form / owner, group figures, founding year). Every derived type is flagged
(``otypeD``) and carries the rule that fired, so the hub can show it as derived
and partners can correct it in the validation mode. Nothing is estimated beyond
what the texts say; when no rule fires the type stays empty ("type not stated").

Types = the v2 vocabulary: company · start-up · branch of foreign group ·
research institute · university · cluster/association · public agency ·
campus/infrastructure · supplier.
"""
import re

FOREIGN = re.compile(r'\b(USA|U\.S\.|US-amerikanisch\w*|amerikanisch\w*|NYSE|NASDAQ|TSE|TSX|KOSDAQ|KRX|SIX|Euronext|SEHK|HKEX|SGX|Nikkei|Tokio|Tokyo|Osaka|Kyoto|Japan|japanisch\w*|Niederlande|niederländisch\w*|Eindhoven|Utrecht|Veldhoven|Nijmegen|Schweiz|schweizer\w*|Zürich|Basel|Thun|Österreich|österreichisch\w*|Wien|Villach|Graz|Linz|Salzburg|Innsbruck|Premstätten|Klagenfurt|Frankreich|französisch\w*|Paris|Grenoble|Pessac|Großbritannien|britisch\w*|UK|London|Cambridge|Irland|irisch\w*|Dublin|Süd-?korea|Korea|koreanisch\w*|Seoul|Suwon|Gumi|Taiwan|taiwanesisch\w*|Hsinchu|Taipei|China|chinesisch\w*|Shanghai|Shenzhen|Peking|Hongkong|Singapur|Singapore|Finnland|finnisch\w*|Helsinki|Espoo|Joensuu|Schweden|schwedisch\w*|Stockholm|Norwegen|norwegisch\w*|Dänemark|dänisch\w*|Belgien|belgisch\w*|Leuven|Brüssel|Ieper|Italien|italienisch\w*|Mailand|Turin|Volpiano|Spanien|spanisch\w*|Kanada|kanadisch\w*|Israel|israelisch\w*|Indien|indisch\w*|Luxemburg|luxemburgisch\w*|Malaysia|Australien|Delaware|Kalifornien|Texas|Arizona|Massachusetts|Oregon|Pennsylvania|Santa Clara|Fremont|San Jose|Phoenix|Boise|Waltham|Billerica|Downers Grove|Kitchener|Montreal|Cupertino|Tschechien|tschechisch\w*|Prag|Brünn|Polen|polnisch\w*|Ungarn|ungarisch\w*|Slowakei|Slowenien|Rumänien|Portugal|Estland|Litauen|Türkei)\b|,\s*(NY|CA|MA|TX|AZ|PA|OR|IL|NJ|MN|WA|CO|VA|GA|NC|OH|MI|FL|WI|UT|NM|ID|VT|CT)\b|\((AT|BE|CH|CN|CZ|DK|ES|FI|FR|GB|IE|IL|IN|IT|JP|KR|LU|MY|NL|NO|PL|PT|SE|SG|TW|US|USA|HU|SK|SI|RO|TR)\)')
OWN_TERMS = {'US': r'USA|U\.S\.|NYSE|NASDAQ|Delaware|Kalifornien|Texas|Arizona|Massachusetts|Oregon|Pennsylvania|Santa Clara|Fremont|San Jose|Phoenix|Boise|Waltham|Billerica|Downers Grove|Cupertino|amerikanisch\w*|US-amerikanisch\w*|,\s*(NY|CA|MA|TX|AZ|PA|OR|IL|NJ|MN|WA|CO|VA|GA|NC|OH|MI|FL|WI|UT|NM|ID|VT|CT)\b|\((US|USA)\)',
             'NL': r'Niederlande|niederländisch\w*|Eindhoven|Utrecht|Veldhoven|Nijmegen|Euronext|\(NL\)', 'CH': r'Schweiz|schweizer\w*|Zürich|Basel|Thun|SIX|\(CH\)',
             'AT': r'Österreich|österreichisch\w*|Wien|Villach|Graz|Linz|Salzburg|Innsbruck|Premstätten|Klagenfurt|\(AT\)', 'FR': r'Frankreich|französisch\w*|Paris|Grenoble|Pessac|Euronext|\(FR\)',
             'GB': r'Großbritannien|britisch\w*|UK|London|Cambridge|\(GB\)', 'IE': r'Irland|irisch\w*|Dublin|\(IE\)', 'JP': r'Tokio|Tokyo|Osaka|Kyoto|Japan|japanisch\w*|TSE|Nikkei|\(JP\)',
             'KR': r'Süd-?korea|Korea|koreanisch\w*|Seoul|Suwon|Gumi|KOSDAQ|KRX|\(KR\)', 'TW': r'Taiwan|taiwanesisch\w*|Hsinchu|Taipei|\(TW\)', 'CN': r'China|chinesisch\w*|Shanghai|Shenzhen|Peking|Hongkong|SEHK|HKEX|\(CN\)',
             'SG': r'Singapur|Singapore|SGX|\(SG\)', 'FI': r'Finnland|finnisch\w*|Helsinki|Espoo|Joensuu|\(FI\)', 'SE': r'Schweden|schwedisch\w*|Stockholm|\(SE\)', 'BE': r'Belgien|belgisch\w*|Leuven|Brüssel|Ieper|\(BE\)',
             'IT': r'Italien|italienisch\w*|Mailand|Turin|Volpiano|\(IT\)', 'ES': r'Spanien|spanisch\w*|\(ES\)', 'CA': r'Kanada|kanadisch\w*|Kitchener|Montreal|TSX', 'IL': r'Israel|israelisch\w*|\(IL\)', 'IN': r'Indien|indisch\w*|\(IN\)',
             'CZ': r'Tschechien|tschechisch\w*|Prag|Brünn|\(CZ\)', 'PL': r'Polen|polnisch\w*|\(PL\)', 'LU': r'Luxemburg|luxemburgisch\w*|\(LU\)', 'DK': r'Dänemark|dänisch\w*|\(DK\)', 'NO': r'Norwegen|norwegisch\w*|\(NO\)', 'HU': r'Ungarn|ungarisch\w*|\(HU\)', 'SI': r'Slowenien|\(SI\)', 'SK': r'Slowakei|\(SK\)', 'MY': r'Malaysia|\(MY\)'}
GERMAN_PARENT = re.compile(r'\b(Deutschland|Bayern|Sachsen|Hessen|Thüringen|Baden-Württemberg|Nordrhein-Westfalen|Niedersachsen|Berlin|Hamburg|München|Stuttgart|Frankfurt|Dresden|Chemnitz|Leipzig|Jena|Erlangen|Nürnberg|Regensburg|Augsburg|Ulm|Karlsruhe|Mannheim|Heidelberg|Darmstadt|Mainz|Köln|Düsseldorf|Dortmund|Essen|Bremen|Hannover|Braunschweig|Kassel|Freiburg|Aachen|Bonn|Wiesbaden|Ludwigshafen|Gerlingen|Reutlingen|Oberkochen|Ditzingen|Wettenberg|Aalen|Alzenau|Heuchelheim|Neubiberg|Asslar|Aßlar|Blaubeuren|Esslingen|Garching|Ismaning|Albstadt|Bietigheim-Bissingen|Dortmund|Mönchengladbach|Oberhausen|Lahnstein|Kenzingen|Puch)\b')
BRANCH = re.compile(r'\b(F&E-?Zentrum|F&E-?Standort|Teil|Tochter|Tochtergesellschaft|Niederlassung|Teil von|Teil des|Sparte|100 ?% Tochter|Konzern|Muttergesellschaft|Mutterkonzern|Vertriebs|Vertriebsgesellschaft|Landesgesellschaft|Repräsentanz|Standort|Design Center|Entwicklungsstandort|Entwicklungszentrum|Zweigniederlassung|German Branch|Deutschland GmbH|Germany GmbH|Europe GmbH|Europa GmbH|Geschäftseinheit|Geschäfts- Einheit|operative Gesellschaft)\b', re.I)
STARTUP = re.compile(r'\b(start-?up|startup|jungunternehmen)\b', re.I)
SPINOFF = re.compile(r'\b(spin-?off|ausgründung|ausgegründet|gründerfonds|seed-?finanzierung|seed-?runde|seed|series a|pre-seed|eic accelerator|VC-?Investor\w*|Venture Capital|Wagniskapital|Gründer)\b', re.I)
BIG = re.compile(r'(\d[\d\s.]{2,})\s*(?:Beschäftigte|Mitarbeiter|MA\b|employees|Konzern)|\b(251|501|1 ?001|5 ?001)[–-]')
FOUNDED = re.compile(r'(?:gegr(?:ündet|\.)?|founded|established|eingetragen|registriert|založen[ao]?)\s*(?:am\s+)?(?:\d{1,2}\.\s*)?(?:\d{1,2}[./]\s*)?(?:im\s+\w+\s+)?((?:19|20)\d\d)', re.I)
UNI = re.compile(r'\b(Universität|University|Hochschule|Technische Universität|TU Dresden|TU Chemnitz|TU Bergakademie|TUM|HTW|HTWK|Berufsakademie|Duale Hochschule|Fachhochschule|Fakultät|Lehrstuhl|Professur|Studienakademie|Westsächsische|Westsachsen)\b', re.I)
RESEARCH = re.compile(r'\b(Fraunhofer|Leibniz|Helmholtz|Max-Planck|Max Planck|Institut|Institute|Forschungszentrum|Forschungsinstitut|Forschungsgesellschaft|NaMLab|Barkhausen|IPMS|ENAS|IKTS|IIS|IZM|IFW|HZDR|AMTC|Research Fab|Forschungsfabrik|Pilotlinie|gGmbH)\b', re.I)
CLUSTER = re.compile(r'\b(e\. ?V\.|Verein|Verband|Netzwerk|Network|Cluster|Allianz|Alliance|Silicon Saxony|Silicon Europe|Kammer|IHK|HWK|Initiative|Plattform|Arbeitsgemeinschaft|Innovationsnetzwerk|Branchenverband|Interessenverband|Konsortium|Genossenschaft|Stiftung|Foundation|Association)\b', re.I)
PUBLIC = re.compile(r'\b(Freistaat|Staatsministerium|Ministerium|Landesregierung|Bundesministerium|Behörde|Amt|Agentur|Aufbaubank|Förderbank|SAB|LfA|Wirtschaftsförderung|Invest in|Standortagentur|Landesanstalt|Körperschaft des öffentlichen Rechts|Anstalt des öffentlichen Rechts|Stadt |Landeshauptstadt|Kommune|Landkreis|Bayern Innovativ|Bayern International|WFS|Sächsische Staatskanzlei|Bundesagentur)\b', re.I)
CAMPUS = re.compile(r'\b(Industriepark|Technologiepark|Technologiezentrum|Gründerzentrum|Innovationszentrum|Gewerbepark|Campus|Science Park|Technopark|Inkubator|Incubator|Standortgesellschaft|Infrastruktur|Reinraumzentrum|Technologie- und Gründerzentrum)\b', re.I)
PARENT_CLAUSE = re.compile(r'(?:Tochter(?:gesellschaft|unternehmen)?|Teil (?:von|des|der)|Konzern|Muttergesellschaft|Mutterkonzern|Sparte|Mitglied|Gruppe|Group|Marke|Teil|Betreiber|Eigentümer|Besitz|Übernahme durch|übernommen von|gehört zu|gehört|100 ?%|Holding|Niederlassung|F&E-?Zentrum|Standort)\s+([^;·|)]*)')
LEGAL_TOKEN = r'\b(Inc\.?|Corp\.?|Corporation|Ltd\.?|Limited|LLC|GmbH|AG|SE|plc|Group|Gruppe|Holding|Konzern|Co\.|B\.V\.|N\.V\.|S\.A\.|S\.p\.A\.|Oy|AB|KGaA|Berhad|Pte)\b'
OWN_SITE = re.compile(r'(?:Tochter(?:gesellschaft(?:en)?|unternehmen)?|Töchter|Niederlassung(?:en)?|Standorte?|Büros?|Labor|Werke?|Vertrieb|Vertretung(?:en)?|Präsenz(?:en)?|Service-? ?Zentr(?:um|en)|Fertigung|Produktion|Kunden|Partner(?:schaft)?|Zweigstellen?)\s+(?:in|nach)\s+[^;·|]*'
                      r'|(?:Niederlassung(?:en)?|Standorte?|Büros?|Labor|Werke?|Vertretung(?:en)?|Präsenz(?:en)?|Töchter|Tochtergesellschaften|Service-? ?Zentr(?:um|en)|Zweigstellen?)\s+(?![^;·|]*' + LEGAL_TOKEN + r')[^;·|]*'
                      r'|\b(?:in|nach)\s+(?:den\s+|der\s+)?[A-ZÄÖÜ][\wäöüß.-]*(?:[ /][A-ZÄÖÜ][\wäöüß.-]*)*')
TICKER = re.compile(r'\b(NASDAQ|Nasdaq|NYSE|TSE|SIX|LSE|KOSDAQ|KRX|TSX|SEHK|HKEX|SGX|Nikkei|Euronext|OMX|Bursa)\b')
GERMAN_LISTING = re.compile(r'\b(DAX|SDAX|MDAX|TecDAX|Xetra|Frankfurt)\b')


def owner_parts(legal):
    parts = re.split(r'\s[·|]\s', legal, maxsplit=1)
    return parts[0], (parts[1] if len(parts) > 1 else '')


def _clean(t, cc):
    t = OWN_SITE.sub(' ', t)
    own = OWN_TERMS.get(cc)
    if own: t = re.sub(own, ' ', t)
    if cc == 'DE': t = GERMAN_PARENT.sub(' ', t); t = GERMAN_LISTING.sub(' ', t)
    return t


def _foreign_in(t, cc):
    c = _clean(t, cc)
    if FOREIGN.search(c): return True
    if cc == 'DE' and TICKER.search(c): return True
    if cc != 'DE' and GERMAN_PARENT.search(c): return True
    return False


def foreign_owner(legal, cc):
    first, own = owner_parts(legal)
    clauses = ' ; '.join(PARENT_CLAUSE.findall(first))
    if own.strip() or clauses.strip():
        return _foreign_in(own, cc) or _foreign_in(clauses, cc)
    return _foreign_in(first, cc)


def has_group_parent(legal, cc='DE'):
    first, own = owner_parts(legal)
    if BRANCH.search(first) or re.search(r'100 ?%', first): return True
    if cc == 'DE' and TICKER.search(first) and not GERMAN_LISTING.search(first): return True
    if own.strip():
        return bool(re.search(LEGAL_TOKEN + r'|\b(Gesellschaft|Industries|Technologies|private equity|Beteiligungs)\b', own))
    return False


TYPE_LABELS = ('company', 'start-up', 'branch of foreign group', 'research institute', 'university',
               'cluster/association', 'public agency', 'campus/infrastructure')


def _txt(m, key):
    e = m.get('eco') if isinstance(m.get('eco'), dict) else {}
    v = e.get(key)
    if isinstance(v, dict):
        return v.get('de') or v.get('en') or v.get('cs') or ''
    return v or ''


def founded_year(*texts):
    ys = []
    for t in texts:
        for y in FOUNDED.findall(t or ''):
            y = int(y)
            if 1800 < y <= 2026: ys.append(y)
    return max(ys) if ys else None


def derive_otype(m, region_cc='DE', edition_year=2026, fte=None):
    """Return (type, rule) or ('', '') when nothing public supports a type."""
    name = m.get('n') or ''
    prof = m.get('de') or m.get('en') or m.get('cs') or ''
    legal = _txt(m, 'legal')
    code = str(m.get('code') or '')
    cc = (m.get('cc') or region_cc or 'DE')[:2].upper()
    bca = (m.get('bcaT') or '').lower()
    nl = name + ' ' + legal
    head = prof.split('Produkte und Dienstleistungen')[0] if prof else ''

    # 1 – Bavarian Chips Alliance atlas type (public competence map) wins where present
    if bca:
        if 'uni' in bca: return 'university', 'bca:uni'
        if 'forschung' in bca: return 'research institute', 'bca:forschung'
        if 'startup' in bca: return 'start-up', 'bca:startup'
        if 'netzwerk' in bca: return 'cluster/association', 'bca:netzwerk'
        if 'organisation' in bca: return 'public agency', 'bca:organisation'
    LEGALFORM = re.compile(r'\b(GmbH|AG|SE|KG|KGaA|UG|e\.K\.|OHG|Ltd\.?|Inc\.?|LLC|B\.V\.|N\.V\.|S\.A\.|s\.r\.o\.|a\.s\.|Oy|AB|SAS|SpA|Pvt|Corp\.?|Corporation|d\.o\.o\.|GROUP|Group|Gruppe)\b')
    commercial_name = bool(LEGALFORM.search(name)) and not re.search(r'gGmbH|gemeinnützig', nl)
    # 2 – universities and research bodies
    if UNI.search(name):
        return 'university', 'name:university'
    if code.startswith('7.1'):
        if RESEARCH.search(name) and not commercial_name: return 'research institute', 'name/code:research'
        if re.search(r'Fraunhofer|Leibniz|Helmholtz|Max-Planck|NaMLab|Forschung', name, re.I): return 'research institute', 'name:research body'
        if not commercial_name and UNI.search(legal): return 'university', 'legal:university unit'
        if commercial_name: return 'company', 'code 7.1:commercial legal form'
        return 'research institute', 'code 7.1'
    if re.search(r'\b(Fraunhofer|Leibniz|Helmholtz|Max-Planck|Max Planck|NaMLab|Forschungszentrum|Forschungsinstitut|Forschungsfabrik|Research Fab)\b', name, re.I) and not commercial_name:
        return 'research institute', 'name:research body'
    if code.startswith('7.2'):
        if re.search(r'e\. ?V\.|gGmbH|gemeinnützig|Verein', nl): return 'cluster/association', 'code 7.2:non-profit'
        if commercial_name: return 'company', 'code 7.2:commercial legal form'
        return '', ''
    # 3 – infrastructure, public bodies, clusters (code 7.3)
    if CAMPUS.search(name) and not re.search(r'GmbH & Co|\bAG\b|Consulting|Beratung', name):
        return 'campus/infrastructure', 'name:campus'
    if code == 'F' and CAMPUS.search(nl):
        return 'campus/infrastructure', 'code F:campus'
    if PUBLIC.search(name) and not CLUSTER.search(name):
        return 'public agency', 'name:public'
    if CLUSTER.search(name) and not commercial_name:
        return 'cluster/association', 'name:cluster'
    if code.startswith('7.3') and PUBLIC.search(legal.split('·')[0]):
        return 'public agency', 'legal:public'
    if code.startswith('7.3'):
        if re.search(r'Beratung|consult|Consulting|Einzelberatung|Einzelunternehmen|Ventures|Capital|Market|Research|Analyst', nl, re.I): return 'company', 'code 7.3:consultancy/market'
        if CLUSTER.search(name) or re.search(r'Branchenverband|Verein|Verband|Netzwerk|Allianz|Alliance|Association|Hub\b', legal) and not commercial_name:
            return 'cluster/association', 'name/legal:cluster'
        if re.search(r'\bHub\b', name) and 'GmbH' in name: return 'cluster/association', 'name:hub operator'
        if commercial_name: return 'company', 'code 7.3:commercial legal form'
        return 'cluster/association', 'code 7.3'
    # 4 – start-ups: explicit wording, or a young technology company (founded in the last 8 years) without a group parent
    fy = founded_year(legal, head)
    has_parent = has_group_parent(legal, cc)
    foreign = foreign_owner(legal, cc)
    small = fte is not None and fte < 50
    big = fte is not None and fte >= 250
    young = fy is not None and fy >= edition_year - 8
    tech = bool(re.match(r'[1-5]\.', code))
    consultancy = bool(re.search(r'Beratung|consult|Consulting|Einzelberatung|Einzelunternehmen|Ingenieurbüro', nl, re.I))
    if STARTUP.search(name + ' ' + head + ' ' + legal.split('·')[0]) and not foreign and not big:
        return 'start-up', 'text:start-up'
    if SPINOFF.search(head + ' ' + legal) and not foreign and not big and (young or (fy is None and small and not has_parent)):
        return 'start-up', ('spin-off/VC, founded %s' % fy if fy else 'spin-off/VC, small')
    if young and tech and not has_parent and not big and not consultancy:
        return 'start-up', 'founded %s' % fy
    # 5 – branch of a group headquartered in another country than the organisation itself
    if foreign and (has_parent or re.search(r'\b(Deutschland|Germany|Europe|Europa|GmbH \(Germany\)) ?(GmbH|AG|SE|B\.V\.|Limited|Ltd)', name) or re.search(r'Tochter|Teil|Konzern|Mutter|Sparte|Niederlassung|Standort|Marke|Mitglied|Gruppe|Group', legal)):
        return 'branch of foreign group', 'legal:foreign group'
    if has_parent:
        return 'company', 'legal:group (home country)'
    if consultancy and not commercial_name:
        return 'company', 'consultancy'
    # 6 – everything with a commercial legal form or a product profile is a company
    if re.search(r'\b(GmbH|AG|SE|KG|KGaA|UG|e\.K\.|OHG|Ltd|Inc|B\.V\.|N\.V\.|S\.A\.|s\.r\.o\.|a\.s\.|Oy|AB|SAS|SpA|Sp\. z o\.o\.|Pvt)\b', nl) or prof:
        return 'company', 'legal form/profile'
    return '', ''


if __name__ == '__main__':
    import json, sys, collections
    for p in sys.argv[1:]:
        d = json.load(open(p, encoding='utf-8'))
        c = collections.Counter(); rules = collections.Counter()
        for m in d['members']:
            t, r = derive_otype(m)
            c[t] += 1; rules[r] += 1
        print(p, dict(c)); print(rules.most_common())
