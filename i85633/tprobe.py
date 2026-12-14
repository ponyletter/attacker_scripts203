import json,urllib.request,urllib.error
BASE="https://api.eu.apidog.com"
TOK=open('/root/i85633/tok').read().strip()
DEV="e29ac6b9d69c"
H={'Authorization':TOK,'X-Device-Id':DEV,'X-Client-Version':'2.8.57','X-Client-Mode':'WEB','Origin':'https://app.eu.apidog.com','Accept':'application/json','User-Agent':'Mozilla/5.0'}
def g(path):
    r=urllib.request.Request(BASE+path,headers=H)
    try:
        x=urllib.request.urlopen(r,timeout=25); b=x.read().decode('utf-8','replace'); return x.status,b
    except urllib.error.HTTPError as e: return e.code,e.read().decode('utf-8','replace')
    except Exception as e: return -1,repr(e)
for p in ["/api/v1/user/teams","/api/v1/user/default-team","/api/v1/teams/current","/api/v1/team","/api/v1/organizations","/api/v1/user/organizations","/api/v1/user/memberships","/api/v1/memberships","/api/v1/user/team","/api/v1/user?withTeams=true","/api/v1/user/info","/api/v1/projects?teamId=0"]:
    s,b=g(p)
    short=b if not b.lstrip().startswith('<') else '<HTML redirect>'
    print(p,'=>',s,short[:160].replace('\n',' '))
