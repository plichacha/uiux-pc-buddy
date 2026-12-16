"""Накладає на знімки вайрфреймів схеми руху погляду (Z і F) та гештальт-анотації.

Координати елементів знято з макетів у браузері (getBoundingClientRect).
Запуск: python annotate.py  (результат — у ../screens)
"""
import json
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

S = Path(__file__).resolve().parent.parent / 'screens'
FONT_B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
FONT_R = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'


def font(size, bold=True):
    try:
        return ImageFont.truetype(FONT_B if bold else FONT_R, size)
    except OSError:
        return ImageFont.load_default()


def arrow(d, p1, p2, color, w=8):
    d.line([p1, p2], fill=color, width=w)
    ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
    L = 26
    a = (p2[0] - L * math.cos(ang - 0.45), p2[1] - L * math.sin(ang - 0.45))
    b = (p2[0] - L * math.cos(ang + 0.45), p2[1] - L * math.sin(ang + 0.45))
    d.polygon([p2, a, b], fill=color)


def badge(d, c, n, fill, r=26):
    d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=fill, outline='white', width=4)
    d.text(c, str(n), font=font(28), fill='white', anchor='mm')


def label(d, xy, text, fill, anchor='la'):
    f = font(22)
    box = d.textbbox(xy, text, font=f, anchor=anchor)
    d.rounded_rectangle([box[0] - 10, box[1] - 6, box[2] + 10, box[3] + 6], radius=8, fill='white', outline=fill, width=3)
    d.text(xy, text, font=f, fill=fill, anchor=anchor)


R = json.loads((Path(__file__).resolve().parent / 'rects.json').read_text())


def rect(page, sel):
    for item in R[page]:
        if item and item[0] == sel:
            return item[1:]
    raise KeyError(sel)


def z_pattern():
    base = Image.open(S / 'desktop-home.png').convert('RGBA')
    ov = Image.new('RGBA', base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    red = (255, 107, 107, 235)
    bx, by, bw, bh = rect('home', '.brand')
    ax, ay, aw, ah = rect('home', '.actions')
    cx, cy, cw, ch = rect('home', '.grid12 > section:nth-last-of-type(2)')
    tx, ty, tw, th = rect('home', '.grid12 > section:last-of-type .btn')
    hx, hy, hw, hh = rect('home', '.grid12 > section:first-child .btn')
    p1 = (bx + 20, by + bh // 2)
    p2 = (ax + aw + 4, ay + ah + 14)
    p3 = (cx + 40, cy + ch - 40)
    p4 = (tx + tw // 2, ty + th // 2)
    arrow(d, (p1[0] + 30, p1[1] + 24), (p2[0] - 34, p2[1] + 24), red)
    arrow(d, (p2[0] - 20, p2[1] + 28), (p3[0] + 22, p3[1] - 22), red)
    arrow(d, (p3[0] + 30, p3[1]), (p4[0] - 34, p4[1]), red)
    for i, (p, c) in enumerate([(p1, (25, 113, 194, 255)), (p2, (25, 113, 194, 255)), (p3, (230, 119, 0, 255)), (p4, (43, 138, 62, 255))], 1):
        badge(d, p, i, c)
    d.rounded_rectangle([hx - 8, hy - 8, hx + hw + 8, hy + hh + 8], radius=14, outline=(43, 138, 62, 255), width=5)
    label(d, (bx, by + bh + 24), '1. Логотип і розділи: контекст', (25, 113, 194, 255))
    label(d, (ax + aw - 32, ay + ah + 34), '2. Тема і «Про застосунок»', (25, 113, 194, 255), anchor='ra')
    label(d, (hx + hw, hy + hh + 20), 'CTA «Продовжити урок» на верхній лінії Z', (43, 138, 62, 255), anchor='ra')
    label(d, (cx - 136, p3[1] + 36), '3. «Моя збірка»: стан і дії', (230, 119, 0, 255))
    label(d, (tx + tw, ty - 48), '4. Кінцева дія: «Відповісти»', (43, 138, 62, 255), anchor='ra')
    Image.alpha_composite(base, ov).convert('RGB').save(S / 'pattern-z-home.png')


def f_pattern():
    base = Image.open(S / 'desktop-catalog.png').convert('RGBA')
    ov = Image.new('RGBA', base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    rows = R['rows']
    hot = (255, 146, 43, 90)
    r0, r1, rl = rows[0], rows[1], rows[-1]
    x0 = r0['name'][0] - 12
    right = r0['box'][0] + r0['box'][2] - 12
    d.rounded_rectangle([x0, r0['name'][1] - 10, right, r0['chip'][1] + r0['chip'][3] + 10], radius=20, fill=hot)
    d.rounded_rectangle([x0, r1['name'][1] - 10, x0 + 460, r1['spec'][1] + r1['spec'][3] + 10], radius=20, fill=hot)
    d.rounded_rectangle([x0, r0['name'][1] - 10, x0 + 220, rl['chip'][1] + rl['chip'][3] + 10], radius=20, fill=(255, 146, 43, 65))
    for i, y in enumerate([r0['name'][1] + 6, r1['name'][1] + 6, rows[3]['name'][1] + 6], 1):
        badge(d, (x0 - 16, y), i, (232, 89, 12, 255), r=22)
    label(d, (right, r0['box'][1] - 44), '1. Перша горизонталь: назва, характеристики, ціна', (232, 89, 12, 255), anchor='ra')
    label(d, (right, r1['box'][1] + r1['box'][3] - 2), '2. Друга, коротша горизонталь', (232, 89, 12, 255), anchor='ra')
    label(d, (x0 + 236, rows[3]['box'][1] - 18), '3. Вертикаль: назви й бейджі сумісності', (232, 89, 12, 255))
    fx, fy, fw, fh = rect('catalog', '.grid12 > aside')
    label(d, (fx, fy + fh + 16), 'Фільтри — поза F-зоною, другорядні', (108, 117, 125, 255))
    Image.alpha_composite(base, ov).convert('RGB').save(S / 'pattern-f-catalog.png')


def gestalt():
    base = Image.open(S / 'desktop-catalog.png').convert('RGB')
    r0, r1 = R['rows'][0], R['rows'][1]
    x0, y0 = r0['box'][0] - 16, r0['box'][1] - 16
    x1, y1 = r0['box'][0] + r0['box'][2] + 16, r1['box'][1] + r1['box'][3] + 16
    k = 1.5
    crop = base.crop((x0, y0, x1, y1)).resize((int((x1 - x0) * k), int((y1 - y0) * k)))
    W, H = crop.size
    canvas = Image.new('RGB', (W + 80, H + 230), (20, 22, 28))
    canvas.paste(crop, (40, 40))
    d = ImageDraw.Draw(canvas)
    def X(x): return 40 + (x - x0) * k
    def Y(y): return 40 + (y - y0) * k
    blue, green, purple = (116, 192, 252), (196, 220, 154), (177, 151, 252)
    bx, by, bw, bh = r0['box']
    d.rectangle([X(bx) - 6, Y(by) - 6, X(bx + bw) + 6, Y(by + bh) + 6], outline=blue, width=4)
    nx, ny = r0['name'][0], r0['name'][1]
    cx2, cy2 = r0['spec'][0] + r0['spec'][2], r0['chip'][1] + r0['chip'][3]
    d.rectangle([X(nx) - 6, Y(ny) - 6, X(cx2) + 6, Y(cy2) + 6], outline=green, width=4)
    gx = X(bx + bw) + 14
    d.line([gx, Y(by + bh), gx, Y(r1['box'][1])], fill=purple, width=6)
    d.text((gx + 6, (Y(by + bh) + Y(r1['box'][1])) / 2), '16', font=font(22), fill=purple, anchor='lm')
    yy0 = H + 70
    rows = [(blue, 'Спільна область (Common Region): кожна деталь — у власній картці (рамка 1 px, радіус 16 px)'),
            (green, 'Близькість (Proximity): назва, характеристики й бейдж — з кроком 4–8 px, до сусідньої картки — 16 px'),
            (purple, 'Подібність (Similarity): однакова геометрія карток і кнопок; статус — однакові бейджі різного кольору')]
    for i, (c, t) in enumerate(rows):
        yy = yy0 + i * 48
        d.rectangle([40, yy - 12, 64, yy + 12], outline=c, width=4)
        d.text((80, yy), t, font=font(22, bold=False), fill=(238, 242, 230), anchor='lm')
    canvas.save(S / 'gestalt-catalog.png')


def adaptive():
    d_img = Image.open(S / 'desktop-home.png').convert('RGB')
    m_img = Image.open(S / 'mobile-home.png').convert('RGB')
    dh = 900
    d_img = d_img.resize((int(d_img.width * dh / d_img.height), dh))
    m_img = m_img.resize((int(m_img.width * dh / m_img.height), dh))
    pad = 40
    W = d_img.width + m_img.width + pad * 3
    canvas = Image.new('RGB', (W, dh + 120), (14, 16, 20))
    canvas.paste(d_img, (pad, 80))
    canvas.paste(m_img, (pad * 2 + d_img.width, 80))
    dr = ImageDraw.Draw(canvas)
    dr.text((pad, 30), 'Desktop 1440 px — 12 колонок, верхня навігація', font=font(28), fill=(238, 242, 230))
    dr.text((pad * 2 + d_img.width, 30), 'Mobile 390 px', font=font(28), fill=(238, 242, 230))
    canvas.save(S / 'adaptive-home.png')


if __name__ == '__main__':
    z_pattern(); f_pattern(); gestalt(); adaptive()
    print('ok')
