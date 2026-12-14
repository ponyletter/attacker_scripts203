import json,urllib.request
T="0xd9B993cfC1d563f166d6D3ae7332F3d2a6375B46"
for act in ["tokenholderlist","getTokenHolders","tokenholder"]:
    u=f"https://api.snowtrace.io/api?module=token&action={act}&contractaddress={T}&page=1&offset=5"
    try:
        d=json.loads(urllib.request.urlopen(u,timeout=40).read()); print(act,str(d)[:300])
    except Exception as e: print(act,"ERR",e)
