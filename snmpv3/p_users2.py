import sys,time,socket,random
from ber import *
from snmp import *
host=sys.argv[1] if len(sys.argv)>1 else '142.215.53.1'
pkt=build_v3(random.randint(1,2**28), engineid=b'', boots=0, tm=0, user=b'', flags=0x04,
             varbinds=[(t_oid('1.3.6.1.2.1.1.1.0'),t_null())])
data,addr=send(pkt,host,timeout=4)
if not data: print('NO DISCOVERY REPLY'); sys.exit(1)
d=parse_v3(data); eid=d['engineid']; boots=d['boots']; tm=d['time']
print('ENGINE eid=%s boots=%d time=%d' % (eid.hex(),boots,tm))
users=['','initial','admin','public','snmpv3','monitor','guest','root','fs','fssnmp','private','manager',
       'snmpuser','snmpadmin','nms','zabbix','zbx','onfinality','onf','noc','ops','netops','cisco','network','supervisor']
for user in users:
    u=user.encode()
    pkt=build_v3(random.randint(1,2**28), engineid=eid, boots=boots, tm=tm, user=u, flags=0x04,
                 pdu_tag=0xA0, varbinds=[(t_oid('1.3.6.1.2.1.1.1.0'),t_null())])
    data,addr=send(pkt,host,timeout=3)
    if not data:
        print('user=%-12s -> timeout' % user); continue
    r=parse_v3(data)
    desc=[]
    for vb in r['vbs']:
        if vb[0]==0x30:
            items=dec_seq(vb[1])
            if len(items)>=2:
                ot,ov=items[0]; vt,vv=items[1]
                desc.append(oid_str(ov)+'='+val_repr(vt,vv))
    print('user=%-12s flags=%x pdu=%x %s' % (user,r['flags'],r['pdu_tag'],' | '.join(desc)[:150]))
    time.sleep(0.4)
