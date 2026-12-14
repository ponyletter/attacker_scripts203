import socket, time, json, sys
LOG='/root/statusrx3/oob8290.log'
s=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR,1)
s.bind(('0.0.0.0',8290)); s.listen(50)
while True:
    c,a=s.accept()
    c.settimeout(3)
    data=b''
    try:
        while len(data)<8000:
            d=c.recv(4096)
            if not d: break
            data+=d
            if b'\r\n\r\n' in data: break
    except Exception: pass
    rec={'t':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'peer':a[0],'raw':data.decode('utf-8','replace')}
    open(LOG,'a').write(json.dumps(rec)+'\n')
    try:
        c.sendall(b'HTTP/1.1 200 OK\r\nContent-Length: 2\r\nConnection: close\r\n\r\nok')
    except Exception: pass
    c.close()
