#!/usr/bin/env python3
"""Apply the second reader's corrections: print/apply.py [--dry] [--show A] <slug> …"""
import sys,re,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
a=sys.argv[1:]; dry='--dry' in a; show=a[a.index('--show')+1] if '--show' in a else ''
for s in [x for x in a if re.match(r'\d',x)]:
    E=open(f'print/en/{s}.md').read().split('\n'); np=f'print/en/{s}.notes.tsv'; N=open(np).read().split('\n') if os.path.exists(np) else []
    ok=0; q=[]; bad=[]; g={}
    for i,l in enumerate(open(f'print/checks/{s}.tsv').read().split('\n'),1):
        if not l.strip() or l.startswith('paragraph\t'): continue
        r=l.split('\t')
        if len(r)!=6: bad.append(f'row {i}: {len(r)} columns'); continue
        p,gr,old,new,la,why=r; g[gr]=g.get(gr,0)+1
        if gr=='?': q.append(f'¶{p} {la} | {why}'); continue
        if gr=='X': continue  # refused by the editor
        T,pre=(N,p[1:]+'\t') if p.startswith('n') else (E,f'¶{p} ')
        k=[j for j,x in enumerate(T) if x.startswith(pre)]
        if len(k)!=1 or T[k[0]].count(old)!=1 or not old: bad.append(f'row {i} ¶{p}: found {T[k[0]].count(old) if k and old else 0} times: {old[:70]}'); continue
        if gr in show: print(f'  {s} ¶{p} {gr} | {old} => {new} | {la} | {why}')
        T[k[0]]=T[k[0]].replace(old,new); ok+=1
    print(s,g,'apply',ok,'' if not bad else 'MISMATCH'); [print('   ',b) for b in bad]; [print('   ?',x) for x in q]
    if not dry and not bad:
        open(f'print/en/{s}.md','w').write('\n'.join(E))
        if N: open(np,'w').write('\n'.join(N))
        os.rename(f'print/checks/{s}.tsv',f'print/checks/{s}.done.tsv')
