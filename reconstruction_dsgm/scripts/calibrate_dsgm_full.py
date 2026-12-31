"""Full DSGM constrained calibration, conditional on real observed covariates.
NO synthetic replacement or inferred policy values. This executable rejects an empty
or structurally unidentifiable calibration sample. Input schema in docs.
P(t+1)=alpha P(t)+beta S(t)-gamma O(t)-kappa I(t)+delta pi(t), kappa=gamma*mu.
Run: python scripts/calibrate_dsgm_full.py data/dsgm_panel_completed.csv --cutoff 2019
"""
import argparse,json
from pathlib import Path
import numpy as np,pandas as pd
from scipy.optimize import lsq_linear
import matplotlib.pyplot as plt

def fit_panel(data,cutoff):
    need=['year','node','P','S','O','I','pi','source_P','source_S','source_O','source_I','source_pi']
    miss=set(need)-set(data)
    if miss: raise ValueError(f'Missing columns: {sorted(miss)}')
    if data.empty: raise ValueError('No empirical observations: full DSGM cannot be recalibrated.')
    if data.duplicated(['node','year']).any(): raise ValueError('Duplicate node/year')
    if data[need].isna().any().any(): raise ValueError('Missing covariates or source provenance; do not impute by default')
    if (data[['source_P','source_S','source_O','source_I','source_pi']].astype(str).apply(lambda s:s.str.strip()).eq('').any().any()): raise ValueError('Empty source')
    for c in ['P','S','O','pi']:
        if not data[c].between(0,1).all(): raise ValueError(f'{c} outside [0,1]')
    if not (data.I>=0).all(): raise ValueError('I negative')
    if (data.groupby('year').I.nunique()>1).any(): raise ValueError('I must be global at each time; use separately labelled platforms in independent models')
    d=data.sort_values(['node','year']).copy()
    d['target']=d.groupby('node').P.shift(-1); d['target_year']=d.groupby('node').year.shift(-1)
    d=d[d.target_year.eq(d.year+1)].copy()
    # No target leakage: the next date (not t) defines train/holdout.
    train=d[d.target_year<=cutoff].copy(); test=d[d.target_year>cutoff].copy()
    def X(a): return np.c_[a.P,a.S,-a.O,-a.I,a.pi]
    if len(train)<15 or len(test)<5: raise ValueError(f'Insufficient complete consecutive transitions: train={len(train)}, held out={len(test)}; need >=15 and >=5 as minimum diagnostic, not guarantee')
    if np.linalg.matrix_rank(X(train))<5: raise ValueError('Rank-deficient full design: coefficients not identifiable')
    cond=np.linalg.cond(X(train))
    if not np.isfinite(cond) or cond>1e6: raise ValueError(f'Ill-conditioned design: condition number={cond}')
    f=lsq_linear(X(train),train.target.to_numpy(),bounds=([0,0,0,0,0],[1,np.inf,np.inf,np.inf,np.inf]))
    if not f.success: raise RuntimeError(f.message)
    alpha,beta,gamma,kappa,delta=f.x
    mu=float(kappa/gamma) if gamma>1e-7 else None
    results={'n_train':len(train),'n_holdout':len(test),'condition_number':float(cond),'parameters':dict(alpha=float(alpha),beta=float(beta),gamma=float(gamma),kappa=float(kappa),delta=float(delta),mu=mu),'warning':'If gamma is near zero, mu is unidentifiable; a nonzero kappa with zero gamma is not equivalent to original finite-mu model. Conditional one-step predictions, not autonomous forecasts.'}
    for name,a in [('train',train),('holdout',test)]:
        obs=a.target.to_numpy(); raw=X(a)@f.x
        pred=np.clip(raw,0,1) # report raw/clipped differences; no clipping in fitting objective
        a['predicted_raw']=raw;a['predicted']=pred;a['split']=name
        sst=np.sum((obs-obs.mean())**2)
        results[name]={'r2':float(1-np.sum((obs-pred)**2)/sst) if sst else None,'rmse':float(np.sqrt(np.mean((obs-pred)**2))),'mae':float(np.mean(abs(obs-pred))),'n_clipped':int(np.sum(raw!=pred))}
    return results,pd.concat([train,test])
def main():
    ap=argparse.ArgumentParser();ap.add_argument('panel',type=Path);ap.add_argument('--cutoff',type=int,default=2019);ap.add_argument('--output',type=Path,default=Path(__file__).resolve().parents[1]/'results'/'full');a=ap.parse_args()
    r,p=fit_panel(pd.read_csv(a.panel),a.cutoff)
    a.output.mkdir(parents=True,exist_ok=True)
    (a.output/'metrics.json').write_text(json.dumps(r,indent=2))
    p.to_csv(a.output/'predictions.csv',index=False)
    fig,ax=plt.subplots(layout='constrained')
    for k,g in p.groupby('split'):ax.scatter(g.target,g.predicted,label=k,alpha=.7)
    ax.plot([0,1],[0,1],ls='--',color='gray');ax.set(xlabel='Observed P(t+1)',ylabel='Predicted P(t+1)',xlim=(0,1),ylim=(0,1));ax.legend();fig.savefig(a.output/'observed_predicted.png',dpi=180)
if __name__=='__main__':main()
