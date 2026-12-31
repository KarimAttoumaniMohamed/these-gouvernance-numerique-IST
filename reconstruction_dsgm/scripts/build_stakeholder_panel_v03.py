"""Build a traceable proxy panel. Missing nodes stay missing; P is a composition,
not participation intensity or influence. No inferred joint geography x actor."""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
B=Path(__file__).resolve().parents[1];D=B/'data';R=B/'results'
raw=pd.read_csv(D/'igf_stakeholders_raw.csv')
assert not raw.duplicated(['year','basis','category']).any()
nodes={'Government':'states','Private sector':'private_sector','Civil society':'civil_society','Technical community':'technical_community','IGO':'international_organizations'}
allnodes=list(nodes.values())+['end_users']
counts={(2014,'onsite'):2403,(2017,'onsite'):2019,(2017,'online'):1661}
# Explicit common-category matching; no allocation of combined or unlabeled categories.
rows=[]; coverage=[]
for (year,basis),g in raw.groupby(['year','basis'],sort=True):
    denom=counts.get((year,basis))
    if denom is not None:
        assert g.unit.eq('count').all() and g.value.sum()==denom
    else:
        assert g.unit.eq('percentage').all(),(year,basis)
    found={}
    for _,r in g.iterrows():
        n=nodes.get(r.category)
        if n:
            found[n]=dict(pct=float(r.value*100/denom if denom else r.value),source=r.source,locator=r.locator,category=r.category,unit=r.unit,note=r.note)
    for n in allnodes:
        q=found.get(n,{})
        rows.append(dict(year=year,basis=basis,node=n,participation_share_pct=q.get('pct'),source=q.get('source'),locator=q.get('locator'),source_category=q.get('category'),source_unit=q.get('unit'),denominator_count=denom if q else None,source_note=q.get('note'),status='observed_proxy' if q else 'unobserved',S=None,O=None,I=None,pi=None))
    coverage.append(dict(year=year,basis=basis,observed_nodes=len(found),expected_nodes=len(allnodes),raw_categories=len(g),raw_sum=g.value.sum(),raw_unit=g.unit.iloc[0],denominator_count=denom,unmapped_categories='; '.join(sorted(set(g.category)-set(nodes))),full_dsgm_ready=False))
p=pd.DataFrame(rows); c=pd.DataFrame(coverage)
p.to_csv(D/'igf_stakeholder_proxy_panel_v03.csv',index=False);c.to_csv(R/'igf_stakeholder_coverage_v03.csv',index=False)
# No forward/backward fill; no addition of overlapping IGF universes.
c2=c[c.basis.eq('combined_reported')].copy()
s=p[p.basis.eq('combined_reported')&p.node.ne('end_users')]
wide=s.pivot(index='year',columns='node',values='participation_share_pct')
assert list(wide.index)==list(range(2021,2026)) and wide.notna().all().all()
# Two fixed-origin descriptive baselines; comparison, NOT a fitted DSGM.
train=wide.loc[:2023];test=wide.loc[2024:]
pred=[]
for model,base in [('mean_2021_2023',train.mean()),('fixed_persistence_2023',train.iloc[-1])]:
    for y,row in test.iterrows():
        for n,v in row.items():
            pred.append(dict(year=y,node=n,model=model,observed_pct=v,predicted_pct=base[n],basis='combined_reported'))
pr=pd.DataFrame(pred);pr.to_csv(R/'igf_stakeholder_baseline_predictions_v03.csv',index=False)
scores=[]
for model,g in pr.groupby('model'):
    e=g.observed_pct-g.predicted_pct
    scores.append(dict(model=model,n_actor_years=len(g),n_test_years=g.year.nunique(),rmse_pp=np.sqrt(np.mean(e**2)),mae_pp=np.mean(abs(e))))
pd.DataFrame(scores).to_csv(R/'igf_stakeholder_baseline_metrics_v03.csv',index=False)
fig,ax=plt.subplots(figsize=(10.5,5.4),layout='constrained')
labels={'states':'États','private_sector':'Secteur privé','civil_society':'Société civile','technical_community':'Communauté technique','international_organizations':'Organisations internationales'}
for n,label in labels.items():ax.plot(wide.index,wide[n],marker='o',label=label,lw=2)
ax.set(title='IGF : parts publiées pour cinq catégories observables',ylabel='Part des participants (%)',xticks=wide.index,xlabel='Éditions, périmètre combiné publié')
ax.text(.01,-.18,'Catégorie utilisateurs finaux non identifiable ; catégories hors panel et arrondis conservés.\nLes parts sont descriptives, non des poids d’influence.',transform=ax.transAxes,fontsize=9)
ax.grid(axis='y',alpha=.2);ax.legend(ncol=2,loc='upper left');fig.savefig(R/'igf_stakeholder_shares_v03.png',dpi=190);plt.close(fig)
print('Stakeholder raw rows:',len(raw),'observed proxy cells:',p.participation_share_pct.notna().sum(),'year/scope blocks:',len(c))
print(pd.DataFrame(scores).to_string(index=False))
