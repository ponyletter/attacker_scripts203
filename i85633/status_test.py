import json, ssl, urllib.request, urllib.error, time
BASE="https://api.eu.apidog.com"
TOK=open('/root/i85633/tok').read().strip(); DEV="e29ac6b9d69c"; TEAM=19780
PID=int(open('/root/i85633/pid').read()); APIID=int(open('/root/i85633/apiid').read())
MT=open('/root/i85633/mocktok').read().strip()
def call(method,path,body=None):
    H={'Authorization':TOK,'X-Device-Id':DEV,'X-Client-Version':'2.8.57','X-Client-Mode':'WEB','Origin':'https://app.eu.apidog.com','Accept':'application/json','Content-Type':'application/json','User-Agent':'Mozilla/5.0','X-Team-Id':str(TEAM),'X-Project-Id':str(PID)}
    data=json.dumps(body).encode() if body is not None else None
    r=urllib.request.Request(BASE+path,data=data,method=method,headers=H)
    try:
        x=urllib.request.urlopen(r,timeout=30); return x.status,x.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code,e.read().decode('utf-8','replace')
    except Exception as e: return -1,repr(e)
def hit():
    ctx=ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
    r=urllib.request.Request("https://mock.eu.apidog.com/m1/%d-0-default/probe?apidogToken=%s"%(PID,MT))
    try:
        x=urllib.request.urlopen(r,timeout=10,context=ctx); return x.status,x.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code,e.read().decode('utf-8','replace')
    except Exception as e: return -1,repr(e)
s,b=call('GET','/api/v1/api-details/%d'%APIID); d=json.loads(b)['data']
print('keys:',sorted(d.keys()))
for k in ['status','advancedSettings','mock','mockScript','initialDisabledMockIds']:
    if k in d: print(k,'=',json.dumps(d[k])[:300])
s,ps=call('GET','/api/v1/projects/%d/settings'%PID); pj=json.loads(ps)['data']
print('proj advancedSettings=',json.dumps(pj.get('advancedSettings'))[:400])
print('proj initialDisabledMockIds=',json.dumps(pj.get('initialDisabledMockIds'))[:200])
# try status variants + script
for st in ['released', 1]:
    d['status']=st
    d['mockScript']={"enable":True,"value":"$$.mockResponse.setCode(418);$$.mockResponse.setBody('STATUS_TEST_418')"}
    call('PUT','/api/v1/api-details/%d'%APIID,d)
    print('status=%r hit=%r'%(st,hit()))
