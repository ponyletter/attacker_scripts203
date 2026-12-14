import json, time, sys, urllib.request, socket, base64, os, struct

PORT = int(os.environ.get("CDPPORT", "39300"))
EP = "http://127.0.0.1:%d" % PORT

class WS:
    def __init__(self, url):
        rest = url[5:]
        hostport, path = rest.split("/", 1)
        host, port = hostport.split(":")
        self.s = socket.create_connection((host, int(port)), timeout=30)
        key = base64.b64encode(os.urandom(16)).decode()
        req = ("GET /%s HTTP/1.1\r\nHost: %s\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
               "Sec-WebSocket-Key: %s\r\nSec-WebSocket-Version: 13\r\n\r\n") % (path, hostport, key)
        self.s.sendall(req.encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            d = self.s.recv(4096)
            if not d: raise RuntimeError("handshake closed")
            buf += d
        self.s.settimeout(60)
    def send_text(self, text):
        data = text.encode(); n = len(data); hdr = b"\x81"
        if n < 126: hdr += bytes([0x80 | n])
        elif n < 65536: hdr += bytes([0x80 | 126]) + struct.pack(">H", n)
        else: hdr += bytes([0x80 | 127]) + struct.pack(">Q", n)
        mask = os.urandom(4)
        self.s.sendall(hdr + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))
    def recv_frame(self):
        def rd(n):
            b = b""
            while len(b) < n:
                d = self.s.recv(n - len(b))
                if not d: raise RuntimeError("closed")
                b += d
            return b
        h = rd(2); op = h[0] & 0x0f; ln = h[1] & 0x7f
        if ln == 126: ln = struct.unpack(">H", rd(2))[0]
        elif ln == 127: ln = struct.unpack(">Q", rd(8))[0]
        if h[1] & 0x80:
            m = rd(4); data = bytes(b ^ m[i % 4] for i, b in enumerate(rd(ln)))
        else: data = rd(ln)
        return op, data
    def recv_text(self):
        chunks = []
        while True:
            op, data = self.recv_frame()
            if op == 1: chunks = [data]; break
            elif op == 0: chunks.append(data)
            elif op == 8: raise RuntimeError("ws closed")
        return b"".join(chunks).decode("utf-8", "replace")
    def close(self):
        try: self.s.close()
        except: pass

def connect():
    targets = json.loads(urllib.request.urlopen(EP + "/json", timeout=8).read().decode())
    tgt = next((t for t in targets if t.get("type") == "page"), None)
    if not tgt:
        u = json.loads(urllib.request.urlopen(EP + "/json/new?about:blank", timeout=8).read().decode())
        tgt = u
    ws = WS(tgt["webSocketDebuggerUrl"]); mid = [0]
    def cmd(method, params=None, timeout=60):
        mid[0] += 1; my = mid[0]
        ws.send_text(json.dumps({"id": my, "method": method, "params": params or {}}))
        t0 = time.time()
        while time.time() - t0 < timeout:
            try: msg = json.loads(ws.recv_text())
            except Exception as e: return {"error": str(e)}
            if msg.get("id") == my: return msg
        return {"timeout": True}
    def ev(expr):
        r = cmd("Runtime.evaluate", {"expression": expr, "returnByValue": True, "awaitPromise": True})
        return r.get("result", {}).get("result", {}).get("value")
    cmd("Page.enable"); cmd("Runtime.enable")
    return ws, cmd, ev

STATE_JS = r"""(function(){
 var txt=(document.body?document.body.innerText:'').replace(/\s+/g,' ').slice(0,1500);
 var inputs=[];document.querySelectorAll('input,button,select,textarea').forEach(function(e){inputs.push(e.tagName+'['+(e.name||e.id||e.type||'')+':'+(e.type||'')+']');});
 return JSON.stringify({url:location.href,title:document.title,cf:txt.indexOf('Just a moment')>=0||txt.indexOf('Verify you are human')>=0,
  turnstile:!!document.querySelector('iframe[src*="challenges.cloudflare.com"]'),
  inputs:inputs.slice(0,30),text:txt});
})()"""

if __name__ == "__main__":
    ws, cmd, ev = connect()
    op = sys.argv[1]
    if op == "nav":
        url = sys.argv[2]; wait = int(sys.argv[3]) if len(sys.argv) > 3 else 15
        r = cmd("Page.navigate", {"url": url})
        print("NAV", json.dumps(r.get("result")), r.get("error"))
        time.sleep(wait)
        print(ev(STATE_JS))
    elif op == "state":
        print(ev(STATE_JS))
    elif op == "eval":
        print(ev(sys.argv[2]))
    elif op == "html":
        v = ev("document.documentElement.outerHTML")
        open(sys.argv[2], "w").write(v or "")
        print("saved", len(v or ""))
    elif op == "cookies":
        r = cmd("Network.getAllCookies"); ck = r.get("result", {}).get("cookies", [])
        out = [{k: c.get(k) for k in ("name","value","domain","path","expires","httpOnly","secure")} for c in ck]
        open(sys.argv[2], "w").write(json.dumps(out, indent=1))
        print("cookies", len(out))
    elif op == "wait":
        # wait until title not 'Just a moment...' or timeout
        secs = int(sys.argv[2]) if len(sys.argv) > 2 else 60
        for i in range(secs // 5):
            v = ev(STATE_JS)
            print(i * 5, (v or "")[:300])
            try:
                o = json.loads(v)
            except Exception:
                o = {}
            if not o.get("cf"):
                break
            time.sleep(5)
    ws.close()
