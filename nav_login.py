import sys,time,json
sys.path.insert(0,"/root")
from cdp_lib import CDP
BASE="http://127.0.0.1:9232"
import urllib.request
pages=json.load(urllib.request.urlopen(BASE+"/json",timeout=10))
t=[p for p in pages if p.get("type")=="page"][0]
print("tab:",t.get("url"))
c=CDP(t["webSocketDebuggerUrl"])
c.send("Page.enable")
c.send("Page.navigate",{"url":"https://greencloudvps.com/billing/login"})
for k in range(40):
    time.sleep(3)
    v=c.ev("document.title+' || '+location.href")
    print(f"[{(k+1)*3}s] {v}",flush=True)
    if v and "GreenCloud" in v and "moment" not in v.lower(): break
print("=== final ===")
print("egress:",c.ev("(async()=>{try{var r=await fetch('https://api.ipify.org');return await r.text();}catch(e){return 'ERR '+e}})()",True))
ck=c.send("Network.enable") if False else None
print("inputs:",c.ev("Array.from(document.querySelectorAll('input,select,button')).map(e=>e.name+':'+e.type).join(' | ')"))
print("body:",(c.ev("document.body.innerText.replace(/\\s+/g,' ').slice(0,400)") or ""))
