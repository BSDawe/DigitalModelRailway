// The planner's page: the form, the journeys and the map. The data are the map's own files (data/manifest.json and what it names), fetched each time the page opens.
const $ = id => document.getElementById(id), esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
const css = n => getComputedStyle(document.documentElement).getPropertyValue('--' + n).trim();
let net = null, places = [], A = null, B = null, res = [], cur = 0, run = 0, far = null, SPAN_H = 72;   // far: how far one can get from A (no B chosen), as reach() gives it

// ---------------------------------------------------------------- times
const DAYN = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], DAYK = ['mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun'], DATE0 = Date.UTC(1948, 6, 5);
const zoneAt = s => $('tz').value === '' ? net.st[s].zone : +$('tz').value;
const local = (t, s) => t + zoneAt(s) * 3600, dayOf = x => Math.floor(x / DAY);
const clock = (t, s) => { const x = Math.round((((local(t, s) % DAY) + DAY) % DAY) / 60) % 1440, h = Math.floor(x / 60); return `<span${h >= 12 ? ' class="pm"' : ''}>${h % 12 || 12}.${String(x % 60).padStart(2, '0')}<sub>${h >= 12 ? 'pm' : 'am'}</sub></span>`; };
const date = (t, s, long) => { const d = dayOf(local(t, s)), q = new Date(DATE0 + d * DAY * 1000); return `${DAYN[((d % 7) + 7) % 7]} ${q.getUTCDate()}${long ? ' ' + ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August'][q.getUTCMonth()] : ''}`; };
const dur = s => { const m = Math.round(s / 60), d = Math.floor(m / 1440), h = Math.floor(m % 1440 / 60); return [d && `${d} d`, h && `${h} h`, !d && m % 60 && `${m % 60} min`].filter(Boolean).join(' ').replace(/(\d) /g, '$1\u00a0') || '0 min'; };

// ---------------------------------------------------------------- names
const trainName = p => { const { t, L, water } = p.trip;                // as the map heads its trains
  if (water) return (t.num !== 'Train' && t.num) || t.vessel || 'Steamer';
  if (t.cpl) return 'Car'; if (L.key === 'main') return t.svc === 'DAILY' ? 'No. ' + t.id : t.label;
  if (!L.mainline) return 'Car'; return /^[A-Z]\.[A-Z]\./.test(t.num || '') || /^(Mixed|Train|Car)$/.test(t.num || '') ? t.num : 'No. ' + (t.num || t.id); };
const railway = p => p.trip.t.cpl ? 'Central Park Line' : p.trip.water && p.trip.t.name ? p.trip.t.name : p.trip.L.label;
const colour = p => { const { L, water } = p.trip; return water ? BOAT_COLOR[L.livery] || 'cp' : L.mainline ? L.livery || (L.kind === 'd' ? 'sps' : KIND_COLOR[L.kind]) : KIND_COLOR[L.kind] || 'bcer'; };

// where a place is: "Vancouver, B.C. (GN)", "King Street Station, Seattle, Wash." The states come from data/states.json, worked out from the stations' positions (planner/states.py).
let STATES = {};
const fullName = s => inState(s.raw, s.state, STATES[s.state]), cityName = s => inState(s.city, s.state, STATES[s.state]);
function setStates(t) { STATES = t.names; for (const L of net.lines) { let i = 0; for (const [ab, n] of t.lines[L.key] || []) for (let k = 0; k < n; k++, i++) { const s = net.st[L.idx[i]]; if (s && !s.state) s.state = ab; } } }
// a train's destination may be beyond the map: a tag of its own first, else the state of the nearest place of that name
function destName(trip) {
  const z = net.st[trip.stops[trip.stops.length - 1].s], to = trip.t.to && String(trip.t.to).replace(/\s*\([^)]*\)/g, '').trim(); if (!to) return cityName(z); if (shortName(to) !== to) return to;
  let q = null, bd = 1e9; for (const s of net.byCity.get(to) || []) { const d = KM(s, z); if (d < bd) { bd = d; q = s; } } return q ? cityName(q) : to;
}

// ---------------------------------------------------------------- choosing places
const norm = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/['’.]/g, '').replace(/[^a-z0-9]+/g, ' ').replace(/\bsaint\b/g, 'st').trim();
function makePlaces() {
  const list = L => { const a = [...L]; return a.slice(0, 3).join(', ') + (a.length > 3 ? ` and ${a.length - 3} more` : ''); };
  const words = (show, list) => ' ' + norm(show + ' ' + list.map(a => STATES[a] || '').join(' '));   // "Portland, Ore." is found by "portland oregon" too
  for (const c of new Set(net.city.values())) { const by = new Map(); for (const i of c.ids) { const s = net.st[i]; if (s.state) by.set(s.state, (by.get(s.state) || 0) + s.calls); }
    const all = [...by].sort((a, b) => b[1] - a[1]).map(x => x[0]), show = all.length ? inState(c.name, all[0], STATES[all[0]]) + all.slice(1).map(a => ' / ' + a).join('') : c.raw;       // Niagara Falls, Ont. / N.Y.
    places.push({ id: '~' + c.lead.gid, ids: c.ids, label: show, show, sub: c.ids.length === 1 ? net.st[c.ids[0]].name : c.ids.length < c.all.length ? `Any of ${c.ids.length} downtown stations` : `Any of ${c.ids.length} stations`, n: norm(show), words: words(show, all), calls: c.calls * 3, city: true }); }
  for (const s of net.st) if (s.calls && s.lon != null) { const show = fullName(s); places.push({ id: s.gid, ids: [s.i], label: show, show, sub: list(s.lines), n: norm(show), words: words(show, [s.state]), calls: s.calls, city: false }); }
  // two places of one name in one state are told apart by the busiest place near them
  const same = new Map(); for (const p of places) (same.get(p.n) || same.set(p.n, []).get(p.n)).push(p);
  const big = [...new Set(net.city.values())].filter(c => c.calls > 120).map(c => ({ city: c.name, lon: c.lead.lon, lat: c.lead.lat, calls: c.calls }));
  for (const g of same.values()) { const far = g.some(p => KM(net.st[p.ids[0]], net.st[g[0].ids[0]]) > 30); if (!far) continue;
    for (const p of g) { const s = net.st[p.ids[0]]; let q = null, bd = 1e9; for (const b of big) { const km = KM(s, b); if (b.city === s.city || km < 8) continue; const d = km / b.calls ** 0.1; if (d < bd) { bd = d; q = b; } } if (q) p.sub = `Near ${q.city} · ${p.sub}`; } }
  window.__byId = new Map(places.map(p => [p.id, p]));
}
function search(q) {
  const n = norm(q); if (!n) return []; const w = n.split(' '), hit = [];
  for (const p of places) { if (!w.every(x => p.words.includes(' ' + x))) continue; hit.push([p.n === n || p.n.startsWith(n + ' ') ? 0 : p.n.startsWith(n) ? 1 : 2, -p.calls, p]); }
  return hit.sort((a, b) => a[0] - b[0] || a[1] - b[1]).slice(0, 12).map(h => h[2]);
}
function setEnd(which, p, go = true) { if (which === 'from') A = p; else B = p; $(which).value = p ? p.label : ''; if (go) query(); }
for (const which of ['from', 'to']) {
  const inp = $(which), box = inp.parentNode.querySelector('.found'); let hits = [], on = 0;
  const draw = () => { box.hidden = !inp.value.trim() || !net; inp.setAttribute('aria-expanded', !box.hidden);
    box.innerHTML = hits.length ? hits.map((p, i) => `<button type="button" tabindex="-1" data-i="${i}" class="${i === on ? 'on' : ''}">${esc(p.show)}<small>${esc(p.sub)}</small></button>`).join('') : '<div class="none">No station by that name on the map.</div>'; };
  const close = () => { box.hidden = true; inp.setAttribute('aria-expanded', false); }, take = p => { close(); setEnd(which, p); inp.blur(); };
  inp.oninput = () => { hits = search(inp.value); on = 0; draw(); };
  inp.onfocus = () => inp.select();
  inp.onkeydown = e => { if (box.hidden) return; if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { on = (on + (e.key === 'ArrowDown' ? 1 : -1) + hits.length) % (hits.length || 1); draw(); box.querySelector('.on')?.scrollIntoView({ block: 'nearest' }); e.preventDefault(); } else if (e.key === 'Enter') { e.preventDefault(); if (hits[on]) take(hits[on]); } else if (e.key === 'Escape') close(); };
  box.onpointerdown = e => e.preventDefault();
  box.onclick = e => { const b = e.target.closest('button'); if (b) take(hits[+b.dataset.i]); };
  inp.onblur = () => { close(); if (which === 'to' && B && !inp.value.trim()) return setEnd('to', null); const p = which === 'from' ? A : B; inp.value = p ? p.label : inp.value; };
}
$('swap').onclick = () => { const a = A; setEnd('from', B, false); setEnd('to', a, false); query(); };
$('f').onsubmit = e => { e.preventDefault(); query(); };
for (const id of ['mode', 'day', 'time', 'change', 'sea']) $(id).onchange = () => query();
$('tz').onchange = () => query();

// ---------------------------------------------------------------- the search, in steps, so that the first journeys show while the later ones are looked for
let extra = 0;
function query(more = false) {
  if (!net) return; $('pick').hidden = true; if (A && !B && $('mode').value === 'dep' && $('time').value) { save(); return howFar(); } far = null; save(); $('hint').textContent = HINT;
  if (!A || !B) { res = []; $('out').innerHTML = `<p class="msg">${A && !B ? 'Choose where to arrive by that time. (To see how far you can get, set “Leave after”.)' : B ? 'Choose where to start.' : 'Choose where to start and where to go: type a name, or tap a station on the map. With only a start, the map shows how far you can get.'}</p>`; dirty(); return; }
  if (!$('time').value) return;
  const me = ++run; if (!more) { extra = 0; cur = -1; res = []; $('out').innerHTML = '<p class="msg">Looking through the timetables…</p>'; }
  if (A.ids.some(s => B.ids.includes(s))) { $('out').innerHTML = '<p class="msg">Both ends are the same place. Choose another.</p>'; dirty(); return; }
  const mode = $('mode').value, [h, m] = $('time').value.split(':').map(Number), t = +$('day').value * DAY + h * 3600 + m * 60 - zoneAt((mode === 'dep' ? A : B).ids[0]) * 3600;
  const steps = planSteps(net, A, B, t, mode, { change: +$('change').value, noSea: !$('sea').checked, count: 4 + extra });
  const step = () => { if (me !== run) return; const x = steps.next(); if (x.value) { const keep = res[cur]; res = x.value.map(dress); const same = keep && res.findIndex(j => j.id === keep.id); if (!(same >= 0)) cur = best(); else cur = same; show(!x.done); if (!keep) fit(); }
    if (x.done) { if (!res.length) none(); else show(false); } else setTimeout(step, 0); };
  setTimeout(step, 20);
}
// ---------------------------------------------------------------- how far one can get from A (Brendan, 28 December 2026): the track coloured by the earliest time it can be reached
const HINT = 'Tap a station to start or end there', SPANS = [1, 1.5, 2, 3, 4, 5, 6, 8, 10, 12, 15, 18, 21, 24, 30, 36, 42, 48, 60, 72, 84, 96, 120, 144, 168];   // the slider's stops: small steps for short times, large for long ones
const NICE = [5, 10, 15, 20, 30, 40, 45, 60, 75, 90, 120, 150, 180, 240, 300, 360, 480, 600, 720, 840, 960, 1200, 1440, 1680, 1920, 2160, 2400, 2880, 3360, 3840, 4320, 4800, 5760, 7200];
const LONG = [360, 480, 720, 1440, 2880, 4320, 5760, 7200];           // beyond three days, whole days or parts of one
const bands = h => { const T = h * 60; return [...[1 / 12, 1 / 6, 1 / 3, 2 / 3].map(f => (h > 72 ? LONG : NICE).reduce((a, b) => Math.abs(Math.log(b / (T * f))) < Math.abs(Math.log(a / (T * f))) ? b : a)), T].map(m => m * 60); };   // five bands, stretched to the time chosen: each twice as long as the one before
const amount = s => { const m = Math.round(s / 60), h = m / 60, q = x => { const w = Math.floor(x), f = Math.round((x - w) * 4); return (w || !f ? w : '') + ['', '¼', '½', '¾'][f % 4]; }; return m < 60 ? `${m} minutes` : h >= 48 && (h * 4) % 24 === 0 ? `${q(h / 24)} days` : m % 15 === 0 ? `${q(h)} ${h > 1 ? 'hours' : 'hour'}` : `${Math.floor(h)} h ${m % 60} min`; };
const range = (a, b) => { const x = amount(a).split(' '), y = amount(b).split(' '), u = w => w.replace(/s$/, ''); return x.length === 2 && y.length === 2 && u(x[1]) === u(y[1]) ? `${x[0]} to ${y.join(' ')}` : `${amount(a)} to ${amount(b)}`; };
function howFar() {
  res = []; cur = -1; const me = ++run, [h, m] = $('time').value.split(':').map(Number), t = +$('day').value * DAY + h * 3600 + m * 60 - zoneAt(A.ids[0]) * 3600, had = far; $('hint').textContent = 'Tap a station for the journey there';
  if (!had) $('out').innerHTML = '<p class="msg">Working out how far you can get…</p>';
  setTimeout(() => { if (me !== run) return; const span = SPAN_H <= 72 ? 72 : 168; far = { ...reach(net, A.ids, t, span * 3600, { change: +$('change').value, noSea: !$('sea').checked }), from: A };
    $('out').innerHTML = `<div class="reach"><h2>How far from ${esc(A.show)}?</h2><p class="when">Leaving after ${clock(t, A.ids[0])} on ${date(t, A.ids[0], true)}</p><div class="span"><label for="span">Within</label><output id="spano" for="span"></output></div>
      <input type="range" id="span" min="0" max="${SPANS.length - 1}" step="1" value="${SPANS.indexOf(SPAN_H)}"><div class="ends2"><span>1 hour</span><span>1 week</span></div><ul id="bands"></ul><p id="many"></p><p class="msg">Times include waiting for the first train and at each change. Only the railways and boats on the map count; some are still to come.</p></div>`;
    $('span').oninput = e => { SPAN_H = SPANS[+e.target.value]; legend(); if (SPAN_H * 3600 > far.span) return query(); base = null; dirty(false); clearTimeout(settle); settle = setTimeout(save, 300); };
    legend(); dirty(); if (!had || had.from !== A) fitReach(); }, had ? 0 : 20);
}
function legend() {
  const b = far.bands = bands(SPAN_H), o = $('spano'); if (!o) return; o.textContent = amount(SPAN_H * 3600); $('span').setAttribute('aria-valuetext', o.textContent);
  $('bands').innerHTML = b.map((x, i) => `<li><i style="background:var(--r${i + 1})"></i>${i ? range(b[i - 1], x) : 'Up to ' + amount(x)}</li>`).join('') + '<li class="no"><i style="background:var(--siding)"></i>Not reached in that time</li>';
  let n = 0; for (const s of net.st) if (s.calls && s.lon != null && far.arr[s.i] - far.t0 <= SPAN_H * 3600) n++; $('many').innerHTML = `<b>${n.toLocaleString('en')}</b> of the map’s ${net.st.filter(s => s.calls && s.lon != null).length.toLocaleString('en')} stations and landings`;
}
const bandOf = t => { const b = far.bands; for (let i = 0; i < b.length; i++) if (t <= b[i]) return i; return -1; };
function fitReach() { const X = [], Y = []; for (const s of net.st) if (s.calls && s.x !== undefined && far.arr[s.i] - far.t0 <= SPAN_H * 3600) { X.push(s.x); Y.push(s.y); } if (!X.length) return; X.sort((a, b) => a - b); Y.sort((a, b) => a - b); const q = (A, f) => A[Math.floor((A.length - 1) * f)]; fitBox(q(X, .004), q(Y, .004), q(X, .996), q(Y, .996)); }
function drawReach(b, k, box) {
  const P5 = far.bands.map(() => new Path2D()), end = far.bands[4], t0 = far.t0, tol = .9 / k;
  for (const [L, a, z, dep, arr] of far.hops) {
    const s = dep - t0, e = arr - t0; if (s >= end) continue; const T = L.track; if (T.x1 < box[0] || T.x0 > box[2] || T.y1 < box[1] || T.y0 > box[3]) continue;
    const { p, d } = T, lo = Math.min(a, z), hi = Math.max(a, z), back = a > z, len = hi - lo || 1; let i = 0, j = d.length - 1; while (i < j) { const m = (i + j) >> 1; if (d[m] <= lo) i = m + 1; else j = m; }
    const at = v => { let n = Math.max(1, i); while (n < d.length - 1 && d[n] < v) n++; const f = Math.max(0, Math.min(1, (v - d[n - 1]) / ((d[n] - d[n - 1]) || 1))); return [p[2 * n - 2] + f * (p[2 * n] - p[2 * n - 2]), p[2 * n - 1] + f * (p[2 * n + 1] - p[2 * n - 1])]; };
    let cb = -2, x, y, px = 0, py = 0; const put = (v, x, y, must) => { const f = (v - lo) / len, c = bandOf(s + (e - s) * (back ? 1 - f : f)); if (c !== cb) { if (cb >= 0) P5[cb].lineTo(x, y); if (c >= 0) P5[c].moveTo(x, y); cb = c; } else if (c < 0 || (!must && Math.abs(x - px) + Math.abs(y - py) < tol)) return; else P5[c].lineTo(x, y); px = x; py = y; };
    [x, y] = at(lo); put(lo, x, y, true); for (let n = i; n < d.length && d[n] < hi; n++) put(d[n], p[2 * n], p[2 * n + 1], false); [x, y] = at(hi); put(hi, x, y, true);
  }
  const wide = k < 0.0006; b.lineCap = 'round'; b.lineJoin = 'round'; for (let i = 4; i >= 0; i--) { b.strokeStyle = css('r' + (i + 1)); b.lineWidth = (wide ? 1.6 + (4 - i) * .25 : 2.6 + (4 - i) * .35) / k; b.stroke(P5[i]); } b.lineCap = 'butt';
}
const BIG = ['New York', 'Chicago', 'Los Angeles', 'Montreal', 'Toronto', 'San Francisco', 'New Orleans', 'Vancouver', 'Seattle', 'Winnipeg', 'Denver', 'St. Louis', 'Boston', 'Washington', 'Atlanta', 'Miami', 'Dallas', 'Houston', 'Kansas City', 'St. Paul', 'Halifax', 'Salt Lake City', 'Mexico City', 'Havana', 'Philadelphia', 'Detroit', 'Cleveland', 'Pittsburgh', 'Buffalo', 'Cincinnati', 'Portland', 'Spokane', 'El Paso', 'Omaha', 'Memphis', 'Calgary', 'Edmonton', 'Regina', 'Saskatoon', 'Quebec', 'Ottawa', 'Milwaukee', 'Indianapolis', 'Louisville', 'Nashville', 'Birmingham', 'Jacksonville', 'Tampa', 'Richmond', 'Norfolk', 'Baltimore', 'Duluth', 'Billings', 'Butte', 'Phoenix', 'Tucson', 'San Diego', 'Oklahoma City', 'San Antonio', 'Little Rock', 'Des Moines', 'Albuquerque', 'Cheyenne', 'Fargo', 'Saint John', 'Port Arthur', 'Prince Rupert', "St. John's", 'Charlotte', 'Savannah', 'Mobile', 'Columbus', 'Toledo', 'Albany', 'Syracuse', 'Rochester', 'Sacramento', 'Reno', 'Boise', 'Hamilton', 'London'];
const bigAt = new Map(BIG.map((n, i) => [n, i])), rank = c => c.calls > 12 ? bigAt.get(c.name) ?? 999 : 999;   // the large cities are named first; then the busiest
function reachNames(b, k) {                                             // the cities reached, the busiest first, spread out
  const taken = [], end = far.bands[4], C = [...new Set(net.city.values())].filter(c => c.lead.x !== undefined && far.arr[c.lead.i] - far.t0 <= end).sort((a, c) => rank(a) - rank(c) || c.calls - a.calls), pad = 26; let n = 0;
  const own = net.st[A.ids[0]], put = (s, name, big) => { const x = sx(s.x), y = sy(s.y); if (x < 4 || y < 10 || x > W - 40 || y > H - 10) return; b.font = `700 ${big ? 17 : 13.5}px ${css('display')}`; const w = b.measureText(name).width, r = [x - 6, y - 9, x + 12 + w, y + 9];
    if (taken.some(t => r[0] < t[2] + pad && r[2] > t[0] - pad && r[1] < t[3] + pad && r[3] > t[1] - pad)) return; taken.push(r); n++; b.beginPath(); b.arc(x, y, big ? 6 : 3.6, 0, 7); b.fillStyle = css('panel'); b.fill(); b.strokeStyle = css('text'); b.lineWidth = big ? 2.6 : 1.8; b.stroke(); label(b, name, x + 9, y, css('ink')); };
  b.textBaseline = 'middle'; const c0 = net.city.get(own.i); put(c0 ? c0.lead : own, c0 && A.city ? c0.name : own.city, true); for (const c of C) { if (n > 45) break; if (c !== c0) put(c.lead, c.name, false); }
}

const best = () => $('mode').value === 'arr' ? res.length - 1 : res.reduce((b, j, i) => j.arr < res[b].arr ? i : b, 0);
function dress(J) { if (J.info) return J; J.info = J.legs.map(l => legInfo(net, l)); J.id = J.legs.map(l => l.board + ',' + l.alight + ',' + l.iw).join(); return J; }
function none() {
  const sea = !$('sea').checked; $('out').innerHTML = `<p class="msg"><b>No journey found within two weeks.</b> ${sea ? 'Steamships are turned off in the options; one may be needed here. ' : ''}The two places may not be joined by the lines on the map, or the only link may be a steamer that sailed on another date.</p>`; dirty(); }

const placeName = s => esc(fullName(net.st[s])), START = j => j.legs[0].link ? j.legs[0].link.from : j.info[0].calls[0].s, END = j => { const c = j.info[j.info.length - 1].calls; return j.end ? j.end.to : c[c.length - 1].s; };
function linkRow(k) { return `<div class="leg w"><div class="t"></div><div class="rail"></div><div class="body">${k.how === 'walk' ? 'Walk' : k.how === 'border' ? 'Cross the border' : 'Cross town'} to ${placeName(k.to)}, ${(k.km * 0.6214).toFixed(1)} miles, allow ${Math.round(k.t / 60)} minutes</div></div>`; }
function mapLink(p, dep, s) {                                          // the train on the map at the moment it is boarded: the map's day runs from 3 a.m. Pacific
  const dd = Math.floor((dep - 3 * 3600) / DAY), k = dd - p.day, T = dep - dd * DAY, dated = p.trip.t.d0 !== undefined; if (k < -1 || (dated && (dd < 0 || dd > 6))) return '';
  const id = p.trip.t.id + (k < 0 ? '^' : '~'.repeat(k)), q = net.st[s], m = Math.floor(T / 60);
  return `<a href="./#at=${q.lon.toFixed(4)},${q.lat.toFixed(4)},60&day=${DAYK[((dd % 7) + 7) % 7]}&time=${String(Math.floor(m / 60)).padStart(2, '0')}${String(m % 60).padStart(2, '0')}&zone=${zoneAt(s)}&train=${encodeURIComponent(id)}&follow=1">Watch it on the map</a>`;
}
function legHTML(i) {
  const c = i.calls, a = c[0], z = c[c.length - 1], p = i.parts[0], e = i.parts[i.parts.length - 1], col = `style="--c:var(--${colour(p)})"`;
  const names = []; for (const q of i.parts) { const n = trainName(q) + '|' + railway(q); if (!names.some(x => x.n === n)) names.push({ n, q }); }
  const own = p.trip.t.name && !p.trip.water ? p.trip.t.name : '', mid = c.slice(1, -1);
  const est = x => x.est ? ' <small>est.</small>' : '', note = names.slice(1).map(x => `${esc(trainName(x.q))}, ${esc(railway(x.q))}`).join('; ');
  return `<div class="leg a" ${col}><div class="t">${clock(a.dep, a.s)}${est(a)}<small>${date(a.dep, a.s)}</small></div><div class="rail"></div><div><div class="p">${placeName(a.s)}</div>
      <div class="body"><span class="badge" data-c="${colour(p)}">${esc(trainName(p))}</span>${own ? `<b>${esc(own)}</b>` : ''}<div class="r">${esc(railway(p))}, to ${esc(destName(e.trip))} · ${dur(i.arr - i.dep)}</div>
      ${note ? `<div class="r">Through as ${note}</div>` : ''}
      ${mid.length ? `<details><summary>${mid.length} ${mid.length === 1 ? 'stop' : 'stops'} on the way</summary><ol>${mid.map(x => `<li><span>${placeName(x.s)}</span><span>${clock(x.dep, x.s)}${est(x)}</span></li>`).join('')}</ol></details>` : ''}
      ${mapLink(p, a.dep, a.s)}</div></div></div>
    <div class="leg z" ${col}><div class="t">${clock(z.arr, z.s)}${est(z)}<small>${date(z.arr, z.s)}</small></div><div class="rail"></div><div class="p">${placeName(z.s)}</div></div>`;
}
// Segregated travel (Brendan, 26 December 2026): the fourteen states whose law made railways seat Black and white passengers apart in July 1948. West Virginia, Missouri, Kansas, New Mexico, Delaware
// and the District of Columbia had no such law for railways. Maryland's (steam railways; repealed from 1 June 1951) had been held by its courts to reach only journeys within the state;
// it is marked for every train through the state all the same (Brendan), and the note says so.
const JIM_CROW = new Set(['Ala.', 'Ark.', 'Fla.', 'Ga.', 'Ky.', 'La.', 'Miss.', 'N.C.', 'Okla.', 'S.C.', 'Tenn.', 'Tex.', 'Va.']);
function segregated(j) {                                               // the states of that kind a journey goes through by rail, in order; every station on the way counts, called at or not
  if (j.seg) return j.seg; const out = new Set();
  for (const x of j.info) for (const p of x.parts) { const { L, water } = p.trip; if (water) continue; const lo = Math.min(...p.d) - 1, hi = Math.max(...p.d) + 1, back = p.d[0] > p.d[p.d.length - 1], here = [];
    L.stations.forEach((s, i) => { const ab = net.st[L.idx[i]].state; if (s.chain >= lo && s.chain <= hi && (JIM_CROW.has(ab) || (ab === 'Md.' && L.mainline && !['Z', 'HF'].includes(L.kind)))) here.push([s.chain, ab]); });
    here.sort((a, b) => back ? b[0] - a[0] : a[0] - b[0]).forEach(h => out.add(STATES[h[1]] || h[1])); }
  return j.seg = [...out];
}
const segNote = S => `<p class="seg note"><b>Segregated rail travel.</b> In ${S.length > 1 ? S.slice(0, -1).join(', ') + ' and ' + S[S.length - 1] : S[0]}, state law in 1948 required railways to keep Black and white passengers in separate cars or compartments.${S.some(s => s !== 'Maryland') ? ' Southern railways did the same on interstate trains under their own rules.' : ''}${S.includes('Maryland') ? ' Maryland’s courts had limited its law to journeys within the state.' : ''}</p>`;
function show(busy) {
  const quick = Math.min(...res.map(j => j.arr - j.dep)), few = Math.min(...res.map(j => j.legs.length)), soon = Math.min(...res.map(j => j.arr));
  $('out').innerHTML = `<button type="button" class="more back" id="back">How far can you get from ${esc(A.show)}?</button>` + res.map((j, i) => {
    const s = START(j), e = END(j), n = j.legs.length - 1, tag = [res.length > 1 && j.arr === soon && $('mode').value === 'dep' && 'First to arrive', res.length > 1 && j.arr - j.dep === quick && res.some(x => x.arr - x.dep > quick) && 'Quickest', res.length > 1 && j.legs.length === few && res.some(x => x.legs.length > few) && 'Fewest changes'].filter(Boolean);
    let bar = '', at = j.dep; for (const x of j.info) { if (x.dep > at) bar += `<i class="gap" style="flex:${x.dep - at}"></i>`; bar += `<i style="flex:${x.arr - x.dep};background:var(--${colour(x.parts[0])})"></i>`; at = x.arr; } if (j.arr > at) bar += `<i class="gap" style="flex:${j.arr - at}"></i>`;
    let h = `<div class="trip"><button type="button" data-j="${i}" aria-expanded="${i === cur}"><span class="times"><span>${clock(j.dep, s)} <small>${date(j.dep, s)}</small></span><span>– ${clock(j.arr, e)} <small>${date(j.arr, e)}</small></span></span><span class="bar">${bar}</span><span class="sum"><b>${dur(j.arr - j.dep)}</b>, ${n ? n + (n > 1 ? ' changes' : ' change') : 'no change'}${tag.length ? ' · ' + tag.join(', ') : ''}${segregated(j).length ? ' · <span class="seg">Segregated rail travel</span>' : ''}</span></button>`;
    if (i === cur) { h += '<div class="legs">'; if (segregated(j).length) h += segNote(segregated(j)); j.info.forEach((x, k) => { const L = j.legs[k].link; if (L) h += linkRow(L); else if (k) { const w = x.dep - j.info[k - 1].arr; h += `<div class="leg w"><div class="t"></div><div class="rail"></div><div class="body">Change trains, ${dur(w)} to wait</div></div>`; }
      h += legHTML(x); }); if (j.end) h += linkRow(j.end); h += '</div>'; }
    return h + '</div>'; }).join('') + (busy ? '<p class="msg">Looking for more…</p>' : `<button type="button" class="more" id="more">${$('mode').value === 'arr' ? 'Look for earlier journeys' : 'Look for later journeys'}</button>`);
  $('back').onclick = () => setEnd('to', null);
  const more = $('more'); if (more) more.onclick = () => { extra += 4; more.textContent = 'Looking…'; query(true); }; dirty();
}
$('out').addEventListener('click', e => { const b = e.target.closest('[data-j]'); if (!b) return; const i = +b.dataset.j; cur = i === cur ? -1 : i; const y = b.getBoundingClientRect().top; show(false); if (cur >= 0) fit();
  const nb = document.querySelector(`[data-j="${i}"]`); if (nb) { const d = nb.getBoundingClientRect().top - y; (matchMedia('(max-width: 800px)').matches ? window : document.querySelector('.side')).scrollBy(0, d); nb.focus({ preventScroll: true }); } });

// ---------------------------------------------------------------- the address keeps the question, so that a journey can be sent to someone
function save() { const q = []; if (A) q.push('from=' + encodeURIComponent(A.id)); if (B) q.push('to=' + encodeURIComponent(B.id)); q.push('mode=' + $('mode').value, 'day=' + DAYK[+$('day').value], 'time=' + $('time').value.replace(':', '')); if ($('change').value !== '10') q.push('change=' + $('change').value); if (!$('sea').checked) q.push('sea=0'); if ($('tz').value !== '') q.push('zone=' + $('tz').value); if (A && !B) q.push('within=' + SPAN_H);
  try { history.replaceState(null, '', '#' + q.join('&')); } catch (e) {} }
function openHash() { const q = new URLSearchParams(location.hash.slice(1)), find = id => { if (!id) return null; const p = window.__byId.get(id); if (p) return p; const i = net.by.get(id.replace(/^~/, '')), c = net.city.get(i); return (c && window.__byId.get('~' + c.lead.gid)) || null; }, sel = (id, v) => { if (v !== null && [...$(id).options].some(o => o.value === v)) $(id).value = v; };
  sel('mode', q.get('mode')); const d = DAYK.indexOf(q.get('day')); if (d >= 0) $('day').value = d; const t = /^([01]\d|2[0-3])([0-5]\d)$/.exec(q.get('time') || ''); if (t) $('time').value = t[1] + ':' + t[2];
  sel('change', q.get('change')); sel('tz', q.get('zone')); if (SPANS.includes(+q.get('within'))) SPAN_H = +q.get('within'); $('sea').checked = q.get('sea') !== '0'; setEnd('from', find(q.get('from')), false); setEnd('to', find(q.get('to')), false);
  if (A && q.get('pt')) { const x = +q.get('pt') * 60 + zoneAt(A.ids[0]) * 3600, m = Math.floor((((x % DAY) + DAY) % DAY) / 60); $('day').value = ((dayOf(x) % 7) + 7) % 7; $('time').value = String(Math.floor(m / 60)).padStart(2, '0') + ':' + String(m % 60).padStart(2, '0'); }   // from the map's clock: minutes from Monday midnight, Pacific
  query(); }
addEventListener('hashchange', () => net && openHash());

// ---------------------------------------------------------------- the map
const cv = $('map'), g = cv.getContext('2d'), P = LCC; let W = 1, H = 1, R = 1, view = { cx: 1900000, cy: 1100000, k: 0.00012 }, tracks = [], base = null, under = null, want = 0, settle = 0, TILES = null; const tileCache = new Map();
function dirty(full = true) { if (full) base = under = null; if (!want) want = requestAnimationFrame(() => { want = 0; draw(); }); }
function size() { const r = cv.parentNode.getBoundingClientRect(); W = r.width; H = r.height; R = Math.min(2, devicePixelRatio || 1); cv.width = W * R; cv.height = H * R; dirty(); }
new ResizeObserver(size).observe(cv.parentNode);
matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => dirty());
const sx = x => (x - view.cx) * view.k + W / 2, sy = y => (y - view.cy) * view.k + H / 2;
function makeTracks() {
  for (const L of net.lines) { const n = L.route.length, p = new Float64Array(n * 2), d = new Float64Array(n); let x0 = 1e12, x1 = -1e12, y0 = 1e12, y1 = -1e12;
    for (let i = 0; i < n; i++) { const [x, y] = P(L.route[i][0], L.route[i][1]); p[2 * i] = x; p[2 * i + 1] = y; d[i] = L.route[i][2]; if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
    L.track = { p, d, x0, x1, y0, y1, water: !!L.water }; L.route = null; tracks.push(L.track); }
  for (const s of net.st) if (s.lon != null) [s.x, s.y] = P(s.lon, s.lat);
}
function tile(z, n) { const key = z + '/' + n; let t = tileCache.get(key); if (t) return t; tileCache.set(key, t = {});
  fetch(TILES.base + key + '.json').then(r => r.json()).then(j => { const w = new Path2D(), b = new Path2D(), add = (r, p, c) => { let x = r[0], y = r[1]; p.moveTo(x, y); for (let i = 2; i < r.length; i += 2) p.lineTo(x += r[i], y += r[i + 1]); if (c) p.closePath(); };
    for (const poly of j.w) for (const r of poly) add(r, w, true); for (const [, r] of j.b) add(r, b); t.w = w; t.b = b; clearTimeout(settle); settle = setTimeout(dirty, 60); }).catch(() => {}); return t; }
function drawUnder() {
  const c = document.createElement('canvas'); c.width = W * R; c.height = H * R; const b = c.getContext('2d'), k = view.k, box = [view.cx - W / 2 / k, view.cy - H / 2 / k, view.cx + W / 2 / k, view.cy + H / 2 / k];
  b.fillStyle = css('paper'); b.fillRect(0, 0, c.width, c.height); b.setTransform(k * R, 0, 0, k * R, (W / 2 - view.cx * k) * R, (H / 2 - view.cy * k) * R); b.lineJoin = 'round';
  if (TILES) { const z = Math.max(0, Math.min(TILES.zmax, Math.ceil(Math.log2(TILES.side * k / 768)))), s = TILES.side / 2 ** z, used = new Set(), out = [];
    for (let x = Math.max(0, Math.floor((box[0] - TILES.origin[0]) / s)); x <= Math.min(2 ** z - 1, Math.floor((box[2] - TILES.origin[0]) / s)); x++) for (let y = Math.max(0, Math.floor((box[1] - TILES.origin[1]) / s)); y <= Math.min(2 ** z - 1, Math.floor((box[3] - TILES.origin[1]) / s)); y++) {
      if (!TILES.has[z].has(x + '_' + y)) continue; let t = tile(z, x + '_' + y);
      for (let zz = z, xx = x, yy = y; !t.w && zz > 0;) { zz--; xx >>= 1; yy >>= 1; t = tileCache.get(zz + '/' + xx + '_' + yy) || {}; } if (t.w && !used.has(t)) { used.add(t); out.push(t); } }
    b.fillStyle = css('water'); for (const t of out) b.fill(t.w, 'evenodd'); b.strokeStyle = css('ink-soft'); b.globalAlpha = .4; b.lineWidth = .8 / k; b.setLineDash([4 / k, 3 / k]); for (const t of out) b.stroke(t.b); b.setLineDash([]); b.globalAlpha = 1; }
  const land = new Path2D(), sea = new Path2D(), step = 0.8 / k;
  for (const t of tracks) { if (t.x1 < box[0] || t.x0 > box[2] || t.y1 < box[1] || t.y0 > box[3]) continue; const q = t.water ? sea : land, p = t.p; let x = p[0], y = p[1]; q.moveTo(x, y); for (let i = 2; i < p.length; i += 2) if (i === p.length - 2 || Math.abs(p[i] - x) + Math.abs(p[i + 1] - y) > step) q.lineTo(x = p[i], y = p[i + 1]); }
  b.strokeStyle = css('siding'); b.globalAlpha = k < 0.0006 ? .55 : .9; b.lineWidth = (k < 0.0006 ? .7 : 1.3) / k; b.stroke(land); b.setLineDash([1 / k, 4 / k]); b.stroke(sea); b.setLineDash([]); b.globalAlpha = 1; b.setTransform(R, 0, 0, R, 0, 0);
  return { c, ...view };
}
function drawBase() {                                                   // the land and the tracks (kept, so that the slider redraws only what it changes), then how far one can get, then the stations
  if (!under) under = drawUnder(); const c = document.createElement('canvas'); c.width = W * R; c.height = H * R; const b = c.getContext('2d'), k = view.k, box = [view.cx - W / 2 / k, view.cy - H / 2 / k, view.cx + W / 2 / k, view.cy + H / 2 / k]; b.drawImage(under.c, 0, 0);
  if (far && far.bands && net) { b.setTransform(k * R, 0, 0, k * R, (W / 2 - view.cx * k) * R, (H / 2 - view.cy * k) * R); drawReach(b, k, box); } b.setTransform(R, 0, 0, R, 0, 0);
  if (k > (far ? 0.0012 : 0.004) && net) { const names = k > 0.012, taken = []; b.font = `500 11.5px ${css('ui')}`; b.textBaseline = 'middle';
    for (const s of net.st.filter(s => s.calls && s.x > box[0] && s.x < box[2] && s.y > box[1] && s.y < box[3]).sort((a, c) => c.calls - a.calls)) { const x = sx(s.x), y = sy(s.y); b.beginPath(); b.arc(x, y, 3, 0, 7); b.fillStyle = css('panel'); b.fill(); const f = far && far.bands ? bandOf(far.arr[s.i] - far.t0) : -1; b.strokeStyle = css(f < 0 ? (far ? 'siding' : 'tie') : 'r' + (f + 1)); b.lineWidth = 1.4; b.stroke();
      if (names) { const w = b.measureText(s.name).width, r = [x + 6, y - 7, x + 8 + w, y + 7]; if (taken.some(q => r[0] < q[2] && r[2] > q[0] && r[1] < q[3] && r[3] > q[1])) continue; taken.push(r); label(b, s.name, x + 7, y, css('text')); } } }
  if (far && far.bands && net && k <= 0.012) reachNames(b, k);
  return { c, ...view };
}
function label(b, t, x, y, col) { b.lineJoin = 'round'; b.strokeStyle = css('paper'); b.lineWidth = 3.5; b.strokeText(t, x, y); b.fillStyle = col; b.fillText(t, x, y); }
function slice(T, a, b) { const lo = Math.min(a, b), hi = Math.max(a, b), { p, d } = T, out = [], at = v => { let i = 1; while (i < d.length - 1 && d[i] < v) i++; const f = Math.max(0, Math.min(1, (v - d[i - 1]) / ((d[i] - d[i - 1]) || 1))); return [p[2 * i - 2] + f * (p[2 * i] - p[2 * i - 2]), p[2 * i - 1] + f * (p[2 * i + 1] - p[2 * i - 1])]; };
  out.push(at(lo)); for (let i = 0; i < d.length; i++) if (d[i] > lo && d[i] < hi) out.push([p[2 * i], p[2 * i + 1]]); out.push(at(hi)); return a <= b ? out : out.reverse(); }
function path(j) { if (j.path) return j.path; const out = [], S = net.st;
  const hop = k => k && out.push({ walk: true, pts: [[S[k.from].x, S[k.from].y], [S[k.to].x, S[k.to].y]] });
  j.info.forEach((i, n) => { hop(j.legs[n].link); for (const p of i.parts) { const pts = []; for (let m = 1; m < p.d.length; m++) pts.push(...slice(p.trip.L.track, p.d[m - 1], p.d[m])); out.push({ col: colour(p), water: p.trip.water, pts }); } }); hop(j.end); return j.path = out; }
function draw() {
  if (!base) base = drawBase(); g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = css('paper'); g.fillRect(0, 0, cv.width, cv.height);
  const f = view.k / base.k; g.setTransform(f, 0, 0, f, ((base.cx - view.cx) * view.k + W / 2 * (1 - f)) * R, ((base.cy - view.cy) * view.k + H / 2 * (1 - f)) * R); g.drawImage(base.c, 0, 0); g.setTransform(R, 0, 0, R, 0, 0); if (!net) return;
  const j = res[cur], ends = []; g.lineCap = 'round'; g.lineJoin = 'round';
  if (j) { const line = (q, col, w) => { g.beginPath(); let px = 1e9, py = 1e9; q.pts.forEach(([x, y], i) => { x = sx(x); y = sy(y); if (i && i < q.pts.length - 1 && Math.abs(x - px) + Math.abs(y - py) < .7) return; i ? g.lineTo(x, y) : g.moveTo(x, y); px = x; py = y; }); g.strokeStyle = col; g.lineWidth = w; g.stroke(); };
    for (const q of path(j)) if (!q.walk) line(q, css('panel'), 8); for (const q of path(j)) { g.setLineDash(q.walk ? [1, 6] : q.water ? [9, 6] : []); line(q, q.walk ? css('muted') : css(q.col), q.walk ? 3 : 4.5); } g.setLineDash([]);
    j.info.forEach((i, n) => { ends.push([i.calls[0].s, n === 0]); ends.push([i.calls[i.calls.length - 1].s, n === j.info.length - 1]); }); }
  else if (!far) for (const p of [A, B]) if (p) ends.push([p.ids[0], true]);
  g.textBaseline = 'middle'; const taken = [], seen = new Set();
  for (const [s] of ends) { const q = net.st[s]; g.beginPath(); g.arc(sx(q.x), sy(q.y), 5, 0, 7); g.fillStyle = css('panel'); g.fill(); g.strokeStyle = css('text'); g.lineWidth = 2.4; g.stroke(); }
  for (const [s, big] of ends.sort((a, b) => b[1] - a[1])) { const q = net.st[s], n = cityName(q); if (seen.has(n)) continue; seen.add(n); g.font = `700 ${big ? 16 : 13.5}px ${css('display')}`; const w = g.measureText(n).width, x = sx(q.x), y = sy(q.y), left = x + 12 + w > W, r = left ? [x - 12 - w, y - 9, x - 8, y + 9] : [x + 8, y - 9, x + 12 + w, y + 9];
    if (taken.some(t => r[0] < t[2] && r[2] > t[0] && r[1] < t[3] && r[3] > t[1])) continue; taken.push(r); label(g, n, left ? r[0] + 2 : r[0] + 1, y, css('ink')); }
}
function fitBox(x0, y0, x1, y1) { view.cx = (x0 + x1) / 2; view.cy = (y0 + y1) / 2; view.k = Math.max(0.00006, Math.min(0.03, Math.min((W - 90) / Math.max(1, x1 - x0), (H - 70) / Math.max(1, y1 - y0)))); dirty(); }
function fit() { const j = res[cur]; if (!j) return; let b = [1e12, 1e12, -1e12, -1e12]; for (const q of path(j)) for (const [x, y] of q.pts) b = [Math.min(b[0], x), Math.min(b[1], y), Math.max(b[2], x), Math.max(b[3], y)]; fitBox(...b); }
function move() { $('pick').hidden = true; dirty(false); clearTimeout(settle); settle = setTimeout(dirty, 140); }
function zoomAt(f, x, y) { const k = Math.max(0.00005, Math.min(0.4, view.k * f)), wx = view.cx + (x - W / 2) / view.k, wy = view.cy + (y - H / 2) / view.k; view.k = k; view.cx = wx - (x - W / 2) / k; view.cy = wy - (y - H / 2) / k; move(); }
$('zin').onclick = () => zoomAt(1.8, W / 2, H / 2); $('zout').onclick = () => zoomAt(1 / 1.8, W / 2, H / 2);
cv.addEventListener('wheel', e => { e.preventDefault(); zoomAt(Math.exp(-e.deltaY * 0.0016), e.offsetX, e.offsetY); }, { passive: false });
const ptr = new Map(); let moved = 0;
const at = e => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
cv.addEventListener('pointerdown', e => { try { cv.setPointerCapture(e.pointerId); } catch (x) {} ptr.set(e.pointerId, at(e)); if (ptr.size === 1) moved = 0; });
cv.addEventListener('pointermove', e => { const o = ptr.get(e.pointerId); if (!o) return; const n = at(e), other = [...ptr].find(([id]) => id !== e.pointerId); moved += Math.abs(n[0] - o[0]) + Math.abs(n[1] - o[1]);
  if (other) { const q = other[1], a = Math.hypot(o[0] - q[0], o[1] - q[1]), b = Math.hypot(n[0] - q[0], n[1] - q[1]); moved = 99; if (a > 5) zoomAt(b / a, q[0], q[1]); } else if (moved > 5) { view.cx -= (n[0] - o[0]) / view.k; view.cy -= (n[1] - o[1]) / view.k; move(); } ptr.set(e.pointerId, n); });
cv.addEventListener('pointercancel', e => ptr.delete(e.pointerId));
cv.addEventListener('pointerup', e => { const n = at(e); ptr.delete(e.pointerId); if (moved > 5 || !net) return; let hit = null, bd = 30;                 // a tap: the nearest station, the busier one when several are as near
  for (const s of net.st) { if (!s.calls || s.x === undefined) continue; const d = Math.hypot(sx(s.x) - n[0], sy(s.y) - n[1]) - Math.min(16, Math.log2(s.calls + 1) * 1.6); if (d < bd) { bd = d; hit = s; } }
  const k = $('pick'); if (!hit) { k.hidden = true; return; } const c = net.city.get(hit.i), p = window.__byId.get(view.k < 0.002 && c ? '~' + c.lead.gid : hit.gid); if (!p) return;
  const near = far && far.bands ? Math.min(...p.ids.map(i => far.arr[i])) - far.t0 : -1, got = near >= 0 && near <= SPAN_H * 3600 && p.id !== A.id, is = got && p.ids.reduce((a, b) => far.arr[b] < far.arr[a] ? b : a);
  k.innerHTML = `<b>${esc(p.show)}</b>${got && near > 0 ? `<small>${dur(near)}, arriving ${clock(far.arr[is], is)} ${date(far.arr[is], is)}</small>` : ''}<div>${far ? `<button type="button" data-w="to">Journey there</button>` : '<button type="button" data-w="from">Start here</button><button type="button" data-w="to">Go here</button>'}</div><div class="far"><button type="button" data-w="far">How far from here?</button></div>`; k.hidden = false;
  const x = Math.max(125, Math.min(W - 125, sx(hit.x))), y = sy(hit.y); k.style.left = x + 'px'; k.style.top = Math.max(105, y) + 'px'; k.onclick = ev => { const b = ev.target.closest('[data-w]'); if (b) { k.hidden = true; if (b.dataset.w === 'far') { $('mode').value = 'dep'; setEnd('to', null, false); setEnd('from', p); } else setEnd(b.dataset.w, p); } }; $('hint').hidden = true; });

// ---------------------------------------------------------------- start: the map's data files, put together as site_loader.js does
(async () => {
  const note = $('load'), unpack = r => { if (!r || !r.p) return r; const p = r.p, out = new Array(p.length / 3); let a = 0, b = 0, c = 0; for (let i = 0, j = 0; i < p.length; i += 3, j++) { a += p[i]; b += p[i + 1]; c += p[i + 2]; out[j] = [a / 1e6, b / 1e6, c / 10]; } return out; };
  try {
    const man = await (await fetch('data/manifest.json', { cache: 'no-cache' })).json(); let done = 0;
    const states = man.states ? fetch('data/' + man.states).then(r => r.json()).catch(() => null) : null;                          // without it the names go untagged; nothing else is lost
    if (man.tiles) fetch(man.tiles + 'index.json').then(r => r.json()).then(ix => { ix.base = man.tiles; ix.has = Object.keys(ix.tiles).sort((a, b) => a - b).map(z => new Set(ix.tiles[z])); TILES = ix; dirty(); }).catch(() => {});
    const got = await Promise.all(man.files.map(async f => { const r = await fetch('data/' + f.file); if (!r.ok) throw new Error(f.file + ': ' + r.status); const j = await r.json(); note.textContent = `Loading the timetables… ${++done} of ${man.files.length}`; return [f.name, j]; }));
    note.textContent = 'Putting the connections together…'; await new Promise(r => setTimeout(r, 30));
    const by = Object.fromEntries(got), core = by.core, lines = {}; core.route = unpack(core.route); if (core.bl) core.bl.route = unpack(core.bl.route);
    for (const [n, j] of got) if (n !== 'core' && n !== 'water') for (const L of j.lines) { L.route = unpack(L.route); lines[L.key] = L; }
    core.lines = man.order.map(k => lines[k]).filter(Boolean);
    const N = buildNetwork(core, { SERVICES, shortName }); net = N; net.byCity = new Map(); for (const s of net.st) if (s.lon != null) (net.byCity.get(s.city) || net.byCity.set(s.city, []).get(s.city)).push(s); const t = await states; if (t) setStates(t); makeTracks(); makePlaces(); if (!location.hash) { const a = P(-126, 33), b = P(-60, 33), c = P(-95, 56), d = P(-95, 26); fitBox(a[0], c[1], b[0], d[1]); } openHash();
  } catch (e) { note.textContent = 'The timetables did not load: ' + e.message + '. Reload the page to try again.'; console.error(e); }
})();
