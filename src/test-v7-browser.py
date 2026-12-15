"""Regression against locally built assets through intercepted HTTP requests (no live hosting)."""
from pathlib import Path
from urllib.parse import urlsplit
import json,mimetypes,sys,collections,re
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent.parent; site=root/'site'; origin='https://wordnest.test'; report={'mode':'Chromium local HTML and actual built JS evaluated with mocked fetch and URL; not live Netlify','passed':[],'failed':[],'mobile_checked':0,'mobile_overflow':[],'page_errors':[]}
def respond(route):
 path=urlsplit(route.request.url).path; f=site/path.lstrip('/'); f=f/'index.html' if f.is_dir() or path.endswith('/') else f
 if not f.is_file():route.fulfill(status=404,body='Not found');return
 typ='text/javascript' if f.suffix=='.mjs' else mimetypes.guess_type(f.name)[0] or 'application/octet-stream';route.fulfill(path=str(f),content_type=typ)
def run(name,fn):
 try:fn();report['passed'].append(name);print('PASS',name,flush=True)
 except Exception as e:report['failed'].append({'test':name,'error':str(e)});print('FAIL',name,str(e)[:500],flush=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);c=b.new_context(viewport={'width':1280,'height':900});c.route(origin+'/**',respond);page=c.new_page();page.set_default_timeout(5000);page.on('pageerror',lambda e:report['page_errors'].append(str(e)))
 def go(slug=''):
  page.evaluate('document.open();document.close()')
  path=urlsplit(origin+'/'+slug).path; h=(site/path.strip('/')/'index.html').read_text();css=(site/'assets/styles.css').read_text();engine=(site/'assets/engine.mjs').read_text().replace('export ','');app=(site/'assets/app.mjs').read_text().split('\n',1)[1];h=h.replace('<link rel="stylesheet" href="/assets/styles.css">','<style>'+css+'</style>').replace('<script type="module" src="/assets/app.mjs"></script>','');page.set_content(h,wait_until='domcontentloaded'); words={str(i):json.loads((site/f'assets/words/{i}.json').read_text()) for i in range(2,19)};lex=json.loads((site/'assets/lexicon.json').read_text());page.evaluate('({url,words,lex})=>{const location=new URL(url);const fetch=async path=>({ok:true,json:async()=>path.endsWith("lexicon.json")?lex:words[path.split("/").pop().split(".")[0]]});'+engine+'\n'+app+'\n}',{'url':origin+'/'+slug,'words':words,'lex':lex})
 def click_search():page.get_by_role('button',name='Search words',exact=True).click()
 def results():page.locator('#finder-results:not([hidden])').wait_for();return page.locator('#finder-results .word-info > :first-child').all_text_contents()
 def five():
  go('5-letter-word-finder/?length=4&rack=apples'); assert page.locator('#length').input_value()=='5'; w=results();assert w and all(len(x)==5 for x in w) and 'apple' in w
 def spaces():
  go('word-unscrambler/');page.fill('#rack','T A B L E');click_search();assert 'table' in results();assert page.locator('[data-status]').inner_text()=='Results ready.';page.fill('#rack','a p l e ?');click_search();assert 'apple' in results()
 def required():
  go('word-unscrambler/');page.fill('#start','a');click_search();assert 'at least one letter' in page.locator('[data-status]').inner_text();assert page.locator('#finder-results').is_hidden()
 def list_fixed():
  go('9-letter-words/?length=5&start=a');assert page.locator('#length').input_value()=='9';assert all(len(x)==9 for x in results())
 def nine():
  go('9-letter-word-solver/');page.fill('#rack','adventure');page.select_option('#length','9');click_search();assert 'adventure' in results();assert all(len(x)==9 for x in results());page.select_option('#length','4');click_search();assert 'vent' in results();assert all(len(x)==4 for x in results())
 def anagram():
  go('anagram-solver/');page.fill('#rack','l i s t e n');click_search();w=results();assert 'silent' in w and all(len(x)==6 for x in w)
 def wordle():
  go('wordle-solver/'); cells=page.locator('.board-cell');buttons=page.locator('.color-btn');
  for i,ch in enumerate('allee'):cells.nth(i).fill(ch)
  page.click('[data-solve]');assert 'Mark every' in page.locator('[data-status]').inner_text()
  for i,n in enumerate([3,2,1,1,3]):
   for _ in range(n):buttons.nth(i).click()
  page.click('[data-solve]');page.locator('#wordle-results:not([hidden])').wait_for();assert 'apple' in page.locator('#wordle-results .word-info > :first-child').all_text_contents();assert not page.locator('[data-suggestion]').is_hidden()
  buttons.nth(0).click();assert page.locator('#wordle-results').is_hidden() and page.locator('[data-suggestion]').is_hidden();cells.nth(0).fill('s');assert buttons.nth(0).get_attribute('data-color')=='n';page.click('[data-solve]');assert page.locator('#wordle-results').is_hidden();page.select_option('[data-size]','6');assert page.locator('.board-cell').count()==6 and page.locator('#wordle-results').is_hidden()
 def friends():
  go('words-with-friends-helper/');page.fill('#rack','cat');click_search();results();assert '6 pt' in page.locator('#finder-results [data-word-list]').inner_text()
 def checker():
  go('word-checker/');page.fill('#rack','apple');page.get_by_role('button',name='Check word').click();assert 'apple' in results();assert 'is in our general' in page.locator('[data-status]').inner_text()
 def score():
  go('word-score-calculator/');page.fill('#rack','quiz');page.get_by_role('button',name='Calculate').click();assert '22' in page.locator('[data-status]').inner_text()
 def full_list():
  go('9-letter-words/');page.click('[data-show-all]');page.locator('#all-list-results:not([hidden])').wait_for();page.locator('#all-list-results [data-next]').click();assert '101 to 200' in page.locator('#all-list-results [data-page]').inner_text()
 def random():
  go('random-word-generator/');page.select_option('#length','5');page.get_by_role('button',name='Generate').click();w=results();assert len(w)==10 and all(len(x)==5 for x in w)
 def pattern(slug):
  go(slug+'/');page.fill('#pattern','a??le');click_search();w=results();assert 'apple' in w and all(len(x)==5 and x.startswith('a') and x.endswith('le') for x in w)
 def racktool(slug):
  go(slug+'/');page.fill('#rack','listen');click_search();assert 'silent' in results()
 def list_lock():
  go('9-letter-words-starting-with-s/?start=a&length=5');assert page.locator('#start').input_value()=='s';assert page.locator('#start').get_attribute('readonly') is not None;click_search();w=results();assert w and all(len(x)==9 and x.startswith('s') for x in w)
 def six():
  go('6-letter-word-finder/?length=5&rack=listen');w=results();assert 'silent' in w and all(len(x)==6 for x in w)
 def board_share_remove():
  import urllib.parse
  val=urllib.parse.quote(json.dumps({'size':5,'rows':[{'guess':'allee','colors':'gybbg'},{'guess':'crane','colors':'bbgby'}]}))
  go('wordle-solver/?board='+val);assert page.locator('.board-row').count()==2;assert page.locator('.board-cell').first.input_value()=='A';assert page.locator('.color-btn').first.get_attribute('data-color')=='g';page.locator('.delete-guess').nth(1).click();assert page.locator('.board-row').count()==1;page.click('[data-solve]');page.locator('#wordle-results:not([hidden])').wait_for();assert 'apple' in page.locator('#wordle-results .word-info > :first-child').all_text_contents();page.locator('.delete-guess').first.click();assert page.locator('.board-row').count()==1 and page.locator('.board-cell').first.input_value()==''
 def pruned_filter():
  go('word-finder/?length=10&contains=an'); assert page.locator('#length').input_value()=='10';assert page.locator('#contains').input_value()=='an';w=results();assert w and all(len(x)==10 and 'an' in x for x in w)
 run('Pruned list equivalent prefilled search',pruned_filter)
 for name,fn in [('List spelling locked despite URL',list_lock),('Six letter finder',six),('Wordle board share restore and row deletion',board_share_remove),('Fixed five-letter query override',five),('Spaces and blank tiles',spaces),('Unscrambler requires real letters',required),('Fixed word list length',list_fixed),('Nine-letter solver explicit length',nine),('Exact anagram spaced rack',anagram),('Wordle repeated letters, unset, stale results and reset',wordle),('Words With Friends score',friends),('Word checker',checker),('Score calculator',score),('Static list pagination and JS full list',full_list),('Random generator',random),('Crossword pattern',lambda:pattern('crossword-solver')),('Word pattern finder',lambda:pattern('word-pattern-finder')),('Word maker',lambda:racktool('word-maker')),('Scrabble finder',lambda:racktool('scrabble-word-finder')),('Jumble solver',lambda:racktool('jumble-solver')),('General word finder',lambda:racktool('word-finder'))]:run(name,fn)
 # Render all main word-list layouts at narrow 320px, using actual CSS. No JS needed for static markup.
 mobile=b.new_page(viewport={'width':320,'height':740},is_mobile=True,device_scale_factor=1);mobile.set_default_timeout(4000);css=(site/'assets/styles.css').read_text();routes=json.loads((root/'seo/routes.json').read_text());targets=[s for s,v in routes.items() if v['kind'] in ('word-list','tool','home','hub','information','article','pagination')];
 if '--sample' in sys.argv:targets=[s for s in targets if routes[s]['kind']!='word-list']+[s for s in targets if routes[s]['kind']=='word-list'][::15]
 def mobile_check():
  for j,slug in enumerate(targets):
   f=site/slug/'index.html';h=f.read_text().replace('<link rel="stylesheet" href="/assets/styles.css">','<style>'+css+'</style>').replace('<script type="module" src="/assets/app.mjs"></script>','');mobile.set_content(h,wait_until='domcontentloaded');w=mobile.evaluate('({w:document.documentElement.scrollWidth,v:window.innerWidth})');report['mobile_checked']+=1
   if w['w']>321:report['mobile_overflow'].append({'slug':slug,'width':w['w'],'viewport':w['v']})
   if j%100==0:print('mobile checked',j+1,flush=True)
  assert not report['mobile_overflow'],report['mobile_overflow'][:8]
 run('320px static mobile page layouts',mobile_check)
 b.close()
(root/'seo/v7-browser-report.json').write_text(json.dumps(report,indent=2));print('FINAL',len(report['passed']),len(report['failed']),report['mobile_checked'],len(report['mobile_overflow']),len(report['page_errors']),flush=True)
