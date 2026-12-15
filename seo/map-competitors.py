"""Map supplied keyword estimates to genuinely supported routes, without copying competitor content."""
import csv,json,re,collections
from pathlib import Path
root=Path(__file__).resolve().parent;routes=json.loads((root/'routes.json').read_text());spelled=dict(zip('two three four five six seven eight nine ten eleven twelve'.split(),range(2,13)))
def map_kw(k):
 q=re.sub(r'\b('+'|'.join(spelled)+r')\b(?=[ -]+letter)',lambda m:str(spelled[m[0]]),k.lower()); q=q.replace('-letter',' letter')
 if re.search(r'\b(today|todays|today.s|yesterday|tomorrow|daily|archive|spoiler|answer of the day)\b',q):return '', 'Excluded: daily or time-specific intent'
 if re.search(r'\b(connections|strands|quordle|contexto|spelling bee|wordle unlimited|wordle game|wordle online|wordle answer|wordle answers|challenge|challenges|play)\b',q):return '', 'Excluded: games, challenges or answer feed'
 if re.search(r'\b(?:no|without) vowels?\b|\bno vowel\b',q):
  if re.search(r'\b5 letter\b',q) and not re.search(r'\b(first|second|third|fourth|fifth|start|end)\b',q):return '5-letter-words-without-vowels','List'
  if not re.search(r'\d+ letter|\b(first|second|third|fourth|fifth|start|end)\b',q):return 'words-without-vowels','List'
 if re.search(r'\bq (?:without|no) u\b',q):return ('q-words-without-u','Related list: Q anywhere, no U')
 if re.search(r'\bdouble letters?\b',q):return 'words-with-double-letters','Related list'
 if re.search(r'\brepeated letters?\b',q):return 'words-with-repeated-letters','Related list'
 if re.search(r'\bpalindrome words?\b',q):return 'palindrome-words','List'
 if 'wordle' in q:return ('wordle-solver','Solver') if re.search(r'\b(solver|helper|help|finder|guess)\b',q) else ('','Excluded: unsupported or ambiguous Wordle intent')
 if re.search(r'\b9 letter\b',q) and re.search(r'\b(solv\w*|finder|find|unscrambl\w*)\b',q):return '9-letter-word-solver','Solver'
 if re.search(r'\b(game|games|puzzle|puzzles)\b',q) and not re.search(r'\b(solver|helper|finder)\b',q):return '', 'Excluded: playable or ambiguous intent'
 if 'anagram' in q:return 'anagram-solver','Solver' if 'multi' not in q else 'Related only: single-word anagrams'
 if 'jumble' in q and re.search(r'solv|help|unscrambl',q):return 'jumble-solver','Solver'
 if 'crossword' in q:return ('crossword-solver','Pattern only') if re.search(r'pattern|missing letter',q) else ('','Backlog: clue or answer intent')
 if 'scrabble' in q:
  if re.search(r'score|point',q):return 'word-score-calculator','Base score only'
  if re.search(r'finder|solver|helper|words from letters',q):return 'scrabble-word-finder','General list only'
  return '', 'Backlog: game-specific dictionary or intent'
 if re.search(r'\b5 letter\b',q) and re.search('finder|solver',q):return '5-letter-word-finder','Tool'
 if re.search(r'unscrambl|descrambl',q):return 'word-unscrambler','Tool'
 if 'random word' in q:return 'random-word-generator','Tool'
 if 'word pattern' in q:return 'word-pattern-finder','Tool'
 if re.fullmatch(r'(free )?(word ?finder|word solver|find words|word search tool)( online)?',q):return 'word-finder','Tool'
 if 'word checker' in q:return 'word-checker','General list only'
 if 'word maker' in q or 'words from letters' in q or 'words can i make' in q:return 'word-maker','Tool'
 m=re.fullmatch(r'(\d+) letter words?',q)
 if m:return (f'{m[1]}-letter-words','List')
 m=re.fullmatch(r'(?:(\d+) letter )?words? (?:that )?(starting with|start with|starts with|ending with|end with|ends with|containing|contains|with the letter|with) ([a-z]{1,4})',q)
 if m:
  n,typ,v=m.groups();prefix=f'{n}-letter-words' if n else 'words';return (prefix+'-'+('starting-with' if typ.startswith('start') else 'ending-with' if typ.startswith('end') else 'containing')+'-'+v,'List')
 return '', 'Backlog: manual review or unavailable data'
rows=list(csv.DictReader((root/'competitor-keywords.csv').open()));counts=collections.Counter()
for x in rows:
 slug,note=map_kw(x['Keyword']);
 if slug not in routes and slug:slug='';note='Backlog: no matching page generated'
 x['Proposed page']='/'+slug+'/' if slug else '';x['Coverage note']=note;counts['mapped' if slug else 'unmapped']+=1
with (root/'competitor-keyword-map.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
(root/'competitor-coverage.json').write_text(json.dumps(dict(counts),indent=2));print(counts)
