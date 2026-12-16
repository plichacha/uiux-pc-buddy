'use strict';

// Відомості про застосунок (виводяться на заставці, у футері та в діалозі «Про застосунок»)
const APP_INFO = {
  name: 'PC Buddy',
  version: '1.0.0',
  author: 'Нестерук Ірина',
  year: 2026,
};

const COMPONENTS = [
  { chip: 'CPU',  title: 'Процесор',            text: 'Мозок комп’ютера: виконує команди програм і рахує все, що відбувається в системі.' },
  { chip: 'GPU',  title: 'Відеокарта',          text: 'Малює картинку на екрані. Потрібна для ігор, 3D та роботи з відео.' },
  { chip: 'RAM',  title: 'Оперативна пам’ять',  text: 'Швидка тимчасова памʼять для відкритих програм. Очищується після вимкнення.' },
  { chip: 'MB',   title: 'Материнська плата',   text: 'Основа, до якої підключаються всі інші компоненти.' },
  { chip: 'SSD',  title: 'Накопичувач',         text: 'Зберігає систему, програми та файли. SSD значно швидший за HDD.' },
  { chip: 'PSU',  title: 'Блок живлення',       text: 'Перетворює струм з розетки і живить усі компоненти ПК.' },
  { chip: 'FAN',  title: 'Охолодження',         text: 'Кулери та радіатори відводять тепло, щоб компоненти не перегрівались.' },
  { chip: 'CASE', title: 'Корпус',              text: 'Тримає все разом, захищає від пилу й організовує потік повітря.' },
];

const LOADING_STEPS = [
  'Підключаємо процесор…',
  'Встановлюємо оперативну памʼять…',
  'Запускаємо вентилятори…',
  'Buddy відкриває книжку…',
];

const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

// ---------- Тема ----------
const THEME_KEY = 'pcbuddy-theme';

function readSavedTheme() {
  try { return localStorage.getItem(THEME_KEY); } catch { return null; }
}

function saveTheme(theme) {
  try { localStorage.setItem(THEME_KEY, theme); } catch { /* сховище недоступне — ігноруємо */ }
}

// Два варіанти логотипу: темний — для темної теми, світлий (шавлієва плитка) — для світлої
const LOGOS = {
  dark: 'assets/pc-buddy-logo.svg',
  light: 'assets/pc-buddy-logo-light.svg',
};

function applyLogo(theme) {
  const src = LOGOS[theme] || LOGOS.dark;
  document.querySelectorAll('img[data-logo]').forEach((img) => {
    if (!img.getAttribute('src').endsWith(src)) img.setAttribute('src', src);
  });
  const favicon = document.getElementById('favicon');
  if (favicon) favicon.href = src;
}

function applyTheme(theme) {
  document.documentElement.dataset.theme = theme;
  applyLogo(theme);
  const label = document.getElementById('themeLabel');
  if (label) label.textContent = theme === 'dark' ? 'Світла тема' : 'Темна тема';
}

function initTheme() {
  const prefersLight = window.matchMedia('(prefers-color-scheme: light)').matches;
  const params = new URLSearchParams(location.search);
  const theme = params.get('theme') || readSavedTheme() || (prefersLight ? 'light' : 'dark');
  applyTheme(theme);

  document.getElementById('themeToggle').addEventListener('click', () => {
    const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    applyTheme(next);
    saveTheme(next);
  });
}

// ---------- Дані у розмітці ----------
function fillAppInfo() {
  document.querySelectorAll('[data-version]').forEach((el) => { el.textContent = APP_INFO.version; });
  document.querySelectorAll('[data-author]').forEach((el) => { el.textContent = APP_INFO.author; });
  document.querySelectorAll('[data-year]').forEach((el) => { el.textContent = APP_INFO.year; });
}

function renderCards() {
  const list = document.getElementById('cards');
  list.innerHTML = COMPONENTS.map((c) => `
    <li class="card">
      <span class="card__chip">${c.chip}</span>
      <h4 class="card__title">${c.title}</h4>
      <p class="card__text">${c.text}</p>
    </li>`).join('');
}

// ---------- Ініціалізація під час заставки (неблокуюча) ----------
async function preloadLogo() {
  // завантажуємо обидва варіанти, щоб при зміні теми логотип змінювався миттєво
  await Promise.all(Object.values(LOGOS).map(async (src) => {
    const img = new Image();
    img.src = src;
    try { await img.decode(); } catch { /* якщо decode не підтримується — не критично */ }
  }));
}

async function initializeApp(onProgress) {
  await preloadLogo();
  for (let i = 0; i < LOADING_STEPS.length; i++) {
    onProgress(LOADING_STEPS[i], Math.round(((i + 1) / LOADING_STEPS.length) * 100));
    await wait(550); // імітація завантаження модулів, UI при цьому не блокується
  }
}

function setProgress(text, percent) {
  document.getElementById('splashStatus').textContent = text;
  document.getElementById('progressBar').style.width = `${percent}%`;
  document.querySelector('.progress').setAttribute('aria-valuenow', String(percent));
}

async function showMainScreen() {
  const splash = document.getElementById('splash');
  const app = document.getElementById('app');
  app.hidden = false;
  splash.classList.add('is-hidden');
  await wait(500);
  splash.remove();
}

// ---------- Діалог «Про застосунок» ----------
function initAbout() {
  const dialog = document.getElementById('aboutDialog');
  document.getElementById('aboutOpen').addEventListener('click', () => dialog.showModal());
}

async function main() {
  initTheme();
  fillAppInfo();
  renderCards();
  initAbout();

  await initializeApp(setProgress);
  await showMainScreen();

  // ?about=1 — відкрити діалог одразу (зручно для знімків екрана)
  if (new URLSearchParams(location.search).get('about') === '1') {
    document.getElementById('aboutDialog').showModal();
  }
}

document.addEventListener('DOMContentLoaded', main);
