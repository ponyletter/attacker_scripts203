import aws,os
os.makedirs('/root/i82639/sql',exist_ok=True)
L=[('backup-smartwallet-demo.sql','sql/demo.sql'),
   ('backup-smartloyalty-staging.sql','sql/staging.sql'),
   ('backup-wallet-blog-site.sql','sql/blog.sql'),
   ('loyalty-sandbox-be-20260608/p0/01_postgres_golang.dump','sql/golang.dump'),
   ('loyalty-sandbox-be-20260608/p0/01_postgres_pg_dumpall.sql.gz','sql/dumpall.sql.gz')]
for k,o in L:
    p='/root/i82639/'+o
    if os.path.exists(p) and os.path.getsize(p)>0: print('SKIP',p); continue
    aws.get('smartloyalty-backup',k,p)
