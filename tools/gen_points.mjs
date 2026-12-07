// Project the Pillar-I / Silicon Europe points (tools/data/pillar_src.json) into the Europe view (same projection as gen_eu.mjs)
import fs from 'fs';
import { geoConicConformal, geoNaturalEarth1 } from 'd3-geo';
const W = 1000, H = 760;   // frame −10..39° E / 34.8..71.5° N (North Cape), fitted by height; side margins show the clipped world
const ring = [];
for (let lon = -10; lon <= 39; lon += 1) ring.push([lon, 34.8]);
for (let lat = 34.8; lat <= 71.5; lat += 1) ring.push([39, lat]);
for (let lon = 39; lon >= -10; lon -= 1) ring.push([lon, 71.5]);
for (let lat = 71.5; lat >= 34.8; lat -= 1) ring.push([-10, lat]);
ring.push([-10, 34.8]);
const frame = { type: 'Polygon', coordinates: [ring.reverse()] };
const proj = geoConicConformal().parallels([40, 65]).rotate([-14, 0]).fitSize([W, H], frame);
const src = JSON.parse(fs.readFileSync('data/pillar_src.json'));
const sites = JSON.parse(fs.readFileSync('data/pl_sites_src.json'));
const CS = JSON.parse(fs.readFileSync('data/pillar_cs.json'));   // Czech variants of host/note strings
const out = src.points.map(p => {
  const [x, y] = proj([p.lon, p.lat]); const o = Object.assign({}, p, { x: +x.toFixed(1), y: +y.toFixed(1) });
  if (CS.host[p.host] && CS.host[p.host] !== p.host) o.hostc = CS.host[p.host]; if (p.note && CS.note[p.note] && CS.note[p.note] !== p.note) o.notec = CS.note[p.note];
  const L = p.l === 'pl' && sites.lines[p.id];
  if (L) {   // participant sites (CORDIS legal seats); off = outside the Europe frame (listed, not drawn)
    o.cordis = L.cordis; o.acronym = L.acronym;
    o.sites = L.parts.map(q => { const [sx, sy] = proj([q.lon, q.lat]); const off = sx < 0 || sx > W || sy < 0 || sy > H;   // outside the drawn Europe box
      return { n: q.n, city: q.city, a2: q.a2, role: q.role, x: +sx.toFixed(1), y: +sy.toFixed(1), off }; });
  }
  return o;
});
// Silicon Atlas critical nodes (data/atlas.json): layer 'cn', drawn on BOTH maps – x,y = Europe view (off = outside frame), wx,wy = World view
const wproj = geoNaturalEarth1().fitSize([1000, 520], { type: 'Sphere' });
const atlas = JSON.parse(fs.readFileSync('data/atlas.json'));
atlas.nodes.forEach(n => {
  const [x, y] = proj([n.lon, n.lat]); const [wx, wy] = wproj([n.lon, n.lat]);
  const off = x < 0 || x > W || y < 0 || y > H;
  const mine = atlas.arcs.filter(a => a.from === n.id || a.to === n.id);   // st: atlas | cnsc (CNSC extension) | cand (candidate from the GR datasets, 6 Dec 2026)
  const links = mine.filter(a => a.st !== 'cand').map(a => a.from === n.id ? a.to : a.from), clinks = mine.filter(a => a.st === 'cand').map(a => a.from === n.id ? a.to : a.from);
  out.push({ l: 'cn', id: 'cn-' + n.id, nid: n.id, st: n.st, n: n.n.en, nc: n.n.cs, host: n.cat.en, hostc: n.cat.cs, city: n.cityEn || n.city, cityc: n.city, a2: n.a2, lat: n.lat, lon: n.lon, x: +x.toFixed(1), y: +y.toFixed(1), wx: +wx.toFixed(1), wy: +wy.toFixed(1), off, share: n.share, choke: n.choke.en, chokec: n.choke.cs, inN: n.inN, outN: n.outN, inC: n.inC || 0, outC: n.outC || 0, lead: n.lead, util: n.util, eu: n.eu, links: [...new Set(links)], clinks: [...new Set(clinks)].filter(i => !links.includes(i)), u: atlas.url });
});
src.layers.cn = { en: 'Critical nodes of the global value chain (Silicon Atlas + candidates from the radars)', cs: 'Kritické uzly globálního řetězce (Silicon Atlas + kandidáti z radarů)', de: 'Kritische Knoten der globalen Wertschöpfungskette (Silicon Atlas + Kandidaten aus den Radaren)', src: atlas.src, world: true, counts: atlas.counts };
// IPCEI participants (data/ipcei.json, public lists only): layer 'ipcei', Europe view, optional (off by default); one marker per city with the organisations listed in the tooltip
const ipcei = JSON.parse(fs.readFileSync('data/ipcei.json'));
const PSHORT = { ME: 'ME 2018', MECT: 'ME/CT 2023', AST: 'AST' };
const cities = new Map();
ipcei.participants.forEach(p => {
  const key = p.a2 + ':' + p.city; if (!cities.has(key)) { const [x, y] = proj([p.lon, p.lat]); cities.set(key, { l: 'ipcei', id: 'ip-' + p.a2.toLowerCase() + '-' + p.city.toLowerCase().replace(/[^a-z0-9]+/g, '-'), city: p.city, a2: p.a2, lat: p.lat, lon: p.lon, x: +x.toFixed(1), y: +y.toFixed(1), off: x < 0 || x > W || y < 0 || y > H, members: [] }); }
  const c = cities.get(key); const progs = ['ME', 'MECT', 'AST'].filter(k => p.p.some(q => q.p === k));
  c.members.push({ oid: p.id, n: p.n, approx: !!p.approx, note: p.note || null, tags: progs.map(k => PSHORT[k]), progs: p.p });
});
cities.forEach(c => { c.count = c.members.length; c.n = c.city; c.host = [...new Set(c.members.flatMap(m => m.tags))].join(' · '); out.push(c); });
src.layers.ipcei = { en: 'IPCEI participants (ME 2018 · ME/CT 2023 · AST planned) – public lists (optional)', cs: 'Účastníci IPCEI (ME 2018 · ME/CT 2023 · AST v přípravě) – veřejné seznamy (volitelné)', de: 'IPCEI-Teilnehmer (ME 2018 · ME/KT 2023 · AST geplant) – öffentliche Listen (optional)', src: ipcei.src[1][1], world: false, optional: true };
// Capacities of the public radars (data/capacities_src.json from make_capacities.py): layer 'cap', optional, both views;
// one record per facility – the map merges them per zoom into one diamond per place (template.html, capGroups)
const caps = JSON.parse(fs.readFileSync('data/capacities_src.json'));
caps.items.forEach(c => {
  const [x, y] = proj([c.lon, c.lat]); const [wx, wy] = wproj([c.lon, c.lat]);
  out.push(Object.assign({ l: 'cap' }, c, { x: +x.toFixed(1), y: +y.toFixed(1), wx: +wx.toFixed(1), wy: +wy.toFixed(1), off: x < 0 || x > W || y < 0 || y > H }));
});
src.layers.cap = Object.assign({}, caps.layer, { src: caps.src, world: true, optional: true, read: caps.read, stats: caps.stats });
fs.writeFileSync('data/points.json', JSON.stringify({ read: src.read, layers: src.layers, sitesSrc: sites.src, sitesNote: sites.note, sitesRead: sites.read, points: out }));
console.log('sites', out.filter(p => p.sites).map(p => p.id + ':' + p.sites.length + (p.sites.some(s => s.off) ? '(' + p.sites.filter(s => s.off).length + ' off)' : '')).join(' '));
const c = {}; out.forEach(p => c[p.l] = (c[p.l] || 0) + 1);
console.log('points', out.length, c, out.filter(p => p.x < 0 || p.x > W || p.y < 0 || p.y > H).map(p => p.id));
