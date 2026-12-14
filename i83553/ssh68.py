import json,sys,os,time
sys.path.insert(0,'/root/i83553'); import nx
HOOK='i83553s'; WIDF='/root/i83553/wfid.txt'
CRED={'sshPassword':{'id':'5WDQOpl56orbLN69','name':'i79852-10-1-0-68-c'}}
def build(cmd):
    nodes=[
     {'parameters':{'path':HOOK,'httpMethod':'GET','responseMode':'lastNode','options':{}},'name':'Hook','type':'n8n-nodes-base.webhook','typeVersion':2,'webhookId':HOOK,'position':[0,0]},
     {'parameters':{'command':cmd},'name':'SSH','type':'n8n-nodes-base.ssh','typeVersion':1,'position':[240,0],'credentials':CRED}]
    return {'name':'i83553-ssh','nodes':nodes,'connections':{'Hook':{'main':[[{'node':'SSH','type':'main','index':0}]]}},'settings':{'executionOrder':'v1'}}
def ensure(cmd):
    wid=open(WIDF).read().strip() if os.path.exists(WIDF) else None
    if wid:
        sc,t=nx.req('/workflows/'+wid,'PUT',build(cmd))
        if sc!=200: wid=None
    if not wid:
        for i in range(3):
            sc,t=nx.req('/workflows','POST',build(cmd))
            if sc in (200,201): wid=json.loads(t)['id']; open(WIDF,'w').write(wid); break
            print('POST',sc,t[:150]); time.sleep(5)
        if not wid: return None
    for i in range(5):
        sc,t=nx.req('/workflows/%s/activate'%wid,'POST',{})
        if sc in (200,201): return wid
        print('ACT',sc,t[:100]); time.sleep(4)
    return wid
def main(cmd):
    if not ensure(cmd): print('NO WF'); return 1
    for i in range(3):
        code,txt=nx.web('/webhook/'+HOOK,timeout=150)
        if code==200:
            print(txt[:40000]); return 0
        print('WH',code,txt[:200]); time.sleep(6)
    return 1
if __name__=='__main__':
    cmd=sys.stdin.read()
    if len(sys.argv)>1 and os.path.exists(sys.argv[1]): cmd=open(sys.argv[1]).read()
    sys.exit(main(cmd))
