#!/usr/bin/env python3
"""Threaded panel-port sweep, run ON jumpbox. Real TCP handshake."""
import socket, sys, json, time, re
from concurrent.futures import ThreadPoolExecutor, as_completed

PORTS = [8443,2083,2087,2082,2086,10000,8080,8888,8081,8083,8090,2222,10443]

def conn(ip, port, t=1.6):
    s = socket.socket(); s.settimeout(t)
    try:
        s.connect((ip, port)); return s
    except Exception:
        try: s.close()
        except: pass
        return None

def grab(s, tls=False, host="x"):
    try:
        if tls:
            import ssl
            ctx=ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
            s=ctx.wrap_socket(s, server_hostname=host)
        s.sendall(b"GET / HTTP/1.1\r\nHost: "+host.encode()+b"\r\nUser-Agent: Mozilla/5.0\r\nAccept: */*\r\nConnection: close\r\n\r\n")
        s.settimeout(3.0); buf=b""
        while len(buf)<4000:
            try: c=s.recv(3000)
            except socket.timeout: break
            if not c: break
            buf+=c
        return buf
    except Exception as e:
        return b"<ERR>"

def cls(buf):
    if not buf or buf==b"<ERR>": return {"k":"silent","s":""}
    t=buf[:2500].decode("latin1","replace"); low=t.lower()
    hl=t.split("\r\n")[0][:80]
    m=re.search(r"(?im)^server:\s*(.+)$",t); srv=m.group(1).strip()[:40] if m else ""
    sig=[w for w,p in [("CloudPanel","cloudpanel"),("Plesk","plesk"),("cPanel","cpanel"),("VestaCP","vestacp"),
         ("Virtualmin","virtualmin"),("Webmin","webmin"),("Ajenti","ajenti"),("Cockpit","cockpit"),
         ("aaPanel","aapanel"),("CyberPanel","cyberpanel"),("DirectAdmin","directadmin"),("ISPConfig","ispconfig"),
         ("HestiaCP","hestia"),("Webuzo","webuzo")] if p in low]
    mt=re.search(r"(?is)<title[^>]*>(.*?)</title>",t)
    title=re.sub(r"\s+"," ",mt.group(1))[:70] if mt else ""
    return {"k":"http" if hl.startswith("HTTP") else "raw","line":hl,"s":srv,"sig":sig,"title":title}

def one(ip, port):
    s=conn(ip,port)
    if s is None: return None
    try: info=cls(grab(s))
    finally:
        try: s.close()
        except: pass
    if info["k"] not in ("http",):
        s2=conn(ip,port)
        if s2:
            try:
                i2=cls(grab(s2,tls=True,host=ip))
                if i2["k"]=="http": i2["tls"]=True; info=i2
            finally:
                try: s2.close()
                except: pass
    return {"ip":ip,"port":port,"info":info}

def main():
    ips=[l.strip() for l in open(sys.argv[1]) if l.strip() and not l.startswith("#")]
    jobs=[(ip,p) for ip in ips for p in PORTS]
    with ThreadPoolExecutor(max_workers=24) as ex:
        for f in as_completed([ex.submit(one,ip,p) for ip,p in jobs]):
            r=f.result()
            if r: print(json.dumps(r),flush=True)

if __name__=="__main__": main()
