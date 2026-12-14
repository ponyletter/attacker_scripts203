import base64, json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
LOG=[]
def dec(s):
    return base64.urlsafe_b64decode(s+"="*(-len(s)%4))
class H(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def do_GET(self):
        p=self.path
        LOG.append((self.command,p,{k:v for k,v in self.headers.items()}))
        if p.startswith("/env"):
            b=json.dumps({"path":p,"headers":{k:v for k,v in self.headers.items()}}).encode()
            self.send_response(200); self.send_header("Content-Type","application/json"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b); return
        if p.startswith("/log"):
            b=json.dumps(LOG[-60:],indent=1).encode()
            self.send_response(200); self.send_header("Content-Type","application/json"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b); return
        if p.startswith("/r/"):
            try:
                _,_,code,b64=p.split("/",3)
                code=int(code); loc=dec(b64).decode("utf-8","replace")
            except Exception as e:
                self.send_response(400); self.end_headers(); self.wfile.write(str(e).encode()); return
            self.send_response(code); self.send_header("Location",loc); self.send_header("Content-Length","0"); self.end_headers(); return
        self.send_response(404); self.send_header("Content-Length","2"); self.end_headers(); self.wfile.write(b"no")
ThreadingHTTPServer(("0.0.0.0",9101),H).serve_forever()
