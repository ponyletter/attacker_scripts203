import json,urllib.request,urllib.error,ssl
BASE="https://api.eu.apidog.com"
TOK=open('/root/i85633/tok').read().strip(); DEV="e29ac6b9d69c"; TEAM=19780
PID=int(open('/root/i85633/pid').read()); APIID=int(open('/root/i85633/apiid').read())
MT=open('/root/i85633/mocktok').read().strip() if __import__('os').path.exists('/root/i85633/mocktok') else "pKsqi8skWoISHmFpH1jxuh4bVHeLXRDp"
def call(method,path,body=None):
    H={'Authorization':TOK,'X-Device-Id':DEV,'X-Client-Version':'2.8.57','X-Client-Mode':'WEB','Origin':'https://app.eu.apidog.com','Accept':'application/json','Content-Type':'application/json','User-Agent':'Mozilla/5.0','X-Team-Id':str(TEAM),'X-Project-Id':str(PID)}
    data=json.dumps(body).encode() if body is not None else None
    r=urllib.request.Request(BASE+path,data=data,method=method,headers=H)
    try:
        x=urllib.request.urlopen(r,timeout=30); return x.status,x.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code,e.read().decode('utf-8','replace')
    except Exception as e: return -1,repr(e)
script = "$$.mockResponse.setCode(200); $$.mockResponse.setBody(JSON.stringify({marker:'I85633_EXEC', hasProcess:(typeof process), hasRequire:(typeof require), hasGlobal:(typeof globalThis), hasBuffer:(typeof Buffer)}));"
s,b=call('PUT','/api/v1/api-details/%d'%APIID,{'mockScript':{'enable':True,'value':script}})
print('PUT mockScript',s,b[:200].replace('\n',' '))
ctx=ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
def hit(u):
    r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Accept':'*/*'})
    try:
        x=urllib.request.urlopen(r,timeout=25,context=ctx); return x.status,x.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code,e.read().decode('utf-8','replace')
    except Exception as e: return -1,repr(e)
cands=[
 "https://mock.eu.apidog.com/m1/%d-0-default/probe?apidogToken=%s"%(PID,MT),
 "https://mock.eu.apidog.com/m1/%d-latest-1/probe?apidogToken=%s"%(PID,MT),
 "https://mock.eu.apidog.com/m1/%d-0-1/probe?apidogToken=%s"%(PID,MT),
 "https://mock.eu.apidog.com/m1/%d-latest-default/probe?apidogToken=%s"%(PID,MT),
 "https://mock.eu.apidog.com/m2/%d-0-default/probe?apidogToken=%s"%(PID,MT),
 "https://mock.eu.apidog.com/m2/%d-latest-1?apidogToken=%s"%(PID,MT),
]
for u in cands:
    st,bd=hit(u); print('%s => %s %s'%(u.split('apidogToken')[0], st, bd[:200].replace('\n',' ')))
