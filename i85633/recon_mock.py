import ssl, urllib.request, urllib.error, time, json
HOST="https://mock.eu.apidog.com"
PID=371859; MT=open('/root/i85633/mocktok').read().strip()
ctx=ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
def req(method,path,headers=None,body=None,to=15):
    url=HOST+path
    r=urllib.request.Request(url,data=body,method=method,headers=headers or {})
    try:
        x=urllib.request.urlopen(r,timeout=to,context=ctx)
        return x.status, dict(x.headers), x.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read().decode('utf-8','replace')
    except Exception as e:
        return -1, {}, repr(e)
def show(method,path,headers=None,body=None):
    st,h,b=req(method,path,headers,body)
    keys=['Server','via','x-amzn-requestid','x-amzn-errortype','x-amz-apigw-id','x-amz-cf-id','x-cache','Content-Type','Access-Control-Allow-Origin','Access-Control-Allow-Headers','Access-Control-Allow-Methods','x-frame-options','content-length']
    kl=[x.lower() for x in keys]
    hh='; '.join('%s=%s'%(k,v) for k,v in h.items() if k.lower() in kl)
    print('%s %s => %s | %s | %r'%(method,path,st,hh,b[:160].replace('\n',' ')))
print('--- host/stage/route probe ---')
for p in ['/','/ping','/ping/','/PING','/health','/healthz','/status','/version','/metrics','/m1','/m1/','/m2','/m2/','/mock','/mock/','/prod','/dev','/prod/ping','/dev/ping','/default','/stage','/api','/favicon.ico']:
    show('GET',p)
print('--- token/auth behavior ---')
show('GET','/m1/%d-0-default/probe'%PID)
show('GET','/m1/%d-0-default/probe?apidogToken=%s'%(PID,MT))
show('GET','/m1/%d-0-default/probe?apidogToken=WRONGTOKEN'%PID)
show('GET','/m1/%d-0-default/probe?x-apidog-token=%s'%(PID,MT))
show('GET','/m1/%d-0-default/probe'%PID,headers={'x-apidog-token':MT})
print('--- m2 id mode ---')
show('GET','/m2/%d-0-default/probe?apidogToken=%s'%(PID,MT))
show('GET','/m2/%d?apidogToken=%s'%(PID,MT))
show('GET','/m2/%d-0-default/probe'%PID)
print('--- mock prefix ---')
show('GET','/mock/%d-0-default/probe?apidogToken=%s'%(PID,MT))
show('GET','/mock/%d?apidogToken=%s'%(PID,MT))
print('--- error leaks ---')
show('GET','/m1/abc/def')
show('GET','/m1/999999-0-default/x?apidogToken=%s'%MT)
show('GET','/m1/%d-99-default/probe?apidogToken=%s'%(PID,MT))
show('GET','/m1/%d-0-zzz/probe?apidogToken=%s'%(PID,MT))
show('GET','/m1/%d-0-default/no-such-path?apidogToken=%s'%(PID,MT))
print('--- verbs / CORS ---')
show('OPTIONS','/m1/%d-0-default/probe?apidogToken=%s'%(PID,MT),headers={'Origin':'https://evil.example','Access-Control-Request-Method':'GET'})
show('GET','/m1/%d-0-default/probe?apidogToken=%s'%(PID,MT),headers={'Origin':'https://evil.example'})
show('POST','/ping')
show('PUT','/ping')
show('HEAD','/ping')
show('TRACE','/ping')
print('--- path normalization ---')
for p in ['//ping','/ping/../ping','/%2e%2e/ping','/m1/%d-0-default/..%%2f..%%2fping'%PID,'/m1//%d-0-default/probe?apidogToken=%s'%(PID,MT),'/m1/%d-0-default/probe/?apidogToken=%s'%(PID,MT),'/m1/%d-0-DEFAULT/probe?apidogToken=%s'%(PID,MT)]:
    show('GET',p)
