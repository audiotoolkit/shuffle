import csv,json,re,collections
from pathlib import Path
from urllib.parse import urlsplit
root=Path(__file__).resolve().parent; routes=json.loads((root/'routes.json').read_text()); aliases=json.loads((root/'redirect-aliases.json').read_text()) if (root/'redirect-aliases.json').exists() else {}; spelled={'two':'2','three':'3','four':'4','five':'5','six':'6','seven':'7','eight':'8','nine':'9','ten':'10','eleven':'11','twelve':'12'}
def pattern(n,a,b,c):return '-'.join(([f'{n}-letter-words'] if n else ['words'])+([f'starting-with-{a}'] if a else [])+([f'ending-with-{b}'] if b else [])+([f'containing-{c}'] if c else []))
def normalize(k):
 q=k.lower().strip();q=re.sub(r'\s+',' ',q);q=re.sub(r'\b('+'|'.join(spelled)+r')\b(?=[ -]+(?:letters?|alphabet))',lambda m:spelled[m[0]],q);q=re.sub(r'\b(?:finishes?|finishing) (?:with|in)\s+', 'ending with ',q);q=re.sub(r'\b(?:with the letter|with letter|with the) ([a-z])\b',r'with \1',q);q=re.sub(r'\b(?:starting|ending) with (?:the letter|letter|one) ',lambda m:m[0].split()[0]+' with ',q);q=re.sub(r'\b('+'|'.join(spelled)+r')\b(?=[ -]+letter)',lambda m:spelled[m[0]],q);q=re.sub(r'(\d+)[ -]+letter(?:s)?\b',r'\1 letter',q);q=re.sub(r'\b(?:that |which )?(?:begins?|beginning|starts?|starting) (?:with|in)\s+(?:an?\s+)?','starting with ',q);q=re.sub(r'\b(?:that |which )?(?:ends?|ending) (?:with|in)\s+(?:an?\s+)?','ending with ',q);q=re.sub(r'\b(?:that |which )?(?:contains?|containing)\s+','containing ',q);return q

def direct(k):
 q=normalize(k)
 if re.search(r'\b(today|todays|today.s|yesterday|tomorrow|daily|archive|challenge|challenges|connections|strands|quordle|contexto)\b',q):return '', 'Excluded: daily/game intent'
 # Direct, unambiguous additional query variants. Avoid competitor brands and daily answers.
 m=re.fullmatch(r'words? (?:that (?:have|are) |with )?(\d+) letter(?: long)?',q)
 if m:return pattern(int(m[1]),'','',''),'Word list: length variation'
 m=re.fullmatch(r'(?:(\d+) letter )?words? (?:that )?(?:start|starts|begin|begins|starting|beginning) (?:with |in |on |from |w )?(?:the letter |letter |the )?([a-z]{1,4})',q)
 if m:return pattern(int(m[1] or 0),m[2],'',''),'Word list: prefix variation'
 m=re.fullmatch(r'(?:(\d+) letter )?words? (?:that )?(?:end|ends|ending|finish|finishes) (?:with |in |w )?(?:the letter |letter |the |one )?([a-z]{1,4})',q)
 if m:return pattern(int(m[1] or 0),'',m[2],''),'Word list: suffix variation'
 m=re.fullmatch(r'([a-z]) (?:start|starting|beginning) words?',q)
 if m:return pattern(0,m[1],'',''),'Word list: prefix variation'
 m=re.fullmatch(r'([a-z]) (?:end|ending) words?',q)
 if m:return pattern(0,'',m[1],''),'Word list: suffix variation'
 m=re.fullmatch(r'words? with ([a-z]) (?:in|at) the (beginning|end)',q)
 if m:return pattern(0,m[1] if m[2]=='beginning' else '',m[1] if m[2]=='end' else '',''),'Word list: position variation'
 m=re.fullmatch(r'(\d+) letter ([a-z]) words?',q)
 if m:return pattern(int(m[1]),m[2],'',''),'Word list: initial letter intent'
 m=re.fullmatch(r'(?:words? (?:of |with )?)?(\d+) letters?(?: words?)?',q)
 if m:return pattern(int(m[1]),'','',''),'Word list'
 m=re.fullmatch(r'(?:(\d+) letter )?words? (starting with|ending with|containing) ([a-z]{1,4})(?: (?:and )?(starting with|ending with|containing) ([a-z]{1,4}))?',q)
 if m:
  n,t,v,t2,v2=m.groups();d={t:v};d.update({t2:v2} if t2 else {});return pattern(int(n or 0),d.get('starting with',''),d.get('ending with',''),d.get('containing','')),'Word list'
 if re.search(r'\b(?:words? from 9 letters?|9 letter words? (?:with|from|using) (?:these )?letters|9 letter word solver)\b',q):return '9-letter-word-solver','Tool'
 if re.search(r'\b5 letter words? (?:using|from|with) (?:these |the )?letters\b',q):return '5-letter-word-finder','Tool'
 if q in ('five letter words','5 letter words','5 letter word'):return '5-letter-words','Word list'
 return None

def match(k,u):
 d=direct(k)
 if d:
  slug,note=d;slug=aliases.get(slug,slug);return (slug,note) if slug in routes else ('','Backlog: pattern not built')
 k=normalize(k); q=re.sub(r'\b('+'|'.join(spelled)+r')\b(?=\s+letter)',lambda m:spelled[m.group()],k); path=urlsplit(u).path.strip('/');
 if re.search(r'\b(today|todays|today.s|yesterday|daily answer|past wordle|nyt answer)\b',q) and re.search(r'wordle|connections|strands|contexto|spelling bee|crossword|quordle|jumble',q):return '', 'Backlog: live or archive answer intent; no reliable licensed feed'
 if 'connections' in q or 'word grouping' in q:return '', 'Out of scope: grouping games'
 if 'strands' in q:return '', 'Out of scope: grid games'
 if 'contexto' in q:return '', 'Out of scope: semantic games'
 if 'spelling bee' in q:return '', 'Out of scope: hive games'
 if 'quordle' in q or 'crossplay' in q or '4 pics' in q or '4pics' in q or 'word cookies' in q or 'word chums' in q or 'wordfeud' in q or 'word connect' in q:return '', 'Backlog: specialized game intent'
 if re.fullmatch(r'(?:wordsolver|word find|find a word|solve (?:a|this) word|electronic word finder|word finder word)',q):return 'word-finder','Tool: query variation'
 if re.fullmatch(r'(?:letters to words|words (?:with|using|given|from|having) (?:these |the |specific |certain |following )?letters|(?:make|create|form|find) (?:a |the )?words? (?:from|with|using) (?:these |the |given |following )?letters|word (?:generator|creator) (?:from )?letters)',q):return 'word-maker','Tool: rack search variation'
 if re.fullmatch(r'(?:worlde|worldle|woordle|wirdle) (?:solver|helper|help)',q):return 'wordle-solver','Tool: spelling variation'
 if re.fullmatch(r'(?:find a word missing letters|missing letters solver(?: free)?)',q):return 'word-pattern-finder','Tool: position search'
 if q=='5 letter words without vowels':return '5-letter-words-without-vowels','Word list'
 if 'wordle' in q:
  return 'wordle-solver','Tool' if re.search('solver|helper|help|finder|hint|guess',q) else 'Related tool only: branded game intent'
 if 'word wheel' in q or 'target puzzle' in q:return ('9-letter-word-solver','Related solver only') if re.search(r'solv|answer|helper',q) else ('','Out of scope: playable games')
 if re.search(r'\b9[ -]letter\b',q) and re.search(r'puzzle|game|challenge',q):return ('9-letter-word-solver','Tool') if 'solv' in q or 'answer' in q else ('','Out of scope: playable game intent')
 if re.search(r'\b9[ -]letter\b',q) and re.search(r'solv|finder|unscrambl|with letters|from.*letters|find ',q):return '9-letter-word-solver','Tool'
 if 'anagram' in q:return 'anagram-solver','Tool'
 if 'jumble' in q:return 'jumble-solver','Tool'
 if 'crossword' in q:return 'crossword-solver','Related pattern tool only: no clue meaning database'
 if 'words with friends' in q:return 'words-with-friends-helper','Tool: general word list, not official game dictionary'
 if 'scrabble' in q:
  if 'score' in q or 'point' in q:return 'word-score-calculator','Tool'
  if 'dictionary' in q or 'valid' in q or 'checker' in q:return 'word-checker','Related checker only: not official game dictionary'
  return 'scrabble-word-finder','Tool: general word list, not official game dictionary'
 if 'random word' in q:return 'random-word-generator','Tool'
 if 'word pattern' in q:return 'word-pattern-finder','Tool'
 if 'word maker' in q or 'words from letters' in q or 'words can i make' in q:return 'word-maker','Tool'
 if 'unscrambl' in q or 'descrambl' in q or 'scrambl' in q:return 'word-unscrambler','Tool'
 if 'word checker' in q:return 'word-checker','Tool'
 if re.search(r'\b6[ -]letter\b',q) and re.search('finder|solver',q):return '6-letter-word-finder','Tool'
 if re.search(r'\b5[ -]letter\b',q) and re.search('finder|solver',q):return '5-letter-word-finder','Tool'
 n=0;a=b=c='';m=re.fullmatch(r'(\d+)[ -]letter words?',q)
 if m:n=int(m[1]);s=pattern(n,a,b,c);return (s,'Word list') if s in routes else ('','Backlog: unsupported length')
 m=re.search(r'(?:^|/)letter-words/(\d+)([^/]*)$',path)
 if m and re.search(r'\b(?:word|words|letter|letters)\b',q):
  n=int(m[1]);tail=m[2]
  for field,v in re.findall(r'-(starts|ends|with)-([a-z]+)(?=-|$)',tail):
   if field=='starts':a=v
   elif field=='ends':b=v
   else:c=v
  if tail and not(a or b or c):return '', 'Backlog: complex pattern'
 else:
  m=re.search(r'(?:(\d+)[ -]letter )?words? (?:that )?(starting with|start with|ending with|end with|containing|with the letter|with) ([a-z]{1,4})$',q)
  if m:
   n=int(m[1] or 0);typ=m[2];v=m[3]
   if typ.startswith('start'):a=v
   elif typ.startswith('end'):b=v
   else:c=v
 if n or a or b or c:
  s=pattern(n,a,b,c);s=aliases.get(s,s)
  return (s,'Word list') if s in routes else ('','Backlog: pattern not selected for initial build')
 if re.fullmatch(r'(free )?(word ?finder|word solver|word search|find words|word generator)( online)?',q):return 'word-finder','Tool'
 if re.search(r'\b(q without u|q no u)\b',q):return 'blog/words-with-q-without-u','Guide'
 return '', 'Backlog: manual intent review'
rows=[];counts=collections.Counter()
with (root/'keyword-inventory.csv').open() as f:
 for r in csv.DictReader(f):
  slug,status=match(r['Keyword'],r['URL']);slug=aliases.get(slug,slug);assert not slug or slug in routes;counts[status]+=1;r['Proposed page']='/'+slug+'/' if slug else '';r['Coverage note']=status;rows.append(r)
with (root/'keyword-map.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
(root/'keyword-coverage.json').write_text(json.dumps(counts,indent=2));print(counts)
