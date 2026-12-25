# Як зібрати бібліотеку компонентів PC Buddy у Figma (≈ 40 хв)

> Бібліотеку вже зібрано у файлі CompComponentsLogo, сторінка **PZ6 · Library** (25 варіантів Button, Filter chip, Nav item з RTL, Text field, Badge, Catalog row, демо Fill / Hug / Fixed та i18n). Ця інструкція описує, як її відтворити вручну.

Еталон, з якого перемальовувати, — `lab-06/library/index.html` (відкрити в браузері поруч із Figma). Усі розміри й кольори — звідти.
Працюємо у файлі `CompComponentsLogo`, нова сторінка **Library**.

## 1. Змінні (Variables) — 5 хв
1. Права панель (нічого не виділено) → **Local variables** → **Create collection** `PC Buddy / color`.
2. Додати Color-змінні: `primary #C4DC9A`, `on-primary #14161C`, `secondary-container #2E3A2E`, `surface #14161C`, `surface-container #1E2129`, `on-surface #EEF2E6`, `on-surface-variant #B4BEA9`, `outline #6F7C73`, `error #F2B8B5`.
3. Друга колекція `space` (Number): `4, 8, 12, 16, 24, 32`; `radius`: `xs 4, sm 8, md 12, full 999`.

## 2. Master Component «Button» — 15 хв
1. Текст «Додати» (Nunito Bold 14) → **Shift + A** (Auto Layout): напрям →, padding горизонт. `space/24`, вертик. 0, gap `space/8`, вирівнювання по центру.
2. Ширина **Hug**, висота **Fixed 40**, радіус `radius/full`, заливка `primary`, колір тексту `on-primary`.
3. **Ctrl + Alt + K** — Create component, назва `Button`.
4. Права панель → **Properties +**:
   - Text property `Label` → привʼязати до тексту;
   - Boolean `Show icon` → додати зліва піктограму 18 px, привʼязати її видимість;
   - Instance swap `Icon` → піктограма.
5. Виділити компонент → **Add variant** (фіолетовий «+»). Перейменувати властивості: `Type` (Filled, Tonal, Outlined, Text), `State` (Default, Hover, Pressed, Focused, Disabled), `Size` (M, L).
6. Для варіантів змінити лише те, що в еталоні: Tonal — фон `secondary-container`, текст `primary`; Outlined — без фону, обведення 1 px `outline`; Hover — додати шар `on-primary` 8 %; Pressed — 10 %; Focused — обведення 2 px `primary` зовні; Disabled — фон `on-surface` 12 %, текст 38 %; Size L — висота 48, padding 28.
7. Прототип: у варіанті Default → **Prototype** → *While hovering* → Change to `State=Hover`, *While pressing* → `State=Pressed`.

## 3. Інші компоненти — 10 хв
- **Filter chip:** Auto Layout →, padding 16/0, висота Fixed 32, ширина Hug; варіанти `Selected` (true/false) × `State`.
- **Nav item:** Auto Layout →, ширина **Fill**, висота 56; всередині піктограма (Fixed 24), текст (**Fill**, у Text → *Truncate text*), лічильник (**Hug**). Варіанти `Active` × `State`; Boolean `Show badge`.
- **Catalog row:** Auto Layout →, padding 12/16, gap 16: превʼю **Fixed 56×56**, блок тексту (вертикальний Auto Layout, **Fill**), ціна (**Hug**), екземпляр `Button` Type=Tonal, Size=L. Варіант `Compatible=false` → бейдж червоний, кнопка `State=Disabled`.

## 4. «Figma Issue»: Fill / Hug / Fixed — 5 хв
1. Два екземпляри `Catalog row` у фреймах шириною 720 і 420 — потягнути край: текст обрізається, кнопка на місці ✔.
2. Ще два екземпляри, де блоку тексту вручну поставлено **Fixed 260** — при 720 зʼявляється порожнє місце, при 420 кнопка вилазить за край ✘. Підписати обидва ряди.
3. Зробити скриншоти: набір Button, інші компоненти, демонстрація Fill/Hug/Fixed, панель Properties виділеного екземпляра.

## 5. i18n / RTL (за бажанням, для бонусу)
Скопіювати 4 екземпляри `Button` і `Nav item`, замінити `Label` на тексти з еталону (uk / en / de / ar). Для арабського — у Text вибрати вирівнювання праворуч і змінити порядок елементів: Auto Layout у Figma сам не дзеркалить напрям, тому для Nav item зроблено окремий варіант `Direction=RTL`. Скриншот.

## 6. Що надіслати
Посилання на файл (Share → *Anyone with the link can view*) і скриншоти — я вставлю їх у звіт.
