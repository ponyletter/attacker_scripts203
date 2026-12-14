import json,urllib.request,time,sys
TOK={
"HLP":"0xd9B993cfC1d563f166d6D3ae7332F3d2a6375B46",
"YSP":"0xa50fcf91b2f4f4a78a81b0b9c7afdfcee6b3c5e1",
"KCP":"0x82703235006009283ffc38680e682e46b1cd920c",
"BLP":"0x434e20a85a9c7a814bf09b5bce494ad6c9598e25"}
def get(u,t=40):
    for _ in range(3):
        try:
            with urllib.request.urlopen(u,timeout=t) as r: return json.loads(r.read())
        except Exception as e:
            err=str(e)[:120]; time.sleep(2)
    return {"status":"0","error":err}
out={}
for sym,a in TOK.items():
    rows=[]; page=1
    while page<=20:
        u=f"https://api.snowtrace.io/api?module=account&action=tokentx&contractaddress={a}&page={page}&offset=1000&sort=asc"
        d=get(u)
        res=d.get("result")
        if not isinstance(res,list) or not res: break
        rows+=res
        if len(res)<1000: break
        page+=1
    out[sym]={"addr":a,"n":len(rows),"tx":rows}
    print(sym,a,len(rows),file=sys.stderr)
json.dump(out,open("tokentx.json","w"))
print("saved")
