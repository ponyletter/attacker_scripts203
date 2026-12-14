import json
L=json.load(open('logs_Transfer_HLP.json'))
zero='0x0000000000000000000000000000000000000000000000000000000000000000'
o=[x for x in L if x['topics'][1]!=zero]
print("non-mint",len(o))
for x in o[:80]:
    f='0x'+x['topics'][1][-40:]; t='0x'+x['topics'][2][-40:]
    print(int(x['blockNumber'],16),f,t,int(x['data'],16)/1e18,x['transactionHash'][:12])
A=json.load(open('logs_Approval_HLP.json'))
print("== approvals",len(A))
for x in A:
    own='0x'+x['topics'][1][-40:]; sp='0x'+x['topics'][2][-40:]
    print(int(x['blockNumber'],16),x['address'],own,sp,int(x['data'],16)/1e18)
