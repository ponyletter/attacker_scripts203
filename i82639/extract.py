import re
out=open('/root/i82639/eoas_demo.tsv','w')
for fn in ['demo.sql']:
    s=open('/root/i82639/sql/'+fn,'r',encoding='utf-8',errors='replace').read()
    m=re.search(r'COPY public\.eoas \((.*?)\) FROM stdin;\n(.*?)\n\\\.',s,re.S)
    rows=m.group(2).split('\n')
    print(fn,'eoas rows',len(rows))
    for l in rows:
        p=l.split('\t')
        if len(p)>=3: out.write(p[1]+'\t'+p[2]+'\t'+(p[3] if len(p)>3 else '')+'\t'+(p[4] if len(p)>4 else '')+'\n')
out.close()
# counts of types
import collections
c=collections.Counter(open('/root/i82639/eoas_demo.tsv').read().splitlines().__iter__().__length_hint__() and [])
