import re
for fn in ['demo.sql','staging.sql']:
    s=open('/root/i82639/sql/'+fn,'r',encoding='utf-8',errors='replace').read()
    for tbl in ['eoas','email_create_wallets','o_auth_metamasks','guardians','address_books','wallets']:
        m=re.search(r'CREATE TABLE public\.'+tbl+r'\s*\((.*?)\n\);',s,re.S)
        if m: print('###',fn,tbl,'\n',m.group(1)[:900],'\n')
    for tbl in ['eoas','email_create_wallets','o_auth_metamasks']:
        c=re.search(r'COPY public\.'+tbl+r' \((.*?)\) FROM stdin;\n(.*?)\n\\\.',s,re.S)
        if c:
            lines=c.group(2).split('\n')
            print('COPY',fn,tbl,'cols=',c.group(1)[:250],'rows=',len(lines))
            for l in lines[:3]: print('  ',l[:300])
