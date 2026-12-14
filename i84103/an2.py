import json,collections,datetime
L=json.load(open('logs_Transfer_HLP.json'))
print("n",len(L))
bl=[int(x['blockNumber'],16) for x in L]
print("range",min(bl),max(bl),datetime.datetime.utcfromtimestamp(int(L[0]['timeStamp'],16)))
c=collections.Counter(bl)
print("max per block",c.most_common(3))
print("blocks",len(c))
zero='0x0000000000000000000000000000000000000000000000000000000000000000'
mint=[x for x in L if x['topics'][1]==zero]
burn=[x for x in L if len(x['topics'])>2 and x['topics'][2]==zero]
print("mint",len(mint),"burn",len(burn),"other",len(L)-len(mint)-len(burn))
vals=[int(x['data'],16) for x in L if x['data'] and x['data']!='0x']
print("sum all",sum(vals)/1e18)
print("sum mint",sum(int(x['data'],16) for x in mint)/1e18)
for x in L[:3]: print(x['blockNumber'],x['topics'])
# mints after 90M?
print("mint max block",max(int(x['blockNumber'],16) for x in mint))
