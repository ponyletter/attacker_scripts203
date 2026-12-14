import socket,struct
def conn(port,timeout=2.5):
    s=socket.socket(); s.settimeout(timeout)
    try: s.connect(("127.0.0.1",10819))
    except Exception as e: return "proxyfail"
    s.sendall(b"\x05\x01\x00"); r=s.recv(2)
    if len(r)<2 or r[1]!=0: return "greet"
    s.sendall(b"\x05\x01\x00\x01"+socket.inet_aton("127.0.0.1")+struct.pack(">H",port))
    try: rep=s.recv(10)
    except: return "recvto"
    if len(rep)<2: return "norep"
    if rep[1]!=0: return "rep%d"%rep[1]
    return "OPEN"
for p in [20990,631,2224,40000,5055,10808,2019,2375,2376]:
    print(p,conn(p))
