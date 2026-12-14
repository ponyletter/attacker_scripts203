import sys,json,urllib.request,urllib.error,ssl
BASE=sys.argv[1] if len(sys.argv)>1 and sys.argv[1].startswith('http') else "https://api.eu.apidog.com"
args=sys.argv[2:] if (len(sys.argv)>1 and sys.argv[1].startswith('http')) else sys.argv[1:]
METHOD=args[0]; PATH=args[1]
BODY=json.loads(args[2]) if len(args)>2 and args[2] else None
TOK=open('/root/i85633/tok').read().strip()
DEV=open('/root/i85633/dev').read().strip() if __import__('os').path.exists('/root/i85633/dev') else "e29ac6b9d69c"
H={'Authorization':TOK,'X-Device-Id':DEV,'X-Client-Version':'2.8.57','X-Client-Mode':'WEB','Origin':'https://app.eu.apidog.com','Referer':'https://app.eu.apidog.com/','Accept':'application/json','Content-Type':'application/json','User-Agent':'Mozilla/5.0'}
data=json.dumps(BODY).encode() if BODY is not None else None
url=PATH if PATH.startswith('http') else BASE+PATH
req=urllib.request.Request(url,data=data,method=METHOD,headers=H)
ctx=ssl.create_default_context()
try:
    r=urllib.request.urlopen(req,timeout=40,context=ctx); print("HTTP",r.status); print(r.read().decode(errors='replace')[:6000])
except urllib.error.HTTPError as e:
    print("HTTP",e.code); print(e.read().decode(errors='replace')[:6000])
except Exception as e:
    print("ERR",repr(e))
