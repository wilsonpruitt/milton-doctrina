import re,glob,sys
for c in sys.argv[1:]:
    for f in sorted(glob.glob(f'chunks/ddc-{c}.md')+glob.glob(f'chunks/ddc-{c}-?.md')):
        s=open(f).read().split('## la\n')[1].split('\n## ')[0]
        s=re.sub(r'<!-- p\.(\d+) -->',r'[\1]',s); s=re.sub(r'\[\^\w+\]','',s).replace('**','')
        s=re.sub(r'\*([^*]*)\*',lambda m:'‹'+(m.group(1) if len(m.group(1))<28 else m.group(1)[:16]+'…')+'›',s)
        print('=== MILTON',f[7:-3]); print(re.sub(r'\n+','\n',s))
