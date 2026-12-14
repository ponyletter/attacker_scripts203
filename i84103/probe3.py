import json,urllib.request,time
U="https://api.avax.network/ext/bc/C/rpc"
TOK={"USDC":"0xB97EF9Ef8734C71904D8002F8b6Bc66Dd9c48a6E","USDT":"0x9702230A8Ea53601f5cD2dc00fDBc13d4dF4A8c7","WAVAX":"0xB31f66AA3C1e785363F0875A1B74E27b85FD66c7","DAI":"0xd586E7F844cEa2F87f50152665BCbc2C279D8d70","HLP":"0xd9B993cfC1d563f166d6D3ae7332F3d2a6375B46"}
ADDRS=["0xab7f685fd770828e56d8cf548c7778ac80bc3291","0x48a8c94f087b373396357bd5448faa92de1e92fe","0xb1852d9c5e7ca5bd1e2ce067eb7c35b9d0d01ecd","0x699c3d71c76e57353e8b943b692f1d665e7661d1","0x9f7f46e18ac873c54bf84ae18deedb678eb3412c","0xb1e2b4abe7d160a166ac212f9d10ee318d51651a","0xdc76629a84dc6027ce03059311e606049a4716c4","0x50b1821da894fae8b85e04f75612fc2f2abb7826","0xf3fb5d289ca2801d50384dd939678dd5bef714cd","0x9c05c342c6d6614ac00f67ce9d14087c03501657","0x13acbdc4b27b8851c25f6900e98c81f7fb326509","0x063b1c18de80be75dfbeb1d7871329c24e2a64ae","0x35a1fdc78a0068d5cbd51e88ca16f25e41a1656a"]
def run(calls):
    out={}
    for i in range(0,len(calls),20):
        ch=calls[i:i+20]; d=json.dumps(ch).encode(); res=None
        for k in range(3):
            try:
                with urllib.request.urlopen(urllib.request.Request(U,data=d,headers={"Content-Type":"application/json"}),timeout=40) as r: res=json.loads(r.read()); break
            except Exception as e: time.sleep(1+k); err=str(e)[:80]
        if isinstance(res,list):
            for it in res: out[it["id"]]=it
        else: print("ERR chunk",i,str(res)[:100])
    return out
calls=[]; meta={}
for i,a in enumerate(ADDRS):
    for j,(m,p) in enumerate([("eth_getCode",[a,"latest"]),("eth_getBalance",[a,"latest"])]+[("eth_call",[{"to":t,"data":"0x70a08231"+"0"*24+a[2:]},"latest"]) for t in TOK.values()]):
        cid=len(calls); meta[cid]=(a,j); calls.append({"jsonrpc":"2.0","id":cid,"method":m,"params":p})
rm=run(calls)
agg={a:{"tokens":{}} for a in ADDRS}
for cid,(a,j) in meta.items():
    v=rm.get(cid,{}).get("result")
    if j==0: agg[a]["code"]=v
    elif j==1: agg[a]["native"]=int(v,16)/1e18 if v else None
    else:
        n=list(TOK)[j-2]; agg[a]["tokens"][n]=int(v,16)/1e18 if v and v!="0x" else 0
for a in ADDRS:
    d=agg[a]; print(a,"code",(len(d.get("code",""))//2-1),"native",round(d.get("native") or 0,4),{k:round(v,4) for k,v in d["tokens"].items() if v})
