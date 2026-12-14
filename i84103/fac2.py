import json,urllib.request,time
D="0xf40fcec21964ffb566044d083b4073f29f7f7929110ea19e1b3ebe375d89055e"
FACS=["0x8884F9E880D7bE61871578f49E38aD0038071f8b","0x6FAf2339CFc12135dDbFD477c40E902A9f02D3f7"]
def get(u,t=50):
    for k in range(4):
        try:
            with urllib.request.urlopen(u,timeout=t) as r: return json.loads(r.read())
        except Exception as e: time.sleep(1+k); err=str(e)[:90]
    return {"status":"0","error":err}
for f in FACS:
    allr=[]
    for page in range(1,11):
        u=f"https://api.snowtrace.io/api?module=logs&action=getLogs&address={f}&topic0={D}&fromBlock=0&toBlock=latest&page={page}&offset=1000"
        d=get(u); r=d.get("result")
        if not isinstance(r,list) or not r: print(f,"page",page,"stop",str(d)[:100]); break
        allr+=r
        if len(r)<1000: break
    addrs=[]
    for x in allr:
        data=x["data"][2:]
        for i in range(len(data)//64):
            addrs.append("0x"+data[i*64+24:i*64+64])
    print("==",f,"n",len(allr),"tokens",len(addrs))
    for i in range(0,len(addrs),8):
        print("  ",addrs[i:i+8])
    json.dump(addrs,open("fac2_%s.json"%f[:6],"w"))
