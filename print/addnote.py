#!/usr/bin/env python3
"""insert(slug, n, text): make room for a new note n (renumbers n and later everywhere). The caller then adds [^n] and marks."""
import re,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'en/')
def insert(slug,n,text):
    up=lambda k:str(int(k)+1) if k and int(k)>=n else k
    p=D+slug+'.md'; t=open(p).read()
    t=re.sub(r'\[\^(\d+)\]',lambda m:f'[^{up(m[1])}]',t); t=re.sub(r'\{([WAO])(\d+):',lambda m:f'{{{m[1]}{up(m[2])}:',t); open(p,'w').write(t)
    for suf,c in (('.notes.tsv',0),('.sources.tsv',0),('.la.tsv',1)):
        q=D+slug+suf
        if not os.path.exists(q): continue
        L=[l.split('\t') for l in open(q).read().split('\n') if l.strip()]
        for r in L: r[c]=up(r[c]) if c==0 else r[c][0]+up(r[c][1:])
        if suf=='.notes.tsv': L.insert(n-1,[str(n),text])
        open(q,'w').write('\n'.join('\t'.join(r) for r in L)+'\n')
def sub(slug,suf,old,new):
    p=D+slug+suf; t=open(p).read(); assert t.count(old)==1,(t.count(old),old); open(p,'w').write(t.replace(old,new))
def add(slug,suf,*row): open(D+slug+suf,'a').write('\t'.join(row)+'\n')
