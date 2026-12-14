import sys,time,json,urllib.request
sys.path.insert(0,"/root")
from cdp_lib import WS,BASE
def newtab(url):
    try:
        req=urllib.request.Request(BASE+"/json/new?"+url,method="PUT"); return json.load(urllib.request.urlopen(req,timeout=10))
    except: return json.load(urllib.request.urlopen(BASE+"/json/new?"+url,timeout=10))
t=newtab("about:blank"); ws=WS(t["webSocketDebuggerUrl"]); i=0; ws.s.settimeout(25)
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
EMAIL="greencloudusut135@kesiv.com"
def wait_real(maxs=60):
    for k in range(maxs//3):
        time.sleep(3)
        v=ev("document.title+' || '+location.href+' || '+(document.body?document.body.innerText.replace(/\\s+/g,' '):'').slice(0,120)")
        if v and "moment" not in v.lower() and v.strip().split('||')[2].strip():
            return v
    return ev("document.title+' || '+location.href")
# 1. go reset
send("Page.navigate",{"url":"https://greencloudvps.com/billing/password/reset"})
print("reset page:",wait_real())
# 2. submit email
js="(function(){var u=document.querySelector('input[name=email]');if(u)u.value=%s;var a=document.querySelector('input[name=action]');if(a)a.value='reset';var f=document.querySelector('form');if(!f)return 'NOFORM';f.submit();return 'SUB';})()"%json.dumps(EMAIL)
print("submit:",ev(js))
time.sleep(4)
print("after submit:",wait_real(30))
