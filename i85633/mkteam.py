import json,urllib.request,urllib.error
BASE="https://api.eu.apidog.com"
TOK=open('/root/i85633/tok').read().strip(); DEV="e29ac6b9d69c"
def call(method,path,body=None):
    H={'Authorization':TOK,'X-Device-Id':DEV,'X-Client-Version':'2.8.57','X-Client-Mode':'WEB','Origin':'https://app.eu.apidog.com','Accept':'application/json','Content-Type':'application/json','User-Agent':'Mozilla/5.0'}
    data=json.dumps(body).encode() if body is not None else None
    r=urllib.request.Request(BASE+path,data=data,method=method,headers=H)
    try:
        x=urllib.request.urlopen(r,timeout=25); b=x.read().decode('utf-8','replace'); return x.status,b
    except urllib.error.HTTPError as e: return e.code,e.read().decode('utf-8','replace')
    except Exception as e: return -1,repr(e)
tests=[
 ("POST","/api/v1/teams",{"name":"i85633t"}),
 ("POST","/api/v1/team",{"name":"i85633t"}),
 ("POST","/api/v1/user/teams",{"name":"i85633t"}),
 ("POST","/api/v1/organizations/0/teams",{"name":"i85633t"}),
 ("POST","/api/v1/teams/create",{"name":"i85633t"}),
 ("POST","/api/v1/projects",{"name":"i85633proj","teamId":0}),
 ("POST","/api/v1/projects",{"name":"i85633proj"}),
]
for m,p,b in tests:
    s,r=call(m,p,b)
    print(m,p,'=>',s,(r if not r.lstrip().startswith('<') else '<HTML>')[:220].replace('\n',' '))
