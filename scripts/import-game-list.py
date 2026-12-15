"""Prepare a separately licensed game list for review; never infer game validity from the spelling dataset.
Usage: python scripts/import-game-list.py scrabble|friends words.txt source-license.txt
Only import if the license allows the intended redistribution and commercial use.
"""
from pathlib import Path
import json,re,sys
root=Path(__file__).resolve().parent.parent
if len(sys.argv)!=4 or sys.argv[1] not in ('scrabble','friends'):raise SystemExit(__doc__)
game=sys.argv[1];notice=Path(sys.argv[3]).read_text().strip()
if not notice:raise SystemExit('Full source attribution and license are required.')
words=sorted({line.strip().lower() for line in Path(sys.argv[2]).read_text(encoding='utf-8-sig').splitlines() if re.fullmatch(r'[A-Za-z]{2,18}',line.strip())})
if not words:raise SystemExit('No valid spellings.')
(root/f'data/game-{game}.json').write_text(json.dumps(words,separators=(',',':')))
(root/f'licenses/GAME-{game.upper()}.txt').write_text(notice+'\n')
print(f'{len(words)} distinct spellings staged separately. Verify license and game version before publishing. This script does not enable a game dictionary on the public site.')
