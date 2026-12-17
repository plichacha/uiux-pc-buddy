import sys; sys.path.insert(0,'/home/claude')
from klm5_data import *
from wcag5 import pairs as _p, blend
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment
from openpyxl.formatting.rule import FormulaRule
F='Arial'; HB=Font(name=F,bold=True,color='FFFFFF'); HF=PatternFill('solid',start_color='2E3A2E')
NB=Font(name=F); BL=Font(name=F,color='0000FF'); BD=Font(name=F,bold=True); thin=Side(style='thin',color='B4BEA9')
BR=Border(top=thin,bottom=thin,left=thin,right=thin); WR=Alignment(wrap_text=True,vertical='top')
def head(ws,row,cols,widths=None):
    for i,c in enumerate(cols,1):
        x=ws.cell(row,i,c); x.font=HB; x.fill=HF; x.alignment=Alignment(wrap_text=True,vertical='center'); x.border=BR
    if widths:
        for i,w in enumerate(widths): ws.column_dimensions[chr(65+i)].width=w
def body(ws):
    for r in ws.iter_rows(min_row=1):
        for x in r:
            if x.font is None or x.font.name!=F: x.font=Font(name=F,bold=x.font.bold if x.font else False,color=x.font.color if x.font else None)
wb=Workbook()
# --- Оператори
o=wb.active; o.title='Оператори'
o['A1']='Нормативи операторів KLM (значення з методичних матеріалів курсу, ПЗ5)'; o['A1'].font=Font(name=F,bold=True,size=12)
head(o,3,['Оператор','Опис','Час, с'],[12,44,10])
for i,(k,d,t) in enumerate(OPS,4):
    o.cell(i,1,k).font=BD; o.cell(i,2,d).font=NB; c=o.cell(i,3,t); c.font=BL; c.number_format='0.00'
    for j in (1,2,3): o.cell(i,j).border=BR
o['A11']='Сині значення — вхідні дані: зміни їх, і всі розрахунки на інших аркушах перерахуються.'; o['A11'].font=Font(name=F,italic=True,color='555555')
# --- KLM
k=wb.create_sheet('KLM')
k['A1']='Декомпозиція задач на оператори KLM: «до» (базовий потік ПЗ3–ПЗ4) і «після» (Hi-Fi прототип ПЗ5)'; k['A1'].font=Font(name=F,bold=True,size=12)
head(k,3,['Задача','Варіант','№','Дія','Оператор','Кількість','t оператора, с','Час кроку, с'],[46,26,5,52,10,10,14,13])
r=4; n=0; prev=None
for t,v,d,op,cnt in STEPS:
    n = n+1 if (t,v)==prev else 1; prev=(t,v)
    vals=[t,v,n,d,op,cnt]
    for j,val in enumerate(vals,1): x=k.cell(r,j,val); x.font=BL if j==6 else NB; x.border=BR; x.alignment=WR
    g=k.cell(r,7,f'=INDEX(Оператори!$C$4:$C$9,MATCH(E{r},Оператори!$A$4:$A$9,0))'); g.number_format='0.00'
    h=k.cell(r,8,f'=F{r}*G{r}'); h.number_format='0.00'
    for x in (g,h): x.font=NB; x.border=BR
    r+=1
last=r-1
# --- Підсумок
s=wb.create_sheet('Підсумок',1)
s['A1']='Підсумок KLM: час виконання задач до і після оптимізації'; s['A1'].font=Font(name=F,bold=True,size=12)
head(s,3,['Задача','До, с','Після, с','Економія, с','Скорочення, %','У скільки разів швидше'],[56,10,10,12,14,14])
for i,t in enumerate((TASK1,TASK2),4):
    s.cell(i,1,t).font=NB
    s.cell(i,2,f'=SUMIFS(KLM!$H$4:$H${last},KLM!$A$4:$A${last},A{i},KLM!$B$4:$B${last},"{BEFORE}")')
    s.cell(i,3,f'=SUMIFS(KLM!$H$4:$H${last},KLM!$A$4:$A${last},A{i},KLM!$B$4:$B${last},"{AFTER}")')
    s.cell(i,4,f'=B{i}-C{i}'); s.cell(i,5,f'=IF(B{i}=0,0,D{i}/B{i})'); s.cell(i,6,f'=IF(C{i}=0,0,B{i}/C{i})')
    for j,fmt in zip(range(2,7),['0.00','0.00','0.00','0.0%','0.00"×"']):
        s.cell(i,j).number_format=fmt; s.cell(i,j).font=NB
    for j in range(1,7): s.cell(i,j).border=BR
s['A6']='Разом за дві задачі'; s['A6'].font=BD
for j,col in zip(range(2,5),'BCD'): x=s.cell(6,j,f'=SUM({col}4:{col}5)'); x.number_format='0.00'; x.font=BD
s['E6']='=IF(B6=0,0,D6/B6)'; s['E6'].number_format='0.0%'; s['E6'].font=BD
s['A8']='Послідовності операторів'; s['A8'].font=BD
rr=9
for t in (TASK1,TASK2):
    for v in (BEFORE,AFTER):
        s.cell(rr,1,f'{t.split(".")[0]} — {v}').font=NB; s.cell(rr,2,seq(t,v)).font=Font(name='Consolas'); rr+=1
# --- Фіттс
f=wb.create_sheet('Фіттс')
f['A1']='Закон Фіттса: MT = a + b·log2(2D/W + 1). Координати — центри елементів, виміряні у прототипі (вікно 1440×900).'; f['A1'].font=Font(name=F,bold=True,size=12)
f['A2']='a, с'; f['B2']=A_F; f['C2']='b, с/біт'; f['D2']=B_F; f['E2']='P (KLM), с'; f['F2']='=Оператори!C5'
for c_ in ('B2','D2'): f[c_].font=BL
f['B2'].comment=Comment('Емпіричні константи для миші з методичних матеріалів курсу (приклад ПЗ5).','PC Buddy')
head(f,4,['Переміщення','Варіант','Старт X','Старт Y','Ціль X','Ціль Y','Ширина, px','Висота, px','Центр X','Центр Y','D, px','W, px','ID, біт','MT, с','MT < P?'],
     [52,8,9,9,9,9,10,10,9,9,9,8,9,9,10])
for i,(nm,v,st,rc) in enumerate(FITTS,5):
    vals=[nm,v,st[0],st[1],round(rc[0],1),round(rc[1],1),round(rc[2],1),round(rc[3],1)]
    for j,val in enumerate(vals,1): x=f.cell(i,j,val); x.font=BL if 3<=j<=8 else NB
    f.cell(i,9,f'=E{i}+G{i}/2'); f.cell(i,10,f'=F{i}+H{i}/2')
    f.cell(i,11,f'=SQRT((I{i}-C{i})^2+(J{i}-D{i})^2)'); f.cell(i,12,f'=MIN(G{i},H{i})')
    f.cell(i,13,f'=LOG(2*K{i}/L{i}+1,2)'); f.cell(i,14,f'=$B$2+$D$2*M{i}'); f.cell(i,15,f'=IF(N{i}<$F$2,"так","ні")')
    for j,fmt in zip(range(9,15),['0','0','0','0','0.00','0.000']): f.cell(i,j).number_format=fmt; f.cell(i,j).font=NB
    f.cell(i,15).font=NB
    for j in range(1,16): f.cell(i,j).border=BR
fl=4+len(FITTS)
f.cell(fl+2,1,'W береться як менший розмір цілі (модель «smaller-of», MacKenzie) — консервативна оцінка для двовимірних цілей. Старт (860; 450) — центр робочої області праворуч від бічної панелі.').font=Font(name=F,italic=True,color='555555')
# --- WCAG
w=wb.create_sheet('WCAG')
w['A1']='Контраст за WCAG 2.1, рівень AA: текст ≥ 4.5:1 (SC 1.4.3), межі й стани UI-компонентів ≥ 3:1 (SC 1.4.11)'; w['A1'].font=Font(name=F,bold=True,size=12)
head(w,3,['Елемент','Передній план','Фон','Тип','Поріг','L переднього','L фону','Контраст','Результат AA'],[44,14,14,8,8,12,10,10,22])
SC='#1E2129'; SCHH='#30343E'
rows=[(n,f_,b_,'текст' if k_=='text' else 'UI') for n,f_,b_,k_ in _p if not n.startswith('Switch вимк.')]
rows+= [('Switch вимк. — повзунок (перша версія, outline)','#6F7C73',SCHH,'UI'),
        ('Switch вимк. — повзунок (виправлено, on-surface-variant)','#B4BEA9',SCHH,'UI'),
        ('Switch вимк. — межа доріжки на картці','#6F7C73',SC,'UI')]
def lum(cell):
    ch=lambda p: f'((HEX2DEC(MID({cell},{p},2))/255))'
    lin=lambda p: f'IF({ch(p)}<=0.03928,{ch(p)}/12.92,(({ch(p)}+0.055)/1.055)^2.4)'
    return f'=0.2126*{lin(2)}+0.7152*{lin(4)}+0.0722*{lin(6)}'
for i,(nm,fg,bg,tp) in enumerate(rows,4):
    for j,val in enumerate([nm,fg,bg,tp],1): x=w.cell(i,j,val); x.font=BL if j in (2,3) else NB
    w.cell(i,5,f'=IF(D{i}="текст",4.5,3)').number_format='0.0'
    w.cell(i,6,lum(f'B{i}')).number_format='0.0000'; w.cell(i,7,lum(f'C{i}')).number_format='0.0000'
    w.cell(i,8,f'=(MAX(F{i},G{i})+0.05)/(MIN(F{i},G{i})+0.05)').number_format='0.00":1"'
    w.cell(i,9,f'=IF(H{i}>=E{i},"пройдено","не пройдено")')
    for j in range(1,10): w.cell(i,j).border=BR; w.cell(i,j).font=Font(name=F,color='0000FF' if j in (2,3) else '000000')
    if 'Не підходить' in nm: w.cell(i,3).comment=Comment('Фон бейджа rgba(140,29,24,.45) поверх картки #1E2129, змішаний колір = #501F21.','PC Buddy')
wl=3+len(rows)
w.conditional_formatting.add(f'I4:I{wl}',FormulaRule(formula=[f'I4="не пройдено"'],font=Font(name=F,color='C00000',bold=True)))
w.cell(wl+2,1,'Неактивні елементи (текст 38 %, напр. #676A69 на #14161C ≈ 3.3:1) не підлягають вимозі контрасту — виняток WCAG 1.4.3.').font=Font(name=F,italic=True,color='555555')
w.cell(wl+3,1,'Кольори — ролі темної схеми MD3 з файлу lab-05/prototype/md3.css.').font=Font(name=F,italic=True,color='555555')
for ws in wb.worksheets: ws.freeze_panes=None
k.freeze_panes='A4'
wb.save('/home/claude/uiux-pc-buddy/lab-05/calculations/PZ5_KLM_Fitts_WCAG.xlsx')
