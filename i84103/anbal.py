import json
d=json.load(open('bal.json'))
rows=[]
for a,v in d.items():
    nv=v['native']/1e18
    st=(v['USDC']+v['USDT']+v['DAI']+v['USDCE'])/1e6
    wav=v['WAVAX']/1e18; we=v['WETHE']/1e18
    if nv>0 or st>0 or wav>0 or we>0:
        rows.append((a,nv,st,wav,we))
rows.sort(key=lambda r:-(r[1]+r[2]*1+r[3]*15))
print("nonzero addrs",len(rows))
for r in rows[:40]: print(r[0],"native %.4f"%r[1],"stable %.2f"%r[2],"wavax %.4f"%r[3],"weth %.6f"%r[4])
