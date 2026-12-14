import ssl,urllib.request,urllib.error
PID=371859; MT=open('/root/i85633/mocktok').read().strip()
ctx=ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
def hit(u):
    r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Accept':'*/*'})
    try:
        x=urllib.request.urlopen(r,timeout=25,context=ctx); return x.status,x.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code,e.read().decode('utf-8','replace')
    except Exception as e: return -1,repr(e)
cands=[
 "https://mock.eu.apidog.com/m1/%d-0-default/probe?apidogToken=%s"%(PID,MT),
 "https://mock.eu.apidog.com/m1/%d-0-1/probe?apidogToken=%s"%(PID,MT),
 "https://mock.eu.apidog.com/m1/%d-latest-default/probe?apidogToken=%s"%(PID,MT),
 "https://mock.eu.apidog.com/m2/%d-0-default/probe?apidogToken=%s"%(PID,MT),
]
for u in cands:
    st,bd=hit(u); print('%s => %s %s'%(u.split('apidogToken')[0], st, bd[:260].replace('\n',' ')))
