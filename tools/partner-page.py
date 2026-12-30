#!/usr/bin/env python3
"""Find the scan leaf of a phrase in a partner text on archive.org, using its page index.
   tools/partner-page.py <archive-id> <regex> [--get]   (--get saves the page image to raw/loci/pages/)"""
import sys,re,gzip,json,os,urllib.request,subprocess
A,rx=sys.argv[1:3]; R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../raw/loci/'); C=R+'idx/'; os.makedirs(C,exist_ok=True)
def get(suf):
    p=C+A+suf
    if not os.path.exists(p): urllib.request.urlretrieve(f'https://archive.org/download/{A}/{A}{suf}',p)
    return gzip.open(p).read()
t=get('_hocr_searchtext.txt.gz').decode(); ix=json.loads(get('_hocr_pageindex.json.gz'))
for n,e in enumerate(ix):
    pg=re.sub(r'-\s+','',t[e[0]:e[1]]).replace('ſ','s'); pg=re.sub(r'\s+',' ',pg)
    m=re.search(rx,pg)
    if m:
        print(f'leaf {n}: …{pg[max(0,m.start()-80):m.end()+80]}…  head: {pg[:60]}')
        if '--get' in sys.argv:
            o=R+f'pages/{A[-12:]}-n{n}.jpg'; subprocess.run(['curl','-sL','-o',o,f'https://archive.org/download/{A}/page/n{n}.jpg'])
            subprocess.run(['sips','-Z','1800',o],stdout=subprocess.DEVNULL); print(' ',os.path.normpath(o))
