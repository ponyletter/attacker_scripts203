# Minimal BER/DER for SNMP
def enc_len(n):
    if n < 0x80: return bytes([n])
    b=n.to_bytes((n.bit_length()+7)//8,'big')
    return bytes([0x80|len(b)])+b
def tlv(tag, val):
    return bytes([tag])+enc_len(len(val))+val
def t_int(v):
    if v==0: b=b'\x00'
    else:
        b=v.to_bytes((v.bit_length()+8)//8,'big',signed=True)
        # minimal
        while len(b)>1 and b[0]==0 and b[1]<0x80: b=b[1:]
    return tlv(0x02,b)
def t_oct(s):
    if isinstance(s,str): s=s.encode()
    return tlv(0x04,s)
def t_null(): return tlv(0x05,b'')
def t_seq(*xs): return tlv(0x30,b''.join(xs))
def t_pdu(tag,*xs): return tlv(tag,b''.join(xs))
def t_oid(oid):
    parts=[int(x) for x in oid.split('.')]
    first=40*parts[0]+parts[1]
    out=bytes([first])
    for p in parts[2:]:
        if p==0: out+=b'\x00'; continue
        chunk=[]
        while p>0:
            chunk.append(p&0x7f); p>>=7
        chunk=chunk[::-1]
        for i in range(len(chunk)-1): chunk[i]|=0x80
        out+=bytes(chunk)
    return tlv(0x06,out)
def decode(data,i=0):
    tag=data[i]; i+=1
    l=data[i]; i+=1
    if l&0x80:
        n=l&0x7f; l=int.from_bytes(data[i:i+n],'big'); i+=n
    val=data[i:i+l]
    return tag,val,i+l
def dec_seq(val):
    out=[];i=0
    while i<len(val):
        t,v,i2=decode(val,i); out.append((t,v)); i=i2
    return out
