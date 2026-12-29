import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':12,'font.family':'DejaVu Sans'})
C='#D85A30';G='#8a8a8a';d=np.pi/6
f=plt.figure(figsize=(15,4.8));g=f.add_gridspec(1,3,width_ratios=[1,1,1.5],wspace=.08)
a=f.add_subplot(g[0]);b=f.add_subplot(g[1]);c=f.add_subplot(g[2])
N=7;u=np.linspace(0,12,600);s=np.linspace(0,N+.5,400)
for n in range(1,N+1):
    a.plot([0,N+.7],[n,n],color=G,lw=.9);a.plot(range(1,N+1),[n]*N,'o',color='#c4c4c4',mec=G,ms=5)
a.plot(s,s,color=C,lw=2);a.plot(range(1,N+1),range(1,N+1),'o',color=C,ms=8)
a.set_xlim(-.2,N+.8);a.set_ylim(N+.8,-.2);a.set_aspect('equal');a.set_xlabel('Place u');a.set_ylabel('Row v')
a.set_xticks(range(1,N+1));a.set_yticks(range(1,N+1))
for x in('top','right'):a.spines[x].set_visible(False)
a.set_title('A. Straight rows:\nt = u + iv')
w=lambda t:np.exp(1j*d*t)
for n in range(1,N+1):
    z=w(u+1j*n);b.plot(z.real,z.imag,color=G,lw=.9)
    z=w(np.arange(1,N+1)+1j*n);b.plot(z.real,z.imag,'o',color='#c4c4c4',mec=G,ms=4)
s2=np.linspace(.45,14,500);z=w((1+1j)*s2);b.plot(z.real,z.imag,color=C,lw=2)
z=w((1+1j)*np.arange(1,N+1));b.plot(z.real,z.imag,'o',color=C,ms=8)
b.set_aspect('equal');b.axis('off');b.set_title('B. First coordinate: rings and\na logarithmic spiral')
U=np.linspace(0,19,1200);pr=lambda p,z:(.21*p-.30*z.real,z.imag)
c.plot([0,.21*20],[0,0],color='#bbb',lw=.9,ls='--')
for n,col in zip((1,2,3),('#b0b0b0','#808080','#4d4d4d')):
    X,Y=pr(U,w(U+1j*n));c.plot(X,Y,color=col,lw=2,label=f'Row {n}')
X,Y=pr(s3:=np.linspace(.5,16,500),w((1+1j)*s3));c.plot(X,Y,color=C,lw=2.6,label='Diagonal')
k=np.arange(1,4);X,Y=pr(k,w((1+1j)*k));c.plot(X,Y,'o',color=C,ms=8,zorder=5)
c.annotate('Place u',(.21*20,0),xytext=(4,0),textcoords='offset points',va='center',fontsize=11)
c.legend(loc='lower center',ncol=4,frameon=False,fontsize=10.5,bbox_to_anchor=(.5,-.42),handlelength=1.4,columnspacing=1.2)
c.set_aspect('equal');c.axis('off');c.set_xlim(-.4,4.4)
c.set_title('C. With the place as an axis:\neach row is a helix')
for x in (a,b,c):x.set_anchor('C')
f.savefig(OUT+'fig-08-complex-helix.png',dpi=170,bbox_inches='tight',facecolor='white')
# checks: injectivity bound, diagonal on r=exp(-theta), escape
t=np.array([p+1j*n for n in range(1,41) for p in range(1,41)]);T=np.abs(t[:,None]-t[None]);W=np.abs(w(t)[:,None]-w(t)[None])
D=np.hypot(T,W);print('min separation',D[T>0].min())
q=np.linspace(.1,20,50);print('r=e^-theta',np.allclose(abs(w((1+1j)*q)),np.exp(-d*q)))
