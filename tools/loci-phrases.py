#!/usr/bin/env python3
"""Find Milton's own words in the Latin Wolleb (1642) and Ames (1629).

Milton = chunks/*.md, ## la, with quotations (italics) removed. Compendia = scan text by page (raw/loci/xml), whose words are
matched to Milton's vocabulary with one letter of tolerance, since the scan text is rough. Scores a pair of passages by the
rarity of the words they share. A FINDING AID: every hit must be read, and the page image checked before it is claimed.
Usage: loci-phrases.py [B-CC ...]    hits for those chapters (default: all, to index/loci-phrases.tsv)
"""
import re, glob, math, sys, os, html, collections, unicodedata
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
def norm(s):
    s = s.replace('ſ', 's').replace('æ', 'ae').replace('œ', 'oe').replace('Æ', 'ae').replace('ß', 'ss').replace('&', ' et ')
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower()
    return s.replace('j', 'i').replace('v', 'u').replace('ae', 'e').replace('oe', 'e').replace('causs', 'caus')
W = re.compile(r'[a-z]+')
mil = {}
for f in sorted(glob.glob('chunks/ddc-*.md')):
    cid = f[11:-3]
    la = open(f).read().split('## la\n')[1].split('\n## ')[0]
    la = re.sub(r'<!--.*?-->', '', la, flags=re.S); la = re.sub(r'\[\^\w+\]', '', la).replace('**', '')
    for m in re.finditer(r'(?m)^\{¶(\d+)[^}]*\} (.*)$', la):
        t = re.sub(r'\*[^*]*\*', ' | ', m.group(2))
        mil[(cid, int(m.group(1)))] = t
df = collections.Counter(); toks = {}
for k, t in mil.items():
    toks[k] = [x for x in W.findall(norm(t)) if len(x) > 2]
    df.update(set(toks[k]))
vocab = {w for w in df if len(w) > 3}
dele = collections.defaultdict(set)
for w in vocab:
    if len(w) > 5:
        for i in range(len(w)): dele[w[:i] + w[i+1:]].add(w)
def fix(w):
    if w in vocab: return w
    if len(w) > 5:
        c = set(dele.get(w, ()))
        for i in range(len(w)):
            d = w[:i] + w[i+1:]
            if d in vocab: c.add(d)
            c |= dele.get(d, set())
        if c: return min(c, key=lambda x: (abs(len(x) - len(w)), x))
    return w
src = {}
for tag, off in (('w1642', 5), ('a1629', 11)):
    P = re.split(r'<OBJECT ', open(f'raw/loci/xml/{tag}.xml').read())[1:]
    stream = []
    for i, p in enumerate(P):
        ws = [html.unescape(x) for x in re.findall(r'<WORD[^>]*>([^<]*)', p)]
        txt = re.sub(r'[-=]\s+', '', ' '.join(ws))
        for raw in txt.split():
            n = ''.join(W.findall(norm(raw)))
            stream.append((i - off - (2 if tag == 'w1642' and i > 263 else 0), raw,  # pp. 257-8 are printed twice
                            fix(n) if len(n) > 2 else ''))
    src[tag[0]] = stream
sdf = collections.Counter()
for t in src:
    pages = collections.defaultdict(set)
    for p, _, n in src[t]: pages[p].add(n)
    for s in pages.values(): sdf.update(s)
N = len(mil) + 750
idf = lambda w: math.log(N / (1 + df[w] + sdf[w]))
def stem(w): return w[:max(5, len(w) - 3)] if len(w) > 6 else w
out = []
want = sys.argv[1:]
index = {t: collections.defaultdict(list) for t in src}
for t in src:
    for i, (_, _, n) in enumerate(src[t]):
        if n and len(n) > 3: index[t][stem(n)].append(i)
for (cid, par), tk in toks.items():
    if want and not any(cid == w or cid.startswith(w + '-') for w in want): continue
    st = [(stem(x), idf(x)) for x in tk if len(x) > 3 and idf(x) > 1.6]
    step, win = 7, 14
    best = {}
    for a in range(0, max(1, len(st) - win // 2), step):
        seg = dict(st[a:a + win])
        for t in src:
            hits = sorted((i, s) for s in seg for i in index[t].get(s, ()) if len(index[t][s]) < 400)
            lo = 0
            for hi in range(len(hits)):
                while hits[hi][0] - hits[lo][0] > 30: lo += 1
                words = {s for _, s in hits[lo:hi + 1]}
                if len(words) < 4: continue
                sc = sum(seg[s] for s in words)
                key = (t, src[t][hits[lo][0]][0])
                if sc > best.get(key, (0,))[0]: best[key] = (sc, hits[lo][0], hits[hi][0], sorted(words))
    for (t, pg), (sc, i, j, words) in sorted(best.items(), key=lambda x: -x[1][0])[:3]:
        if sc >= 19:
            out.append((cid, par, t.upper(), pg, round(sc, 1), ' '.join(words), ' '.join(r for _, r, _ in src[t][max(0, i - 3):j + 5]).replace('ſ', 's')))
if want:
    for o in out: print(f'¶{o[1]} [{o[0]}] {o[2]} p.{o[3]} {o[4]} | {o[6]}')
else:
    with open('index/loci-phrases.tsv', 'w') as f:
        f.write('chunk\tpara\tsource\tpage\tscore\tshared_stems\tpassage\n')
        for o in out: f.write('\t'.join(map(str, o)) + '\n')
    c = collections.defaultdict(list)
    for o in out: c['-'.join(o[0].split('-')[:2])].append(o[4])
    for k, v in c.items(): print(k, len(v), max(v))
