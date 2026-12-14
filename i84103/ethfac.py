import json,urllib.request,time
U="https://ethereum-rpc.publicnode.com"
E="https://api.etherscan.io/api"
D="0xf40fcec21964ffb566044d083b4073f29f7f7929110ea19e1b3ebe375d89055e"
FACS=["0x8884F9E880D7bE61871578f49E38aD0038071f8b","0x6FAf2339CFc12135dDbFD477c40E902A9f02D3f7"]
def rpc(m,p,t=30):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
    for k in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(U,data=d,headers={"Content-Type":"application/json"}),timeout=t) as r: return json.loads(r.read())
        except Exception as e: time.sleep(1); err=str(e)[:80]
    return {"error":err}
for f in FACS:
    c=rpc("eth_getCode",[f,"latest"]).get("result","")
    print("factory",f,"code",(len(c)//2-1) if isinstance(c,str) else c)
# etherscan v2 without key
def es(u,t=40):
    for k in range(3):
        try:
            with urllib.request.urlopen(u,timeout=t) as r: return json.loads(r.read())
        except Exception as e: time.sleep(1); err=str(e)[:80]
    return {"status":"0","error":err}
for f in FACS:
    d=es(f"https://api.etherscan.io/v2/api?chainid=1&module=logs&action=getLogs&address={f}&topic0={D}&fromBlock=0&toBlock=latest&page=1&offset=1000&apikey=YourApiKeyToken")
    r=d.get("result"); print("==",f,"status",d.get("status"),"msg",str(d.get("message"))[:60],"n",len(r) if isinstance(r,list) else str(d)[:120])
    if isinstance(r,list):
        toks=[]
        for x in r:
            data=x["data"][2:]
            for i in range(len(data)//64): toks.append("0x"+data[i*64+24:i*64+64])
        print("  tokens",toks[:20])
