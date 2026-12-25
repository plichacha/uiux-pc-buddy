from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment
from openpyxl.worksheet.datavalidation import DataValidation
F='Arial'; HB=Font(name=F,bold=True,color='FFFFFF'); HF=PatternFill('solid',start_color='2E3A2E')
IN=PatternFill('solid',start_color='FFF9C4'); BL=Font(name=F,color='0000FF'); NB=Font(name=F); BD=Font(name=F,bold=True)
thin=Side(style='thin',color='B4BEA9'); BR=Border(top=thin,bottom=thin,left=thin,right=thin)
WR=Alignment(wrap_text=True,vertical='top')
def head(ws,row,cols,widths=None,col0=1):
    for i,c in enumerate(cols):
        x=ws.cell(row,col0+i,c); x.font=HB; x.fill=HF; x.alignment=Alignment(wrap_text=True,vertical='center'); x.border=BR
    if widths:
        for i,w in enumerate(widths): ws.column_dimensions[ws.cell(1,col0+i).column_letter].width=w
NR=5; TASKS=[('T1','Додати сумісний процесор у збірку',60),('T2','Дізнатися значення терміна «сокет» в уроці',30),('T3','Змінити бюджет збірки на 30 000 ₴',45)]
wb=Workbook()
# ---------- Інструкція
s=wb.active; s.title='Інструкція'
lines=[('Як заповнювати',True),
('1. Жовті клітинки з синім текстом — для введення. Решту рахують формули — їх не змінюйте.',False),
('2. Аркуш «Респонденти»: код (R1…R5), вік, досвід з ПК. Імена не пишіть — лише коди.',False),
('3. Аркуш «Завдання»: для кожного респондента й завдання — Успіх (1 = виконав сам; 0 = з підказкою, не виконав, здався або минув ліміт — підказка окремо позначається в колонці «Підказка»), Час у секундах від прочитання завдання до результату, кількість помилок (хибних кліків/переходів), цитати Think Aloud.',False),
('4. Аркуш «SUS»: 10 відповідей кожного респондента за шкалою 1–5 (1 — зовсім не згоден, 5 — повністю згоден) одразу після трьох завдань.',False),
('5. Аркуш «Метрики» заповнюється сам: Completion Rate з 95 % довірчим інтервалом (adjusted Wald), Time on Task (середнє геометричне + 95 % ДІ), SUS з оцінкою за шкалою Sauro–Lewis, SUM.',False),
('Мінімум за завданням — 3 респонденти; формули працюють для 3–5. Рядки R4–R5 можна залишити порожніми.',False),
('',False),
('Приклад одного рядка «Завдання» (лише формат, не дані):  R1 · T1 · 1 · 42 · 1 · «Шукаю, де процесори… а, „Обрати процесор“» · ні',False),
('Приклад рядка SUS (лише формат):  R1 · 4 · 2 · 5 · 1 · 4 · 2 · 5 · 1 · 4 · 2',False)]
for i,(t,b) in enumerate(lines,1):
    c=s.cell(i,1,t); c.font=Font(name=F,bold=b,size=12 if b else 10); c.alignment=Alignment(wrap_text=True)
s.column_dimensions['A'].width=120
# ---------- Респонденти
r=wb.create_sheet('Респонденти')
head(r,1,['Код','Вік','Досвід з ПК','Чи збирав(ла) ПК','Пристрій тесту','Дата','Відеозапис (файл / посилання)'],[8,8,22,18,18,12,36])
dv=DataValidation(type='list',formula1='"так,ні"',allow_blank=True); r.add_data_validation(dv)
for i in range(NR):
    r.cell(i+2,1,f'R{i+1}').font=BD
    for j in range(2,8):
        c=r.cell(i+2,j); c.fill=IN; c.font=BL; c.border=BR
    dv.add(r.cell(i+2,4))
# ---------- Завдання
t=wb.create_sheet('Завдання')
head(t,1,['Респондент','Завдання','Успіх (1 / 0)','Час, с','Помилки','Think Aloud: цитати й проблеми','ln(час)','ln(час)²','Підказка (так / ні)'],[11,10,12,9,9,60,10,10,12])
hv=DataValidation(type='list',formula1='"так,ні"',allow_blank=True); t.add_data_validation(hv)
sv=DataValidation(type='list',formula1='"1,0"',allow_blank=True); t.add_data_validation(sv)
row=2
for k,(tid,_,_) in enumerate(TASKS):
    for i in range(NR):
        t.cell(row,1,f'R{i+1}').font=NB; t.cell(row,2,tid).font=NB
        for j in (3,4,5,6):
            c=t.cell(row,j); c.fill=IN; c.font=BL; c.border=BR
        t.cell(row,6).alignment=WR
        sv.add(t.cell(row,3)); c9=t.cell(row,9); c9.fill=IN; c9.font=BL; c9.border=BR; hv.add(c9)
        t.cell(row,7,f'=IF(AND(ISNUMBER(D{row}),D{row}>0),LN(D{row}),"")').number_format='0.000'
        t.cell(row,8,f'=IF(ISNUMBER(G{row}),G{row}^2,"")').number_format='0.000'
        row+=1
tl=row-1
t['D1'].comment=Comment('Секунди від моменту, коли респондент прочитав завдання, до появи результату (snackbar / підказка / новий бюджет) або до відмови.','PC Buddy')
# ---------- SUS
u=wb.create_sheet('SUS')
Q=['Я б хотів(ла) користуватися цим застосунком часто.','Застосунок надмірно складний.','Застосунком легко користуватися.',
   'Мені знадобилася б допомога технічного фахівця, щоб ним користуватися.','Різні функції застосунку добре поєднані між собою.',
   'У застосунку забагато непослідовності.','Більшість людей дуже швидко навчаться ним користуватися.','Користуватися застосунком дуже незручно.',
   'Я почувався(лася) впевнено, користуючись застосунком.','Мені довелося багато чого навчитися, перш ніж почати ним користуватися.']
head(u,1,['Респондент']+[f'Q{i}' for i in range(1,11)]+['Внесок непарних','Внесок парних','SUS (0–100)'],[11]+[6]*10+[12,12,12])
qv=DataValidation(type='whole',operator='between',formula1='1',formula2='5',allow_blank=True); u.add_data_validation(qv)
for i in range(NR):
    rr=i+2; u.cell(rr,1,f'R{i+1}').font=BD
    for j in range(2,12):
        c=u.cell(rr,j); c.fill=IN; c.font=BL; c.border=BR; qv.add(c)
    u.cell(rr,12,f'=IF(COUNT(B{rr}:K{rr})=10,(B{rr}-1)+(D{rr}-1)+(F{rr}-1)+(H{rr}-1)+(J{rr}-1),"")')
    u.cell(rr,13,f'=IF(COUNT(B{rr}:K{rr})=10,(5-C{rr})+(5-E{rr})+(5-G{rr})+(5-I{rr})+(5-K{rr}),"")')
    u.cell(rr,14,f'=IF(COUNT(B{rr}:K{rr})=10,2.5*(L{rr}+M{rr}),"")').number_format='0.0'
for i,q in enumerate(Q):
    u.cell(9+i,1,f'Q{i+1}').font=BD; c=u.cell(9+i,2,q); c.font=NB
u.cell(8,1,'Твердження SUS (українською, порядок оригіналу Brooke, 1996): непарні — позитивні, парні — негативні').font=BD
u.cell(20,1,'SUS = 2.5 × (Σ(непарні − 1) + Σ(5 − парні)).').font=Font(name=F,italic=True,color='555555')
# ---------- Метрики
m=wb.create_sheet('Метрики',1)
m['A1']='Метрики юзабіліті PC Buddy (Hi-Fi прототип ПЗ5) — рахуються автоматично'; m['A1'].font=Font(name=F,bold=True,size=12)
m['A2']='z (95 %)'; m['B2']=1.96; m['B2'].font=BL; m['B2'].fill=IN
m['C2']='Норматив SUS'; m['D2']=68; m['D2'].font=BL; m['D2'].fill=IN; m['D2'].comment=Comment('Середній SUS за базою Sauro (500+ досліджень) = 68, SD ≈ 12.5.','PC Buddy')
m['E2']='SD бенчмарку SUS'; m['F2']=12.5; m['F2'].font=BL; m['F2'].fill=IN
head(m,4,['Завдання','Опис','n','Успішних (Σ)','Completion Rate','ДІ 95 % від','ДІ 95 % до','Середній час, с','Геом. середнє, с','ДІ часу від, с','ДІ часу до, с','Ліміт часу (spec), с','P(час ≤ ліміту)','Помилок у середньому','SUM, %'],
     [9,38,5,10,11,10,10,11,11,10,10,11,12,11,9])
T='Завдання!'
for k,(tid,desc,spec) in enumerate(TASKS):
    rr=5+k; m.cell(rr,1,tid).font=BD; m.cell(rr,2,desc).font=NB
    m.cell(rr,3,f'=COUNTIFS({T}$B$2:$B${tl},A{rr},{T}$C$2:$C${tl},">=0")')
    m.cell(rr,4,f'=SUMIFS({T}$C$2:$C${tl},{T}$B$2:$B${tl},A{rr})')
    m.cell(rr,5,f'=IF(C{rr}=0,"",D{rr}/C{rr})')
    adj=f'((D{rr}+$B$2^2/2)/(C{rr}+$B$2^2))'
    m.cell(rr,6,f'=IF(C{rr}=0,"",MAX(0,{adj}-$B$2*SQRT({adj}*(1-{adj})/(C{rr}+$B$2^2))))')
    m.cell(rr,7,f'=IF(C{rr}=0,"",MIN(1,{adj}+$B$2*SQRT({adj}*(1-{adj})/(C{rr}+$B$2^2))))')
    nt=f'COUNTIFS({T}$B$2:$B${tl},A{rr},{T}$D$2:$D${tl},">0")'
    m.cell(rr,8,f'=IFERROR(AVERAGEIFS({T}$D$2:$D${tl},{T}$B$2:$B${tl},A{rr}),"")')
    mu=f'(SUMIFS({T}$G$2:$G${tl},{T}$B$2:$B${tl},A{rr})/{nt})'
    sd=f'SQRT((SUMIFS({T}$H$2:$H${tl},{T}$B$2:$B${tl},A{rr})-{nt}*{mu}^2)/({nt}-1))'
    m.cell(rr,9,f'=IFERROR(EXP({mu}),"")')
    m.cell(rr,10,f'=IFERROR(IF({nt}<2,"",EXP({mu}-TINV(0.05,{nt}-1)*{sd}/SQRT({nt}))),"")')
    m.cell(rr,11,f'=IFERROR(IF({nt}<2,"",EXP({mu}+TINV(0.05,{nt}-1)*{sd}/SQRT({nt}))),"")')
    c=m.cell(rr,12,spec); c.font=BL; c.fill=IN
    m.cell(rr,13,f'=IFERROR(IF({nt}<2,"",NORMSDIST((LN(L{rr})-{mu})/{sd})),"")')
    m.cell(rr,14,f'=IFERROR(AVERAGEIFS({T}$E$2:$E${tl},{T}$B$2:$B${tl},A{rr}),"")')
    m.cell(rr,15,f'=IF(C{rr}=0,"",IFERROR(AVERAGE(E{rr},M{rr},$G$13),""))')
    for j,fmt in zip(range(3,16),['0','0.0','0%','0%','0%','0.0','0.0','0.0','0.0','0','0%','0.0','0%']):
        m.cell(rr,j).number_format=fmt
        if j!=12: m.cell(rr,j).font=NB
    for j in range(1,16): m.cell(rr,j).border=BR
m['L4'].comment=Comment('Цільовий час для новачка. За замовчуванням ≈ 4–7 × час KLM з ПЗ5 (експерт без помилок): T1 7.45 с, T2 4.50 с; T3 — оцінка. Можна змінити.','PC Buddy')
m['A9']='Загалом по 3 завданнях'; m['A9'].font=BD
m['E9']='=IFERROR(AVERAGE(E5:E7),"")'; m['E9'].number_format='0%'
m['O9']='=IFERROR(AVERAGE(O5:O7),"")'; m['O9'].number_format='0%'
for c_ in ('E9','O9'): m[c_].font=BD
m['A11']='SUS'; m['A11'].font=Font(name=F,bold=True,size=12)
head(m,12,['n','Середній SUS','SD','ДІ 95 % від','ДІ 95 % до','Оцінка (Sauro–Lewis)','Перцентиль','Висновок'],None)
m['A13']='=COUNT(SUS!N2:N6)'
m['B13']='=IFERROR(AVERAGE(SUS!N2:N6),"")'; m['B13'].number_format='0.0'
m['C13']='=IFERROR(STDEV(SUS!N2:N6),"")'; m['C13'].number_format='0.0'
m['D13']='=IFERROR(MAX(0,B13-TINV(0.05,A13-1)*C13/SQRT(A13)),"")'; m['D13'].number_format='0.0'
m['E13']='=IFERROR(MIN(100,B13+TINV(0.05,A13-1)*C13/SQRT(A13)),"")'; m['E13'].number_format='0.0'
m['F13']='=IF(A13=0,"",LOOKUP(B13,{0,51.7,62.7,65,71.1,72.6,74.1,77.2,78.9,80.8,84.1},{"F","D","C-","C","C+","B-","B","B+","A-","A","A+"}))'
m['G13']='=IF(A13=0,"",NORMSDIST((B13-$D$2)/$F$2))'; m['G13'].number_format='0%'
m['H13']='=IF(A13=0,"",IF(B13>=80.3,"відмінно (вище 90 % продуктів)",IF(B13>=68,"вище середнього (≥ 68)","нижче середнього — потрібні зміни")))'
for c_ in ('A13','B13','C13','D13','E13','F13','G13','H13'): m[c_].font=NB; m[c_].border=BR
m['C13'].comment=None
m.cell(15,1,'SUM (спрощений Single Usability Metric, Sauro & Kindlund 2005): середнє трьох стандартизованих складових у відсотках — Completion Rate, P(час ≤ ліміту) за лог-нормальним розподілом, перцентиль SUS. '
            'ДІ для Completion Rate — adjusted Wald (Agresti–Coull), для часу — t-інтервал на ln(час), для SUS — t-інтервал.').font=Font(name=F,italic=True,color='555555')
m.cell(15,1).alignment=Alignment(wrap_text=True); m.merge_cells('A15:O16'); m.row_dimensions[15].height=30

wb.save('/home/claude/uiux-pc-buddy/lab-06/testing/PZ6_usability_metrics.xlsx')
