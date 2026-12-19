"""Check the generated editorial content, exact duplication and page indexing.
Uses only Python standard library. Shared site chrome, tools and result lists are excluded.
"""
from pathlib import Path
from html.parser import HTMLParser
from collections import defaultdict,Counter
import re,json,statistics
ROOT=Path(__file__).resolve().parent.parent
class Editorial(HTMLParser):
    def __init__(self):super().__init__(convert_charrefs=True);self.inside=False;self.all=[];self.current=None;self.parts=[];self.headings=[];self.paras=[];self.tags=[]
    def handle_starttag(self,tag,attrs):
        if tag=='article' and 'article' in dict(attrs).get('class','').split():self.inside=True
        if self.inside and tag in ('h2','h3','p'):self.current=tag;self.parts=[]
        if self.inside and tag in ('h2','h3','p','ul','ol','dl','table','nav'):self.tags.append(tag)
    def handle_data(self,data):
        if self.inside:
            self.all.append(data)
            if self.current:self.parts.append(data)
    def handle_endtag(self,tag):
        if self.inside and tag==self.current:
            v=' '.join(''.join(self.parts).split())
            if tag=='p':self.paras.append(v)
            else:self.headings.append(v)
            self.current=None
        if tag=='article':self.inside=False
routes=json.loads((ROOT/'seo/routes.json').read_text()); bodies=defaultdict(list); paragraphs=defaultdict(set); headings=defaultdict(list); counts={}; structures=Counter(); bykind=defaultdict(list); old_faq=0; errors=[]
for slug,meta in routes.items():
    html=(ROOT/'site'/slug/'index.html').read_text(); p=Editorial();p.feed(html)
    if not p.all:continue
    text=' '.join(' '.join(p.all).split()); wc=len(re.findall(r"\b[\w]+(?:[-’'][\w]+)*\b",text)); counts[slug]=wc;bykind[meta['kind']].append(wc);bodies[text].append(slug);headings[tuple(p.headings)].append(slug)
    for x in p.paras:paragraphs[x].add(slug)
    if meta['kind']=='word-list':structures[' '.join(p.tags)]+=1;old_faq+=int('Can I search these words from my own letters?' in text)
    if meta['kind']=='article' and wc<1200:errors.append(f'{slug}: article below 1200 words ({wc})')
blogs={s:n for s,n in counts.items() if s.startswith('blog/')}; report={'total_pages':len(routes),'editorial_pages_checked':len(counts),'word_list_pages':len(bykind['word-list']),'blog_word_counts':blogs,'blog_words_total':sum(blogs.values()),'blog_words_min':min(blogs.values()),'blog_words_max':max(blogs.values()),'blog_words_average':round(statistics.mean(blogs.values()),1),'average_editorial_words_by_kind':{k:round(statistics.mean(v),1) for k,v in bykind.items()},'duplicate_editorial_bodies':[v for v in bodies.values() if len(v)>1],'duplicate_heading_sequences':[v for v in headings.values() if len(v)>1],'duplicate_editorial_paragraphs':[{'text':k,'pages':sorted(v)} for k,v in paragraphs.items() if len(v)>1],'word_list_editorial_structures':dict(structures),'old_repetitive_faq_pages':old_faq,'errors':errors,'limitations':'Exact internal comparison of article elements; common navigation, controls, static lists and naturally shared word examples are not counted. No external plagiarism or near-duplicate certification.'}
(ROOT/'seo/v9-content-audit.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n');print(json.dumps(report,indent=2,ensure_ascii=False)[:12000]);assert not errors and not report['duplicate_editorial_bodies'] and not report['duplicate_heading_sequences'] and old_faq==0
