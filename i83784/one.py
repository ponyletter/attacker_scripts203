
import json,urllib.request,ssl
C=ssl.create_default_context(); R='https://avalanche-c-chain-rpc.publicnode.com'
def rpc(m,p):
    q=json.dumps({'jsonrpc':'2.0','id':1,'method':m,'params':p}).encode()
    req=urllib.request.Request(R,data=q,headers={'Content-Type':'application/json'})
    return json.loads(urllib.request.urlopen(req,context=C,timeout=30).read())
A='0xb60f4a50281a7c8293a945b180006096ea94bf95'
print('chainId',rpc('eth_chainId',[]).get('result'))
print('code',len(rpc('eth_getCode',[A,'latest']).get('result','0x')))
print('bal',int(rpc('eth_getBalance',[A,'latest']).get('result','0x0'),16))
# guardianCount/owners on it
for name,data in [('owner','0x8da5cb5b'),('gcount','0x54387ad7'),('guards','0x0665f04b')]:
    print(name, rpc('eth_call',[{'to':A,'data':data},'latest']))
