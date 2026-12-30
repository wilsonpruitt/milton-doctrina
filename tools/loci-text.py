#!/usr/bin/env python3
"""Extract the keyed English Wolleb (1650) and Ames (1642) to one plain-text file per chapter.

Input:  raw/loci/tcp/A96805.xml, A25291.xml (tools/fetch-loci.sh)
Output: raw/loci/txt/w-B-CC.txt, a-B-CC.txt, w-0-00.txt (Wolleb's Praecognita)

Inline marks: [p.N] page; {k} numbered canon / thesis; "~ " Ross's small-type comment in Wolleb
(role_comment: NOT necessarily Wolleb's own words; check the Latin before citing it as his);
<gap> an illegible place.
"""
import re, pathlib, html
R = pathlib.Path(__file__).resolve().parent.parent / 'raw/loci'
OUT = R / 'txt'; OUT.mkdir(exist_ok=True)

def clean(s):
    s = re.sub(r'<g ref="char:EOLhyphen"/>\s*', '', s)
    s = re.sub(r'<g ref="char:cmbAbbrStroke">.*?</g>', 'n', s)
    s = re.sub(r'<pb n="(\w+)"[^>]*>', r'[p.\1] ', s)
    s = re.sub(r'<gap[^>]*>.*?</gap>', '<<gap>>', s, flags=re.S)
    s = re.sub(r'<note[^>]*>(.*?)</note>', r' [margin: \1] ', s, flags=re.S)
    s = re.sub(r'<(item|p) n="(\w+)"[^>]*>', r'\n{\2} ', s)
    s = re.sub(r'<p rend="small"[^>]*>', '\n~ ', s)
    s = re.sub(r'</?(p|head|item|list|argument|label|row)\b[^>]*>', '\n', s)
    s = s.replace('<<gap>>', '\x00')
    s = html.unescape(re.sub(r'<[^>]+>', '', s)).replace('ſ', 's').replace('\x00', '<gap>')
    lines = [re.sub(r'\s+', ' ', l).strip() for l in re.split(r'\n(?=\n|\{|~ )|\n\s*\n', s)]
    out = '\n'.join(l for l in lines if l)
    return re.sub(r'\{(\w+)\}\n', r'{\1} ', out)

def run(src, tag):
    t = (R / 'tcp' / src).read_text()
    t = t[t.index('<body'):t.index('</body>')]
    ev = [(m.start(), m.group(1), m.group(2)) for m in
          re.finditer(r'<div n="(\w+)" type="(book|chapter)">', t)]
    if tag == 'w':
        a = t.index('type="prolegomena"'); a = t.index('>', a) + 1
        (OUT / 'w-0-00.txt').write_text(clean(t[a:ev[0][0]]))
    book = 0; n = 0
    for i, (pos, num, typ) in enumerate(ev):
        if typ == 'book': book = int(num); continue
        end = ev[i + 1][0] if i + 1 < len(ev) else len(t)
        (OUT / f'{tag}-{book}-{int(num):02d}.txt').write_text(clean(t[pos:end])); n += 1
    print(tag, n, 'chapters')

run('A96805.xml', 'w'); run('A25291.xml', 'a')
