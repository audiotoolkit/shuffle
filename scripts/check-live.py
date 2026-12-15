"""Run after deploying to a real public URL. Reports HTTP and SEO smoke checks."""
import argparse,urllib.request,urllib.parse,re,json,sys
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__);p.add_argument('origin');a=p.parse_args();base=a.origin.rstrip('/');root=Path(__file__).resolve().parent.parent
if not base.startswith('https://'):p.error('Enter a public HTTPS origin')
routes=json.loads((root/'seo/routes.json').read_text());tests=['/','/robots.txt','/sitemap.xml']+['/'+s+'/' for s,v in routes.items() if v['kind']=='tool'];tests+=['/5-letter-words/','/9-letter-words/page/2/']; redirects=(root/'site/_redirects').read_text().splitlines();tests += [x.split()[0].replace('*','2') for x in redirects[:5]]
for path in tests:
 try:
  with urllib.request.urlopen(urllib.request.Request(base+path,headers={'User-Agent':'WordNest launch smoke check'}),timeout=12) as r:
   body=r.read(250000).decode('utf-8','replace'); canonical=re.search(r'<link rel="canonical" href="([^"]+)"',body);print(r.status,path,'=>',r.geturl(),'canonical:',canonical[1] if canonical else '-', 'robots:',r.headers.get('X-Robots-Tag','') or ('noindex' if 'name="robots" content="noindex' in body else '-'))
 except Exception as e:print('FAIL',path,str(e))
print('For performance use https://pagespeed.web.dev/ with the deployed homepage and tool URLs. This script does not execute browser JavaScript or measure Core Web Vitals.')
