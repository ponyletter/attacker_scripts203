import socket,struct
SOCKS=('127.0.0.1',10819)
def socks_connect(host,port,timeout=8):
    s=socket.socket(); s.settimeout(timeout); s.connect(SOCKS)
    s.sendall(b'\x05\x01\x00'); r=s.recv(2)
    if r!=b'\x05\x00': raise Exception('greet %r'%r)
    s.sendall(b'\x05\x01\x00\x01'+socket.inet_aton(host)+struct.pack('>H',port))
    rep=s.recv(10)
    if len(rep)<2 or rep[1]!=0: raise Exception('conn %r'%rep)
    return s
def pg_discover(host,port):
    out=[]
    try:
        s=socks_connect(host,port)
        s.sendall(struct.pack('>II',8,80877103)); r=s.recv(1); out.append('ssl=%r'%r)
        if r==b'S':
            s.close(); s=socks_connect(host,port)
        params=b'user\x00postgres\x00database\x00postgres\x00\x00'
        s.sendall(struct.pack('>II',8+len(params),196608)+params)
        hdr=s.recv(5)
        if len(hdr)<5: out.append('nohdr %r'%hdr); return '; '.join(out)
        typ=chr(hdr[0]); ln=struct.unpack('>I',hdr[1:5])[0]
        body=s.recv(ln-4) if ln>4 else b''
        out.append('type=%s len=%d'%(typ,ln))
        if typ=='R': out.append('authcode=%d'%struct.unpack('>I',body[:4])[0])
        elif typ=='E': out.append('ERR=%r'%body[:120])
        else: out.append('body=%r'%body[:80])
        s.close()
    except Exception as e: out.append('EXC %s'%e)
    return '; '.join(out)
def redis_probe(host,port):
    try:
        s=socks_connect(host,port); s.sendall(b'PING\r\n'); o1=s.recv(200)
        s.sendall(b'INFO server\r\n'); o2=s.recv(500); s.close()
        return 'PING=%r INFO=%r'%(o1,o2[:240])
    except Exception as e: return 'EXC %s'%e
print('PG 10.89.11.2:5432 =>',pg_discover('10.89.11.2',5432))
print('REDIS 10.89.11.3:6379 =>',redis_probe('10.89.11.3',6379))
