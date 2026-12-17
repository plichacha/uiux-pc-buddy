def lin(c):
    c/=255; return c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
def L(h):
    h=h.lstrip('#'); r,g,b=[int(h[i:i+2],16) for i in (0,2,4)]
    return 0.2126*lin(r)+0.7152*lin(g)+0.0722*lin(b)
def cr(a,b):
    la,lb=L(a),L(b); hi,lo=max(la,lb),min(la,lb); return (hi+0.05)/(lo+0.05)
def blend(fg,a,bg):
    fg=fg.lstrip('#');bg=bg.lstrip('#')
    return '#'+''.join('%02X'%round(int(fg[i:i+2],16)*a+int(bg[i:i+2],16)*(1-a)) for i in (0,2,4))
S='#14161C'; SC='#1E2129'; SCL='#191B22'; SCH='#262A33'; SCHH='#30343E'
P='#C4DC9A'; OP='#14161C'; SECC='#2E3A2E'; ONS='#EEF2E6'; OSV='#B4BEA9'; OUT='#6F7C73'; ERR='#F2B8B5'
IS='#E4E8DA'; IOS='#22262C'; IP='#4E6A2A'
badge_no=blend('#8C1D18',.45,SC)
pairs=[
('Filled button — мітка',OP,P,'text'),
('Tonal button — мітка',P,SECC,'text'),
('Outlined / Text button — мітка',P,S,'text'),
('Основний текст на фоні',ONS,S,'text'),
('Текст у картці (surface-container)',ONS,SC,'text'),
('Вторинний текст у картці',OSV,SC,'text'),
('Пункт навігації — неактивний',OSV,SCL,'text'),
('Пункт навігації — активний',P,SECC,'text'),
('Filter chip — не обраний',OSV,S,'text'),
('Filter chip — обраний',P,SECC,'text'),
('Text field — мітка',OSV,S,'text'),
('Text field — помилка',ERR,S,'text'),
('Термін у тексті уроку',P,SC,'text'),
('Rich tooltip — текст',OSV,SCHH,'text'),
('Бейдж «Сумісний»',P,SECC,'text'),
('Бейдж «Не підходить»',ERR,badge_no,'text'),
('Snackbar — текст',IOS,IS,'text'),
('Snackbar — дія «Скасувати»',IP,IS,'text'),
('Search bar — підказка',OSV,SCH,'text'),
('Межа text field / outlined',OUT,S,'ui'),
('Фокус-рамка (2px primary)',P,S,'ui'),
('Switch вимк. — повзунок',OUT,SCHH,'ui'),
('Switch увімк. — доріжка',P,S,'ui'),
]
for n,f,b,k in pairs: print(f'{cr(f,b):6.2f} {k} {n} {f} {b}')
print('badge_no bg',badge_no)
print('disabled', blend(ONS,.38,S), cr(blend(ONS,.38,S), S))
