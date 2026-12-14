import socket,struct,time,random
from ber import *

SYS = {'sysDescr':'1.3.6.1.2.1.1.1.0','sysObjectID':'1.3.6.1.2.1.1.2.0','sysName':'1.3.6.1.2.1.1.5.0',
       'sysUpTime':'1.3.6.1.2.1.1.3.0','sysContact':'1.3.6.1.2.1.1.4.0','sysLocation':'1.3.6.1.2.1.1.6.0',
       'ifNumber':'1.3.6.1.2.1.2.1.0'}

def build_v3(msgid, engineid=b'', boots=0, tm=0, user=b'', auth=b'', priv=b'', flags=None,
             pdu_tag=0xA0, varbinds=None, reqid=None, ctx_engineid=None, authflag=False, privflag=False):
    if varbinds is None: varbinds=[(t_oid(SYS['sysDescr']), t_null())]
    if reqid is None: reqid=random.randint(1,2**31-1)
    if ctx_engineid is None: ctx_engineid=engineid
    vb=b''.join(t_seq(o,v) for o,v in varbinds)
    pdu=t_pdu(pdu_tag, t_int(reqid), t_int(0), t_int(0), t_seq(vb))
    scoped=t_seq(t_oct(ctx_engineid), t_oct(b''), pdu)
    usm = t_seq(t_oct(engineid), t_int(boots), t_int(tm), t_oct(user), t_oct(auth), t_oct(priv))
    f=0
    if authflag: f|=1
    if privflag: f|=2
    if flags is not None: f=flags
    globald = t_seq(t_int(msgid), t_int(65507), tlv(0x04,bytes([f])), t_int(3))
    msg = globald + t_oct(usm) + scoped
    return t_seq(t_int(3), msg)

def send(pkt, host, port=161, timeout=3):
    s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM); s.settimeout(timeout)
    s.sendto(pkt,(host,port))
    try:
        data,addr=s.recvfrom(65535); return data,addr
    except socket.timeout:
        return None,None
    finally:
        s.close()

def parse_v3(data):
    t,v,_=decode(data,0)
    parts=dec_seq(v)  # version, global, secparams, msgData
    ver=int.from_bytes(parts[0][1],'big')
    gd=dec_seq(parts[1][1])
    msgid=int.from_bytes(gd[0][1],'big'); maxsize=int.from_bytes(gd[1][1],'big')
    flags=gd[2][1][0]; secmodel=int.from_bytes(gd[3][1],'big')
    usm_raw=parts[2][1]
    _t,_inner,_=decode(usm_raw,0)
    usm=dec_seq(_inner)
    eid=usm[0][1]; boots=int.from_bytes(usm[1][1],'big'); tm=int.from_bytes(usm[2][1],'big')
    user=usm[3][1]; auth=usm[4][1]; priv=usm[5][1]
    md=dec_seq(parts[3][1])  # ctxEngineID, ctxName, PDU
    ctxeid=md[0][1]; ctxname=md[1][1]
    pdu_tag, pdu_val = md[2][0], md[2][1]
    pdu=dec_seq(pdu_val)
    reqid=int.from_bytes(pdu[0][1],'big'); errst=int.from_bytes(pdu[1][1],'big'); errinx=int.from_bytes(pdu[2][1],'big')
    vbs=dec_seq(pdu[3][1])
    return {'ver':ver,'msgid':msgid,'flags':flags,'secmodel':secmodel,'engineid':eid,'boots':boots,'time':tm,
            'user':user,'ctxeid':ctxeid,'ctxname':ctxname,'pdu_tag':pdu_tag,'reqid':reqid,'errst':errst,
            'errinx':errinx,'vbs':vbs}

def oid_str(val):
    if not val: return ''
    first=val[0]; parts=[str(first//40),str(first%40)]; i=1
    while i<len(val):
        n=0
        while i<len(val) and val[i]&0x80: n=(n<<7)|(val[i]&0x7f); i+=1
        if i<len(val): n=(n<<7)|val[i]; i+=1
        parts.append(str(n))
    return '.'.join(parts)

def val_repr(t,v):
    if t==0x06: return 'OID '+oid_str(v)
    if t==0x04:
        try: return 'OCT '+repr(v.decode('utf8','replace'))[:200]
        except: return 'OCT '+v[:50].hex()
    if t==0x02: return 'INT '+str(int.from_bytes(v,'big',signed=True))
    if t in (0x41,0x42,0x43,0x46): return 'NUM '+str(int.from_bytes(v,'big'))
    if t==0x05: return 'NULL'
    if t==0x40: return 'IP '+'.'.join(str(x) for x in v)
    if t==0x24: return 'Opaque'
    return 'tag'+hex(t)+' '+v[:40].hex()

def show(resp):
    for oidv,valv in resp['vbs']:
        pass
    for vb in resp['vbs']:
        if vb[0]==0x30:
            items=dec_seq(vb[1])
            if len(items)>=2:
                ot,ov=items[0]; vt,vv=items[1]
                print(' ',oid_str(ov),'=',val_repr(vt,vv))
