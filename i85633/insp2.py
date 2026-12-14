import json,urllib.request,urllib.error
BASE="https://api.eu.apidog.com"
TOK=open('/root/i85633/tok').read().strip(); DEV="e29ac6b9d69c"; TEAM=19780
PID=int(open('/root/i85633/pid').read()); APIID=int(open('/root/i85633/apiid').read())
def call(method,path,body=None):
    H={'Authorization':TOK,'X-Device-Id':DEV,'X-Client-Version':'2.8.57','X-Client-Mode':'WEB','Origin':'https://app.eu.apidog.com','Accept':'application/json','Content-Type':'application/json','User-Agent':'Mozilla/5.0','X-Team-Id':str(TEAM),'X-Project-Id':str(PID)}
    data=json.dumps(body).encode() if body is not None else None
    r=urllib.request.Request(BASE+path,data=data,method=method,headers=H)
    try:
        x=urllib.request.urlopen(r,timeout=30); return x.status,x.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code,e.read().decode('utf-8','replace')
    except Exception as e: return -1,repr(e)
s,b=call('GET','/api/v1/projects/%d/settings'%PID)
d=json.loads(b)['data']
print('SETTINGS KEYS:',sorted(d.keys()))
for k in d:
    if 'mock' in k.lower() or 'script' in k.lower() or 'response' in k.lower():
        print(' ',k,'=',json.dumps(d[k])[:400])
print('--- api-mocks list ---')
s,b=call('GET','/api/v1/api-mocks?projectId=%d&apiDetailId=%d'%(PID,APIID))
print(s,b[:600])
