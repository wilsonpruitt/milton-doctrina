import re,html,sys
import os; R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../raw/loci/xml/')
for a in sys.argv[1:]:
    t,p=a[0],a[1:]; f,o=(('w1642',5) if t=='w' else ('a1629',11))
    P=re.split(r'<OBJECT ',open(R+f+'.xml').read())[1:]
    lo,hi=(p.split('-')+[p])[:2]
    for q in range(int(lo),int(hi)+1):
        s=' '.join(html.unescape(x) for x in re.findall(r'<WORD[^>]*>([^<]*)',P[q+o])).replace('ſ','s')
        print(f'[{t}{q}]',re.sub(r'(\w)[-=] (\w)',r'\1\2',s),'\n')
