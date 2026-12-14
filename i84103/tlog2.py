import json,urllib.request,urllib.error
AV="https://avax-mainnet.g.alchemy.com/v2/KV-1qzNClgdmikQ1q25lL"
T="0xd9B993cfC1d563f166d6D3ae7332F3d2a6375B46"
TR="0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
def rpc(m,p,t=60):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
    try:
        with urllib.request.urlopen(urllib.request.Request(AV,data=d,headers={"Content-Type":"application/json"}),timeout=t) as r: return json.loads(r.read())
    except urllib.error.HTTPError as e:
        return {"http":e.code,"body":e.read()[:400].decode(errors='replace')}
for span in [200000,100000,50000]:
    r=rpc("eth_getLogs",[{"address":T,"fromBlock":hex(98000000),"toBlock":hex(98000000+span),"topics":[TR]}])
    print(span,json.dumps(r)[:400])
