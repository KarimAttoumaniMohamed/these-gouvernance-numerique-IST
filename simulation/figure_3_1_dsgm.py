# -*- coding: utf-8 -*-
"""Figure 3.1 revisee : fleche (sens), poids W et distance d = -ln W lisibles separement.
Poids repris de generate_figures.py (v3.1.0). Sorties PNG et SVG."""
import math, sys
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch
from matplotlib.lines import Line2D
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9})
fr=lambda x,n:f"{x:.{n}f}".replace('.',',')
C={'E':'#2166ac','SP':'#d62728','SC':'#2ca02c','CT':'#d9690a','UF':'#8457b3','OI':'#8c564b'}
L={'E':'États','SP':'Secteur\nprivé','SC':'Société\ncivile','CT':'Communauté\ntechnique','UF':'Utilisateurs\nfinaux','OI':'Org.\ninternat.'}
W={('E','SP'):.8,('E','SC'):.6,('E','CT'):.5,('CT','UF'):.9,('CT','E'):.4,('SP','UF'):.7,('SP','E'):.6,('OI','E'):.5,('OI','SC'):.4,('SC','CT'):.4,('SC','E'):.3}
pos={'OI':(.8,5.0),'E':(4.1,3.55),'SP':(8.6,5.0),'SC':(.8,1.15),'CT':(5.0,.62),'UF':(9.0,1.35)}
deg={n:sum(n in e for e in W) for n in C}
rad={n:.86*math.sqrt(deg[n]/7) if n!='UF' else .86*math.sqrt(2/7) for n in C}
def cls(w): return ('#9a9a9a' if w<=.4 else '#5a5a5a' if w<=.6 else '#000000')
fig=plt.figure(figsize=(7.05,5.0))
ax=fig.add_axes([.01,.05,.98,.89]); ax.set_xlim(-.25,10.0); ax.set_ylim(-1.0,6.15); ax.set_aspect('equal'); ax.axis('off')
ax.set_title("Réseau d'influence : sens, poids W et distance d",fontsize=10.5)
nodes={}
for n,(x,y) in pos.items():
    r=rad[n]; nodes[n]=Circle((x,y),r,fc=C[n],ec='white',lw=1,zorder=3); ax.add_patch(nodes[n])
    if n in('E','SP','SC','CT'): ax.text(x,y,L[n],ha='center',va='center',color='white',fontweight='bold',fontsize=11 if n=='E' else (6.9 if n=='SP' else 7.6 if n=='SC' else 5.9),zorder=4)
    else: ax.text(x,y+(r+.12 if n=='OI' else -r-.12),L[n].replace('\n',' ') if n=='UF' else L[n].replace('\n',' '),ha='center',va='bottom' if n=='OI' else 'top',color=C[n],fontweight='bold',fontsize=8.5,zorder=4)
for (u,v),w in W.items():
    k=(.42 if {u,v}=={'E','CT'} else .17) if (v,u) in W else 0
    a,b=np.array(pos[u]),np.array(pos[v])
    ax.add_patch(FancyArrowPatch(a,b,connectionstyle=f'arc3,rad={k}',patchA=nodes[u],patchB=nodes[v],shrinkA=2,shrinkB=2,
        arrowstyle='-|>,head_length=7,head_width=3.6',lw=1.7,color=cls(w),zorder=2))
    dx,dy=b-a; ctrl=(a+b)/2+k*np.array([dy,-dx])
    ln=math.hypot(dx,dy); t0,t1=(rad[u]+.05)/ln,1-(rad[v]+.05)/ln; t=(t0+t1)/2
    m=(1-t)**2*a+2*t*(1-t)*ctrl+t*t*b
    ax.text(*m,f"W = {fr(w,1)}\nd = {fr(-math.log(w),2)}",ha='center',va='center',fontsize=7.4,linespacing=1.15,zorder=5,
        bbox=dict(boxstyle='round,pad=.22',fc='white',ec=cls(w),lw=1))
h=[Line2D([],[],color=c,lw=1.7,label=l) for c,l in (('#9a9a9a','W ≤ 0,4 (d ≥ 0,92)'),('#5a5a5a','W = 0,5 ou 0,6'),('#000000','W ≥ 0,7 (d ≤ 0,36)'))]
ax.legend(handles=h,loc='lower center',bbox_to_anchor=(.5,-.035),ncol=3,frameon=False,fontsize=8,title="Flèche : de l'acteur influent vers l'acteur influencé (épaisseur constante)",title_fontsize=8)
o=sys.argv[1] if len(sys.argv)>1 else 'Figure_3_1_DSGM'
fig.savefig(o+'.png',dpi=300,facecolor='white'); fig.savefig(o+'.svg',facecolor='white')
