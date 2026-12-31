from pathlib import Path
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.optimize import lsq_linear
B=Path(__file__).parent
D=B/'data';R=B/'results';F=B/'figures'
# Inputs are copies of the audited v0.24 tables, not newly invented data.
comp=pd.read_csv(D/'igf_four_group_composition.csv')
financial=pd.read_csv(D/'panel_annual_policy_v018b.csv')
obs=pd.read_csv(D/'observations_v018b.csv')
af=pd.read_csv(D/'igf_annual_2006_2025.csv')
itu=pd.read_csv(D/'igf_barrier_connectivity_context_v014.csv')
long=pd.read_csv(D/'igf_report_observations_long.csv')
p=af.merge(itu[itu.itu_group.eq('Africa')][['year','nonusers_pct']],on='year',validate='1:1').sort_values('year')
p['P']=p.africa_pct/100
p.loc[p.quality.isin(['preliminary_uncertain','unlabelled_chart']),'P']=np.nan
p['lag_P']=p.P.shift()
p['lag_F']=np.log1p(p.main_trust_fund_usd.shift()/1e6)
p['lag_O']=p.nonusers_pct.shift()/100
v=p.dropna(subset=['P','lag_P','lag_F','lag_O'])
train=v[v.year<=2019];alltest=p[p.year>=2020].copy()
specs={'lieu':['host_africa'],'retard_lieu':['lag_P','host_africa'],'retard_lieu_fonds':['lag_P','host_africa','lag_F'],'retard_lieu_fonds_obstacle':['lag_P','host_africa','lag_F','lag_O']}
rows=[];preds=[];coeff=[]
def score(y,yhat):
 y=np.array(y);yhat=np.array(yhat);return 1-((y-yhat)**2).sum()/((y-y.mean())**2).sum(),100*np.sqrt(np.mean((y-yhat)**2))
for name,cols in specs.items():
 def design(t):return np.column_stack([np.ones(len(t))]+[t[c].to_numpy() for c in cols])
 X=design(train)
 lo=[-np.inf]+[0 if c in ('lag_P','host_africa') else -np.inf for c in cols]
 hi=[np.inf]+[1 if c=='lag_P' else 0 if c=='lag_O' else np.inf for c in cols]
 fit=lsq_linear(X,train.P.to_numpy(),bounds=(lo,hi),lsmr_tol='auto',tol=1e-13)
 assert fit.success and np.linalg.matrix_rank(X)==len(cols)+1
 for col,val in zip(['intercept']+cols,fit.x):coeff.append(dict(model=name,term=col,coefficient=val))
 def predict(t):return np.clip(design(t)@fit.x,0,1)
 lag=float(p.loc[p.year.eq(2019),'P'].iloc[0]);rec=[]
 for _,row in alltest.iterrows():
  t=pd.DataFrame([row]);t['lag_P']=lag;lag=float(predict(t)[0]);rec.append(lag)
 for split,y,yp,years in [('ajustement',train.P,predict(train),train.year),('test_recursif',alltest.P,np.array(rec),alltest.year),('test_sans_2022',alltest.loc[alltest.year!=2022,'P'],np.array(rec)[alltest.year!=2022],alltest.loc[alltest.year!=2022,'year']),('test_sans_2024',alltest.loc[alltest.year!=2024,'P'],np.array(rec)[alltest.year!=2024],alltest.loc[alltest.year!=2024,'year'])]:
  assert not pd.isna(y).any()
  r2,rmse=score(y,yp);rows.append(dict(model=name,split=split,n=len(y),r2=r2,rmse_pp=rmse))
  if split in ['ajustement','test_recursif']:
   preds.extend(dict(model=name,split=split,year=int(a),observed_pct=b*100,predicted_pct=c*100) for a,b,c in zip(years,y,yp))
pd.DataFrame(rows).to_csv(R/'metrics.csv',index=False);pd.DataFrame(coeff).to_csv(R/'coefficients.csv',index=False);pd.DataFrame(preds).to_csv(R/'predictions.csv',index=False)
p.to_csv(R/'panel.csv',index=False)
print(pd.DataFrame(rows).to_string(index=False));print(pd.DataFrame(coeff).to_string(index=False))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.titlesize':12,'axes.labelsize':11,'legend.fontsize':9,'axes.spines.top':False,'axes.spines.right':False})
C=['#285987','#d08833','#328874','#9c9db1']
def save(fig,n):fig.savefig(F/f'{n}.png',dpi=240,bbox_inches='tight',facecolor='white');plt.close(fig)
def basic(ax): ax.grid(axis='y',alpha=.2); ax.set_axisbelow(True)
# Figure 3.3 strictly on-site series, separate from mixed-scope series.
fig,(ax,bx)=plt.subplots(2,1,figsize=(9,6.1),layout='constrained',gridspec_kw={'height_ratios':[1.6,1]})
q=comp[(comp.scope=='onsite')&(comp.variant=='main')].set_index('year').reindex(range(2008,2020))
groups=['government','private_sector','civil_society','other_reported_or_residual'];labels=['Gouvernements','Secteur privé','Société civile','Autres / résidu']
for col,lab,color in zip(groups,labels,C):ax.plot(q.index,q[col],'-o',color=color,label=lab,lw=2,ms=5)
ax.set(ylabel='Part de la composition (%)',xticks=range(2008,2020),ylim=(0,50));ax.legend(ncol=2,loc='upper left');basic(ax)
bx.plot(q.index,q.H4,'-o',label='Entropie H₄',c=C[0],lw=2);bx.plot(q.index,q.I4_relative_equal_weights,'-s',label='Indice relatif I₄',c=C[2],lw=2)
bx.set(ylabel='Indice (0–1)',xticks=range(2008,2020),ylim=(0.5,1.03),xlabel='Édition de l’IGF — présence sur site');bx.legend(ncol=2,loc='lower left');basic(bx);save(fig,'fig_3_3_composition')
# Figure 3.4 receipts and expenses, avoid using different financial concepts as net cash.
fig,(ax,bx)=plt.subplots(2,1,figsize=(9,6.1),layout='constrained',sharex=True)
ax.bar(af.year,af.main_trust_fund_usd/1e6,color=C[0]);ax.set_ylabel('Contributions (M USD)');basic(ax)
bx.bar(financial.year,financial.total_expenditure/1e6,color=C[2],label='Dépenses totales');bx.plot(financial.year,financial.travel_accounting_line/1e6,'o-',c=C[1],label='Ligne comptable voyages',lw=1.7);bx.axhline(0,c='gray',lw=.6);bx.set(ylabel='Dépenses (M USD)',xlabel='Année',xticks=[*range(2006,2025,2),2025]);bx.legend(loc='upper left');basic(bx)
ax.set_title('Contributions au fonds principal (2006–2025)',loc='left');bx.set_title('États financiers disponibles (2015–2025)',loc='left');save(fig,'fig_3_4_trust_fund')
# Figure 3.5 support, actual and lower bounds; no falsely equated units.
fig,(ax,bx)=plt.subplots(2,1,figsize=(9,6),layout='constrained',sharex=True)
for col,lab,color,marker in [('travel_support_people','Aide au voyage pour le forum annuel',C[0],'o'),('connectivity_support_people','Aide à la connexion',C[1],'^'),('multi_event_support_people','Aide sur le cycle annuel',C[2],'s')]:
 a=financial[financial[col].notna()]
 for qualifier,z in a.groupby(col+'_qualifier'):
  if qualifier=='strict_lower_bound':
   ax.scatter(z.year,z[col],marker='^',facecolors='none',edgecolors=color,s=90,label=lab+' (borne >)')
  else:
   ax.scatter(z.year,z[col],marker=marker,c=color,s=60,label=lab)
ax.set_ylabel('Personnes (nombre déclaré)');ax.legend(loc='upper left',fontsize=8);basic(ax)
# Calculate NRI and hubs as ranges, not average
for col,lab,color,offset in [('nri_grants','Subventions aux NRI',C[0],-.09),('remote_hub_grants','Subventions aux hubs',C[1],.09)]:
 a=obs[(obs.indicator==col)&(obs.status=='actual_reported')].groupby('year').value.agg(['min','max']).reset_index()
 bx.errorbar(a.year+offset,a['min'],yerr=[np.zeros(len(a)),a['max']-a['min']],fmt='o',capsize=4,color=color,label=lab)
bx.set(ylabel='Subventions (nombre)',xlabel='Année',xticks=range(2019,2026));bx.set_yticks(range(5,21,3));bx.legend();basic(bx);ax.set_xlim(2018.5,2025.5);save(fig,'fig_3_5_soutien')
# Figure 3.6 contextual barriers using UIT regions, not costs or individual barriers.
fig,ax=plt.subplots(figsize=(9,3.5),layout='constrained')
for g,col,label in [('Africa',C[0],'Afrique'),('World',C[2],'Monde')]:
 a=itu[itu.itu_group.eq(g)];ax.plot(a.year,a.internet_users_pct,'-o',ms=3,color=col,label=label)
ax.set(ylabel='Utilisateurs d’Internet (%)',xlabel='Année',xticks=[*range(2006,2025,2),2025],ylim=(0,85));ax.legend();basic(ax);save(fig,'fig_3_6_connectivite')
# Figure 3.7 specific discrepancy; values from same report, no rescaling of sums
fig,(ax,bx)=plt.subplots(1,2,figsize=(9,4),layout='constrained',gridspec_kw={'width_ratios':[1.7,1]})
cats=['Africa','Asia-Pacific','Eastern Europe','GRULAC','IGO','WEOG']
tab=long[(long.year==2024)&(long.dimension=='geography')&(long.locator=='PDF 51–52')].set_index('category').loc[cats].value.to_numpy()
chart=tab.copy();chart[4]=long.loc[(long.year==2024)&(long.dimension=='geography')&(long.locator=='PDF 52 donut'),'value'].item();xx=np.arange(6);w=.35
ax.bar(xx-w/2,tab,w,color=C[0],label='Tableau (total 84 %)');ax.bar(xx+w/2,chart,w,color=C[1],label='Graphique (appariement*, 100 %)');ax.set_xticks(xx,['Afrique','Asie-Pac.','Eur. Est','GRULAC','IGO*','WEOG'],rotation=25,ha='right');ax.set_ylabel('Part publiée (%)');ax.legend(fontsize=8);basic(ax)
cs=long[(long.year==2024)&(long.dimension=='stakeholder')&(long.category=='Civil society')].set_index('locator').value;bx.bar([0,1],[cs.loc['PDF 51–52'],cs.loc['PDF 51 donut']],color=[C[0],C[1]],width=.55);bx.set_xticks([0,1],['Tableau','Graphique']);bx.set_ylabel('Société civile (%)');bx.set_ylim(0,15);bx.set_title('Composition sectorielle');basic(bx);save(fig,'fig_3_7_divergences')
# Figure 3.8 observed vs predicted, both candidate specs; all held-out years.
pr=pd.DataFrame(preds)
fig,ax=plt.subplots(figsize=(9,3.9),layout='constrained')
a=af[af.africa_pct.notna()];bad=a.quality.isin(['preliminary_uncertain','table_inconsistent']);ax.scatter(a.loc[~bad,'year'],a.loc[~bad,'africa_pct'],c='#1c2833',s=32,label='Part publiée',zorder=5);ax.scatter(a.loc[bad,'year'],a.loc[bad,'africa_pct'],facecolors='none',edgecolors=C[1],marker='D',s=60,label='Observation signalée',zorder=5)
for n,c,lab in [('retard_lieu_fonds',C[2],'Retard + lieu + fonds'),('retard_lieu_fonds_obstacle',C[0],'Idem + non-connexion')]:
 a=pr[(pr.model==n)&(pr.split=='test_recursif')];ax.plot(a.year,a.predicted_pct,'--o',ms=4,c=c,label=lab)
ax.axvline(2019.5,ls=':',c='gray');ax.axvspan(2019.5,2025.3,color='#eceff2',alpha=.5);ax.set(xlabel='Édition de l’IGF',ylabel='Part africaine (%)',xticks=[*range(2006,2025,2),2025],ylim=(0,50));ax.legend(ncol=2,fontsize=8);basic(ax);save(fig,'fig_3_8_observe_predit')
