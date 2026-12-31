from pathlib import Path
import math
import pandas as pd
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'data'
subprocess.run([sys.executable,str(ROOT/'scripts/test_reconstruction.py')],check=True)
c=pd.read_csv(D/'ietf_country_mode_roster_2006_2025.csv',keep_default_na=False)
q=pd.read_csv(D/'ietf_roster_coverage.csv')
a=pd.read_csv(D/'ietf_roster_africa_annual.csv')
assert c.meeting.nunique()==46 and c.roster_entries.sum()==62750
assert c.loc[c.region.eq('Africa'),'roster_entries'].sum()==1094
assert c.loc[c.region.eq('Unknown'),'roster_entries'].sum()==350
assert len(q)==60 and q.roster_rows.notna().sum()==46
assert a.complete_year.sum()==14
assert a.loc[a.meetings_covered.eq(0),'africa_pct_all'].isna().all()
assert not c.duplicated(['meeting','country_code','mode']).any()
assert set(c.columns)=={'meeting','year','country_code','region','mode','roster_entries','source_url'}
assert (c.roster_entries>0).all()
x=a[a.year.eq(2025)].iloc[0]
assert x.roster_entries==4555 and x.africa_entries==32 and math.isclose(x.africa_pct_all,32/4555*100)
assert c[(c.year.eq(2025))&c.region.eq('Africa')].groupby('mode').roster_entries.sum().to_dict()=={'onsite':16,'remote':16}
assert (q.loc[q.meeting.isin([120,124]),'roster_rows']-q.loc[q.meeting.isin([120,124]),'published_roster_total']).eq(1).all()
print('v0.2 coverage, aggregation, non-imputation, and privacy schema tests passed.')
