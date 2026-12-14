import json
A=json.load(open('logs_Approval_HLP.json'))
for x in A:
    own='0x'+x['topics'][1][-40:]; sp='0x'+x['topics'][2][-40:]
    print(int(x['blockNumber'],16),own,sp,int(x['data'],16)/1e18)
