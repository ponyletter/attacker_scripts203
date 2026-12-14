import json,urllib.request,time
U="https://api.avax.network/ext/bc/C/rpc"
addrs=["0xdc270a46504ada2aae6252e076d260cd76e537b8","0xab7f685fd770828e56d8cf548c7778ac80bc3291","0x48a8c94f087b373396357bd5448faa92de1e92fe","0x35a1fdc78a0068d5cbd51e88ca16f25e41a1656a"]
calls=[{"jsonrpc":"2.0","id":i,"method":"eth_getCode","params":[a,"latest"]} for i,a in enumerate(addrs)]
calls+=[{"jsonrpc":"2.0","id":100+i,"method":"eth_getBalance","params":[a,"latest"]} for i,a in enumerate(addrs)]
d=json.dumps(calls).encode()
t=time.time()
try:
    with urllib.request.urlopen(urllib.request.Request(U,data=d,headers={"Content-Type":"application/json"}),timeout=40) as r:
        res=json.loads(r.read()); print("dt",round(time.time()-t,2))
        for it in res:
            v=it.get("result","")
            print(it["id"], (len(v)//2-1) if it["id"]<100 else int(v,16)/1e18, it.get("error"))
except Exception as e:
    print("ERR",e)
    # try single
    d=json.dumps(calls[0]).encode()
    print(urllib.request.urlopen(urllib.request.Request(U,data=d,headers={"Content-Type":"application/json"}),timeout=40).read()[:200])
