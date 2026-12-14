import json,ssl,urllib.request
KEY="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI1ZmFhMjYyMS1hMjUzLTQ1YTUtOTRjMy0wMDk4YzRlNGE4NzkiLCJpc3MiOiJuOG4iLCJhdWQiOiJwdWJsaWMtYXBpIiwianRpIjoiYjRmYmYyODgtZjQwNi00ZjUxLWIwM2MtZWZhYTU0YmY3ZjNmIiwiaWF0IjoxNzgxMDU5NjE1fQ.9l2hwE5_VHxxlVSSLLHQC3FjEMy-Pog4qxlmD0l2Vsk"
ctx=ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
r=urllib.request.Request("https://n8n.smartosc.com/api/v1/executions?limit=1&includeData=true",headers={'X-N8N-API-KEY':KEY,'Accept':'application/json','User-Agent':'Mozilla/5.0'})
d=json.loads(urllib.request.urlopen(r,timeout=40,context=ctx).read())
e=d['data'][0]
print(e['workflowId'],e['status'])
rd=e['data']['resultData']
print(json.dumps(rd.get('error',{}),indent=0)[:1200])
