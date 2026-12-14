import json,urllib.request,time
RPC={"ETH":"https://ethereum-rpc.publicnode.com","ARB":"https://arbitrum-one-rpc.publicnode.com","BASE":"https://base-rpc.publicnode.com","BSC":"https://bsc-rpc.publicnode.com","POLY":"https://polygon-bor-rpc.publicnode.com","OP":"https://optimism-rpc.publicnode.com","AVAX":"https://api.avax.network/ext/bc/C/rpc","HYPEREVM":"https://rpc.hyperliquid.xyz/evm"}
A={"HLP":"0xd9B993cfC1d563f166d6D3ae7332F3d2a6375B46","YSP":"0xa50fcf91b2f4f4a78a81b0b9c7afdfcee6b3c5e1","KCP":"0x82703235006009283ffc38680e682e46b1cd920c","BLP":"0x434e20a85a9c7a814bf09b5bce494ad6c9598e25","FAC":"0xb4f7edd79dcca09d6ac7b6c1e8e99ddb9043d09c","PP":"0x24a54c43701a92935BA14F8c3cC1Ce82dcF70AA0"}
def one(ep,addr):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":[addr,"latest"]}).encode()
    for k in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(ep,data=d,headers={"Content-Type":"application/json"}),timeout=25) as r:
                j=json.loads(r.read()); v=j.get("result")
                return (len(v)//2-1) if isinstance(v,str) else str(j)[:60]
        except Exception as e: time.sleep(1); err=str(e)[:60]
    return "ERR:"+err
for nm,ep in RPC.items():
    out={}
    for k,a in A.items(): out[k]=one(ep,a)
    print(nm,out,flush=True)
