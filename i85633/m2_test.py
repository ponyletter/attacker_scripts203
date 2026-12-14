import ssl, urllib.request, urllib.error
HOST="https://mock.eu.apidog.com"; APIID=4628938; MT=open('/root/i85633/mocktok').read().strip()
ctx=ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
def req(path):
    r=urllib.request.Request(HOST+path)
    try:
        x=urllib.request.urlopen(r,timeout=15,context=ctx); return x.status, x.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code, e.read().decode('utf-8','replace')
    except Exception as e: return -1,repr(e)
# vary only project segment, keep OUR endpoint id -> tests if project segment is validated
for p in [
 '/m2/371859-0-default/%d'%APIID,   # our real project
 '/m2/999999-0-default/%d'%APIID,   # nonexistent project, our endpoint id
 '/m2/371843-0-default/%d'%APIID,   # our other project, our endpoint id
 '/m2/1-0-default/%d'%APIID,        # another numeric project, our endpoint id
 '/m2/0-0-default/%d'%APIID,
 '/m2/abc-0-default/%d'%APIID,
 '/m2/999999-0-default/99999999',   # nonexistent project + nonexistent id (expect 404)
 '/m2/999999-0-default/1',
]:
    s,b=req(p); print(p,'=>',s,b[:150].replace('\n',' '))
