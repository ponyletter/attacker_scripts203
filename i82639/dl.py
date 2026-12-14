import aws,os,sys
os.makedirs('/root/i82639/dl',exist_ok=True)
for line in open('/root/i82639/getlist.txt'):
    k=line.strip()
    if not k: continue
    out='/root/i82639/dl/'+k.replace('/','__')
    aws.get('smartloyalty-backup',k,out)
