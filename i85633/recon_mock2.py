import ssl, socket, urllib.request, urllib.error
HOST="https://mock.eu.apidog.com"; PID=371859; APIID=4628938
MT=open('/root/i85633/mocktok').read().strip()
ctx=ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
def req(method,path,headers=None,to=15):
    r=urllib.request.Request(HOST+path,method=method,headers=headers or {})
    try:
        x=urllib.request.urlopen(r,timeout=to,context=ctx); return x.status, dict(x.headers), x.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code, dict(e.headers), e.read().decode('utf-8','replace')
    except Exception as e: return -1,{},repr(e)
def show(m,p,h=None):
    s,hh,b=req(m,p,h); print('%s %s => %s | %r'%(m,p,s,b[:170].replace('\n',' ')))
print('--- m2 id mode (apiDetailId) ---')
for p in ['/m2/%d-0-default/%d'%(PID,APIID),'/m2/%d-0-default/%d?apidogToken=%s'%(PID,APIID,MT),'/m2/%d-0-%d'%(PID,APIID),'/m2/%d-%d-default'%(PID,APIID)]:
    show('GET',p)
print('--- numeric path under m1 ---')
show('GET','/m1/%d-0-default/%d?apidogToken=%s'%(PID,APIID,MT))
print('--- debug/config probing ---')
for p in ['/debug/pprof/','/debug/vars','/__debug','/.env','/env','/config','/robots.txt','/m1/__debug','/ping?debug=1','/m1/%d-0-default/__debug'%PID]:
    show('GET',p)
print('--- host override to execute-api alias ---')
show('GET','/ping',{'Host':'d-95261qy3z5.execute-api.eu-west-1.amazonaws.com'})
show('GET','/m1/%d-0-default/probe'%PID,{'Host':'d-95261qy3z5.execute-api.eu-west-1.amazonaws.com'})
show('GET','/ping',{'X-Forwarded-Host':'internal-mock-internal.example'})
print('--- empty vs absent token ---')
show('GET','/m1/%d-0-default/probe?apidogToken='%PID)
show('GET','/m1/%d-0-default/probe'%PID)
print('--- TLS cert SANs ---')
try:
    s=socket.create_connection(('mock.eu.apidog.com',443),timeout=10)
    ss=ctx.wrap_socket(s,server_hostname='mock.eu.apidog.com')
    cert=ss.getpeercert()
    print('subject',cert.get('subject')); print('issuer',cert.get('issuer')); print('SAN',cert.get('subjectAltName'))
    ss.close()
except Exception as e:
    print('tls err',repr(e))
