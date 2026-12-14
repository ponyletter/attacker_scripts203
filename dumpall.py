import sys,json
sys.path.insert(0,"/root")
from cdp_lib import CDP,page_by_url
t=page_by_url("greencloudvps.com")
c=CDP(t["webSocketDebuggerUrl"])
r=c.send("Network.getCookies",{"urls":["https://greencloudvps.com/"]})
print(json.dumps(r.get("result",{}).get("cookies",[])))
