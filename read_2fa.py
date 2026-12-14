import sys,json,urllib.request
sys.path.insert(0,"/root")
from cdp_lib import WS,BASE
pages=json.load(urllib.request.urlopen(BASE+"/json",timeout=10))
t=None
for p in pages:
    if p.get("type")=="page" and "login/challenge" in (p.get("url") or ""): t=p
print("tab:",t.get("url"))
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
print("TITLE:",ev("document.title"))
print("BODY:\n",ev("document.body.innerText"))
print("=== INPUTS ===", ev("Array.from(document.querySelectorAll('input,select,button')).map(e=>e.name+':'+e.type).join(' | ')"))
print("=== FORMS ===", ev("Array.from(document.querySelectorAll('form')).map(f=>f.action+' method='+f.method).join(' | ')"))
