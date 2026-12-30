// Tamil Nadu Geospatial Data Atlas: search, filters and pages. Data comes from data.js.
{
const {datasets: D, best: BEST, gaps: GAPS} = window.ATLAS;
const MAP = window.TNMAP;
const $ = s => document.querySelector(s), main = $('#main');
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
const slug = s => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const byId = new Map(D.map(d => [d.id.toLowerCase(), d]));
const webLink = u => /^https?:\/\//.test(u);

// ---- Themes and their icons (24 px line drawings) ----
const THEMES = [
  ['A', 'Boundaries', 'M4 6l5-2 6 2 5-2v14l-5 2-6-2-5 2zM9 4v14M15 6v14'],
  ['B', 'Land use and cover', 'M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z'],
  ['C', 'Satellite imagery', 'M9 9l6 6M7 3l4 4-4 4-4-4zM17 13l4 4-4 4-4-4zM12.500 11.500l3-3M4 15a5 5 0 0 0 5 5'],
  ['D', 'Elevation and terrain', 'M2 19l6.500-11 4 6.500L15 11l7 8zM8.500 8l2 3.500'],
  ['E', 'Hydrology and water', 'M12 3c4 5 6 7.800 6 11a6 6 0 0 1-12 0c0-3.200 2-6 6-11zM9 14a3 3 0 0 0 3 3'],
  ['F', 'Climate and weather', 'M7 18a4 4 0 0 1 0-8 5 5 0 0 1 9.600 1A3.600 3.600 0 0 1 17 18zM9 21l.5-1M13 21l.5-1M12 3v1.500M5.500 5.500l1 1M18.500 5.500l-1 1'],
  ['G', 'Agriculture and soils', 'M12 21V9M12 13c-4 0-6-2-6-6 4 0 6 2 6 6zM12 10c0-4 2-6 6-6 0 4-2 6-6 6zM5 21h14'],
  ['H', 'Urban and infrastructure', 'M4 21V9l6-3v15M10 21V3l10 4v14M2 21h20M13.500 9.500v.1M16.500 10.500v.1M13.500 13.500v.1M16.500 14v.1M7 12v.1M7 16v.1'],
  ['I', 'Population and society', 'M9 11a3.500 3.500 0 1 0 0-7 3.500 3.500 0 0 0 0 7zM2.500 20c0-4 2.500-6 6.500-6s6.500 2 6.500 6M16 4.500a3.300 3.300 0 0 1 0 6.300M18 14.500c2.300.7 3.500 2.500 3.500 5.500'],
  ['J', 'Disaster and resilience', 'M12 3.500L22 20H2zM12 10v4.500M12 17.300v.1'],
  ['K', 'Coastal and marine', 'M2 9c2.500 0 2.500-2 5-2s2.500 2 5 2 2.500-2 5-2 2.500 2 5 2M2 14c2.500 0 2.500-2 5-2s2.500 2 5 2 2.500-2 5-2 2.500 2 5 2M2 19c2.500 0 2.500-2 5-2s2.500 2 5 2 2.500-2 5-2 2.500 2 5 2'],
  ['L', 'Environment and ecology', 'M12 3l5 7h-3l4 6H6l4-6H7zM12 16v5']];
const themeName = Object.fromEntries(THEMES.map(t => [t[0], t[1]]));

// ---- Group the free-text inventory values so they can be filtered ----
const CLASSES = {
  'Open Data': 'A named open licence allows reuse, including commercial use.',
  'Free Access – Restricted Use': 'Free to get, but with limits such as non-commercial use, or no reuse licence stated.',
  'Registration Required': 'Free after an account or an order.',
  'Academic / Research Access': 'For research users or subscribing institutions.',
  'Government Restricted': 'Released to government users or on formal request.',
  'Commercial': 'Paid.',
  'Freemium': 'Small free tier, then paid.',
  'Unknown / Unverified': 'No licence found, or upstream rights not confirmed. Being downloadable does not make it open.'};
const comGroup = v => v === 'Permitted' ? 'Permitted' : /^Prohibited/.test(v) ? 'Prohibited' : v === 'Unclear' ? 'Unclear' : 'Restricted or conditional';
const covGroup = v => /^(Global|Low and middle)/.test(v) ? 'Global' :
  /Tamil Nadu \/ India|^India\b|^Coastal India|Indian|South Asia|Southern India|Hilly India|Western Ghats/.test(v) ? 'India or region' :
  v === 'Tamil Nadu' ? 'Tamil Nadu' : /Chennai|Coimbatore|Madurai|Tamil Nadu|Palk|Mannar|Rameswaram|Tambaram/.test(v) ? 'Part of Tamil Nadu' : 'Other selected areas';
const chkGroup = v => /^Failed|404/.test(v) ? 'Failed when checked' : /^(Opened live|Data file reached)/.test(v) ? 'Opened live' : /^Listed/.test(v) ? 'Listed in a live catalogue' : 'Not confirmed live';
const evGroup = v => /^Verified/.test(v) ? 'Verified' : /^Partly/.test(v) ? 'Partly verified' : 'Not verified';
for (const d of D) {
  d.t = d.theme[0]; d.com2 = comGroup(d.com); d.cov2 = covGroup(d.cov); d.chk2 = chkGroup(d.chk); d.ev2 = evGroup(d.ev); d.free = /^Yes/.test(d.dl) ? 'Free' : /^Not verified/.test(d.dl) ? 'Not confirmed' : 'Paid, limited or view only';
  d.year = +(d.latest.match(/^(19|20)\d\d/) || [0])[0];
  d.uses = BEST.filter(b => b.id === d.id).length;
  d.lname = d.name.toLowerCase();
  d.hay = [...BEST.filter(b => b.id === d.id).map(b => b.app), d.id, d.name, d.sub, d.theme, themeName[d.t], d.desc, d.prov, d.cov, d.res, d.fmt, d.rem].join(' ').toLowerCase();
}

const FACETS = [
  ['t', 'Theme', THEMES.map(t => t[0]), k => themeName[k]],
  ['cls', 'Access', Object.keys(CLASSES)],
  ['free', 'Download', ['Free', 'Paid, limited or view only', 'Not confirmed']],
  ['com2', 'Commercial use', ['Permitted', 'Restricted or conditional', 'Prohibited', 'Unclear']],
  ['plan', 'Finest planning level it can support', ['Individual features', 'Village or ward', 'Taluk or block', 'District', 'State', 'Not assessed']],
  ['tn', 'Tamil Nadu availability', ['Fully available', 'Partially available', 'Limited availability', 'Availability unverified']],
  ['cov2', 'Area covered', ['Tamil Nadu', 'Part of Tamil Nadu', 'India or region', 'Global', 'Other selected areas']],
  ['ev2', 'Record checked', ['Verified', 'Partly verified', 'Not verified']],
  ['chk2', 'Last link check', ['Opened live', 'Listed in a live catalogue', 'Not confirmed live', 'Failed when checked']],
  ['stat', 'Dataset status', ['Active', 'Static', 'Uncertain', 'Impaired', 'Discontinued']]];
const label = (k, v) => k === 't' ? themeName[v] : v;

// ---- Search ----
const SYN = {lulc: ['lulc', 'land use', 'land cover'], dem: ['dem', 'elevation'], uhi: ['uhi', 'heat island'], lst: ['lst', 'land surface temperature'],
  wards: ['ward'], villages: ['village'], dams: ['dam'], roads: ['road'], buildings: ['building'], mangroves: ['mangrove'], floods: ['flood'],
  tanks: ['tank'], forests: ['forest'], rivers: ['river'], districts: ['district'], taluks: ['taluk'], psh: ['psh', 'pumped'], kancheepuram: ['kancheepuram', 'kanchipuram'], thoothukudi: ['thoothukudi', 'thoothukkudi', 'tuticorin'], viluppuram: ['viluppuram', 'villupuram'],
  tiruvallur: ['tiruvallur', 'thiruvallur'], tiruvarur: ['tiruvarur', 'thiruvarur'], kanniyakumari: ['kanniyakumari', 'kanyakumari'], tirupattur: ['tirupattur', 'tirupathur'], tiruchirappalli: ['tiruchirappalli', 'trichy'], trichy: ['tiruchirappalli', 'trichy']};
const words = q => q.toLowerCase().split(/[\s,]+/).filter(Boolean);
const wordRe = new Map();
// Short words match whole words only, so "dem" does not find "demand".
const has = (text, w) => {
  if (w.length > 4) return text.includes(w);
  if (!wordRe.has(w)) wordRe.set(w, new RegExp('(^|[^a-z0-9])' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + (w.length > 3 ? '' : 's?($|[^a-z0-9])')));
  return wordRe.get(w).test(text);
};
const score = (d, ws) => {
  let s = 0;
  for (const w of ws) {
    const alts = SYN[w] || [w];
    if (!alts.some(a => has(d.hay, a))) return 0;
    s += alts.some(a => has(d.lname, a)) ? 6 : alts.some(a => has(d.sub.toLowerCase(), a)) ? 4 : 1;
  }
  return s + (/Tamil Nadu/.test(d.cov) ? 1 : 0);
};

// ---- State ----
const fresh = () => ({q: '', sort: 'rel', n: 30, f: Object.fromEntries(FACETS.map(f => [f[0], []]))});
let S = fresh();
const passes = (d, skip) => FACETS.every(([k]) => k === skip || !S.f[k].length || S.f[k].includes(d[k]));
const found = () => {
  const ws = words(S.q);
  let r = ws.length ? D.map(d => [score(d, ws), d]).filter(x => x[0]).sort((a, b) => b[0] - a[0]).map(x => x[1]) : [...D].sort((a, b) => b.uses - a.uses);
  if (S.sort === 'name') r = [...r].sort((a, b) => a.name.localeCompare(b.name));
  if (S.sort === 'new') r = [...r].sort((a, b) => b.year - a.year);
  return r;
};

// ---- Shared pieces ----
const tone = d => d.cls === 'Open Data' ? 'good' : /Unknown/.test(d.cls) ? 'warn' : 'mute';
const tags = d => `<div class="tags"><span class="${tone(d)}">${esc(d.cls)}</span>` +
  (d.tn !== 'Fully available' ? `<span class="warn">${esc(d.tn)}${d.tn.includes('vail') && !/unverified/.test(d.tn) ? ' in Tamil Nadu' : ' for Tamil Nadu'}</span>` : '') +
  (d.ev2 !== 'Verified' ? `<span class="warn">${d.ev2 === 'Not verified' ? 'Record not verified' : 'Record partly verified'}</span>` : '') +
  (d.chk2 === 'Failed when checked' ? '<span class="bad">Link failed when checked</span>' : '') +
  (/Uncertain|Impaired|Discontinued/.test(d.stat) ? `<span class="bad">${d.stat === 'Uncertain' ? 'Status uncertain' : esc(d.stat)}</span>` : '') + '</div>';
const row = (d, extra = '') => `<article class="row"><h3><a href="#${d.id.toLowerCase()}">${esc(d.name)}</a></h3>
  ${extra || `<p>${esc(d.desc)}</p>`}<div class="facts">${esc(d.prov)} · ${esc(d.res)} · ${esc(d.cov)}</div>${tags(d)}</article>`;
const show = html => { main.innerHTML = html; };
const searchBox = id => `<div class="search"><input id="${id}" type="search" autocomplete="off" aria-label="Search datasets" placeholder="Search a topic, place or provider"></div>`;
const day = iso => { const [y, m, d] = iso.split('-'); return `${+d} ${['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'][m - 1]} ${y}`; };
const icon = p => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${p}"/></svg>`;
const APPS = [...new Set(BEST.map(b => b.app))];

// ---- Home ----
const DETAILED = ['Individual features', 'Village or ward', 'Taluk or block', 'District'];
const CITY = [['Chennai', 458, 76, 1], ['Coimbatore', 132, 285, -1], ['Madurai', 246, 393, 1], ['Tiruchirappalli', 302, 305, 1], ['Salem', 252, 218, 1], ['Tirunelveli', 204, 512, -1]];
const mapSvg = () => `<svg id="map" viewBox="0 0 560 640" role="img" aria-label="Map of Tamil Nadu and its 38 districts. Use the district list to choose one.">
  <path class="land" d="${MAP.land}"/><path class="border" d="${MAP.borders}"/>
  <g class="names"><text x="150" y="70">Karnataka</text><text x="330" y="18">Andhra Pradesh</text><text x="62" y="420" transform="rotate(62 62 420)">Kerala</text></g>
  <g class="sea"><text x="492" y="250">Bay of</text><text x="492" y="270">Bengal</text><text x="302" y="512">Gulf of</text><text x="302" y="532">Mannar</text></g>
  <g id="dists">${MAP.districts.map(([n, p], i) => `<path data-i="${i}" d="${p}"><title>${n}</title></path>`).join('')}</g>
  <path class="river" d="${MAP.rivers}"/><path id="pick" d=""/>
  <g class="city">${CITY.map(([n, x, y, side]) => `<circle cx="${x}" cy="${y}" r="3.500"/><text x="${x + 8 * side}" y="${y + 5}" ${side < 0 ? 'text-anchor="end"' : ''}>${n}</text>`).join('')}</g>
  <text id="tip" class="tip"></text>
  <g class="scale"><path d="M20 606v6h90v-6"/><text x="65" y="600" text-anchor="middle">100 km</text><path d="M132 612v-24m-6 8l6-9 6 9"/><text x="132" y="580" text-anchor="middle">N</text></g></svg>`;
const home = () => {
  const n = k => D.filter(d => d.t === k).length;
  const cls = Object.keys(CLASSES).map(c => [c, D.filter(d => d.cls === c).length]), max = Math.max(...cls.map(c => c[1]));
  const failed = D.filter(d => d.chk2 === 'Failed when checked').length, part = D.filter(d => d.ev2 !== 'Verified').length;
  show(`<section class="hero"><div class="intro"><h1>Find map data for Tamil Nadu</h1>
    <p>Search ${D.length} datasets from government, research, open and commercial sources. See what each one covers, what you may do with it and where to get it.</p>
    ${searchBox('home-q')}
    <div class="chips" aria-label="Common searches">${['wards', 'villages', 'rainfall', 'groundwater', 'flood', 'buildings', 'DEM'].map(c => `<button class="chip" data-q="${c}">${c}</button>`).join('')}</div></div>
    <div class="mapbox">${mapSvg()}<div class="card"><label for="dist">Your district</label>
      <select id="dist"><option value="">Choose, or tap the map</option>${MAP.districts.map(([d], i) => `<option value="${i}">${d}</option>`).join('')}</select><div id="dinfo" aria-live="polite"></div></div></div></section>
  <section class="band"><h2>Browse by theme</h2>
    <div class="themes">${THEMES.map(([k, t, p]) => `<a href="#theme-${k.toLowerCase()}">${icon(p)}<span>${t}<small>${n(k)} datasets</small></span></a>`).join('')}</div></section>
  <section class="band open"><h2>Start from what you are making</h2><p class="sub">Each list ranks the datasets to try first, with the reason and what to watch out for.</p>
    <div class="apps">${APPS.map(a => `<a href="#best-${slug(a)}">${esc(a)}<span>${BEST.filter(b => b.app === a).length} picks</span></a>`).join('')}</div></section>
  <section class="band"><h2>${cls[0][1]} of ${D.length} are classed as open data</h2>
    <p class="sub">These have a named open licence. The rest carry limits, need an account or a request, cost money, or have terms nobody has confirmed. A file you can download is not always one you may reuse.</p>
    <div class="bars">${cls.map(([c, v]) => `<a href="#datasets" data-cls="${esc(c)}"><span>${esc(c)}</span><i style="--w:${v / max}">${v}</i></a>`).join('')}</div></section>
  <section class="band open"><h2>What still needs checking</h2><p class="sub">${part} records are only partly verified or not verified, and ${failed} links or dataset pages failed when they were last tried. They stay in the atlas, marked, because they matter for Tamil Nadu.</p>
    <div class="acts"><a class="btn" href="#datasets" data-ev="1">Show unverified records</a><a class="btn" href="#datasets" data-fail="1">Show failed links</a><a class="btn" href="#gaps">See ${GAPS.length} data gaps</a></div></section>`);
  const sel = $('#dist'), tip = $('#tip'), dists = $('#dists');
  const choose = i => {
    sel.value = i; $('#pick').setAttribute('d', i === '' ? '' : MAP.districts[i][1]);
    if (i === '') { $('#dinfo').innerHTML = ''; return; }
    const name = MAP.districts[i][0], key = name.replace('The ', ''), own = D.filter(d => score(d, words(key))).length;
    const wide = D.filter(d => d.tn === 'Fully available' && DETAILED.includes(d.plan)).length;
    $('#dinfo').innerHTML = `<p>${own ? `<a href="#datasets" data-q="${key}">${own} dataset${own > 1 ? 's' : ''}</a> mention${own > 1 ? '' : 's'} ${name} by name.` : `No dataset names ${name} in its record.`}</p>
      <p><a href="#datasets" data-wide="1">${wide} datasets</a> cover the whole State in enough detail for district work.</p>`;
  };
  sel.addEventListener('change', () => choose(sel.value));
  dists.addEventListener('click', e => { const i = e.target.closest('path')?.dataset.i; if (i) choose(i); });
  dists.addEventListener('pointerover', e => { const i = e.target.dataset.i; if (!i) return; const [nm, , x, y] = MAP.districts[i];
    tip.textContent = nm; tip.setAttribute('x', Math.min(x, 470)); tip.setAttribute('y', y - 12); });
  dists.addEventListener('pointerleave', () => { tip.textContent = ''; });
  const inp = $('#home-q'), box = inp.parentNode;
  const close = () => box.querySelector('.sugg')?.remove();
  inp.addEventListener('input', () => {
    close(); const ws = words(inp.value); if (!ws.length) return;
    const r = D.map(d => [score(d, ws), d]).filter(x => x[0]).sort((a, b) => b[0] - a[0]);
    const el = document.createElement('div'); el.className = 'sugg';
    el.innerHTML = r.slice(0, 5).map(([, d]) => `<a href="#${d.id.toLowerCase()}">${esc(d.name)}<small>${esc(d.prov)}</small></a>`).join('') +
      `<a href="#datasets" data-q="${esc(inp.value)}"><b>${r.length ? `See all ${r.length} results` : 'No match. Browse all datasets instead'}</b></a>`;
    if (!r.length) el.lastChild.dataset.q = '';
    box.append(el);
  });
  inp.addEventListener('keydown', e => {
    if (e.key === 'Enter') openList({q: inp.value});
    if (e.key === 'Escape') close();
    if (e.key === 'ArrowDown') { e.preventDefault(); box.querySelector('.sugg a')?.focus(); }
  });
  box.addEventListener('keydown', e => {
    if (e.target === inp || !/^Arrow(Up|Down)$/.test(e.key)) return;
    e.preventDefault(); const nx = e.key === 'ArrowDown' ? e.target.nextElementSibling : e.target.previousElementSibling; (nx || inp).focus();
  });
  box.addEventListener('focusout', e => { if (!box.contains(e.relatedTarget)) setTimeout(() => { if (!box.contains(document.activeElement)) close(); }, 150); });
};

// ---- Dataset list ----
const QUICK = [['Free to download', {free: ['Free']}], ['Open licence', {cls: ['Open Data']}], ['Commercial use allowed', {com2: ['Permitted']}],
  ['Made for Tamil Nadu', {cov2: ['Tamil Nadu', 'Part of Tamil Nadu']}], ['Works at village or ward level', {plan: ['Individual features', 'Village or ward']}], ['Link confirmed', {chk2: ['Opened live', 'Listed in a live catalogue']}]];
const isOn = f => Object.entries(f).every(([k, v]) => v.length === S.f[k].length && v.every(x => S.f[k].includes(x)));
const openGroups = new Set(['t', 'cls']);
const openList = o => { S = fresh(); if (o.q) S.q = o.q; for (const k in o.f || {}) S.f[k] = o.f[k]; if (location.hash === '#datasets') route(); else location.hash = 'datasets'; };
const list = () => {
  show(`<section class="band top"><h1>${S.f.t.length === 1 ? esc(themeName[S.f.t[0]]) : 'All datasets'}</h1>${searchBox('list-q')}<div class="chips" id="quick" aria-label="Quick filters">${QUICK.map(([t], i) => `<button class="chip" id="quick-${i}" data-i="${i}">${t}</button>`).join('')}</div></section>
  <section class="band list"><details class="filters" ${matchMedia('(min-width:901px)').matches ? 'open' : ''}><summary>Filters</summary><div id="facets"></div></details>
  <div><div class="bar"><strong id="count" aria-live="polite"></strong>
    <select id="sort" aria-label="Sort by"><option value="rel">Most relevant</option><option value="new">Latest data year</option><option value="name">Name</option></select>
    <button class="btn" id="csv">Download list (CSV)</button></div><p role="status" id="msg"></p>
    <div class="on-f" id="active"></div><div id="rows"></div><button class="btn more" id="more"></button></div></section>`);
  $('#list-q').value = S.q; $('#sort').value = S.sort;
  $('#list-q').addEventListener('input', e => { S.q = e.target.value; S.n = 30; draw(); });
  $('#sort').addEventListener('change', e => { S.sort = e.target.value; draw(); });
  $('#more').addEventListener('click', () => { const at = S.n; S.n += 30; draw(); $('#rows').children[at]?.querySelector('a')?.focus(); });
  $('#csv').addEventListener('click', saveCsv);
  $('#quick').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; const f = QUICK[b.dataset.i][1], on = isOn(f);
    for (const k in f) S.f[k] = on ? [] : [...f[k]]; S.n = 30; draw(); });
  $('#facets').addEventListener('toggle', e => { const k = e.target.dataset.g; if (k) openGroups[e.target.open ? 'add' : 'delete'](k); }, true);
  $('#facets').addEventListener('change', e => {
    const {k, v} = e.target.dataset, a = S.f[k], id = e.target.id;
    S.f[k] = e.target.checked ? [...a, v] : a.filter(x => x !== v); S.n = 30; draw(); document.getElementById(id)?.focus();
  });
  $('#active').addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.k) S.f[b.dataset.k] = S.f[b.dataset.k].filter(x => x !== b.dataset.v); else { S.f = fresh().f; }
    S.n = 30; draw(); $('#count').scrollIntoView({block: 'nearest'});
  });
  draw();
};
let shown = [];
const draw = () => {
  const base = found(); shown = base.filter(d => passes(d));
  $('main h1').textContent = S.f.t.length === 1 ? themeName[S.f.t[0]] : 'All datasets';
  $('#count').textContent = `${shown.length} dataset${shown.length === 1 ? '' : 's'}`; $('#msg').textContent = '';
  $('#facets').innerHTML = FACETS.map(([k, name, vals]) => {
    const pool = base.filter(d => passes(d, k));
    return `<details class="grp" data-g="${k}" ${openGroups.has(k) || S.f[k].length ? 'open' : ''}><summary>${name}</summary>${vals.map((v, i) => { const c = pool.filter(d => d[k] === v).length, on = S.f[k].includes(v);
      return `<label class="${c || on ? '' : 'zero'}"><input type="checkbox" id="f-${k}-${i}" data-k="${k}" data-v="${esc(v)}" ${on ? 'checked' : ''}><span>${esc(label(k, v))}</span><em>${c}</em></label>`; }).join('')}</details>`; }).join('');
  $('#quick').querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', isOn(QUICK[b.dataset.i][1])));
  const on = FACETS.flatMap(([k]) => S.f[k].map(v => [k, v]));
  $('.filters > summary').textContent = on.length ? `Filters (${on.length} on)` : 'Filters';
  $('#active').innerHTML = on.map(([k, v]) => `<button data-k="${k}" data-v="${esc(v)}" aria-label="Remove filter ${esc(label(k, v))}">${esc(label(k, v))} ×</button>`).join('') + (on.length > 1 ? '<button>Clear all filters</button>' : '');
  $('#rows').innerHTML = shown.slice(0, S.n).map(d => row(d)).join('') ||
    '<div class="none"><p>Nothing matches. Try fewer words or remove a filter.</p><a class="btn" href="#gaps">Check the known data gaps</a></div>';
  $('#more').hidden = shown.length <= S.n; $('#more').style.display = shown.length <= S.n ? 'none' : ''; $('#more').textContent = `Show ${Math.min(30, shown.length - S.n)} more`;
  $('#csv').disabled = !shown.length;
};
const COLS = [['ID', 'id'], ['Dataset name', 'name'], ['Theme', 'theme'], ['Sub-theme', 'sub'], ['Description', 'desc'], ['Data provider', 'prov'], ['Direct access link', 'link'], ['Documentation', 'doc'],
  ['Geographic coverage', 'cov'], ['Spatial resolution', 'res'], ['Temporal coverage', 'temp'], ['Latest data year', 'latest'], ['Update frequency', 'upd'], ['Data format', 'fmt'], ['CRS', 'crs'], ['Accessibility class', 'cls'],
  ['How to get it', 'how'], ['Cost', 'cost'], ['Licence', 'lic'], ['Download free', 'dl'], ['Registration', 'reg'], ['Redistribution', 'red'], ['Modification', 'mod'], ['Commercial use', 'com'], ['Attribution', 'att'],
  ['Limits on derived products', 'der'], ['Limitations', 'lim'], ['Tamil Nadu availability', 'tn'], ['Finest level in the data', 'lvl'], ['Planning level it can support', 'plan'], ['Status', 'stat'], ['Evidence', 'ev'], ['Link check', 'chk'], ['Link checked on', 'chkd'], ['Remarks', 'rem']];
const csvCell = v => { v = String(v ?? ''); if (/^[=+\-@]/.test(v)) v = "'" + v; return '"' + v.replace(/"/g, '""') + '"'; };
const saveCsv = async () => {
  const text = '\ufeff' + [COLS.map(c => csvCell(c[0])), ...shown.map(d => COLS.map(c => csvCell(d[c[1]])))].map(r => r.join(',')).join('\r\n');
  const name = 'tamil-nadu-datasets.csv', msg = $('#msg');
  try {
    if (window.claude?.use) {
      const dl = await window.claude.use('downloads');
      if (!dl) { msg.textContent = 'Downloading is not available in this view.'; return; }
      await dl.save({filename: name, data: new Blob([text], {type: 'text/csv'})});
    } else {
      const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], {type: 'text/csv'})); a.download = name; a.click();
      setTimeout(() => URL.revokeObjectURL(a.href), 5000);
    }
  } catch { msg.textContent = 'The list was not saved.'; }
};

// ---- One dataset ----
const colour = v => /^(Yes|None|Permitted$)/.test(v) && !/non-commercial|after|\(/.test(v) ? 'good' : /^(No\b|Prohibited)/.test(v) && !/verified/.test(v) ? 'bad' : 'warn';
const link = u => webLink(u) ? `<a href="${esc(u)}" target="_blank" rel="noopener">${esc(u)}</a>` : esc(u || 'Not verified');
const linked = s => esc(s).replace(/https?:\/\/[^\s;,)]+/g, u => `<a href="${u}" target="_blank" rel="noopener">${u}</a>`);
const verdict = d => [
  d.dl === 'Yes' ? 'Free to download.' : /^Yes/.test(d.dl) ? 'Free to download once you have an account.' : d.dl === 'View only' ? 'You can view it online but not download it.' : /^No\b/.test(d.dl) && !/verified/.test(d.dl) ? 'Not a free download.' : 'Download terms are not simple; see below.',
  d.com === 'Permitted' ? 'Commercial use is allowed.' : /^Prohibited/.test(d.com) ? 'Commercial use is not allowed.' : d.com === 'Unclear' ? 'Nobody has confirmed whether commercial use is allowed.' : 'Commercial use has conditions.',
  /^Yes/.test(d.att) ? 'Credit the provider.' : ''].join(' ');
const detail = d => {
  const flags = [];
  if (d.chk2 === 'Failed when checked') flags.push(`The link or its dataset page did not work on ${day(d.chkd)}. ${d.chk}.`);
  else if (d.chk2 === 'Not confirmed live') flags.push(`The link was not confirmed in a browser. ${d.chk} (${day(d.chkd)}).`);
  if (d.ev2 !== 'Verified') flags.push(`${d.ev}. Read the provider page before you rely on this record.`);
  if (d.cls === 'Unknown / Unverified') flags.push('The licence is not confirmed. Get written permission before you publish or sell anything built on it.');
  if (/Uncertain|Impaired|Discontinued/.test(d.stat)) flags.push(`Dataset status: ${d.stat.toLowerCase()}.`);
  if (d.tn !== 'Fully available') flags.push(`Tamil Nadu: ${d.tn.toLowerCase()}.`);
  if (d.lt !== 'Direct page') flags.push(d.lt === 'Site entry page' ? 'The link opens the site’s entry page. You need to find the dataset from there.' : `The link opens a ${d.lt.toLowerCase()}.`);
  const uses = BEST.filter(b => b.id === d.id);
  const sim = D.filter(x => x !== d && x.t === d.t).map(x => [words(d.sub + ' ' + d.name).filter(w => w.length > 3 && has(x.hay, w)).length, x]).filter(x => x[0] > 1).sort((a, b) => b[0] - a[0]).slice(0, 5);
  const spec = (rows) => rows.map(([k, v]) => `<div><dt>${k}</dt><dd>${v}</dd></div>`).join('');
  show(`<section class="band det"><div class="crumb"><a href="#datasets" data-keep="1">Datasets</a> / <a href="#theme-${d.t.toLowerCase()}">${esc(themeName[d.t])}</a></div>
    <h1>${esc(d.name)}</h1><p class="lede">${esc(d.desc)}.</p><p class="sub">Provided by ${esc(d.prov)}</p><p class="verdict">${esc(verdict(d))}</p>
    <div class="acts"><a class="btn go" href="${esc(d.link)}" target="_blank" rel="noopener">Open the source page</a>${webLink(d.doc) ? `<a class="btn" href="${esc(d.doc)}" target="_blank" rel="noopener">Documentation</a>` : ''}<button class="btn" id="cite">Copy citation</button><button class="btn" id="copy">Copy record</button><span role="status" id="msg"></span></div>
    <p class="url">${esc(d.link)}</p>
    ${flags.length ? `<div class="flags"><h3 class="warn">Check before you use it</h3><ul>${flags.map(f => `<li>${esc(f)}</li>`).join('')}</ul></div>` : ''}</section>
  <section class="band lic"><h2>${esc(d.cls)}</h2><p class="sub">${esc(CLASSES[d.cls])}</p>
    <dl class="six">${[['Free to download?', d.dl], ['Commercial use?', d.com], ['May you share copies?', d.red], ['May you change it?', d.mod], ['Must you credit it?', d.att, 1], ['Need to register?', d.reg, 1]].map(([k, v, plain]) => `<div><dt>${k}</dt><dd class="${plain ? (/verified/.test(v) ? 'warn' : '') : colour(v)}">${esc(v)}</dd></div>`).join('')}</dl>
    <dl class="spec">${spec([['Licence', esc(d.lic)], ['Limits on products you make', esc(d.der)], ['Cost', esc(d.cost)], ['How to get it', esc(d.how)]])}</dl></section>
  <section class="band"><h2>Coverage and format</h2><dl class="spec">${spec([['Area covered', esc(d.cov)], ['In Tamil Nadu', esc(d.tn)], ['Resolution', esc(d.res)], ['Finest level in data', esc(d.lvl)], ['Planning level', `Can support ${esc(d.plan.toLowerCase())}`.replace('Can support not assessed', 'Not assessed')], ['Years covered', esc(d.temp)], ['Latest data year', esc(d.latest)], ['Updated', esc(d.upd)], ['Format', esc(d.fmt)], ['Coordinate system', esc(d.crs)], ['Status', esc(d.stat)], ['Record ID', esc(d.id)]])}</dl></section>
  <section class="band" style="padding-top:0"><div class="two"><div><h2>Limitations</h2><p class="sub">${esc(d.lim || 'None recorded')}</p>${d.rem ? `<h2 style="margin-top:24px">Notes</h2><p class="sub">${linked(d.rem)}</p>` : ''}
    <h2 style="margin-top:24px">How this record was checked</h2><p class="sub">${esc(d.ev)}. Link: ${esc(d.chk.replace(/^./, c => c.toLowerCase()))}, ${day(d.chkd)}.</p>
    ${d.alt ? `<h2 style="margin-top:24px">Other route or original source</h2><p class="sub" style="overflow-wrap:anywhere">${linked(d.alt)}</p>` : ''}</div>
    <div>${uses.length ? `<h2>Recommended for</h2><ul>${uses.map(u => `<li><a href="#best-${slug(u.app)}">${esc(u.app)}</a><small>${esc(u.why)}</small></li>`).join('')}</ul>` : ''}
    ${sim.length ? `<h2 ${uses.length ? 'style="margin-top:24px"' : ''}>Similar datasets</h2><ul>${sim.map(([, x]) => `<li><a href="#${x.id.toLowerCase()}">${esc(x.name)}</a><small>${esc(x.res)} · ${esc(x.cls)}</small></li>`).join('')}</ul>` : ''}</div></div></section>`);
  const copy = async t => { try { await navigator.clipboard.writeText(t); $('#msg').textContent = 'Copied'; } catch { $('#msg').textContent = 'Copying is blocked in this browser'; } };
  $('#cite').addEventListener('click', () => copy(`${d.prov}. ${d.name} [dataset]. ${d.link}. Accessed ${new Date().toLocaleDateString('en-GB', {day: 'numeric', month: 'long', year: 'numeric'})}.`));
  $('#copy').addEventListener('click', () => {
    const t = `${d.name}\nProvider: ${d.prov}\nLink: ${d.link}\nLicence: ${d.lic}\nAttribution: ${d.att}\nCommercial use: ${d.com}\nLink checked ${day(d.chkd)} (${d.id})`;
    copy(t);
  });
};

// ---- Best for, gaps, about ----
const best = s => {
  const app = APPS.find(a => slug(a) === s) || APPS[0], items = BEST.filter(b => b.app === app);
  show(`<section class="band"><h1>Best datasets for ${esc(/^(LULC|Urban Heat)/.test(app) ? app : app[0].toLowerCase() + app.slice(1))}</h1>
    <nav class="pick" aria-label="Applications">${APPS.map(a => `<a href="#best-${slug(a)}" ${a === app ? 'aria-current="page"' : ''}>${esc(a)}</a>`).join('')}</nav>
    <ol class="rank">${items.map(b => `<li>${row(byId.get(b.id.toLowerCase()), `<p style="color:var(--ink)">${esc(b.why)}.</p><p>Watch out: ${esc(b.watch[0].toLowerCase() === b.watch[0] || /^[A-Z]{2}|^(OSM|Chennai|Bhuvan|IMD|Tamil)/.test(b.watch) ? b.watch : b.watch[0].toLowerCase() + b.watch.slice(1))}.</p>`).replace('class="row"', 'class="row" style="padding:0;border:0"')}</li>`).join('')}</ol></section>`);
};
const gaps = () => show(`<section class="band"><h1>What Tamil Nadu is still missing</h1><p class="sub">${GAPS.length} gaps, ordered by how much each one holds back planning work. The priority is our judgement.</p>
  <div style="margin-top:16px">${['High', 'Medium', 'Low'].flatMap(p => GAPS.filter(g => g.pri === p)).map(g => `<article class="gap"><div><h3>${esc(g.gap)}</h3><small>${esc(themeName[g.theme[1] === '.' ? g.theme[0] : ''] || g.theme)} · <span class="${g.pri === 'High' ? 'bad' : 'warn'}">${esc(g.pri)} priority</span></small></div><div><b>What we found</b>${esc(g.found)}</div><div><b>What to do next</b>${esc(g.next)}</div></article>`).join('')}</div></section>`);
const about = () => show(`<section class="band"><h1>About this atlas</h1><div class="prose">
  <p style="margin-top:14px">The atlas records what geospatial data exists for Tamil Nadu, who provides it, and on what terms. It covers free, restricted and paid data. It holds descriptions and links, not the data files.</p>
  <h2>What the access labels mean</h2><dl>${Object.entries(CLASSES).map(([k, v]) => `<dt>${esc(k)}</dt><dd>${esc(v)}</dd>`).join('')}</dl>
  <h2>How records were checked</h2><p>Records were first checked on 24 December 2026. ${D.filter(d => d.chkd === '2026-12-26').length} of ${D.length} links were rechecked on 26 December 2026, some by reading a stored copy of the page, and each dataset page shows its own date. No dataset was downloaded or tested. “Not verified” means the provider page did not state the detail or it could not be confirmed.</p>
  <dl><dt>Verified</dt><dd>A source page, a live site, or a curated catalogue record was read. The dataset page says which one.</dd><dt>Partly verified</dt><dd>Found in search results or a portal list only.</dd><dt>Not verified</dt><dd>Kept because it matters. Nothing about it could be confirmed.</dd></dl>
  <h2>How the planning level is set</h2><p>Grid cells of 100 m or finer can support work at village or ward level, up to 1 km at taluk or block level, and up to 12 km at district level. Coarser grids suit the State as a whole. Tables use their own reporting unit. This shows what the grid size allows, not how accurate the data is locally.</p>
  <h2>Earth Engine records</h2><p>Earth Engine is free for non-commercial work and paid for commercial work. The licence of the data itself is set by its provider and shown separately.</p>
  <h2>Community copies</h2><p>Some records point to volunteer copies of government layers. Where the government owner has not confirmed reuse rights, the record is marked Unknown / Unverified.</p>
  <h2>For other catalogues</h2><p>The atlas files include <code>catalog.jsonld</code>, the same records in DCAT, the W3C standard that data portals use to exchange listings.</p></div></section>`);

// ---- Pages follow the address after # ----
const scrolls = {}; let here = null;
const route = () => {
  const h = location.hash.slice(1) || 'home';
  if (h === 'main') { main.focus(); return; }
  if (here) scrolls[here] = scrollY;
  let nav = 'datasets';
  if (byId.has(h)) detail(byId.get(h));
  else if (/^theme-[a-l]$/.test(h)) { const k = h.slice(-1).toUpperCase(); if (here !== h && !(S.f.t.length === 1 && S.f.t[0] === k)) { S = fresh(); S.f.t = [k]; } list(); }
  else if (h === 'datasets') list();
  else if (/^best(-|$)/.test(h)) { best(h.slice(5)); nav = 'best'; }
  else if (h === 'gaps') { gaps(); nav = h; } else if (h === 'about') { about(); nav = h; }
  else { home(); nav = 'home'; }
  document.querySelectorAll('header nav a').forEach(a => a.dataset.nav === nav ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
  const d = byId.get(h); document.title = (d ? d.name + ' · ' : '') + 'Tamil Nadu Geospatial Data Atlas';
  const back = popping; popping = false;
  if (here !== h || back) scrollTo(0, back ? scrolls[h] || 0 : 0);
  if (here && here !== h) main.focus({preventScroll: true});
  here = h;
};
let popping = false, clicked = false;
addEventListener('click', e => {
  const a = e.target.closest?.('a[href^="#"],button[data-q]'); if (!a) return; clicked = true; setTimeout(() => clicked = false, 300);
  if (a.id === 'skip') { e.preventDefault(); main.focus(); return; }
  const t = a.dataset, go = o => { e.preventDefault(); openList(o); };
  if (t.q !== undefined) go({q: t.q});
  else if (t.cls) go({f: {cls: [t.cls]}});
  else if (t.ev) go({f: {ev2: ['Partly verified', 'Not verified']}});
  else if (t.wide) go({f: {tn: ['Fully available'], plan: DETAILED}});
  else if (t.fail) go({f: {chk2: ['Failed when checked']}});
  else if (t.nav === 'datasets') go({});
});
addEventListener('hashchange', () => { popping = !clicked; route(); });
addEventListener('keydown', e => {
  if (e.key === '/' && !/INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName)) { const i = $('input[type=search]'); if (i) { e.preventDefault(); i.focus(); } }
});
const hot = window.claude?.hot;
hot?.snapshot?.(() => ({S}));
const start = o => { if (o?.S?.f) S = {...fresh(), ...o.S}; route(); };
if (hot?.ready) hot.ready(start); else start(hot?.data);
}
