"""Генератор Lo-Fi вайрфреймів PC Buddy (ПЗ4).

Створює 4 екрани у двох версіях: desktop 1440 px і mobile 390 px.
Сторінки посилаються одна на одну — це клікабельний прототип.
Запуск: python build_wireframes.py  (результат — у ../prototype/desktop і ../prototype/mobile)
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / 'prototype'
IC = '<span class="back">‹</span>'  # кнопка «Назад» у верхній панелі

NAV = [('Головна', 'home.html'), ('Навчання', None), ('Моя збірка', 'catalog.html'), ('Словник', None), ('Профіль', None)]
TITLES = {'home': 'Головна', 'catalog': 'Каталог деталей', 'detail': 'Картка деталі', 'form': 'Нова збірка: бюджет і цілі'}

PRODUCTS = [
    ('Ryzen 5 7600', '6 ядер / 12 потоків · 3,8–5,1 ГГц · AM5 · 65 Вт', True, '7 600 ₴'),
    ('Ryzen 7 7700', '8 ядер / 16 потоків · 3,8–5,3 ГГц · AM5 · 65 Вт', True, '11 900 ₴'),
    ('Core i5-13400F', '10 ядер / 16 потоків · 2,5–4,6 ГГц · LGA1700 · 65 Вт', False, '7 200 ₴'),
    ('Ryzen 5 5600', '6 ядер / 12 потоків · 3,5–4,4 ГГц · AM4 · 65 Вт', False, '4 300 ₴'),
    ('Ryzen 5 8600G', '6 ядер / 12 потоків · 4,3–5,0 ГГц · AM5 · 65 Вт', True, '8 400 ₴'),
]


def link(href, inner, cls='', hot=True):
    """Клікабельна зона прототипу; href=None — екран поза ПЗ4."""
    attrs = ' data-hot' if hot else ''
    c = f' class="{cls}"' if cls else ''
    if href is None:
        return f'<a href="#"{c} data-todo{attrs}>{inner}</a>'
    return f'<a href="{href}"{c}{attrs}>{inner}</a>'


def page(name, mode, body):
    other = f'../{"desktop" if mode == "mobile" else "mobile"}/{name}.html'
    cls = 'mobile' if mode == 'mobile' else 'desktop'
    return f'''<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PC Buddy · {TITLES[name]} · {"Mobile 390" if mode == "mobile" else "Desktop 1440"} (Lo-Fi)</title>
<link rel="stylesheet" href="../wire.css">
</head>
<body class="{cls}" data-other="{other}">
{body}
<script src="../proto.js"></script>
</body>
</html>
'''


# ------------------------------------------------------------------ DESKTOP
LOGO = '<img class="logo-img" src="../assets/pc-buddy-logo.svg" alt="PC Buddy" width="{0}" height="{0}">'


def d_shell(active, sub_left, content):
    """Шапка як у lab-01: логотип, вкладки розділів, тема, «Про застосунок»."""
    tabs = ''.join(link(href, label, 'on' if label == active else '') for label, href in NAV)
    return f'''<div class="d-frame">
  <header class="topbar">
    {link('home.html', LOGO.format(40) + '<span><span class="accent">PC</span> Buddy</span>', 'brand')}
    <nav class="tabs-top">{tabs}</nav>
    <div class="actions">
      {link(None, '<span class="theme-dot"></span>Світла тема', 'btn sec')}
      {link(None, 'Про застосунок', 'btn')}
    </div>
  </header>
  <div class="subbar">{sub_left}<div class="search">Пошук: деталі, терміни, уроки</div></div>
  <main class="grid12">{content}</main>
  <footer class="footer"><span><b>PC Buddy</b> v1.0.0</span><span>© 2026 Нестерук Ірина</span></footer>
</div>'''


def d_top(left):
    return left


def d_home():
    topics = ''.join(f'''
      <div class="s3 box stack gap3" style="align-self:stretch">
        <div class="img" style="height:120px"><span>ілюстрація</span></div>
        <p class="h3">{t}</p><p class="sm">{u}</p>
        <div style="margin-top:auto">{link(None, 'Відкрити тему', 'btn sec full')}</div>
      </div>''' for t, u in [('Процесор', '5 уроків · 25 хв'), ('Відеокарта', '6 уроків · 30 хв'),
                             ('Памʼять (RAM)', '4 уроки · 20 хв'), ('Материнська плата', '5 уроків · 25 хв')])
    content = f'''
      <section class="s12 box row between gap5" style="padding:32px">
        {LOGO.format(96)}
        <div class="stack gap2 grow">
          <span class="kicker">Привіт, Марко! Продовжимо?</span>
          <p class="h1">Урок «Процесор» — крок 3 з 5</p>
          <div class="bar" style="width:480px"><i style="width:60%"></i></div>
          <p class="sm">Залишилось ~8 хвилин і міні-тест</p>
        </div>
        {link(None, 'Продовжити урок', 'btn lg')}
      </section>
      <div class="s12 row between"><p class="h2">Рекомендовані теми</p>{link(None, 'Усі теми →', 'sm b')}</div>
      {topics}
      <section class="s8 box stack gap3" style="align-self:stretch">
        <div class="row between"><p class="h3">Моя збірка</p><span class="chip">3 з 7 слотів</span></div>
        <div class="row gap2 wrap">
          <span class="chip ok">✓ CPU</span><span class="chip ok">✓ Плата</span><span class="chip ok">✓ RAM</span>
          <span class="chip">GPU</span><span class="chip">SSD</span><span class="chip">Блок живлення</span><span class="chip">Корпус</span>
        </div>
        <div class="bar"><i style="width:43%"></i></div>
        <div class="box flat row gap3" style="padding:16px">
          <div class="img" style="width:48px;height:48px;flex:none"></div>
          <div class="stack"><p class="t b">Наступний крок: відеокарта</p><p class="sm">Buddy підкаже, яка підійде до твого блока живлення</p></div>
        </div>
        <div class="row between" style="margin-top:auto"><p class="sm">Бюджет: 12 900 з 28 000 ₴</p>
          <div class="row gap2">{link('form.html', 'Нова збірка', 'btn sec')}{link('catalog.html', 'Обрати деталь', 'btn')}</div></div>
      </section>
      <section class="s4 box stack gap3" style="align-self:stretch">
        <p class="h3">Тест дня</p>
        <p class="t">Що визначає, яка материнська плата підійде до процесора?</p>
        <div class="stack gap2"><span class="radio">Сокет</span><span class="radio">Обʼєм памʼяті</span></div>
        <div style="margin-top:auto">{link(None, 'Відповісти', 'btn full')}</div>
      </section>'''
    return d_shell('Головна', d_top('<p class="h2">Головна</p>'), content)


def d_catalog():
    rows = ''
    for name, spec, ok, price in PRODUCTS:
        badge = '<span class="chip ok">✓ Сумісний з твоєю платою</span>' if ok else '<span class="chip no">! Потрібна інша плата</span>'
        rows += f'''
        <div class="box row gap4" style="padding:16px">
          <div class="img" style="width:96px;height:96px;flex:none"></div>
          <div class="stack gap1 grow">
            {link('detail.html', f'<span class="h3">{name}</span>')}
            <p class="sm">{spec}</p>
            <div>{badge}</div>
          </div>
          <div class="stack gap2" style="align-items:flex-end">
            <p class="h3">{price}</p>
            {link('detail.html', 'Детальніше', 'btn sec')}
          </div>
        </div>'''
    content = f'''
      <aside class="s3 box stack gap4">
        <p class="h3">Фільтри</p>
        <div><span class="label">Бюджет, ₴</span><div class="row gap2"><div class="input val grow">3 000</div><span class="sm">—</span><div class="input val grow">12 000</div></div></div>
        <div class="stack gap2"><span class="label">Бренд</span><span class="check on">AMD</span><span class="check">Intel</span></div>
        <div class="stack gap2"><span class="label">Сокет</span><span class="check on">AM5</span><span class="check">AM4</span><span class="check">LGA1700</span></div>
        <span class="check on">Лише сумісні</span>
        <span class="btn sec full">Скинути фільтри</span>
      </aside>
      <section class="s9 stack gap3">
        <div class="row between">
          <div class="stack"><p class="h2">Процесори</p><p class="sm">24 результати · бюджет до 12 000 ₴</p></div>
          <div class="input val" style="width:224px;height:40px">Сортувати: за ціною ▾</div>
        </div>
        {rows}
      </section>'''
    top = d_top(f'<p class="crumbs">{link("home.html", "Головна")} › {link("catalog.html", "Моя збірка")} › <b>Процесор</b></p>')
    return d_shell('Моя збірка', top, content)


def d_detail():
    specs = ''.join(f'''<div class="row" style="padding:12px 0;border-bottom:1px solid var(--g3)">
          <span class="sm b" style="width:160px;color:var(--ink)">{k}</span><span class="t" style="width:160px">{v}</span><span class="sm grow">{h}</span></div>'''
        for k, v, h in [('Ядра / потоки', '6 / 12', 'скільки задач процесор робить одночасно'),
                        ('Частота', '3,8–5,1 ГГц', 'швидкість одного ядра; більше — швидше'),
                        ('Сокет', 'AM5', 'тип «гнізда» на материнській платі'),
                        ('TDP', '65 Вт', 'скільки тепла треба відводити кулером')])
    similar = ''.join(f'''
      <div class="s3 box stack gap2" style="padding:16px">
        <div class="img" style="height:96px"></div>
        {link('detail.html', f'<span class="t b">{n}</span>')}
        <p class="sm">{p}</p>
      </div>''' for n, p in [('Ryzen 7 7700', '11 900 ₴'), ('Ryzen 5 8600G', '8 400 ₴'), ('Ryzen 5 7500F', '6 300 ₴'), ('Core i5-14400F', '8 100 ₴')])
    content = f'''
      <section class="s5 stack gap3">
        <div class="img" style="height:400px"><span>фото процесора</span></div>
        <div class="row gap2"><div class="img" style="width:80px;height:80px"></div><div class="img" style="width:80px;height:80px"></div><div class="img" style="width:80px;height:80px"></div></div>
      </section>
      <section class="s7 stack gap4">
        <div class="stack gap2">
          <span class="chip ok" style="align-self:flex-start">✓ Сумісний з твоєю платою B650</span>
          <p class="h1">AMD Ryzen 5 7600</p>
          <p class="t muted">Шестиядерний процесор для ігор і навчання</p>
        </div>
        <div class="row gap3">
          <p class="h1">7 600 ₴</p>
          {link('home.html?added=1', 'Додати у збірку', 'btn lg')}
          {link(None, 'Порівняти', 'btn sec lg')}
        </div>
        <div class="box flat stack gap2">
          <span class="xs">Простими словами від Buddy</span>
          <p class="t">Хороший вибір для першого ігрового ПК: потягне сучасні ігри разом із відеокартою середнього рівня й не потребує дорогого кулера.</p>
        </div>
        <div class="stack">
          <p class="h3" style="margin-bottom:8px">Характеристики</p>
          {specs}
        </div>
        {link(None, 'Урок: що таке сокет →', 'sm b')}
      </section>
      <div class="s12"><p class="h2">Схожі процесори</p></div>
      {similar}'''
    top = d_top(f'<p class="crumbs">{link("home.html", "Головна")} › {link("catalog.html", "Моя збірка")} › {link("catalog.html", "Процесор")} › <b>Ryzen 5 7600</b></p>')
    return d_shell('Моя збірка', top, content)


def d_form():
    content = f'''
      <section class="s7 box stack gap4" style="padding:32px">
        <div class="stack gap1"><p class="h2">Нова збірка: бюджет і цілі</p><p class="sm">Buddy підбере сумісні деталі під твої відповіді</p></div>
        <div><label class="label">Назва збірки *</label><div class="input val">Мій перший ігровий ПК</div></div>
        <div><label class="label">Бюджет, ₴ *</label><div class="input err">9 000</div>
          <p class="help err">Для ігрового ПК потрібно щонайменше 15 000 ₴ — або обери «Навчання»</p></div>
        <div><span class="label">Для чого ПК? *</span>
          <div class="row gap2"><span class="radio on">Ігри</span><span class="radio">Навчання</span><span class="radio">Монтаж відео</span></div></div>
        <div><label class="label">Роздільна здатність монітора</label><div class="input val">Full HD (1920×1080) ▾</div></div>
        <div><span class="label">Бренд процесора</span>
          <div class="row gap2"><span class="radio on">Не важливо</span><span class="radio">AMD</span><span class="radio">Intel</span></div></div>
        <span class="check" style="align-self:flex-start">Показувати лише деталі в наявності</span>
        <div class="row gap3" style="justify-content:flex-end;padding-top:8px">
          {link('home.html', 'Скасувати', 'btn sec lg')}{link('catalog.html', 'Підібрати збірку', 'btn lg')}
        </div>
      </section>
      <aside class="s4 stack gap3" style="grid-column: 9 / span 4">
        <div class="box flat stack gap2">
          {LOGO.format(64)}
          <p class="h3">Підказка Buddy</p>
          <p class="sm">Бюджет можна змінити будь-коли. Ми покажемо, на чому можна заощадити, а на чому — ні.</p>
        </div>
        <div class="box stack gap2"><span class="xs">Обовʼязкові поля</span><p class="sm">позначено зірочкою *</p></div>
      </aside>'''
    top = d_top(f'<p class="crumbs">{link("home.html", "Головна")} › {link("catalog.html", "Моя збірка")} › <b>Нова збірка</b></p>')
    return d_shell('Моя збірка', top, content)


# ------------------------------------------------------------------ MOBILE
def m_shell(active, appbar, content, sticky=''):
    tabs = ''.join(link(href, f'<i></i>{label if label != "Моя збірка" else "Збірка"}', 'on' if label == active else '')
                   for label, href in NAV)
    return f'''<div class="m-frame">
  <div class="status"><span>9:41</span><span>LTE ▮▮▮</span></div>
  <header class="appbar">{appbar}</header>
  <main class="grid4">{content}</main>
  {sticky}
  <nav class="tabbar">{tabs}</nav>
</div>'''


def m_home():
    content = f'''
      <section class="m4 box stack gap2" style="padding:16px">
        <span class="kicker">Продовжимо, Марко?</span>
        <p class="h3">Урок «Процесор» — крок 3 з 5</p>
        <div class="bar"><i style="width:60%"></i></div>
        {link(None, 'Продовжити урок', 'btn lg full')}
      </section>
      <div class="m4 row between"><p class="h3">Рекомендовані теми</p>{link(None, 'Усі →', 'sm b')}</div>
      ''' + ''.join(f'''<div class="m2 box stack gap2" style="padding:16px">
        <div class="img" style="height:72px"></div><p class="t b">{t}</p><p class="sm">{u}</p></div>'''
                    for t, u in [('Процесор', '5 уроків'), ('Відеокарта', '6 уроків')]) + f'''
      <section class="m4 box stack gap2" style="padding:16px">
        <div class="row between"><p class="h3">Моя збірка</p><span class="chip">3 з 7</span></div>
        <div class="bar"><i style="width:43%"></i></div>
        <div class="row gap2">{link('form.html', 'Нова збірка', 'btn sec grow')}{link('catalog.html', 'Обрати деталь', 'btn grow')}</div>
      </section>
      <section class="m4 box stack gap2" style="padding:16px">
        <p class="h3">Тест дня</p><p class="t">Що визначає сумісність плати з процесором?</p>
        {link(None, 'Відповісти', 'btn sec full')}
      </section>'''
    appbar = LOGO.format(32) + '<p class="h3 grow"><span class="accent">PC</span> Buddy</p><span class="theme-dot"></span>'
    return m_shell('Головна', appbar, content)


def m_catalog():
    cards = ''
    for name, spec, ok, price in PRODUCTS[:4]:
        badge = '<span class="chip ok">✓ Сумісний</span>' if ok else '<span class="chip no">! Інша плата</span>'
        cards += f'''
      <div class="m4 box row gap3" style="padding:16px">
        <div class="img" style="width:72px;height:72px;flex:none"></div>
        <div class="stack gap1 grow">{link('detail.html', f'<span class="t b">{name}</span>')}<p class="sm">{spec.split(" · ")[0]} · {spec.split(" · ")[2]}</p>
          <div class="row between">{badge}<span class="t b">{price}</span></div></div>
      </div>'''
    content = f'''
      <div class="m4 row gap2"><span class="btn sec">Фільтри · 3</span><span class="chip">AMD ✕</span><span class="chip">AM5 ✕</span><span class="chip">до 12 000 ✕</span></div>
      <div class="m4 row between"><p class="sm">24 результати</p><p class="sm b" style="color:var(--ink)">За ціною ▾</p></div>
      {cards}'''
    appbar = f'{link("home.html", IC)}<p class="h3 grow">Процесори</p><span class="ic"></span>'
    return m_shell('Моя збірка', appbar, content)


def m_detail():
    specs = ''.join(f'<div class="row between" style="padding:8px 0;border-bottom:1px solid var(--g3)"><span class="sm b" style="color:var(--ink)">{k}</span><span class="t">{v}</span></div>'
                    for k, v in [('Ядра / потоки', '6 / 12'), ('Частота', '3,8–5,1 ГГц'), ('Сокет', 'AM5'), ('TDP', '65 Вт')])
    content = f'''
      <div class="m4 img" style="height:240px"><span>фото</span></div>
      <div class="m4 stack gap2">
        <span class="chip ok" style="align-self:flex-start">✓ Сумісний з платою B650</span>
        <p class="h2">AMD Ryzen 5 7600</p>
        <p class="sm">Шестиядерний процесор для ігор і навчання</p>
      </div>
      <div class="m4 box flat stack gap1" style="padding:16px"><span class="xs">Простими словами</span>
        <p class="t">Потягне сучасні ігри разом із відеокартою середнього рівня.</p></div>
      <div class="m4 stack"><p class="h3">Характеристики</p>{specs}</div>'''
    appbar = f'{link("catalog.html", IC)}<p class="h3 grow">Ryzen 5 7600</p><span class="ic"></span>'
    sticky = f'<div class="sticky"><p class="h3 grow">7 600 ₴</p>{link("home.html?added=1", "Додати у збірку", "btn lg")}</div>'
    return m_shell('Моя збірка', appbar, content, sticky)


def m_form():
    content = '''
      <div class="m4 stack gap1"><p class="h2">Бюджет і цілі</p><p class="sm">Buddy підбере сумісні деталі</p></div>
      <div class="m4"><label class="label">Назва збірки *</label><div class="input val">Мій перший ігровий ПК</div></div>
      <div class="m4"><label class="label">Бюджет, ₴ *</label><div class="input err">9 000</div>
        <p class="help err">Для ігрового ПК — від 15 000 ₴</p></div>
      <div class="m4 stack gap2"><span class="label" style="margin:0">Для чого ПК? *</span>
        <span class="radio on">Ігри</span><span class="radio">Навчання</span><span class="radio">Монтаж відео</span></div>
      <div class="m4"><label class="label">Монітор</label><div class="input val">Full HD (1920×1080) ▾</div></div>'''
    appbar = f'{link("home.html", IC)}<p class="h3 grow">Нова збірка</p>'
    sticky = f'<div class="sticky">{link("home.html", "Скасувати", "btn sec lg")}{link("catalog.html", "Підібрати збірку", "btn lg grow")}</div>'
    return m_shell('Моя збірка', appbar, content, sticky)


def main():
    builders = {'desktop': {'home': d_home, 'catalog': d_catalog, 'detail': d_detail, 'form': d_form},
                'mobile': {'home': m_home, 'catalog': m_catalog, 'detail': m_detail, 'form': m_form}}
    for mode, screens in builders.items():
        out = ROOT / mode
        out.mkdir(parents=True, exist_ok=True)
        for name, fn in screens.items():
            (out / f'{name}.html').write_text(page(name, mode, fn()), encoding='utf-8')
            print('written', out / f'{name}.html')


if __name__ == '__main__':
    main()
