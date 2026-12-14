import json,urllib.request,time
U="https://api.avax.network/ext/bc/C/rpc"
MC="0xcA11bde05977b3631167028862bE2a173976CA11"
def w(x): return format(x,"064x").encode()
def enc_calls(calls):
    elems=b''; offs=[]
    base=32*len(calls)
    cur=base
    for (t,allow,data) in calls:
        e=(w(int(t,16))+w(1 if allow else 0)+w(96)+w(len(data))+data+b'\x00'*((32-len(data)%32)%32))
        offs.append(cur); cur+=len(e); elems+=e
    return w(32)+w(len(calls))+b''.join(w(o) for o in offs)+elems
def rpc(m,p,t=60):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
    for k in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(U,data=d,headers={"Content-Type":"application/json"}),timeout=t) as r: return json.loads(r.read())
        except Exception as e: time.sleep(1+k); err=str(e)[:100]
    return {"error":err}
def multicall(calls):
    data=("0x82ad56cb"+enc_calls(calls).hex())
    r=rpc("eth_call",[{"to":MC,"data":data},"latest"])
    if not isinstance(r.get("result"),str) or r["result"]=="0x": print("MCERR",str(r)[:200]); return None
    raw=bytes.fromhex(r["result"][2:])
    # decode aggregate3 returns (bool success, bytes returnData)[]
    n=int.from_bytes(raw[32:64],'big')
    offs=[int.from_bytes(raw[64+i*32:96+i*32],'big') for i in range(n)]
    out=[]
    base=64
    for o in offs:
        p=base+o
        ok=int.from_bytes(raw[p:p+32],'big')==1
        ln=int.from_bytes(raw[p+32:p+64],'big')
        b=raw[p+64:p+64+ln]
        out.append((ok,b))
    return out
TOK={"USDC":"0xB97EF9Ef8734C71904D8002F8b6Bc66Dd9c48a6E","HLP":"0xd9B993cfC1d563f166d6D3ae7332F3d2a6375B46"}
ADDRS=["0xdc270a46504ada2aae6252e076d260cd76e537b8","0x50b1821da894fae8b85e04f75612fc2f2abb7826"]
calls=[(a,True,b"") for a in ADDRS]
calls=[(a,True,bytes.fromhex("4d2301cc")+w(int(a,16))) for a in ADDRS]  # getEthBalance(address)?? arg is address -> word
calls+=[(TOK["HLP"],True,bytes.fromhex("70a08231")+w(int(a,16))) for a in ADDRS]
res=multicall(calls)
print(res)
