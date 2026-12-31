from pathlib import Path
import subprocess,sys,math
import pandas as pd
B=Path(__file__).resolve().parents[1];D=B/'data';R=B/'results'
subprocess.run([sys.executable,str(B/'scripts/test_reconstruction_v02.py')],check=True)
raw=pd.read_csv(D/'igf_stakeholders_raw.csv')
f=raw.query("year==2010 and basis=='onsite_badges'")
assert len(raw)==110 and len(f)==6 and f.value.sum()==100
assert f.set_index('category').value.to_dict()=={'Academic and technical':22,'Civil society':21,'Government':24,'IGO':7,'Media':3,'Private sector':23}
assert f.locator.str.contains('PDF 362',regex=False).all()
p=pd.read_csv(D/'igf_stakeholder_proxy_panel_v03.csv')
assert len(p)==120 and p.participation_share_pct.notna().sum()==86
assert p.year.nunique()==18 and not p.duplicated(['year','basis','node']).any()
assert p.loc[p.node.eq('end_users'),'participation_share_pct'].isna().all()
assert p[['S','O','I','pi']].isna().all().all()
assert p.loc[p.participation_share_pct.notna(),'source'].notna().all()
assert math.isclose(p.query("year==2014 and node=='civil_society'").participation_share_pct.iloc[0],779/2403*100)
c=pd.read_csv(R/'igf_stakeholder_coverage_v03.csv')
assert not c.full_dsgm_ready.any()
assert len(c[c.basis.eq('combined_reported')])==5
assert c[c.basis.eq('combined_reported')].observed_nodes.eq(5).all()
q=pd.read_csv(R/'ietf_temporal_predictions_v03.csv')
assert set(q.year)==set(range(2021,2026))
a=pd.read_csv(R/'ietf_temporal_metrics_v03.csv')
assert len(a)==12 and a.n_test.eq(5).all() and a.r2.lt(0).all()
m=a.query("variant=='primary' and measure=='africa_pct_all' and model=='fixed_persistence_2019'").iloc[0]
assert math.isclose(m.r2,-0.052672386728,abs_tol=1e-9)
print('v0.3: source addition, actor mapping, non-imputation, independent temporal benchmarks, and full-model readiness verified.')
