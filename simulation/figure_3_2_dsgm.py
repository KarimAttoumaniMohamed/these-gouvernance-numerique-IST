# -*- coding: utf-8 -*-
"""Figure 3.2 du manuscrit : participation simulée P_i(t), équation (3.2), trois scénarios.
Simulation illustrative : paramètres posés, non estimés ; bornes 0,05 et 0,95 imposées par le code.
H est normalisée par ln(6). Aucun R², intervalle de confiance ni seuil d'équité n'est représenté.
Usage : python figure_3_2_dsgm.py [prefixe_de_sortie]"""
import sys, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
N=['États','Secteur privé','Société civile','Communauté technique','Utilisateurs finaux','Organisations internationales']
COL=['#4477aa','#ee6677','#228833','#ccbb44','#66ccee','#aa3377']
AL,BE,GA,DE,MU=.90,.15,.30,.40,.10
P0=np.array([.40,.35,.20,.28,.10,.35]); w=np.array([1,1,1.2,1.1,1.3,1.])
O=np.array([.10,.10,.42,.32,.52,.20]); S=np.array([.80,.70,.30,.52,.20,.60])
SC=[('Référence',None,np.zeros(6),'#555555'),('Intervention modérée',6,np.array([0,0,.3,.2,.4,.1]),'#4477aa'),('Intervention forte',5,np.array([0,0,.55,.4,.75,.2]),'#228833')]
def simule(t0,pi,T=20):
    """Renvoie les états t = 0..T (T transitions)."""
    P=[P0]
    for t in range(T):
        p=P[-1]; I=np.mean(p/p.max()*w)
        P.append(np.clip(AL*p+BE*S-GA*(O+MU*I)+DE*(pi if t0 is not None and t>=t0 else 0),.05,.95))
    return np.array(P)
def indices(P):
    q=P/P.sum(1,keepdims=True)
    return (P/P.max(1,keepdims=True)*w).mean(1), -(q*np.log(q)).sum(1)/np.log(6)
if __name__=='__main__':
    fig,ax=plt.subplots(2,3,figsize=(13,8.4),layout='constrained')
    for k,(nom,t0,pi,c) in enumerate(SC):
        P=simule(t0,pi); I,H=indices(P); a=ax[0,k]
        for i in range(6): a.plot(P[:,i],color=COL[i],label=N[i])
        a.set(ylim=(0,1),title=f'({"abc"[k]}) {nom}')
        if t0: a.axvline(t0,color='#999',ls=':',lw=1)
        for b,y in zip(ax[1],(I,H,P[:,4])): b.plot(y,color=c,label=nom)
    for b,tt in zip(ax[1],('(d) Inclusivité pondérée I','(e) Entropie H / ln(6)','(f) Participation des utilisateurs finaux')): b.set_title(tt)
    ax[0,0].set_ylabel('Participation P'); ax[0,0].legend(fontsize=7); ax[1,0].legend(fontsize=8)
    for a in ax[1,1:]: a.set_ylim(0,1.02)
    for a in ax.ravel(): a.grid(alpha=.2); a.set_xlabel('Pas de simulation'); a.set_xticks(range(0,21,5))
    o=sys.argv[1] if len(sys.argv)>1 else 'Figure_3_2_participation_scenarios'
    fig.savefig(o+'.png',dpi=200); fig.savefig(o+'.svg')
