"""Descriptive comparison only: unequal coverage/populations/denominators."""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'data'; R=ROOT/'results'
igf=pd.read_csv(D/'igf_annual_2006_2025.csv')
ietf=pd.read_csv(D/'ietf_roster_africa_annual.csv')
p=igf[['year','africa_pct','basis','quality']].merge(ietf,on='year',validate='one_to_one')
p.rename(columns={'africa_pct':'igf_africa_pct','basis':'igf_basis','quality':'igf_quality','africa_pct_all':'ietf_africa_pct_all_roster'},inplace=True)
p['igf_primary_eligible']=p.igf_africa_pct.notna() & p.igf_quality.ne('preliminary_uncertain')
p['pair_descriptive_complete']=p.igf_primary_eligible&p.complete_year
p.to_csv(D/'igf_ietf_descriptive_comparison_2006_2025.csv',index=False)
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'font.family':'DejaVu Sans'})
fig,(ax,bx)=plt.subplots(2,1,figsize=(12,7.8),sharex=True,layout='constrained',gridspec_kw={'height_ratios':[2.4,1]})
x=p.year
v=p.igf_africa_pct.where(p.igf_primary_eligible)
ax.plot(x,v,'o-',color='#246b8e',label='IGF : part africaine publiée (périmètre variable)')
pr=p[p.igf_quality.eq('preliminary_uncertain')]
ax.scatter(pr.year,pr.igf_africa_pct,marker='D',facecolors='none',edgecolors='#246b8e',s=65,label='IGF 2012 : donnée préliminaire')
q=p[p.igf_quality.eq('table_inconsistent')]
ax.scatter(q.year,q.igf_africa_pct,marker='s',facecolors='none',edgecolors='#b5651d',s=100,label='IGF 2024 : incohérence de table')
ax.plot(x,p.ietf_africa_pct_all_roster.where(p.complete_year),'o-',color='#a35927',label='IETF : 3 réunions couvertes')
partial=p[(p.meetings_covered>0)&~p.complete_year]
ax.scatter(partial.year,partial.ietf_africa_pct_all_roster,marker='D',facecolors='none',edgecolors='#a35927',s=65,label='IETF : année partielle')
ax.set(ylabel='Part associée à l’Afrique (%)',ylim=(0,49),title='IGF et IETF : comparaison descriptive, non harmonisée')
ax.grid(axis='y',alpha=.22);ax.legend(loc='upper left',fontsize=9,ncol=2)
ax.annotate('IGF 2022 : Addis-Abeba',xy=(2022,44),xytext=(2014.8,40),arrowprops={'arrowstyle':'->','color':'#666'},fontsize=10)
bx.bar(x,p.meetings_covered,color=np.where(p.complete_year,'#a35927','#c7a48f'))
bx.set(ylabel='Réunions IETF\ncouvertes sur 3',yticks=[0,1,2,3],xticks=x,ylim=(0,3.4))
bx.tick_params(axis='x',rotation=45);bx.grid(axis='y',alpha=.2)
fig.suptitle('Reconstruction empirique DSGM — 2006–2025',fontsize=17,fontweight='bold')
fig.savefig(R/'igf_ietf_africa_comparison.png',dpi=180,bbox_inches='tight')
plt.close(fig)
