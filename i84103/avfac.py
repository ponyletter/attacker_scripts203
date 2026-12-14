import json,urllib.request
U="https://api.avax.network/ext/bc/C/rpc"
for a in ["0x8884F9E880D7bE61871578f49E38aD0038071f8b","0x6FAf2339CFc12135dDbFD477c40E902A9f02D3f7","0xb4f7edd79dcca09d6ac7b6c1e8e99ddb9043d09c","0x321c3dbba5a363f1d660fe2c1bbe4a8e8f8880ff"]:
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":[a,"latest"]}).encode()
    try:
        j=json.loads(urllib.request.urlopen(urllib.request.Request(U,data=d,headers={"Content-Type":"application/json"}),timeout=30).read())
        c=j.get("result",""); print(a,"code",(len(c)//2-1) if isinstance(c,str) else c)
    except Exception as e: print(a,"ERR",e)
