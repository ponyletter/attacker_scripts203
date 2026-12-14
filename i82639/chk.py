import json,urllib.request,ssl
ctx=ssl.create_default_context()
def rpc(url,method,params):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":method,"params":params}).encode()
    r=urllib.request.Request(url,data=d,headers={'Content-Type':'application/json'})
    try:
        return json.loads(urllib.request.urlopen(r,timeout=25,context=ctx).read())
    except Exception as e:
        return {"error":str(e)[:100]}
addrs={"01f2":"0xd03827055da3e847abd2d59b9ca74a8897a1fabb","3dbf":"0xa6540faf3c01c99104902a652659571865cfa691","9a9c":"0x8fc09afea0c8781e113ce979dbfc118e58f6a06c","paymentinfo":"0x24a54c43701a92935BA14F8c3cC1Ce82dcF70AA0"}
chains={
 "avax_main":"https://api.avax.network/ext/bc/C/rpc",
 "eth_main":"https://ethereum-rpc.publicnode.com",
 "bsc":"https://bsc-dataseed.binance.org",
 "polygon":"https://polygon-rpc.com",
}
tokens={
 "avax_main":{"USDC":"0xB97EF9Ef8734C71904D8002F8b6Bc66Dd9c48a6E","USDT":"0x9702230A8Ea53601f5cD2dc00fDBc13d4dF4A8c7"},
 "eth_main":{"USDC":"0xA0b86991c6218b36c1d19d4a2e9eb0ce3606eb48","USDT":"0xdAC17F958D2ee523a2206206994597C13D831ec7"},
 "bsc":{"USDT":"0x55d398326f99059fF775485246999027B3197955","USDC":"0x8AC76a51cc950d9822D68b83fE1Ad97B32Cd580d"},
 "polygon":{"USDC":"0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359","USDT":"0xc2132D05D31c914a87C6611C10748AEb04B58e8F"},
}
for cn,url in chains.items():
    print("###",cn, rpc(url,"eth_chainId",[]))
    for n,a in addrs.items():
        b=rpc(url,"eth_getBalance",[a,"latest"])
        rb=b.get("result")
        val=int(rb,16)/1e18 if rb else None
        out={}
        for tn,tc in tokens.get(cn,{}).items():
            r=rpc(url,"eth_call",[{"to":tc,"data":"0x70a08231"+"000000000000000000000000"+a[2:].lower()},"latest"])
            rr=r.get("result")
            out[tn]=int(rr,16)/1e6 if rr and rr!="0x" else 0
        print(" ",n,a,"native=%.6f"%val if val is not None else b, out)
