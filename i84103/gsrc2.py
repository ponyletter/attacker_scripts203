import json,urllib.request,time
for a in ["0x50b1821da894fae8b85e04f75612fc2f2abb7826","0xab7f685fd770828e56d8cf548c7778ac80bc3291","0x48a8c94f087b373396357bd5448faa92de1e92fe","0x24a54c43701a92935ba14f8c3cc1ce82dcf70aa0"]:
    u=f"https://api.snowtrace.io/api?module=contract&action=getsourcecode&address={a}"
    try:
        d=json.loads(urllib.request.urlopen(u,timeout=60).read())
        x=d["result"][0]
        print("==",a,"name:",repr(x.get("ContractName")),"verified:",x.get("ABI")!="Contract source code not verified","proxy:",x.get("Proxy"))
        print("   compiler",x.get("CompilerVersion"),"srcLen",len(x.get("SourceCode") or ""))
        abi=x.get("ABI") or ""
        if abi and abi!="Contract source code not verified":
            j=json.loads(abi)
            print("   funcs",[f.get("name") for f in j if f.get("type")=="function"][:40])
        json.dump(x,open(f"src_{a[:8]}.json","w"))
    except Exception as e: print(a,"ERR",e)
    time.sleep(0.5)
