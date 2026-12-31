#!/usr/bin/env python3
"""Verses that Milton quotes more than once: where the Latin agrees and the English does not. print/same.py [min words]"""
import re,sys,os,glob,difflib
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); sys.path.insert(0,'print')
from check import latin
MIN=int(sys.argv[1]) if len(sys.argv)>1 else 4
R=r'((?:[1-3] )?[A-Z][a-z]+)\. (\d+):(\d+)'
def quotes(t): return [(m.start(),re.sub(r'\s+',' ',m[1]).strip(' —.,;:!?')) for m in re.finditer(r'(?<!\*)\*([^*]+)\*(?!\*)',t)]
D={}
for f in sorted(glob.glob('print/en/*.md')):
    s=os.path.basename(f)[:-3]; L=latin(s)
    for n,e in re.findall(r'(?m)^¶(\d+) (.*)$',open(f).read()):
        e=re.sub(r'\[\^\d+\]','',re.sub(r'\{[WAO]\d*:([^}]*)\}',r'\1',e)); a,b=quotes(L.get(n,'')),quotes(e)
        if len(a)!=len(b): continue
        for (_,x),(_,y) in zip(a,b):
            if len(x.split())>=MIN: D.setdefault(re.sub(r'[^\w ]','',x.lower()),[]).append((s,n,y))
K=sorted(D); c=0
norm=lambda y:re.sub(r'[^\w ]','',y.lower())
for k in K:
    v=D[k]; g={}
    for s,n,y in v: g.setdefault(norm(y),[]).append((s,n,y))
    if len(g)>1:
        c+=1; print('\nLA',k)
        for h in g.values(): print('   ',', '.join(f'{s}¶{n}' for s,n,_ in h),'|',h[0][2])
print('\n',c,'of',sum(len(v)>1 for v in D.values()),'repeated quotations differ')
# shorter quotations that stand inside longer ones
if '--inside' in sys.argv:
    seen=set(); k2=0
    one={k:v for k,v in D.items()}
    for k in K:
        if len(k.split())<5: continue
        for j in K:
            if j!=k and f' {k} ' in f' {j} ':
                for s,n,y in D[k]:
                    for s2,n2,y2 in D[j]:
                        a,b=norm(y),norm(y2)
                        if a and a not in b and (s,n,a,s2,n2) not in seen and (s2,n2)!=(s,n):
                            seen.add((s,n,a,s2,n2)); w=a.split(); W=b.split()
                            best=max(range(len(W)),key=lambda i:difflib.SequenceMatcher(None,w,W[i:i+len(w)]).ratio()); print(f'\n{s}¶{n} | {y}\n   {s2}¶{n2} | …{" ".join(W[max(0,best-1):best+len(w)+2])}…'); k2+=1
    print('\ninside:',k2)
