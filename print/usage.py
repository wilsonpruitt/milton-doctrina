#!/usr/bin/env python3
"""Tokens written and read by the translators so far (from this session's agent logs): print/usage.py <tasks dir> <agent id> …"""
import json,glob,sys,os
T=[0,0,0]
for f in sorted(sum((glob.glob(sys.argv[1]+'/'+i+'*.output') for i in sys.argv[2:]),[])):
    m={}
    for l in open(f,errors='ignore'):
        try: d=json.loads(l)
        except ValueError: continue
        g=d.get('message') or {}
        if isinstance(g,dict) and g.get('usage'): m[g.get('id')]=(g['usage'],g.get('model'))
    o=sum(u.get('output_tokens',0) for u,_ in m.values()); n=sum(u.get('input_tokens',0)+u.get('cache_creation_input_tokens',0) for u,_ in m.values()); c=sum(u.get('cache_read_input_tokens',0) for u,_ in m.values())
    print(os.path.basename(f)[:18],'written',o,'read new',n,'re-read',c,{x for _,x in m.values()}); T=[a+b for a,b in zip(T,(o,n,c))]
print('TOTAL written %d, read new %d, re-read from cache %d'%tuple(T))
