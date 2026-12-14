import sys,time,socket,random
from ber import *
from snmp import *
host=sys.argv[1] if len(sys.argv)>1 else '142.215.53.1'
pkt=build_v3(random.randint(1000,2**28), engineid=b'', boots=0, tm=0, user=b'', flags=0x04,
             pdu_tag=0xA0, varbinds=[(t_oid('1.3.6.1.2.1.1.1.0'),t_null())])
print('pkt',pkt.hex())
for attempt in range(3):
    data,addr=send(pkt,host,timeout=4)
    if data:
        print('GOT reply',len(data),'from',addr)
        print(data.hex())
        r=parse_v3(data)
        print('engineid=',r['engineid'].hex(),'boots=',r['boots'],'time=',r['time'],'user=',r['user'],
              'flags=',hex(r['flags']),'pdutag=',hex(r['pdu_tag']),'errst=',r['errst'],'errinx=',r['errinx'])
        show(r)
        break
    else:
        print('attempt',attempt,'NO REPLY')
