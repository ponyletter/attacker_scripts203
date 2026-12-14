import re,sys
tbls=['wallets','configs','payment_gateways','platform_stores','connections','vendor_addresses','email_create_wallets','o_auth_metamasks','guardians']
s=open('/root/i82639/sql/demo.sql',encoding='utf-8',errors='replace').read()
for t in tbls:
    m=re.search(r'COPY public\.'+t+r' \((.*?)\) FROM stdin;\n(.*?)\n\\\.',s,re.S)
    if not m:
        print('##',t,'NO COPY'); continue
    cols=m.group(1); rows=m.group(2).split('\n')
    print('##',t,'rows=%d'%len(rows))
    print('  cols:',cols[:400])
    for r in rows[:2]: print('  S:',r[:500])
