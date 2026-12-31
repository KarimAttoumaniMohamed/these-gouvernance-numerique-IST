from pathlib import Path
import hashlib,json,itertools
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1];D=R/'inputs';O=R/'results';O.mkdir(exist_ok=True)
for a in pd.read_csv(D/'source_manifest.csv').itertuples():
    assert hashlib.sha256((D/a.snapshot).read_bytes()).hexdigest()==a.sha256
pdf=pd.read_csv(D/'igf_report_observations_long.csv')
web=pd.read_csv(D/'supplementary_web_or_unmatched_sources.csv')
annual=pd.read_csv(D/'igf_annual_report_panel_2006_2025.csv')
def save(df,name):pd.DataFrame(df).to_csv(O/(name+'.csv'),index=False)
core=['Government','Private sector','Civil society']
labels=['government','private_sector','civil_society','other_reported_or_residual']
# Four bins: three unambiguous published categories and mathematical complement.
# Never treat residual as end_users or six-node original DSGM.
rows=[]; long=[]; gaps=[
dict(year=2011,scope='uncertain_workshop_reference',origin='report',reason='PDF 426-427 workshop passage duplicates 2010 distribution; no annual population identified'),
dict(year=2012,scope='reported_participants_preliminary',origin='report',reason='PDF 267 chart dated 29 Oct before event; excluded from primary series')]
def H(q):
    q=np.asarray(q);p=q[q>0];return -np.sum(p*np.log(p))/np.log(len(q))
def ranges_three(lo,hi):
    # Objective H4 is concave on the 3-dimensional box (fourth mass = 1-sum).
    # All tested ranges stay beneath sum 1, hence extrema of minimum at vertices.
    assert hi.sum()<=1+1e-12
    verts=[np.r_[v,1-sum(v)] for v in itertools.product(*zip(lo,hi))]
    hmin=min(H(q) for q in verts)
    # Solve maximum entropy with box constraints on first three, and unrestricted fourth.
    l=np.r_[lo,0.];u=np.r_[hi,1.]; a,b=0.,1.
    for _ in range(80):
        mid=(a+b)/2
        if np.clip(mid,l,u).sum()>1:b=mid
        else:a=mid
    q=np.clip((a+b)/2,l,u);assert np.isclose(q.sum(),1)
    return hmin,H(q)
def add(g,year,scope,origin,variant='main',note=''):
    if not all(k in set(g.category) for k in core):
        gaps.append(dict(year=year,scope=scope,origin=origin,reason='one or more common categories absent'));return
    if g.category.duplicated().any():raise ValueError((year,scope,origin))
    c=g.set_index('category').loc[core];unit=c.unit.unique();assert len(unit)==1
    if unit[0]=='count':
        assert g.unit.eq('count').all()
        denom=g.value.sum()
        if year==2014: assert denom==int(annual.loc[annual.year==2014,'onsite_participants'].iloc[0])==2403
        if year==2017: assert denom==(2019 if scope=='onsite' else 1661)
        v=c.value.to_numpy()/denom;lo=v;hi=v
        unit_note='shares of reported category counts, denominator '+str(int(denom))
    else:
        assert unit[0]=='percentage'
        v=c.value.to_numpy()/100
        # 2016 quoted to 0.1 pp; other original tables rounded to whole pp.
        eps=.0005 if year==2016 else .005
        lo=np.maximum(v-eps,0);hi=np.minimum(v+eps,1);denom=None
        unit_note='reported percentages; rounding bounds assumed nearest published precision'
    q=np.r_[v,1-v.sum()];assert np.all(q>=0) and np.isclose(q.sum(),1)
    hmin,hmax=ranges_three(lo,hi)
    row=dict(year=year,scope=scope,origin=origin,variant=variant,**{k:100*x for k,x in zip(labels,q)},H4=H(q),H4_rounding_min=hmin,H4_rounding_max=hmax,I4_relative_equal_weights=1/(4*q.max()),dominant_share_pct=100*q.max(),denominator_reported_category_counts=denom,source='; '.join(sorted(set(g.source_file))),locators='; '.join(sorted(set(c.locator.astype(str)))),note=unit_note+'; '+note)
    rows.append(row)
    for j,k in enumerate(labels):
        long.append(dict(year=year,scope=scope,origin=origin,variant=variant,group=k,share_pct=100*q[j],source_observation_id=c.iloc[j].get('observation_id','') if j<3 else '',source_locator=c.iloc[j].locator if j<3 else 'arithmetic complement, not independent source',source_file=c.iloc[j].source_file if j<3 else '',lower_pct=100*(lo[j] if j<3 else 1-hi.sum()),upper_pct=100*(hi[j] if j<3 else 1-lo.sum())))
# Main reports; preserve scopes, exclude unresolved preliminary 2012 and alternatives.
a=pdf[(pdf.dimension=='stakeholder')&(pdf.metric=='category_breakdown')&~pdf.status.isin(['alternative','preliminary_review'])]
for (y,b),g in a.groupby(['year','basis']):
    scope=b
    note=''
    if y==2013:scope='onsite_badges_sensitivity';note='PDF 19 footnote: badges printed; not strict presence'
    if y>=2022:note='annex wording mixes registrations and participant totals; descriptive only'
    add(g,y,scope,'report',note=note)
# Separate official statistical pages collected before, not a new outside dataset.
a=web[(web.dimension=='stakeholder')&(web.metric=='category_breakdown')]
for (y,b),g in a.groupby(['year','basis']):
    if y not in [2008,2009,2016,2017,2018,2020]:continue
    note='official web transcription previously collected; scope as recorded'
    if y==2016:note+='; 3 labelled slices, fourth is unallocated complement'
    if y==2017:note+='; denominator sum of published category counts, not participants unique'
    add(g,y,b,'official_web_supplement',note=note)
# 2024 graphic alternative: compare civil 12 vs table 11; no selected correction.
a=pdf[(pdf.dimension=='stakeholder')&(pdf.year==2024)]
g=a[a.status!='alternative'].copy()
alt=a[(a.status=='alternative')&(a.category=='Civil society')].iloc[0]
g.loc[g.category=='Civil society','value']=alt.value
g.loc[g.category=='Civil society','locator']=alt.locator
g.loc[g.category=='Civil society','observation_id']=alt.observation_id
add(g,2024,'annex_mixed_scope','report',variant='civil_society_graphic_alternative',note='chart vs table discrepancy; mixed annex scope')
P=pd.DataFrame(rows).sort_values(['year','scope','variant']);save(P,'igf_four_group_composition');save(long,'igf_four_group_provenance_long');save(gaps,'excluded_incomplete_blocks')
# Explicit inventory of 20 years; multiple scopes can coexist.
coverage=[]
for y in range(2006,2026):
    z=P[P.year==y]
    coverage.append(dict(year=y,blocks=len(z),scopes=';'.join(z.scope.unique()),report_blocks=int((z.origin=='report').sum()),web_blocks=int((z.origin=='official_web_supplement').sum()),note='2011 workshop evidence same values as 2010, attribution unclear; excluded' if y==2011 else '2012 preliminary chart excluded' if y==2012 else ''))
save(coverage,'annual_coverage')
# Four-part one-step benchmark for 2014-2019, optional 2013 badge sensitivity.
# Training years 2015-2016, test 2017-2019, fixed benchmark mean from training targets.
# Pre-existing 2020-25 annexes NOT pooled.
ons=P[(P.scope=='onsite')&(P.variant=='main')&P.year.between(2014,2019)].set_index('year')
assert list(ons.index)==list(range(2014,2020))
groups=labels;preds=[];metrics=[];params=[]
for spec,first in [('onsite_primary',2014),('include_2013_badges_sensitivity',2013)]:
    zz=ons.copy()
    if first==2013:
        extra=P[(P.year==2013)&(P.scope=='onsite_badges_sensitivity')].set_index('year')
        zz=pd.concat([extra,zz]).sort_index()
    values=zz[groups].to_numpy()/100;target=values[1:];lag=values[:-1];years=zz.index.to_numpy()[1:]
    train=years<=2016;test=~train
    mu=target[train].mean(axis=0);base=np.broadcast_to(mu,target.shape)
    dif=lag-base
    lam=float(np.clip(np.sum(dif[train]*(target[train]-base[train]))/np.sum(dif[train]**2),0,1))
    params.append(dict(spec=spec,lambda_fitted=lam,train_target_years=';'.join(map(str,years[train])),test_target_years=';'.join(map(str,years[test]))))
    models={'mean_train':base,'persistence':lag,'linear_shrinkage':base+lam*dif}
    for name,yp in models.items():
        assert np.allclose(yp.sum(axis=1),1) and (yp>=0).all()
        for split,m in [('train',train),('historical_test',test)]:
            y=target[m];p=yp[m];sse=((y-p)**2).sum();sst=((y-y.mean())**2).sum();within=((y-y.mean(axis=0))**2).sum();ref=((y-base[m])**2).sum()
            metrics.append(dict(spec=spec,model=name,split=split,n_years=len(y),n_cells=y.size,rmse_pp=100*np.sqrt(np.mean((y-p)**2)),mae_pp=100*np.mean(abs(y-p)),r2_pooled=1-sse/sst if sst else None,r2_centered_by_group=1-sse/within if within else None,skill_vs_frozen_training_mean=1-sse/ref if ref else None))
        for i,y in enumerate(years):
            for j,k in enumerate(groups):preds.append(dict(spec=spec,model=name,year=int(y),split='train' if train[i] else 'historical_test',group=k,observed_pct=100*target[i,j],predicted_pct=100*yp[i,j]))
save(params,'benchmark_parameters');save(metrics,'benchmark_metrics');save(preds,'benchmark_predictions')
# A no-fit annex sensitivity: no use in predictive validation. Compare 2024 variants.
s=P[(P.scope=='annex_mixed_scope')];save(s,'annex_2022_2025_descriptive')
fig,axs=plt.subplots(1,2,figsize=(13,5),layout='constrained')
for g in groups:axs[0].plot(ons.index,ons[g],marker='o',label=g.replace('_',' '))
axs[0].set_title('On-site classified composition 2014–2019');axs[0].set_ylabel('Share (%)');axs[0].set_xticks(ons.index);axs[0].grid(alpha=.2);axs[0].legend(fontsize=8)
for scope,z in P[P.variant=='main'].groupby('scope'):
    axs[1].scatter(z.year,z.H4,label=scope,s=18)
axs[1].set_title('H4 by observation scope (not continuous series)');axs[1].set_ylim(0,1.04);axs[1].set_ylabel('Four-bin normalized entropy');axs[1].grid(alpha=.2);axs[1].legend(fontsize=7)
fig.savefig(O/'igf_composition_entropy.png',dpi=180);plt.close(fig)
Q=pd.DataFrame(preds);Q=Q[(Q.spec=='onsite_primary')&(Q.model=='linear_shrinkage')]
fig,axs=plt.subplots(2,2,figsize=(11,7),layout='constrained',sharex=True)
for ax,k in zip(axs.flat,groups):
    z=Q[Q.group==k];ax.plot(z.year,z.observed_pct,'o-',label='Observed');ax.plot(z.year,z.predicted_pct,'--',label='One-step shrinkage'); p0=pd.DataFrame(preds); p0=p0[(p0.spec=='onsite_primary')&(p0.model=='persistence')&(p0.group==k)]; ax.plot(p0.year,p0.predicted_pct,':',label='Persistence');ax.axvspan(2016.5,2019.5,alpha=.15,color='gray');ax.set_title(k.replace('_',' '));ax.set_ylabel('%');ax.grid(alpha=.2);ax.set_xticks(z.year)
axs[0,0].legend(fontsize=8);fig.suptitle('Exploratory historical test — only three test years, not DSGM');fig.savefig(O/'benchmark_observed_predicted.png',dpi=170);plt.close(fig)
M=pd.DataFrame(metrics)
summary=dict(verified_inputs=5,n_blocks=len(P),n_years=int(P.year.nunique()),report_years=int(P[P.origin=='report'].year.nunique()),web_years=int(P[P.origin=='official_web_supplement'].year.nunique()),strict_main_series_years=list(map(int,ons.index)),full_original_dsgm_r2=None,primary_historical_test=M[(M.spec=='onsite_primary')&(M.split=='historical_test')].to_dict('records'),annex_H4=s[['year','variant','H4','H4_rounding_min','H4_rounding_max']].to_dict('records'),params=params)
(O/'summary_v023.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2,allow_nan=False))
print(json.dumps(summary,indent=2,ensure_ascii=False))
