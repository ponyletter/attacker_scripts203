import json,collections,datetime
d=json.load(open('tokentx.json'))
for sym,v in d.items():
    rows=v['tx']
    if not rows: print(sym,'no rows'); continue
    ts=[int(r['timeStamp']) for r in rows]
    frm=collections.Counter(r['from'].lower() for r in rows)
    to=collections.Counter(r['to'].lower() for r in rows)
    vals=[int(r['value']) for r in rows]
    meth=collections.Counter(r.get('functionName','') for r in rows)
    print('==',sym,'n',len(rows),'range',datetime.datetime.utcfromtimestamp(min(ts)).isoformat(),'->',datetime.datetime.utcfromtimestamp(max(ts)).isoformat())
    print(' distinct from',len(frm),'to',len(to))
    print(' top from',frm.most_common(5))
    print(' top to',to.most_common(5))
    print(' mint(0x0) count',frm.get('0x0000000000000000000000000000000000000000',0),'sum',sum(v for r,v in zip(rows,vals) if r['from'].lower().startswith('0x000000000000')))
    print(' methods',meth.most_common(8))
    print(' zero-value',sum(1 for x in vals if x==0))
