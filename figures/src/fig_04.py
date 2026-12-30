import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import Circle
plt.rcParams.update({'font.size':14,'font.family':'DejaVu Sans'})
C='#D85A30';T='#1D9E75';D='#3a3a3a'
r0,r1,S=.42,2.0,7;R=lambda n:r1-(r1-r0)*.62**n
xy=lambda r,u:(r*np.sin(2*np.pi*u),r*np.cos(2*np.pi*u))
start,way=1,(1,0,1,1,0,0,1)
f,ax=plt.subplots(1,2,figsize=(12.5,6.6));f.subplots_adjust(wspace=.08)
for a,gap,h,s in ((ax[0],0,'A. No gaps','The ends fill the whole circle'),(ax[1],1/3,'B. A gap at every split','The ends are Cantor’s fractal')):
    a.set_aspect('equal');a.axis('off');a.set_xlim(-2.15,2.15);a.set_ylim(-2.15,2.15);a.set_title(h,fontsize=17,pad=30);a.text(.5,1.02,s,transform=a.transAxes,ha='center',va='bottom',color='#555')
    split=lambda p:[(p[0],p[0]+(p[1]-p[0])*(1-gap)/2),(p[1]-(p[1]-p[0])*(1-gap)/2,p[1])]
    I=[q for p in split((0,1)) for q in split(p)];mid=lambda p:(p[0]+p[1])/2
    t=np.linspace(0,1,400);a.plot(*xy(r0,t),color=D,lw=1.6)
    for p in I:a.add_patch(Circle(xy(r0,mid(p)),.05,fc=D,ec='white',lw=.8,zorder=4))
    seg=[];p=I[start];path=[xy(r0,mid(p))]
    for n in range(S):
        J=[q for p0 in I for q in split(p0)];seg+=[(xy(R(n),mid(I[i//2])),xy(R(n+1),mid(q))) for i,q in enumerate(J)];I=J
        p=split(p)[way[n]];path.append(xy(R(n+1),mid(p)))
    a.add_collection(LineCollection(seg,colors='#8a8a8a',lw=.7,zorder=1))
    a.plot(*zip(*path),color=C,lw=2.8,zorder=3,solid_joinstyle='round')
    if gap:a.plot(*xy(r1+.06,np.array([mid(q) for q in I])),'o',color=T,ms=3.4,mew=0,zorder=2)
    else:a.plot(*xy(r1+.06,t),color=T,lw=3.6,zorder=2)
f.savefig(OUT+'fig-04-rays-that-split-forever.png',dpi=150,bbox_inches='tight',facecolor='white')
