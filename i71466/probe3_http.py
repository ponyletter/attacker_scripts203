import socket,struct
SOCKS=('127.0.0.1',10819)
def sc(host,port,t=8):
    s=socket.socket(); s.settimeout(t); s.connect(SOCKS)
    s.sendall(b'\x05\x01\x00'); s.recv(2)
    s.sendall(b'\x05\x01\x00\x01'+socket.inet_aton(host)+struct.pack('>H',port))
    s.recv(10); return s
def hget(host,port,path,maxb=5000,hl=None):
    try:
        s=sc(host,port); h=hl or host
        req='GET %s HTTP/1.1\r\nHost: %s\r\nAccept: */*\r\nConnection: close\r\n\r\n'%(path,h)
        s.sendall(req.encode()); d=b''
        while len(d)<maxb:
            b=s.recv(4096)
            if not b: break
            d+=b
        s.close(); return d[:maxb]
    except Exception as e: return ('EXC %s'%e).encode()
targets=[('10.89.11.6',8000,'/'),('10.89.11.6',8000,'/openapi.json'),('10.89.11.6',8000,'/docs'),('10.89.11.6',8000,'/health'),('10.89.11.6',8000,'/api/v1/public/config'),('127.0.0.1',2019,'/config/'),('127.0.0.1',8080,'/'),('127.0.0.1',8080,'/api/status'),('127.0.0.1',8080,'/api/option'),('127.0.0.1',9000,'/')]
for hp,pt,pa in targets:
    r=hget(hp,pt,pa)
    print('==== %s:%d %s (%d bytes) ===='%(hp,pt,pa,len(r)))
    print(r[:700].decode('utf-8','replace').replace('\r',''))
