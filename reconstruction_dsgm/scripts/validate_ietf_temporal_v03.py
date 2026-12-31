"""Temporal diagnostic for IETF reported country roster composition, not full DSGM.
Train complete years 2011–2019; holdout 2021–2025. No 2020 or interpolation.
A fixed-origin mean/last-observation baseline and a linear trend (exploratory)."""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
B=Path(__file__).resolve().parents[1];D=B/'data';R=B/'results'
a=pd.read_csv(D/'ietf_roster_africa_annual.csv');a=a[a.complete_year].copy()
out=[];scores=[]
for variant,exclude in [('primary',[]),('exclude_2012_2014',[2012,2013,2014])]:
 for measure in ['africa_pct_all','africa_pct_known']:
    train=a[(a.year<=2019)&~a.year.isin(exclude)]
    test=a[a.year>=2021]
    x=train.year.to_numpy()-2019; y=train[measure].to_numpy()
    t=test.year.to_numpy()-2019; obs=test[measure].to_numpy()
    line=np.polyfit(x,y,1)
    for name,pred in [('mean_train',np.repeat(y.mean(),len(test))),('fixed_persistence_2019',np.repeat(y[-1],len(test))),('linear_trend',np.clip(np.polyval(line,t),0,100))]:
        e=obs-pred;sst=((obs-obs.mean())**2).sum()
        scores.append(dict(variant=variant,measure=measure,model=name,n_train=len(train),n_test=len(test),r2=1-(e**2).sum()/sst if sst else None,rmse_pp=np.sqrt(np.mean(e**2)),mae_pp=np.mean(abs(e))))
        out.extend(dict(variant=variant,measure=measure,model=name,year=year,observed_pct=o,predicted_pct=p) for year,o,p in zip(test.year,obs,pred))
p=pd.DataFrame(out);m=pd.DataFrame(scores);p.to_csv(R/'ietf_temporal_predictions_v03.csv',index=False);m.to_csv(R/'ietf_temporal_metrics_v03.csv',index=False)
fig,ax=plt.subplots(figsize=(10,5),layout='constrained')
for name,g in a.groupby(a.year<=2019):
 ax.scatter(g.year,g.africa_pct_all,label='Observations apprentissage' if name else 'Observations test',color='#275a78' if name else '#ba603a',zorder=5)
for n,g in p.query("variant=='primary' and measure=='africa_pct_all'").groupby('model'):
 ax.plot(g.year,g.predicted_pct,ls='--',marker='.',label={'mean_train':'Moyenne historique','fixed_persistence_2019':'Persistance 2019','linear_trend':'Tendance linéaire'}[n])
ax.axvspan(2020,2020.7,color='grey',alpha=.15,label='2020 : listes incomplètes')
ax.set(title='IETF : contrôle temporel indépendant, parts africaines des listes',xlabel='Année (trois listes exploitées)',ylabel='Part des lignes associées à l’Afrique (%)',xticks=[2011,2013,2015,2017,2019,2021,2023,2025],ylim=(0,4.5));ax.grid(axis='y',alpha=.2);ax.legend(fontsize=8)
fig.savefig(R/'ietf_temporal_validation_v03.png',dpi=190);plt.close(fig)
print(m.query("variant=='primary' and measure=='africa_pct_all'").to_string(index=False))
