import socket,struct
SOCKS=('127.0.0.1',10819)
def sc(host,port,t=8):
    s=socket.socket(); s.settimeout(t); s.connect(SOCKS)
    s.sendall(b'\x05\x01\x00'); s.recv(2)
    s.sendall(b'\x05\x01\x00\x01'+socket.inet_aton(host)+struct.pack('>H',port))
    s.recv(10); return s
def msg(s):
    h=s.recv(5)
    if len(h)<5: return None,None
    t=chr(h[0]); ln=struct.unpack('>I',h[1:5])[0]; rem=ln-4; b=b''
    while rem>0:
        x=s.recv(rem)
        if not x: break
        b+=x; rem-=len(x)
    return t,b
def pg_try(host,port,user,db):
    try:
        s=sc(host,port)
        params=('user\x00%s\x00database\x00%s\x00\x00'%(user,db)).encode()
        s.sendall(struct.pack('>II',8+len(params),196608)+params)
        t,b=msg(s); info='first=%s'%t
        if t=='R':
            code=struct.unpack('>I',b[:4])[0]; info+=' auth=%d'%code
            if code==0:
                while True:
                    t2,_=msg(s)
                    if t2 is None or t2=='Z': break
                q='select current_user,current_database(),version()'
                s.sendall(b'Q'+struct.pack('>I',4+len(q)+1)+q.encode()+b'\x00')
                d=b''
                while True:
                    t3,b3=msg(s)
                    if t3 is None: break
                    if t3=='D': d+=b3
                    if t3=='E': d+=b3
                    if t3=='Z': break
                info+=' DATA=%r'%d[:260]
        elif t=='E': info+=' ERR=%r'%b[:90]
        s.close(); return info
    except Exception as e: return 'EXC %s'%e
def rd(s):
    s.settimeout(2); d=b''
    try:
        while True:
            x=s.recv(65536)
            if not x: break
            d+=x
            if len(x)<65536: break
    except Exception: pass
    return d
def redis(host,port):
    try:
        s=sc(host,port); s.sendall(b'PING\r\n'); r=rd(s)
        if r.startswith(b'+PONG'):
            s.sendall(b'INFO server\r\n'); i=rd(s)
            s.sendall(b'DBSIZE\r\n'); n=rd(s)
            s.sendall(b'SCAN 0 COUNT 200\r\n'); k=rd(s)
            s.close(); return 'OPEN INFO=%r DBSIZE=%r SCAN=%r'%(i[:160],n,k[:700])
        s.close(); return 'AUTHREQ %r'%r[:40]
    except Exception as e: return 'EXC %s'%e
def mysql(host,port):
    try:
        s=sc(host,port); r=rd(s); s.close(); return 'banner=%r'%r[:90]
    except Exception as e: return 'EXC %s'%e
for h,p,u,d in [('127.0.0.1',5432,'postgres','postgres'),('127.0.0.1',5432,'kesiv','kesiv'),('10.89.11.2',5432,'postgres','postgres')]:
    print('PG %s:%d u=%s =>'%(h,p,u),pg_try(h,p,u,d))
print('REDIS 127.0.0.1:6379 =>',redis('127.0.0.1',6379))
print('MYSQL 127.0.0.1:3306 =>',mysql('127.0.0.1',3306))
