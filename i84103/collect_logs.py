import json,urllib.request,time,os,sys
TOK={"HLP":"0xd9b993cfc1d563f166d6d3ae7332f3d2a6375b46",
"YSP":"0xa50fcf91b2f4f4a78a81b0b9c7afdfcee6b3c5e1",
"KCP":"0x82703235006009283ffc38680e682e46b1cd920c",
"BLP":"0x434e20a85a9c7a814bf09b5bce494ad6c9598e25"}
TR="0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
AP="0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925"
def get(u,t=60):
    for k in range(4):
        try:
            with urllib.request.urlopen(u,timeout=t) as r: return json.loads(r.read())
        except Exception as e:
            err=str(e)[:100]; time.sleep(1.5+k)
    return {"status":"0","error":err}
def gl(addr,topic0,fb,tb,page=1,offset=1000):
    u=f"https://api.snowtrace.io/api?module=logs&action=getLogs&address={addr}&topic0={topic0}&fromBlock={fb}&toBlock={tb}&page={page}&offset={offset}"
    return get(u)
def collect(addr,topic0,fb,tb,out):
    seen={}
    if os.path.exists(out):
        for l in json.load(open(out)): seen[l["transactionHash"]+l["logIndex"]]=l
    stack=[(fb,tb)]
    req=0
    while stack:
        a,b=stack.pop()
        d=gl(addr,topic0,a,b)
        req+=1; time.sleep(0.25)
        res=d.get("result")
        if not isinstance(res,list):
            # error -> split or record
            if b-a>5000:
                m=(a+b)//2; stack.append((a,m)); stack.append((m+1,b))
            else:
                print("ERR",addr,a,b,str(d)[:120],file=sys.stderr)
            continue
        if len(res)>=1000 and b-a>1000:
            m=(a+b)//2; stack.append((a,m)); stack.append((m+1,b)); continue
        for l in res:
            seen[l["transactionHash"].lower()+l["logIndex"]]=l
        if req%20==0:
            json.dump(list(seen.values()),open(out,"w")); print(addr[:10],a,b,len(seen),file=sys.stderr)
    json.dump(list(seen.values()),open(out,"w"))
    print("DONE",addr,len(seen),"reqs",req)
FB=62000000; TB=103000000
for sym,a in TOK.items():
    collect(a,TR,FB,TB,f"logs_Transfer_{sym}.json")
    collect(a,AP,FB,TB,f"logs_Approval_{sym}.json")
