"""Import a word/count corpus only after the owner confirms commercial redistribution rights.
Usage: python scripts/import-frequency.py counts.csv license.txt
CSV header: word,count. Preserve the full source attribution and license in license.txt.
"""
from pathlib import Path
import csv,json,sys,re,math
root=Path(__file__).resolve().parent.parent
if len(sys.argv)!=3:raise SystemExit(__doc__)
notice=Path(sys.argv[2]).read_text().strip()
if not notice:raise SystemExit('A source and license notice is required.')
words=set(json.loads((root/'data/words.json').read_text())); out={}
with open(sys.argv[1],newline='',encoding='utf-8-sig') as f:
 for r in csv.DictReader(f):
  w=r['word'].strip().lower();c=float(r['count'])
  if w in words and math.isfinite(c) and c>0:out[w]=c
if not out:raise SystemExit('No matching counts.')
(root/'data/licensed-frequency.json').write_text(json.dumps(out,sort_keys=True,separators=(',',':')))
(root/'licenses/FREQUENCY.txt').write_text(notice+'\n');print(f'Imported {len(out)} counts. Rebuild with python build.py.')
