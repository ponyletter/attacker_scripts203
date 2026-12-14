import re
s=open('/root/i82639/vol/str.txt','r',errors='replace').read()
pairs={}
for m in re.finditer(r'"newAddress":"(0x[0-9a-fA-F]{40})","encryptPriKey":"(.*?)","chainId":(\d+)([^}]{0,200})',s):
    addr=m.group(1).lower()
    ph=re.search(r'passcode_hash":"([^"]+)',m.group(4)+'"')
    pairs.setdefault(addr,set()).add(ph.group(1) if ph else '')
print('unique addr',len(pairs))
for a,v in pairs.items(): print(a,list(v))
# also global unique passcode hashes
hs=set(re.findall(r'passcode_hash":"([^"]+)"',s))
print('unique passcode',len(hs))
for h in list(hs)[:10]: print(h)
