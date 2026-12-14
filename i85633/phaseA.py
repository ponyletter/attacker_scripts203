import json,urllib.request,urllib.error,time
BASE="https://api.eu.apidog.com"
TOK=open('/root/i85633/tok').read().strip(); DEV="e29ac6b9d69c"
TEAM=19780
def call(method,path,body=None,extra=None):
    H={'Authorization':TOK,'X-Device-Id':DEV,'X-Client-Version':'2.8.57','X-Client-Mode':'WEB','Origin':'https://app.eu.apidog.com','Accept':'application/json','Content-Type':'application/json','User-Agent':'Mozilla/5.0','X-Team-Id':str(TEAM)}
    if extra: H.update(extra)
    data=json.dumps(body).encode() if body is not None else None
    r=urllib.request.Request(BASE+path,data=data,method=method,headers=H)
    try:
        x=urllib.request.urlopen(r,timeout=30); return x.status,x.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code,e.read().decode('utf-8','replace')
    except Exception as e: return -1,repr(e)
def jget(path):
    s,b=call('GET',path)
    try: return s,json.loads(b)
    except: return s,b
# 1 create project
s,b=call('POST','/api/v1/projects',{'name':'i85633proj','teamId':TEAM})
try: pid=json.loads(b)['data']['id']
except: print('PROJECT CREATE FAIL',s,b[:300]); raise SystemExit
print('PROJECT',pid)
open('/root/i85633/pid','w').write(str(pid))
# 2 get settings
s,d=jget('/api/v1/projects/%d/settings'%pid)
print('SETTINGS',s, json.dumps(d)[:300] if isinstance(d,dict) else d[:200])
# 3 enable cloudMock
cm=None
if isinstance(d,dict): cm=d.get('data',{}).get('cloudMock')
print('cloudMock before',cm)
s,b=call('PUT','/api/v1/projects/%d/settings'%pid,{'cloudMock':{'enable':True}})
print('ENABLE MOCK',s,b[:300])
time.sleep(1)
s,d=jget('/api/v1/projects/%d/settings'%pid)
cm=d.get('data',{}).get('cloudMock') if isinstance(d,dict) else None
print('cloudMock after',cm)
if cm: open('/root/i85633/mocktok','w').write(cm.get('token',''))
# 4 create api detail
s,b=call('POST','/api/v1/api-details',{'projectId':pid,'name':'probe','method':'get','path':'/probe','status':'developing'})
print('CREATE API',s,b[:300])
try: apiid=json.loads(b)['data']['id']
except:
    s,b=call('GET','/api/v1/api-details?projectId=%d'%pid)
    arr=json.loads(b)['data']; apiid=arr[-1]['id']; print('LIST', [a['id'] for a in arr])
print('APIID',apiid); open('/root/i85633/apiid','w').write(str(apiid))
