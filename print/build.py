#!/usr/bin/env python3
"""Reading copies of the new translation: print/out/volume-1.html, -2, -3. English with voices and notes; the Latin on request."""
import re,html,os,glob,sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); sys.path.insert(0,'print')
from check import latin,tsv
os.makedirs('print/out',exist_ok=True)
TITLE=dict(l.rstrip('\n').split('\t') for l in open('print/titles.tsv')); NAME={'W':'Wolleb','A':'Ames','O':'another party'}
ROM=lambda n:''.join(('x'*(n//10),['','i','ii','iii','iv','v','vi','vii','viii','ix'][n%10]))
def q(t):  # straight quotes to curly
    t=re.sub(r'(^|[\s(\[—*{:>])"',r'\1“',t); t=t.replace('"','”'); t=re.sub(r"(^|[\s(\[—*“>])'",r'\1‘',t); return t.replace("'",'’')
def r(t,s):
    t=q(html.escape(t,quote=False)); t=re.sub(r'\*(.+?)\*',r'<i>\1</i>',t)
    t=re.sub(r'\{([WAO])(\d*):(.+?)\}',lambda m:(f'<a href="#{s}n{m[2]}"' if m[2] else '<span')+f' class="v {m[1]}">{m[3]}</'+('a>' if m[2] else 'span>'),t)
    return re.sub(r'\[\^(\d+)\]',rf'<sup><a href="#{s}n\1" id="{s}r\1">\1</a></sup>',t)
def quote(v,c,l,e):
    h=lambda x:re.sub(r'\[\[(.+?)\]\]',rf'<span class="v {v}">\1</span>',q(html.escape(x,quote=False)))
    return f'<blockquote><cite>{html.escape(c)}</cite><div>{h(e)}</div><div lang="la">{h(l)}</div></blockquote>'
def pre():
    P=open('samples/preface-voices.md').read().strip().split('\n\n')
    return f'<details class="pre"><summary>{P[0][3:]}</summary>'+''.join('<p>'+re.sub(r'\*(.+?)\*',r'<i>\1</i>',q(html.escape(p,quote=False)))+'</p>' for p in P[1:])+'</details>'
CSS=''':root{--ink:#23201b;--paper:#faf6ec;--rule:#d9cfb8;--w:#1f5a8a;--a:#9a4a12;--o:#5d6b2f}
body{margin:0;background:var(--paper);color:var(--ink);font:19px/1.6 "EB Garamond",Garamond,"Hoefler Text",Georgia,serif}main{max-width:40em;margin:auto;padding:24px 18px 80px}
h1{font-size:32px;font-weight:500;margin:0 0 4px;text-wrap:balance}h2{font-size:26px;font-weight:500;line-height:1.25;margin:64px 0 18px;text-wrap:balance}h2 small{display:block;font-size:17px;font-style:italic;opacity:.75}h3{font-weight:400;font-style:italic;font-size:17px;opacity:.75;text-align:center;margin:36px 0}
.lead{opacity:.85}.pn{font-size:14px;opacity:.6;margin-right:.4em}.p{margin:0 0 14px;overflow-wrap:break-word}.la{display:none;font-size:16px;opacity:.85;border-left:3px solid var(--rule);padding-left:12px;margin:0 0 18px}body:has(#l:checked) .la{display:block}
.key{position:sticky;top:0;background:var(--paper);border-block:1px solid var(--rule);padding:8px 0;display:flex;flex-wrap:wrap;gap:4px 18px;font-size:16px;z-index:1}
sup{line-height:0;font-size:.7em}a{color:inherit}.v{text-decoration:none}body:has(#t:checked) .W{border-bottom:2px solid var(--w);color:var(--w)}body:has(#t:checked) .A{border-bottom:2px dotted var(--a);color:var(--a)}body:has(#t:checked) .O{border-bottom:2px dashed var(--o);color:var(--o)}
.notes{font-size:16px;border-left:3px solid var(--rule);padding-left:12px;margin:0 0 20px}.note{margin:8px 0;scroll-margin-top:110px}.note:target{background:#f1e8d0}sup a{scroll-margin-top:130px}blockquote{margin:6px 0 10px 12px}cite{font-size:14px;opacity:.75;display:block}blockquote [lang=la]{font-style:italic;font-size:15px}
summary{font-size:20px;cursor:pointer;margin:10px 0}nav a{display:block;margin:7px 0}'''
S=sorted(os.path.basename(f)[:-3] for f in glob.glob('print/en/*.md'))
VOL=[('1','The Epistle, and Book 1, Chapters 1–13',[s for s in S if s<'1-14']),('2','Book 1, Chapters 14–33',[s for s in S if '1-14'<=s<'2']),('3','Book 2',[s for s in S if s>='2'])]
for v,sub,ss in VOL:
    body=[];toc=[];last='';part=0
    for s in ss:
        ch=s[:4]
        if ch!=last:
            last=ch;part=1; b,c=int(ch[0]),int(ch[2:]); lab='The Epistle' if b==0 else f'Book {b}, Chapter {c}'
            body.append(f'<h2 id="c{ch}"><small>{lab}</small>{html.escape(q(TITLE[ch]))}</h2>'); toc.append(f'<a href="#c{ch}">{"" if b==0 else str(c)+". "}{html.escape(q(TITLE[ch]))}</a>')
        else: part+=1
        if s[4:]: body.append(f'<h3>Part {part}</h3>')
        en=re.findall(r'(?m)^¶(\d+) (.*)$',open(f'print/en/{s}.md').read()); la=latin(s); N=dict(tsv(f'print/en/{s}.notes.tsv',2)); Q=tsv(f'print/en/{s}.sources.tsv',5); M=tsv(f'print/en/{s}.la.tsv',3)
        for n,k,p in M: la[n]=la[n].replace(p,'{%s:%s}'%(k,p))
        for n,t in en:
            body.append(f'<p class="p"><span class="pn">{n}</span>{r(t,s)}</p><p class="la" lang="la">{r(la[n],s)}</p>')
            ks=re.findall(r'\[\^(\d+)\]',t)
            if ks: body.append('<div class="notes">'+''.join(f'<div class="note" id="{s}n{k}"><a href="#{s}r{k}">{k}</a> {r(N[k],s)}'+''.join(quote(*x[1:]) for x in Q if x[0]==k)+'</div>' for k in ks)+'</div>')
    out=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Milton, On Christian Doctrine, Volume {v} (draft)</title><style>{CSS}</style></head><body><main>
<h1>John Milton, On Christian Doctrine</h1><p class="lead">Volume {v}. {sub}. A new translation from the Latin of 1825. Draft for the editor; not for circulation.</p>{pre()}<details><summary>Contents</summary><nav>{''.join(toc)}</nav></details>
<div class="key"><label><input type="checkbox" id="t" checked> Voices</label><label><input type="checkbox" id="l"> Latin</label><span class="v W">Wolleb</span><span class="v A">Ames</span><span class="v O">Another party</span><i>Scripture</i></div>
{''.join(body)}</main></body></html>'''
    open(f'print/out/volume-{v}.html','w').write(out); ids=set(re.findall(r'id="([\w-]+)"',out)); bad=[x for x in re.findall(r'href="#([\w-]+)"',out) if x not in ids]
    print('volume',v,len(toc),'chapters',len(out)//1024,'KB','broken links:',bad[:5])
