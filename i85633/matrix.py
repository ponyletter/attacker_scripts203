import json, ssl, urllib.request, urllib.error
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
u="https://mock.eu.apidog.com/m1/%d-0-default/probe?apidogToken=%s"%(PID,MT)
tests = {
 'A_return': "return {code:201, body:'RET_OK'}",
 'B_setBody': "$$.mockResponse.setBody('BODY_OK')",
 'C_typeofDollar': "var x=(function(){try{return typeof $$}catch(e){return 'err:'+e.message}})(); $$.mockResponse.setBody('DOLLAR='+x)",
 'D_env': "var p=(function(){try{return typeof process}catch(e){return 'perr'}})();var r=(function(){try{return typeof require}catch(e){return 'rerr'}})();var g=(function(){try{return typeof globalThis}catch(e){return 'gerr'}})();$$.mockResponse.setBody(JSON.stringify({process:p,require:r,global:g}))",
 'E_setCodeType': "var s=(function(){try{return typeof $$.mockResponse.setCode}catch(e){return 'e:'+e.message}})();$$.mockResponse.setBody('SC='+s)",
}
for name,val in tests.items():
    s,b=call('PUT','/api/v1/api-details/%d'%APIID,{'mockScript':{'enable':True,'value':val}})
    st,body=hit(u)
    print('%s PUT=%s HIT=%s BODY=%r'%(name,s,st,body[:200]))
