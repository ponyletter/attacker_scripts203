import json, ssl, urllib.request, urllib.error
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
def hit(tokparam):
    ctx=ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
    q=('?apidogToken='+tokparam) if tokparam is not None else ''
    r=urllib.request.Request("https://mock.eu.apidog.com/m1/%d-0-default/probe%s"%(PID,q))
    try:
        x=urllib.request.urlopen(r,timeout=12,context=ctx); return x.status,x.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code,e.read().decode('utf-8','replace')
    except Exception as e: return -1,repr(e)
for sec in ['token','password','free']:
    s,b=call('PUT','/api/v1/projects/%d/settings'%PID,{'cloudMock':{'enable':True,'security':sec}})
    print('set security',sec,'=>',s, b[:150].replace('\n',' '))
    s2,sb=call('GET','/api/v1/projects/%d/settings'%PID); dj=json.loads(sb)['data']
    print('   stored cloudMock=',json.dumps(dj.get('cloudMock')))
    s3,ab=call('GET','/api/v1/projects/%d/cloud-mock-token'%PID)
    print('   token-endpoint',s3,ab[:120])
    print('   no-token hit=',hit(None)[0], ' wrong=',hit('WRONGX')[0])
