import json
from PIL import Image, ImageDraw, ImageFont
G=json.load(open('/home/claude/uiux-pc-buddy/lab-05/geometry.json'))
S='/home/claude/uiux-pc-buddy/lab-05/screens/'
fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20)
def rect(d,g,col,w=3,pad=0): d.rectangle([g['x']-pad,g['y']-pad,g['x']+g['w']+pad,g['y']+g['h']+pad],outline=col,width=w)
def ctr(g): return g['x']+g['w']/2, g['y']+g['h']/2
def label(d,xy,t,col):
    x,y=xy; bb=d.textbbox((x,y),t,font=fnt); d.rectangle([bb[0]-6,bb[1]-4,bb[2]+6,bb[3]+4],fill=(20,22,28)); d.text((x,y),t,font=fnt,fill=col)
RED=(242,120,110); GRN=(196,220,154); WH=(255,255,255)
# урок
im=Image.open(S+'hifi-lesson.png').convert('RGB').crop((0,0,1440,900)); d=ImageDraw.Draw(im)
st=(860,450); t=G['termSocketText']; p=G['termSocket']
d.line([st,ctr(p)],fill=WH,width=3); d.ellipse([st[0]-9,st[1]-9,st[0]+9,st[1]+9],fill=WH)
rect(d,t,RED,3); rect(d,p,GRN,3,pad=2)
label(d,(st[0]+16,st[1]-12),'Старт (860; 450)',WH)
import sys; sys.path.insert(0,'/home/claude'); from klm5_data import fitts
mt0=fitts((860,450),(t['x'],t['y'],t['w'],t['h']))[3]; mt1=fitts((860,450),(p['x'],p['y'],p['w'],p['h']))[3]
L1=(200,520); L2=(200,570)
d.line([(t['x']+t['w']/2,t['y']+t['h']),(L1[0]+40,L1[1])],fill=RED,width=2)
label(d,L1,f'Лише текст: W = {min(t["w"],t["h"]):.0f} px → MT = {mt0:.2f} с',RED)
label(d,L2,f'Зона з відступами 9 px: W = {min(p["w"],p["h"]):.0f} px → MT = {mt1:.2f} с',GRN)
im.save(S+'fitts-term.png')
# каталог
im=Image.open(S+'hifi-catalog.png').convert('RGB').crop((0,0,1440,900)); d=ImageDraw.Draw(im)
a=G['addFirst']; st=ctr(G['btnPick'])
d.line([st,ctr(a)],fill=WH,width=3); d.ellipse([st[0]-9,st[1]-9,st[0]+9,st[1]+9],fill=WH)
old={'x':a['x']+8,'y':a['y']+4,'w':a['w']-8,'h':40}
rect(d,old,RED,2); rect(d,a,GRN,3,pad=3)
label(d,(st[0]-330,st[1]+16),'Курсор після «Обрати процесор»',WH)
label(d,(a['x']-470,a['y']+a['h']+14),'40 px → MT 1.13 с;  48 px → MT 1.07 с',GRN)
im.save(S+'fitts-add.png')
