from pathlib import Path
import pandas as pd
import subprocess, sys, math
ROOT = Path(__file__).resolve().parents[1]
D = ROOT / 'data'
igf = pd.read_csv(D/'igf_annual_2006_2025.csv')
assert igf.year.tolist() == list(range(2006, 2026))
assert igf.africa_pct.notna().sum() == 19
assert igf.loc[igf.year.eq(2016),'africa_pct'].isna().all()
assert igf.main_trust_fund_usd.notna().sum() == 20
meet = pd.read_csv(D/'ietf_meetings_2006_2025.csv')
assert meet.meeting.tolist() == list(range(65,125))
assert meet.total.sum() == 82079
assert meet.physical_venue.sum() == 54
assert meet.venue_africa.sum() == 0
rfc = pd.read_csv(D/'rfc_editor_publications_2006_2025.csv')
assert len(rfc) == 5508
assert rfc.rfc.is_unique
assert len(rfc[rfc.stream.eq('IETF')]) == 4966
assert rfc.loc[rfc.stream.eq('IETF'),'author_slots'].sum() == 13949
m = pd.read_csv(ROOT/'results/reduced_metrics.csv')
v = m.query("variant == 'primary' and model == 'lag_host' and split == 'holdout_recursive'").iloc[0]
assert v.n == 6 and math.isclose(v.r2,.65102571631,abs_tol=1e-8)
v = m.query("variant == 'primary' and model == 'lag_host_fund' and split == 'holdout_recursive'").iloc[0]
assert v.n == 6 and math.isclose(v.r2,.76498902761,abs_tol=1e-8)
r = subprocess.run([sys.executable,str(ROOT/'scripts/calibrate_dsgm_full.py'),str(D/'dsgm_panel_template.csv')],capture_output=True,text=True)
assert r.returncode != 0 and 'No empirical observations' in r.stderr
print('All reconstruction and guardrail checks passed.')
