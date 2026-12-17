import sys; sys.path.insert(0,'/home/claude')
from klm5_data import *
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['font.family']='DejaVu Sans'
labels=['Задача 1\nДодати сумісний процесор','Задача 2\nЗначення терміна «сокет»']
b=[total(TASK1,BEFORE),total(TASK2,BEFORE)]; a=[total(TASK1,AFTER),total(TASK2,AFTER)]
fig,ax=plt.subplots(figsize=(9,3.6),dpi=200)
y=[1,0]; h=0.34
for yy,bb,aa in zip(y,b,a):
    ax.barh(yy+h/2+0.01,bb,height=h,color='#9AA39C')
    ax.barh(yy-h/2-0.01,aa,height=h,color='#4E6A2A')
    ax.text(bb+0.2,yy+h/2+0.01,f'{bb:.2f} с',va='center',fontsize=10,color='#22262C')
    ax.text(aa+0.2,yy-h/2-0.01,f'{aa:.2f} с  (−{(bb-aa)/bb*100:.1f} %)',va='center',fontsize=10,color='#22262C',fontweight='bold')
ax.set_yticks(y); ax.set_yticklabels(labels,fontsize=10)
ax.set_xlabel('Час виконання T_execute, с',fontsize=10); ax.set_xlim(0,16)
for s in ('top','right','left'): ax.spines[s].set_visible(False)
ax.spines['bottom'].set_color('#B4BEA9'); ax.tick_params(colors='#22262C',length=0)
ax.grid(axis='x',color='#E4E8DA',linewidth=0.8); ax.set_axisbelow(True)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color='#9AA39C',label='До: базовий потік (ПЗ3–ПЗ4)'),Patch(color='#4E6A2A',label='Після: Hi-Fi прототип (ПЗ5)')],
          loc='lower right',frameon=False,fontsize=9)
plt.tight_layout(); plt.savefig('/home/claude/uiux-pc-buddy/lab-05/calculations/klm-comparison.png')
