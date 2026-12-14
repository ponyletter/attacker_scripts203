import sys,json,urllib.request
sys.path.insert(0,"/root")
from cdp_lib import WS,BASE
pages=json.load(urllib.request.urlopen(BASE+"/json",timeout=10))
t=None
for p in pages:
    if p.get("type")=="page" and ("login/challenge" in (p.get("url") or "") or "login" in (p.get("url") or "")): t=p
if not t:
    for p in pages:
        if p.get("type")=="page" and "greencloudvps" in (p.get("url") or ""):t=p
ws=WS(t["webSocketDebuggerUrl"]); i=0; ws.s.settimeout(20)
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
# navigate to login fresh (challenge page may already redirect)
v=ev("location.href")
print("curr:",v)
# check both forms existence by fetching the challenge page html
send("Page.navigate",{"url":"https://greencloudvps.com/billing/login/challenge"})
import time
for k in range(10):
    time.sleep(2)
    vv=ev("document.title+' || '+location.href")
    if vv and "moment" not in vv.lower() and "One moment" not in vv:
        break
print("now:",ev("location.href"))
print("verify form:",ev("var f=document.querySelector('form[action*=\"challenge/verify\"]');f?f.outerHTML.replace(/\\s+/g,' ').slice(0,500):'none'"))
print("backup form:",ev("var f=document.querySelector('form[action*=\"challenge/backup\"]');f?f.outerHTML.replace(/\\s+/g,' ').slice(0,500):'none'"))
