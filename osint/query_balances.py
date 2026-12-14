import requests, json, time
requests.packages.urllib3.disable_warnings()
recs=json.load(open("derived_addresses.json"))
S=requests.Session()
S.headers.update({"Content-Type":"application/json"})
BASE=["https://mainnet.base.org","https://base-rpc.publicnode.com/"]
ETH=["https://ethereum-rpc.publicnode.com/","https://eth.drpc.org"]
tokens={
 "ethereum":{"USDC":"0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48","USDT":"0xdAC17F958D2ee523a2206206994597C13D831ec7","WBTC":"0x2260FAC5E5542a773Aa44fBCfeDf7C193bc2C599"},
 "base":{"USDC":"0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913","USDT":"0xfde4C96c8593536E31F229EA8f37b2ADa2699bb2","cbBTC":"0xcbB7C0000aB88B473b1f5aFd9ef808440eed33Bf"},
}
def pad(addr): return "0x70a08231"+"0"*24+addr.lower().replace("0x","")
def rpc_batch(urls, calls):
    payload=[{"jsonrpc":"2.0","id":i,"method":m,"params":p} for i,(m,p) in enumerate(calls)]
    last=None
    for u in urls:
        for a in range(2):
            try:
                r=S.post(u,json=payload,timeout=15)
                j=r.json()
                if isinstance(j,list):
                    return {x["id"]:x.get("result") for x in j if "id" in x}
                last=("nonlist",str(j)[:80])
            except Exception as e:
                last=(type(e).__name__,str(e)[:60])
            time.sleep(0.3)
    return {"_err":str(last)}
def evm_scan(rec, chain, urls):
    addr=rec["eth"]; toks=tokens[chain]
    calls=[("eth_getBalance",[addr,"latest"]),("eth_getTransactionCount",[addr,"latest"])]
    names=list(toks.keys())
    for n in names: calls.append(("eth_call",[{"to":toks[n],"data":pad(addr)},"latest"]))
    res=rpc_batch(urls,calls)
    rec[chain]={"native_wei":int(res["0"],16) if res.get("0") else None,
                "nonce":int(res["1"],16) if res.get("1") else None,
                "tokens":{}}
    for i,n in enumerate(names):
        v=res.get(str(2+i))
        rec[chain]["tokens"][n]=int(v,16) if v and v!="0x" else 0
# BTC
def btc_addr(url,addr):
    for a in range(3):
        try:
            r=requests.get(url+f"/address/{addr}",timeout=12)
            if r.status_code==200:
                j=r.json(); cs=j.get("chain_stats",{}); ms=j.get("mempool_stats",{})
                return {"funded":cs.get("funded_txo_sum",0),"spent":cs.get("spent_txo_sum",0),
                        "txs":cs.get("tx_count",0),"mempool_txs":ms.get("tx_count",0)}
            if r.status_code==429: time.sleep(2); continue
        except Exception: time.sleep(0.6)
    return None

out=[]
for i,rec in enumerate(recs):
    try:
        evm_scan(rec,"base",BASE)
    except Exception as e: rec["base"]={"err":str(e)[:60]}
    time.sleep(0.15)
    try:
        evm_scan(rec,"ethereum",ETH)
    except Exception as e: rec["ethereum"]={"err":str(e)[:60]}
    time.sleep(0.15)
    b={}
    for k in ["btc_p2wpkh","btc_p2tr","btc_p2sh","btc_p2pkh"]:
        b[k]=btc_addr("https://mempool.space/api",rec[k]); time.sleep(0.12)
    for k in ["tb_p2wpkh","tb_p2tr"]:
        b[k]=btc_addr("https://esplora.signet.surge.dev/api" if False else "https://esplora.signet.surge.dev",rec[k]); time.sleep(0.1)
    rec["btc"]=b
    out.append(rec)
    if (i+1)%10==0: print("done",i+1,flush=True)
json.dump(out,open("balances.json","w"),indent=1)
# summary
def sats(x): return x["funded"]-x["spent"] if x else None
print("=== nonzero summary")
for r in out:
    fields=[]
    if r.get("base",{}).get("native_wei"): fields.append("baseETH=%d"%r["base"]["native_wei"])
    if r.get("ethereum",{}).get("native_wei"): fields.append("ethETH=%d"%r["ethereum"]["native_wei"])
    for ch in ["base","ethereum"]:
        for n,v in (r.get(ch,{}).get("tokens") or {}).items():
            if v: fields.append(f"{ch}{n}={v}")
    for k,v in (r.get("btc") or {}).items():
        if v and (v["funded"]-v["spent"]): fields.append(f"{k}={v['funded']-v['spent']}")
    if fields: print(r["account"],r["key"][:18],fields)
print("DONE")
