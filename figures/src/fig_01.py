import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')
import numpy as np, itertools, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from math import gcd
plt.rcParams.update({'font.size':14,'font.family':'DejaVu Sans'})
C='#D85A30';T='#1D9E75';D='#3a3a3a';L='#c9c9c9'
xy=lambda r,t,c=(0,0):(c[0]+r*np.sin(t),c[1]+r*np.cos(t))
f,ax=plt.subplots(2,2,figsize=(12.5,9.9));f.subplots_adjust(hspace=.24,wspace=.12)
for a in ax.flat:a.set_aspect('equal');a.axis('off');a.set_xlim(-2.1,2.1);a.set_ylim(-1.45,1.45)
def head(a,t,s):a.set_title(t,fontsize=17,pad=30);a.text(.5,1.02,s,transform=a.transAxes,ha='center',va='bottom',color='#555')
t=np.linspace(0,2*np.pi,400)
a=ax[0,0];head(a,'A. Cardinality','Do they fit? Small and large ring: yes')
for r in(.55,1.3):a.plot(*xy(r,t),color=D,lw=1.6)
for k in range(12):
    q=2*np.pi*k/12;p,s=xy(0,q),xy(1.3,q);a.plot([p[0],s[0]],[p[1],s[1]],color=C,lw=1,alpha=.75,zorder=1)
    for r in(.55,1.3):a.add_patch(Circle(xy(r,q),.055,fc=C,ec='white',lw=.8,zorder=3))
a=ax[0,1];head(a,'B. One more','Add one and move the rest along: they still fit')
for i,(u,l) in enumerate(zip(['new','1','2','3','4'],['1','2','3','4','5'])):
    x=-1.6+i*.72;g=i==0
    a.plot([x,x],[.42,-.42],color=T if g else '#999',lw=1.6)
    a.add_patch(Circle((x,.68),.26,fc=T if g else 'white',ec=T if g else D,lw=1.6));a.text(x,.67,u,ha='center',va='center',color='white' if g else D,fontsize=11 if g else 15)
    a.add_patch(Circle((x,-.68),.26,fc='white',ec=D,lw=1.6));a.text(x,-.69,l,ha='center',va='center',color=D,fontsize=15)
a.text(1.93,.66,'…',ha='center',va='center',fontsize=20);a.text(1.93,-.70,'…',ha='center',va='center',fontsize=20)
a.text(-1.6,1.12,'Things',ha='center',color='#555',fontsize=12);a.text(-1.6,-1.2,'Lines',ha='center',color='#555',fontsize=12)
def pic(a,c,r,b,m,lw=1.2):
    a.plot(*xy(r,t,c),color=L,lw=lw,zorder=1)
    for k in range(3):a.add_patch(Circle(xy(r,2*np.pi*k/3,c),m,fc=C if b[k] else 'white',ec=C,lw=1.5,zorder=3))
a=ax[1,0];head(a,'C. Power set','All pictures at once: 3 points, 8 pictures')
a.plot(*xy(.5,t,(-1.52,0)),color=L,lw=1.6)
for k in range(3):a.add_patch(Circle(xy(.5,2*np.pi*k/3,(-1.52,0)),.09,fc=D,ec=D,zorder=3))
a.annotate('',(-.60,0),(-.92,0),arrowprops=dict(arrowstyle='->',color='#777',lw=1.6))
for i,b in enumerate(sorted(itertools.product((0,1),repeat=3),key=lambda b:(sum(b),b[::-1]))):pic(a,(-.20+.61*(i%4),.46-.92*(i//4)),.22,b,.065)
a=ax[1,1];head(a,'D. Closure','Add everything they come arbitrarily near')
c=(-1.12,0);a.plot([],[])
Q=[p/q for q in range(1,10) for p in range(q) if gcd(p,q)==1]
P=np.array([xy(.78,2*np.pi*q,c) for q in Q]);a.plot(P[:,0],P[:,1],'o',color=D,ms=5)
a.annotate('',(.18,0),(-.16,0),arrowprops=dict(arrowstyle='->',color='#777',lw=1.6))
a.plot(*xy(.78,t,(1.12,0)),color=C,lw=3.2)
a.text(-1.12,-1.12,'rational points',ha='center',color='#555',fontsize=12);a.text(1.12,-1.12,'the whole circle',ha='center',color='#555',fontsize=12)
f.savefig(OUT+'fig-01-four-ideas.png',dpi=150,bbox_inches='tight',facecolor='white')
