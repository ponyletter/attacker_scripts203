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
def hit(u,to=8):
    ctx=ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
    r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Accept':'*/*'})
    try:
        x=urllib.request.urlopen(r,timeout=to,context=ctx); return x.status,x.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code,e.read().decode('utf-8','replace')
    except Exception as e: return -1,repr(e)
u="https://mock.eu.apidog.com/m1/%d-0-default/probe?apidogToken=%s"%(PID,MT)
s,b=call('GET','/api/v1/api-details/%d'%APIID); base=json.loads(b)['data']
def setscript(ms):
    d=dict(base); d['mockScript']=ms; call('PUT','/api/v1/api-details/%d'%APIID,d)
tests={
 'setCode418':{'enable':True,'value':"$$.mockResponse.setCode(418)"},
 'setBodyX':{'enable':True,'value':"$$.mockResponse.setBody('X')"},
 'return418':{'enable':True,'value':"return {code:418, body:'RET418'}"},
 'loop':{'enable':True,'value':"while(true){}"},
 'scriptKey':{'enable':True,'script':"$$.mockResponse.setBody('SCRIPTKEY')"},
 'unknownVar':{'enable':True,'value':"foobar_undefined_zzz();"},
}
for n,ms in tests.items():
    setscript(ms); t0=time.time(); r=hit(u); dt=time.time()-t0
    print('%s dt=%.1f => %s %r'%(n,dt,r[0],r[1][:120]))
