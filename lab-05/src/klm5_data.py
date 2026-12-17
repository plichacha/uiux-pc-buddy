OPS = [('K','Натискання клавіші',0.28),('P','Наведення курсора на ціль',1.10),('B','Натискання / відпускання кнопки миші',0.10),
       ('H','Перенесення руки миша ↔ клавіатура',0.40),('M','Ментальна підготовка',1.35),('R','Очікування відгуку системи',0.50)]
T = {o:t for o,_,t in OPS}
# (задача, варіант, дія, оператор, кількість)
TASK1 = 'Задача 1. Додати сумісний процесор у збірку'
TASK2 = 'Задача 2. Дізнатися значення терміна «сокет» під час уроку'
BEFORE, AFTER = 'До (базовий потік ПЗ3–ПЗ4)', 'Після (Hi-Fi ПЗ5)'
STEPS = [
 (TASK1,BEFORE,'Усвідомити мету: потрібен процесор у збірку','M',1),
 (TASK1,BEFORE,'Відкрити «Моя збірка» у бічній панелі, знайти плату','P',1),(TASK1,BEFORE,'','B',1),(TASK1,BEFORE,'','R',1),
 (TASK1,BEFORE,'Запам’ятати сокет плати (AM5)','M',1),
 (TASK1,BEFORE,'Відкрити слот «Процесор» — каталог без фільтра','P',1),(TASK1,BEFORE,'','B',1),(TASK1,BEFORE,'','R',1),
 (TASK1,BEFORE,'Вибрати кандидата у списку без фільтра','M',1),
 (TASK1,BEFORE,'Відкрити картку товару','P',1),(TASK1,BEFORE,'','B',1),(TASK1,BEFORE,'','R',1),
 (TASK1,BEFORE,'Звірити сокет у характеристиках із платою','M',1),
 (TASK1,BEFORE,'Натиснути «Додати в збірку»','P',1),(TASK1,BEFORE,'','B',1),(TASK1,BEFORE,'','R',1),
 (TASK1,BEFORE,'Перевірити, що процесор додано','M',1),
 (TASK1,AFTER,'Усвідомити мету: потрібен процесор у збірку','M',1),
 (TASK1,AFTER,'Натиснути «Обрати процесор» у картці «Моя збірка»','P',1),(TASK1,AFTER,'','B',1),
 (TASK1,AFTER,'Каталог відкривається з фільтром «Лише сумісні (AM5)»','R',1),
 (TASK1,AFTER,'Вибрати процесор (бейдж «Сумісний» уже показано)','M',1),
 (TASK1,AFTER,'Натиснути «Додати» просто в рядку списку','P',1),(TASK1,AFTER,'','B',1),
 (TASK1,AFTER,'Snackbar «Додано в збірку» + лічильник у панелі','R',1),
 (TASK1,AFTER,'Перевірити, що процесор додано','M',1),
 (TASK2,BEFORE,'Зрозуміти, що термін незнайомий','M',1),
 (TASK2,BEFORE,'Перейти в «Словник» у бічній панелі','P',1),(TASK2,BEFORE,'','B',1),(TASK2,BEFORE,'','R',1),
 (TASK2,BEFORE,'Клацнути в поле пошуку','P',1),(TASK2,BEFORE,'','B',1),
 (TASK2,BEFORE,'Перенести руку на клавіатуру','H',1),
 (TASK2,BEFORE,'Ввести «сокет» (5 символів)','K',5),(TASK2,BEFORE,'Фільтрація списку','R',1),
 (TASK2,BEFORE,'Повернути руку на мишу','H',1),
 (TASK2,BEFORE,'Знайти потрібний рядок у результатах','M',1),
 (TASK2,BEFORE,'Відкрити термін','P',1),(TASK2,BEFORE,'','B',1),(TASK2,BEFORE,'','R',1),
 (TASK2,BEFORE,'Прочитати визначення','M',1),
 (TASK2,BEFORE,'Повернутися до уроку («Навчання»)','P',1),(TASK2,BEFORE,'','B',1),(TASK2,BEFORE,'','R',1),
 (TASK2,AFTER,'Зрозуміти, що термін незнайомий','M',1),
 (TASK2,AFTER,'Клацнути підкреслений термін у тексті','P',1),(TASK2,AFTER,'','B',1),
 (TASK2,AFTER,'Поява rich tooltip поруч із терміном','R',1),
 (TASK2,AFTER,'Прочитати визначення','M',1),
 (TASK2,AFTER,'Клік поза підказкою — закрити (курсор уже на місці)','B',1),
]
def total(task,var): return sum(T[o]*n for t,v,_,o,n in STEPS if t==task and v==var)
def seq(task,var):
    s=[]
    for t,v,_,o,n in STEPS:
        if t==task and v==var: s.append(f'{o}×{n}' if n>1 else o)
    return ' '.join(s)
# Фіттс: (назва, варіант, старт x,y, ціль x,y,w,h, примітка)
import json
G = json.load(open('/home/claude/uiux-pc-buddy/lab-05/geometry.json'))
def c(k): g=G[k]; return g['x'],g['y'],g['w'],g['h']
def ctr(k): x,y,w,h=c(k); return round(x+w/2), round(y+h/2)
REST = (860, 450)   # центр робочої області 1440×900 (праворуч від панелі 280 px)
FITTS = [
 ('Головна → «Моя збірка» у бічній панелі', 'До', REST, c('navBuild')),
 ('Головна → «Обрати процесор»', 'Після', REST, c('btnPick')),
 ('«Обрати процесор» → «Додати» в рядку (40 px, перша версія)', 'До', ctr('btnPick'), (c('addFirst')[0]+8, c('addFirst')[1]+4, c('addFirst')[2]-8, 40)),
 ('«Обрати процесор» → «Додати» в рядку (48 px, виправлено)', 'Після', ctr('btnPick'), c('addFirst')),
 ('Урок → «Словник» у бічній панелі', 'До', REST, c('navGlossary')),
 ('«Словник» → поле пошуку', 'До', ctr('navGlossary'), c('search')),
 ('Урок → термін «сокет» (лише текст)', 'До', REST, c('termSocketText')),
 ('Урок → термін «сокет» (зона з відступами)', 'Після', REST, c('termSocket')),
]
A_F, B_F = 0.05, 0.21
import math
def fitts(start, rect):
    x,y,w,h = rect; cx,cy = x+w/2, y+h/2
    D = math.hypot(cx-start[0], cy-start[1]); W = min(w,h)
    ID = math.log2(2*D/W+1); return D, W, ID, A_F+B_F*ID
if __name__=='__main__':
    for t in (TASK1,TASK2):
        b,a=total(t,BEFORE),total(t,AFTER); print(t, round(b,2), round(a,2), f'{(b-a)/b*100:.1f}%', f'x{b/a:.2f}'); print(' ',seq(t,BEFORE)); print(' ',seq(t,AFTER))
    for n,v,s,r in FITTS:
        D,W,ID,MT=fitts(s,r); print(f'{n:45s} {v:6s} D={D:6.0f} W={W:5.1f} ID={ID:.2f} MT={MT:.3f}')
