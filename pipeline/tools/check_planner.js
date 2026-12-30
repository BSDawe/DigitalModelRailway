// node tools/check_planner.js [N]: the journey planner's router against viz_data.json. N random pairs of places (default 300): every journey must be rideable as the timetables stand
// (runs that day, calls in order, time enough to change), and none may arrive later than a plain search, written another way, says is possible. Run after changing planner/router.js.
const fs = require('fs'), path = require('path'); process.chdir(path.join(__dirname, '..'));
const R = require(path.resolve('planner/router.js')), rows = fs.readFileSync('page_template.html', 'utf8').split('\n');
const take = (n, end) => { let i = rows.findIndex(l => l.startsWith('const ' + n + ' =')), o = []; do o.push(rows[i]); while (end && !end.test(rows[i++])); return o.join('\n'); };
const env = new Function(take('WKDY') + '\n' + take('MAIN_ALL') + '\n' + take('shortName') + '\n' + take('SERVICES', /\] *};/) + '\nreturn { SERVICES, shortName };')();
const net = R.buildNetwork(JSON.parse(fs.readFileSync('viz_data.json')), env), { DAY, WEEK } = R, N = +process.argv[2] || 300, CH = 600;
const D = ['mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun'], runs = (t, d) => t.d0 !== undefined ? d === t.d0 : (d = ((d % 7) + 7) % 7, /^W_[01]{7}$/.test(t.svc) ? t.svc[2 + d] === '1' : env.SERVICES[D[d]].includes(t.svc));
let seed = 1948; const rnd = n => (seed = (seed * 1103515245 + 12345) % 2147483648) % n;
const used = net.st.filter(s => s.calls && s.lon != null), at = net.st.map(() => []); for (const a of net.trips) a.stops.forEach((c, k) => { if (k < a.stops.length - 1) at[c.s].push([a, k]); });
const byId = new Map(net.trips.map(a => [a.t.id, a])); const later = new Map(); for (const a of net.trips) if (a.t.prev) later.set(a.t.prev, [...(later.get(a.t.prev) || []), a]);
// the plain search: label-setting by arrival time, station by station; through trains count as a change with no time needed
function plain(from, to, t0, cap) {
  const best = new Map([[from, t0]]), heap = [[t0, from, 1]], done = new Set(), got = new Map(); const push = x => { heap.push(x); let i = heap.length - 1; while (i) { const p = (i - 1) >> 1; if (heap[p][0] <= heap[i][0]) break; [heap[p], heap[i]] = [heap[i], heap[p]]; i = p; } };
  const pop = () => { const r = heap[0], l = heap.pop(); if (heap.length) { heap[0] = l; let i = 0; for (;;) { let c = 2 * i + 1; if (c >= heap.length) break; if (c + 1 < heap.length && heap[c + 1][0] < heap[c][0]) c++; if (heap[c][0] >= heap[i][0]) break; [heap[c], heap[i]] = [heap[i], heap[c]]; i = c; } } return r; };
  let ans = Infinity; const ride = (a, k, day) => { const key = a.i + '@' + day; if ((got.get(key) ?? 1e9) <= k) return; got.set(key, k); const o = day * DAY;
    for (let m = k + 1; m < a.stops.length; m++) { const c = a.stops[m], arr = c.arr + o; if (c.s === to && arr < ans) ans = arr; for (const f of net.foot[c.s]) { if (f.to === to) ans = Math.min(ans, arr + f.t); if (arr + f.t < (best.get(f.to) ?? 1e18)) { best.set(f.to, arr + f.t); push([arr + f.t, f.to]); } } if (arr + CH < (best.get(c.s) ?? 1e18)) { best.set(c.s, arr + CH); push([arr + CH, c.s]); } }
    const z = a.stops[a.stops.length - 1]; if (a.t.next) for (const b of new Set([byId.get(a.t.next), ...(later.get(a.t.id) || [])])) if (b && a.t.d0 === undefined && b.t.d0 === undefined && b.stops[0].s === z.s) { const g = (((b.stops[0].dep - z.arr) % DAY) + DAY) % DAY, nd = day + Math.round((z.arr + g - b.stops[0].dep) / DAY); if (g < 6 * 3600 && runs(b.t, nd)) ride(b, 0, nd); } };
  for (const f of net.foot[from]) { best.set(f.to, t0 + f.t); push([t0 + f.t, f.to]); }
  while (heap.length) { const [t, s] = pop(); if (t > ans || t > cap) break; if (done.has(s)) continue; done.add(s);
    for (const [a, k] of at[s]) { const dep = a.stops[k].dep; for (let d = Math.ceil((t - dep) / DAY), n = 0; n < 7; d++, n++) if (runs(a.t, d)) { ride(a, k, d); break; } if (a.t.d0 !== undefined && a.t.d0 * DAY + dep >= t) ride(a, k, a.t.d0); } }
  return ans;
}
let bad = 0, none = 0, found = 0, ms = 0, worst = 0; const say = (...x) => { if (bad++ < 12) console.log('!!', ...x); };
for (let n = 0; n < N; n++) {
  const near = n % 3 === 0, a = used[rnd(used.length)]; let b = used[rnd(used.length)]; if (near) for (let i = 0; i < 400 && R.KM(a, b) > 300; i++) b = used[rnd(used.length)]; if (a === b) continue;
  const t = rnd(7) * DAY + rnd(288) * 300, T = Date.now(), js = R.plan(net, { ids: [a.i] }, { ids: [b.i] }, t, 'dep', { maxTrains: 12, count: 1, all: true }), took = Date.now() - T, w = `${a.gid} - ${b.gid} at ${t}`; ms += took; worst = Math.max(worst, took);
  const p = plain(a.i, b.i, t, t + 14 * DAY); if (!js.length) { none++; if (p < t + 13 * DAY) say('missed', w, (p - t) / 3600); continue; } found++;
  const first = Math.min(...js.map(j => j.arr)); if (first > p) say('later than possible', w, (first - p) / 60, 'min'); if (first < p && first <= t + 14 * DAY) say('earlier than the plain search', w, (p - first) / 60, 'min');
  for (const j of js) { let here = a.i, when = t - CH;
    j.legs.forEach((l, i) => { const x = R.legInfo(net, l), c = x.calls; if (l.link) { if (l.link.from !== here) say('link', w); here = l.link.to; when += l.link.t + (i ? 0 : CH); } else when += CH;
      if (c[0].s !== here || c[0].dep < when) say('cannot board', w, i); for (const q of x.parts) if (!runs(q.trip.t, q.day)) say('does not run', w, q.trip.t.id, q.day); for (let m = 1; m < c.length; m++) if (c[m].arr < c[m - 1].dep) say('runs back', w);
      here = c[c.length - 1].s; when = x.arr; }); if ((j.end ? j.end.to : here) !== b.i) say('ends elsewhere', w); }
}
for (let n = 0; n < 40; n++) {                                           // how far one can get: the arrivals against the plain search's
  const a = used[rnd(used.length)], b = used[rnd(used.length)], t = rnd(7) * DAY + rnd(288) * 300; if (a === b) continue; const e = t + 4 * DAY, p = plain(a.i, b.i, t, e), q = R.reach(net, [a.i], t, 4 * DAY).arr[b.i];
  if (Math.min(p, e) !== Math.min(q, e)) say('how far differs', a.gid, b.gid, t, (q - p) / 60, 'min');
}
console.log(`planner: ${found} journeys found, ${none} pairs without one, ${bad} problems; ${Math.round(ms / N)} ms a search, ${worst} at most`); process.exit(bad ? 1 : 0);
