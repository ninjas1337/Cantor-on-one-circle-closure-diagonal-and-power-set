import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
plt.rcParams.update({'font.size':14,'font.family':'DejaVu Sans'})
C='#D85A30';T='#1D9E75';D='#3a3a3a';L='#c9c9c9'
H=[(0,1,1),(1,1,0),(0,0,1)]  # what persons 1, 2 and 3 hold, places 1 to 3
new=tuple(1-H[i][i] for i in range(3));assert new not in H
P=sorted([tuple(n>>k&1 for k in range(3)) for n in range(8)],key=lambda b:(sum(b),b[::-1]))
t=np.linspace(0,2*np.pi,200);xy=lambda r,q,c:(c[0]+r*np.sin(q),c[1]+r*np.cos(q))
f,a=plt.subplots(figsize=(9.6,7.6));a.set_aspect('equal');a.axis('off');a.set_xlim(-4.2,4.2);a.set_ylim(-3.5,3.2)
def pic(c,r,b,own=None,col=D,lw=1.4,m=.13):
    a.plot(*xy(r,t,c),color=col if col==T else L,lw=2.6 if col==T else lw,zorder=1)
    for k in range(3):
        e=C if k==own else col;a.add_patch(Circle(xy(r,2*np.pi*k/3,c),m,fc=e if b[k] else 'white',ec=e,lw=2,zorder=3))
a.text(0,3.0,'What each person holds',ha='center',color='#555')
for i,x in enumerate((-2.4,0,2.4)):
    pic((x,1.95),.52,H[i],i);a.text(x,1.0,f'Person {i+1}',ha='center',color=D)
a.plot([-4,4],[.62,.62],color='#ddd',lw=1)
a.text(0,.22,'All eight pictures',ha='center',color='#555')
for n,b in enumerate(P):
    c=(-3+2*(n%4),-.72-1.72*(n//4));g=b==new;w=[str(i+1) for i in range(3) if H[i]==b]
    pic(c,.44,b,None,T if g else D,m=.115);a.text(c[0],c[1]-.80,'held by '+', '.join(w) if w else 'nobody',ha='center',va='center',fontsize=13,color=T if g else (D if w else '#777'),fontweight='bold' if g else 'normal')
f.savefig(OUT+'fig-03-the-picture-nobody-holds.png',dpi=150,bbox_inches='tight',facecolor='white')
