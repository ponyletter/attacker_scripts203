import json,urllib.request,time
T="0xd9B993cfC1d563f166d6D3ae7332F3d2a6375B46"
TR="0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
Z="0x0000000000000000000000000000000000000000000000000000000000000000"
def get(u,t=60):
    for _ in range(3):
        try:
            with urllib.request.urlopen(u,timeout=t) as r: return json.loads(r.read())
        except Exception as e:
            err=str(e)[:100]; time.sleep(2)
    return {"status":"0","error":err}
def logs(fb,tb,page=1,offset=1000,topic1=None):
    u=f"https://api.snowtrace.io/api?module=logs&action=getLogs&address={T}&topic0={TR}&fromBlock={fb}&toBlock={tb}&page={page}&offset={offset}"
    if topic1: u+=f"&topic1={topic1}&topic0_1_opr=and"
    return get(u)
for fb,tb in [(62740000,102900000),(90000000,102940000),(102000000,102940000)]:
    d=logs(fb,tb,topic1=Z)
    r=d.get("result"); print(fb,tb,"status",d.get("status"),"n",len(r) if isinstance(r,list) else str(d)[:150])
    if isinstance(r,list) and r: print("  first",r[0]["blockNumber"],r[0]["timeStamp"],"last",r[-1]["blockNumber"],r[-1]["timeStamp"])
