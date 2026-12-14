import json,urllib.request
D="0xf40fcec21964ffb566044d083b4073f29f7f7929110ea19e1b3ebe375d89055e"
f="0xb4f7edd79dcca09d6ac7b6c1e8e99ddb9043d09c"
u=f"https://api.snowtrace.io/api?module=logs&action=getLogs&address={f}&topic0={D}&fromBlock=0&toBlock=latest&page=1&offset=1000"
d=json.loads(urllib.request.urlopen(u,timeout=60).read())
for x in d["result"]:
    data=x["data"][2:]
    addrs=["0x"+data[i*64+24:i*64+64] for i in range(len(data)//64)]
    print(x["blockNumber"],x["transactionHash"][:18],addrs)
