import json,urllib.request,time,os
AV="https://avax-mainnet.g.alchemy.com/v2/KV-1qzNClgdmikQ1q25lL"
holders=json.load(open('holders.json'))
logs=json.load(open('logs_Transfer_HLP.json'))
zero='0x0000000000000000000000000000000000000000000000000000000000000000'
addrs=set()
bal={}
for r in holders.get('HLP',[]):
    a=r['TokenHolderAddress'].lower(); addrs.add(a); bal[a]=int(r['TokenHolderQuantity'])
for x in logs:
    addrs.add('0x'+x['topics'][1][-40:]); addrs.add('0x'+x['topics'][2][-40:])
addrs.discard('0x'+'0'*40); addrs.discard('0x0000000000000000000000000000000000000000')
addrs=sorted(addrs)
print("unique addrs",len(addrs))
def rpc_batch(calls):
    d=json.dumps(calls).encode()
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(AV,data=d,headers={"Content-Type":"application/json"}),timeout=60) as r: return json.loads(r.read())
        except Exception as e: time.sleep(1+k); err=str(e)[:100]
    return {"error":err}
code={}
if os.path.exists('code.json'): code=json.load(open('code.json'))
todo=[a for a in addrs if a not in code]
print("todo",len(todo))
for i in range(0,len(todo),100):
    ch=todo[i:i+100]
    calls=[{"jsonrpc":"2.0","id":j,"method":"eth_getCode","params":[a,"latest"]} for j,a in enumerate(ch)]
    r=rpc_batch(calls)
    res=r if isinstance(r,list) else r.get("result",[])
    if not isinstance(res,list): print("ERR",i,str(r)[:150]); break
    for it in res:
        code[ch[it["id"]]]=it.get("result","0x")
    if i%1000==0:
        json.dump(code,open('code.json','w')); print(i,len(code),flush=True)
json.dump(code,open('code.json','w'))
contr=[a for a,v in code.items() if v and v!='0x' and len(v)>2]
print("contracts",len(contr),"eoa",len(code)-len(contr))
json.dump(contr,open('contracts.json','w'))
