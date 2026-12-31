"""Exploratory reconstruction of an identifiable reduced DSGM-style recurrence.
It is NOT the published full DSGM nor a reproduction of 0.82.
Observed response: Africa participation share as reported by IGF.
Training <=2019; 2020–2025 temporal stress test; mode changes limit comparability.
No imputation, no selection based on the historical 0.82.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import lsq_linear
import matplotlib.pyplot as plt
import json
B=Path(__file__).resolve().parents[1]
D=B/'data'; R=B/'results'; R.mkdir(exist_ok=True)
df=pd.read_csv(D/'igf_annual_2006_2025.csv').sort_values('year')
df['p']=df.africa_pct/100
# primary excludes chart preliminaries and unlabeled data; use 2024 as flagged holdout observation,
# then omit in sensitivity. Source scope mixed, explicitly not a homogeneous panel.
variants={'primary':{'preliminary_uncertain','unlabelled_chart'},'strict_scope':{'preliminary_uncertain','unlabelled_chart','table_inconsistent'},'include_preliminary_2012':{'unlabelled_chart'}}
metrics=[]; allpred=[]; coef=[]
def score(y,p):
    y=np.asarray(y); p=np.asarray(p)
    sst=((y-y.mean())**2).sum()
    return {'n':len(y),'r2':float(1-((y-p)**2).sum()/sst) if len(y)>1 and sst>0 else None,'rmse_pp':float(100*np.sqrt(np.mean((y-p)**2))),'mae_pp':float(100*np.mean(np.abs(y-p)))}
for variant,bad in variants.items():
    a=df.copy()
    a.loc[a.quality.isin(bad),'p']=np.nan
    a['lag_p']=a.p.shift(1)
    a['fund_lag_log']=np.log1p(a.main_trust_fund_usd.shift(1)/1e6)
    valid=a.dropna(subset=['p','lag_p','fund_lag_log']).copy()
    train=valid[valid.year<=2019]
    test=valid[valid.year>=2020]
    # Same pairs for every model; intercept unrestricted, positive host contrast,
    # alpha in [0,1]; institutional funding coefficient only a sensitivity proxy.
    for name,cols in [('mean',[]),('persistence',[]),('host_only',['host_africa']),('lag_host',['lag_p','host_africa']),('lag_host_fund',['lag_p','host_africa','fund_lag_log'])]:
        if name=='mean':
            params=np.array([train.p.mean()]); features=['intercept']; predict=lambda tab:np.repeat(params[0],len(tab))
        elif name=='persistence':
            params=np.array([1.]); features=['lag_p']; predict=lambda tab:tab.lag_p.to_numpy()
        else:
            features=['intercept']+cols
            def design(tab): return np.column_stack([np.ones(len(tab))]+[tab[c] for c in cols])
            X=design(train); y=train.p.to_numpy()
            bounds=([-np.inf]+[0. if c in ['lag_p','host_africa'] else -np.inf for c in cols],[np.inf]+[1. if c=='lag_p' else np.inf for c in cols])
            if np.linalg.matrix_rank(X)<X.shape[1]: raise RuntimeError('rank deficient')
            fit=lsq_linear(X,y,bounds=bounds)
            if not fit.success: raise RuntimeError(fit.message)
            params=fit.x
            predict=lambda tab:np.clip(design(tab)@params,0,1)
        coef.extend(dict(variant=variant,model=name,parameter=k,value=float(v)) for k,v in zip(features,params))
        for split,tab in [('train',train),('holdout_one_step',test)]:
            pred=predict(tab)
            metrics.append(dict(variant=variant,model=name,split=split,**score(tab.p,pred)))
            allpred.extend(dict(variant=variant,model=name,split=split,year=int(y),observed_pct=100*o,predicted_pct=100*p,quality=q) for y,o,p,q in zip(tab.year,tab.p,pred,tab.quality))
        # Fixed-origin forecast: recursion from 2019; no observed outcomes from holdout are fed back.
        hold=a[a.year>=2020].copy()
        lag=float(a.loc[a.year.eq(2019),'p'].iloc[0]); out=[]
        for _,row in hold.iterrows():
            frame=pd.DataFrame([row.to_dict()]); frame['lag_p']=lag
            lag=float(predict(frame)[0]);out.append(lag)
        keep=hold.p.notna().to_numpy()
        metrics.append(dict(variant=variant,model=name,split='holdout_recursive',**score(hold.loc[keep,'p'],np.array(out)[keep])))
        allpred.extend(dict(variant=variant,model=name,split='holdout_recursive',year=int(y),observed_pct=100*o,predicted_pct=100*p,quality=q) for y,o,p,q in zip(hold.year,hold.p,out,hold.quality))
md=pd.DataFrame(metrics)
md.to_csv(R/'reduced_metrics.csv',index=False)
pd.DataFrame(coef).to_csv(R/'reduced_coefficients.csv',index=False)
pred=pd.DataFrame(allpred);pred.to_csv(R/'reduced_predictions.csv',index=False)
print(md[(md.variant=='primary') & md.model.isin(['mean','persistence','lag_host','lag_host_fund'])].to_string(index=False))
# Plot honest temporal separation and flagged 2024 data; missing 2016, 2012 visible as unfilled.
fig,(ax,scatter)=plt.subplots(1,2,figsize=(13,5.2),gridspec_kw={'width_ratios':[1.7,1]},layout='constrained')
obs=df[df.africa_pct.notna()]
ax.scatter(obs.year,obs.africa_pct,c='#173f58',s=40,label='Observé (périmètre publié)',zorder=5)
flag=obs[obs.quality.isin(['preliminary_uncertain','table_inconsistent'])]
ax.scatter(flag.year,flag.africa_pct,facecolors='white',edgecolors='#ad6b14',s=85,marker='D',linewidths=1.5,label='Source à vérifier',zorder=6)
for spl,style,color,label in [('train','-','#257a74','Ajustement : lag + hôte'),('holdout_recursive','--','#b65533','Prévision récursive : lag + hôte')]:
    a=pred[(pred.variant=='primary')&(pred.model=='lag_host')&(pred.split==spl)].sort_values('year')
    ax.plot(a.year,a.predicted_pct,style,marker='o',color=color,linewidth=1.7,label=label)
    if len(a): scatter.scatter(a.observed_pct,a.predicted_pct,s=45,color=color,alpha=.85,label=label)
ax.axvline(2019.5,color='grey',ls=':',lw=1.4)
ax.axvspan(2019.5,2025.5,color='#eeeeee',alpha=.6,zorder=0)
ax.set(xlabel='Édition IGF',ylabel='Part de participation africaine (%)',xticks=[2006,2010,2014,2018,2020,2023,2025],xlim=(2005.5,2025.5),ylim=(0,50))
ax.legend(fontsize=8,loc='upper left');ax.grid(axis='y',alpha=.18)
scatter.plot([0,50],[0,50],ls=':',color='gray',label='Prévision idéale')
scatter.set(xlabel='Observé (%)',ylabel='Prédit (%)',xlim=(0,50),ylim=(0,50),aspect='equal');scatter.grid(alpha=.18)
scatter.legend(fontsize=7,loc='upper left')
fig.suptitle('DSGM — récurrence réduite exploratoire, IGF 2006–2025',fontweight='bold')
fig.savefig(R/'observed_vs_predicted_igf.png',dpi=200);plt.close(fig)
# separate descriptive figures: no geography of participants on IETF extract
m=pd.read_csv(D/'ietf_annual_2006_2025.csv')
fig,ax=plt.subplots(figsize=(10,4.5),layout='constrained')
ax.bar(m.year,m.participant_meeting_occurrences,color='#336b87')
ax.set(xlabel='Année',ylabel='Participations cumulées (3 réunions)',xticks=list(range(2006,2026,2)),title='IETF : volume de participation déclaré, 2006–2025')
ax.grid(axis='y',alpha=.2);fig.savefig(R/'ietf_meeting_participation.png',dpi=180);plt.close(fig)
# Influence diagnostic: holding fitted coefficients fixed, omit Africa-hosted 2022
# from evaluation only; this is a sensitivity check, not a renewed model choice.
influence=[]
for name in pred.model.unique():
    a=pred[(pred.variant=='primary')&(pred.model==name)&(pred.split=='holdout_recursive')&(pred.year!=2022)]
    influence.append(dict(model=name,omitted_year=2022,**score(a.observed_pct/100,a.predicted_pct/100)))
pd.DataFrame(influence).to_csv(R/'influence_2022.csv',index=False)
