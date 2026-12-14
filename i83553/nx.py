import json,time,os,urllib.request,urllib.error,ssl
KEY=open('/root/i83171/key.txt').read().strip()
BASE='https://n8n.smartosc.com/api/v1'; WEB='https://n8n.smartosc.com'
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36'
ctx=ssl.create_default_context();ctx.check_hostname=False;ctx.verify_mode=ssl.CERT_NONE
H={'X-N8N-API-KEY':KEY,'Content-Type':'application/json','Accept':'application/json','User-Agent':UA}
def call(url,method='GET',body=None,timeout=40):
    d=json.dumps(body).encode() if body is not None else (b'' if method=='POST' else None)
    r=urllib.request.Request(url,data=d,method=method,headers=H)
    try:
        x=urllib.request.urlopen(r,timeout=timeout,context=ctx); return x.status,x.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code,e.read().decode('utf-8','replace')[:400]
    except Exception as e: return 0,'ERR '+str(e)[:200]
def req(path,method='GET',body=None,timeout=40): return call(BASE+path,method,body,timeout)
def web(path,timeout=120):
    return call(WEB+path,'GET',None,timeout)
