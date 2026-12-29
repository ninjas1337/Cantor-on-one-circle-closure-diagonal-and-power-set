import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import random
G='#B3B3B3';GE='#5E5E5E';C='#D85A30';T='#1D9E75';plt.rcParams.update({'font.size':13,'font.family':'DejaVu Sans'})
R={'0':.14,'1':.31}
fl=lambda b:'1' if b=='0' else '0'
def dot(ax,x,y,b,col=G,e=GE):ax.add_patch(Circle((x,y),R[b],fc=col,ec=e,lw=.8,zorder=3))
def pol(r,a):return r*np.sin(a),r*np.cos(a)
def table(ax,S,mark,new=None,labels=True):
    N=len(S)
    for n in range(N):
        ax.plot([.5,N+.5],[-n-1]*2,color='#ccc',lw=.8,zorder=1);ax.text(0,-n-1,str(n+1),ha='center',va='center')
        for k in range(N):dot(ax,k+1,-n-1,S[n][k],C if mark and n==k else G)
        ax.text(n+1,-.2,str(n+1),ha='center',va='center')
    if mark:ax.plot([.6,N+.4],[-.6,-N-.4],color=C,lw=2,zorder=2)
    ax.text(-.75,-(N+1)/2,'Row',rotation=90,va='center',ha='center');ax.text((N+1)/2,.45,'Place',ha='center')
    ax.set_xlim(-1.3,N+1.3);ax.set_ylim(-N-1,1)
def rings(ax,S,mark,number=False):
    N=len(S);t=np.linspace(0,2*np.pi,400)
    for n in range(1,N+1):
        ax.plot(*pol(n,t),color='#ccc',lw=.8,zorder=1)
        for k in range(1,N+1):dot(ax,*pol(n,2*np.pi*k/N),S[n-1][k-1],C if mark and n==k else G)
    for k in range(1,N+1):
        ax.text(*pol(N+.75,2*np.pi*k/N),str(k),ha='center',va='center')
    if number:  # ring numbers, halfway between places 6 and 7
        for n in range(1,N+1):ax.text(*pol(n,2*np.pi*6.5/N),str(n),ha='center',va='center',fontsize=11,fontweight='bold',color='#1F5FA8',zorder=2,bbox=dict(boxstyle='square,pad=.12',fc='white',ec='none'))
    if mark:ax.plot(*pol(N*t/(2*np.pi),t),color=C,lw=2,zorder=2)
    ax.set_xlim(-N-1.2,N+1.2);ax.set_ylim(-N-1.2,N+1.2)
def newrow(ax,row,col,label):
    N=len(row)
    for k,b in enumerate(row):
        dot(ax,k+1,0,b,col);ax.text(k+1,-.75,str(k+1),ha='center',va='center')
    ax.text(.3,0,label,ha='right',va='center');ax.set_xlim(-2.6,N+3.5);ax.set_ylim(-1.1,.6)
def fin(f,axs,name):
    for a in axs:a.set_aspect('equal');a.axis('off')
    f.savefig(name,dpi=170,bbox_inches='tight',facecolor='white');plt.close(f)
S=["001011","110100","010101","100110","011011","101001"]
new=''.join(fl(S[i][i]) for i in range(6))
f=plt.figure(figsize=(11,6.6));g=f.add_gridspec(2,2,height_ratios=[6,1])
a=f.add_subplot(g[0,0]);b=f.add_subplot(g[0,1]);c=f.add_subplot(g[1,:])
table(a,S,1);rings(b,S,1);newrow(c,new,T,'New row');a.set_title('A. Straight rows');b.set_title('B. The same rows bent into rings')
fin(f,[a,b,c],OUT+'fig-05-list-as-table-and-rings.png')
def make(seed):
    q=random.Random(seed)
    while 1:
        S=[''.join(q.choice('01') for _ in range(8)) for _ in range(8)]
        d=''.join(S[i][i] for i in range(8))
        if 3<=d.count('1')<=5 and len(set(S))==8:break
    true=''.join(fl(x) for x in d);w=q.choice([2,3,4,5,6]);
    return S,true,w,true[:w]+fl(true[w])+true[w+1:]
for nm,seed,draw in((OUT+'fig-09-test-table.png',41,table),(OUT+'fig-10-test-rings.png',97,lambda ax,S,m:rings(ax,S,m,True))):
    S,tr,w,cand=make(seed)
    f=plt.figure(figsize=(7.6,9));g=f.add_gridspec(2,1,height_ratios=[8,1.1]);a=f.add_subplot(g[0]);c=f.add_subplot(g[1])
    draw(a,S,0);newrow(c,cand,T,'Candidate');fin(f,[a,c],nm)
