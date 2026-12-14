import sys,time,json,urllib.request
sys.path.insert(0,"/root")
from cdp_lib import WS,BASE
pages=json.load(urllib.request.urlopen(BASE+"/json",timeout=10))
t=None
for p in pages:
    if p.get("type")=="page" and "reset/change" in (p.get("url") or ""): t=p
if not t:
    for p in pages:
        if p.get("type")=="page" and "password/reset" in (p.get("url") or ""): t=p
print("tab:",t.get("url"))
ws=WS(t["webSocketDebuggerUrl"]); i=0; ws.s.settimeout(25)
def send(m,p=None):
    global i; i+=1; mid=i
    ws.send(json.dumps({"id":mid,"method":m,"params":p or {}}))
    while True:
        try: d=json.loads(ws.recv())
        except Exception: return {"err":"to"}
        if d.get("id")==mid: return d
def ev(e):
    r=send("Runtime.evaluate",{"expression":e,"returnByValue":True})
    return r.get("result",{}).get("result",{}).get("value")
send("Page.enable"); send("Network.enable")
for k in range(10):
    time.sleep(2)
    v=ev("document.title+' || '+location.href+' || '+(document.body?document.body.innerText.replace(/\\s+/g,' '):'').slice(0,160)")
    print(f"[{k*2}s] {v}",flush=True)
    if v and v.strip().split('||')[2].strip() and "moment" not in v.lower(): break
print("=== INPUTS ===", ev("Array.from(document.querySelectorAll('input,select,textarea')).map(e=>e.name+':'+e.type).join(' | ')"))
print("=== FORMS ===", ev("Array.from(document.querySelectorAll('form')).map(f=>f.action).join(' | ')"))
print("=== BODY ===", (ev("document.body.innerText.slice(0,800)") or ""))
# capture the reset jwt cookie / params
print("=== HREF full ===", ev("location.href"))
