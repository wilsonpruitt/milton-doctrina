#!/usr/bin/env python3
"""Score Milton's chapters against Wolleb's and Ames's by shared Scripture citations.

Evidence for index/loci-map.tsv, not a source of claims: a shared common text (e.g. Rom 3:24) proves
nothing alone, so each shared verse is weighted by its rarity across all three books.
Milton = index/citations.tsv, Latin layer, high/medium confidence. Compendia = keyed English
(raw/loci/txt, from tools/loci-text.py). Verse numbers in the Psalms may be off by one between them.
Usage: loci-overlap.py            top matches per Milton chapter -> index/loci-overlap.tsv
       loci-overlap.py 1-22 w-1-30  list the shared verses for one pair, with places
"""
import re, csv, sys, math, glob, os, collections
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
B = [('Gen','Gen'),('Exod','Ex'),('Lev','Lev'),('Num','Num'),('Deut','Deu'),('Josh','Jos'),('Judg','Judg'),('Ruth','Ruth'),
 ('Neh','Neh'),('Job','I?Job'),('Ps','Psa?l?'),('Prov','Pro'),('Eccl','Eccl'),('Isa','(?:Isa|Isay|Esa|Esay|Es)'),('Jer','(?:Jer|Ier)'),('Ezek','Eze'),
 ('Dan','Dan'),('Hos','Hos'),('Joel','(?:Joel|Ioel)'),('Amos','Amos'),('Jonah','Jon'),('Mic','Mic'),('Hab','Hab'),('Zech','(?:Zec|Zac)'),('Mal','Mal'),
 ('Matt','(?:Mat|Math)'),('Mark','(?:Mar|Mark)'),('Luke','(?:Luk|Luc)'),('John','(?:Joh|Ioh|Iohn|John)'),('Acts','Act'),('Rom','Rom'),
 ('Gal','Gal'),('Eph','Eph'),('Phil','(?:Phil|Philip)(?!e)'),('Col','Col'),('Titus','Tit'),('Heb','Heb'),('Jas','(?:Jam|Iam)'),('Jude','Jude'),('Rev','(?:Rev|Apoc)')]
N = [('Sam','Sam'),('Kgs','(?:King|Kin|Reg)'),('Chr','Chr'),('Cor','Cor'),('Thess','The'),('Tim','Tim'),('Pet','Pet'),('John','(?:Joh|Ioh|John|Iohn)')]
pat = re.compile(r'\b(?:(?P<n>[12])\.? ?(?P<nb>' + '|'.join(f'(?P<n{i}>{p})' for i,(_,p) in enumerate(N)) + r')[a-z]*|(?P<b>'
   + '|'.join(f'(?P<b{i}>{p})' for i,(_,p) in enumerate(B)) + r')[a-z]*)\.? ?(?P<rest>(?:(?:c|ch|cap|chap|v|ver|vers|&|and)\.? ?|\d+[.,:;]? ?)+)')
def refs(t):
    t = re.sub(r'\[p\.\w+\]|\{\w+\}', ' ', t); t = re.sub(r'\s+', ' ', t)
    for m in pat.finditer(t):
        bk = None
        for i,(k,_) in enumerate(N):
            if m.group(f'n{i}'): bk = m.group('n') + ' ' + k
        for i,(k,_) in enumerate(B):
            if m.group(f'b{i}'): bk = k
        parts = re.split(r'&|and', m.group('rest'))
        for j, part in enumerate(parts):
            ns = [int(x) for x in re.findall(r'\d+', part)]
            if not ns: continue
            if j == 0 or len(ns) > 1: ch, vs = ns[0], ns[1:]
            else: vs = ns
            for v in vs:
                if v < 177: yield (bk, ch, v), m.start()
mil = collections.defaultdict(lambda: collections.defaultdict(set))
def norm(b):
    b = b.replace('1Cor','1 Cor'); m = re.match(r'([12])\s*(\w+)', b)
    if not m: return b
    return m.group(1) + ' ' + {'Sam':'Sam','Kgs':'Kgs','Chr':'Chr','Chron':'Chr'}.get(m.group(2), m.group(2))
for r in csv.DictReader(open('index/citations.tsv'), delimiter='\t'):
    if r['layer'] != 'la' or not r['chapter'].isdigit() or r['confidence'] == 'rejected': continue
    ch = '-'.join(r['chunk_id'].split('-')[1:3])
    vs = []
    for p in r['verses'].split(','):
        q = re.findall(r'\d+', p)
        if len(q) == 2 and int(q[1]) - int(q[0]) < 30: vs += range(int(q[0]), int(q[1]) + 1)
        elif q: vs.append(int(q[0]))
    part = r['chunk_id'].split('-')[3] if r['chunk_id'].count('-') > 2 else ''
    for v in vs: mil[ch][(norm(r['book']), int(r['chapter']), v)].add(part + r['para'].strip('{}'))
del_ = mil.pop('0-00', None)
com = {}
for f in sorted(glob.glob('raw/loci/txt/*.txt')):
    com[os.path.basename(f)[:-4]] = set(k for k,_ in refs(open(f).read()))
df = collections.Counter(v for d in list(mil.values()) + list(com.values()) for v in set(d)); ND = len(mil) + len(com)
w = lambda v: math.log(ND / df[v])
if len(sys.argv) == 3:
    a, b = mil[sys.argv[1]], com[sys.argv[2]]
    for v in sorted(set(a) & b, key=lambda v: -w(v)): print(f'{v[0]} {v[1]}:{v[2]}\t{w(v):.1f}\t{" ".join(sorted(a[v]))}')
    sys.exit()
out = open('index/loci-overlap.tsv', 'w'); out.write('ddc\tsource\tlocus\tshared_verses\tscore\tshare_of_locus\n')
tot = collections.Counter()
for ch in sorted(mil):
    for t in 'wa':
        s = []
        for c, vs in com.items():
            if c[0] != t: continue
            sh = set(mil[ch]) & vs
            if sh: s.append((sum(map(w, sh)), len(sh), len(sh) / len(vs), c))
        for sc, n, fr, c in sorted(s, reverse=True)[:4]:
            if n >= 2: out.write(f'{ch}\t{"Wolleb" if t=="w" else "Ames"}\t{c[2:]}\t{n}\t{sc:.1f}\t{fr:.2f}\n')
print('verses parsed: Wolleb', sum(len(v) for k,v in com.items() if k[0]=='w'), 'Ames', sum(len(v) for k,v in com.items() if k[0]=='a'), 'Milton', sum(map(len, mil.values())))
allm = set().union(*[set(d) for d in mil.values()])
for t in 'wa':
    s = set().union(*[v for k,v in com.items() if k[0]==t]); print(t, 'distinct', len(s), 'also in Milton', len(s & allm))
