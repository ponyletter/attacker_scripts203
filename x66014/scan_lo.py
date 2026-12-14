import socket,struct,time,sys
SP=('127.0.0.1',10819)
def s5(host,port,timeout=4):
    s=socket.socket(); s.settimeout(timeout)
    try:
        s.connect(SP)
        s.sendall(b"\x05\x01\x00")
        if s.recv(2)!=b"\x05\x00": return None,"greet"
        ip=socket.inet_aton(host) if host.count('.')==3 else None
        req=b"\x05\x01\x00\x01"+ip+struct.pack(">H",port)
        s.sendall(req)
        r=s.recv(10)
        if len(r)<2: return None,"short"
        if r[1]!=0: return None,"rep%d"%r[1]
        return s,"ok"
    except Exception as e:
        s.close(); return None,type(e).__name__
def probe(host,port,http=False,timeout=4):
    s,st=s5(host,port,timeout)
    if not s: return st,"",0
    data=b""
    try:
        if http:
            s.sendall(("GET / HTTP/1.0\r\nHost: %s:%d\r\nConnection: close\r\n\r\n"%(host,port)).encode())
        s.settimeout(3)
        while len(data)<300:
            try:
                d=s.recv(300-len(data))
            except socket.timeout: break
            if not d: break
            data+=d
    except Exception as e: pass
    finally: s.close()
    return "open",repr(data[:120]),len(data)
if __name__=="__main__":
    ports=[int(x) for x in sys.argv[1].split(',')]
    for p in ports:
        st,ban,n=probe("127.0.0.1",p)
        print("127.0.0.1:%d %s %s"%(p,st,ban),flush=True)
        time.sleep(0.4)
