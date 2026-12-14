import json,urllib.request
U="https://api.avax.network/ext/bc/C/rpc"
MC="0xcA11bde05977b3631167028862bE2a173976CA11"
HLP="0xd9B993cfC1d563f166d6D3ae7332F3d2a6375B46"
EOA="0xdc270a46504ada2aae6252e076d260cd76e537b8"
def w(x): return bytes.fromhex(format(x,'064x'))
def enc(calls):
    n=len(calls); base=32*n; offs=[]; els=b''; cur=base
    for t,ok,d in calls:
        e=w(int(t,16))+w(1 if ok else 0)+w(96)+w(len(d))+d+b'\x00'*((32-len(d)%32)%32)
        offs.append(cur); cur+=len(e); els+=e
    return w(32)+w(n)+b''.join(w(o) for o in offs)+els
def rpc(m,p):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
    with urllib.request.urlopen(urllib.request.Request(U,data=d,headers={"Content-Type":"application/json"}),timeout=40) as r: return json.loads(r.read())
calls=[(MC,True,bytes.fromhex("4d2301cc")+w(int(EOA,16))),
       (HLP,True,bytes.fromhex("70a08231")+w(int(EOA,16)))]
data="0x82ad56cb"+enc(calls).hex()
print("bytes",len(data)//2-1)
r=rpc("eth_call",[{"to":MC,"data":data},"latest"])
print(str(r)[:600])
