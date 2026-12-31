"""Test par categorie d'acteurs (IGF) et controle du proxy de financement. Ce n'est PAS le DSGM complet.

Modele reduit : P_i(t+1) = alpha P_i(t) + c_i. Soutien S_i et obstacles O_i supposes constants (dans c_i) ;
I(t) et pi_i(t) omis, faute de mesure. Utilisateurs finaux absents des donnees IGF.
Decoupage principal : transitions cibles <= 2018 pour l'estimation, 2019-2025 pour le test.
Le R2 regroupe entre acteurs reflete surtout les ecarts permanents entre categories : lire le R2 intra-acteur.
Usage : python scripts/test_panel_acteurs_v04.py
"""
from pathlib import Path
import numpy as np, pandas as pd
B=Path(__file__).resolve().parents[1]; D=B/'data'; R=B/'results'
STRICT={'Government':'Gouvernements','Private sector':'Secteur prive','Civil society':'Societe civile','Technical community':'Communaute technique','IGO':'Organisations internationales'}
LARGE={**STRICT,'Government and parliament':'Gouvernements','Legislator':'Gouvernements','Internet community':'Communaute technique','Academic and technical':'Communaute technique'}
raw=pd.read_csv(D/'igf_stakeholders_raw.csv')
raw=raw[raw.basis.ne('online')].copy()          # 2016 et 2017 : perimetre sur site
tot=raw[raw.unit.eq('count')].groupby('year').value.sum()
raw['p']=[v/tot[y] if u=='count' else v/100 for v,u,y in zip(raw.value,raw.unit,raw.year)]
def panel(m):
    a=raw.assign(n=raw.category.map(m)).dropna(subset=['n'])
    return a.groupby(['year','n']).p.sum().unstack()
def transitions(P):
    return pd.DataFrame([(y+1,n,P.at[y,n],P.at[y+1,n]) for n in P for y in P.index if y+1 in P.index and pd.notna(P.at[y,n]) and pd.notna(P.at[y+1,n])],columns=['ty','n','lag','y'])
def fit(t):
    k=sorted(t.n.unique()); X=np.column_stack([t.lag]+[(t.n==i)*1. for i in k])
    a=float(np.clip(np.linalg.lstsq(X,t.y,rcond=None)[0][0],0,1))
    return a,{i:(t.y-a*t.lag)[t.n==i].mean() for i in k}
def score(y,p,m):
    e=((y-p)**2).sum()
    return dict(n=len(y),r2=1-e/((y-y.mean())**2).sum(),r2_intra=1-e/((y-m)**2).sum(),rmse_pp=100*np.sqrt(e/len(y)))
rows=[]
def run(name,P,cut,drop=()):
    q=transitions(P); tr=q[q.ty<=cut]; te=q[(q.ty>cut)&~q.ty.isin(drop)&~(q.ty-1).isin(drop)]
    a,c=fit(tr); m=tr.groupby('n').y.mean()
    for s,t in(('estimation',tr),('test',te)):
        mm=t.n.map(m)
        for lab,p in(('dsgm_reduit',a*t.lag+t.n.map(c)),('moyenne_acteur',mm),('persistance',t.lag)):
            rows.append(dict(variante=name,coupure=cut,modele=lab,echantillon=s,alpha=a if lab=='dsgm_reduit' else None,**score(t.y,p,mm)))
    return tr,te,a,c,m
P=panel(LARGE)
tr,te,a,c,m=run('principale',P,2018)
run('sans_2020_2021',P,2018,(2020,2021)); run('coupure_2019',P,2019); run('categories_strictes',panel(STRICT),2018); run('sans_2024',P[P.index!=2024],2018)
pd.DataFrame(rows).to_csv(R/'panel_acteurs_metrics_v04.csv',index=False)
g=((te.y-te.n.map(m))**2-(te.y-(a*te.lag+te.n.map(c)))**2).groupby(te.ty).sum()*1e4
rng=np.random.default_rng(2026); ys=tr.ty.unique(); bt=[]
for _ in range(5000):
    x=pd.concat([tr[tr.ty==y] for y in rng.choice(ys,len(ys))])
    if x.n.nunique()<5: continue
    k=sorted(x.n.unique()); X=np.column_stack([x.lag]+[(x.n==i)*1. for i in k]); bt.append(np.linalg.lstsq(X,x.y,rcond=None)[0][0])
lo,hi=np.percentile(bt,[2.5,97.5])
# Proxy de financement : le remplacer par l'annee donne-t-il un score comparable ?
v=pd.read_csv(D/'igf_annual_2006_2025.csv'); v['p']=v.africa_pct/100
v.loc[v.quality.isin(['preliminary_uncertain','unlabelled_chart']),'p']=np.nan
v['lag']=v.p.shift(1); v['f']=np.log1p(v.main_trust_fund_usd.shift(1)/1e6)
A=v.dropna(subset=['p','lag','f']); A=A[A.year<=2019]; T=v[v.year>=2020]
def lin(x,z):
    X=np.c_[np.ones(len(A)),A.host_africa,x]; b=np.linalg.lstsq(X,A.p,rcond=None)[0]
    s=((A.p-X@b)**2).sum()/(len(A)-3); h=np.c_[np.ones(len(T)),T.host_africa,z]@b
    return 1-((T.p-h)**2).sum()/((T.p-T.p.mean())**2).sum(), b[2]/np.sqrt(s*np.linalg.inv(X.T@X)[2,2])
rf,tf=lin(A.f,T.f); ry,ty=lin(A.year-2010,T.year-2010)
pd.DataFrame([('alpha',a),('alpha_ic95_bas',lo),('alpha_ic95_haut',hi),('annees_test_avec_gain',(g>0).sum()),('annees_test',len(g)),('r2_test_lieu_financement',rf),('t_financement',tf),('r2_test_lieu_annee',ry),('t_annee',ty)],columns=['grandeur','valeur']).to_csv(R/'panel_acteurs_diagnostics_v04.csv',index=False)
z=pd.DataFrame(rows).query("variante=='principale' and echantillon=='test'").set_index('modele')
assert len(tr)==33 and len(te)==35 and round(z.r2['dsgm_reduit'],3)==.469 and round(z.r2['moyenne_acteur'],3)==.416
print(pd.DataFrame(rows).round(3).to_string(index=False)); print(pd.read_csv(R/'panel_acteurs_diagnostics_v04.csv').round(3).to_string(index=False)); print(g.round(1).to_dict())
