import json,urllib.request,base64,os,socket,struct
BASE="http://127.0.0.1:9231"
class WS:
    def __init__(self,url):
        u=url.split("://",1)[1]; hostport,path=u.split("/",1); path="/"+path
        host,port=hostport.split(":"); port=int(port)
        self.s=socket.create_connection((host,port),timeout=60)
        key=base64.b64encode(os.urandom(16)).decode()
        req=f"GET {path} HTTP/1.1\r\nHost: {hostport}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\nOrigin: http://127.0.0.1\r\n\r\n"
        self.s.sendall(req.encode()); buf=b""
        while b"\r\n\r\n" not in buf: buf+=self.s.recv(1)
        self.buf=buf.split(b"\r\n\r\n",1)[1]
    def send(self,data):
        b=data.encode(); hdr=bytearray([0x81]); n=len(b); m=os.urandom(4)
        if n<126: hdr.append(0x80|n)
        elif n<65536: hdr.append(0x80|126); hdr+=struct.pack(">H",n)
        else: hdr.append(0x80|127); hdr+=struct.pack(">Q",n)
        hdr+=m; masked=bytes(b[i]^m[i%4] for i in range(n))
        self.s.sendall(bytes(hdr)+masked)
    def _read(self,n):
        while len(self.buf)<n: self.buf+=self.s.recv(65536)
        r=self.buf[:n]; self.buf=self.buf[n:]; return r
    def recv(self):
        h=self._read(2); n=h[1]&0x7f
        if n==126: n=struct.unpack(">H",self._read(2))[0]
        elif n==127: n=struct.unpack(">Q",self._read(8))[0]
        return self._read(n).decode("utf8","replace")
class CDP:
    def __init__(self,wsurl):
        self.ws=WS(wsurl); self.i=0; self.ws.s.settimeout(35)
    def send(self,m,p=None):
        self.i+=1; mid=self.i
        self.ws.send(json.dumps({"id":mid,"method":m,"params":p or {}}))
        while True:
            d=json.loads(self.ws.recv())
            if d.get("id")==mid: return d
    def ev(self,e,awaitp=False):
        r=self.send("Runtime.evaluate",{"expression":e,"returnByValue":True,"awaitPromise":awaitp})
        return r.get("result",{}).get("result",{}).get("value")
def pages(): return json.load(urllib.request.urlopen(BASE+"/json",timeout=10))
def page_by_url(sub):
    for p in pages():
        if p.get("type")=="page" and sub in (p.get("url") or ""): return p
    return None
