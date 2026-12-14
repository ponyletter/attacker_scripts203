import json,urllib.request
T="0xd9B993cfC1d563f166d6D3ae7332F3d2a6375B46"
u=f"https://api.snowtrace.io/api?module=contract&action=getsourcecode&address={T}"
with urllib.request.urlopen(u,timeout=60) as r: d=json.loads(r.read())
x=d["result"][0]
open("hlp_src_raw.json","w").write(json.dumps(x))
src=x["SourceCode"]
print("len",len(src),"head",src[:80].replace("\n"," "))
if src.startswith("{{"): src=src[1:-1]
try:
    j=json.loads(src)
    print("keys",list(j.keys()))
    for k,v in j["sources"].items():
        if "ERC20Loyalty" in k:
            open("ERC20Loyalty.sol","w").write(v["content"])
            print("wrote",k,len(v["content"]))
except Exception as e:
    print("parse err",e)
    open("src_fallback.txt","w").write(src)
