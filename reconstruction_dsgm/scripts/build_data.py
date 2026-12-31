"""Build the frozen IGF source ledger; aggregate the primary Datatracker meeting extract
and RFC Editor XML index. The optional XML input is only needed to regenerate RFC data."""
from pathlib import Path
import argparse, csv, hashlib, json, xml.etree.ElementTree as ET
import pandas as pd
import numpy as np
BASE = Path(__file__).resolve().parents[1]
D = BASE/'data'
# year, venue, African share %, reported basis, quality flag, source filename or URL, page/section, note.
IGF = [
(2006,'Athens, Greece',11,'registrations','approx_reported','IGF 2006-2007 Athens and Rio.pdf','PDF 75','Approximate regional share; registrations'),
(2007,'Rio de Janeiro, Brazil',10,'registrations','approx_reported','IGF 2006-2007 Athens and Rio.pdf','PDF 78','Approximate regional share; registrations'),
(2008,'Hyderabad, India',5,'onsite','approx_reported','https://media.intgovforum.org/en/content/attendance-breakdown-of-the-hyderabad-meeting','Fig. 2','1280 participants; host country split off'),
(2009,'Sharm el-Sheikh, Egypt',32,'reported_participants','reported','IGF 2009 sharm el sheikh.pdf','PDF 9','Physical/online denominator not explicit in paragraph'),
(2010,'Vilnius, Lithuania',7,'onsite','reported','IGF 2010 Vilnius.pdf','PDF 362, Fig. 2','Badges issued; total including remote hubs 18%; not used as onsite'),
(2011,'Nairobi, Kenya',30,'reported_participants','reported','IGF 2011 Nairobi.pdf','PDF 512','Overall representation by region; denominator not explicitly onsite'),
(2012,'Baku, Azerbaijan',8,'reported_participants','preliminary_uncertain','IGF 2012 Baku.pdf','PDF 267 (printed 525)','Chart labelled 29 October 2012 before November meeting; possible preliminary count; excluded from primary fit'),
(2013,'Bali, Indonesia',7,'onsite','reported','IGF 2013 Bali.pdf','PDF 19','Badges printed; 2632'),
(2014,'Istanbul, Türkiye',100*190/2403,'onsite','derived_exact','2014 IGF final.pdf','PDF 17','190/2403 onsite; host country separate'),
(2015,'João Pessoa, Brazil',5,'onsite','reported','2015 IGF Report Part I.pdf','PDF 374','2137 onsite; report opening uses different registration count'),
(2016,'Jalisco, Mexico',None,'onsite','unlabelled_chart','https://intgovforum.org/sites/default/files/inline-images/IGF%202016AttendanceProgrammeStatistics.png','Regional Group of Onsite Participants','Africa wedge not numerically labelled; no invented percentage; excluded'),
(2017,'Geneva, Switzerland',100*216/2019,'onsite','derived_exact','https://intgovforum.org/en/content/igf-2017-attendance-programme-statistics-1','chart2 pie_data','216/2019; online: 367/1661; separately recorded'),
(2018,'Paris, France',25,'onsite','reported','progress_report_igf_2019_finv2.pdf','PDF 15; corroborated by IGF 2018 Chair summary Table I','Regional group onsite'),
(2019,'Berlin, Germany',10,'onsite','reported','igf_2019_chairs_summary.pdf','PDF 9','Onsite regional group'),
(2020,'Virtual',15,'online_registrations','reported','https://www.intgovforum.org/en/filedepot_download/4099/2502','IGF 2020 Progress Report p.13','6149 registrations, not sessions or unique attendance'),
(2021,'Katowice, Poland',19,'combined_reported','reported','IGF 2021 Report Final export.pdf','PDF 51','10371 participants; breakdown of registrations'),
(2022,'Addis Ababa, Ethiopia',44,'combined_reported','reported','IGF2022_summaryreport_final.pdf','PDF 43','5120 in total; 2520 onsite, 2600 online'),
(2023,'Kyoto, Japan',8,'combined_reported','reported','IGF 2023 Summary Report.pdf','PDF 48','6279 onsite; over 3000 online; combined breakdown not explicit by mode'),
(2024,'Riyadh, Saudi Arabia',11,'combined_reported','table_inconsistent','IGF 2024 Summary Report Final _0.pdf','PDF 51–52','Regional table totals 84%; graphic differs for IGO. Africa 11% explicitly printed; exclude in strict sensitivity'),
(2025,'Lillestrøm, Norway',14,'combined_reported','reported','IGF+2025+Summary+Report+final+version+5Aug25-compressed.pdf','PDF 61','3435 onsite; >6000 online; percentages rounded, total 100'),
]
FUNDS=[573144,572483,796683,920744,948566,190965,1248510,1298981,926203,666327,507762,1159303,812629,947940,959517,1312398,808189,1603417,1565763,2156212]
FUND_SRC='https://www.intgovforum.org/en/content/donors-contributions-to-the-main-trust-fund'
REGION=[]
STAKE=[]
def reg(y,basis,src,loc,vals,unit='percentage',note=''):
    REGION.extend([dict(year=y,basis=basis,category=k,value=v,unit=unit,source=src,locator=loc,note=note) for k,v in vals.items()])
def st(y,basis,src,loc,vals,unit='percentage',note=''):
    STAKE.extend([dict(year=y,basis=basis,category=k,value=v,unit=unit,source=src,locator=loc,note=note) for k,v in vals.items()])
def src(y): return next(row[5] for row in IGF if row[0]==y)
def loc(y): return next(row[6] for row in IGF if row[0]==y)
# original reporting categories retained, no inferred regional allocation of host countries/IGOs.
reg(2008,'onsite',src(2008),loc(2008),{'Host country':56,'Asia except host':15,'Africa':5,'North America':5,'Eastern Europe':3,'GRULAC':3,'Oceania':1,'Western Europe':12})
reg(2009,'reported_participants',src(2009),loc(2009),{'Africa':32,'Asia':17,'GRULAC':5,'Western Europe':27,'Eastern Europe':5,'North America':12},note='Incomplete/rounding; no residual allocation')
for basis,values in [('onsite',[7,8,37,5,30,11,2]),('remote_hubs',[30,26,10,25,4,3,2]),('combined_hubs_badges',[18,16,24,15,18,7,2])]:
    reg(2010,basis,src(2010),'PDF 362–363',dict(zip(['Africa','Asia','Eastern Europe','South America','Western Europe','North America','Oceania'],values)))
reg(2011,'reported_participants',src(2011),loc(2011),{'Africa':30,'WEOG':43,'GRULAC':7,'Eastern Europe':4},note='Partial values only')
reg(2012,'reported_participants',src(2012),loc(2012),dict(zip(['Africa','Asia-Pacific','Eastern Europe','GRULAC','WEOG','Host country'],[8,14,10,4,36,28])),note='Pre-event version date; tentative')
st(2010,'onsite_badges',src(2010),'PDF 362 (printed 346), Fig. 1, footnote 13',{'Government':24,'Private sector':23,'Civil society':21,'Academic and technical':22,'IGO':7,'Media':3},note='Badge-based distribution; distinct from attendance and remote hubs')
st(2012,'reported_participants',src(2012),'PDF 266',dict(zip(['Government','IGO','Private sector','Internet community','Civil society','Media'],[26,6,17,10,33,8])),note='Pre-event version date; tentative')
reg(2013,'onsite',src(2013),loc(2013),dict(zip(['WEOG','Host country','Asia-Pacific','GRULAC','Africa','Eastern Europe'],[33,29,21,7,7,3])))
st(2013,'onsite',src(2013),loc(2013),dict(zip(['Civil society','Private sector','Government','Internet community','IGO','Media'],[46,21,17,7,5,4])))
reg(2014,'onsite',src(2014),loc(2014),dict(zip(['Africa','Asia-Pacific','Eastern Europe','Host country','GRULAC','WEOG'],[190,405,133,745,150,780])),'count')
st(2014,'onsite',src(2014),loc(2014),dict(zip(['Civil society','Government','IGO','Private sector','Technical community','Media'],[779,571,96,581,266,110])),'count')
reg(2015,'onsite',src(2015),loc(2015),dict(zip(['Africa','Asia-Pacific','Host country','Eastern Europe','GRULAC','WEOG'],[5,8,49,3,9,26])))
st(2015,'onsite',src(2015),loc(2015),dict(zip(['Civil society','Government','IGO','Private sector','Technical community','Media'],[44,22,4,12,10,8])))
reg(2016,'onsite',src(2016),loc(2016),{'GRULAC':51.1,'WEOG':26.9},note='Only labelled slices; other categories not numerically labelled')
st(2016,'onsite',src(2016),'Stakeholder Group of Onsite Participants',{'Civil society':44.5,'Government':20.5,'Private sector':15},note='Only labelled slices')
st(2016,'online',src(2016),'Stakeholder Group of Online Participants',{'Civil society':35.4,'Government':24.1,'Private sector':18.4},note='Only labelled slices')
for basis,v,vs in [('onsite',[216,367,161,235,918,122],[900,409,124,294,284,8]),('online',[367,337,98,250,488,121],[679,265,138,316,263])]:
    reg(2017,basis,src(2017),'chart2/chart6 pie_data',dict(zip(['Africa','Asia-Pacific','Eastern Europe','GRULAC','WEOG','IGO'],v)),'count')
    st(2017,basis,src(2017),'chart3/chart5 pie_data',dict(zip(['Civil society','Government','IGO','Private sector','Technical community','Media'],vs)),'count')
reg(2018,'onsite','https://www.intgovforum.org/system/files/filedepot/102/igf2018_chairssummary_final_21feb_1.pdf','Table I, p.2',dict(zip(['Africa','Asia-Pacific','Eastern Europe','GRULAC','WEOG','IGO'],[25,16,6,9,38,6])))
st(2018,'onsite','https://www.intgovforum.org/system/files/filedepot/102/igf2018_chairssummary_final_21feb_1.pdf','Table I, p.2',dict(zip(['Civil society','Government','IGO','Private sector','Technical community','Media'],[45,16,7,20,11,1])))
reg(2019,'onsite',src(2019),loc(2019),dict(zip(['Africa','Asia-Pacific','Eastern Europe','GRULAC','WEOG','IGO'],[10,12,9,9,55,5])))
st(2019,'onsite',src(2019),loc(2019),dict(zip(['Government','Legislator','IGO','Civil society','Private sector','Technical community','Media'],[18,3,4,42,19,11,3])))
reg(2020,'online_registrations',src(2020),loc(2020),dict(zip(['Africa','Asia-Pacific','Eastern Europe','GRULAC','WEOG','IGO'],[15,17,12,13,35,8])))
st(2020,'online_registrations',src(2020),loc(2020),dict(zip(['Government','IGO','Civil society','Technical community','Private sector'],[17,8,39,15,18])),note='Published values sum 97%; omitted categories not assumed')
for year,vr,vs,labels in [
(2021,[19,13,32,6,23,7],[19,2,8,35,25,12,1],['Government','Legislator','IGO','Civil society','Private sector','Technical community','Media']),
(2022,[44,15,4,8,21,8],[29,11,32,16,11,1],['Government','IGO','Civil society','Private sector','Technical community','Media']),
(2023,[8,57,3,7,20,5],[16,6,24,37,14,2,1],['Government','IGO','Civil society','Private sector','Technical community','Media','Children']),
(2024,[11,50,4,2,16,1],[48,7,11,25,7,1,1],['Government','IGO','Civil society','Private sector','Technical community','Media','Children']),
(2025,[14,16,5,9,50,6],[27,6,32,19,15,1,1],['Government','IGO','Civil society','Private sector','Technical community','Media','Children'])]:
    reg(year,'combined_reported',src(year),loc(year),dict(zip(['Africa','Asia-Pacific','Eastern Europe','GRULAC','WEOG','IGO'],vr)),note='2024 reported table sums 84%; no normalization' if year==2024 else '')
    st(year,'combined_reported',src(year),loc(year),dict(zip(labels,vs)),note='2024 uses printed table, not chart' if year==2024 else 'Rounded; no normalization')
# Early partial stakeholder distributions reported in prose.
st(2006,'registrations',src(2006),loc(2006),{'Government and parliament':30,'Civil society':29,'Private sector':13},note='Partial figures')
st(2007,'registrations',src(2007),'PDF 77–78',{'Civil society':32,'Government':30,'Private sector':15,'Academic and technical':10},note='Partial figures')
st(2008,'onsite',src(2008),'Fig. 1',{'Civil society':25,'Private sector':25,'Government':23,'Academic and technical':10},note='Partial figures; approximate')
def run(xml=None):
    igf=pd.DataFrame(IGF,columns=['year','venue','africa_pct','basis','quality','source','locator','note'])
    igf['host_africa']=igf.year.isin([2009,2011,2022]).astype(int)
    igf['main_trust_fund_usd']=FUNDS
    igf['fund_source']=FUND_SRC
    igf['fund_note']='Annual total nominal USD; all purposes, not targeted support; 2025 verified from live table; 2006–24 from submitted PDF.'
    igf.to_csv(D/'igf_annual_2006_2025.csv',index=False,float_format='%.8g')
    pd.DataFrame(REGION).sort_values(['year','basis','category']).to_csv(D/'igf_regions_raw.csv',index=False)
    pd.DataFrame(STAKE).sort_values(['year','basis','category']).to_csv(D/'igf_stakeholders_raw.csv',index=False)
    m=pd.read_json(D/'ietf_meetings_primary_extract.json').sort_values('meeting')
    # Location records: virtual meetings' planned host is NOT a physical meeting country.
    m['physical_venue']=~m.scope.eq('online')
    m['venue_africa']=0
    m.loc[~m.physical_venue,'venue_africa']=np.nan
    m['country_breakdown_available_in_extract']=False
    assert list(m.meeting)==list(range(65,125)) and m.groupby('year').size().eq(3).all()
    m.to_csv(D/'ietf_meetings_2006_2025.csv',index=False)
    agg=m.groupby('year').agg(meetings=('meeting','count'),participant_meeting_occurrences=('total','sum'),physical_venues=('physical_venue','sum'),africa_physical_venues=('venue_africa','sum'),onsite_known=('onsite','count'),onsite_partial_sum=('onsite','sum'),online_known=('online','count'),online_partial_sum=('online','sum')).reset_index()
    for col in ['onsite','online']: agg.loc[agg[col+'_known']!=3,col+'_partial_sum']=np.nan
    agg.to_csv(D/'ietf_annual_2006_2025.csv',index=False)
    if xml:
        root=ET.parse(xml).getroot(); ns={'r':root.tag[1:].split('}')[0]}; docs=[]
        for z in root.findall('r:rfc-entry',ns):
            yy=z.findtext('r:date/r:year',namespaces=ns)
            if not yy or not 2006<=int(yy)<=2025: continue
            docs.append(dict(rfc=z.findtext('r:doc-id',namespaces=ns),year=int(yy),month=z.findtext('r:date/r:month',namespaces=ns),stream=z.findtext('r:stream',namespaces=ns) or 'UNKNOWN',author_slots=len(z.findall('r:author',ns)),wg=z.findtext('r:wg_acronym',namespaces=ns),source='https://www.rfc-editor.org/rfc-index.xml'))
        df=pd.DataFrame(docs); assert df.rfc.is_unique
        df.to_csv(D/'rfc_editor_publications_2006_2025.csv',index=False)
        df.groupby(['year','stream']).agg(publications=('rfc','size'),author_slots=('author_slots','sum')).reset_index().to_csv(D/'rfc_editor_annual_by_stream.csv',index=False)
        (D/'rfc_index_provenance.json').write_text(json.dumps({'source':'https://www.rfc-editor.org/rfc-index.xml','retrieved':'2026-12-27','sha256':hashlib.sha256(Path(xml).read_bytes()).hexdigest(),'n_records':len(df),'geographic_attribution':'not present in index; not inferred from names'},indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--rfc-xml',type=Path);run(p.parse_args().rfc_xml)
