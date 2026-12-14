from ssrf84096 import *
T={}
paths=["/phpmyadmin/","/phpMyAdmin/","/adminer.php","/adminer/","/pma/","/mysqladmin/","/db/","/robots.txt","/nginx_status","/status","/favicon.ico","/index.php","/api/","/console/","/manage/","/docs/","/swagger-ui/","/actuator/health"]
for i,p in enumerate(paths):
    T["p%d"%i]="http://172.18.0.1"+p
out=run(T,conc=4)
json.dump(out,open('/root/i84096_paths.json','w'))
print("DONE",len(out))
