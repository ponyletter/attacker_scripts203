import socket,struct
SOCKS=('127.0.0.1',10819)
def sc(host,port,t=4):
    s=socket.socket(); s.settimeout(t); s.connect(SOCKS)
    s.sendall(b'\x05\x01\x00'); s.recv(2)
    s.sendall(b'\x05\x01\x00\x01'+socket.inet_aton(host)+struct.pack('>H',port))
    r=s.recv(10)
    if len(r)<2 or r[1]!=0: raise Exception('socksfail')
    return s
def rd(s,n=400):
    s.settimeout(2); d=b''
    try:
        while len(d)<n:
            b=s.recv(n)
            if not b: break
            d+=b
            if len(b)<n: break
    except Exception: pass
    return d
def m(s):
    h=s.recv(5)
    if len(h)<5: return None,None
    t=chr(h[0]); ln=struct.unpack('>I',h[1:5])[0]; rem=ln-4; b=b''
    while rem>0:
        x=s.recv(rem)
        if not x: break
        b+=x; rem-=len(x)
    return t,b
def pg(host):
    try:
        s=sc(host,5432)
        params=b'user\x00postgres\x00database\x00postgres\x00\x00'
        s.sendall(struct.pack('>II',8+len(params),196608)+params)
        t,b=m(s); s.close()
        if t=='R': return 'auth=%d'%struct.unpack('>I',b[:4])[0]
        if t=='E': return 'ERR'
        return 'type=%s'%t
    except Exception as e: return 'down(%s)'%e
def red(host):
    try:
        s=sc(host,6379); s.sendall(b'PING\r\n'); d=rd(s); s.close()
        if d.startswith(b'+PONG'): return 'OPEN'
        if b'NOAUTH' in d: return 'NOAUTH'
        return repr(d[:20])
    except Exception as e: return 'down(%s)'%e
for h in [1,2,3,4,5,6,11,12,13,14,15,16,17,18,19]:
    ip='10.89.11.%d'%h
    print('%s PG=%s REDIS=%s'%(ip,pg(ip),red(ip)))
