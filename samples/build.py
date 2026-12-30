#!/usr/bin/env python3
"""Build samples/i-22-voices.html: Latin marked by voice | new translation | Sumner. Run from anywhere."""
import re, html, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
src = open('chunks/ddc-1-22.md').read()
def layer(h):
    s = src.split(f'## {h}\n')[1].split('\n## ')[0]
    s = re.sub(r'\s*<!--.*?-->\s*(?=\n|$)', '', s); s = re.sub(r'<!--.*?-->|\[\^\w+\]', '', s)
    return {int(n): re.sub(r'\*\*(.+?)\*\*', r'\1', t).strip() for n, t in re.findall(r'(?m)^\{¶(\d+)\} (.*(?:\n(?!\{¶|\n).*)*)', s)}
la, su = layer('la'), layer('en-sumner')
M = [(3,'A','JUSTIFICATIO et ADOPTIO'),(4,'A','SENTENTIA DEI'),(4,'W','GRATUITA'),(4,'W','PROPTER EJUS PLENISSIMAM SATISFACTIONEM PECCATIS'),(4,'A','ET MORTE'),
 (4,'W','ABSOLVUNTUR, ET JUSTI'),(4,'A','REPUTANTUR'),(8,'W','ut peccata nostra imputantur Christo, sic justitia'),(8,'W','Christi per fidem imputantur nobis'),
 (12,'W','tanquam per instrumentum quoddam'),(12,'O','ut vulgo docetur'),(13,'O','Nostri affirmant'),(13,'W','opera quidem effecta esse fidei non causas justificationis'),
 (13,'O','alii non sola fide justificari disputant'),(13,'O','respondetur a nostris'),(13,'W','illic loqui Jacobum de justificatione coram hominibus, non coram Deo'),
 (16,'W','Pontificiis æque absurdum videtur nos aliena justitia justos fieri, ac siquis alterius doctrina doctus diceretur: sed dispar est exemplorum ratio, cum homo homini non perinde sit'),
 (16,'W','ac fidelis Christo capiti suo.'),(16,'W','mortuorum et monachorum justitiam'),(16,'W','imputari'),(17,'O','Idem contendunt operibus suis justificari hominem'),
 (21,'A','pax demum oritur'),(21,'A','tranquillitas animi'),(21,'A','qua apostoli'),(21,'A','salutant')]
for n, v, t in M:
    assert la[n].count(t) == 1, (n, t, la[n].count(t))
    la[n] = la[n].replace(t, '{%s:%s}' % (v, t))
tr = {int(n): t for n, t in re.findall(r'(?m)^¶(\d+) (.*)$', open('samples/i-22-translation.md').read())}
assert set(la) == set(tr) == set(su) == set(range(1, 22))
notes = [l.rstrip('\n').split('\t') for l in open('samples/i-22-notes.tsv')]
assert sorted(int(x) for t in tr.values() for x in re.findall(r'\[\^(\d+)\]', t)) == [int(n) for n, _ in notes]
NAME = {'W': 'Wolleb', 'A': 'Ames', 'O': 'another party'}
def r(t, marks=True):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*(.+?)\*', r'<i>\1</i>', t)
    t = re.sub(r'\{([WAO]):(.+?)\}', lambda m: f'<span class="v {m.group(1)}" title="{NAME[m.group(1)]}">{m.group(2)}</span>', t)
    return re.sub(r'\[\^(\d+)\]', r'<sup><a href="#n\1" id="r\1">\1</a></sup>', t)
def share():
    c = dict(S=0, W=0, A=0, O=0, M=0)
    for t in la.values():
        for m in re.finditer(r'\*(.+?)\*|\{([WAO]):(.+?)\}|([^*{]+)', t):
            k = 'S' if m.group(1) else m.group(2) or 'M'
            c[k] += len(re.findall(r'[^\W\d_]{2,}', m.group(1) or m.group(3) or m.group(4)))
    return c
c = share(); tot = sum(c.values()); print({k: f'{v} ({100*v/tot:.0f}%)' for k, v in c.items()})
rows = ''.join(f'<section><b class="n">¶{n}</b><p lang="la">{r(la[n])}</p><p class="new">{r(tr[n])}</p><p class="s">{r(su[n])}</p></section>\n' for n in range(1, 22))
ns = ''.join(f'<li id="n{n}">{r(t)} <a href="#r{n}" aria-label="back to text">↩</a></li>\n' for n, t in notes)
open('samples/i-22-voices.html', 'w').write(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>I.xxii by voice: a sample</title><style>
:root{{--ink:#23201b;--paper:#faf6ec;--rule:#d9cfb8;--w:#1f5a8a;--a:#9a4a12;--o:#5d6b2f}}
body{{margin:0;background:var(--paper);color:var(--ink);font:17px/1.6 "EB Garamond",Garamond,"Hoefler Text",Georgia,serif}}
main{{max-width:1500px;margin:auto;padding:28px 24px 60px}}h1{{font-size:30px;font-weight:500;margin:0 0 6px}}.lead{{max-width:70ch;margin:0 0 14px}}
.key{{position:sticky;top:0;background:var(--paper);border-block:1px solid var(--rule);padding:8px 0;display:flex;flex-wrap:wrap;gap:6px 22px;font-size:16px;z-index:1}}
section,.head{{display:grid;grid-template-columns:3em 1fr 1fr 1fr;gap:0 26px;border-bottom:1px solid var(--rule);padding:12px 0}}
.head{{font-size:16px;font-style:italic;padding-bottom:4px}}p{{margin:0;overflow-wrap:break-word}}[lang=la]{{font-feature-settings:"locl" 0}}.n{{font-weight:400;font-size:15px;opacity:.7}}.new{{font-size:18px}}.s{{opacity:.85}}
sup{{line-height:0;font-size:.7em}}a{{color:inherit}}
body:has(#t:checked) .W{{color:var(--w);border-bottom:2px solid var(--w)}}body:has(#t:checked) .A{{color:var(--a);border-bottom:2px dotted var(--a)}}body:has(#t:checked) .O{{color:var(--o);border-bottom:2px dashed var(--o)}}
ol{{max-width:80ch;padding-left:1.4em}}li{{margin:6px 0}}h2{{font-weight:500;font-size:22px;margin:30px 0 4px}}
@media(max-width:900px){{section{{grid-template-columns:1fr;gap:10px}}.head{{display:none}}p::before{{display:block;font-size:14px;font-style:italic;opacity:.75}}p[lang]::before{{content:"Milton"}}.new::before{{content:"New translation"}}.s::before{{content:"Sumner, 1825"}}.lead::before{{content:none!important}}}}
</style></head><body><main><h1>De Doctrina Christiana I.xxii, On Justification</h1>
<p class="lead">A sample of the text marked by voice. The marks show shared <em>wording</em> only; borrowed ideas are in the notes. Sumner's column is unmarked, as readers have always had it. Draft translation, not yet reviewed.</p>
<div class="key"><label><input type="checkbox" id="t" checked> Show voices</label><span>Unmarked: Milton</span><span class="v W">Wolleb</span><span class="v A">Ames</span><span class="v O">Another party, reported</span><i>Scripture</i></div>
<div class="head"><span></span><span>Milton's Latin</span><span>New translation</span><span>Sumner, 1825</span></div>
{rows}<h2>Notes</h2><ol>
{ns}</ol></main></body></html>''')
