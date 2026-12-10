"""Validate the SC-500 source guide without publishing or touching shared files.

Use --online to compare the live official blueprint and check citation responses.
This verifies structure and links, not the truth or originality of every sentence.
"""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, urlopen
import json
import re
import sys
import xml.etree.ElementTree as ET
from research_mcp import DOMAINS

ROOT = Path(__file__).parent
BLUEPRINT = 'https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-500'

class Inspector(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=[]; self.links=[]; self.diagrams=[]; self.bad=[]; self.classes=Counter()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.append(a['id'])
        if tag in {'img','iframe','script'}: self.bad.append(tag)
        if 'href' in a: self.links.append(a['href'])
        if 'data-svg' in a: self.diagrams.append(a['data-svg'])
        for c in a.get('class','').split(): self.classes[c]+=1

class BlueprintParser(HTMLParser):
    def __init__(self):
        super().__init__(); self.active=False; self.tag=None; self.text=''; self.groups=[]; self.domain=None
    def handle_starttag(self,tag,attrs):
        if tag in {'h2','h3','h4','li'} and self.tag is None:
            self.tag=tag; self.text=''
    def handle_data(self,data):
        if self.tag: self.text+=data
    def handle_endtag(self,tag):
        if tag != self.tag: return
        value=' '.join(self.text.split()); self.tag=None
        if tag=='h2' and value=='Study resources': self.active=False
        for title,weight,groups in DOMAINS:
            if tag=='h3' and value==f'{title} ({weight})': self.active=True; self.domain=title
        if not self.active: return
        if tag=='h4': self.groups.append([self.domain,value,[]])
        elif tag=='li' and self.groups and self.groups[-1][0]==self.domain: self.groups[-1][2].append(value)

def check_url(url):
    try:
        req=Request(url,headers={'User-Agent':'SC500-source-validation/1.0'})
        with urlopen(req,timeout=30) as r:
            return url, r.status, r.geturl()
    except Exception as e: return url, str(e), ''

def main():
    cfg=json.loads((ROOT/'config.json').read_text()); assert cfg['official_url']==BLUEPRINT
    assert cfg['status']=='complete' and cfg['weights']=={a:b for a,b,_ in DOMAINS}
    assert all((ROOT/'content'/p).is_file() for p in cfg['fragments'])
    for path in ROOT.rglob('*.json'): json.loads(path.read_text(encoding='utf-8'))
    ids=set(); stems=set(); all_links={BLUEPRINT}; total=0; outline=(ROOT/'content/TEMPLATE_PUBLIC.md').read_text()
    scenarios=json.loads((ROOT/'questions/scenarios.json').read_text())['scenarios']; scenario_ids={s['id'] for s in scenarios}; assert len(scenario_ids)==len(scenarios)
    for d,(title,weight,groups) in enumerate(DOMAINS,1):
        pack=(ROOT/f'content/learn_src_d{d}.md').read_text(); guide=Inspector(); guide.feed((ROOT/f'content/domain{d}.html').read_text())
        assert not guide.bad and len(guide.ids)==len(set(guide.ids))
        assert guide.classes['concept']==guide.classes['facts']==guide.classes['tips']==guide.classes['practice']==guide.classes['learn-more']
        assert guide.classes['q']>=2*guide.classes['objective']
        expected={}; n=0
        for g,(group,objectives) in enumerate(groups,1):
            assert f'group-{d}-{g}' not in guide.ids
            assert f'g-{d}-{g}' in guide.ids and f'sg-{d}-{g}' in guide.ids
            for k,objective in enumerate(objectives,1):
                n+=1; oid=f'{d}.{g}.{k}'; expected[oid]=n
                assert f'{oid} {objective} — `obj-{d}-{g}-{k}` / `o-{d}-{g}-{k}`' in outline
                assert f'obj-{d}-{g}-{k}' in guide.ids and f'o-{d}-{g}-{k}' in guide.ids
        assert guide.classes['objective']==len(expected)
        observed={i[2:].replace('-','.') for i in guide.ids if re.fullmatch(r'o-\d+-\d+-\d+',i)}
        assert observed==set(expected)
        for url in guide.links:
            assert urlparse(url).hostname=='learn.microsoft.com' and url in pack; all_links.add(url)
        for name in guide.diagrams: ET.parse(ROOT/f'assets/diagrams/{name}.svg')
        bank=json.loads((ROOT/f'questions/domain{d}.json').read_text()); assert bank['domain']==d and bank['domain_title']==title
        coverage=Counter()
        for q in bank['questions']:
            assert q['id'] not in ids and q['objective'] in expected; ids.add(q['id']); coverage[q['objective']]+=1
            assert q['stem'] not in stems; stems.add(q['stem'])
            assert q['type']=='single' and q['stem'] and q['explanation'] and q['refs']
            opts=q['options']; keys=[o['id'] for o in opts]; assert len(keys)==4 and len(set(keys))==4 and q['answer'] in keys
            assert len({o['text'] for o in opts})==4
            if 'scenario_id' in q: assert q['scenario_id'] in scenario_ids
            number=expected[q['objective']]; block=re.search(rf'(?ms)^### {d}\.{number} .+?(?=^### [1-4]\.\d+ |\Z)',pack).group()
            for ref in q['refs']:
                assert urlparse(ref).hostname=='learn.microsoft.com' and ref in block; all_links.add(ref)
        assert set(coverage)==set(expected)
        total+=len(expected); print(f'Domain {d}: {len(expected)} objectives, {len(bank["questions"])} questions, all objectives covered')
    assert total==87
    for name in ('frontmatter.html','appendices.html'):
        p=Inspector(); p.feed((ROOT/'content'/name).read_text()); assert not p.bad
        for url in p.links: assert urlparse(url).hostname=='learn.microsoft.com'; all_links.add(url)
    for p in list((ROOT/'content').glob('*.html'))+list((ROOT/'questions').glob('*.json')):
        assert not re.search(r'data:image|base64,|\.pptx|slides/',p.read_text(),re.I)
    print(f'PASS: {total} objectives, {len(ids)} unique simulator questions, answer keys, source links, HTML IDs and SVG syntax')
    print('Clean-room automated checks passed; originality and source semantics also require editorial review.')
    if '--online' in sys.argv:
        req=Request(BLUEPRINT,headers={'User-Agent':'SC500-source-validation/1.0'})
        p=BlueprintParser(); p.feed(urlopen(req,timeout=30).read().decode('utf-8'))
        expected=[[title,group,objectives] for title,weight,groups in DOMAINS for group,objectives in groups]
        assert p.groups==expected, 'Live official domains, groups or objectives differ from local blueprint'
        print('PASS: live official blueprint exactly matches domain weights, groups, and 87 objective items')
        with ThreadPoolExecutor(max_workers=8) as pool: results=list(pool.map(check_url,sorted(all_links)))
        failures=[(u,s) for u,s,_ in results if s!=200]
        for u,status in failures: print('Link check failed:',status,u)
        assert not failures, f'{len(failures)} links failed'
        assert all(urlparse(final).hostname=='learn.microsoft.com' for _,_,final in results)
        print(f'PASS: {len(results)} official URLs respond successfully and remain on learn.microsoft.com')

if __name__=='__main__': main()
