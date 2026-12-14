import json, time, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
LOG='/root/statusrx3/cap.log'
class H(BaseHTTPRequestHandler):
    def _h(self):
        if '/slow' in self.path:
            import time as _t; _t.sleep(9)
        n=int(self.headers.get('Content-Length') or 0)
        body=self.rfile.read(n).decode('utf-8','replace') if n else ''
        rec={'t':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),
             'client':self.client_address[0],'method':self.command,'path':self.path,
             'headers':dict(self.headers),'body':body[:4000]}
        with open(LOG,'a') as f: f.write(json.dumps(rec)+'\n')
        code=500 if '/fail' in self.path else (302 if '/redir' in self.path else (307 if '/r307' in self.path else (301 if '/r301' in self.path else 200)))
        self.send_response(code); self.send_header('Content-Type','text/plain'); self.send_header('Content-Length','2')
        if code in (301,302,307):
            self.send_header('Location','https://clash.tg-cc755.cn/__dwellir_rx2/followed-'+self.path.rsplit('/',1)[-1])
        self.end_headers(); self.wfile.write(b'ok')
    do_POST=_h; do_GET=_h; do_PUT=_h
    def log_message(self,*a): pass
HTTPServer(('127.0.0.1',18097),H).serve_forever()
