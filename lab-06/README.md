# lab-06 — Компонентна бібліотека і usability-тестування

Практична робота №6 з дисципліни «UI/UX дизайн»: компонентне проєктування (Master Components, Variants, Properties, Auto Layout) і usability-тестування Hi-Fi прототипу з ПЗ5.

| Шлях | Що це |
|------|-------|
| Figma: [CompComponentsLogo → PZ6 · Library](https://www.figma.com/design/23SHIsrwytnld0sj34ITXs/CompComponentsLogo?node-id=44-2) | Основна бібліотека: змінні PC Buddy (28: кольори MD3, space, radius), іконки, Button (25 варіантів; Label / Show icon / Icon), Filter chip (8), Nav item (12, з Direction=RTL), Text field (4), Badge (2), Catalog row (2, вкладені Badge і Button), секція Showcase: Fill / Hug / Fixed та i18n / RTL |
| `screens/figma/` | Знімки бібліотеки з Figma: компоненти, Fill / Hug / Fixed, i18n / RTL, панель властивостей екземпляра, змінні |
| `library/index.html` | Дзеркало бібліотеки в коді (HTML/CSS) на MD3: токени, Button (Type × State × Size), Filter chip, Nav item, Text field, Catalog row, демонстрація Fill / Hug / Fixed, перевірка i18n і RTL |
| `figma-guide.md` | Покрокова інструкція, як зібрати ту саму бібліотеку у Figma (Variables, Component Set, Properties, Auto Layout) |
| `testing/test-plan.md` | План тестування: мета, респонденти, сценарій Think Aloud, завдання T1–T3, критерії успіху |
| `testing/PZ6_usability_metrics.xlsx` | Таблиця для результатів: Completion Rate (95 % ДІ), Time on Task (геом. середнє, 95 % ДІ), помилки, SUS, SUM — рахуються формулами |
| `screens/` | Знімки бібліотеки компонентів |
| `src/` | Скрипти знімків і побудови таблиці |

Обʼєкт тестування — прототип [`lab-05/prototype`](../lab-05/prototype/index.html).
