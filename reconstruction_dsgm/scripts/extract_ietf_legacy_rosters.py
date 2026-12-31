"""Extract only aggregate country counts from an official historical roster.
Local HTML is temporary and is not included in the release."""
from pathlib import Path
from collections import Counter
from lxml import html
import hashlib, json, argparse
def extract(path, n):
    b=path.read_bytes()
    doc=html.fromstring(b)
    tables=[]
    for table in doc.xpath('//table'):
        rows=table.xpath('.//tr')
        if not rows: continue
        header=[c.text_content().strip() for c in rows[0].xpath('./td|./th')]
        if len(header)==4 and '3166' in header[-1]:
            tables.append((header,rows[1:]))
    if len(tables)!=1: raise ValueError(f'{n}: no unique roster table')
    header,trs=tables[0]; counts=Counter(); ignored_empty=0; invalid=0
    for tr in trs:
        cells=tr.xpath('./td|./th')
        if not cells: ignored_empty+=1;continue
        if len(cells)!=4: raise ValueError(f'{n}: unexpected row structure')
        code=cells[-1].text_content().strip().upper()
        if not (len(code)==2 and code.isascii() and code.isalpha()): invalid+=1;code='UNKNOWN'
        counts[code+'|unspecified']+=1
    return dict(n=n,url=f'https://www.ietf.org/proceedings/{n}/attendee.html',sha256=hashlib.sha256(b).hexdigest(),header=' | '.join(header),rows=sum(counts.values()),counts=dict(counts),totals={},types={'unspecified':sum(counts.values())},ignored_empty_rows=ignored_empty,invalid_country_rows=invalid,method='HTML table parsed by lxml; no personal records retained')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('directory',type=Path);p.add_argument('--out',type=Path,default=Path(__file__).resolve().parents[1]/'data'/'ietf_roster_legacy_primary_extract.json');a=p.parse_args()
    records=[extract(a.directory/f'ietf_{n}_roster.html',n) for n in range(79,97)]
    a.out.write_text(json.dumps(records,indent=2))
