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
def hit(u,to=10):
    ctx=ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
    r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Accept':'*/*'})
    try:
        x=urllib.request.urlopen(r,timeout=to,context=ctx); return x.status,x.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code,e.read().decode('utf-8','replace')
    except Exception as e: return -1,repr(e)
u="https://mock.eu.apidog.com/m1/%d-0-default/probe?apidogToken=%s"%(PID,MT)
# delete api-mocks
for mid in (398358,398359):
    print('DEL',mid,call('DELETE','/api/v1/api-mocks/%d'%mid)[0])
s,b=call('GET','/api/v1/api-details/%d'%APIID); d=json.loads(b)['data']
d['responses']=[{"id":"1","name":"Success","code":200,"contentType":"json","jsonSchema":{"type":"object","properties":{"id":{"type":"integer"},"name":{"type":"string"},"status":{"type":"string","enum":["available","sold"]},"tag":{"type":"string"}}},"itemSchema":{},"description":"","mediaType":"application/json","headers":[]}]
d['mockScript']={"enable":False,"value":""}
call('PUT','/api/v1/api-details/%d'%APIID,d)
print('NO-SCRIPT HIT',hit(u))
d['mockScript']={"enable":True,"value":"$$.mockResponse.setBody(JSON.stringify({marker:'I85633_EU_EXEC',p:(typeof process),rq:(typeof require),g:(typeof globalThis)}));$$.mockResponse.setCode(201);"}
call('PUT','/api/v1/api-details/%d'%APIID,d)
print('SCRIPT HIT',hit(u))
