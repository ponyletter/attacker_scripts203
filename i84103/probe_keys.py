import json,urllib.request,time
AV="https://avax-mainnet.g.alchemy.com/v2/KV-1qzNClgdmikQ1q25lL"
ADDRS=["0xdc270a46504ada2aae6252e076d260cd76e537b8","0xb1852d9c5e7ca5bd1e2ce067eb7c35b9d0d01ecd","0x48a8c94f087b373396357bd5448faa92de1e92fe","0x35a1fdc78a0068d5cbd51e88ca16f25e41a1656a","0x699c3d71c76e57353e8b943b692f1d665e7661d1","0x9f7f46e18ac873c54bf84ae18deedb678eb3412c","0xb1e2b4abe7d160a166ac212f9d10ee318d51651a","0xab7f685fd770828e56d8cf548c7778ac80bc3291","0x13acbdc4b27b8851c25f6900e98c81f7fb326509","0x063b1c18de80be75dfbeb1d7871329c24e2a64ae","0x50b1821da894fae8b85e04f75612fc2f2abb7826","0xf3fb5d289ca2801d50384dd939678dd5bef714cd","0x9c05c342c6d6614ac00f67ce9d14087c03501657","0xdc76629a84dc6027ce03059311e606049a4716c4","0x24a54c43701a92935BA14F8c3cC1Ce82dcF70AA0","0x321c3dbba5a363f1d660fe2c1bbe4a8e8f8880ff","0xd03827055da3e847abd2d59b9ca74a8897a1fabb"]
def rpc(m,p,t=40):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
    for k in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(AV,data=d,headers={"Content-Type":"application/json"}),timeout=t) as r: return json.loads(r.read())
        except Exception as e: time.sleep(1+k); err=str(e)[:100]
    return {"error":err}
def sget(u,t=50):
    for k in range(3):
        try:
            with urllib.request.urlopen(u,timeout=t) as r: return json.loads(r.read())
        except Exception as e: time.sleep(1+k); err=str(e)[:100]
    return {"status":"0","error":err}
for a in ADDRS:
    c=rpc("eth_getCode",[a,"latest"]).get("result","")
    n=int(rpc("eth_getBalance",[a,"latest"]).get("result","0x0"),16)/1e18
    d=sget(f"https://api.snowtrace.io/api?module=account&action=addresstokenbalance&address={a}")
    toks=d.get("result") if isinstance(d.get("result"),list) else []
    tk=[(t["TokenSymbol"],int(t["TokenQuantity"])/10**int(t["TokenDivisor"])) for t in toks if int(t["TokenQuantity"])>0]
    print(a,"code",len(c)//2-1,"native",round(n,4),"tokens",tk[:8],flush=True)
    time.sleep(0.25)
