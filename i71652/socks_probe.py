import socket, struct, sys, json

PROXY=("127.0.0.1",10819)
RHOST="127.0.0.1"

def conn(port, timeout=6.0):
    s=socket.socket(); s.settimeout(timeout)
    try:
        s.connect(PROXY)
    except Exception as e:
        return None,"proxyconn:"+str(e)
    s.sendall(b"\x05\x01\x00")
    r=s.recv(2)
    if len(r)<2 or r[1]!=0: return None,"greet"
    ip=socket.inet_aton(RHOST)
    s.sendall(b"\x05\x01\x00\x01"+ip+struct.pack(">H",port))
    rep=s.recv(10)
    if len(rep)<2 or rep[1]!=0: return None,"rep%d"%rep[1]
    return s,None

def rd(s,n=512,t=3.0):
    s.settimeout(t)
    try:
        d=s.recv(n)
        return d
    except Exception as e:
        return b""

def tcpdata(port, payload=None, wait=3.0, label=""):
    s,err=conn(port)
    if s is None: return (port,"NOCONN",err)
    if payload is not None:
        try: s.sendall(payload)
        except Exception as e: return (port,"SENDFAIL",str(e))
    d=rd(s,512,wait)
    s.close()
    if not d: return (port,"OPEN_NODATA",b"")
    return (port,"DATA",d[:160])

# discrimination: 20990 (1panel .184 only), 631(cupsd .184), 2224,40000 => if open, proxy hits local .184
tests=[
 (20990,None,2.0,"184-only-1panel"),
 (631,None,2.0,"184-only-cupsd"),
 (2224,None,2.0,"184-only"),
 (40000,None,2.0,"184-only-warp"),
 (2019,b"GET /config/ HTTP/1.0\r\nHost: localhost\r\n\r\n",4.0,"caddy-admin"),
 (2375,b"GET /version HTTP/1.0\r\nHost: localhost\r\n\r\n",4.0,"docker-api"),
 (2376,b"GET /version HTTP/1.0\r\nHost: localhost\r\n\r\n",4.0,"docker-tls"),
 (6379,b"*1\r\n$4\r\nPING\r\n",3.0,"redis"),
 (3306,None,3.0,"mysql-banner"),
 (5432,None,2.5,"pg-banner"),
 (25822,None,3.0,"ssh"),
 (3000,b"GET / HTTP/1.0\r\nHost: localhost\r\n\r\n",3.0,"3000"),
 (5000,None,2.5,"5000"),
 (8000,b"GET / HTTP/1.0\r\nHost: localhost\r\n\r\n",3.0,"8000"),
 (8081,b"GET / HTTP/1.0\r\nHost: localhost\r\n\r\n",3.0,"8081"),
 (9090,b"GET / HTTP/1.0\r\nHost: localhost\r\n\r\n",3.0,"9090"),
 (9222,b"GET /json/version HTTP/1.0\r\nHost: localhost\r\n\r\n",3.0,"chrome"),
]
for port,pl,w,lab in tests:
    r=tcpdata(port,pl,w,lab)
    if r[1]=="DATA":
        print("DATA  %-6d %-16s %r"%(port,lab,r[2]))
    else:
        print("%-12s %-6d %-16s %r"%(r[1],port,lab,r[2]))
