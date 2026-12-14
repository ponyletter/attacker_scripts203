import json,urllib.request,time
TOK={"HLP":"0xd9B993cfC1d563f166d6D3ae7332F3d2a6375B46",
"YSP":"0xa50fcf91b2f4f4a78a81b0b9c7afdfcee6b3c5e1",
"KCP":"0x82703235006009283ffc38680e682e46b1cd920c",
"BLP":"0x434e20a85a9c7a814bf09b5bce494ad6c9598e25"}
def get(u,t=50):
    for k in range(4):
        try:
            with urllib.request.urlopen(u,timeout=t) as r: return json.loads(r.read())
        except Exception as e: time.sleep(1.5+k); err=str(e)[:90]
    return {"status":"0","error":err}
out={}
for sym,a in TOK.items():
    rows=[]; page=1
    while page<=15:
        u=f"https://api.snowtrace.io/api?module=token&action=tokenholderlist&contractaddress={a}&page={page}&offset=1000"
        d=get(u); r=d.get("result")
        if not isinstance(r,list) or not r: 
            print(sym,"stop",page,str(d)[:120]); break
        rows+=r
        if len(r)<1000: break
        page+=1
    out[sym]=rows
    print(sym,"holders",len(rows),"page",page)
json.dump(out,open("holders.json","w"))
print("saved")
