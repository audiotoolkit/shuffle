from pathlib import Path
from html import escape
import re
ROOT=Path(__file__).resolve().parent.parent
for file in sorted((ROOT/'src/guide-drafts').glob('*.txt')):
    out=[];lines=file.read_text(encoding='utf-8').splitlines();i=0
    while i<len(lines):
        line=lines[i].strip()
        if not line:i+=1;continue
        if line.startswith('### '):out.append('<h3>'+escape(line[4:])+'</h3>');i+=1;continue
        if line.startswith('## '):out.append('<h2>'+escape(line[3:])+'</h2>');i+=1;continue
        if line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].startswith('|'):
                rows.append([x.strip() for x in lines[i].strip().strip('|').split('|')]);i+=1
            assert all(len(r)==len(rows[0]) for r in rows), file
            out.append('<div class="editorial-table" role="region" tabindex="0" aria-label="'+escape(' / '.join(rows[0]),quote=True)+'"><table><thead><tr>'+''.join('<th scope="col">'+escape(x)+'</th>' for x in rows[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+escape(x)+'</td>' for x in row)+'</tr>' for row in rows[1:])+'</tbody></table></div>');continue
        # Protect the authored anchor tags, escaping all other text.
        parts=re.split(r'(<a href="(?:/[^"<>]*|https://[^"<>]*)">[^<>]*</a>)',line)
        out.append('<p>'+''.join(x if x.startswith('<a href=') else escape(x) for x in parts)+'</p>');i+=1
    (ROOT/'src/guides'/f'{file.stem}.html').write_text('\n'.join(out)+'\n',encoding='utf-8')
