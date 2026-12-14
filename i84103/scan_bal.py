import json,urllib.request,time,os,sys
U="https://api.avax.network/ext/bc/C/rpc"
MC="0xcA11bde05977b3631167028862bE2a173976CA11"
TOKS=[("USDC","0xB97EF9Ef8734C71904D8002F8b6Bc66Dd9c48a6E"),("USDT","0x9702230A8Ea53601f5cD2dc00fDBc13d4dF4A8c7"),("DAI","0xd586E7F844cEa2F87f50152665BCbc2C279D8d70"),("WAVAX","0xB31f66AA3C1e785363F0875A1B74E27b85FD66c7"),("USDCE","0xA7D7079b0FEaD91F3e65f86E8915Cb59c1a4C664"),("WETHE","0x49D5c2BdFfac6CE2BFdB6640F4F80f226bc10AB")]
def w(x): return bytes.fromhex(format(x,'064x'))
def enc(calls):
    n=len(calls); base=32*n; offs=[]; els=b''; cur=base
    for t,ok,d in calls:
        e=w(int(t,16))+w(1 if ok else 0)+w(96)+w(len(d))+d+b'\x00'*((32-len(d)%32)%32)
        offs.append(cur); cur+=len(e); els+=e
    return w(32)+w(n)+b''.join(w(o) for o in offs)+els
def rpc(m,p,t=60):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(U,data=d,headers={"Content-Type":"application/json"}),timeout=t) as r: return json.loads(r.read())
        except Exception as e: time.sleep(1+k); err=str(e)[:100]
    return {"error":err}
def multicall(calls):
    data="0x82ad56cb"+enc(calls).hex()
    r=rpc("eth_call",[{"to":MC,"data":data},"latest"])
    if not isinstance(r.get("result"),str) or r["result"]=="0x": return None
    raw=bytes.fromhex(r["result"][2:])
    n=int.from_bytes(raw[32:64],'big'); base=64
    offs=[int.from_bytes(raw[64+i*32:96+i*32],'big') for i in range(n)]
    out=[]
    for o in offs:
        p=base+o
        ok=int.from_bytes(raw[p:p+32],'big')==1
        ln=int.from_bytes(raw[p+64:p+96],'big')
        v=int.from_bytes(raw[p+96:p+96+ln],'big') if (ln>0 and ok) else 0
        out.append((ok,v))
    return out
holders=json.load(open('holders.json')); logs=json.load(open('logs_Transfer_HLP.json'))
addrs=set()
for r in holders.get('HLP',[]): addrs.add(r['TokenHolderAddress'].lower())
for x in logs:
    addrs.add('0x'+x['topics'][1][-40:]); addrs.add('0x'+x['topics'][2][-40:])
addrs.discard('0x'+'0'*40); addrs=sorted(addrs)
res={}
print("addrs",len(addrs),flush=True)
CH=300
for i in range(0,len(addrs),CH):
    chunk=addrs[i:i+CH]
    calls=[]
    for a in chunk: calls.append((MC,True,bytes.fromhex("4d2301cc")+w(int(a,16))))
    for _,t in TOKS:
        for a in chunk: calls.append((t,True,bytes.fromhex("70a08231")+w(int(a,16))))
    out=multicall(calls)
    if out is None or len(out)!=len(calls):
        print("FAIL chunk",i,"got",None if out is None else len(out),flush=True); time.sleep(2); continue
    n=len(chunk)
    for j,a in enumerate(chunk):
        d={"native":out[j][1]}
        for k,(nm,_) in enumerate(TOKS): d[nm]=out[n*(k+1)+j][1]
        res[a]=d
json.dump(res,open('bal.json','w'))
print("DONE",len(res),flush=True)
