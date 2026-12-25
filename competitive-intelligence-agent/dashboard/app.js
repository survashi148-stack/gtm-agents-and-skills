/* Demo dashboard. Reads window.DEMO (fictional data) and draws every tab. No network calls. */
(function () {
  const D = window.DEMO;
  const $ = (id) => document.getElementById(id);
  const el = (tag, attrs, text) => {
    const e = document.createElement(tag);
    if (attrs) for (const k in attrs) e.setAttribute(k, attrs[k]);
    if (text != null) e.textContent = text;
    return e;
  };
  const REG = { us: 'US', uki: 'UK and Ireland', anz: 'Australia and NZ' };
  const FEED_TABS = ['News and announcements', 'Releases', 'Pricing and partners', 'Content and webinars', 'Events', 'Hiring', 'Reviews and analysts', 'Security and certifications', 'Marketplaces and signals'];
  const GROUPS = {
    summary: [['overview', 'Overview and this week']],
    scope: [['scope', 'Scope and watchlists']],
    compare: [['compare', 'Compare'], ['landscape', 'Landscape'], ['competitor', 'Competitor drill-down']],
    signals: [['feed:Recent moves', 'Recent moves']].concat(FEED_TABS.map((t) => ['feed:' + t, t])),
    method: [['scoring', 'Scoring logic'], ['parameters', 'Parameters'], ['sources', 'Sources and gaps']],
  };
  const st = { group: 'summary', tab: 'overview', region: 'all', type: 'all', pick: null, mapPick: null };

  const visible = () => D.players.filter((p) =>
    (st.type === 'all' || p.relationship === st.type) &&
    (st.region === 'all' || ['yes', 'partial'].includes(p.regions[st.region])));
  const scored = () => visible().filter((p) => p.score != null).sort((a, b) => a.rank - b.rank);
  const name = (slug) => (D.players.find((p) => p.slug === slug) || {}).name || slug;
  const pill = (lvl) => el('span', { class: 'pill ' + lvl }, lvl);
  const mark = (v) => el('span', { class: v === 1 ? 'yes' : v === 0.5 ? 'part' : 'no' }, v === 1 ? 'Yes' : v === 0.5 ? 'Partly' : 'Not found');
  const fmt = (v) => (v == null ? 'not found' : v.toFixed(2));

  function table(headers, rows) {
    const t = el('table');
    const tr = el('tr');
    headers.forEach((h) => tr.appendChild(el('th', null, h)));
    const th = el('thead'); th.appendChild(tr); t.appendChild(th);
    const tb = el('tbody');
    rows.forEach((r) => {
      const row = el('tr');
      r.forEach((c) => { const td = el('td'); if (c instanceof Node) td.appendChild(c); else td.textContent = c == null ? '' : String(c); row.appendChild(td); });
      tb.appendChild(row);
    });
    t.appendChild(tb);
    return t;
  }
  const nameBtn = (p) => {
    const b = el('button', { type: 'button', class: 'ci-namelink' }, p.name + (p.found === 3 ? ' †' : ''));
    b.addEventListener('click', () => { st.pick = p.slug; go('compare', 'competitor'); });
    return b;
  };

  // ---------- navigation
  function drawTabs() {
    document.querySelectorAll('[data-group-btn]').forEach((b) => {
      const on = b.getAttribute('data-group-btn') === st.group;
      b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on));
    });
    const nav = $('tabs');
    nav.replaceChildren(...GROUPS[st.group].map(([id, label]) => {
      const b = el('button', { class: 'ci-tab', role: 'tab', 'aria-selected': String(id === st.tab) }, label);
      b.addEventListener('click', () => go(st.group, id));
      return b;
    }));
    const sec = st.tab.startsWith('feed:') ? 'feed' : st.tab;
    document.querySelectorAll('section[data-tab]').forEach((s) => { s.hidden = s.getAttribute('data-tab') !== sec; });
  }
  function go(group, tab) { st.group = group; st.tab = tab; drawTabs(); drawAll(); }
  document.querySelectorAll('[data-group-btn]').forEach((b) => b.addEventListener('click', () => {
    const g = b.getAttribute('data-group-btn'); go(g, GROUPS[g][0][0]);
  }));
  $('f-region').addEventListener('change', (e) => { st.region = e.target.value; drawAll(); });
  $('f-type').addEventListener('change', (e) => { st.type = e.target.value; drawAll(); });

  // ---------- summary
  function drawOverview() {
    const s = scored();
    const top = s[0];
    const rising = s.filter((p) => p.trend === 'up');
    $('takeaway').textContent = top
      ? `${top.name} is the biggest threat at ${top.score.toFixed(1)} of 5, and ${rising.length} rival${rising.length === 1 ? ' is' : 's are'} rising this week.`
      : 'No scored rival matches these filters.';
    const b = $('brief'); b.replaceChildren(el('h2', null, 'One-minute summary'));
    const ul = el('ul');
    const big = D.signals.slice().sort((a, b) => b.impact - a.impact)[0];
    [top && `${top.name} leads the threat board (${top.level}, trend ${top.trend}).`,
      big && `Biggest move: ${big.headline} (impact ${big.impact} of 5).`,
      `${D.actions.length} actions this week, each with an owner and a due date.`].filter(Boolean)
      .forEach((t) => ul.appendChild(el('li', null, t)));
    b.appendChild(ul);
    const k = [[String(D.players.length), 'Players in this demo (65+ in the real build)', 'landscape', 'compare'],
      [String(s.length), 'Rivals with a data-backed threat score', 'scoring', 'method'],
      [String(rising.length), 'Rivals with a rising threat', 'overview', 'summary'],
      [String(D.signals.length), 'GTM signals this week', 'feed:Recent moves', 'signals'],
      ['1,500+', 'Sources in the real source registry', 'sources', 'method']];
    $('kpis').replaceChildren(...k.map(([n, l, tab, g]) => {
      const c = el('div', { class: 'ci-card ci-kpi ci-clickable', role: 'button', tabindex: '0' });
      c.append(el('div', { class: 'num' }, n), el('div', { class: 'lbl' }, l));
      c.addEventListener('click', () => go(g, tab));
      return c;
    }));
    // heatmap
    const h = el('div', { class: 'heat', style: 'grid-template-columns:minmax(120px,1.4fr) repeat(4,minmax(60px,1fr))' });
    ['Rival', 'Overall', 'US', 'UK and Ireland', 'Australia and NZ'].forEach((t) => h.appendChild(el('div', { class: 'muted' }, t)));
    const shade = (v) => `background:color-mix(in srgb, var(--color-accent) ${Math.round(((v - 1) / 4) * 70) + 8}%, var(--color-panel))`;
    s.forEach((p) => {
      const n = el('div'); n.appendChild(nameBtn(p)); n.appendChild(document.createTextNode(' ')); n.appendChild(pill(p.level)); h.appendChild(n);
      [p.score, p.region_scores.us, p.region_scores.uki, p.region_scores.anz].forEach((v) => h.appendChild(el('div', { class: 'cell', style: shade(v) }, v.toFixed(1))));
    });
    $('heatmap').replaceChildren(h);
    drawMap(s);
    const by = new Map(D.players.map((p) => [p.slug, p.score || 0]));
    const acts = D.actions.slice().sort((a, b) => (by.get(b.slug) || 0) - (by.get(a.slug) || 0));
    $('actions').replaceChildren(table(['#', 'Action', 'Rival', 'Owner', 'Due'], acts.map((a, i) => [String(i + 1), a.action, name(a.slug), a.owner, a.due])));
  }

  function drawMap(s) {
    const W = 520, H = 400, m = 40, NS = 'http://www.w3.org/2000/svg';
    const svg = document.createElementNS(NS, 'svg'); svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
    const sx = (v) => m + (v / 10) * (W - 2 * m), sy = (v) => H - m - (v / 10) * (H - 2 * m);
    const add = (tag, a, text) => { const e = document.createElementNS(NS, tag); for (const k in a) e.setAttribute(k, a[k]); if (text) e.textContent = text; svg.appendChild(e); return e; };
    add('rect', { x: m, y: m, width: W - 2 * m, height: H - 2 * m, fill: 'none', stroke: 'var(--cds-chart-axis)' });
    add('line', { x1: sx(5), x2: sx(5), y1: m, y2: H - m, stroke: 'var(--cds-chart-reference)', 'stroke-dasharray': '4 4' });
    add('line', { x1: m, x2: W - m, y1: sy(5), y2: sy(5), stroke: 'var(--cds-chart-reference)', 'stroke-dasharray': '4 4' });
    add('text', { x: W / 2, y: H - 8, 'text-anchor': 'middle', class: 'axis-label', fill: 'var(--cds-text-secondary)', 'font-size': 12 }, 'Client workflow checklist, 0 to 10 →');
    add('text', { x: 12, y: H / 2, transform: `rotate(-90 12 ${H / 2})`, 'text-anchor': 'middle', fill: 'var(--cds-text-secondary)', 'font-size': 12 }, 'Governance checklist, 0 to 10 →');
    s.forEach((p, i) => {
      const g = document.createElementNS(NS, 'g'); g.setAttribute('tabindex', '0'); g.setAttribute('role', 'button');
      g.setAttribute('aria-label', `${p.name}: workflow ${p.pos_x}, governance ${p.pos_y}, threat ${p.score.toFixed(1)}`);
      g.style.cursor = 'pointer';
      const c = document.createElementNS(NS, 'circle');
      c.setAttribute('cx', sx(p.pos_x)); c.setAttribute('cy', sy(p.pos_y)); c.setAttribute('r', 4 + p.score * 2.2);
      c.setAttribute('fill', `var(--c${(i % 6) + 1})`); c.setAttribute('fill-opacity', '0.75');
      c.setAttribute('stroke', st.mapPick === p.slug ? 'var(--color-fg)' : 'none'); c.setAttribute('stroke-width', '2');
      const t = document.createElementNS(NS, 'text');
      t.setAttribute('x', sx(p.pos_x) + 8 + p.score * 2); t.setAttribute('y', sy(p.pos_y) + 4); t.setAttribute('font-size', '11'); t.setAttribute('fill', 'var(--color-fg)');
      t.textContent = p.name;
      g.append(c, t);
      const pickIt = () => { st.mapPick = p.slug; drawOverview(); };
      g.addEventListener('click', pickIt); g.addEventListener('keydown', (e) => { if (e.key === 'Enter') pickIt(); });
      svg.appendChild(g);
    });
    $('posmap').replaceChildren(svg);
    const p = D.players.find((x) => x.slug === st.mapPick);
    if (!p) return;
    const box = $('mapdetail');
    box.replaceChildren(el('p', null, `${p.name}: client workflow ${p.pos_x} of 10, governance ${p.pos_y} of 10, threat ${p.score.toFixed(2)} (${p.level}).`));
    const rows = D.wf.map((k) => ['Client workflow', k, mark(p.wf[k]), 'Example source (fictional)'])
      .concat(D.gov.map((k) => ['Governance', k, mark(p.gov[k]), 'Example source (fictional)']));
    const t = table(['Checklist', 'Item', 'Found', 'Source'], rows); t.classList.add('chk');
    const w = el('div', { class: 'ci-tablewrap' }); w.appendChild(t); box.appendChild(w);
    box.appendChild(el('p', { class: 'muted' }, '"Not found" means the vendor\'s own site did not show it, which is not proof it is missing.'));
  }

  // ---------- scope
  function drawScope() {
    const tiers = [[1, 'Weekly watchlist (tier 1)', 'Rated on the threat board every week.'], [2, 'Monthly (tier 2)', 'Checked in the monthly round-up.'], [3, 'Quarterly (tier 3)', 'Re-checked at the quarterly landscape refresh.']];
    const cards = tiers.map(([t, h, note]) => {
      const c = el('div', { class: 'ci-card' }); c.append(el('h2', null, h), el('p', { class: 'muted' }, note));
      const ul = el('ul'); visible().filter((p) => p.tier === t && p.relationship !== 'complementary').forEach((p) => ul.appendChild(el('li', null, `${p.name} · ${p.relationship}, ${p.scope}`))); c.appendChild(ul);
      return c;
    });
    const eco = el('div', { class: 'ci-card' }); eco.append(el('h2', null, 'Partners, not competitors'), el('p', { class: 'muted' }, 'Ecosystem platforms, integrations and identity checks. Tracked for partner impact, never given a battlecard.'));
    const ul = el('ul'); D.players.filter((p) => p.relationship === 'complementary').forEach((p) => ul.appendChild(el('li', null, `${p.name}: ${p.one_liner}`))); eco.appendChild(ul);
    $('scope').replaceChildren(...cards, eco);
  }

  // ---------- compare
  function drawCompare() {
    const s = visible().filter((p) => p.caps);
    $('matrix').replaceChildren(table(['Capability'].concat(s.map((p) => p.name)), D.caps.map((c) => [c].concat(s.map((p) => mark(p.caps[c]))))));
    const rels = ['direct', 'indirect', 'complementary'], groups = ['Horizontal', 'Data rooms', 'Vertical'];
    const grp = (p) => (p.category === 'data-room' ? 'Data rooms' : p.scope === 'vertical' ? 'Vertical' : 'Horizontal');
    const v = visible();
    $('landcounts').replaceChildren(table([''].concat(rels.map((r) => r[0].toUpperCase() + r.slice(1)), ['Total']),
      groups.map((g) => { const row = rels.map((r) => v.filter((p) => grp(p) === g && p.relationship === r).length); return [g].concat(row.map(String), [String(row.reduce((a, b) => a + b, 0))]); })));
    $('landlist').replaceChildren(table(['Player', 'Type', 'Scope', 'Category', 'US', 'UKI', 'ANZ', 'Tier'],
      v.map((p) => [p.score != null ? nameBtn(p) : p.name, p.relationship, p.vertical || p.scope, p.category, p.regions.us, p.regions.uki, p.regions.anz, String(p.tier)])));
    const opts = D.players.filter((p) => p.score != null);
    if (!st.pick) st.pick = opts[0].slug;
    $('pick').replaceChildren(...opts.map((p) => new Option(p.name, p.slug)));
    $('pick').value = st.pick;
    const p = D.players.find((x) => x.slug === st.pick);
    const box = $('profile');
    box.replaceChildren(el('h2', null, p.name), el('p', null, p.one_liner));
    const f = el('p'); f.append(pill(p.level), document.createTextNode(` Threat ${p.score.toFixed(2)} of 5 · rank ${p.rank} · trend ${p.trend} · ${p.relationship}, ${p.vertical || p.scope} · regions US ${p.regions.us}, UKI ${p.regions.uki}, ANZ ${p.regions.anz}`)); box.appendChild(f);
    box.appendChild(el('h3', null, 'Inputs behind the score'));
    const w1 = el('div', { class: 'ci-tablewrap' });
    w1.appendChild(table(['Input', 'Value 0 to 1', 'What was measured'], [
      ['Capability overlap', fmt(p.inputs.overlap), `${Object.values(p.caps).reduce((a, b) => a + b, 0)} of ${D.caps.length} capabilities shown on its pages`],
      ['Regional overlap', fmt(p.inputs.region), 'Presence in US, UKI and ANZ (yes 1, partial 0.5, no or unknown 0)'],
      ['Announcements, 90 days', fmt(p.inputs.momentum), p.announcements == null ? 'No dated newsroom could be read: not found, not guessed' : `${p.announcements} announcements ÷ highest count ${D.max_announcements}`],
      ['Search reach', fmt(p.inputs.reach), `Domain rating ${p.domain_rating} ÷ 100`]]));
    box.appendChild(w1);
    box.appendChild(el('h3', null, 'Moves'));
    const mv = D.signals.filter((s) => s.slug === p.slug);
    const w2 = el('div', { class: 'ci-tablewrap' });
    w2.appendChild(mv.length ? table(['When', 'Kind', 'Region', 'Move', 'Impact'], mv.map((s) => [s.at, s.tab, s.region, s.headline, String(s.impact)])) : el('p', { class: 'muted' }, 'No moves this week.'));
    box.appendChild(w2);
  }
  $('pick').addEventListener('change', (e) => { st.pick = e.target.value; drawCompare(); });

  // ---------- signals
  function drawFeed() {
    const kind = st.tab.slice(5);
    const rmap = { US: 'us', UKI: 'uki', ANZ: 'anz' };
    const vis = new Set(visible().map((p) => p.slug));
    const rows = D.signals.filter((s) => (kind === 'Recent moves' || s.tab === kind) && vis.has(s.slug) && (st.region === 'all' || rmap[s.region] === st.region))
      .sort((a, b) => b.at.localeCompare(a.at));
    $('feedtitle').textContent = kind;
    $('feednote').textContent = 'In the real build these refresh hourly from rivals\' newsrooms, release notes, pricing, job boards, review sites and trade press. Here every item is fictional.';
    $('feed').replaceChildren(rows.length ? table(['When', 'Rival', 'Region', 'Signal', 'Impact 1 to 5', 'Source'],
      rows.map((s) => [s.at, s.player, s.region, s.headline, String(s.impact), s.source])) : el('p', { class: 'muted' }, 'Nothing matches these filters.'));
  }

  // ---------- method
  function rankRange(all, p) {
    const ids = ['overlap', 'region', 'momentum', 'reach'];
    const ranks = ids.map((drop) => {
      const sc = (x) => { const v = ids.filter((i) => i !== drop).map((i) => x.inputs[i]).filter((v) => v != null); return 1 + 4 * v.reduce((a, b) => a + b, 0) / v.length; };
      const order = all.slice().sort((a, b) => (a.found < 4) - (b.found < 4) || sc(b) - sc(a));
      return order.findIndex((x) => x.slug === p.slug) + 1;
    });
    const lo = Math.min(...ranks), hi = Math.max(...ranks);
    return lo === hi ? String(lo) : `${lo} to ${hi}`;
  }
  function drawMethod() {
    const all = D.players.filter((p) => p.score != null).sort((a, b) => a.rank - b.rank);
    const s = scored();
    $('model').replaceChildren(table(['Rank', 'Rival', 'Overlap', 'Regions', 'Announcements', 'Reach', 'Score', 'Level', 'Rank if one input left out'],
      s.map((p) => [String(p.rank), nameBtn(p), fmt(p.inputs.overlap), fmt(p.inputs.region), fmt(p.inputs.momentum), fmt(p.inputs.reach), p.score.toFixed(2), pill(p.level), p.found === 4 ? rankRange(all.filter((x) => x.found === 4), p) : '3 of 4 inputs'])));
    $('params').replaceChildren(table(['Parameter group', 'Examples', 'Refresh', 'Used in the score?'], [
      ['Capabilities', 'Portal, requests, e-signature, workflow, data room, governance', 'Quarterly, and on any release', 'Yes: capability overlap'],
      ['Presence', 'Regional sites, local hosting, app-store listings, local pricing', 'Monthly', 'Yes: regional overlap'],
      ['Announcements', 'Newsroom and wire releases', 'Hourly', 'Yes: count in last 90 days'],
      ['Search reach', 'Domain rating', 'Monthly', 'Yes: reach'],
      ['Releases', 'Release notes and changelogs', 'Hourly', 'Context'],
      ['Pricing and partners', 'Plan changes, marketplace listings, integrations', 'Daily', 'Context'],
      ['Hiring', 'Sales and product roles by region', 'Daily', 'Context'],
      ['Reviews and analysts', 'Ratings, review themes, public analyst summaries', 'Weekly', 'Context'],
      ['Security and certifications', 'Trust pages, certifications, government authorisations', 'Weekly', 'Positioning map'],
      ['Events and content', 'Webinars, sponsorships, comparison pages', 'Daily', 'Context']]));
    $('sources').replaceChildren(table(['Source group', 'Swept', 'Showing news', 'Read in full', 'Unreachable'], [
      ['Competitor sites, release notes and pricing', '120', '14', '38', '3'],
      ['Niche tech and channel press', '40', '6', '9', '1'],
      ['Regional trade press (US, UKI, ANZ)', '60', '8', '12', '2'],
      ['Analysts and market reports (public summaries)', '20', '2', '4', '5'],
      ['Reviews, marketplaces and company data', '45', '5', '10', '4']]));
  }

  function drawAll() {
    $('filtercount').textContent = `${visible().length} of ${D.players.length} players shown`;
    if (st.tab === 'overview') drawOverview();
    else if (st.tab === 'scope') drawScope();
    else if (['compare', 'landscape', 'competitor'].includes(st.tab)) drawCompare();
    else if (st.tab.startsWith('feed:')) drawFeed();
    else drawMethod();
  }
  drawTabs();
  drawAll();
})();
