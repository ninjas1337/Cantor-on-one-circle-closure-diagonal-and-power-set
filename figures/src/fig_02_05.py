import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')
import numpy as np, random, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
plt.rcParams.update({'font.size':13,'font.family':'DejaVu Sans'})
C='#D85A30';T='#1D9E75';K=8;q=random.Random(5)
while 1:
    F=[[q.randint(0,1) for _ in range(K)] for _ in range(K)]
    d=[F[i][i] for i in range(K)];g=[1-x for x in d]
    if 3<=sum(d)<=5 and all(2<=sum(r)<=6 for r in F):break
assert g not in F
xy=lambda r,k,c=(0,0):(c[0]+r*np.sin(2*np.pi*k/K),c[1]+r*np.cos(2*np.pi*k/K))
def ax0(s,l):
    f,a=plt.subplots(figsize=(s,s));a.set_aspect('equal');a.axis('off');a.set_xlim(-l,l);a.set_ylim(-l,l);return f,a
f,a=ax0(7,1.0)
a.add_patch(Circle((0,0),.33,fc='none',ec='#bbb',lw=1.2))
for i in range(1,K+1):
    m=xy(.75,i);a.add_patch(Circle(m,.16,fc='none',ec='#ccc',lw=.8))
    for j in range(1,K+1):
        h=i==j;c=C if h else '#444';a.add_patch(Circle(xy(.16,j,m),.034 if h else .023,fc=c if F[i-1][j-1] else 'white',ec=c,lw=2 if h else 1,zorder=3))
    p,r=xy(.40,i),xy(.54,i);a.plot([p[0],r[0]],[p[1],r[1]],color=C,lw=1.5)
    a.add_patch(Circle(xy(.33,i),.05,fc=T if g[i-1] else 'white',ec=T,lw=2.2,zorder=3))
a.text(0,0,'New\npicture',ha='center',va='center',color='#0F6E56')
f.savefig(OUT+'fig-02-people-on-a-circle.png',dpi=160,bbox_inches='tight',facecolor='white')
f,a=ax0(7,10.4)
t=np.linspace(0,K,500);a.plot(*xy(t,t),color=C,lw=2.4,zorder=2)
for n in range(1,K+1):
    a.add_patch(Circle((0,0),n,fc='none',ec='#ccc',lw=.8))
    for k in range(1,K+1):a.add_patch(Circle(xy(n,k),.31 if F[n-1][k-1] else .15,fc=C if n==k else '#a8a8a8',ec='white',lw=.6,zorder=3))
for k in range(1,K+1):a.add_patch(Circle(xy(9.5,k),.55 if g[k-1] else .27,fc=T,ec='none'))
f.savefig(OUT+'fig-05-rings-of-different-sizes.png',dpi=160,bbox_inches='tight',facecolor='white')
print(F,d,g)
