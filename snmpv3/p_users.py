import sys,time,socket,random
from ber import *
from snmp import *
host=sys.argv[1] if len(sys.argv)>1 else '142.215.53.1'
# discovery
pkt=build_v3(random.randint(1,2**28), engineid=b'', boots=0, tm=0, user=b'', flags=0x04,
             varbinds=[(t_oid('1.3.6.1.2.1.1.1.0'),t_null())])
data,addr=send(pkt,host,timeout=4)
if not data: print('NO DISCOVERY REPLY'); sys.exit(1)
d=parse_v3(data)
eid=d['engineid']; boots=d['boots']; tm=d['time']
print('ENGINE eid=%s boots=%d time=%d' % (eid.hex(),boots,tm))
# candidate users noAuthNoPriv
users=[b'', b'initial', b'admin', b'public', b'snmpv3', b'monitor', b'guest', b'root', b'fs', b'fssnmp', b'private', b'manager']
for u in users:
    pkt=build_v3(random.randint(1,2**28), engineid=eid, boots=boots, tm=tm, user=u, flags=0x04,
                 pdu_tag=0xA0, varbinds=[(t_oid('1.3.6.1.2.1.1.1.0'),t_null())])
    data,addr=send(pkt,host,timeout=3)
    if not data:
        print('user=%-8s -> timeout' % u.decode()); continue
    r=parse_v3(data)
    vbdesc=[]
    for vb in r['vbs']:
        if vb[0]==0x30:
            items=dec_seq(vb[1])
            if len(items)>=2:
                vt,vv=items[1]
                vbdesc.append(val_repr(vt,vv))
    print('user=%-8s flags=%x pdutag=%x errst=%d errinx=%d %s' % (u.decode(),r['flags'],r['pdu_tag'],r['errst'],r['errinx'],' | '.join(vbdesc)[:160]))
    time.sleep(0.5)
