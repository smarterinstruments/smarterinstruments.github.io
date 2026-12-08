#!/usr/bin/env python3
"""Second batch of fab lines (8 Dec 2026): Samsung, Intel, Micron, SK hynix, GlobalFoundries, UMC, SMIC, Infineon, ST, NXP, Bosch,
X-FAB – from each owner's public facility list (URLs per line). Only lines in countries with a public radar; Korean, Singaporean,
Maltese, Vietnamese, Costa Rican, Thai, Philippine, Moroccan sites wait for their radars. 'nofab' = organisations whose radar
profile derived a fab, but the owner's list has no fab there (offices, design centres) – the derived facility is dropped."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, 'data', 'fab_lines.json')
FL = json.load(open(P, encoding='utf-8'))

S = {  # sources – each URL seen in a search result or on the owner's site on 8 Dec 2026
 'sam': 'https://semiconductor.samsung.com/foundry/manufacturing/manufacturing-sites',
 'sam_tx': 'https://koreatimes.co.kr/business/companies/20260730/samsung-to-begin-construction-of-2nd-chip-fab-in-texas-at-end-of-2026',
 'sam_xa': 'https://news.samsung.com/global/samsung-announces-operation-of-its-memory-facility-in-xian-china',
 'intel': 'https://www.intel.com/content/www/us/en/support/articles/000089875.html',
 'intel_nr': 'https://newsroom.intel.com/press-kits/global-manufacturing/',
 'intel_52': 'https://newsroom.intel.com/?p=7454',
 'intel_34': 'https://newsroom.intel.com/?p=2148',
 'micron': 'https://www.micron.com/about/our-company/corporate-profile',
 'micron_us': 'https://micron.gcs-web.com/node/48921',
 'micron_ny': 'https://www.tomshardware.com/pc-components/dram/micron-to-begin-work-on-usd100-billion-new-york-megafab-imminently-landmark-site-to-produce-40-percent-of-companys-overall-dram-output-in-the-u-s-by-the-2040s',
 'micron_jp': 'https://www.eenewseurope.com/en/micron-hiroshima-fab-hbm-expansion/',
 'micron_loc': 'https://www.micron.com/about/locations',
 'hynix_cn': 'https://www.koreatimes.co.kr/business/companies/20260330/korean-chip-giants-step-up-china-investments-to-combat-ai-memory-shortage',
 'hynix_in': 'https://www.purdue.edu/newsroom/releases/2026/Q3/sk-hynix-breaks-ground-on-4-billion-advanced-packaging-production-facility-in-purdue-research-park.html',
 'gf': 'https://gf.com/manufacturing/',
 'gf_kit': 'https://gf.com/news-events/media-kit-and-digital-assets',
 'gf_glance': 'https://gf.com/wp-content/uploads/2025/12/GF-At-A-Glance-Jan2026.pdf',
 'umc': 'https://www.umc.com/en/Html/fab_information',
 'umc_ov': 'https://www.umc.com/en/About/about_overview',
 'smic': 'https://www.sse.com.cn/star/en/marketdata/snapshot/c/5481443.shtml',
 'smic_new': 'https://digitimes.com/news/a20240829PD204',
 'smic_tj': 'https://apps.digitimes.com/news/a20220930PD201/china-smic.html',
 'ifx_dd': 'https://infineon.com/cms/dresden/en',
 'ifx_spf': 'https://www.presseportal.de/en/pm/17888/6307111',
 'ifx_vi': 'https://infineon.com/cms/austria/en/press/GJ2021/mission-future.html',
 'ifx_ku': 'https://infineon.com/cms/en/about-infineon/press/press-releases/2024/INFXX202408-133.html',
 'ifx_ku22': 'https://infineon.com/cms/en/about-infineon/press/press-releases/2022/INFXX202202-053.html',
 'st': 'https://investors.st.com/st-glance',
 'st_prog': 'https://www.st.com/content/st_com/en/about/manufacturing-at-st/our-strategic-programs.html',
 'st_sic': 'https://newsroom.st.com/media-center/press-item.html/c3262.html',
 'nxp': 'https://www.cbs.nl/-/media/_pdf/2022/46/cbs-worldcafevii_semiconductorsnxp.pdf',
 'nxp_nl': 'https://www.nxp.com/company/about-nxp/locations/Netherlands',
 'nxp_gan': 'https://nxp.com/company/about-nxp/events/rf-gan-fab-opening:RF-GAN-EXPERIENCE',
 'nxp_my': 'https://www.nxp.com/company/about-nxp/newsroom/NW-NXP-BREAKS-GROUND-SITE-MALAYSIA',
 'bosch': 'https://www.bosch-semiconductors.com/about-us/where-we-produce/',
 'bosch_us': 'https://www.bosch-presse.de/pressportal/us/en/press-release-31424.html',
 'bosch_hist': 'https://www.bosch-semiconductors.com/stories/automotive-semiconductors-%E2%80%93-a-history-of-success/',
 'xfab': 'https://www.xfab.com/manufacturing/our-fabs',
 'xfab_iatf': 'https://www.xfab.com/news/details/article/x-fab-becomes-first-semiconductor-foundry-to-achieve-iatf-16949-automotive-quality-certification',
 'tsmc_ap8': 'https://news.tvbs.com.tw/english/2827781',
 'tsmc_jasm2': 'https://apps.digitimes.com/news/a20251027PD230/tsmc-kumamoto-plant-jasm-subsidiary.html',
 'tsmc_21p3': 'https://www.tomshardware.com/tech-industry/semiconductors/tsmc-starts-construction-its-1-6nm-and-2nm-capable-u-s-fab-fab-21-phase-3',
 'tsmc_21p2': 'https://www.tomshardware.com/tech-industry/tsmc-to-build-30-percent-of-its-2nm-and-more-advanced-chips-in-the-u-s-to-speed-up-fab-21-build-out',
}
def L(org, grp, line, kind, city, a2, lat, lon, place, src, oecd='in-production', wafer=None, node=None, model=None, chip=None, year=None, abroad=False):
    d = {'org': org, 'grp': grp, 'line': line, 'kind': kind, 'city': city, 'a2': a2, 'lat': lat, 'lon': lon, 'place': place, 'oecd': oecd, 'src': S[src]}
    for k, v in (('wafer', wafer), ('node', node), ('model', model), ('chip', chip), ('year', year)):
        if v is not None: d[k] = v
    if abroad: d['abroad'] = True
    return d

G = FL['groups']; NEW = []
# ---- Samsung (foundry sites page; Korean lines wait for the KR radar) ----
G['Samsung'] = {'name': 'Samsung Electronics', 'hq': 'KR', 'model': 'IDM', 'orgs': ['US:samsung-austin-semiconductor-llc', 'CN:samsung-china-semiconductor-co-ltd-xi-an', 'IN:samsung-semiconductor-india-research-ssi'], 'src': S['sam'], 'year': 2026,
                'pending': 'Giheung 6 Line, S1; Hwaseong S3; Pyeongtaek S5; S6 – listed on the foundry sites page, added with the KR radar'}
NEW += [
 L('US:samsung-austin-semiconductor-llc', 'Samsung', 'S2 Austin', 'fab', 'Austin', 'US', 30.1430, -97.6230, 'Samsung Austin Semiconductor campus', 'sam', model='foundry', chip='logic'),
 L('US:samsung-austin-semiconductor-llc', 'Samsung', 'Taylor Fab 1', 'fab', 'Taylor', 'US', 30.5990, -97.4200, 'Samsung Taylor campus', 'sam_tx', oecd='under construction', wafer=300, model='foundry', chip='logic', year=2026),
 L('US:samsung-austin-semiconductor-llc', 'Samsung', 'Taylor Fab 2', 'fab', 'Taylor', 'US', 30.5990, -97.4200, 'Samsung Taylor campus', 'sam_tx', oecd='planned', wafer=300, model='foundry', chip='logic', year=2026),
 L('CN:samsung-china-semiconductor-co-ltd-xi-an', 'Samsung', "Xi'an NAND fab (X1)", 'fab', "Xi'an", 'CN', 34.1300, 108.9900, "Xi'an High-tech Zone", 'sam_xa', wafer=300, model='IDM', chip='memory', year=2014),
]
# ---- Intel (support article: 15 fabs at 10 locations; fab names from the newsroom press kit) ----
G['Intel'] = {'name': 'Intel', 'hq': 'US', 'model': 'IDM', 'orgs': ['US:intel-corporation', 'IE:intel-ireland-limited-leixlip-fab-34', 'IL:intel-israel-kiryat-gat-fab-28-38-haifa-', 'MY:intel-malaysia-penang-and-kulim-assembly', 'CN:intel-products-chengdu-ltd-intel-china'], 'src': S['intel'], 'year': 2025,
              'pending': 'Vietnam (Ho Chi Minh City) and Costa Rica assembly/test wait for their radars'}
OR = (45.5400, -122.9600, 'Ronler Acres, Hillsboro'); AZ = (33.2420, -111.8850, 'Ocotillo campus, Chandler'); NM = (35.2240, -106.6550, 'Rio Rancho')
NEW += [
 L('US:intel-corporation', 'Intel', 'D1X Oregon', 'fab', 'Hillsboro', 'US', *OR, 'intel_nr', wafer=300, model='IDM', chip='logic'),
 L('US:intel-corporation', 'Intel', 'D1D Oregon', 'fab', 'Hillsboro', 'US', *OR, 'intel_nr', wafer=300, model='IDM', chip='logic'),
 L('US:intel-corporation', 'Intel', 'Fab 12 Arizona', 'fab', 'Chandler', 'US', *AZ, 'intel', wafer=300, model='IDM', chip='logic'),
 L('US:intel-corporation', 'Intel', 'Fab 22 Arizona', 'fab', 'Chandler', 'US', *AZ, 'intel', wafer=300, model='IDM', chip='logic'),
 L('US:intel-corporation', 'Intel', 'Fab 32 Arizona', 'fab', 'Chandler', 'US', *AZ, 'intel', wafer=300, model='IDM', chip='logic'),
 L('US:intel-corporation', 'Intel', 'Fab 42 Arizona', 'fab', 'Chandler', 'US', *AZ, 'intel', wafer=300, model='IDM', chip='logic'),
 L('US:intel-corporation', 'Intel', 'Fab 52 Arizona', 'fab', 'Chandler', 'US', *AZ, 'intel_52', wafer=300, node='Intel 18A', model='IDM', chip='logic'),
 L('US:intel-corporation', 'Intel', 'Fab 62 Arizona', 'fab', 'Chandler', 'US', *AZ, 'intel_nr', oecd='under construction', wafer=300, model='IDM', chip='logic'),
 L('US:intel-corporation', 'Intel', 'Fab 9 New Mexico', 'fab', 'Rio Rancho', 'US', *NM, 'intel_nr', wafer=300, model='IDM', chip='logic'),
 L('US:intel-corporation', 'Intel', 'Fab 11X New Mexico', 'fab', 'Rio Rancho', 'US', *NM, 'intel_nr', wafer=300, model='IDM', chip='logic'),
 L('US:intel-corporation', 'Intel', 'Ohio One', 'fab', 'New Albany', 'US', 40.1150, -82.7650, 'Ohio One campus, Licking County', 'intel_nr', oecd='under construction', wafer=300, model='IDM', chip='logic'),
 L('IE:intel-ireland-limited-leixlip-fab-34', 'Intel', 'Fab 24 Leixlip', 'fab', 'Leixlip', 'IE', 53.3680, -6.5120, 'Intel Ireland campus', 'intel', wafer=300, model='IDM', chip='logic'),
 L('IE:intel-ireland-limited-leixlip-fab-34', 'Intel', 'Fab 34 Leixlip', 'fab', 'Leixlip', 'IE', 53.3680, -6.5120, 'Intel Ireland campus', 'intel_34', wafer=300, node='Intel 4', model='IDM', chip='logic'),
 L('IL:intel-israel-kiryat-gat-fab-28-38-haifa-', 'Intel', 'Fab 28 Kiryat Gat', 'fab', 'Kiryat Gat', 'IL', 31.5970, 34.7880, 'Kiryat Gat', 'intel', wafer=300, model='IDM', chip='logic'),
 L('IL:intel-israel-kiryat-gat-fab-28-38-haifa-', 'Intel', 'Fab 38 Kiryat Gat', 'fab', 'Kiryat Gat', 'IL', 31.5910, 34.7910, 'Kiryat Gat', 'intel_nr', oecd='under construction', wafer=300, model='IDM', chip='logic'),
 L('IL:intel-israel-kiryat-gat-fab-28-38-haifa-', 'Intel', 'Jerusalem fab', 'fab', 'Jerusalem', 'IL', 31.7790, 35.1890, 'Har Hotzvim, Jerusalem', 'intel', model='IDM', chip='logic'),
 L('MY:intel-malaysia-penang-and-kulim-assembly', 'Intel', 'Penang assembly & test', 'osat', 'Bayan Lepas', 'MY', 5.3000, 100.2800, 'Bayan Lepas Free Industrial Zone', 'intel', model='IDM'),
 L('MY:intel-malaysia-penang-and-kulim-assembly', 'Intel', 'Kulim assembly & test', 'osat', 'Kulim', 'MY', 5.3900, 100.5500, 'Kulim Hi-Tech Park', 'intel', model='IDM'),
 L('CN:intel-products-chengdu-ltd-intel-china', 'Intel', 'Chengdu assembly & test', 'osat', 'Chengdu', 'CN', 30.5700, 103.9200, 'Chengdu Hi-tech Zone', 'intel', model='IDM'),
]
# ---- Micron (corporate profile: 15 manufacturing sites) ----
G['Micron'] = {'name': 'Micron Technology', 'hq': 'US', 'model': 'IDM', 'orgs': ['US:micron-technology-inc', 'JP:micron-memory-japan-g-k-hiroshima-dram-h', 'MY:micron-memory-malaysia-sdn-bhd', 'IN:micron-technology-operations-india-llp-s'], 'src': S['micron'], 'year': 2026,
               'pending': 'Singapore waits for the SG radar; Tainan is listed as a manufacturing location without a stated kind – not counted'}
NEW += [
 L('US:micron-technology-inc', 'Micron', 'Boise R&D fab', 'fab', 'Boise', 'US', 43.5250, -116.2440, 'Micron Boise campus', 'micron', wafer=300, model='IDM', chip='memory'),
 L('US:micron-technology-inc', 'Micron', 'Boise ID1', 'fab', 'Boise', 'US', 43.5250, -116.2440, 'Micron Boise campus', 'micron_us', oecd='under construction', wafer=300, model='IDM', chip='memory'),
 L('US:micron-technology-inc', 'Micron', 'Boise ID2', 'fab', 'Boise', 'US', 43.5250, -116.2440, 'Micron Boise campus', 'micron_us', oecd='planned', wafer=300, model='IDM', chip='memory', year=2025),
 L('US:micron-technology-inc', 'Micron', 'Manassas Fab 6', 'fab', 'Manassas', 'US', 38.7560, -77.4700, 'Micron Manassas', 'micron', wafer=300, model='IDM', chip='memory'),
 L('US:micron-technology-inc', 'Micron', 'Clay, New York fab 1', 'fab', 'Clay', 'US', 43.1870, -76.1890, 'Clay, Onondaga County', 'micron_ny', oecd='under construction', wafer=300, model='IDM', chip='memory'),
 L('US:micron-technology-inc', 'Micron', 'Taichung fab (Houli)', 'fab', 'Taichung', 'TW', 24.3100, 120.7300, 'Houli, Taichung', 'micron_loc', wafer=300, model='IDM', chip='memory', abroad=True),
 L('US:micron-technology-inc', 'Micron', 'Taoyuan fab', 'fab', 'Taoyuan', 'TW', 25.0600, 121.3700, 'Taoyuan', 'micron', wafer=300, model='IDM', chip='memory', abroad=True),
 L('US:micron-technology-inc', 'Micron', "Xi'an assembly & test", 'osat', "Xi'an", 'CN', 34.1300, 108.9900, "Xi'an Export Processing Zone", 'micron', model='IDM', abroad=True),
 L('JP:micron-memory-japan-g-k-hiroshima-dram-h', 'Micron', 'Hiroshima Fab 15', 'fab', 'Higashihiroshima', 'JP', 34.4100, 132.7300, 'Yoshikawa Industrial Park', 'micron', wafer=300, model='IDM', chip='memory'),
 L('JP:micron-memory-japan-g-k-hiroshima-dram-h', 'Micron', 'Hiroshima new fab (HBM)', 'fab', 'Higashihiroshima', 'JP', 34.4100, 132.7300, 'Yoshikawa Industrial Park', 'micron_jp', oecd='under construction', wafer=300, model='IDM', chip='memory', year=2026),
 L('MY:micron-memory-malaysia-sdn-bhd', 'Micron', 'Batu Kawan assembly & test', 'osat', 'Batu Kawan', 'MY', 5.2900, 100.4300, 'Batu Kawan Industrial Park', 'micron', model='IDM'),
 L('MY:micron-memory-malaysia-sdn-bhd', 'Micron', 'Muar assembly & test', 'osat', 'Muar', 'MY', 2.0500, 102.5700, 'Muar', 'micron', model='IDM'),
 L('IN:micron-technology-operations-india-llp-s', 'Micron', 'Sanand ATMP', 'osat', 'Sanand', 'IN', 22.9900, 72.3900, 'GIDC Sanand II', 'micron', model='IDM'),
]
# ---- SK hynix (China fabs and Indiana packaging; Korean fabs wait for the KR radar) ----
G['SK hynix'] = {'name': 'SK hynix', 'hq': 'KR', 'model': 'IDM', 'orgs': ['CN:sk-hynix-semiconductor-china-ltd-wuxi-dr', 'US:sk-hynix-america-inc-west-lafayette'], 'src': S['hynix_cn'], 'year': 2026,
                 'pending': 'M10, M14, M16 Icheon; M11, M12, M15, M15X Cheongju; Y1/Y2 Yongin – added with the KR radar'}
NEW += [
 L('CN:sk-hynix-semiconductor-china-ltd-wuxi-dr', 'SK hynix', 'Wuxi DRAM fab', 'fab', 'Wuxi', 'CN', 31.5200, 120.3600, 'Wuxi New District', 'hynix_cn', wafer=300, model='IDM', chip='memory'),
 L('CN:sk-hynix-semiconductor-china-ltd-wuxi-dr', 'SK hynix', 'Dalian NAND fab 1', 'fab', 'Dalian', 'CN', 38.9600, 121.5700, 'Dalian', 'hynix_cn', wafer=300, model='IDM', chip='memory'),
 L('US:sk-hynix-america-inc-west-lafayette', 'SK hynix', 'West Lafayette advanced packaging', 'osat', 'West Lafayette', 'US', 40.4260, -86.9080, 'Purdue Research Park', 'hynix_in', oecd='under construction', model='IDM'),
]
# ---- GlobalFoundries (gf.com manufacturing: Malta, Burlington, Dresden, Singapore) ----
G['GlobalFoundries'] = {'name': 'GlobalFoundries', 'hq': 'US', 'model': 'foundry', 'orgs': ['US:globalfoundries-inc', 'DE-SN:globalfoundries-dresden', 'FR:globalfoundries-france'], 'src': S['gf'], 'year': 2026,
                        'nofab': ['FR:globalfoundries-france'], 'pending': 'Singapore Fab 7 and the new Singapore fab wait for the SG radar'}
NEW += [
 L('US:globalfoundries-inc', 'GlobalFoundries', 'Fab 8 Malta', 'fab', 'Malta', 'US', 42.9700, -73.7560, 'Luther Forest Technology Campus', 'gf_kit', wafer=300, model='foundry', chip='logic'),
 L('US:globalfoundries-inc', 'GlobalFoundries', 'Fab 9 Burlington', 'fab', 'Essex Junction', 'US', 44.4800, -73.1000, 'Essex Junction, Vermont', 'gf_glance', wafer=200, model='foundry', chip='analog'),
 L('DE-SN:globalfoundries-dresden', 'GlobalFoundries', 'Fab 1 Dresden', 'fab', 'Dresden', 'DE', 51.1250, 13.7160, 'Wilschdorf, Dresden', 'gf_kit', wafer=300, model='foundry', chip='logic'),
]
# ---- UMC (12 fabs: 4 × 12-inch, 7 × 8-inch, 1 × 6-inch; Singapore Fab 12i waits for the SG radar) ----
G['UMC'] = {'name': 'UMC', 'hq': 'TW', 'model': 'foundry', 'orgs': ['TW:united-microelectronics-corporation-umc', 'JP:usjc-united-semiconductor-japan-co-ltd-u'], 'src': S['umc_ov'], 'year': 2026,
            'pending': 'Fab 12i Singapore (and its 2025 expansion) waits for the SG radar'}
HS = (24.7785, 121.0121, 'Hsinchu Science Park'); TN = (23.1008, 120.2740, 'Southern Taiwan Science Park')
NEW += [L('TW:united-microelectronics-corporation-umc', 'UMC', 'Fab 12A', 'fab', 'Tainan', 'TW', *TN, 'umc', wafer=300, node='28 nm / 14 nm', model='foundry', chip='logic')]
NEW += [L('TW:united-microelectronics-corporation-umc', 'UMC', f, 'fab', 'Hsinchu', 'TW', *HS, 'umc_ov', wafer=200, model='foundry', chip='logic') for f in ('Fab 8A', 'Fab 8C', 'Fab 8D', 'Fab 8E', 'Fab 8F', 'Fab 8S')]
NEW += [
 L('TW:united-microelectronics-corporation-umc', 'UMC', 'Fab 6A', 'fab', 'Hsinchu', 'TW', *HS, 'umc_ov', wafer=150, model='foundry', chip='logic'),
 L('TW:united-microelectronics-corporation-umc', 'UMC', 'Fab 8N (He Jian)', 'fab', 'Suzhou', 'CN', 31.3200, 120.6600, 'Suzhou Industrial Park', 'umc_ov', wafer=200, model='foundry', chip='logic', abroad=True),
 L('TW:united-microelectronics-corporation-umc', 'UMC', 'Fab 12X (United Semi)', 'fab', 'Xiamen', 'CN', 24.6100, 118.0500, 'Xiamen', 'umc', wafer=300, model='foundry', chip='logic', abroad=True),
 L('JP:usjc-united-semiconductor-japan-co-ltd-u', 'UMC', 'Fab 12M (USJC)', 'fab', 'Kuwana', 'JP', 35.0600, 136.6800, 'Kuwana, Mie', 'umc', wafer=300, node='90 nm – 40 nm', model='foundry', chip='logic'),
]
# ---- SMIC (STAR Market profile: Shanghai 300 + 200 + JV 300; Beijing 300 + majority-owned 300; Tianjin 200; Shenzhen 200; new 12-inch fabs) ----
G['SMIC'] = {'name': 'SMIC', 'hq': 'CN', 'model': 'foundry', 'orgs': ['CN:smic-semiconductor-manufacturing-interna'], 'src': S['smic'], 'year': 2026}
SH = (31.1950, 121.5900, 'Zhangjiang, Shanghai')
NEW += [
 L('CN:smic-semiconductor-manufacturing-interna', 'SMIC', 'Shanghai 300 mm fab', 'fab', 'Shanghai', 'CN', *SH, 'smic', wafer=300, model='foundry', chip='logic'),
 L('CN:smic-semiconductor-manufacturing-interna', 'SMIC', 'Shanghai 200 mm fab', 'fab', 'Shanghai', 'CN', *SH, 'smic', wafer=200, model='foundry', chip='logic'),
 L('CN:smic-semiconductor-manufacturing-interna', 'SMIC', 'Shanghai JV 300 mm fab (SMSC)', 'fab', 'Shanghai', 'CN', *SH, 'smic', wafer=300, model='foundry', chip='logic'),
 L('CN:smic-semiconductor-manufacturing-interna', 'SMIC', 'Beijing 300 mm fab (B1)', 'fab', 'Beijing', 'CN', 39.9400, 116.5100, 'Beijing Economic-Technological Development Area', 'smic', wafer=300, model='foundry', chip='logic'),
 L('CN:smic-semiconductor-manufacturing-interna', 'SMIC', 'Beijing majority-owned 300 mm fab (SMNC)', 'fab', 'Beijing', 'CN', 39.9400, 116.5100, 'Beijing Economic-Technological Development Area', 'smic', wafer=300, model='foundry', chip='logic'),
 L('CN:smic-semiconductor-manufacturing-interna', 'SMIC', 'Tianjin 200 mm fab', 'fab', 'Tianjin', 'CN', 39.0500, 117.0500, 'Xiqing Economic-Technological Development Area', 'smic', wafer=200, model='foundry', chip='logic'),
 L('CN:smic-semiconductor-manufacturing-interna', 'SMIC', 'Shenzhen 200 mm fab', 'fab', 'Shenzhen', 'CN', 22.7000, 114.3500, 'Pingshan, Shenzhen', 'smic', wafer=200, model='foundry', chip='logic'),
 L('CN:smic-semiconductor-manufacturing-interna', 'SMIC', 'Shanghai Lingang 300 mm fab', 'fab', 'Shanghai', 'CN', 30.9000, 121.8500, 'Lingang New Area', 'smic_new', oecd='under construction', wafer=300, model='foundry', chip='logic', year=2024),
 L('CN:smic-semiconductor-manufacturing-interna', 'SMIC', 'Beijing new 300 mm fab (SMBC)', 'fab', 'Beijing', 'CN', 39.9400, 116.5100, 'Beijing Economic-Technological Development Area', 'smic_new', oecd='under construction', wafer=300, model='foundry', chip='logic', year=2024),
 L('CN:smic-semiconductor-manufacturing-interna', 'SMIC', 'Shenzhen 300 mm fab', 'fab', 'Shenzhen', 'CN', 22.7000, 114.3500, 'Pingshan, Shenzhen', 'smic_new', oecd='under construction', wafer=300, model='foundry', chip='logic', year=2024),
 L('CN:smic-semiconductor-manufacturing-interna', 'SMIC', 'Tianjin 300 mm fab', 'fab', 'Tianjin', 'CN', 39.0500, 117.0500, 'Xiqing Economic-Technological Development Area', 'smic_tj', oecd='under construction', wafer=300, model='foundry', chip='logic', year=2024),
]
# ---- Infineon (Dresden 200 + 300 + Smart Power Fab; Villach 300 thin-wafer + 200 WBG; Kulim 200 + Kulim 3 SiC; Regensburg 200; Melaka / Wuxi back-end) ----
G['Infineon'] = {'name': 'Infineon Technologies', 'hq': 'DE', 'model': 'IDM', 'orgs': ['DE-SN:infineon-technologies-dresden-ag-co-kg', 'AT:infineon-technologies-austria-ag', 'MY:infineon-technologies-kulim-sdn-bhd', 'MY:infineon-technologies-malaysia-sdn-bhd-m'], 'src': S['ifx_dd'], 'year': 2026,
                 'pending': 'Regensburg (DE-BY), Wuxi (CN), Cegléd (HU), Batam (ID) and the Americas sites are not yet on a public list in hand – the derived radar facility stays'}
DD = (51.1250, 13.7300, 'Dresden Klotzsche'); VI = (46.6100, 13.8500, 'Villach'); KU = (5.3900, 100.5500, 'Kulim Hi-Tech Park')
NEW += [
 L('DE-SN:infineon-technologies-dresden-ag-co-kg', 'Infineon', 'Dresden 200 mm fab', 'fab', 'Dresden', 'DE', *DD, 'ifx_dd', wafer=200, model='IDM', chip='analog'),
 L('DE-SN:infineon-technologies-dresden-ag-co-kg', 'Infineon', 'Dresden 300 mm power fab', 'fab', 'Dresden', 'DE', *DD, 'ifx_dd', wafer=300, model='IDM', chip='analog'),
 L('DE-SN:infineon-technologies-dresden-ag-co-kg', 'Infineon', 'Smart Power Fab Dresden', 'fab', 'Dresden', 'DE', *DD, 'ifx_spf', wafer=300, model='IDM', chip='analog', year=2026),
 L('AT:infineon-technologies-austria-ag', 'Infineon', 'Villach 300 mm thin-wafer fab', 'fab', 'Villach', 'AT', *VI, 'ifx_vi', wafer=300, model='IDM', chip='analog', year=2021),
 L('AT:infineon-technologies-austria-ag', 'Infineon', 'Villach SiC / GaN fab', 'fab', 'Villach', 'AT', *VI, 'ifx_ku', model='IDM', chip='analog'),
 L('MY:infineon-technologies-kulim-sdn-bhd', 'Infineon', 'Kulim 200 mm fab', 'fab', 'Kulim', 'MY', *KU, 'ifx_ku', wafer=200, model='IDM', chip='analog', year=2006),
 L('MY:infineon-technologies-kulim-sdn-bhd', 'Infineon', 'Kulim 3 SiC power fab', 'fab', 'Kulim', 'MY', *KU, 'ifx_ku', wafer=200, model='IDM', chip='analog', year=2024),
 L('MY:infineon-technologies-malaysia-sdn-bhd-m', 'Infineon', 'Melaka back-end', 'osat', 'Melaka', 'MY', 2.2500, 102.2700, 'Batu Berendam, Melaka', 'ifx_ku', model='IDM'),
]
# ---- STMicroelectronics (ST at a glance: front-end Crolles, Rousset, Tours, Agrate, Catania, Singapore; back-end Rennes, Marcianise, Bouskoura, Kirkop, Shenzhen, Calamba, Muar) ----
G['ST'] = {'name': 'STMicroelectronics', 'hq': 'CH', 'model': 'IDM', 'orgs': ['FR:stmicroelectronics-france', 'FR:exagan-stmicroelectronics', 'IT:stmicroelectronics-s-r-l-italy', 'CN:stmicroelectronics-china-shenzhen-osat-c', 'MY:stmicroelectronics-muar', 'SE:stmicroelectronics-silicon-carbide-ab', 'DE-BY:stmicroelectronics-gmbh-nemecka-centrala', 'GB:stmicroelectronics-research-development-'], 'src': S['st'], 'year': 2026,
           'nofab': ['DE-BY:stmicroelectronics-gmbh-nemecka-centrala'], 'pending': 'Ang Mo Kio (SG), Kirkop (MT), Bouskoura (MA), Calamba (PH) wait for their radars'}
CR = (45.2830, 5.8870, 'Crolles'); AG = (45.5750, 9.3550, 'Agrate Brianza'); CT = (37.4480, 15.0280, 'Catania, Zona Industriale')
NEW += [
 L('FR:stmicroelectronics-france', 'ST', 'Crolles 300 mm fab', 'fab', 'Crolles', 'FR', *CR, 'st_prog', wafer=300, model='IDM', chip='logic'),
 L('FR:stmicroelectronics-france', 'ST', 'Crolles 200 mm fab', 'fab', 'Crolles', 'FR', *CR, 'st', wafer=200, model='IDM', chip='logic'),
 L('FR:stmicroelectronics-france', 'ST', 'Rousset 200 mm fab', 'fab', 'Rousset', 'FR', 43.4790, 5.6020, 'Rousset', 'st_prog', wafer=200, model='IDM', chip='logic'),
 L('FR:stmicroelectronics-france', 'ST', 'Tours 200 mm fab', 'fab', 'Tours', 'FR', 47.3570, 0.6540, 'Tours', 'st_prog', wafer=200, model='IDM', chip='analog'),
 L('FR:stmicroelectronics-france', 'ST', 'Rennes back-end', 'osat', 'Rennes', 'FR', 48.0920, -1.6400, 'Rennes', 'st', model='IDM'),
 L('IT:stmicroelectronics-s-r-l-italy', 'ST', 'Agrate 300 mm fab (R3)', 'fab', 'Agrate Brianza', 'IT', *AG, 'st_prog', wafer=300, model='IDM', chip='analog'),
 L('IT:stmicroelectronics-s-r-l-italy', 'ST', 'Agrate 200 mm fab (MEMS)', 'fab', 'Agrate Brianza', 'IT', *AG, 'st_prog', wafer=200, model='IDM', chip='others'),
 L('IT:stmicroelectronics-s-r-l-italy', 'ST', 'Catania 150 mm SiC fab', 'fab', 'Catania', 'IT', *CT, 'st_sic', wafer=150, model='IDM', chip='others'),
 L('IT:stmicroelectronics-s-r-l-italy', 'ST', 'Catania Silicon Carbide Campus (200 mm)', 'fab', 'Catania', 'IT', *CT, 'st_sic', oecd='under construction', wafer=200, model='IDM', chip='others', year=2024),
 L('IT:stmicroelectronics-s-r-l-italy', 'ST', 'Marcianise back-end', 'osat', 'Marcianise', 'IT', 41.0330, 14.3000, 'Marcianise', 'st', model='IDM'),
 L('CN:stmicroelectronics-china-shenzhen-osat-c', 'ST', 'Shenzhen back-end', 'osat', 'Shenzhen', 'CN', 22.6400, 114.0600, 'Futian Free Trade Zone', 'st', model='IDM'),
 L('MY:stmicroelectronics-muar', 'ST', 'Muar back-end', 'osat', 'Muar', 'MY', 2.0500, 102.5700, 'Muar', 'st', model='IDM'),
]
# ---- NXP (fabs Nijmegen, Hamburg, Chandler, Austin Oak Hill; A&T Kaohsiung, Bangkok, Tianjin, Petaling Jaya) ----
G['NXP'] = {'name': 'NXP Semiconductors', 'hq': 'NL', 'model': 'IDM', 'orgs': ['NL:nxp-semiconductors-n-v', 'DE-SN:nxp-semiconductors-germany-gmbh', 'US:nxp-semiconductors-usa-inc-austin', 'TW:nxp-semiconductors-taiwan-ltd', 'CN:nxp-semiconductors-china-ltd-tianjin-osa', 'MY:nxp-semiconductors-malaysia-petaling-jay', 'DE-BY:nxp-semiconductors-germany-gmbh-pobocka', 'CZ:nxp-semiconductors-czech-republic-s-r-o'], 'src': S['nxp'], 'year': 2026,
            'nofab': ['DE-BY:nxp-semiconductors-germany-gmbh-pobocka'], 'pending': 'Bangkok A&T (TH) and SSMC / VSMC Singapore wait for their radars'}
NEW += [
 L('NL:nxp-semiconductors-n-v', 'NXP', 'Nijmegen fab', 'fab', 'Nijmegen', 'NL', 51.8430, 5.8430, 'Nijmegen', 'nxp_nl', wafer=200, model='IDM', chip='analog'),
 L('DE-SN:nxp-semiconductors-germany-gmbh', 'NXP', 'Hamburg fab', 'fab', 'Hamburg', 'DE', 53.5160, 10.2050, 'Hamburg-Lokstedt', 'nxp', wafer=200, model='IDM', chip='analog'),
 L('US:nxp-semiconductors-usa-inc-austin', 'NXP', 'Oak Hill fab Austin', 'fab', 'Austin', 'US', 30.2370, -97.8700, 'Oak Hill, Austin', 'nxp', wafer=200, model='IDM', chip='analog'),
 L('US:nxp-semiconductors-usa-inc-austin', 'NXP', 'Chandler RF GaN fab', 'fab', 'Chandler', 'US', 33.3000, -111.9000, 'Chandler, Arizona', 'nxp_gan', wafer=150, model='IDM', chip='analog', year=2020),
 L('TW:nxp-semiconductors-taiwan-ltd', 'NXP', 'Kaohsiung A&T', 'osat', 'Kaohsiung', 'TW', 22.6100, 120.3000, 'Nanzih Export Processing Zone', 'nxp', model='IDM'),
 L('CN:nxp-semiconductors-china-ltd-tianjin-osa', 'NXP', 'Tianjin A&T', 'osat', 'Tianjin', 'CN', 39.0700, 117.2000, 'Tianjin', 'nxp', model='IDM'),
 L('MY:nxp-semiconductors-malaysia-petaling-jay', 'NXP', 'Petaling Jaya A&T', 'osat', 'Petaling Jaya', 'MY', 3.1000, 101.6400, 'Petaling Jaya', 'nxp_my', model='IDM'),
 L('MY:nxp-semiconductors-malaysia-petaling-jay', 'NXP', 'Petaling Jaya A&T expansion', 'osat', 'Petaling Jaya', 'MY', 3.1000, 101.6400, 'Petaling Jaya', 'nxp_my', oecd='under construction', model='IDM', year=2026),
]
# ---- Bosch (Reutlingen 200 mm + 150 mm SiC, Dresden 300 mm, Roseville SiC; Penang test) ----
G['Bosch'] = {'name': 'Bosch', 'hq': 'DE', 'model': 'IDM', 'orgs': ['DE-SN:robert-bosch-semiconductor-manufacturing', 'DE-SN:bosch-sensortec-gmbh', 'US:robert-bosch-semiconductor-llc-roseville', 'MY:bosch-penang-semiconductor-test-centre'], 'src': S['bosch'], 'year': 2026}
RT = (48.4800, 9.2000, 'Reutlingen')
NEW += [
 L('DE-SN:robert-bosch-semiconductor-manufacturing', 'Bosch', 'Dresden 300 mm fab', 'fab', 'Dresden', 'DE', 51.1250, 13.7300, 'Dresden Klotzsche', 'bosch', wafer=300, model='IDM', chip='analog'),
 L('DE-SN:bosch-sensortec-gmbh', 'Bosch', 'Reutlingen 200 mm fab', 'fab', 'Reutlingen', 'DE', *RT, 'bosch', wafer=200, model='IDM', chip='others'),
 L('DE-SN:bosch-sensortec-gmbh', 'Bosch', 'Reutlingen 150 mm SiC fab', 'fab', 'Reutlingen', 'DE', *RT, 'bosch', wafer=150, model='IDM', chip='others'),
 L('US:robert-bosch-semiconductor-llc-roseville', 'Bosch', 'Roseville SiC fab', 'fab', 'Roseville', 'US', 38.7700, -121.2900, 'Roseville, California', 'bosch_us', oecd='under construction', wafer=200, model='IDM', chip='others', year=2026),
]
# ---- X-FAB (six fabs: Erfurt, Dresden, Itzehoe, Corbeil-Essonnes, Kuching, Lubbock) ----
G['X-FAB'] = {'name': 'X-FAB', 'hq': 'DE', 'model': 'foundry', 'orgs': ['DE-SN:x-fab-semiconductor-foundries-gmbh', 'FR:x-fab-france', 'MY:x-fab-sarawak-sdn-bhd', 'US:x-fab-texas-inc', 'BE:x-fab-silicon-foundries-se'], 'src': S['xfab'], 'year': 2026,
              'nofab': ['BE:x-fab-silicon-foundries-se']}
NEW += [
 L('DE-SN:x-fab-semiconductor-foundries-gmbh', 'X-FAB', 'Erfurt fab', 'fab', 'Erfurt', 'DE', 50.9600, 11.0700, 'Erfurt Südost', 'xfab', wafer=200, model='foundry', chip='analog'),
 L('DE-SN:x-fab-semiconductor-foundries-gmbh', 'X-FAB', 'Dresden fab (GaN-on-Si)', 'fab', 'Dresden', 'DE', 51.0600, 13.7900, 'Dresden', 'xfab', wafer=200, model='foundry', chip='analog'),
 L('DE-SN:x-fab-semiconductor-foundries-gmbh', 'X-FAB', 'Itzehoe fab (MEMS)', 'fab', 'Itzehoe', 'DE', 53.9120, 9.5170, 'Itzehoe', 'xfab', wafer=200, model='foundry', chip='others'),
 L('FR:x-fab-france', 'X-FAB', 'Corbeil-Essonnes fab', 'fab', 'Corbeil-Essonnes', 'FR', 48.6000, 2.4800, 'Corbeil-Essonnes', 'xfab', wafer=200, model='foundry', chip='analog'),
 L('MY:x-fab-sarawak-sdn-bhd', 'X-FAB', 'Kuching fab', 'fab', 'Kuching', 'MY', 1.5000, 110.3900, 'Sama Jaya Free Industrial Zone', 'xfab', wafer=200, model='foundry', chip='analog'),
 L('US:x-fab-texas-inc', 'X-FAB', 'Lubbock fab (SiC)', 'fab', 'Lubbock', 'US', 33.5600, -101.8300, 'Lubbock, Texas', 'xfab', wafer=150, model='foundry', chip='others'),
]
# ---- TSMC additions after the comparison of 8 Dec 2026 ----
NEW += [
 L('TW:taiwan-semiconductor-manufacturing-compa', 'TSMC', 'AP8 Tainan (ex-Innolux)', 'osat', 'Tainan', 'TW', 23.1008, 120.2740, 'Southern Taiwan Science Park', 'tsmc_ap8', model='foundry', year=2025),
 L('JP:jasm-japan-advanced-semiconductor-manufa', 'TSMC', 'JASM Fab 2 Kikuyo', 'fab', 'Kikuyo', 'JP', 32.8800, 130.8250, 'Kikuyo, Kumamoto', 'tsmc_jasm2', oecd='under construction', wafer=300, model='foundry', chip='logic', year=2025),
 L('US:tsmc-arizona-corporation', 'TSMC', 'Fab 21 phase 2 Phoenix', 'fab', 'Phoenix', 'US', 33.7220, -112.0760, 'TSMC Arizona campus', 'tsmc_21p2', oecd='under construction', wafer=300, node='3 nm', model='foundry', chip='logic'),
 L('US:tsmc-arizona-corporation', 'TSMC', 'Fab 21 phase 3 Phoenix', 'fab', 'Phoenix', 'US', 33.7220, -112.0760, 'TSMC Arizona campus', 'tsmc_21p3', oecd='under construction', wafer=300, node='2 nm / A16', model='foundry', chip='logic', year=2025),
]
for ln in FL['lines']:
    if ln['grp'] == 'TSMC' and ln['line'] == 'Fab 21': ln['line'] = 'Fab 21 phase 1'
    if ln['grp'] == 'TSMC' and ln['line'].startswith('Advanced packaging Chiayi'): ln['line'] = 'AP7 Chiayi'
    if ln['grp'] == 'TSMC' and ln['line'] == 'JASM Fab 1': ln['line'] = 'JASM Fab 1 Kikuyo'
FL['lines'] += NEW
FL['src'] += [[k, v] for k, v in S.items()]
FL['read'] = '2026-12-08'
json.dump(FL, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('added', len(NEW), 'lines; total', len(FL['lines']), 'groups', list(G))
