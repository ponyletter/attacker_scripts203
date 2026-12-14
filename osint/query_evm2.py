import requests, json, time
requests.packages.urllib3.disable_warnings()
recs=json.load(open("derived_addresses.json"))
S=requests.Session(); S.headers.update({"Content-Type":"application/json"})
BASE=["https://mainnet.base.org","https://base-rpc.publicnode.com/"]
ETH=["https://ethereum-rpc.publicnode.com/","https://eth.drpc.org"]
tokens={"ethereum":{"USDC":"0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48","USDT":"0xdAC17F958D2ee523a2206206994597C13D831ec7","WBTC":"0x2260FAC5E5542a773Aa44fBCfeDf7C193bc2C599"},
        "base":{"USDC":"0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913","USDT":"0xfde4C96c8593536E31F229EA8f37b2ADa2699bb2","cbBTC":"0xcbB7C0000aB88B473b1f5aFd9ef808440eed33Bf"}}
def pad(a): return "0x70a08231"+"0"*24+a.lower().replace("0x","")
def rpc(urls,calls):
    payload=[{"jsonrpc":"2.0","id":str(i),"method":m,"params":p} for i,(m,p) in enumerate(calls)]
    last="?"
    for u in urls:
        for a in range(3):
            try:
                r=S.post(u,json=payload,timeout=15); j=r.json()
                if isinstance(j,list):
                    return {str(x["id"]):x.get("result") for x in j if "id" in x}
                last=str(j)[:100]
            except Exception as e: last=type(e).__name__+":"+str(e)[:60]
            time.sleep(0.4)
    return {"_err":last}
out={}
for rec in recs:
    addr=rec["eth"]; key=rec["key"]
    entry={"account":rec["account"],"eth":addr}
    for chain,urls in [("base",BASE),("ethereum",ETH)]:
        toks=tokens[chain]; names=list(toks)
        calls=[("eth_getBalance",[addr,"latest"]),("eth_getTransactionCount",[addr,"latest"])]+[("eth_call",[{"to":toks[n],"data":pad(addr)},"latest"]) for n in names]
        res=rpc(urls,calls)
        e={"err":res.get("_err")}
        if "0" in res: e["native_wei"]=int(res["0"],16)
        if "1" in res: e["nonce"]=int(res["1"],16)
        for i,n in enumerate(names):
            v=res.get(str(2+i))
            e[n]=int(v,16) if v and v!="0x" else (0 if v else None)
        entry[chain]=e
    out[key]=entry
json.dump(out,open("evm_balances.json","w"),indent=1)
for k,v in out.items():
    for ch in ["base","ethereum"]:
        e=v[ch]
        if e.get("native_wei") or e.get("nonce") or any(e.get(n) for n in tokens[ch]) or e.get("err"):
            print(v["account"],k[:16],ch,e)
print("samples",list(out.items())[:1])
print("DONE")
