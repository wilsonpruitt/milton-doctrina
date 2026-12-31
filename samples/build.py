#!/usr/bin/env python3
"""Build samples/i-22-voices.html and ii-17-voices.html: Latin marked by voice | new translation | Sumner. Run from anywhere."""
import re, html, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
def layer(src, h, split):
    s = src.split(f'## {h}\n')[1].split('\n## ')[0]
    s = re.sub(r'\s*<!--.*?-->\s*(?=\n|$)', '', s); s = re.sub(r'<!--.*?-->|\[\^\w+\]', '', s)
    d = {n: re.sub(r'\s+', ' ', re.sub(r'\*\*(.+?)\*\*', r'\1', t)).strip() for n, t in re.findall(r'(?m)^\{¶(\d+)\} (.*(?:\n(?!\{¶|\n).*)*)', s)}
    for n, starts in split.items():  # show one paragraph in steps: 16 -> 16a, 16b ...
        t = d.pop(n); at = [0] + [t.index(x) for x in starts] + [len(t)]; assert at == sorted(at)
        for i in range(len(at) - 1): d[n + 'abcdefgh'[i]] = t[at[i]:at[i+1]].strip()
    return d
NAME = {'W': 'Wolleb', 'A': 'Ames', 'O': 'another party'}
def r(t, marks=True):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*(.+?)\*', r'<i>\1</i>', t)
    t = re.sub(r'\{([WAO])(\d*):(.+?)\}', lambda m: (f'<a href="#n{m.group(2)}"' if m.group(2) else '<span') + f' class="v {m.group(1)}" title="{NAME[m.group(1)]}">{m.group(3)}</' + ('a>' if m.group(2) else 'span>'), t)
    return re.sub(r'\[\^(\d+)\]', r'<sup><a href="#n\1" id="r\1">\1</a></sup>', t)
def quote(v, cite, lat, en):
    h = lambda x: re.sub(r'\[\[(.+?)\]\]', rf'<span class="v {v}">\1</span>', html.escape(x, quote=False))
    return f'<blockquote class="q{v}"><cite>{html.escape(cite)}</cite><div>{h(en)}</div><div lang="la">{h(lat)}</div></blockquote>'
def build(slug, chunk, ref, title, M, split={}, su_split={}, labels={}, lead=''):
    src = open(chunk).read(); la, su = layer(src, 'la', split), layer(src, 'en-sumner', su_split)
    assert all(' ' in t for _, _, t in M)  # phrases only, never one word
    for n, v, t in M:
        assert la[n].count(t) == 1, (n, t, la[n].count(t))
        la[n] = la[n].replace(t, '{%s:%s}' % (v, t))
    tr = {n: t for n, t in re.findall(r'(?m)^¶(\w+) (.*)$', open(f'samples/{slug}-translation.md').read())}
    assert set(tr) <= set(la) and set(tr) <= set(su)
    if not split: assert set(la) == set(tr) == set(su)
    notes = [l.rstrip('\n').split('\t') for l in open(f'samples/{slug}-notes.tsv')]
    assert sorted(int(x) for t in tr.values() for x in re.findall(r'\[\^(\d+)\]', t)) == [int(n) for n, _ in notes]
    src_rows = [l.rstrip('\n').split('\t') for l in open(f'samples/{slug}-sources.tsv')]
    def share():
        c = dict(S=0, W=0, A=0, O=0, M=0)
        for n in tr:
            t = la[n]
            for m in re.finditer(r'\*(.+?)\*|\{([WAO])\d*:(.+?)\}|([^*{]+)', t):
                k = 'S' if m.group(1) else m.group(2) or 'M'
                c[k] += len(re.findall(r'[^\W\d_]{2,}', m.group(1) or m.group(3) or m.group(4)))
        return c
    c = share(); tot = sum(c.values()); print({k: f'{v} ({100*v/tot:.0f}%)' for k, v in c.items()})
    note = dict(notes)
    def under(n):
        ks = re.findall(r'\[\^(\d+)\]', tr[n])
        if not ks: return ''
        return '<div class="notes">' + ''.join(f'<div class="note" id="n{k}"><a href="#r{k}" aria-label="back to text">{k}</a> {r(note[k])}' + ''.join(quote(*s[1:]) for s in src_rows if s[0] == k) + '</div>' for k in ks) + '</div>'
    lab = lambda n: f' <i>{labels[n]}</i>' if n in labels else ''
    rows = ''.join(f'<section><b class="n">¶{n}{lab(n)}</b><p lang="la">{r(la[n])}</p><p class="new">{r(tr[n])}</p><p class="s">{r(su[n])}</p>{under(n)}</section>\n' for n in tr)
    open(f'samples/{slug}-voices.html', 'w').write(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{ref} by voice: a sample</title><style>
:root{{--ink:#23201b;--paper:#faf6ec;--rule:#d9cfb8;--w:#1f5a8a;--a:#9a4a12;--o:#5d6b2f}}
body{{margin:0;background:var(--paper);color:var(--ink);font:17px/1.6 "EB Garamond",Garamond,"Hoefler Text",Georgia,serif}}
main{{max-width:1500px;margin:auto;padding:28px 24px 60px}}h1{{font-size:30px;font-weight:500;margin:0 0 6px}}.lead{{max-width:70ch;margin:0 0 14px}}
.key{{position:sticky;top:0;background:var(--paper);border-block:1px solid var(--rule);padding:8px 0;display:flex;flex-wrap:wrap;gap:6px 22px;font-size:16px;z-index:1}}
section,.head{{display:grid;grid-template-columns:{'6.5em' if labels else '3em'} 1fr 1fr 1fr;gap:0 26px;border-bottom:1px solid var(--rule);padding:12px 0}}
.head{{font-size:16px;font-style:italic;padding-bottom:4px}}p{{margin:0;overflow-wrap:break-word}}[lang=la]{{font-feature-settings:"locl" 0}}.n{{font-weight:400;font-size:15px;opacity:.75;overflow-wrap:normal}}.new{{font-size:18px}}.s{{opacity:.85}}
sup{{line-height:0;font-size:.7em}}a{{color:inherit}}
body:has(#t:checked) .W{{color:var(--w);border-bottom:2px solid var(--w)}}body:has(#t:checked) .A{{color:var(--a);border-bottom:2px dotted var(--a)}}body:has(#t:checked) .O{{color:var(--o);border-bottom:2px dashed var(--o)}}
.v{{text-decoration:none}}.notes{{grid-column:2/-1;max-width:85ch;font-size:16px;border-left:3px solid var(--rule);padding-left:14px;margin-top:12px}}.note{{margin:8px 0;scroll-margin-top:120px}}.note:target{{background:#f1e8d0}}sup a{{scroll-margin-top:140px}}
blockquote{{margin:6px 0 10px 14px}}blockquote cite{{font-size:14px;opacity:.75;display:block}}blockquote [lang=la]{{font-style:italic;font-size:15px}}
@media(max-width:900px){{section{{grid-template-columns:1fr;gap:10px}}.notes{{grid-column:1}}.head{{display:none}}p::before{{display:block;font-size:14px;font-style:italic;opacity:.75}}p[lang]::before{{content:"Milton"}}.new::before{{content:"New translation"}}.s::before{{content:"Sumner, 1825"}}.lead::before{{content:none!important}}}}
</style></head><body><main><h1>De Doctrina Christiana {ref}, {title}</h1>
<p class="lead">A sample of the text marked by voice. A coloured phrase opens its note, just below the paragraph, where the source's whole sentence is given with the shared words marked. Single borrowed words are marked only there. Sumner's column is unmarked, as readers have always had it. Draft translation, not yet reviewed.{lead}</p>
<div class="key"><label><input type="checkbox" id="t" checked> Show voices</label><span>Unmarked: Milton</span><span class="v W">Wolleb</span>{'<span class="v A">Ames</span>' if c['A'] else ''}{'<span class="v O">Another party, reported</span>' if c['O'] else ''}<i>Scripture</i></div>
<div class="head"><span></span><span>Milton's Latin</span><span>New translation</span><span>Sumner, 1825</span></div>
{rows}</main></body></html>''')
M1 = [('3','A1','JUSTIFICATIO et ADOPTIO'),('4','A3','SENTENTIA DEI GRATUITA'),('4','W3','PROPTER EJUS PLENISSIMAM SATISFACTIONEM'),('4','A3','PECCATIS ET MORTE ABSOLVUNTUR'),
 ('8','W7','ut peccata nostra imputantur Christo, sic justitia'),('8','W7','Christi per fidem imputantur nobis'),
 ('12','W8','tanquam per instrumentum quoddam'),('12','O8','ut vulgo docetur'),('13','O9','Nostri affirmant'),('13','W9','opera quidem effecta esse fidei non causas justificationis'),
 ('13','O','alii non sola fide justificari disputant'),('13','O10','respondetur a nostris'),('13','W10','illic loqui Jacobum de justificatione coram hominibus, non coram Deo'),
 ('16','W13','Pontificiis æque absurdum videtur nos aliena justitia justos fieri, ac siquis alterius doctrina doctus diceretur: sed dispar est exemplorum ratio, cum homo homini non perinde sit'),
 ('16','W13','ac fidelis Christo capiti suo.'),('16','W13','mortuorum et monachorum justitiam'),('17','O','Idem contendunt operibus suis justificari hominem'),
 ('21','A15','tranquillitas animi')]
build('i-22', 'chunks/ddc-1-22.md', 'I.xxii', 'On Justification', M1)
M2 = [('15','W3','obedientia in rebus illicitis'),('16a','W4','magistratibus non tantum piis, sed etiam tyrannis'),('16b','W5','1 Pet. ii. 13.'),('16c','W6','ex v. 18. de servis'),
 ('16d','W7','Israelitis porro Pharaoni obtemperantibus'),('16e','W8','Danielis captivi exemplum'),('16f','W9','in rebus licitis')]
build('ii-17', 'chunks/ddc-2-17.md', 'II.xvii ¶¶13–16', 'Must Tyrants Be Obeyed?', M2,
 split={'16': ['Locus enim iste', 'quod autem ex v. 18', 'De Israelitis porro', 'Postremo Danielis', 'Verum in rebus']},
 su_split={'16': ['For with regard to 1 Pet', 'The eighteenth verse', 'As for the obedience', 'The conduct of Daniel', 'That it may be the part']},
 labels={'16a': 'The claim', '16b': 'First proof, answered', '16c': 'Second proof, answered', '16d': 'Third proof, answered', '16e': 'Fourth proof, answered', '16f': 'What Milton grants'},
 lead=' Paragraph 16 is one paragraph in Milton; the steps and their labels are ours.')
