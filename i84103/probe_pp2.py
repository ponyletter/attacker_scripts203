import json,urllib.request
AV="https://avax-mainnet.g.alchemy.com/v2/KV-1qzNClgdmikQ1q25lL"
PP="0x24a54c43701a92935BA14F8c3cC1Ce82dcF70AA0"; PP2="0x4A5A82B590DA3d43C09d4b59E3697FA0C5cBb8B8"
TOK={"USDC":"0xB97EF9Ef8734C71904D8002F8b6Bc66Dd9c48a6E","USDT":"0x9702230A8Ea53601f5cD2dc00fDBc13d4dF4A8c7","WAVAX":"0xB31f66AA3C1e785363F0875A1B74E27b85FD66c7","DAI":"0xd586E7F844cEa2F87f50152665BCbc2C279D8d70"}
def rpc(m,p,t=40):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
    try:
        with urllib.request.urlopen(urllib.request.Request(AV,data=d,headers={"Content-Type":"application/json"}),timeout=t) as r: return json.loads(r.read())
    except Exception as e: return {"error":str(e)[:120]}
def call(to,data):
    r=rpc("eth_call",[{"to":to,"data":data},"latest"]); return r.get("result"),r.get("error")
for a in [PP,PP2]:
    c=rpc("eth_getCode",[a,"latest"]).get("result","")
    print("== PP",a,"code",len(c)//2-1,"native",rpc("eth_getBalance",[a,"latest"]).get("result"),flush=True)
    for n,t in TOK.items():
        b=call(t,"0x70a08231"+"0"*24+a[2:].lower())[0]
        print("  ",n,int(b,16) if b and b!="0x" else b,flush=True)
    adm=call(a,"0xa217fddf")[0]; opr=call(a,"0xf5b541a6")[0]
    print("  adm",adm,"opr",opr,flush=True)
    if adm and len(adm)>=66: print("  d038 admin",call(a,"0x91d14854"+adm[2:]+"0"*24+"d03827055da3e847abd2d59b9ca74a8897a1fabb"),flush=True)
    if opr and len(opr)>=66: print("  d038 oper",call(a,"0x91d14854"+opr[2:]+"0"*24+"d03827055da3e847abd2d59b9ca74a8897a1fabb"),flush=True)
