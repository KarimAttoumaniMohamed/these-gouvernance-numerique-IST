from pathlib import Path
import hashlib,json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1]; D=R/'inputs'; O=R/'results';O.mkdir(exist_ok=True)
for a in pd.read_csv(D/'snapshot_manifest.csv').itertuples():
    assert hashlib.sha256((D/a.file).read_bytes()).hexdigest()==a.sha256
inv=pd.read_csv(D/'igf_report_inventory_v017.csv')
hashes={Path(a.archived_path).name:a.sha256 for a in inv.itertuples()}
aliases={'IGF 2020 15th_igf_report_24feb21.pdf':'15th_igf_report_24feb21.pdf'}
def canonical(s):return aliases.get(s,s)
obs=[]; external=[]
def add(year,dimension,metric,category,basis,value,unit,qualifier,source,locator,status,note='', method='prior_transcription_v017'):
    source=canonical(source)
    a=dict(year=int(year),dimension=dimension,metric=metric,category=category,basis=basis,value=value,unit=unit,qualifier=qualifier,source_file=source,locator=str(locator),source_sha256=hashes.get(source,''),status=status,note=note,extraction_method=method)
    (obs if source in hashes else external).append(a)
# Preserve different participation quantities as different metrics.
p=pd.read_csv(D/'igf_participation_assertions_v017.csv')
metric_scope={'onsite_participants':'onsite','combined_participants':'combined_reported','registrations':'registrations','remote_participants':'remote','badges':'badges','participants_scope_unspecified':'unspecified','countries_registrations':'registrations','countries_onsite':'onsite','countries_combined':'combined_reported','countries_remote':'remote','countries_scope_unspecified':'unspecified','countries_remote_connections':'remote_connections'}
for a in p.itertuples():
    assert hashes[canonical(a.source_file)]==a.source_sha256
    unit='countries' if a.metric.startswith('countries_') else ('count_'+a.metric)
    add(a.year,'participation',a.metric,'all',metric_scope.get(a.metric,a.metric),a.value,unit,a.qualifier,a.source_file,f'PDF {a.pdf_page}',a.selection,a.note)
# 2021 annex titled "Breakdown of Registrations"; 2022-25 percentages are published in
# an annex with that title and participant totals but denominator/mode not uniformly documented.
def scope(y,b): return 'registrations_annex' if y==2021 and b=='combined_reported' else ('annex_mixed_scope' if y>=2022 and b=='combined_reported' else b)
for f,dim in [('igf_regions_raw.csv','geography'),('igf_stakeholders_raw_v014.csv','stakeholder')]:
    for a in pd.read_csv(D/f).itertuples():
        st='reported_transcription'
        if a.year==2012 and 'Baku' in a.source:st='preliminary_review'
        if a.year==2024 and dim=='geography':st='published_table_conflict'
        add(a.year,dim,'category_breakdown',a.category,scope(a.year,a.basis),a.value,a.unit,'reported_as_published',a.source,a.locator,st,a.note)
# 2006/2007 report text explicitly states approximate African shares, not new survey.
for a in pd.read_csv(D/'igf_annual_2006_2025.csv').itertuples():
    if a.year in [2006,2007]:
        add(a.year,'geography','category_breakdown','Africa',a.basis,a.africa_pct,'percentage',a.quality,a.source,a.locator,'partial_category',a.note,'direct_report_text_rechecked_v022')
# New direct extractions. Qualifiers and labels are intentional; never turn youth into end users.
def new(y,dim,metric,cat,basis,v,unit,q,file,loc,status='reported',note=''):
    add(y,dim,metric,cat,basis,v,unit,q,file,loc,status,note,'direct_report_rechecked_v022')
f='IGF 2006-2007 Athens and Rio.pdf'
new(2006,'participation','government_delegates','government','delegations',397,'count','reported',f,'PDF 74','primary')
new(2006,'participation','media_accreditations','media','accreditations',152,'count','reported',f,'PDF 74','primary')
for y,female,male,loc in [(2006,30,70,'PDF 75'),(2007,31,69,'PDF 78')]:
    for cat,v in [('female',female),('male',male)]:new(y,'demography','gender_share',cat,'registrations',v,'percentage','rounded_reported',f,loc)
f='15th_igf_report_24feb21.pdf'
new(2020,'participation','registrations','all','registrations',6150,'count_registrations','reported',f,'PDF 10 infographic','alternative','6149 on PDF 9; do not average')
for cat,v in [('female',47),('male',52),('other',1)]:new(2020,'demography','gender_share',cat,'registrations',v,'percentage','rounded_reported',f,'PDF 10 infographic')
new(2020,'demography','newcomer_share','newcomers','registrations',59,'percentage','rounded_reported',f,'PDF 10 infographic')
new(2020,'geography','global_south_share','Global South','reported_participants_unspecified',45,'percentage','rounded_reported',f,'PDF 12','reported','Source does not state classification or denominator; do not infer other years')
for cat,v in [('parliamentarians',1),('media',1)]:new(2020,'demography','reported_group_share',cat,'registrations',v,'percentage','approximate',f,'PDF 10 infographic')
# 2021-25 published annex group-specific indicators.
annexes=[(2021,'IGF 2021 Report Final export.pdf','PDF 51',47,52,1,67,67),
         (2022,'IGF2022_summaryreport_final.pdf','PDF 43',43,56,1,64,64),
         (2023,'IGF 2023 Summary Report.pdf','PDF 48',38,61,1,67,67),
         (2024,'IGF 2024 Summary Report Final _0.pdf','PDF 51',31,68,1,64,64),
         (2025,'IGF+2025+Summary+Report+final+version+5Aug25-compressed.pdf','PDF 61',45,54,1,36,36)]
for y,f,loc,female,male,other,nc,_ in annexes:
    b='registrations_annex' if y==2021 else 'annex_mixed_scope'
    for cat,v in [('female',female),('male',male),('other',other)]:
        qual=('strict_upper_bound' if y==2023 else 'strict_lower_bound' if y==2025 else 'rounded_reported') if cat=='other' else 'rounded_reported'
        new(y,'demography','gender_share',cat,b,v,'percentage',qual,f,loc)
    new(y,'demography','newcomer_share','newcomers',b,nc,'percentage','rounded_reported',f,loc)
for y,v,threshold,f,loc in [(2022,19,'age_below_19','IGF2022_summaryreport_final.pdf','PDF 43'),(2023,18,'age_below_30','IGF 2023 Summary Report.pdf','PDF 48'),(2025,21,'age_below_30','IGF+2025+Summary+Report+final+version+5Aug25-compressed.pdf','PDF 62')]:
    new(y,'demography','youth_share',threshold,'annex_mixed_scope',v,'percentage','rounded_reported',f,loc,note='Age threshold as printed; not directly comparable across thresholds')
for y,v,f,loc in [(2022,2,'IGF2022_summaryreport_final.pdf','PDF 43'),(2023,2,'IGF 2023 Summary Report.pdf','PDF 48'),(2025,4,'IGF+2025+Summary+Report+final+version+5Aug25-compressed.pdf','PDF 62')]:
    new(y,'demography','parliamentarian_share','parliamentarians','annex_mixed_scope',v,'percentage','rounded_reported',f,loc)
new(2024,'participation','combined_participants','all','combined_reported',10143,'count_combined_participants','graphic_label','IGF 2024 Summary Report Final _0.pdf','PDF 51 graphic','alternative','Graphic gives 10143, text >10000; exact denominator not confirmed')
new(2024,'geography','category_breakdown','IGO','annex_mixed_scope',17,'percentage','inferred_chart_by_elimination','IGF 2024 Summary Report Final _0.pdf','PDF 52 donut','alternative','Donut has 17%, table IGO=1%; other five values match; chart lacks category legend, not a verified correction')
new(2024,'stakeholder','category_breakdown','Civil society','annex_mixed_scope',12,'percentage','graphic_label','IGF 2024 Summary Report Final _0.pdf','PDF 51 donut','alternative','Graph Civil Society 12%; table 11%; no silent substitution')
# Report support evidence; positive measurements of finance/support are not DSGM S.
for a in pd.read_csv(D/'igf_support_evidence_v014.csv').itertuples():
    if isinstance(a.source_file,str):
        add(a.year,'support_context',a.indicator,a.node_target,a.scope,a.value,a.unit,a.qualifier,a.source_file,f'PDF {a.pdf_page}',a.selection,a.note)
A=pd.DataFrame(obs); B=pd.DataFrame(external)
A.insert(0,'observation_id',[f'IGF22-{i:04d}' for i in range(1,len(A)+1)])
assert A.source_sha256.str.len().eq(64).all()
assert A.year.between(2006,2025).all()
A.to_csv(O/'igf_report_observations_long.csv',index=False);B.to_csv(O/'supplementary_web_or_unmatched_sources.csv',index=False)
# Annual report-only panel: keep all primary participation measures separately; no averaging, no imputation.
Y=pd.Index(range(2006,2026),name='year')
part=A[(A.dimension=='participation') & (A.status=='primary')]
assert not part.duplicated(['year','metric']).any()
wide=part.pivot(index='year',columns='metric',values='value').reindex(Y)
qual=part.pivot(index='year',columns='metric',values='qualifier').reindex(Y).add_suffix('__qualifier')
ids=part.pivot(index='year',columns='metric',values='observation_id').reindex(Y).add_suffix('__source_id')
panel=wide.join(qual).join(ids).reset_index()
panel.to_csv(O/'igf_annual_report_panel_2006_2025.csv',index=False)
cross=pd.read_csv(D/'igf_original_source_crosswalk_v017.csv');cross.merge(panel,on='year',how='left',validate='one_to_one').to_csv(O/'initial_workbook_to_report_panel.csv',index=False)
# Measure coverage, not infer absent cells as zero.
c=[]
for k in wide.columns:
    c.append(dict(metric=k,n_years=int(wide[k].notna().sum()),n_reported_exact=int((qual[k+'__qualifier']=='reported').sum()),years_missing=';'.join(map(str,wide.index[wide[k].isna()]))))
pd.DataFrame(c).to_csv(O/'participation_metric_coverage.csv',index=False)
# Composition blocks: list categories/raw sum and rounded consistency; no residual assigned to people.
blocks=[]
d=A[(A.metric=='category_breakdown')&(A.status!='alternative')]
for key,g in d.groupby(['year','dimension','basis','unit','source_file']):
    total=g.value.sum(); n=len(g); unit=key[3]
    if unit=='percentage':
        flag='partial' if n<5 else ('within_rounding_tolerance_not_proof' if abs(total-100)<=n*.5 else 'closure_failure')
    else:flag='count_total_only'
    blocks.append(dict(zip(['year','dimension','basis','unit','source_file'],key),n_categories=n,total=total,closure=flag,ids=';'.join(g.observation_id),categories=';'.join(g.category)))
pd.DataFrame(blocks).to_csv(O/'composition_block_audit.csv',index=False)
# Exact annual pairs with documented same onsite scope only: screen conflicts and show sensitivity excluding 2024.
q=panel[(panel.onsite_participants__qualifier=='reported')&(panel.countries_onsite__qualifier=='reported')].copy()
q[['year','onsite_participants','countries_onsite','onsite_participants__source_id','countries_onsite__source_id']].to_csv(O/'onsite_same_scope_pairs.csv',index=False)
def fit(z,case):
    x=z.countries_onsite.to_numpy();y=z.onsite_participants.to_numpy();X=np.c_[np.ones(len(x)),x]; co=np.linalg.lstsq(X,y,rcond=None)[0];pred=X@co
    return dict(case=case,n=len(z),r2_descriptive=1-((pred-y)**2).sum()/((y-y.mean())**2).sum(),slope=co[1],years=';'.join(map(str,z.year)),warning='descriptive in-sample, not DSGM')
m=[fit(q,'preferred_report_values'),fit(q[q.year!=2024],'exclude_conflicting_2024')]
pd.DataFrame(m).to_csv(O/'onsite_descriptive_sensitivity.csv',index=False)
# Explicit gaps for original DSGM, without imputing denominators or targeted variables.
gaps=pd.DataFrame([dict(year=y,node=i,P='',S='',O='',pi='',status='not_measured_as_original_variables') for y in Y for i in ['states','private_sector','civil_society','technical_community','international_organizations','end_users']])
gaps.to_csv(O/'original_dsgm_igf_measurement_gate.csv',index=False)
fig,ax=plt.subplots(figsize=(12,5),layout='constrained')
for k,label,c0 in [('registrations','Registrations','#536a9b'),('onsite_participants','On-site participants','#158078'),('combined_participants','Combined (as published)','#b26b38'),('remote_participants','Remote participants','#8657a1')]:
    a=panel[['year',k,k+'__qualifier']].dropna();exact=a[a[k+'__qualifier']=='reported'];other=a[a[k+'__qualifier']!='reported']
    ax.scatter(exact.year,exact[k],label=label,color=c0);ax.scatter(other.year,other[k],marker='^',facecolors='none',edgecolors=c0)
ax.set_xticks(range(2006,2026,2));ax.set_ylabel('Recorded quantity (scope-specific)');ax.set_title('IGF report series — not a single total; open triangles: non-exact/structural zero');ax.legend();ax.grid(alpha=.2)
fig.savefig(O/'igf_report_participation_by_scope.png',dpi=170);plt.close(fig)
summary=dict(annual_rows=len(panel),original_workbook_rows=int((cross.original_row_status=='present').sum()),observations_report_only=len(A),numeric_report_rows=int(A.value.notna().sum()),supplementary_rows=len(B),verified_source_pdfs=len(inv),new_recheck_rows=int(A.extraction_method.str.contains('rechecked').sum()),year_coverage=A.groupby('dimension').year.nunique().to_dict(),onsite_reported_pairs=len(q),onsite_descriptive=m,original_dsgm_complete_rows=0,original_dsgm_r2=None,year_2020_registration_conflict=[6149,6150],year_2024_region_table_sum=84)
(O/'summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False,allow_nan=False))
print(json.dumps(summary,indent=2,ensure_ascii=False))
