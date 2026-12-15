from pathlib import Path
import csv,json,collections
root=Path(__file__).resolve().parent.parent;seo=root/'seo';r=json.loads((seo/'routes.json').read_text()); lex=json.loads((root/'site/assets/lexicon.json').read_text()); words=json.loads((root/'data/words.json').read_text()); rows=list(csv.DictReader((seo/'keyword-map.csv').open())); lookup={x['Keyword'].casefold():x for x in rows};comp=list(csv.DictReader((seo/'competitor-keywords.csv').open())); counts=collections.Counter()
for x in comp:
 k=lookup.get(x['Keyword'].casefold(),{});x['Proposed page']=k.get('Proposed page','');x['Coverage note']=k.get('Coverage note','Backlog: keyword not in primary inventory');counts['mapped' if x['Proposed page'] else 'unmapped']+=1
with (seo/'competitor-keyword-map.csv').open('w',newline='') as f:
 wr=csv.DictWriter(f,fieldnames=list(comp[0]));wr.writeheader();wr.writerows(comp)
(seo/'competitor-coverage.json').write_text(json.dumps(counts,indent=2));summary={'main_pages':sum(v['kind']!='pagination' for v in r.values()),'continuation_pages':sum(v['kind']=='pagination' for v in r.values()),'page_types':dict(collections.Counter(v['kind'] for v in r.values())),'words':len(words),'definitions':len(lex['definitions']),'unique_keyword_records':len(rows),'mapped_including_related_only':sum(bool(x['Proposed page']) for x in rows),'not_mapped':sum(not x['Proposed page'] for x in rows),'redirect_aliases':len(json.loads((seo/'redirect-aliases.json').read_text())),'frequency_data_entries':len(lex.get('frequency',{}))}
(seo/'v4-summary.json').write_text(json.dumps(summary,indent=2));print(summary)
