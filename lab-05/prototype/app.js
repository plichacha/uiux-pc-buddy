'use strict';
// PC Buddy — Hi-Fi прототип (ПЗ5). Навігація через hash, без збирання.

const PARTS = [
  { id: 'r5-7600',  name: 'Ryzen 5 7600',   spec: '6 ядер / 12 потоків · 3,8–5,1 ГГц · AM5 · 65 Вт', socket: 'AM5',    price: 7600 },
  { id: 'r7-7700',  name: 'Ryzen 7 7700',   spec: '8 ядер / 16 потоків · 3,8–5,3 ГГц · AM5 · 65 Вт', socket: 'AM5',    price: 11900 },
  { id: 'i5-13400', name: 'Core i5-13400F', spec: '10 ядер / 16 потоків · 2,5–4,6 ГГц · LGA1700 · 65 Вт', socket: 'LGA1700', price: 7200 },
  { id: 'r5-5600',  name: 'Ryzen 5 5600',   spec: '6 ядер / 12 потоків · 3,5–4,4 ГГц · AM4 · 65 Вт', socket: 'AM4',    price: 4300 },
  { id: 'r5-8600g', name: 'Ryzen 5 8600G',  spec: '6 ядер / 12 потоків · 4,3–5,0 ГГц · AM5 · 65 Вт', socket: 'AM5',    price: 8400 },
];
const BOARD_SOCKET = 'AM5';

const TERMS = {
  socket:  ['Сокет', 'Гніздо на материнській платі, у яке вставляється процесор. Процесор і плата мають бути з однаковим сокетом (наприклад, AM5 або LGA1700).'],
  chipset: ['Чипсет', 'Набір мікросхем на материнській платі, який керує її можливостями: які процесори підтримує плата, скільки портів USB і слотів M.2.'],
  ram:     ['RAM (оперативна памʼять)', 'Швидка тимчасова памʼять для відкритих програм. Очищується після вимкнення ПК.'],
  tdp:     ['TDP', 'Скільки тепла (у ватах) виділяє процесор під навантаженням — від цього залежить, який кулер потрібен.'],
  ddr5:    ['DDR5', 'Сучасний тип оперативної памʼяті. Плата з сокетом AM5 працює лише з DDR5.'],
  gpu:     ['GPU (відеокарта)', 'Окремий процесор для графіки: малює зображення в іграх, 3D і відео.'],
};

const $ = (s) => document.querySelector(s);
let onlyCompatible = true;
let built = 3;
let lastAdded = null;

// ---------- маршрутизація ----------
function show(route) {
  const [screen, arg] = route.split('/');
  const id = document.getElementById(screen) ? screen : 'home';
  document.querySelectorAll('.screen').forEach((s) => s.classList.toggle('on', s.id === id));
  const navKey = id === 'detail' ? 'catalog' : id;
  document.querySelectorAll('[data-nav]').forEach((a) => a.classList.toggle('active', a.dataset.nav === navKey));
  hideTooltip();
  closeDialog();
  if (id === 'detail') renderDetail(arg || 'r5-7600');
  window.scrollTo(0, 0);
}
window.addEventListener('hashchange', () => show(location.hash.slice(1) || 'home'));

// ---------- каталог ----------
function renderList() {
  const items = PARTS.filter((p) => !onlyCompatible || p.socket === BOARD_SOCKET);
  $('#resultCount').textContent = `${items.length} з ${PARTS.length} результатів`;
  $('#list').innerHTML = items.map((p) => {
    const ok = p.socket === BOARD_SOCKET;
    return `<div class="list-item">
      <a class="ph" href="#detail/${p.id}" style="width:64px;height:64px;flex:none">${p.socket}</a>
      <div class="col g4 grow"><a class="title-m" href="#detail/${p.id}">${p.name}</a><span class="body-m">${p.spec}</span>
        <span class="badge ${ok ? 'ok' : 'no'}" style="align-self:flex-start">${ok ? '✓ Сумісний з платою B650' : '! Сокет ' + p.socket + ' не підходить до плати'}</span></div>
      <span class="title-l" style="width:120px;text-align:right">${p.price.toLocaleString('uk-UA')} ₴</span>
      <button class="btn btn-tonal btn-lg state" type="button" data-add="${p.id}" ${ok ? '' : 'disabled title="Несумісний сокет"'}>Додати</button>
    </div>`;
  }).join('');
}

$('#chipCompat').addEventListener('click', () => {
  onlyCompatible = !onlyCompatible;
  $('#chipCompat').classList.toggle('selected', onlyCompatible);
  renderList();
});

document.addEventListener('click', (e) => {
  const add = e.target.closest('[data-add]');
  if (add && !add.disabled) addPart(add.dataset.add);
});

function addPart(id) {
  const p = PARTS.find((x) => x.id === id);
  if (!p) return;
  lastAdded = p;
  built = Math.min(7, built + 1);
  $('#buildCount').textContent = `${built}/7`;
  snack(`${p.name} додано у «Мою збірку»`);
}

// ---------- картка деталі ----------
function renderDetail(id) {
  const p = PARTS.find((x) => x.id === id) || PARTS[0];
  const ok = p.socket === BOARD_SOCKET;
  $('#dTitle').textContent = p.name;
  $('#dName').textContent = p.name;
  $('#dPrice').textContent = `${p.price.toLocaleString('uk-UA')} ₴`;
  $('#dBadge').className = `badge ${ok ? 'ok' : 'no'}`;
  $('#dBadge').textContent = ok ? '✓ Сумісний з платою B650 (AM5)' : `! Сокет ${p.socket} не підходить до плати B650`;
  $('#dAdd').disabled = !ok;
  $('#dAdd').onclick = () => addPart(p.id);
  const [cores, freq, socket, tdp] = p.spec.split(' · ');
  $('#dSpecs').innerHTML = [['Ядра / потоки', cores, 'скільки задач процесор робить одночасно'], ['Частота', freq, 'швидкість одного ядра'],
    ['Сокет', socket, 'тип гнізда на платі'], ['TDP', tdp, 'скільки тепла відводити кулером']]
    .map(([k, v, h]) => `<div class="row g16" style="padding:12px 0;border-bottom:1px solid var(--outline-variant)"><span class="label-l" style="width:140px">${k}</span><span class="body-l" style="width:170px">${v}</span><span class="body-m">${h}</span></div>`).join('');
}

// ---------- підказка терміна (MD3 rich tooltip) ----------
function showTooltip(btn) {
  const [title, text] = TERMS[btn.dataset.term];
  $('#ttTitle').textContent = title;
  $('#ttText').textContent = text;
  const tt = $('#tooltip');
  const host = tt.parentElement.getBoundingClientRect();
  const r = btn.getBoundingClientRect();
  tt.style.left = `${r.left - host.left}px`;
  tt.style.top = `${r.bottom - host.top + 8}px`;
  tt.classList.add('on');
}
function hideTooltip() { $('#tooltip').classList.remove('on'); }
document.querySelectorAll('.term').forEach((t) => t.addEventListener('click', (e) => { e.stopPropagation(); showTooltip(t); }));
document.addEventListener('click', (e) => { if (!e.target.closest('#tooltip')) hideTooltip(); });
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') { hideTooltip(); closeDialog(); } });

// ---------- словник ----------
function renderTerms(query = '') {
  const q = query.trim().toLowerCase();
  const list = Object.entries(TERMS).filter(([, [t, d]]) => !q || t.toLowerCase().includes(q) || d.toLowerCase().includes(q));
  $('#terms').innerHTML = list.length
    ? list.map(([k, [t]]) => `<button class="list-item state" type="button" data-term-open="${k}" style="border:0;color:inherit;text-align:left;min-height:56px"><span class="title-m">${t}</span></button>`).join('')
    : '<p class="body-m">Нічого не знайдено. Спробуйте «RAM» або «сокет».</p>';
}
$('#q').addEventListener('input', (e) => renderTerms(e.target.value));
document.addEventListener('click', (e) => {
  const b = e.target.closest('[data-term-open]');
  if (!b) return;
  const [t, d] = TERMS[b.dataset.termOpen];
  $('#tcTitle').textContent = t;
  $('#tcText').textContent = d;
});

// ---------- snackbar ----------
let snackTimer;
function snack(text) {
  $('#snackText').textContent = text;
  $('#snack').classList.add('on');
  clearTimeout(snackTimer);
  snackTimer = setTimeout(() => $('#snack').classList.remove('on'), 4000);
}
$('#snackUndo').addEventListener('click', () => {
  if (lastAdded) { built = Math.max(0, built - 1); $('#buildCount').textContent = `${built}/7`; }
  $('#snack').classList.remove('on');
});

// ---------- діалог ----------
function openDialog(kind) {
  if (kind === 'about') {
    $('#dlgTitle').textContent = 'Про застосунок';
    $('#dlgBody').innerHTML = '<p class="body-l">PC Buddy v1.1.0 — застосунок для вивчення комплектуючих компʼютера.</p><p class="body-m">Автор: Нестерук Ірина · 2026</p>';
    $('#dlgOk').textContent = 'Зрозуміло';
  } else {
    $('#dlgTitle').textContent = 'Бюджет збірки';
    $('#dlgBody').innerHTML = '<div class="field on-container"><input type="text" value="' + $('#budgetVal').textContent + '" id="budget" inputmode="numeric"><label for="budget" style="background:var(--surface-container-high)">Бюджет, ₴</label><span class="support" id="budgetHelp">Ми підберемо деталі в межах цієї суми</span></div>';
    $('#dlgOk').textContent = 'Зберегти';
  }
  $('#scrim').classList.add('on');
}
function closeDialog() { $('#scrim').classList.remove('on'); }
$('#dlgOk').addEventListener('click', () => {
  const inp = $('#budget');
  if (!inp) { closeDialog(); return; }
  const n = parseInt(inp.value.replace(/\D/g, ''), 10);
  const field = inp.closest('.field');
  if (!n || n < 12900) {   // бюджет не може бути меншим за вже обрані деталі
    field.classList.add('is-error');
    $('#budgetHelp').textContent = 'Введіть суму від 12 900 ₴ — стільки вже коштують обрані деталі';
    $('#budgetHelp').classList.add('err');
    inp.focus(); return;
  }
  $('#budgetVal').textContent = n.toLocaleString('uk-UA').replace(/\u00a0/g, ' ');
  closeDialog(); snack('Бюджет збережено: ' + $('#budgetVal').textContent + ' ₴');
});
document.addEventListener('click', (e) => {
  const o = e.target.closest('[data-dialog]');
  if (o) openDialog(o.dataset.dialog);
  if (e.target.closest('[data-close]') || e.target.id === 'scrim') closeDialog();
});

// ---------- тест дня ----------
$('#quizOk').addEventListener('click', () => { $('#quizOk').classList.add('selected'); snack('Правильно! Сокет визначає сумісність процесора й плати'); });

// ---------- старт ----------
const params = new URLSearchParams(location.search);
if (params.get('shot') === '1') document.body.classList.add('shot');
renderList();
renderTerms();
renderDetail('r5-7600');
$('#tcText').textContent = TERMS.socket[1];
show(location.hash.slice(1) || 'home');
