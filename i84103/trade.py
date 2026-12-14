import json,urllib.request,time
T="0xab7f685fd770828e56d8cf548c7778ac80bc3291"; HLP="d9b993cfc1d563f166d6d3ae7332f3d2a6375b46"
def get(u,t=50):
    for k in range(4):
        try:
            with urllib.request.urlopen(u,timeout=t) as r: return json.loads(r.read())
        except Exception as e: time.sleep(1+k); err=str(e)[:90]
    return {"status":"0","error":err}
txs=[]
for page in range(1,4):
    d=get(f"https://api.snowtrace.io/api?module=account&action=txlist&address={T}&page={page}&offset=1000&sort=asc")
    r=d.get("result")
    if not isinstance(r,list): print("stop",page,str(d)[:120]); break
    txs+=r
    if len(r)<1000: break
print("txs",len(txs),"range",txs[0]["timeStamp"] if txs else None,txs[-1]["timeStamp"] if txs else None)
import collections
meth=collections.Counter(t.get("functionName","").split("(")[0] or t.get("input","")[:10] for t in txs)
print("methods",meth.most_common(10))
hlpt=[t for t in txs if HLP in (t.get("input","").lower())]
print("txs referencing HLP",len(hlpt))
for t in hlpt[:10]: print(" ",t["hash"],t["timeStamp"],t["functionName"],[x for x in __import__("re").findall(r'0x[0-9a-f]{40}',t["input"].lower()) if x not in (T,)][:10])
tv=[t for t in txs if t.get("value") not in ("0","")]
print("native-value txs",len(tv),[(t["hash"][:12],t["value"],t["functionName"]) for t in tv[:5]])
# item tokens: extract unique addresses in inputs, count
addrs=collections.Counter()
import re
for t in txs:
    for a in re.findall(r'[0-9a-f]{40}',t.get("input","").lower()):
        pass
