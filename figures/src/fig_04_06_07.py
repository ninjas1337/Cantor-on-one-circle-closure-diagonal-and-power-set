import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from math import gcd
plt.rcParams.update({'font.size':13,'font.family':'DejaVu Sans'})
C='#D85A30';G='#8a8a8a';D='#3a3a3a'
xy=lambda a,r=1:(r*np.sin(a),r*np.cos(a))
t=np.linspace(0,2*np.pi,800)
# rational points listed by denominator
Q=[(p,q) for q in range(1,60) for p in range(q) if gcd(p,q)==1]
f,ax=plt.subplots(1,4,figsize=(15,4.3))
for a in ax:a.set_aspect('equal');a.axis('off');a.set_xlim(-1.25,1.25);a.set_ylim(-1.25,1.25)
A=[2*np.pi*p/q for p,q in Q if q<=9]
ax[0].plot(*xy(np.array(A)),'o',color=D,ms=5)
ax[1].plot(*xy(t),color='#dcdcdc',lw=1.2)
for n,(p,q) in enumerate(Q[:40],1):
    h=1.2/2**n/2;s=np.linspace(2*np.pi*p/q-h,2*np.pi*p/q+h,40);ax[1].plot(*xy(s),color=C,lw=5,solid_capstyle='butt')
ax[2].plot(*xy(t),color=D,lw=2.5)
ax[3].plot(*xy(t),color='#c9c9c9',lw=11)
for a0,b0 in((.05,.17),(.25,.3),(.42,.64),(.8,.86)):ax[3].plot(*xy(2*np.pi*np.linspace(a0,b0,100)),color=C,lw=11,solid_capstyle='butt')
for a,s in zip(ax,('A. Rational points\n(first 28)','B. Arcs that cover them\nhave tiny total length','C. All points','D. One picture:\n0 or 1 at every point')):a.set_title(s)
f.savefig(OUT+'fig-06-three-cardinalities.png',dpi=160,bbox_inches='tight',facecolor='white');plt.close(f)
# torus
f=plt.figure(figsize=(13,5.6));g=f.add_gridspec(1,2,width_ratios=[1,1.35]);a=f.add_subplot(g[0]);b=f.add_subplot(g[1],projection='3d',computed_zorder=False)
for y in np.linspace(.125,.875,7):a.plot([0,1],[y,y],color='#cfcfcf',lw=1)
a.plot([0,1],[.2,.2],color=D,lw=2);a.plot([0,1],[0,1],color=C,lw=3);a.plot(.2,.2,'o',color=C,ms=11,mec='white')
a.set_xticks([0,.5,1],['0','π','2π']);a.set_yticks([0,.5,1],['0','π','2π']);a.set_xlabel('Place φ');a.set_ylabel('Row θ');a.set_aspect('equal');a.set_xlim(0,1);a.set_ylim(0,1)
a.set_title('A. The table: opposite\nedges are the same line',pad=14)
R,r=2,.85
T=lambda th,ph:((R+r*np.cos(ph))*np.cos(th),(R+r*np.cos(ph))*np.sin(th),r*np.sin(ph))
el,az=np.radians(48),np.radians(-60);cam=np.array([np.cos(el)*np.cos(az),np.cos(el)*np.sin(az),np.sin(el)])
u,v=np.meshgrid(np.linspace(0,2*np.pi,90),np.linspace(0,2*np.pi,60));b.plot_surface(*T(u,v),color='#e4e4e4',alpha=1,linewidth=0,shade=True,zorder=1)
def curve(th,ph,col,lw):
    P=np.array(T(th,ph));n=np.array([np.cos(ph)*np.cos(th),np.cos(ph)*np.sin(th),np.sin(ph)*np.ones_like(th)])
    vis=(cam@n)>0;Z=P.copy();Z[:,~vis]=np.nan;H=P.copy();H[:,vis]=np.nan
    b.plot(*H,color=col,lw=lw*.55,ls=(0,(2,2)),alpha=.6,zorder=3);b.plot(*Z,color=col,lw=lw,zorder=4)
one=np.ones_like(t);curve(.4*np.pi*one,t,D,2.2);curve(t,t,C,3.4)
p=.4*np.pi;b.plot(*[[q] for q in T(p,p)],'o',color=C,ms=10,mec='white',zorder=5)
b.view_init(48,-60);b.set_box_aspect((2*(R+r),2*(R+r),2*r),zoom=1.45);b.set_axis_off();b.set_title('B. The same table as a torus:\nthe diagonal is a closed helix')
f.savefig(OUT+'fig-04-torus-closed-helix.png',dpi=160,bbox_inches='tight',facecolor='white');plt.close(f)
# steps
f,ax=plt.subplots(1,2,figsize=(10,5));n=np.arange(1,401)
for a,al,s in zip(ax,(.4,(5**.5-1)/2),('A. Rational step, α = 2/5','B. Irrational step, α = 0.618…')):
    a.plot(*xy(t),color=G,lw=1.4);a.plot(*xy(2*np.pi*n*al,n/(n+12)),'o',color=C,ms=3.2);a.set_aspect('equal');a.axis('off');a.set_title(s)
f.savefig(OUT+'fig-07-rational-and-irrational-step.png',dpi=160,bbox_inches='tight',facecolor='white')
