from pathlib import Path
from html.parser import HTMLParser
import re, json, collections, threading, functools, http.server, sys
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent.parent; site=root/'site'; (root/'qa').mkdir(exist_ok=True); issues=[]; titles=collections.Counter(); descriptions=collections.Counter(); count=0
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.h1=0;self.ids=[];self.meta='';self.t=False;self.title=''
 def handle_starttag(self,t,a):
  a=dict(a)
  if t=='h1':self.h1+=1
  if t=='title':self.t=True
  if 'id' in a:self.ids.append(a['id'])
  if t in ('a','link','script'):
   v=a.get('href') or a.get('src') or ''
   if v.startswith('/') and not v.startswith('//'):self.links.append(v)
  if t=='meta' and a.get('name')=='description':self.meta=a.get('content','')
 def handle_data(self,d):
  if self.t:self.title+=d
 def handle_endtag(self,t):
  if t=='title':self.t=False
for p in site.rglob('index.html'):
 count+=1;s=p.read_text();q=Parser();q.feed(s);titles[q.title]+=1;descriptions[q.meta]+=1
 if q.h1!=1:issues.append(f'{p} has {q.h1} H1s')
 if len(q.ids)!=len(set(q.ids)):issues.append(f'{p} duplicate id')
 if '—' in s:issues.append(f'{p} em dash')
 for v in q.links:
  file=site/v.strip('/'); file=file/'index.html' if v.endswith('/') else file
  if not file.exists():issues.append(f'{p.relative_to(site)} broken {v}')
 if not q.meta or not q.title:issues.append(f'{p} missing meta')
print('HTML',count,'duplicate titles',sum(n-1 for n in titles.values() if n>1),'duplicate descriptions',sum(n-1 for n in descriptions.values() if n>1),'issues',len(issues));print('\n'.join(issues[:15])); assert not issues; assert max(titles.values())==1 and max(descriptions.values())==1
url='https://wordnest.test'; tests=[]; errors=[]
def load(page,route):
 from urllib.parse import urlsplit
 target=site/urlsplit(route).path.strip('/')/'index.html'
 data=target.read_text();css=(site/'assets/styles.css').read_text();engine=(site/'assets/engine.mjs').read_text().replace('export ','');app=(site/'assets/app.mjs').read_text().split('\n',1)[1]
 words={str(i):json.loads((site/f'assets/words/{i}.json').read_text()) for i in range(2,19)};lex=(site/'assets/lexicon.json').read_text()
 data=data.replace('<link rel="stylesheet" href="/assets/styles.css">','<style>'+css+'</style>').replace('<script type="module" src="/assets/app.mjs"></script>','')
 page.set_content(data,wait_until='domcontentloaded');page.evaluate('({route,words,lex}) => { const location=new URL(route);const fetch=async path=>({ok:true,json:async()=>path.endsWith("lexicon.json")?lex:words[path.split("/").pop().split(".")[0]]});'+engine+'\n'+app+'\n }',{'route':route,'words':words,'lex':json.loads(lex)})
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']); page=browser.new_page(viewport={'width':1440,'height':1000});page.set_default_timeout(6000);page.on('pageerror',lambda err:errors.append(str(err)))
 load(page,url);assert page.locator('#length').is_visible();page.screenshot(path=str(root/'qa'/'wordnest-home-preview.png'));page.fill('#rack','listen');page.get_by_role('button',name='Search words').click();page.wait_for_selector('#finder-results:not([hidden])');assert page.locator('#finder-results [data-word-list]').inner_text().lower().find('silent')>=0;tests.append('Homepage search returns anagrams and shorter words')
 load(page,url+'/anagram-solver/');page.fill('#rack','listen');page.get_by_role('button',name='Search words').click();page.wait_for_selector('#finder-results:not([hidden])');assert 'silent' in page.locator('#finder-results [data-word-list]').inner_text();assert all(len(t)==6 for t in page.locator('#finder-results [data-word-list] .word-info > :first-child').all_text_contents());tests.append('Exact anagram search')
 load(page,url+'/wordle-solver/');cells=page.locator('.board-cell');buttons=page.locator('.color-btn');
 for i,ch in enumerate('allee'):cells.nth(i).fill(ch)
 page.get_by_role('button',name='Find possible words').click();assert 'Mark every letter' in page.locator('[data-status]').inner_text();tests.append('Unset Wordle feedback rejected')
 for i,n in enumerate([3,2,1,1,3]):
  for _ in range(n):buttons.nth(i).click()
 page.get_by_role('button',name='Find possible words').click();page.wait_for_selector('#wordle-results:not([hidden])');assert 'apple' in page.locator('#wordle-results [data-word-list]').inner_text();tests.append('Wordle board exact duplicate feedback')
 page.screenshot(path=str(root/'qa'/'wordnest-wordle-preview.png'))
 load(page,url+'/9-letter-word-solver/');page.fill('#rack','adventure');page.fill('#include','e');page.select_option('#length','9');page.get_by_role('button',name='Search words').click();page.wait_for_selector('#finder-results:not([hidden])');assert 'adventure' in page.locator('#finder-results [data-word-list]').inner_text();assert all(len(x)==9 for x in page.locator('#finder-results [data-word-list] .word-info > :first-child').all_text_contents());tests.append('Nine-letter solver')
 load(page,url+'/word-score-calculator/');page.fill('#rack','quiz');page.get_by_role('button',name='Calculate').click();assert '22' in page.locator('[data-status]').inner_text();tests.append('Score calculator')
 load(page,url+'/word-checker/');page.fill('#rack','apple');page.get_by_role('button',name='Check word').click();page.wait_for_selector('#finder-results:not([hidden])');assert 'is in our general' in page.locator('[data-status]').inner_text();tests.append('Word checker')
 load(page,url+'/9-letter-words/');page.get_by_role('button',name='Load and sort full list').click();page.wait_for_selector('#all-list-results:not([hidden])');assert f'{len(json.loads((site/"assets/words/9.json").read_text())):,}' in page.locator('#all-list-results [data-count]').inner_text();page.locator('#all-list-results [data-next]').click();assert '101 to 200' in page.locator('#all-list-results [data-page]').inner_text();tests.append('Full word list and pagination')
 load(page,url+'/random-word-generator/');page.select_option('#length','5');page.get_by_role('button',name='Generate').click();page.wait_for_selector('#finder-results:not([hidden])');assert len(page.locator('#finder-results [data-word-list] .word-info > :first-child').all_text_contents())==10;tests.append('Random generator')
 mobile=browser.new_page(viewport={'width':390,'height':844},is_mobile=True,device_scale_factor=1);mobile.on('pageerror',lambda err:errors.append(str(err)))
 for route in ['','wordle-solver/','9-letter-word-solver/','9-letter-words/','blog/','word-lists/']:
  load(mobile,url+'/'+route);assert mobile.evaluate('document.documentElement.scrollWidth <= window.innerWidth+1'),route
  if not route:mobile.screenshot(path=str(root/'qa'/'wordnest-mobile-preview.png'))
 tests.append('390px mobile layout on six key pages')
 load(page,url+'/5-letter-words-without-vowels/');page.get_by_role('button',name='Search words').click();page.wait_for_selector('#finder-results:not([hidden])');assert all(len(x)==5 and not re.search('[aeiou]',x) for x in page.locator('#finder-results [data-word-list] .word-info > :first-child').all_text_contents());tests.append('Special filter no vowels')
 load(page,url);page.get_by_role('button',name='Search words').click();assert 'at least one filter' in page.locator('[data-status]').inner_text();page.fill('#rack','123');page.get_by_role('button',name='Search words').click();assert 'letters only' in page.locator('[data-status]').inner_text();tests.append('Empty and invalid input validation')
 load(page,url+'/?rack=listen&exact=on');page.wait_for_selector('#finder-results:not([hidden])');assert 'silent' in page.locator('#finder-results [data-word-list]').inner_text();page.fill('[data-result-filter]','silent');assert '1 matching' in page.locator('[data-count]').inner_text();tests.append('Shared URL restores search and result filter')
 load(page,url+'/wordle-solver/');page.select_option('[data-size]','6');page.fill('[data-quick]','listen');page.click('[data-quick-add]');assert ''.join(page.locator('.board-cell').evaluate_all('(els)=>els.map(x=>x.value)'))=='LISTEN';tests.append('Six-letter quick entry')
 load(page,url+'/words-with-friends-helper/');page.fill('#rack','cat');page.get_by_role('button',name='Search words').click();page.wait_for_selector('#finder-results:not([hidden])');assert '6 pt' in page.locator('#finder-results [data-word-list]').inner_text();tests.append('Words With Friends scoring')
 browser.close()
assert not errors,errors
(root/'seo/qa-report.json').write_text(json.dumps({'html_pages':count,'duplicate_titles':sum(n-1 for n in titles.values() if n>1),'duplicate_descriptions':sum(n-1 for n in descriptions.values() if n>1),'broken_internal_links':0,'browser_errors':errors,'browser_tests':tests,'browser_mode':'Chromium local HTML render with actual built CSS and JS; fetch and page URL mocked because environment blocks browser network navigation. Not a live Netlify test.'},indent=2));print('Browser:',tests,'errors',errors)
