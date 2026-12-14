import json,urllib.request,time
U="https://api.avax.network/ext/bc/C/rpc"
TOK={"USDC":"0xB97EF9Ef8734C71904D8002F8b6Bc66Dd9c48a6E","USDT":"0x9702230A8Ea53601f5cD2dc00fDBc13d4dF4A8c7","WAVAX":"0xB31f66AA3C1e785363F0875A1B74E27b85FD66c7","DAI":"0xd586E7F844cEa2F87f50152665BCbc2C279D8d70","HLP":"0xd9B993cfC1d563f166d6D3ae7332F3d2a6375B46"}
ADDRS=["0xab7f685fd770828e56d8cf548c7778ac80bc3291","0x48a8c94f087b373396357bd5448faa92de1e92fe","0xb1852d9c5e7ca5bd1e2ce067eb7c35b9d0d01ecd","0x699c3d71c76e57353e8b943b692f1d665e7661d1","0x9f7f46e18ac873c54bf84ae18deedb678eb3412c","0xb1e2b4abe7d160a166ac212f9d10ee318d51651a","0xdc76629a84dc6027ce03059311e606049a4716c4","0x50b1821da894fae8b85e04f75612fc2f2abb7826","0xf3fb5d289ca2801d50384dd939678dd5bef714cd","0x9c05c342c6d6614ac00f67ce9d14087c03501657","0x13acbdc4b27b8851c25f6900e98c81f7fb326509","0x063b1c18de80be75dfbeb1d7871329c24e2a64ae","0x35a1fdc78a0068d5cbd51e88ca16f25e41a1656a"]
def batch(calls,t=40):
    d=json.dumps(calls).encode()
    for k in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(U,data=d,headers={"Content-Type":"application/json"}),timeout=t) as r: return json.loads(r.read())
        except Exception as e: time.sleep(1+k); err=str(e)[:100]
    return {"error":err}
calls=[]
for i,a in enumerate(ADDRS):
    calls.append({"jsonrpc":"2.0","id":i,"method":"eth_getCode","params":[a,"latest"]})
    calls.append({"jsonrpc":"2.0","id":1000+i,"method":"eth_getBalance","params":[a,"latest"]})
    for j,(n,t) in enumerate(TOK.items()):
        calls.append({"jsonrpc":"2.0","id":2000+i*10+j,"method":"eth_call","params":[{"to":t,"data":"0x70a08231"+"0"*24+a[2:]},"latest"]})
res=batch(calls)
rm={it["id"]:it for it in res} if isinstance(res,list) else {}
for i,a in enumerate(ADDRS):
    c=rm.get(i,{}).get("result","")
    nb=int(rm.get(1000+i,{}).get("result","0x0"),16)/1e18
    tk={}
    for j,(n,t) in enumerate(TOK.items()):
        v=rm.get(2000+i*10+j,{}).get("result")
        if v and v not in ("0x",""): tk[n]=int(v,16)/1e18
    print(a,"code",(len(c)//2-1 if c.startswith("0x") else c),"native",round(nb,4),"tokens",{k:round(v,4) for k,v in tk.items() if v},flush=True)
