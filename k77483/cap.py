import socket,time
s=socket.socket(); s.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
s.bind(("0.0.0.0",8290)); s.listen(10); s.settimeout(5)
log=open("/root/k77483/cap8290.log","a",buffering=1)
end=time.time()+150
while time.time()<end:
    try: c,a=s.accept()
    except Exception: continue
    c.settimeout(3)
    try: d=c.recv(256)
    except Exception as e: d=b""
    log.write("CONN %s:%s len=%d hex=%s\n"%(a[0],a[1],len(d),d.hex()))
    c.close()
log.write("DONE\n")
