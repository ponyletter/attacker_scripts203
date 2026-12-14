import socket,struct,sys,time
def s5(host,port,t=8):
    s=socket.socket(); s.settimeout(t); s.connect(("127.0.0.1",10819))
    s.sendall(b"\x05\x01\x00")
    if s.recv(2)!=b"\x05\x00": raise Exception("greet")
    s.sendall(b"\x05\x01\x00\x01"+socket.inet_aton(host)+struct.pack(">H",port))
    r=s.recv(10)
    return s
def rd(s,t=4):
    s.settimeout(t)
    try: return s.recv(300)
    except Exception as e: return ("ERR:"+type(e).__name__).encode()
# redis
try:
    s=s5("10.89.11.3",6379); s.sendall(b"PING\r\n"); print("redis",rd(s)); s.close()
except Exception as e: print("redis EX",e)
# postgres ssl request
try:
    s=s5("10.89.11.2",5432); s.sendall(struct.pack("!II",8,80877103)); print("pg ssl",rd(s)); s.close()
except Exception as e: print("pg EX",e)
# postgres startup (user postgres, db postgres)
try:
    s=s5("10.89.11.2",5432)
    params=b"user\x00postgres\x00database\x00postgres\x00client_encoding\x00UTF8\x00\x00"
    body=struct.pack("!I",196608)+params
    s.sendall(struct.pack("!I",len(body)+4)+body)
    print("pg start",rd(s,5)); s.close()
except Exception as e: print("pg2 EX",e)
# mysql
try:
    s=s5("10.89.11.2",3306); print("mysql banner",rd(s,5)); s.close()
except Exception as e: print("mysql EX",e)
