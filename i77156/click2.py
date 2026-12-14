import json, time, sys, urllib.request, socket, base64, os, struct
PORT = int(os.environ.get("CDPPORT", "39300"))
EP = "http://127.0.0.1:%d" % PORT
class WS:
    def __init__(self, url):
        rest = url[5:]; hostport, path = rest.split("/", 1); host, port = hostport.split(":")
        self.s = socket.create_connection((host, int(port)), timeout=30)
        key = base64.b64encode(os.urandom(16)).decode()
        req = ("GET /%s HTTP/1.1\r\nHost: %s\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
               "Sec-WebSocket-Key: %s\r\nSec-WebSocket-Version: 13\r\n\r\n") % (path, hostport, key)
        self.s.sendall(req.encode()); buf = b""
        while b"\r\n\r\n" not in buf:
            d = self.s.recv(4096)
            if not d: raise RuntimeError("closed")
            buf += d
        self.s.settimeout(30)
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
            elif op == 8: raise RuntimeError("closed")
        return b"".join(chunks).decode("utf-8", "replace")

targets = json.loads(urllib.request.urlopen(EP + "/json", timeout=8).read().decode())
tgt = next((t for t in targets if t.get("type") == "page"), None)
ws = WS(tgt["webSocketDebuggerUrl"]); mid = [0]
def cmd(method, params=None, timeout=30):
    mid[0] += 1; my = mid[0]
    ws.send_text(json.dumps({"id": my, "method": method, "params": params or {}}))
    t0 = time.time()
    while time.time() - t0 < timeout:
        msg = json.loads(ws.recv_text())
        if msg.get("id") == my: return msg
    return {"timeout": True}
def ev(expr):
    r = cmd("Runtime.evaluate", {"expression": expr, "returnByValue": True, "awaitPromise": True})
    return r.get("result", {}).get("result", {}).get("value")
cmd("Runtime.enable"); cmd("Page.enable"); cmd("Network.enable")
url = sys.argv[1]; email = sys.argv[2]
cmd("Page.navigate", {"url": url}); time.sleep(5)
print("focus:", ev("(document.querySelector('input#email')||{}).focus? 'ok':'noinput'"))
ev("(function(){var i=document.querySelector('input#email');var set=Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype,'value').set;set.call(i, '"+email+"');i.dispatchEvent(new Event('input',{bubbles:true}));return i.value})()"); time.sleep(1)
rect = ev("(function(){var b=Array.from(document.querySelectorAll('button')).find(x=>/send/i.test(x.innerText));if(!b)return null;b.scrollIntoView({block:'center'});var r=b.getBoundingClientRect();return JSON.stringify({x:r.x+r.width/2,y:r.y+r.height/2,disabled:b.disabled})})()")
print("btn:", rect)
if rect:
    o = json.loads(rect)
    for t in ("mouseMoved", "mousePressed", "mouseReleased"):
        cmd("Input.dispatchMouseEvent", {"type": t, "x": o["x"], "y": o["y"], "button": "left", "clickCount": 1})
time.sleep(6)
print("state:", ev("JSON.stringify({url:location.href,txt:document.body.innerText.replace(/\\s+/g,' ').slice(0,400)})"))
