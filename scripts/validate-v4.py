from pathlib import Path
import json,re,collections,csv,sys
from html import unescape
root=Path(__file__).resolve().parent.parent;site=root/'site'; routes=json.loads((root/'seo/routes.json').read_text()); paths={'/'+str(p.relative_to(site)) for p in site.rglob('*') if p.is_file()}; aliases=json.loads((root/'seo/redirect-aliases.json').read_text()); titles=collections.Counter();desc=collections.Counter();errors=[];edges=set()
for slug,v in routes.items():
 p=site/slug/'index.html';h=p.read_text(); titles[re.search(r'<title>(.*?)</title>',h)[1]]+=1;desc[re.search(r'<meta name="description" content="([^"]*)"',h)[1]]+=1
 if len(re.findall(r'<h1(?:\s|>)',h))!=1:errors.append([slug,'H1'])
 if '\u2014' in h:errors.append([slug,'em dash'])
 for x in set(re.findall(r'(?:href|src)="(/[^"?#]*)"',h)):
  x=unescape(x)
  if x.startswith('//'):continue
  file=x+'index.html' if x.endswith('/') else x
  if file not in paths and x.strip('/') not in aliases:errors.append([slug,'broken',x])
 if v['kind']=='pagination' and 'noindex, follow' not in h:errors.append([slug,'indexable pagination'])
 if v['kind']=='word-list' and 'data-fixed-length=' not in h:errors.append([slug,'missing length lock metadata'])
report={'pages':len(routes),'main':sum(x['kind']!='pagination' for x in routes.values()),'continuations':sum(x['kind']=='pagination' for x in routes.values()),'duplicates_titles':sum(v-1 for v in titles.values()),'duplicates_descriptions':sum(v-1 for v in desc.values()),'errors':errors,'redirect_aliases':len(aliases)}
(root/'seo/v4-static-report.json').write_text(json.dumps(report,indent=2));print(json.dumps(report)[:3000]);assert not errors and not report['duplicates_titles'] and not report['duplicates_descriptions']
