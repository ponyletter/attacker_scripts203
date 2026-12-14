import json,urllib.request,re
U="https://api.avax.network/ext/bc/C/rpc"
MC="0xcA11bde05977b3631167028862bE2a173976CA11"
EOA="0xdc270a46504ada2aae6252e076d260cd76e537b8"
def w(x): return format(x,'064x').encode()
def rpc(m,p):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
    with urllib.request.urlopen(urllib.request.Request(U,data=d,headers={"Content-Type":"application/json"}),timeout=40) as r: return json.loads(r.read())
print("getEthBalance direct:",rpc("eth_call",[{"to":MC,"data":"0x4d2301cc"+w(int(EOA,16)).decode()},"latest"]))
c=rpc("eth_getCode",[MC,"latest"])["result"]
sels=sorted(set(re.findall(r'63([0-9a-f]{8})',c)))
print("push4 selectors:",sels[:30])
