import json,urllib.request,urllib.error,ssl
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
def hit(u):
    ctx=ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
    r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Accept':'*/*'})
    try:
        x=urllib.request.urlopen(r,timeout=25,context=ctx); return x.status,x.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code,e.read().decode('utf-8','replace')
    except Exception as e: return -1,repr(e)
script = "$$.mockResponse.setCode(200); $$.mockResponse.setBody(JSON.stringify({marker:'I85633_EXEC', hasProcess:(typeof process), hasRequire:(typeof require), hasGlobal:(typeof globalThis), hasBuffer:(typeof Buffer)}));"
s,b=call('GET','/api/v1/api-details/%d'%APIID)
print('GET detail',s,b[:120].replace('\n',' '))
d=json.loads(b)['data']
d['mockScript']={'enable':True,'script':script}
s,b=call('PUT','/api/v1/api-details/%d'%APIID,d)
print('PUT full',s,b[:100].replace('\n',' '))
u="https://mock.eu.apidog.com/m1/%d-0-default/probe?apidogToken=%s"%(PID,MT)
print('HIT',hit(u))
# Also try POST api-mocks advanced
body={'apiDetailId':APIID,'projectId':PID,'name':'adv','method':'get','path':'/probe','status':'developing','responseMode':'advanced','mockScript':"return {code: 200, body: 'ADVOK_'+(typeof process)};",'responseBody':'{"a":1}'}
s,b=call('POST','/api/v1/api-mocks',body)
print('POST api-mocks',s,b[:250].replace('\n',' '))
print('HIT2',hit(u))
