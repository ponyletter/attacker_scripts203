import json,urllib.request,urllib.error
BASE="https://api.eu.apidog.com"
TOK=open('/root/i85633/tok').read().strip(); DEV="e29ac6b9d69c"; TEAM=19780
PID=int(open('/root/i85633/pid').read())
def call(method,path,body=None):
    H={'Authorization':TOK,'X-Device-Id':DEV,'X-Client-Version':'2.8.57','X-Client-Mode':'WEB','Origin':'https://app.eu.apidog.com','Accept':'application/json','Content-Type':'application/json','User-Agent':'Mozilla/5.0','X-Team-Id':str(TEAM),'X-Project-Id':str(PID)}
    data=json.dumps(body).encode() if body is not None else None
    r=urllib.request.Request(BASE+path,data=data,method=method,headers=H)
    try:
        x=urllib.request.urlopen(r,timeout=30); return x.status,x.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code,e.read().decode('utf-8','replace')
    except Exception as e: return -1,repr(e)
for p in ['/api/v1/projects/%d/settings'%PID,'/api/v1/projects/%d/mock-settings'%PID,'/api/v1/projects/%d/cloud-mock'%PID,'/api/v1/projects/%d/mock'%PID]:
    s,b=call('GET',p)
    print('==',p,s)
    try:
        d=json.loads(b); 
        if 'data' in d and isinstance(d['data'],dict):
            cm=d['data'].get('cloudMock'); print('  cloudMock=',cm)
            if cm and cm.get('token'): open('/root/i85633/mocktok','w').write(cm['token']); print('  SAVED token')
        else: print('  ',b[:200])
    except Exception as e: print('  ',b[:150])
# also try re-PUT enable with security to regenerate token
s,b=call('PUT','/api/v1/projects/%d/settings'%PID,{'cloudMock':{'enable':True,'security':'free'}})
print('re-PUT',s,b[:250])
s,b=call('GET','/api/v1/projects/%d/settings'%PID)
d=json.loads(b); cm=d['data'].get('cloudMock'); print('after cloudMock=',cm)
