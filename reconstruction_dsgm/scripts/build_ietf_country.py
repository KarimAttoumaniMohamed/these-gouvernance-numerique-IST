"""Build privacy-preserving country and regional tables from frozen aggregates.
No participant identifiers, names, organizations, e-mail, or inference."""
import json
from pathlib import Path
import pandas as pd
import numpy as np
ROOT=Path(__file__).resolve().parents[1]; D=ROOT/'data'
def build():
    source=json.loads((D/'ietf_roster_web_primary_extract.json').read_text())
    mapping=source['un_m49']; regions={'002':'Africa','019':'Americas','142':'Asia','150':'Europe','009':'Oceania','010':'Antarctica'}
    maprows=[]
    for c,m in sorted(mapping.items()):
        maprows.append({'country_code':c,**m,'region':regions.get(m['region_code'],'Unknown'),'source':'https://unstats.un.org/unsd/methodology/m49/overview/'})
    pd.DataFrame(maprows).to_csv(D/'un_m49_country_mapping.csv',index=False)
    records={r['n']:r for r in source['records']+json.loads((D/'ietf_roster_legacy_primary_extract.json').read_text())}
    past=pd.read_csv(D/'ietf_meetings_2006_2025.csv').set_index('meeting')
    rows=[]; quality=[]
    for n in range(65,125):
        r=records.get(n); prev=past.loc[n]; year=int(prev.year)
        if not r:
            reason='Archived list has no structured country field; not inferred' if n<=71 else 'Roster archive table not reliably retrievable' if n<79 else 'No attendee country table retrieved for IETF 107'
            quality.append(dict(meeting=n,year=year,roster_rows=np.nan,past_meetings_total=int(prev.total),published_roster_total=np.nan,coverage='missing',source_url='',note=reason));continue
        for k,v in r['counts'].items():
            code,mode=k.split('|');region=regions.get(mapping.get(code,{}).get('region_code'),'Unknown')
            rows.append(dict(meeting=n,year=year,country_code=code,region=region,mode=mode,roster_entries=int(v),source_url=r['url']))
        total=sum(r['counts'].values()); assert total==r['rows']
        pt=r.get('totals',{}).get('total')
        note='Separate roster denominator, not Past Meetings total'
        if pt is not None and pt!=total: note+='; published roster header differs from table rows'
        quality.append(dict(meeting=n,year=year,roster_rows=total,past_meetings_total=int(prev.total),published_roster_total=pt,coverage='mode_available' if pt is not None else 'mode_unspecified',source_url=r['url'],note=note))
    df=pd.DataFrame(rows); q=pd.DataFrame(quality)
    df.to_csv(D/'ietf_country_mode_roster_2006_2025.csv',index=False);q.to_csv(D/'ietf_roster_coverage.csv',index=False)
    g=df.groupby(['meeting','year','region','mode'],as_index=False).roster_entries.sum();g.to_csv(D/'ietf_region_mode_roster_2006_2025.csv',index=False)
    summ=[]
    for (n,y),a in df.groupby(['meeting','year']):
        den=int(a.roster_entries.sum()); afr=int(a.loc[a.region.eq('Africa'),'roster_entries'].sum()); unknown=int(a.loc[a.region.eq('Unknown'),'roster_entries'].sum())
        summ.append(dict(meeting=n,year=y,roster_entries=den,africa_entries=afr,unknown_region_entries=unknown,africa_pct_all=100*afr/den,africa_pct_known=100*afr/(den-unknown) if den>unknown else np.nan,africa_pct_upper_if_all_unknown_africa=100*(afr+unknown)/den))
    m=pd.DataFrame(summ)
    m.to_csv(D/'ietf_roster_africa_by_meeting.csv',index=False)
    annual=[]
    for y in range(2006,2026):
        g=m[m.year.eq(y)]
        total=int(g.roster_entries.sum()); africa=int(g.africa_entries.sum()); unknown=int(g.unknown_region_entries.sum())
        annual.append(dict(year=y,meetings_covered=len(g),meetings_expected=3,complete_year=len(g)==3,roster_entries=total if len(g) else np.nan,africa_entries=africa if len(g) else np.nan,unknown_region_entries=unknown if len(g) else np.nan,africa_pct_all=100*africa/total if total else np.nan,africa_pct_known=100*africa/(total-unknown) if total>unknown else np.nan,africa_pct_upper_if_all_unknown_africa=100*(africa+unknown)/total if total else np.nan))
    a=pd.DataFrame(annual); a.to_csv(D/'ietf_roster_africa_annual.csv',index=False)
    print('Meetings covered:',len(m),'roster entries:',m.roster_entries.sum(),'Africa:',m.africa_entries.sum(),'unknown:',m.unknown_region_entries.sum(),'complete years:',a.complete_year.sum())
    print(a.to_string(index=False))
    print('Unmapped codes:',df[df.region.eq('Unknown')].groupby('country_code').roster_entries.sum().to_dict())
if __name__=='__main__':build()
