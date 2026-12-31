from pathlib import Path
import hashlib,json
import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1]; D=R/'inputs'; O=R/'results'; O.mkdir(exist_ok=True)
for a in pd.read_csv(D/'source_manifest.csv').itertuples():
    assert hashlib.sha256((D/a.file).read_bytes()).hexdigest()==a.sha256,a.file
Y=list(range(2006,2026))
N=['states','private_sector','civil_society','technical_community','international_organizations','end_users']
SC=['strict','broad_academic_research_to_technical']
rfc=pd.read_csv(D/'rfc_dsgm_node_sensitivity_v012.csv')
def h(q):
    q=np.asarray(q); pos=q[q>0]; return -np.sum(pos*np.log(pos))/np.log(6)
def max_entropy(l):
    # Water-fill to find the entropy maximizing feasible allocation.
    lo,hi=0.,1.
    for _ in range(80):
        m=(lo+hi)/2
        if np.maximum(l,m).sum()>1: hi=m
        else: lo=m
    q=np.maximum(l,(lo+hi)/2)
    assert np.isclose(q.sum(),1) and np.all(q>=l-1e-12)
    return q
bounds=[]; idx=[]; pred=[]; met=[]; pars=[]
def metrics(y,p,b):
    sse=np.sum((y-p)**2); pooled=np.sum((y-y.mean())**2); within=np.sum((y-y.mean(axis=0))**2)
    s0=np.sum((y-b)**2)
    return dict(r2_pooled=1-sse/pooled if pooled>1e-20 else None,r2_within_category_centered=1-sse/within if within>1e-20 else None,rmse_pp=100*np.sqrt(np.mean((y-p)**2)),mae_pp=100*np.mean(abs(y-p)),skill_vs_training_mean=1-sse/s0 if s0>1e-20 else None,n_years=len(y),n_cells=y.size)
for sc in SC:
    a=rfc[(rfc.stream=='IETF')&(rfc.scenario==sc)]
    c=a.pivot(index='year',columns='node',values='classified_signatures').reindex(index=Y,columns=N)
    assert c.notna().all().all() and c.end_users.eq(0).all()
    assert a.groupby('year').total_signatures.nunique().eq(1).all() and a.groupby('year').unassigned_signatures.nunique().eq(1).all()
    n=a.groupby('year').total_signatures.first().reindex(Y); u=a.groupby('year').unassigned_signatures.first().reindex(Y)
    assert (c.sum(axis=1)+u==n).all()
    for y in Y:
        l=c.loc[y].to_numpy()/n[y]; residual=u[y]/n[y]
        qmin=l.copy(); qmin[np.argmax(l)]+=residual; qmax=max_entropy(l)
        assert np.isclose(qmin.sum(),1) and h(qmin)<=h(qmax)+1e-12
        for j,node in enumerate(N):
            bounds.append(dict(scenario=sc,year=y,node=node,classified_signatures=int(c.loc[y,node]),total_signatures=int(n[y]),unclassified_signatures=int(u[y]),lower_pct=100*l[j],upper_pct=100*(l[j]+residual),estimand='conditional_possible_sector_share_of_IETF_RFC_author_slots'))
        idx.append(dict(scenario=sc,year=y,unclassified_pct=100*residual,H_normalized_min=h(qmin),H_normalized_max=h(qmax),I_relative_equal_weights_min=1/(6*(l.max()+residual)),I_relative_equal_weights_max=1/(6*max(l.max(),1/6))))
    for denom in ['all_slots','mapped_only']:
        z=c[N[:-1]].copy()
        if denom=='all_slots':
            z['unclassified']=u; z=z.div(n,axis=0)
        else: z=z.div(c.sum(axis=1),axis=0)
        assert np.allclose(z.sum(axis=1),1)
        target=z.iloc[1:].to_numpy(); lag=z.iloc[:-1].to_numpy(); yr=np.array(Y[1:]); tr=yr<=2019; te=~tr
        mu=target[tr].mean(axis=0); base=np.broadcast_to(mu,target.shape); diff=lag-base
        lam_linear=float(np.clip(np.sum(diff[tr]*(target[tr]-base[tr]))/np.sum(diff[tr]**2),0,1))
        def hell(lam):
            q=(lam*np.sqrt(lag)+(1-lam)*np.sqrt(base))**2
            return q/q.sum(axis=1,keepdims=True)
        def objective(lam): return np.sum((target[tr]-hell(lam)[tr])**2)
        opt=minimize_scalar(objective,bounds=(0,1),method='bounded',options={'xatol':1e-12})
        lam_hell=float(min([0.,1.,opt.x],key=objective))
        spec=sc+'__'+denom
        pars.append(dict(spec=spec,lambda_linear=lam_linear,lambda_hellinger=lam_hell,train='2007-2019',historical_test='2020-2025'))
        models={'linear_shrinkage':base+lam_linear*diff,'hellinger_shrinkage':hell(lam_hell),'training_mean':base,'persistence':lag}
        for model,p in models.items():
            assert np.all(p>=-1e-12) and np.allclose(p.sum(axis=1),1)
            for split,sel in [('train',tr),('historical_test',te)]:
                met.append(dict(spec=spec,model=model,split=split,**metrics(target[sel],p[sel],base[sel])))
            for i,y in enumerate(yr):
                for j,k in enumerate(z.columns):
                    pred.append(dict(spec=spec,model=model,target_year=y,lag_year=y-1,split='train' if tr[i] else 'historical_test',category=k,observed_pct=100*target[i,j],predicted_pct=100*p[i,j]))
B=pd.DataFrame(bounds); I=pd.DataFrame(idx); M=pd.DataFrame(met); P=pd.DataFrame(pred)
for name,df in [('rfc_sector_share_bounds',B),('rfc_relative_index_bounds',I),('compositional_benchmarks',M),('compositional_predictions',P),('compositional_parameters',pd.DataFrame(pars))]: df.to_csv(O/(name+'.csv'),index=False)
# Check reproduction of all 24 original proxy metrics against frozen predecessor
old=pd.read_csv(D/'rfc_proxy_metrics.csv'); mapmod={'shrinkage_AR':'linear_shrinkage','persistence_one_step':'persistence','training_mean':'training_mean'}
for a in old.itertuples():
    b=M[(M.spec==a.spec)&(M.model==mapmod[a.model])&(M.split==('historical_test' if a.split=='holdout' else a.split))].iloc[0]
    for k in ['r2_pooled','r2_within_category_centered','rmse_pp','mae_pp']:
        assert np.isclose(getattr(a,k),b[k],atol=1e-10), (a.spec,k)
# Coverage: do not aggregate differing IGF years, scopes, or source variants.
coverage=pd.read_csv(D/'igf_same_scope_transition_coverage.csv')
coverage.to_csv(O/'igf_transition_gate.csv',index=False)
assert not coverage.eligible_full_temporal_gate.any()
g=B[(B.scenario=='strict')&(B.node=='private_sector')]; e=B[(B.scenario=='strict')&(B.node=='end_users')]; i=I[I.scenario=='strict']
fig,axs=plt.subplots(3,1,figsize=(11,10),layout='constrained',sharex=True)
for ax,t,lo,hi,title in [(axs[0],g,'lower_pct','upper_pct','Private sector: possible share of author slots (%)'),(axs[1],e,'lower_pct','upper_pct','End users: possible share, NOT observed participation (%)'),(axs[2],i,'H_normalized_min','H_normalized_max','Normalized Shannon entropy: conditional bounds')]:
    x=t.year.to_numpy(); a=t[lo].to_numpy(); b=t[hi].to_numpy()
    ax.fill_between(x,a,b,color='#3b8791',alpha=.24); ax.plot(x,a,color='#155e75',label='Lower bound'); ax.plot(x,b,color='#8f511d',label='Upper bound'); ax.set_title(title,loc='left');ax.grid(alpha=.2);ax.legend(loc='best')
axs[2].set_ylim(0,1);axs[2].set_xticks(Y[::2]); fig.suptitle('IETF-stream RFC author-slot classifications | 2006–2025\nConditional on correct classification and exhaustive six-sector model')
fig.savefig(O/'rfc_bounds.png',dpi=170);plt.close(fig)
f=P[(P.spec=='strict__all_slots')];fig,axs=plt.subplots(2,3,figsize=(14,7),layout='constrained',sharex=True)
for ax,k in zip(axs.flat,N[:-1]+['unclassified']):
    t=f[(f.category==k)&(f.model=='hellinger_shrinkage')]; b=f[(f.category==k)&(f.model=='training_mean')]
    ax.plot(t.target_year,t.observed_pct,'o-',ms=3,label='Observed classification',color='#155e75');ax.plot(t.target_year,t.predicted_pct,'--',label='Hellinger one-step',color='#b86b31');ax.plot(b.target_year,b.predicted_pct,':',label='Training mean',color='#555');ax.axvspan(2019.5,2025.5,color='#d5dee3',alpha=.45);ax.set_title(k.replace('_',' '));ax.set_ylabel('% author slots');ax.grid(alpha=.2)
axs[0,0].legend(fontsize=8);fig.suptitle('Classification proxy — historical test shaded; not original DSGM');fig.savefig(O/'compositional_observed_predicted.png',dpi=170);plt.close(fig)
summary=dict(verified_inputs=len(pd.read_csv(D/'source_manifest.csv')),original_dsgm_r2=None,full_model_validated_rows=0,igf_eligible_same_scope_series=int(coverage.eligible_full_temporal_gate.sum()),rfc_bound_rows=len(B),rfc_index_bound_rows=len(I),reproduced_v019_metric_rows=len(old),primary_test=M[(M.spec=='strict__all_slots')&(M.split=='historical_test')].to_dict('records'),strict_2025=B[(B.scenario=='strict')&(B.year==2025)].to_dict('records'),strict_2025_indices=I[(I.scenario=='strict')&(I.year==2025)].to_dict('records'))
(O/'summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False))
print(M[(M.spec=='strict__all_slots')&(M.split=='historical_test')].to_string(index=False))
print(I[(I.scenario=='strict')&(I.year==2025)].to_string(index=False))
