import sys,time,random
from ber import *
from snmp import send, parse_v3, build_v3, t_oid, t_null, show

def build_v2c(comm, pdu_tag=0xA0, oid='1.3.6.1.2.1.1.1.0', reqid=None):
    if reqid is None: reqid=random.randint(1,2**31-1)
    vb=t_seq(t_seq(t_oid(oid), t_null()))
    pdu=t_pdu(pdu_tag, t_int(reqid), t_int(0), t_int(0), vb)
    return t_seq(t_int(1), t_oct(comm), pdu)

def parse_v2c(data):
    t,v,_=decode(data,0); parts=dec_seq(v)
    ver=int.from_bytes(parts[0][1],'big'); comm=parts[1][1]
    pdu=dec_seq(parts[2][1])
    errst=int.from_bytes(pdu[1][1],'big'); vbs=dec_seq(pdu[3][1])
    out=[]
    for vb in vbs:
        items=dec_seq(vb[1])
        if len(items)>=2:
            ot,ov=items[0]; vt,vv=items[1]
            from snmp import oid_str,val_repr
            out.append(oid_str(ov)+'='+val_repr(vt,vv))
    return ver,comm,errst,out

hosts=sys.argv[1:] or ['142.215.53.1','142.215.53.2']
for h in hosts:
    for comm in [b'public',b'private',b'fs',b'FS',b'admin']:
        data,addr=send(build_v2c(comm),h,timeout=2.5)
        if data:
            try:
                print('v2c',h,comm.decode(),'->',parse_v2c(data))
            except Exception as e:
                print('v2c',h,comm.decode(),'RAW',data.hex()[:80])
        else:
            print('v2c',h,comm.decode(),'-> no response')
        time.sleep(0.3)
    # v3 discovery
    data,addr=send(build_v3(random.randint(1,2**28),engineid=b'',flags=0x04,varbinds=[(t_oid('1.3.6.1.2.1.1.1.0'),t_null())]),h,timeout=3)
    if data:
        r=parse_v3(data); print('v3disc',h,'eid',r['engineid'].hex(),'boots',r['boots'],'time',r['time'])
    else:
        print('v3disc',h,'-> no response')
