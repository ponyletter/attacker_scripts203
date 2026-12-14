import sys; sys.path.insert(0,'/root/i83553')
import aws
files=[('smartloyalty-backup','loyalty-sandbox-be-20260608/source/loyalty-be.bundle','/root/i83553/s3/loyalty-be.bundle')]
for b,k,o in files:
    try: aws.get(b,k,o)
    except Exception as e: print('ERR',k,type(e).__name__,str(e)[:150])
