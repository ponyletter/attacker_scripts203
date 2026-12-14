import json,urllib.request
U="https://api.avax.network/ext/bc/C/rpc"
def rpc(m,p):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
    with urllib.request.urlopen(urllib.request.Request(U,data=d,headers={"Content-Type":"application/json"}),timeout=40) as r: return json.loads(r.read())
MC="0xcA11bde05977b3631167028862bE2a173976CA11"
c=rpc("eth_getCode",[MC,"latest"]).get("result","")
print("codebytes",len(c)//2-1, c[:80])
# test aggregate3 with single call to HLP balanceOf(0xdc270a)
def w(x): return format(x,'064x')
data="0x82ad56cb"+w(32)+w(1)+w(32)+w(int(MC,16))+w(1)+w(96)+w(36)+("70a08231"+w(int("0xdc270a46504ada2aae6252e076d260cd76e537b8",16)))+"0"*24
print("test data len",len(data))
print(rpc("eth_call",[{"to":MC,"data":data},"latest"]))
