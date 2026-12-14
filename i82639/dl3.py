import aws,os
os.makedirs('/root/i82639/vol',exist_ok=True)
for k,o in [('loyalty-sandbox-be-20260608/p0/02_vol_loyalty-be-mobile_postgres.tgz','vol/mobile_pg.tgz'),
            ('loyalty-sandbox-be-20260608/p0/07_legacy_db-loyalty_postgresql.tgz','vol/legacy_pg.tgz')]:
    aws.get('smartloyalty-backup',k,'/root/i82639/'+o)
