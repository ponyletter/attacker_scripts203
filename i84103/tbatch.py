import json,urllib.request
U="https://api.avax.network/ext/bc/C/rpc"
addrs=["0xab7f685fd770828e56d8cf548c7778ac80bc3291","0x48a8c94f087b373396357bd5448faa92de1e92fe"]
calls=[{"jsonrpc":"2.0","id":i,"method":"eth_getCode","params":[a,"latest"]} for i,a in enumerate(addrs)]
for n in [2,20,100]:
    cc=calls*n
    for k in range(len(cc)): cc[k]=dict(cc[k],id=k)
    d=json.dumps(cc).encode()
    try:
        with urllib.request.urlopen(urllib.request.Request(U,data=d,headers={"Content-Type":"application/json"}),timeout=30) as r:
            b=r.read(); print(n,r.status,b[:200])
    except Exception as e: print(n,"ERR",e)
