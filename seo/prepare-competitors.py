import csv, re, json, collections, hashlib, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
source=Path(sys.argv[1]) if len(sys.argv)>1 else root/'seo'/'exports'
rows={}; seen=set(); summary=[]
for p in sorted(source.glob('*.csv')):
 h=hashlib.sha256(p.read_bytes()).hexdigest()
 if h in seen:continue
 seen.add(h); n=0
 for r in csv.DictReader(p.open(encoding='utf-8-sig')):
  n+=1;k=r['Keyword'].strip().lower();v=int(r['Search Volume'] or 0);d=int(r['Keyword Difficulty'] or 100);host=re.sub(r'^https?://','',r['URL']).split('/')[0]
  if k not in rows:rows[k]={'Keyword':k,'Search Volume':v,'Keyword Difficulty':d,'Competitors':set(),'URL':r['URL'],'Timestamp':r['Timestamp']}
  x=rows[k];x['Competitors'].add(host)
  if v>x['Search Volume']:x.update({'Search Volume':v,'Keyword Difficulty':d,'URL':r['URL'],'Timestamp':r['Timestamp']})
 summary.append({'file':p.name,'rows':n})
words=json.loads((root/'data/words.json').read_text()); by=collections.defaultdict(list)
for w in words:by[len(w)].append(w)
patterns=json.loads((root/'data/patterns.json').read_text()); old={(x['n'],x['start'],x['end'],x['contains']) for x in patterns}; candidates=[]
spelled=dict(zip('two three four five six seven eight nine ten eleven twelve'.split(),range(2,13)))
for k,x in rows.items():
 q=re.sub(r'\b('+'|'.join(spelled)+r')\b(?=[ -]+letter)',lambda m:str(spelled[m[0]]),k)
 m=re.fullmatch(r'(?:(\d+)[ -]letter )?words? (?:that )?(starting with|start with|starts with|ending with|end with|ends with|containing|contains|with the letter|with) ([a-z]{1,4})',q)
 if not m or x['Search Volume']<100 or x['Keyword Difficulty']>65:continue
 n=int(m[1] or 0);typ=m[2];v=m[3]; a=v if typ.startswith('start') else '';b=v if typ.startswith('end') else '';c=v if not(a or b) else ''
 key=n,a,b,c
 if key in old or (n==0 and len(v)==1) or n>18:continue
 count=sum(w.startswith(a) and w.endswith(b) and c in w for w in (by[n] if n else words))
 if count<8:continue
 candidates.append((x['Search Volume']/(x['Keyword Difficulty']+10),key,k,count))
new=[]
for _,key,k,count in sorted(candidates,reverse=True):
 if key in old:continue
 old.add(key);n,a,b,c=key;patterns.append(dict(n=n,start=a,end=b,contains=c));new.append({'keyword':k,'matches':count,'volume':rows[k]['Search Volume'],'kd':rows[k]['Keyword Difficulty'],'slug':'-'.join(([f'{n}-letter-words'] if n else ['words'])+([f'starting-with-{a}'] if a else [])+([f'ending-with-{b}'] if b else [])+([f'containing-{c}'] if c else []))})
 if len(new)>=50:break
(root/'data/patterns.json').write_text(json.dumps(patterns,indent=2))
for x in rows.values():x['Competitors']='; '.join(sorted(x['Competitors']))
with (root/'seo/competitor-keywords.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(next(iter(rows.values()))));w.writeheader();w.writerows(sorted(rows.values(),key=lambda r:-r['Search Volume']))
(root/'seo/competitor-expansion.json').write_text(json.dumps({'sources':summary,'raw_rows':sum(x['rows'] for x in summary),'unique_keywords':len(rows),'new_pattern_pages':new,'method':'Exact intent; volume >=100; KD <=65; at least 8 matching spellings; capped at 50 new patterns. Estimates from supplied exports.'},indent=2))
print(len(rows),len(new),sum(x['rows'] for x in summary))
