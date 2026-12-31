#!/usr/bin/env python3
"""Check a chapter of the new translation against its Latin: print/check.py 1-22 [slug …] | all"""
import re,sys,os,glob,difflib
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
def latin(slug):
    s=open(f'chunks/ddc-{slug}.md').read().split('## la\n')[1].split('\n## ')[0]
    s=re.sub(r'\s*<!--.*?-->\s*(?=\n|$)','',s); s=re.sub(r'<!--.*?-->|\[\^\w+\]','',s)
    return {n:re.sub(r'\s+',' ',re.sub(r'\*\*(.+?)\*\*',r'\1',t)).strip() for n,t in re.findall(r'(?m)^\{¶(\d+)\} (.*(?:\n(?!\{¶|\n).*)*)',s)}
def tsv(p,n):
    if not os.path.exists(p): return []
    r=[l.rstrip('\n').split('\t') for l in open(p) if l.strip()]
    for x in r: assert len(x)==n,f'{p}: {len(x)} columns, not {n}: {x[:3]}'
    return r
def words(t): return len(re.findall(r'[^\W\d_]+',t))
def scan():
    d={}
    for k,f in (('W','wolleb-la-1642'),('A','ames-la-1629')):
        t=open(f'raw/loci/{f}.txt').read().lower().replace('ſ','s'); t=re.sub(r'-\s+','',t); d[k]=re.findall(r'[a-zæœ]{4,}',t)
    return d
SC=None
def run(slug):
    global SC; bad=[];warn=[]
    la=latin(slug); en=dict(re.findall(r'(?m)^¶(\d+) (.*)$',open(f'print/en/{slug}.md').read()))
    if list(la)!=list(en): bad.append(f'paragraphs differ: missing {[n for n in la if n not in en]} extra {[n for n in en if n not in la]}')
    notes=tsv(f'print/en/{slug}.notes.tsv',2); srcs=tsv(f'print/en/{slug}.sources.tsv',5); lam=tsv(f'print/en/{slug}.la.tsv',3)
    anch=[a for t in en.values() for a in re.findall(r'\[\^(\d+)\]',t)]; nn=[n for n,_ in notes]
    if anch!=nn or nn!=[str(i+1) for i in range(len(nn))]: bad.append(f'anchors {anch} / notes {nn}')
    for n,t in en.items():
        if n not in la: continue
        L=la[n]
        for v,k,p in re.findall(r'\{([WAO])(\d*):([^}]*)\}',t):
            if ' ' not in p.strip(): bad.append(f'¶{n} one-word mark: {p}')
            if k and k not in nn: bad.append(f'¶{n} mark opens missing note {k}')
            if v in 'WA' and not any(s[0]==k and s[1]==v for s in srcs): bad.append(f'¶{n} mark {v}{k} has no source sentence')
        plain=re.sub(r'\[\^\d+\]','',re.sub(r'\{[WAO]\d*:([^}]*)\}',r'\1',t))
        if re.search(r'[{}]|\*\*',plain): bad.append(f'¶{n} stray braces or **')
        if plain.count('*')%2: bad.append(f'¶{n} odd number of *')
        a,b=L.count('*')//2,plain.count('*')//2
        if a!=b: warn.append(f'¶{n} italics: Latin {a}, English {b}')
        ra,rb=len(re.findall(r'\d+|\b[ivxlc]+\.',re.sub(r'&c\.|\b(et|ex|a|ad|cum|in|de|est|usque|supra|item|quam|sic|nam|deinde|inde|hinc|unde|quoque|autem|itemque|iterum|iisque|is) v\. ',' ',L))),len(re.findall(r'\d+',plain))
        if abs(ra-rb)>max(1,ra*.06): warn.append(f'¶{n} numbers: Latin about {ra}, English {rb}')
        x,y=L.count('—'),plain.count('—')
        if x!=y: warn.append(f'¶{n} dashes: Latin {x}, English {y}')
        wl,we=words(L),words(plain)
        if wl>25 and not 1.05<we/wl<2.0: warn.append(f'¶{n} length: {wl} Latin words, {we} English')
    for n,k,p in lam:
        if la.get(n,'').count(p)!=1: bad.append(f'la.tsv ¶{n}: found {la.get(n,"").count(p)} times: {p[:60]}')
        if ' ' not in p: bad.append(f'la.tsv ¶{n}: one word: {p}')
        if k[1:] and k[1:] not in nn: bad.append(f'la.tsv ¶{n}: no note {k}')
    if srcs and SC is None: SC=scan()
    for k,v,c,l,e in srcs:
        if l.count('[[')!=l.count(']]') or '[[' not in l or '[[' not in e: bad.append(f'source {k}: no shared words marked')
        w=re.findall(r'[a-zæœ]{4,}',l.lower().replace('à','a')); T=SC[v]; S=set(w); best=0
        idx=[i for i,x in enumerate(T) if x in S]
        for i in idx[::1]:
            win=T[i:i+int(len(w)*1.6)+6]; h=len(S&set(win))/max(1,len(S)); best=max(best,h)
            if best>.8: break
        if best<.45: warn.append(f'source {k} ({c}): only {best:.0%} of its words found together in the scan; look at the page again')
    print(('FAIL ' if bad else 'ok   ')+slug,f'{len(en)} paragraphs, {sum(words(t) for t in en.values())} words, {len(nn)} notes, {len(srcs)} sources')
    for b in bad: print('   ERROR',b)
    for b in warn: print('   look ',b)
    return not bad
if __name__=='__main__':
    a=sys.argv[1:]
    if a==['all']: a=sorted(os.path.basename(f)[:-3] for f in glob.glob('print/en/*.md'))
    sys.exit(0 if all([run(s) for s in a]) else 1)
