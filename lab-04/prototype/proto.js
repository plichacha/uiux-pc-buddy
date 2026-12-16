// Клікабельний Lo-Fi прототип PC Buddy (ПЗ4)
// G — показати / сховати модульну сітку; H — підсвітити клікабельні зони.
// Параметри адреси: ?grid=1, ?hl=1, ?shot=1 (без службової панелі — для знімків екрана).
(function () {
  const params = new URLSearchParams(location.search);
  const body = document.body;
  if (params.get('grid') === '1') body.classList.add('grid-on');
  if (params.get('hl') === '1') body.classList.add('hl');
  if (params.get('shot') === '1') body.classList.add('shot');

  const toast = document.createElement('div');
  toast.className = 'toast';
  body.appendChild(toast);
  let timer;
  function showToast(text) {
    toast.textContent = text;
    toast.classList.add('show');
    clearTimeout(timer);
    timer = setTimeout(() => toast.classList.remove('show'), 1800);
  }

  if (params.get('added') === '1') setTimeout(() => showToast('Ryzen 5 7600 додано у «Мою збірку»'), 300);

  // Зони, які не входять у 4 екрани ПЗ4
  document.querySelectorAll('[data-todo]').forEach((el) => {
    el.addEventListener('click', (e) => {
      e.preventDefault();
      showToast('Цей екран не входить у ПЗ4 — див. карту екранів (ПЗ3)');
    });
  });

  const panel = document.createElement('div');
  panel.className = 'proto';
  const other = body.dataset.other;
  panel.innerHTML =
    '<button type="button" data-act="grid">Сітка (G)</button>' +
    '<button type="button" data-act="hl">Зони кліку (H)</button>' +
    (other ? `<a href="${other}">${body.classList.contains('mobile') ? 'Desktop 1440' : 'Mobile 390'}</a>` : '') +
    '<a href="../index.html">Усі екрани</a>';
  body.appendChild(panel);
  panel.addEventListener('click', (e) => {
    const act = e.target.dataset.act;
    if (act === 'grid') body.classList.toggle('grid-on');
    if (act === 'hl') body.classList.toggle('hl');
  });

  document.addEventListener('keydown', (e) => {
    if (e.target.closest('input, textarea')) return;
    if (e.key === 'g' || e.key === 'G' || e.key === 'п' || e.key === 'П') body.classList.toggle('grid-on');
    if (e.key === 'h' || e.key === 'H' || e.key === 'р' || e.key === 'Р') body.classList.toggle('hl');
  });
})();
