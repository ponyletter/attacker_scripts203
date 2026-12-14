import json,ssl,urllib.request,urllib.error
KEY="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI1ZmFhMjYyMS1hMjUzLTQ1YTUtOTRjMy0wMDk4YzRlNGE4NzkiLCJpc3MiOiJuOG4iLCJhdWQiOiJwdWJsaWMtYXBpIiwianRpIjoiYjRmYmYyODgtZjQwNi00ZjUxLWIwM2MtZWZhYTU0YmY3ZjNmIiwiaWF0IjoxNzgxMDU5NjE1fQ.9l2hwE5_VHxxlVSSLLHQC3FjEMy-Pog4qxlmD0l2Vsk"
ctx=ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
def g(p):
    r=urllib.request.Request("https://n8n.smartosc.com/api/v1"+p,headers={'X-N8N-API-KEY':KEY,'Accept':'application/json','User-Agent':'Mozilla/5.0'})
    return json.loads(urllib.request.urlopen(r,timeout=40,context=ctx).read())
seen={}
cur=None; n=0
while n<400:
    d=g('/workflows?limit=100'+('&cursor='+cur if cur else ''))
    for w in d['data']:
        for nd in w.get('nodes',[]):
            for t,c in (nd.get('credentials') or {}).items():
                seen[(t,c.get('id'),c.get('name'))]=1
    cur=d.get('nextCursor'); 
    if not cur: break
    n+=len(d['data'])
print('workflows scanned',n)
for k in seen: print(k)
