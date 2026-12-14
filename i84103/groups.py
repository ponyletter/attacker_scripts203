import json,hashlib,collections
code=json.load(open('code2.json')); bal=json.load(open('bal.json'))
holders={r['TokenHolderAddress'].lower():int(r['TokenHolderQuantity']) for r in json.load(open('holders.json'))['HLP']}
g=collections.defaultdict(list); eoa=[]
for a,c in code.items():
    if not c or c=='0x': eoa.append(a); continue
    g[hashlib.sha256(c.encode()).hexdigest()[:16]].append((a,len(c)//2-1))
print("total",len(code),"eoa",len(eoa),"contracts",sum(len(v) for v in g.values()),"groups",len(g))
for h,v in sorted(g.items(), key=lambda kv:-len(kv[1]))[:12]:
    n=len(v); sz=v[0][1]
    hlp=sum(holders.get(a,0) for a,_ in v)
    print(h,"n",n,"codesize",sz,"HLPsum",hlp,"sample",v[0][0])
# non-main groups: list contracts with HLP>0 or unusual size
print("== all groups")
for h,v in sorted(g.items(), key=lambda kv:-len(kv[1])):
    print(h,len(v),v[0][1],v[0][0])
