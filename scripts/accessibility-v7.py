from pathlib import Path
from lxml import html
import json,collections
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent.parent;site=root/'site';routes=json.loads((root/'seo/routes.json').read_text());errors=[];checked=0
for s,v in routes.items():
 d=html.fromstring((site/s/'index.html').read_bytes());checked+=1
 ids=[x.get('id') for x in d.xpath('//*[@id]')]; counts=collections.Counter(ids)
 if any(n>1 for n in counts.values()):errors.append([s,'duplicate IDs'])
 if not d.xpath('/html[@lang="en"]') or not d.xpath('//main[@id="main"]') or not d.xpath('//a[@href="#main"]'):errors.append([s,'missing language/main/skip'])
 for control in d.xpath('//input[not(@type="hidden")]|//select|//textarea'):
  if not (control.get('aria-label') or control.get('aria-labelledby') or control.xpath('ancestor::label') or (control.get('id') and d.xpath('//label[@for=$i]',i=control.get('id')))):errors.append([s,'unlabelled control',control.get('id')])
 for b in d.xpath('//button'):
  if not (b.text_content().strip() or b.get('aria-label') or b.get('aria-labelledby')):errors.append([s,'unlabelled button'])
report={'static_pages_checked':checked,'static_errors':errors,'mobile_layout_checks':[],'keyboard_checks':[],'limitations':'Static label, ID, landmarks and sample browser layout/focus checks only; not full WCAG audit, screen reader or live testing.'}
css=(site/'assets/styles.css').read_text()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);page=b.new_page(viewport={'width':320,'height':740},is_mobile=True,device_scale_factor=1);page.route('**/*',lambda r:r.abort())
 for s in ['', 'word-finder','wordle-solver','9-letter-word-solver','5-letter-words-without-vowels','words-with-repeated-letters','9-letter-words-starting-with-s','9-letter-words/page/2','blog/nine-letter-words-vocabulary','site-index']:
  h=(site/s/'index.html').read_text().replace('<link rel="stylesheet" href="/assets/styles.css">','<style>'+css+'</style>').replace('<script type="module" src="/assets/app.mjs"></script>','');page.set_content(h,wait_until='domcontentloaded',timeout=3000);width=page.evaluate('document.documentElement.scrollWidth');report['mobile_layout_checks'].append({'path':s or '/','width':width,'pass':width<=321})
  if s=='word-finder':
   page.keyboard.press('Tab'); focused=page.evaluate('document.activeElement.className');report['keyboard_checks'].append({'check':'first tab skip link','pass':focused=='skip'});page.keyboard.press('Enter');report['keyboard_checks'].append({'check':'skip moves focus to main','pass':page.evaluate('document.activeElement.id')=='main'})
 b.close()
(root/'seo/v7-accessibility-report.json').write_text(json.dumps(report,indent=2));print(json.dumps(report))
