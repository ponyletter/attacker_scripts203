import json,urllib.request,ssl
ctx=ssl.create_default_context()
def rpc(url,m,p):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
    r=urllib.request.Request(url,data=d,headers={'Content-Type':'application/json'})
    try: return json.loads(urllib.request.urlopen(r,timeout=25,context=ctx).read())
    except Exception as e: return {"error":str(e)[:80]}
a="0x78692799C34046B293895E43458dbF0fedf9F07d"
for name,url in [("avax","https://api.avax.network/ext/bc/C/rpc"),("eth","https://ethereum-rpc.publicnode.com"),("bsc","https://bsc-dataseed.binance.org"),("polygon","https://polygon-rpc.com")]:
    b=rpc(url,"eth_getBalance",[a,"latest"]).get("result")
    print(name,int(b,16)/1e18 if b else b)
