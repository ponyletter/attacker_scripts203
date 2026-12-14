import json,urllib.request,time,hashlib,os
U="https://api.avax.network/ext/bc/C/rpc"
def rpc_batch(calls,t=50):
    d=json.dumps(calls).encode()
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(U,data=d,headers={"Content-Type":"application/json"}),timeout=t) as r: return json.loads(r.read())
        except Exception as e: time.sleep(1+k); err=str(e)[:90]
    return {"error":err}
bal=json.load(open('bal.json'))
addrs=sorted(bal)
code={}
if os.path.exists('code2.json'): code=json.load(open('code2.json'))
todo=[a for a in addrs if a not in code]
print("todo",len(todo),flush=True)
for i in range(0,len(todo),20):
    ch=todo[i:i+20]
    calls=[{"jsonrpc":"2.0","id":j,"method":"eth_getCode","params":[a,"latest"]} for j,a in enumerate(ch)]
    r=rpc_batch(calls)
    if not isinstance(r,list):
        print("FAIL",i,str(r)[:120],flush=True); time.sleep(2); continue
    for it in r: code[ch[it["id"]]]=it.get("result","")
    if i%2000==0: json.dump(code,open('code2.json','w')); print("ck",i,flush=True)
json.dump(code,open('code2.json','w'))
print("DONE",len(code),flush=True)
