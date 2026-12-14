import re
for fn in ['demo.sql','staging.sql']:
    s=open('/root/i82639/sql/'+fn,'r',encoding='utf-8',errors='replace').read()
    m=re.search(r'CREATE TABLE public\.eoas\s*\((.*?)\n\);',s,re.S)
    print('###',fn,'eoas schema:', (m.group(1)[:600] if m else 'NONE'))
    m=re.search(r'COPY public\.eoas \((.*?)\) FROM stdin;\n(.*?)\n\\\.',s,re.S)
    if m:
        lines=m.group(2).split('\n'); print(' cols=',m.group(1)[:200],'rows=',len(lines))
        for l in lines[:3]: print(' SAMPLE',l[:250])
    else:
        # maybe INSERT style
        ins=re.findall(r"INSERT INTO public\.eoas[^;]{0,300};",s)[:2]
        print(' INSERT sample',ins)
