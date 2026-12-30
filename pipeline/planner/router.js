// The trip planner's router: the best journeys between two places over every train and steamer on the map. No page code here, so that it can be tested in
// node (tools/check_planner.js). It reads the map's own data (viz_data.json's shape, as site_loader.js puts it together) and nothing else.
//
// Times are seconds on the Pacific clock from midnight at the start of Monday 5 July 1948. The week's trains repeat before and after the week; a dated
// sailing (d0) runs once, on its date.
//
// Method: a connection scan (every hop from one call to the next, in order of departure), kept apart by the number of trains used, so that a slower journey
// with fewer changes is found beside the fastest. Forwards for the earliest arrival, then backwards for the latest departure that still makes it.
const DAY = 86400, WEEK = 7 * DAY, INF = 1e15, OFF = 3;               // OFF: weeks a trip may have begun before the week being scanned, for the state arrays

const KM = (a, b) => Math.hypot((a.lon - b.lon) * Math.cos((a.lat + b.lat) * Math.PI / 360), a.lat - b.lat) * 111.19;

function buildNetwork(DATA, env) {
  const { SERVICES, shortName } = env, DAYS = ['mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun'];
  const runs = (svc, d) => { d = ((d % 7) + 7) % 7; return /^W_[01]{7}$/.test(svc) ? svc[2 + d] === '1' : SERVICES[DAYS[d]].includes(svc); };
  const st = [], by = new Map();
  const station = (key, s) => {
    let i = by.get(key); if (i !== undefined) return i;
    i = st.length; by.set(key, i);
    st.push({ i, gid: key, raw: s.name, name: shortName(s.name), city: shortName(s.city || s.name), cityRaw: s.city || s.name, lon: s.lon, lat: s.lat, calls: 0, lines: new Set(), water: false, zone: null });
    return i;
  };
  const lines = [{ key: 'main', label: 'Chilliwack Line', kind: 'e', route: DATA.route, idx: DATA.stations.map(s => station(s.id, s)), stations: DATA.stations, trips: [...DATA.trips] }];
  for (const [svc, byDir] of Object.entries(DATA.cp.deps)) for (const [dir, deps] of Object.entries(byDir)) for (const d of deps)   // the Central Park Line: a pattern and its departures
    lines[0].trips.push({ id: `${svc}-${dir}-${d}`, svc, dir: +dir, label: 'Central Park Line', cpl: true, stops: DATA.cp.pattern[dir].map(([s, a, b, tp]) => [s, d + a, d + b, tp]) });
  for (const L of [{ key: 'bl', kind: 'b', label: 'Burnaby Lake Line', ...DATA.bl }, ...DATA.lines])
    lines.push({ ...L, idx: L.stations.map((s, i) => station(s.shared || s.gid || L.key + ':' + i, s)) });

  // trips, with the places a train runs through without stopping left out
  const trips = [], tid = new Map();
  for (const L of lines) for (const t of L.trips || []) {
    const stops = t.stops.filter(r => r[3] !== 2).map(r => ({ s: L.idx[r[0]], arr: r[1], dep: r[2], est: r[3] === 0, d: L.stations[r[0]].chain }));
    if (stops.length < 2) continue;
    tid.set(t.id, trips.length); trips.push({ i: trips.length, L, t, stops, water: !!L.water });
    for (const c of stops) { const s = st[c.s]; s.calls++; s.lines.add(L.label); if (L.water) s.water = true; else s.rail = true; }
  }
  for (const s of st) s.zone = zoneOf(s.lon, s.lat);

  // instances: one train on one day, with the pieces it runs on as (next) joined to it, so that staying aboard is not a change
  const later = new Map();                                // the pieces that point back to a train: one for each set of days (the Cotton Blossom south of Hamlet)
  for (const b of trips) if (b.t.prev) { if (!later.has(b.t.prev)) later.set(b.t.prev, []); later.get(b.t.prev).push(b.i); }
  const nextOf = trips.map(a => a.t.d0 !== undefined ? [] : [...new Set([tid.get(a.t.next), ...(a.t.next ? later.get(a.t.id) || [] : [])])].filter(j => j !== undefined).map(j => {
    const b = trips[j], z = a.stops[a.stops.length - 1], y = b.stops[0], gap = (((y.dep - z.arr) % DAY) + DAY) % DAY;
    return z.s === y.s && gap < 6 * 3600 && b.t.d0 === undefined ? { j, shift: Math.round((z.arr + gap - y.dep) / DAY) } : null;
  }).filter(Boolean));
  const into = new Set(nextOf.flat().map(n => n.j)), covered = new Set();
  const cs = [], ca = [], cd = [], ct = [], ck = [], start = [], dated = [], sea = [];
  const add = (a, day) => {
    start.push(cs.length); dated.push(a.t.d0 !== undefined ? 1 : 0); sea.push(a.water ? 1 : 0);
    for (let n = 0, d = day; n < 9; n++) {
      covered.add(a.i * 8 + (((d % 7) + 7) % 7)); const o = d * DAY;
      a.stops.forEach((c, k) => {
        if (n && !k) { const e = cs.length - 1; cd[e] = Math.max(ca[e], o + c.dep); ct[e] = a.i; ck[e] = 0; return; }   // the joining station: one call, leaving as the new piece
        cs.push(c.s); ca.push(o + c.arr); cd.push(o + c.dep); ct.push(a.i); ck.push(k);
      });
      const nx = nextOf[a.i].find(n => runs(trips[n.j].t.svc, d + n.shift)); if (!nx) break;
      a = trips[nx.j]; d += nx.shift;
    }
  };
  for (const pass of [0, 1]) for (const a of trips) {
    if (a.t.d0 !== undefined) { if (!pass) add(a, a.t.d0); continue; }
    if (into.has(a.i) !== !!pass) continue;
    for (let d = 0; d < 7; d++) if (runs(a.t.svc, d) && !covered.has(a.i * 8 + d)) add(a, d);
  }
  const N = cs.length, nI = start.length; start.push(N);
  const net = { st, by, lines, trips, N, nI, start: Int32Array.from(start), dated: Uint8Array.from(dated), sea: Uint8Array.from(sea), cs: Int32Array.from(cs), ca: Float64Array.from(ca), cd: Float64Array.from(cd), ct: Int32Array.from(ct), ck: Int32Array.from(ck) };
  net.ci = new Int32Array(N); for (let i = 0; i < nI; i++) net.ci.fill(i, start[i], start[i + 1]);
  // the hops in order of departure within the week (wk: the week the departure falls in)
  net.wk = new Int8Array(N); let m = 0; const key = new Float64Array(N);
  for (let i = 0; i < nI; i++) for (let j = start[i]; j < start[i + 1] - 1; j++) { const w = Math.floor(cd[j] / WEEK); net.wk[j] = w; key[m++] = (cd[j] - w * WEEK) * 16777216 + j; }
  const srt = key.subarray(0, m).sort(); net.ord = new Int32Array(m); net.dm = new Float64Array(m);
  for (let i = 0; i < m; i++) { const d = Math.floor(srt[i] / 16777216); net.dm[i] = d; net.ord[i] = srt[i] - d * 16777216; }
  links(net); cities(net);
  return net;
}

// The standard time of a place (hours after Pacific), by the zones the railways kept in 1948: each boundary is a line of [latitude, longitude] from south to north,
// through the division points where the timetables change. Approximate near the boundaries. The map itself has one clock (its zone is the reader's choice).
const ZONE_LINES = {
  mountain: [[27, -114.7], [32.6, -114.7], [35, -114.6], [36, -114.4], [38.5, -114.2], [40.3, -114.1], [40.5, -112.15], [41.5, -112.15], [41.7, -114.1], [42, -117.2], [44.6, -117.4], [45.4, -116.5], [46.6, -115.6], [47.2, -115.9], [47.45, -114.95], [48.2, -116], [49, -115.95], [49.05, -114.75], [49.7, -114.72], [50.5, -115.6], [51.35, -116.55], [52.9, -118.2], [53.5, -119.6], [54.8, -120.6], [59, -121]],
  central: [[18, -104.9], [31, -105], [32, -106.3], [32.05, -103.1], [36.9, -103], [37.2, -100.1], [38.9, -99.7], [39.3, -101.75], [40.2, -100.7], [41.1, -100.85], [42.5, -99.8], [44.4, -100.45], [45.6, -100.5], [46.8, -100.95], [48.2, -101.4], [48.95, -101.5], [49, -102.65], [50.4, -102.62], [50.9, -101.95], [51.2, -102.2], [51.35, -105.4], [52.3, -105.15], [52.45, -102.5], [53.5, -103.4], [54, -103], [59, -102]],
  eastern: [[23.6, -85.3], [29.7, -85.1], [30.7, -85], [32.9, -85.2], [34.9, -85.6], [36, -84.95], [37, -84.3], [38.6, -84.2], [38.95, -84.83], [41.7, -84.81], [41.77, -87.2], [45.72, -86], [45.95, -84.3], [46.49, -84.35], [46.7, -85], [47.5, -86.2], [48, -89.7], [49, -89.7], [55, -89.7]],
  atlantic: [[40, -66.8], [44.6, -66.95], [45.2, -67.3], [45.6, -67.6], [47.05, -67.8], [47.1, -68.35], [47.35, -69.05], [47.95, -67.4], [48, -66.85], [48.08, -66.2], [48.1, -63.9], [52, -63.9], [60, -64.5]],
};
const beyond = (L, lat, lon) => { if (lat <= L[0][0]) return lon > L[0][1]; for (let i = 1; i < L.length; i++) if (lat <= L[i][0]) { const [a, x] = L[i - 1], [b, y] = L[i]; return lon > x + (y - x) * (lat - a) / (b - a); } return lon > L[L.length - 1][1]; };
function zoneOf(lon, lat) {
  if (lon == null) return 0;
  if (lon < -141) return -2;                                          // Alaska beyond the Panhandle, and Hawaii
  if (lat < 19 && lon > -68) return 4;                                // Puerto Rico
  if (lat < 18) return lon < -83 ? 2 : 3;                             // Central America; Panama
  if (lat < 23.6 && lon > -85) return 3;                              // Cuba
  if (lat > 59) return lon > -64 ? 4.5 : lon > -110 ? 2 : 0;          // the Yukon and the White Pass
  if (lon > -59.6 && lat > 46.4) return 4.5;                          // Newfoundland
  const Z = ZONE_LINES; return beyond(Z.atlantic, lat, lon) ? 4 : beyond(Z.eastern, lat, lon) ? 3 : beyond(Z.central, lat, lon) ? 2 : beyond(Z.mountain, lat, lon) ? 1 : 0;
}

// From one station to another across town: on foot up to a kilometre, by streetcar or taxi up to six in the same city. The times are estimates.
const CROSS = [['NDM_SUCHIATE_CHP', 'IRCA_AYUTLA_GT', 60]];           // border crossings between two railways' stations, minutes with the formalities, an estimate (Brendan, 28 Dec 2026: over the Suchiate, Mexico - Guatemala)
function links(net) {
  const { st } = net, C = 0.06, grid = new Map(), used = st.filter(s => s.calls && s.lon != null); net.foot = st.map(() => []);
  for (const s of used) { const k = Math.floor(s.lon / C) + ',' + Math.floor(s.lat / C); (grid.get(k) || grid.set(k, []).get(k)).push(s); }
  for (const s of used) { const x = Math.floor(s.lon / C), y = Math.floor(s.lat / C);
    for (let a = x - 2; a <= x + 2; a++) for (let b = y - 1; b <= y + 1; b++) for (const q of grid.get(a + ',' + b) || []) {
      if (q === s) continue; const km = KM(s, q), same = q.city === s.city;
      if (km <= 0.5 || (same && km <= 1)) net.foot[s.i].push({ to: q.i, t: Math.ceil(5 + km * 1.25 / 0.075) * 60, km, how: 'walk' });
      else if (same && km <= 6) net.foot[s.i].push({ to: q.i, t: Math.ceil(12 + km * 1.3 / 0.25) * 60, km, how: 'town' });
    } }
  for (const [a, b, min] of CROSS) { const s = used.find(x => x.gid === a), q = used.find(x => x.gid === b); if (!s || !q) continue; const km = KM(s, q);
    for (const [x, y] of [[s, q], [q, s]]) if (!net.foot[x.i].some(f => f.to === y.i)) net.foot[x.i].push({ to: y.i, t: min * 60, km, how: 'border' }); }
}

// "Chicago" means its downtown terminals, not every station with Chicago in its name (Brendan, 27 Dec 2026). A terminal: a quarter of its trains start or end there. In a city that has one, a station is left out
// when nearly all its trains call at a more central one as well (Back Bay, 125th Street, 67th Street), or when it is more than 5.5 km from the busiest terminal (landings excepted). Only in the cities listed: elsewhere
// the end of the line may be the far end of town (Ocean City).
const CITIES = new Set(['Chicago', 'New York', 'Brooklyn', 'Newark', 'Philadelphia', 'Boston', 'Baltimore', 'Pittsburgh', 'Buffalo', 'Cleveland', 'Detroit', 'Cincinnati', 'Indianapolis', 'Louisville', 'Milwaukee', 'Minneapolis', 'St. Paul', 'Duluth', 'St. Louis',
  'Kansas City', 'Omaha', 'Denver', 'Atlanta', 'Birmingham', 'Memphis', 'Nashville', 'New Orleans', 'Houston', 'Dallas', 'Richmond', 'Norfolk', 'Los Angeles', 'San Francisco', 'Seattle', 'Vancouver', 'Montreal', 'Toronto']);
// Stops that count as the city as well, though no train ends there: the 'L' stations on the Loop, for the North Shore Line (Brendan, 28 Dec 2026). One gets on or off at the first that serves, not at the end of the line
const ALSO = new Set(['CNSM_ADAMS_WABASH', 'CNSM_MADISON_WABASH', 'CNSM_RANDOLPH_WABASH', 'CNSM_CLARK_LAKE', 'CNSM_RANDOLPH_WELLS', 'CNSM_MADISON_WELLS', 'CNSM_QUINCY_WELLS', 'CNSM_LASALLE_VB', 'CNSM_DEARBORN_STATE_VB']);
function downtown(net, g) {
  if (!CITIES.has(g[0].city)) return g;
  const { cs, ci, start } = net; if (!net.runs) { net.runs = net.st.map(() => new Set()); net.ends = new Int32Array(net.st.length);
    for (let c = 0; c + 1 < start.length; c++) { for (let j = start[c]; j < start[c + 1]; j++) net.runs[cs[j]].add(c); if (start[c + 1] > start[c]) { net.ends[cs[start[c]]]++; net.ends[cs[start[c + 1] - 1]]++; } } }
  const n = s => net.runs[s.i].size, share = s => net.ends[s.i] / Math.max(1, n(s)), land = g.filter(s => !s.water), term = land.filter(s => share(s) >= 0.25 && net.ends[s.i] >= 8).sort((a, b) => net.ends[b.i] - net.ends[a.i]);
  if (!term.length) return g;
  const lead = term[0], keep = [];
  for (const s of [...g].sort((a, b) => share(b) - share(a) || b.calls - a.calls)) {
    if (s === lead) { keep.push(s); continue; } if (!s.water && KM(s, lead) > 5.5) continue;
    let own = 0; for (const c of net.runs[s.i]) if (!keep.some(t => net.ends[t.i] >= 8 && net.runs[t.i].has(c))) own++;
    if (own >= Math.max(1, 0.1 * n(s)) || (term.includes(s) && own)) keep.push(s);
  }
  for (const s of g) if (ALSO.has(s.gid) && !keep.includes(s)) keep.push(s);
  return keep.sort((a, b) => (a === lead ? -1 : b === lead ? 1 : 0) || b.calls - a.calls);
}

// Cities with several stations: one place to choose, "Chicago (any station)"
function cities(net) {
  const byName = new Map(); for (const s of net.st) if (s.calls && s.lon != null) (byName.get(s.city) || byName.set(s.city, []).get(s.city)).push(s);
  net.city = new Map();
  for (const [name, all] of byName) {
    const left = new Set(all);
    while (left.size) { const g = [left.values().next().value]; left.delete(g[0]);
      for (let i = 0; i < g.length; i++) for (const q of left) if (KM(g[i], q) < 12) { g.push(q); left.delete(q); }
      if (g.length < 2) continue;
      g.sort((a, b) => b.calls - a.calls); const all = g.map(s => s.i), main = downtown(net, g);
      const c = { name, raw: g.map(s => s.cityRaw).find(n => n !== name) || name, ids: main.map(s => s.i), all, calls: g.reduce((n, s) => n + s.calls, 0), lead: main[0], lines: new Set(main.flatMap(s => [...s.lines])) };
      for (const s of g) net.city.set(s.i, c); }
  }
}

// ---------------------------------------------------------------- the search
const lower = (a, x) => { let lo = 0, hi = a.length; while (lo < hi) { const m = (lo + hi) >> 1; if (a[m] < x) lo = m + 1; else hi = m; } return lo; };
const SPAN = 12;                                                      // weeks of state: trips begun up to OFF weeks before, scans of up to two weeks and a bit

function scratch(net, K) {
  if (net.scr && net.scr.K === K) { net.scr.ik.fill(99); net.scr.lab.forEach(a => a.fill(net.scr.v)); return net.scr; }
  const n = net.nI * SPAN; return net.scr = { K, ik: new Uint8Array(n).fill(99), ip: new Int32Array(n), lab: Array.from({ length: K + 1 }, () => new Float64Array(net.st.length)), v: 0 };
}

/** earliest arrival at any of `to` for 1..K trains, leaving any of `from` at or after t0: [{k, arr}], each earlier than the ones with fewer trains */
function earliest(net, from, to, t0, o) {
  const { ord, dm, wk, ci, cs, ca, dated, sea, foot } = net, K = o.K, S = scratch(net, K), { ik, lab } = S, w0 = Math.floor(t0 / WEEK);
  for (const a of lab) a.fill(INF);
  for (const s of from) { lab[0][s] = t0; if (!o.exact) for (const f of foot[s]) if (t0 + f.t < lab[0][f.to]) lab[0][f.to] = t0 + f.t; }
  const best = new Float64Array(K + 1).fill(INF); let top = INF;
  for (let w = w0; w <= w0 + 2; w++) {
    const W = w * WEEK;
    for (let i = w === w0 ? lower(dm, t0 - W) : 0; i < ord.length; i++) {
      const dep = W + dm[i]; if (dep > top) { w = 1e9; break; }
      const j = ord[i], inst = ci[j], iw = w - wk[j]; if ((dated[inst] && iw !== 0) || (o.noSea && sea[inst])) continue;
      const q = inst * SPAN + iw - w0 + OFF; let k = ik[q];
      for (let r = 1, a = cs[j]; r < k && r <= K; r++) if (lab[r - 1][a] <= dep) { ik[q] = k = r; break; }
      if (k > K) continue;
      const b = cs[j + 1], arr = ca[j + 1] + iw * WEEK;
      if (to.has(b) && arr + to.get(b) < best[k]) { best[k] = arr + to.get(b); const m = Math.min(...best); top = m + Math.min(DAY, Math.max(3 * 3600, (m - t0) * 0.5)); }
      const rd = arr + o.change; if (rd < lab[k][b]) { lab[k][b] = rd; for (const f of foot[b]) if (arr + f.t < lab[k][f.to]) lab[k][f.to] = arr + f.t; }
    }
  }
  const out = []; let m = INF; for (let k = 1; k <= K; k++) if (best[k] < m) { m = best[k]; if (m <= top) out.push({ k, arr: m }); }
  return out;
}

/** how far one can get: the earliest arrival at every station within `span` seconds of t0 (arr, INF where there is none), and every hop that can be ridden in that time, at its earliest: [track line, chain at one end, chain at the other, leaving, arriving] */
function reach(net, from, t0, span, opt = {}) {
  const { ord, dm, wk, ci, cs, ca, ct, ck, dated, sea, foot, trips } = net, change = (opt.change ?? 10) * 60, w0 = Math.floor(t0 / WEEK), end = t0 + span, n = net.st.length;
  const arr = new Float64Array(n).fill(INF), ready = new Float64Array(n).fill(INF), on = new Uint8Array(net.nI * SPAN);
  if (!net.off) { net.off = new Int32Array(trips.length + 1); trips.forEach((a, i) => net.off[i + 1] = net.off[i] + a.stops.length); net.lines.forEach((L, i) => L.n = i); }
  const h0 = new Float64Array(net.off[trips.length]), h1 = new Float64Array(h0.length).fill(INF);
  for (const s of from) { arr[s] = ready[s] = t0; } for (const s of from) for (const f of foot[s]) if (t0 + f.t < arr[f.to]) arr[f.to] = ready[f.to] = t0 + f.t;
  for (let w = w0; w * WEEK <= end; w++) {
    const W = w * WEEK;
    for (let i = w === w0 ? lower(dm, t0 - W) : 0; i < ord.length; i++) {
      const dep = W + dm[i]; if (dep > end) break;
      const j = ord[i], inst = ci[j], iw = w - wk[j]; if ((dated[inst] && iw !== 0) || (opt.noSea && sea[inst])) continue;
      const q = inst * SPAN + iw - w0 + OFF; if (!on[q]) { if (ready[cs[j]] > dep) continue; on[q] = 1; }
      const b = cs[j + 1], at = ca[j + 1] + iw * WEEK, h = net.off[ct[j]] + ck[j]; if (at < h1[h]) { h1[h] = at; h0[h] = dep; }
      if (at < arr[b]) arr[b] = at; if (at + change < ready[b]) { ready[b] = at + change; for (const f of foot[b]) { if (at + f.t < arr[f.to]) arr[f.to] = at + f.t; if (at + f.t < ready[f.to]) ready[f.to] = at + f.t; } }
    }
  }
  const best = new Map();                                             // one hop for each stretch of a line between two calls, the first to ride it
  trips.forEach((a, i) => { for (let k = 0, h = net.off[i]; k + 1 < a.stops.length; k++, h++) { if (h1[h] === INF) continue; const x = a.stops[k].d, y = a.stops[k + 1].d, key = a.L.n * 1e10 + Math.round(Math.min(x, y) / 60) * 1e5 + Math.round(Math.max(x, y) / 60), o = best.get(key); if (!o || h1[h] < o[4]) best.set(key, [a.L, x, y, h0[h], h1[h]]); } });
  return { t0, span, arr, hops: [...best.values()] };
}

/** the journey of at most K trains that leaves latest and still arrives by tEnd, not leaving before t0 */
function latest(net, from, to, tEnd, t0, K, o) {
  const { ord, dm, wk, ci, cs, ca, dated, sea, foot } = net, S = scratch(net, o.K), { ik, ip, lab } = S, w1 = Math.floor(tEnd / WEEK), wLast = Math.floor(t0 / WEEK);
  for (const a of lab) a.fill(-INF);
  const src = new Set(from), pred = new Map();                         // pred: how to go on from a station with r trains left
  const fromFoot = new Map(); for (const s of from) if (!o.exact) for (const f of foot[s]) if (!src.has(f.to) && (!fromFoot.has(f.to) || fromFoot.get(f.to).t > f.t)) fromFoot.set(f.to, { t: f.t, s, f });
  let bestDep = -INF, found = null;
  for (let w = w1; w >= wLast; w--) {
    const W = w * WEEK;
    for (let i = (w === w1 ? lower(dm, tEnd - W + 1) : ord.length) - 1; i >= 0; i--) {
      const dep = W + dm[i]; if (dep < t0 || dep <= bestDep) { w = -1e9; break; }
      const j = ord[i], inst = ci[j], iw = w - wk[j]; if ((dated[inst] && iw !== 0) || (o.noSea && sea[inst])) continue;
      const q = inst * SPAN + iw - w1 + SPAN - 4, b = cs[j + 1], arr = ca[j + 1] + iw * WEEK; let k = ik[q];
      if (k > 1 && to.has(b) && arr + to.get(b) <= tEnd) { ik[q] = k = 1; ip[q] = j + 1; }
      else for (let r = 2; r < k && r <= K; r++) if (arr <= lab[r - 1][b]) { ik[q] = k = r; ip[q] = j + 1; break; }
      if (k > K) continue;
      const a = cs[j], leg = { board: j, alight: ip[q], iw, k };
      if (src.has(a)) { if (dep > bestDep) { bestDep = dep; found = { leg, walk: null }; } }
      else if (fromFoot.has(a) && dep - fromFoot.get(a).t >= t0 && dep - fromFoot.get(a).t > bestDep) { bestDep = dep - fromFoot.get(a).t; found = { leg, walk: fromFoot.get(a) }; }
      if (dep - o.change > lab[k][a]) { lab[k][a] = dep - o.change; pred.set(k * 1e6 + a, { leg }); }
      for (const f of foot[a]) if (dep - f.t > lab[k][f.to]) { lab[k][f.to] = dep - f.t; pred.set(k * 1e6 + f.to, { leg, f, at: a }); }
    }
  }
  if (!found) return null;
  const legs = []; let g = found.leg, link = found.walk && { from: found.walk.s, to: cs[g.board], t: found.walk.t, how: found.walk.f.how, km: found.walk.f.km };
  for (;;) {
    legs.push({ board: g.board, alight: g.alight, iw: g.iw, link }); if (g.k === 1) break;
    const p = pred.get((g.k - 1) * 1e6 + cs[g.alight]); link = p.f ? { from: cs[g.alight], to: p.at, t: p.f.t, how: p.f.how, km: p.f.km } : null; g = p.leg;
  }
  return legs;
}

const depOf = (net, l) => net.cd[l.board] + l.iw * WEEK, arrOf = (net, l) => net.ca[l.alight] + l.iw * WEEK;

/** a journey as found, tidied: changes made at the busiest station the two trains share, and in a city of several stations the ride taken from the terminal */
function tidy(net, legs, from, to, t0, tEnd, o) {
  const { cs, ca, cd, ci, start, st } = net, src = new Set(from);
  for (let n = 0; n + 1 < legs.length; n++) {
    const a = legs[n], b = legs[n + 1]; if (b.link) continue;
    const at = new Map(); for (let j = b.board, e = start[ci[j]]; j >= e; j--) if (!at.has(cs[j])) at.set(cs[j], j);          // b's calls at or before where it is boarded ...
    for (let j = b.board + 1; j < b.alight; j++) if (!at.has(cs[j])) at.set(cs[j], j);
    let best = null;
    for (let j = a.board + 1; j < start[ci[a.board] + 1]; j++) { const q = at.get(cs[j]); if (q === undefined || cd[q] + b.iw * WEEK < ca[j] + a.iw * WEEK + o.change) continue;
      if (!best || st[cs[j]].calls > st[cs[best.j]].calls * 1.2) best = { j, q }; }
    if (best) { a.alight = best.j; b.board = best.q; }
  }
  const f = legs[0], z = legs[legs.length - 1];
  // the ride is taken from, and to, the last terminal on the train's way, past the city's other stations (Van Buren Street between Central Station and Randolph Street)
  if (src.size > 1 && !f.link && !ALSO.has(st[cs[f.board]].gid)) { const c = net.city.get(cs[f.board]); for (let j = f.board - 1; j >= start[ci[f.board]] && (src.has(cs[j]) || (c && net.city.get(cs[j]) === c)) && cd[j] + f.iw * WEEK >= t0; j--) if (src.has(cs[j])) f.board = j; }
  if (to.size > 1 && !ALSO.has(st[cs[z.alight]].gid)) { const c = net.city.get(cs[z.alight]); for (let j = z.alight + 1; j < start[ci[z.board] + 1] && (to.get(cs[j]) === 0 || (c && net.city.get(cs[j]) === c)) && ca[j] + z.iw * WEEK <= tEnd; j++) if (to.get(cs[j]) === 0) z.alight = j; }
  return legs;
}

const EXTRA = 6;
/** place: {ids: [station index]}; mode 'dep' (leave at or after t) or 'arr' (arrive at or before t); returns journeys, soonest first */
function* planSteps(net, A, B, t, mode, opt = {}) {
  const o = { K: opt.maxTrains || 7, change: (opt.change ?? 10) * 60, noSea: !!opt.noSea, exact: false }, want = opt.count || 4;
  const from = A.ids, to = new Map(); for (const s of B.ids) { for (const f of net.foot[s]) if (!to.has(f.to) || to.get(f.to) > f.t) to.set(f.to, f.t); } for (const s of B.ids) to.set(s, 0);
  if (from.some(s => B.ids.includes(s))) return;
  const out = [], seen = new Set();
  // dropped: a journey when another with no more trains leaves later and arrives as soon, or so nearly that the wait is not worth it; and the same trains a week on
  const good = () => { const d0 = Math.min(...out.map(j => j.dep)), d1 = Math.max(...out.map(j => j.dep));
    if (opt.all) return out;                                            // (tools/check_planner.js)
    return out.filter(a => (mode === 'arr' ? a.dep > d1 - WEEK : a.dep < d0 + WEEK) && !out.some(b => b !== a && b.legs.length <= a.legs.length && b.dep >= a.dep && b.dep - a.dep >= 4 * (b.arr - a.arr) && (b.dep > a.dep || b.arr < a.arr || b.legs.length < a.legs.length)))
      .sort((a, b) => a.dep - b.dep || a.arr - b.arr); };
  const finish = (legs, lo, hi) => {
    const raw = [depOf(net, legs[0]), arrOf(net, legs[legs.length - 1])];   // before tidying: the search goes on from here, or it would find the same train again at its next stop in the city
    tidy(net, legs, from, to, lo, hi, o); const z = legs[legs.length - 1], e = net.cs[z.alight], w = to.get(e);
    const J = { legs, dep: depOf(net, legs[0]) - (legs[0].link ? legs[0].link.t : 0), arr: arrOf(net, z) + w, end: null, raw };
    if (w) { const f = net.foot[e].filter(x => B.ids.includes(x.to)).sort((a, b) => a.t - b.t)[0]; J.end = { from: e, to: f.to, t: f.t, how: f.how, km: f.km }; }
    const id = legs.map(l => l.board + ':' + l.alight + ':' + l.iw).join('|'); if (seen.has(id)) return null; seen.add(id); return J;
  };
  let at = t;
  for (let n = 0; n < want + 3 && out.length < want; n++) {
    let lo = at;
    if (mode === 'arr') { const l = latest(net, from, to, at, at - 14 * DAY, o.K, o); if (!l) break; lo = depOf(net, l[0]) - (l[0].link ? l[0].link.t : 0); }
    const set = earliest(net, from, to, lo, o); if (!set.length) break;
    let first = INF;
    for (const { k, arr } of set) {
      if (mode === 'arr' && arr > at) continue;
      const legs = latest(net, from, to, arr, lo, k, o); if (!legs) continue;
      const J = finish(legs, lo, mode === 'arr' ? at : arr + 3 * 3600); if (!J) continue; out.push(J); first = Math.min(first, J.raw[0]);
    }
    yield good();
    if (first === INF) { at = mode === 'arr' ? lo - 60 : lo + 1800; continue; }
    if (mode === 'arr' ? Math.min(...out.map(j => j.dep)) < Math.max(...out.map(j => j.dep)) - WEEK : first > Math.min(...out.map(j => j.dep)) + WEEK) break;
    at = mode === 'arr' ? Math.min(...out.map(j => j.raw[1])) - 60 : first + 60;
  }
  // The through trains among them that a quicker or later one beats (Brendan, 30 Dec 2026: the Sunbeam, Houston 4.45 - Dallas 9.10 p.m., beside a Rocket at 5.00 that is in at 9.00): shown as well, when they take no more
  // than half as long again as the quickest; the EXTRA quickest of them
  if (opt.all || !out.length) return;
  const shown = good(), id = l => net.ci[l.board] + ':' + l.iw, have = new Set(shown.filter(j => j.legs.length === 1).map(j => id(j.legs[0]))), ends = new Set(B.ids), quick = Math.min(...shown.map(j => j.arr - j.dep)), more = [];
  const w0 = mode === 'arr' ? Math.min(...shown.map(j => j.dep)) : t, w1 = mode === 'arr' ? t : Math.max(...shown.map(j => j.dep)), { cs, ca, cd, ci, start } = net; seen.clear();
  if (!net.at) { net.at = net.st.map(() => []); for (let j = 0; j < net.N; j++) net.at[cs[j]].push(j); }
  for (const s of from) for (const j of net.at[s]) {
    const c = ci[j]; if (o.noSea && net.sea[c]) continue; let k = j + 1; while (k < start[c + 1] && !ends.has(cs[k])) k++; if (k >= start[c + 1] || ca[k] - cd[j] > quick * 1.5) continue;
    for (let iw = net.dated[c] ? 0 : Math.ceil((w0 - cd[j]) / WEEK); cd[j] + iw * WEEK <= w1; iw++) {
      const l = { board: j, alight: k, iw }; if (cd[j] + iw * WEEK >= w0 && (mode !== 'arr' || ca[k] + iw * WEEK <= t) && !have.has(id(l))) { have.add(id(l)); const J = finish([l], w0, mode === 'arr' ? t : ca[k] + iw * WEEK + 3 * 3600); if (J && J.arr - J.dep <= quick * 1.5) more.push(J); }
      if (net.dated[c]) break;
    }
  }
  if (more.length) yield [...shown, ...more.sort((x, y) => (x.arr - x.dep) - (y.arr - y.dep)).slice(0, EXTRA)].sort((x, y) => x.dep - y.dep || x.arr - y.arr);
}
/** all the steps at once (the page takes them one by one, to show the first journeys while the later ones are looked for) */
function plan(...a) { let r = []; for (const x of planSteps(...a)) r = x; return r; }

/** a leg in full: the calls, with absolute times, and the pieces (trips) ridden, each with its line and stretch of track */
function legInfo(net, l) {
  const calls = [], parts = [], o = l.iw * WEEK;
  for (let j = l.board; j <= l.alight; j++) calls.push({ s: net.cs[j], arr: net.ca[j] + o, dep: net.cd[j] + o, est: net.trips[net.ct[j]].stops[net.ck[j]].est });
  for (let j = l.board; j < l.alight; j++) {
    const a = net.trips[net.ct[j]], c = a.stops[net.ck[j]], e = a.stops[net.ck[j] + 1], p = parts[parts.length - 1];
    if (p && p.trip === a) p.d.push(e.d); else parts.push({ trip: a, d: [c.d, e.d], day: Math.round((net.cd[j] + o - c.dep) / DAY) });
  }
  return { calls, parts, dep: calls[0].dep, arr: calls[calls.length - 1].arr };
}
if (typeof module !== 'undefined') module.exports = { buildNetwork, reach, plan, planSteps, legInfo, zoneOf, DAY, WEEK, KM };
