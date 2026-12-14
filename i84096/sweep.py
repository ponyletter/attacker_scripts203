from ssrf84096 import *
import sys
phase=sys.argv[1] if len(sys.argv)>1 else "sweep"
PORTS=[80,3000,5634,5636,6001,6379,8089,9000,9001,15672,5672,5432,3306,9090]
if phase=="sweep":
    T={}
    for i in range(1,13):
        for p in PORTS:
            u="http://172.18.0.%d%s/"%(i,"" if p==80 else ":%d"%p)
            T["n%d_%d"%(i,p)]=u
elif phase=="sweep2":
    # widened secondary ports after first pass
    P2=[8080,8081,8443,9091,9100,3001,3002,4000,5000,5001,5601,6000,7001,8000,8001,8888,10000,15692,27017,27018,6432,2375,2376]
    T={}
    for i in range(1,13):
        for p in P2:
            T["w%d_%d"%(i,p)]="http://172.18.0.%d:%d/"%(i,p)
out=run(T,conc=5)
json.dump(out,open('/root/i84096_%s.json'%phase,'w'))
print("DONE",phase,len(out))
