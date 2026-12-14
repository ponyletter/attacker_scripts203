import sys,time,json,urllib.request
sys.path.insert(0,"/root")
from cdp_lib import WS,BASE
pages=json.load(urllib.request.urlopen(BASE+"/json",timeout=10))
t=None
for p in pages:
    if p.get("type")=="page" and "login/challenge" in (p.get("url") or ""): t=p
if not t:
    for p in pages:
        if p.get("type")=="page" and "greencloudvps" in (p.get("url") or ""):t=p
ws=WS(t["webSocketDebuggerUrl"]); i=0; ws.s.settimeout(25)
def send(m,p=None):
    global i; i+=1; mid=i
    ws.send(json.dumps({"id":mid,"method":m,"params":p or {}}))
    while True:
        d=json.loads(ws.recv())
        if d.get("id")==mid: return d
def ev(e):
    r=send("Runtime.evaluate",{"expression":e,"returnByValue":True})
    return r.get("result",{}).get("result",{}).get("value")
send("Page.enable")
# try clientarea directly in this same session
send("Page.navigate",{"url":"https://greencloudvps.com/billing/clientarea.php?action=services"})
for k in range(12):
    time.sleep(2)
    v=ev("document.title+' || '+location.href+' || '+(document.body?document.body.innerText.replace(/\\s+/g,' '):'').slice(0,160)")
    print(f"[{k*2}s] {v}",flush=True)
    if v and ("Services" in v or "Login" in v or "Two-Factor" in v or "clientarea" in v) and "moment" not in v.lower() and v.strip().split('||')[2].strip():
        break
print("=== challenge verify form (to see if key field is TOTP 6-digit) ===")
print(ev("var f=document.querySelector('form[action*=\"challenge/verify\"]');f?f.outerHTML.slice(0,600):'gone'"))
