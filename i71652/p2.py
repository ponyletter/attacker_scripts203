import socket,struct
def conn(port,timeout=2.0):
    s=socket.socket(); s.settimeout(timeout)
    try: s.connect(("127.0.0.1",10819))
    except: return None
    try:
        s.sendall(b"\x05\x01\x00"); r=s.recv(2)
        if len(r)<2 or r[1]!=0: return None
        s.sendall(b"\x05\x01\x00\x01"+socket.inet_aton("127.0.0.1")+struct.pack(">H",port))
        rep=s.recv(10)
        if len(rep)<2 or rep[1]!=0: return None
        return s
    except: return None
def probe(port,pl,wait=2.5):
    s=conn(port)
    if s is None: return (port,"NOCONN",b"")
    try:
        if pl: s.sendall(pl)
        s.settimeout(wait); d=s.recv(400)
        return (port,"DATA",d[:170])
    except Exception as e:
        return (port,"NODATA:"+type(e).__name__,b"")
    finally:
        s.close()
tests=[
 (2019,b"GET /config/ HTTP/1.0\r\nHost: localhost\r\n\r\n"),
 (2375,b"GET /version HTTP/1.0\r\nHost: localhost\r\n\r\n"),
 (2376,b"GET /version HTTP/1.0\r\nHost: localhost\r\n\r\n"),
 (6379,b"*1\r\n$4\r\nPING\r\n"),
 (3306,None),
 (5432,None),
 (3000,b"GET / HTTP/1.0\r\nHost: localhost\r\n\r\n"),
 (5001,None),
 (9090,b"GET / HTTP/1.0\r\nHost: localhost\r\n\r\n"),
 (2082,b"GET / HTTP/1.0\r\nHost: localhost\r\n\r\n"),
]
for port,pl in tests:
    p,st,d=probe(port,pl)
    print("%-6d %-14s %r"%(p,st,d))
