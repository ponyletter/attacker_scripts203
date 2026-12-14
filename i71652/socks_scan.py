import socket, struct, sys, concurrent.futures, json, time

PROXY=("127.0.0.1",10819)
RHOST="127.0.0.1"  # remote's own loopback (.79)

def socks5_connect(dst_host, dst_port, timeout=6.0):
    s=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)
    try:
        s.connect(PROXY)
        # greet: ver5 nmethods1 method0
        s.sendall(b"\x05\x01\x00")
        r=s.recv(2)
        if len(r)<2 or r[0]!=5 or r[1]!=0:
            return None,"greet:%r"%r
        # CONNECT ipv4
        try:
            ip=socket.inet_aton(dst_host)
            req=b"\x05\x01\x00\x01"+ip+struct.pack(">H",dst_port)
        except OSError:
            hb=dst_host.encode()
            req=b"\x05\x01\x00\x03"+bytes([len(hb)])+hb+struct.pack(">H",dst_port)
        s.sendall(req)
        rep=s.recv(10)
        if len(rep)<2:
            return None,"short:%r"%rep
        if rep[1]!=0:
            return None,"repcode:%d"%rep[1]
        return s,None
    except Exception as e:
        try: s.close()
        except: pass
        return None,type(e).__name__+":"+str(e)

def probe_port(port):
    s,err=socks5_connect(RHOST,port)
    if s is None:
        return port,False,err,""
    # try read banner quickly (for non-http)
    banner=""
    try:
        s.settimeout(2.0)
        # send http HEAD to elicit response on http-ish ports
        s.sendall(b"GET / HTTP/1.0\r\nHost: 127.0.0.1\r\n\r\n")
        data=s.recv(256)
        banner=data[:120].decode("latin1","replace").replace("\r"," ").replace("\n"," ")
    except Exception as e:
        banner="(nohttp)"
    try: s.close()
    except: pass
    return port,True,None,banner

ports=[80,443,2019,2020,2375,2376,2377,3000,3306,5000,5001,5002,5432,6379,8000,8080,8081,8085,8795,8888,9000,9090,9222,10000,15194,18080,18888,20443,25822,808,8269,8317,10080,2021,2022,2023,6379,7000,7001,3128,1080,1081,8088,8443,9001,9002,10086]
ports=sorted(set(ports))
open_ports=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
    for port,ok,err,banner in ex.map(probe_port, ports):
        if ok:
            open_ports.append((port,banner))
            print("OPEN %d | %s | %s"%(port,banner[:100],""))
print("---- SUMMARY open:", [p for p,_ in open_ports])
