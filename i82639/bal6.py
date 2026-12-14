import json,urllib.request,ssl
ctx=ssl.create_default_context()
def rpc(url,method,params):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":method,"params":params}).encode()
    r=urllib.request.Request(url,data=d,headers={'Content-Type':'application/json'})
    try: return json.loads(urllib.request.urlopen(r,timeout=25,context=ctx).read())
    except Exception as e: return {"error":str(e)[:80]}
url="https://api.avax.network/ext/bc/C/rpc"
addrs=["0x570c41cd799cfb859da3c00cd1aca4c5a8efcaeb","0x2859ddf0b6de43da8bf4f0f6caa8f7bf7b340dbb","0xc0c6550dbaf9dee8beb4f0d4f2993e2e8beac781","0x2671d07e7212e3528c369085b64592a1f78c0df2","0xd63e96c62452fd5ecdecc7c3c9a61d01bd4c5a57","0x8d1c6fbe66cfe0e385aa78754ce8f5ffe9fc2ce4"]
toks={"USDC":"0xB97EF9Ef8734C71904D8002F8b6Bc66Dd9c48a6E","USDT":"0x9702230A8Ea53601f5cD2dc00fDBc13d4dF4A8c7","WAVAX":"0xB31f66AA3C1e785363F0875A1B74E27b85FD66c7"}
for a in addrs:
    b=rpc(url,"eth_getBalance",[a,"latest"]).get("result")
    out={}
    for tn,tc in toks.items():
        rr=rpc(url,"eth_call",[{"to":tc,"data":"0x70a08231"+"000000000000000000000000"+a[2:]},"latest"]).get("result")
        out[tn]=int(rr,16)/1e18 if rr and rr!="0x" else 0
    print(a, "AVAX=%.6f"%(int(b,16)/1e18) if b else b, out)
