import json,urllib.request,urllib.error,time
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
for label,f in [("GET project",lambda:call('GET','/api/v1/projects/%d'%PID)),
                ("GET members",lambda:call('GET','/api/v1/projects/%d/members'%PID))]:
    s,b=f(); print(label,s,b[:300].replace('\n',' '))
# try create variations
for body in [
  {'projectId':PID,'name':'probe','method':'get','path':'/probe','status':'developing'},
  {'projectId':PID,'name':'probe','method':'GET','path':'/probe','status':'developing','type':'http','folderId':None},
  {'projectId':PID,'name':'probe','method':'get','path':'/probe','status':'developing','folderId':0},
]:
    s,b=call('POST','/api/v1/api-details',body)
    print('CREATE',s,b[:260].replace('\n',' '))
    if s==200:
        try:
            apiid=json.loads(b)['data']['id']; print('APIID',apiid); open('/root/i85633/apiid','w').write(str(apiid)); break
        except Exception as e: print('parse',e)
