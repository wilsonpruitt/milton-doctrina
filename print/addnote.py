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
def note_at(slug,para,after,text):
    """Add a note right after the words `after` in ¶para, numbered by its place in the text."""
    t=open(D+slug+'.md').read(); L=t.split('\n'); i=[k for k,l in enumerate(L) if l.startswith(f'¶{para} ')][0]; assert L[i].count(after)==1,(L[i].count(after),after)
    head='\n'.join(L[:i])+L[i][:L[i].index(after)+len(after)]; n=len(re.findall(r'\[\^\d+\]',head))+1
    insert(slug,n,text); t=open(D+slug+'.md').read().split('\n'); a2=[l for l in t if l.startswith(f'¶{para} ')][0]
    b=re.sub(r'\[\^\d+\]','',after); j=t.index(a2); assert a2.count(after)==1 or b==after; t[j]=a2.replace(after,after+f'[^{n}]',1); open(D+slug+'.md','w').write('\n'.join(t)); return n
def delete(slug,n):
    """Remove note n (it must open no mark) and close up the numbers."""
    p=D+slug+'.md'; t=open(p).read(); assert t.count(f'[^{n}]')==1 and not re.search(r'\{[WAO]%d:'%n,t); t=t.replace(f'[^{n}]','')
    dn=lambda k:str(int(k)-1) if k and int(k)>n else k
    t=re.sub(r'\[\^(\d+)\]',lambda m:f'[^{dn(m[1])}]',t); t=re.sub(r'\{([WAO])(\d+):',lambda m:f'{{{m[1]}{dn(m[2])}:',t); open(p,'w').write(t)
    for suf,c in (('.notes.tsv',0),('.sources.tsv',0),('.la.tsv',1)):
        q=D+slug+suf
        if not os.path.exists(q): continue
        L=[l.split('\t') for l in open(q).read().split('\n') if l.strip()]
        if suf=='.notes.tsv': L=[r for r in L if r[0]!=str(n)]
        for r in L: r[c]=dn(r[c]) if c==0 else r[c][0]+dn(r[c][1:])
        open(q,'w').write('\n'.join('\t'.join(r) for r in L)+'\n')
