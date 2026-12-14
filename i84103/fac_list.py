import json,urllib.request,time
D="0xf40fcec21964ffb566044d083b4073f29f7f7929110ea19e1b3ebe375d89055e"
FACS=["0xb4f7edd79dcca09d6ac7b6c1e8e99ddb9043d09c","0x321c3dbba5a363f1d660fe2c1bbe4a8e8f8880ff"]
def get(u,t=60):
    for k in range(4):
        try:
            with urllib.request.urlopen(u,timeout=t) as r: return json.loads(r.read())
        except Exception as e: time.sleep(1.5+k); err=str(e)[:100]
    return {"status":"0","error":err}
for f in FACS:
    u=f"https://api.snowtrace.io/api?module=logs&action=getLogs&address={f}&topic0={D}&fromBlock=0&toBlock=latest&page=1&offset=1000"
    d=get(u); r=d.get("result")
    print("==",f,"status",d.get("status"),"n",len(r) if isinstance(r,list) else str(d)[:150])
    if isinstance(r,list):
        addrs=["0x"+x["topics"][1][-40:] for x in r if len(x["topics"])>1]
        print("sample",addrs[:5])
        json.dump(addrs,open("factory_tokens_%s.json"%f[:8],"w"))
