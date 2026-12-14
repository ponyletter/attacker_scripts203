import hashlib,hmac,random
from ber import *
from snmp import build_v3, parse_v3, t_oid, t_null, show

def password_to_key(pw, algo):
    h = hashlib.md5 if algo=='md5' else hashlib.sha1
    pw = pw.encode() if isinstance(pw,str) else pw
    # 1MB of repeated passphrase
    n = 1048576
    data = (pw * (n//len(pw)+1))[:n]
    return h(data).digest()

def localize(Ku, engineid, algo):
    h = hashlib.md5 if algo=='md5' else hashlib.sha1
    return h(Ku + engineid + Ku).digest()

def build_auth_msg(msgid, engineid, boots, tm, user, pw, algo, pdu_tag=0xA0, varbinds=None, authflag=True, privflag=False, flags=None):
    if varbinds is None: varbinds=[(t_oid('1.3.6.1.2.1.1.1.0'),t_null())]
    reqid=random.randint(1,2**31-1)
    vb=b''.join(t_seq(o,v) for o,v in varbinds)
    pdu=t_pdu(pdu_tag, t_int(reqid), t_int(0), t_int(0), t_seq(vb))
    scoped=t_seq(t_oct(engineid), t_oct(b''), pdu)
    placeholder=b'\xAA'*12
    usm=t_seq(t_oct(engineid), t_int(boots), t_int(tm), t_oct(user), t_oct(placeholder), t_oct(b''))
    f=0
    if authflag: f|=1
    if privflag: f|=2
    if flags is not None: f=flags
    else: f|=0x04
    globald=t_seq(t_int(msgid), t_int(65507), tlv(0x04,bytes([f])), t_int(3))
    msg=t_seq(t_int(3), globald+t_oct(usm)+scoped)
    # compute HMAC over message with placeholder
    Ku=password_to_key(pw,algo); Kul=localize(Ku,engineid,algo)
    mac=(hmac.new(Kul,msg,hashlib.md5) if algo=='md5' else hmac.new(Kul,msg,hashlib.sha1)).digest()[:12]
    assert msg.count(placeholder)==1, 'placeholder not unique'
    return msg.replace(placeholder,mac), reqid
