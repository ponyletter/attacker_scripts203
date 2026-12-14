#!/usr/bin/env python3
"""Run ON jumpbox. Real TCP handshake panel-port sweep.
Usage: python3 scan.py <targetsfile> <mode>
targetsfile lines: ip
mode: full | core
Outputs one JSON per ip:port open candidate to stdout.
"""
import socket, sys, json, time, re

PANEL_FULL = [8443,2083,2087,2082,2086,10000,8080,8888,8081,8083,8090,2222,10443,8000,9090]
PANEL_CORE = [8443,2083,2087,10000,8080,8888,8081,8083,8090,2222]

def conn(ip, port, t=2.5):
    s = socket.socket(); s.settimeout(t)
    try:
        s.connect((ip, port))
        return s
    except Exception:
        try: s.close()
        except: pass
        return None

def grab(s, tls=False, host=None, path="/"):
    try:
        if tls:
            import ssl
            ctx = ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
            s = ctx.wrap_socket(s, server_hostname=host or "x")
        req = f"GET {path} HTTP/1.1\r\nHost: {host or 'x'}\r\nUser-Agent: Mozilla/5.0\r\nAccept: */*\r\nConnection: close\r\n\r\n"
        s.sendall(req.encode())
        s.settimeout(4.0)
        buf=b""
        while len(buf)<6000:
            try: c=s.recv(4096)
            except socket.timeout: break
            if not c: break
            buf+=c
        return buf
    except Exception as e:
        return b"<ERR:%s>"%str(e)[:40].encode()

def classify(buf, port):
    if not buf or buf.startswith(b"<ERR"): 
        return {"kind":"silent/open"}
    txt = buf[:3000].decode("latin1","replace")
    low = txt.lower()
    hl = txt.split("\r\n")[0] if txt else ""
    srv = ""
    m = re.search(r"(?im)^server:\s*(.+)$", txt)
    if m: srv = m.group(1).strip()
    # panel signatures
    sig = []
    if "cloudpanel" in low: sig.append("CloudPanel")
    if "plesk" in low: sig.append("Plesk")
    if "cpanel" in low: sig.append("cPanel")
    if "vestacp" in low or "vesta" in low: sig.append("VestaCP")
    if "virtualmin" in low: sig.append("Virtualmin")
    if "webmin" in low: sig.append("Webmin")
    if "ajenti" in low: sig.append("Ajenti")
    if "cockpit" in low: sig.append("Cockpit")
    if "aaPanel" in txt or "aapanel" in low: sig.append("aaPanel")
    if "cyberpanel" in low: sig.append("CyberPanel")
    if "directadmin" in low: sig.append("DirectAdmin")
    if "ispconfig" in low: sig.append("ISPConfig")
    if "hestia" in low: sig.append("HestiaCP")
    if "webuzo" in low: sig.append("Webuzo")
    title = ""
    mt = re.search(r"(?is)<title[^>]*>(.*?)</title>", txt)
    if mt: title = re.sub(r"\s+"," ",mt.group(1))[:80]
    return {"kind":"http" if hl.startswith("HTTP") else "raw", "line":hl[:80],
            "server":srv[:50], "title":title, "sig":sig, "blen":len(buf)}

def main():
    tf, mode = sys.argv[1], sys.argv[2]
    ports = PANEL_FULL if mode=="full" else PANEL_CORE
    ips = [l.strip() for l in open(tf) if l.strip() and not l.startswith("#")]
    for ip in ips:
        for p in ports:
            s = conn(ip,p,2.5)
            if s is None:
                continue
            # got a connection -> fingerprint
            res = {"ip":ip,"port":p}
            # try plaintext first
            b = grab(s)
            info = classify(b,p)
            # if raw/nonsense, try TLS
            if info.get("kind") in ("raw","silent/open") or (info.get("kind")=="http" and not info.get("line","").startswith("HTTP")):
                s2 = conn(ip,p,2.5)
                if s2:
                    b2 = grab(s2, tls=True, host=ip)
                    info2 = classify(b2,p)
                    if info2.get("kind")=="http" and "HTTP" in info2.get("line",""):
                        info = dict(info2); info["tls"]=True
            res["info"]=info
            print(json.dumps(res), flush=True)
            time.sleep(0.05)

if __name__=="__main__":
    main()
