'use strict';

const catalogue = JSON.parse(document.querySelector('#data').textContent);
const search = document.querySelector('#search');
const domain = document.querySelector('#domain');
const ring = document.querySelector('#ring');
const results = document.querySelector('#results');
const count = document.querySelector('#count');
const domainNames = new Map(catalogue.domains.map(item => [item.id, item.name]));
const rings = ['Adopt', 'Trial', 'Assess', 'Hold'];
document.querySelector('#snapshot-count').textContent = Object.keys(catalogue.assessments).length;
document.querySelector('#domain-count').textContent = new Set(catalogue.radar.map(item => item.category_id)).size;

const radarByAssessment = new Map(catalogue.radar.map(item => [item.assessment_id, item]));
const records = catalogue.tools.flatMap(tool => {
  const versions = Object.values(catalogue.assessments).filter(item => item.tool_id === tool.id);
  if (!versions.length) return [{tool, domains: tool.category_ids}];
  return versions.map(assessment => {
    const entry = radarByAssessment.get(assessment.id);
    return {tool, entry, assessment, domains: entry ? [entry.category_id] : tool.category_ids};
  });
});

function recommendation(record) {
  return record.entry?.ring ?? record.assessment?.recommendation ?? 'Unassessed';
}

for (const [id, name] of domainNames) {
  domain.add(new Option(name, id));
  const legend = document.querySelector('#radar-domains');
  add(legend, 'dt', id);
  add(legend, 'dd', name);
}
for (const value of rings) ring.add(new Option(value));
ring.add(new Option('Ohne Bewertung', 'Unassessed'));

function add(parent, tag, content) {
  const element = document.createElement(tag);
  element.textContent = content;
  parent.append(element);
  return element;
}

function renderRecord(record) {
  const {tool, entry, assessment, domains} = record;
  const article = document.createElement('article');
  if (assessment) {
    article.id = 'snapshot-' + assessment.id;
    article.tabIndex = -1;
  }
  const top = document.createElement('div');
  top.className = 'card-header';
  article.append(top);
  const marker = add(top, 'span', tool.name.slice(0, 1));
  marker.className = 'card-icon';
  marker.setAttribute('aria-hidden', 'true');
  const identity = add(top, 'div', '');
  add(identity, 'h3', tool.name);
  add(identity, 'span', assessment ? recommendation(record) : 'Ohne Bewertung').className = 'badge';
  add(article, 'p', domains.map(id => domainNames.get(id)).join(' · ')).className = 'muted';
  if (!assessment) return article;

  add(article, 'p', assessment.scenario).lang = 'en';
  add(article, 'p', entry?.rationale ?? assessment.decision_basis).lang = 'en';
  const detail = document.createElement('details');
  article.append(detail);
  add(detail, 'summary', 'Evidenz und Voraussetzungen für Trial');
  const blockers = add(detail, 'ul', '');
  for (const blocker of entry?.blockers ?? assessment.limitations) add(blockers, 'li', blocker).lang = 'en';
  if (entry?.review_trigger) add(detail, 'p', entry.review_trigger).lang = 'en';
  add(detail, 'p', 'Bewertungsdatum: ' + assessment.date +
    (entry ? ' · Nächste Prüfung: ' + entry.next_review : '') +
    ' · Konfidenz: ' + assessment.confidence).className = 'muted';
  if (assessment.criteria.length) {
    add(detail, 'h4', 'Bewertungskriterien');
    const criteria = add(detail, 'dl', '');
    for (const criterion of assessment.criteria) {
      add(criteria, 'dt', criterion.value + ' · ' + criterion.indicator);
      const description = add(criteria, 'dd', '');
      const status = criterion.status.replaceAll('_', ' ');
      add(description, 'p', 'Ergebnis: ' + status + ' · Konfidenz: ' + criterion.confidence);
      add(description, 'p', 'Schwellenwert: ' + criterion.threshold);
      add(description, 'p', criterion.observation).lang = 'en';
    }
  }
  add(detail, 'h4', 'Öffentliche Quellen');
  const sources = add(detail, 'ul', '');
  for (const source of assessment.evidence) {
    const item = add(sources, 'li', '');
    const url = new URL(source.url);
    if (url.protocol === 'https:' || url.protocol === 'http:') {
      const sourceLink = add(item, 'a', source.title);
      sourceLink.href = url.href;
    } else {
      add(item, 'span', source.title);
    }
    add(item, 'span', ' · ' + source.grade + ' · ' + source.limitations);
  }
  const actions = add(detail, 'div', '');
  actions.className = 'card-actions';
  const link = add(actions, 'a', 'Bericht lesen (Englisch)');
  link.href = assessment.report;
  link.className = 'btn primary compact';
  const compare = add(actions, 'button', 'Zum Vergleich hinzufügen');
  compare.type = 'button';
  compare.className = 'btn secondary compact';
  compare.addEventListener('click', () => {
    if (!selectors.some(select => select.value === assessment.id)) {
      const slot = selectors.find(select => !select.value) ?? selectors[1];
      slot.value = assessment.id;
    }
    renderComparison();
    const next = selectors.find(select => !select.value);
    const target = next ?? comparison;
    target.focus();
    target.scrollIntoView({block: 'center'});
  });

  return article;
}

function svgNode(parent, tag, attributes) {
  const node = document.createElementNS('http://www.w3.org/2000/svg', tag);
  for (const [key, value] of Object.entries(attributes)) node.setAttribute(key, value);
  parent.append(node);
  return node;
}

function renderRadar(matching) {
  const chart = document.querySelector('#radar-chart');
  const legend = document.querySelector('#radar-list');
  chart.replaceChildren();
  legend.replaceChildren();
  const plotted = matching.filter(record => record.entry);
  const mid = 220;
  const radius = 174;
  const spacing = radius / rings.length;
  const sector = (Math.PI * 2) / domainNames.size;
  const keys = [...domainNames.keys()];
  const positions = [];
  const polar = (angle, distance) => [mid + Math.cos(angle) * distance, mid + Math.sin(angle) * distance];

  [...rings].reverse().forEach((value, i) => svgNode(chart, 'circle', {
    cx: mid, cy: mid, r: radius - i * spacing, class: 'radar-ring ring-' + value.toLowerCase(),
  }));
  keys.forEach((key, index) => {
    const angle = -Math.PI / 2 + index * sector;
    const [x2, y2] = polar(angle - sector / 2, radius);
    svgNode(chart, 'line', {x1: mid, y1: mid, x2, y2, class: 'radar-sector'});
    const [x, y] = polar(angle, radius + 24);
    svgNode(chart, 'text', {x, y, class: 'radar-domain'}).textContent = key;
  });

  for (const record of plotted) {
    const {entry, assessment, tool} = record;
    const label = tool.name + ' · ' + entry.category_id + ' · ' + entry.ring + ' · ' + assessment.date;
    const target = '#snapshot-' + assessment.id;
    const row = add(legend, 'li', '');
    add(row, 'a', label).href = target;
    const center = -Math.PI / 2 + keys.indexOf(entry.category_id) * sector;
    const distance = (rings.indexOf(entry.ring) + 0.63) * spacing;
    const point = [0, -0.23, 0.23].map(offset => polar(center + sector * offset, distance))
      .find(([x, y]) => positions.every(([px, py]) => Math.hypot(x - px, y - py) >= 20));
    if (!point) continue;
    positions.push(point);
    const anchor = svgNode(chart, 'a', {href: target, 'aria-label': label, class: 'radar-point'});
    svgNode(anchor, 'title', {}).textContent = label;
    svgNode(anchor, 'circle', {cx: point[0], cy: point[1], r: 8});
  }
  for (const link of [...chart.querySelectorAll('a'), ...legend.querySelectorAll('a')]) {
    link.addEventListener('click', () => {
      const card = document.getElementById(link.getAttribute('href').slice(1));
      card.querySelector('details').open = true;
      card.focus({preventScroll: true});
    });
  }
  document.querySelector('#radar-empty').hidden = plotted.length !== 0;
  document.querySelector('#radar-overflow').hidden = positions.length === plotted.length;
}

function render() {
  const tokens = search.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  const matching = records.filter(record => {
    const text = [record.tool.name, record.tool.vendor, ...record.tool.aliases,
      record.assessment?.scenario, ...record.domains.map(id => domainNames.get(id))].join(' ').toLowerCase();
    return tokens.every(token => text.includes(token)) &&
      (!domain.value || record.domains.includes(domain.value)) &&
      (!ring.value || recommendation(record) === ring.value);
  });
  count.textContent = matching.length + ' von ' + records.length + ' Katalogeinträgen';
  results.replaceChildren(...matching.map(renderRecord));
  if (!matching.length) add(results, 'p', 'Keine Einträge entsprechen diesen Filtern.');
  renderRadar(matching);
}

search.addEventListener('input', render);
domain.addEventListener('change', render);
ring.addEventListener('change', render);
document.querySelector('#reset').addEventListener('click', () => {
  search.value = domain.value = ring.value = '';
  render();
  search.focus();
});
render();

const initialCard = document.getElementById(location.hash.slice(1));
if (initialCard?.matches('#results article')) {
  initialCard.querySelector('details').open = true;
}

const selectors = ['#compare-first', '#compare-second'].map(id => document.querySelector(id));
const comparableRecords = records.filter(record => record.assessment);
const comparison = document.querySelector('#comparison-result');
for (const select of selectors) {
  for (const record of comparableRecords) {
    select.add(new Option(record.tool.name + ' · ' + record.assessment.edition +
      ' · ' + record.assessment.date, record.assessment.id));
  }
  select.disabled = comparableRecords.length < 2;
  select.addEventListener('change', renderComparison);
}

function renderComparison() {
  comparison.replaceChildren();
  if (comparableRecords.length < 2) {
    comparison.textContent = 'Der Vergleich ist verfügbar, sobald zwei Bewertungen veröffentlicht sind.';
    return;
  }
  const pair = selectors.map(select => comparableRecords.find(record => record.assessment.id === select.value));
  if (!pair.every(Boolean) || pair[0] === pair[1]) {
    comparison.textContent = 'Wählen Sie zwei unterschiedliche Bewertungsstände aus.';
    return;
  }
  const table = add(comparison, 'table', '');
  const header = table.createTHead().insertRow();
  add(header, 'th', 'Entscheidungsmerkmal').scope = 'col';
  for (const record of pair) add(header, 'th', record.tool.name).scope = 'col';
  const body = table.createTBody();
  for (const [label, value] of [
    ['Bewertungsumfang', r => r.assessment.scenario], ['Fassung', r => r.assessment.edition],
    ['Datum', r => r.assessment.date], ['Empfehlung', recommendation],
    ['Konfidenz', r => r.assessment.confidence], ['Evidenzlücken', r => r.assessment.limitations.join(' ')],
  ]) {
    const row = body.insertRow();
    add(row, 'th', label).scope = 'row';
    for (const record of pair) add(row, 'td', value(record));
  }
}
renderComparison();
