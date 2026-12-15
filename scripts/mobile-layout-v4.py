"""Local static responsive layout checks with actual CSS. No external site access."""
from pathlib import Path
import json,re,sys
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent.parent;site=root/'site';routes=json.loads((root/'seo/routes.json').read_text());css=(site/'assets/styles.css').read_text();targets=[s for s,v in routes.items() if v['kind'] in ('tool','home','hub')];lists=[s for s,v in routes.items() if v['kind']=='word-list'];targets+=list(dict.fromkeys([*lists[::40],*sorted(lists,key=lambda s:(site/s/'index.html').stat().st_size,reverse=True)[:8],*[s for s in routes if routes[s]['kind']=='pagination'][::200]]));report={'widths':[320,390],'checks':0,'overflows':[],'routes':targets}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);page=b.new_page(viewport={'width':320,'height':740});page.set_content('<meta name="viewport" content="width=device-width,initial-scale=1"><style>'+css+'</style><body></body>',wait_until='domcontentloaded')
 for w in report['widths']:
  page.set_viewport_size({'width':w,'height':740})
  for slug in targets:
   html=(site/slug/'index.html').read_text();body=html.split('<body>',1)[1].split('</body>',1)[0];r=page.evaluate('(body)=>{document.body.innerHTML=body;return {width:document.documentElement.scrollWidth,viewport:window.innerWidth}}',body);report['checks']+=1
   if r['width']>r['viewport']+1:report['overflows'].append({'path':slug,'width':w,'actual':r['width']})
 b.close()
(root/'seo/v4-mobile-report.json').write_text(json.dumps(report,indent=2));print('mobile',report['checks'],'overflows',report['overflows'][:10],flush=True)
