import os, sys, json, time, subprocess, socket, base64, struct, select

class CDP:
    def __init__(self, port=9333, prof='/root/g/prof', proxy=None, headless=False, width=1366, height=900):
        self.port = port; self.prof = prof
        env = dict(os.environ)
        for k in list(env):
            if k.lower() in ('http_proxy','https_proxy','all_proxy','no_proxy'): env.pop(k, None)
        args = ['xvfb-run','-a','google-chrome','--no-sandbox','--disable-dev-shm-usage','--lang=en-US',
                '--no-first-run','--no-default-browser-check','--disable-blink-features=AutomationControlled',
                '--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader',
                '--remote-allow-origins=*','--remote-debugging-port=%d'%port,
                '--remote-debugging-address=127.0.0.1',
                '--user-data-dir='+prof,'--window-size=%d,%d'%(width,height)]
        if proxy: args.append('--proxy-server='+proxy)
        args.append('about:blank')
        self.errf = open('/root/g/chrome.err','w')
        self.proc = subprocess.Popen(args, stdout=self.errf, stderr=self.errf, env=env, close_fds=True)
        self.s = None; self.sid = None; self._id = [0]; self.rbuf = b''

    def wait_port(self, timeout=60):
        t0=time.time()
        while time.time()-t0<timeout:
            try:
                import urllib.request
                op = urllib.request.build_opener(urllib.request.ProxyHandler({}))
                j = json.loads(op.open('http://127.0.0.1:%d/json/version'%self.port, timeout=3).read())
                return j
            except Exception:
                if self.proc.poll() is not None: return None
                time.sleep(0.7)
        return None

    def connect(self):
        import urllib.request
        op = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        import urllib.request as _u
        _rq = _u.Request('http://127.0.0.1:%d/json/new?about:blank'%self.port, method='PUT')
        t = json.loads(op.open(_rq, timeout=5).read())
        ws = t['webSocketDebuggerUrl']
        u = ws.split('/'); hostport = u[2]; path = '/' + '/'.join(u[3:])
        self.s = socket.create_connection(('127.0.0.1', self.port), timeout=30)
        key = base64.b64encode(os.urandom(16)).decode()
        self.s.sendall(('GET %s HTTP/1.1\r\nHost: %s\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n'
                        'Sec-WebSocket-Key: %s\r\nSec-WebSocket-Version: 13\r\n\r\n'%(path,hostport,key)).encode())
        resp=b''
        while b'\r\n\r\n' not in resp: resp += self.s.recv(4096)
        self.tid = t['id']
        r = self.call('Target.attachToTarget', {'targetId': self.tid, 'flatten': True})
        self.sid = r['result']['sessionId']
        for m in ('Page.enable','Runtime.enable','Network.enable','Log.enable'): self.call(m,{},sessionId=self.sid)
        return self.sid

    def _raw_attach(self, ws):
        u = ws.split('/'); hostport = u[2]; path = '/' + '/'.join(u[3:])
        self.s = socket.create_connection(('127.0.0.1', self.port), timeout=30)
        key = base64.b64encode(os.urandom(16)).decode()
        self.s.sendall(('GET %s HTTP/1.1\r\nHost: %s\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n'
                        'Sec-WebSocket-Key: %s\r\nSec-WebSocket-Version: 13\r\n\r\n'%(path,hostport,key)).encode())
        resp=b''
        while b'\r\n\r\n' not in resp: resp += self.s.recv(4096)

    def attach_existing(self, match=''):
        import urllib.request as _u
        op = _u.build_opener(_u.ProxyHandler({}))
        lst = json.loads(op.open('http://127.0.0.1:%d/json/list'%self.port, timeout=5).read())
        pages=[t for t in lst if t.get('type')=='page']
        tgt=next((t for t in pages if match and match in (t.get('url') or '')), pages[0] if pages else None)
        if not tgt: return None
        self._raw_attach(tgt['webSocketDebuggerUrl']); self.sid=None
        for m in ('Page.enable','Runtime.enable','Network.enable','Log.enable'): self.call(m,{})
        return tgt.get('url')

    def _send(self, txt):
        data=txt.encode(); mask=os.urandom(4); n=len(data); hdr=bytearray([0x81])
        if n<126: hdr.append(0x80|n)
        elif n<65536: hdr.append(0x80|126); hdr+=struct.pack('>H',n)
        else: hdr.append(0x80|127); hdr+=struct.pack('>Q',n)
        hdr+=mask
        self.s.sendall(bytes(hdr)+bytes(b^mask[i%4] for i,b in enumerate(data)))

    def _recv(self, timeout=30):
        t0=time.time()
        while time.time()-t0<timeout:
            while True:
                if len(self.rbuf)<2: break
                b0=self.rbuf[0]; b1=self.rbuf[1]; ln=b1&0x7f; idx=2
                if ln==126:
                    if len(self.rbuf)<4: break
                    ln=struct.unpack('>H',self.rbuf[2:4])[0]; idx=4
                elif ln==127:
                    if len(self.rbuf)<10: break
                    ln=struct.unpack('>Q',self.rbuf[2:10])[0]; idx=10
                if len(self.rbuf)<idx+ln: break
                payload=self.rbuf[idx:idx+ln]; self.rbuf=self.rbuf[idx+ln:]
                op=b0&0x0f; fin=bool(b0&0x80)
                if op==0x8: return None
                if op==0x9:
                    mask=os.urandom(4); hdr=bytearray([0x8a,0x80|len(payload)]); hdr+=mask
                    self.s.sendall(bytes(hdr)+bytes(b^mask[i%4] for i,b in enumerate(payload))); continue
                if op in (0x1,0x2,0x0):
                    return payload.decode('utf-8','replace')
            r,_,_=select.select([self.s],[],[],0.3)
            if r:
                ch=self.s.recv(262144)
                if not ch: return None
                self.rbuf+=ch
        return '__TIMEOUT__'

    def call(self, method, params=None, timeout=45, sessionId=None):
        self._id[0]+=1; myid=self._id[0]
        msg={'id':myid,'method':method,'params':params or {}}
        if sessionId: msg['sessionId']=sessionId
        elif self.sid: msg['sessionId']=self.sid
        self._send(json.dumps(msg))
        t0=time.time()
        while time.time()-t0<timeout:
            m=self._recv(timeout=max(1.0,timeout-(time.time()-t0)))
            if m in (None,'__TIMEOUT__'): return {'__err__':m}
            try: j=json.loads(m)
            except Exception: continue
            if j.get('id')==myid: return j
        return {'__timeout__':True}

    def ev(self, expr, timeout=60, awaitP=False):
        r=self.call('Runtime.evaluate',{'expression':expr,'returnByValue':True,'awaitPromise':awaitP},timeout=timeout)
        try: return r['result']['result'].get('value')
        except Exception: return {'__err__':str(r)[:300]}

    def nav(self, url, wait=6):
        r=self.call('Page.navigate',{'url':url},timeout=60); time.sleep(wait); return r

    def shot(self, path):
        r=self.call('Page.captureScreenshot',{'format':'png'},timeout=30)
        try:
            open(path,'wb').write(base64.b64decode(r['result']['data'])); return path
        except Exception as e:
            return 'shoterr:'+str(e)[:100]

    def fill(self, sel, text):
        js = ("(()=>{const e=document.querySelector(%s);if(!e)return 'noel';const p=e.tagName==='TEXTAREA'?window.HTMLTextAreaElement.prototype:window.HTMLInputElement.prototype;"
              "const st=Object.getOwnPropertyDescriptor(p,'value').set;st.call(e,%s);e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));return e.value;})()"
              % (json.dumps(sel), json.dumps(text)))
        return self.ev(js)

    def rect(self, sel):
        return self.ev("(()=>{const e=document.querySelector(%s);if(!e)return null;const r=e.getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height,tag:e.tagName,txt:(e.innerText||'').slice(0,60)};})()" % json.dumps(sel))

    def click_xy(self, x, y):
        for t in ('mouseMoved','mousePressed','mouseReleased'):
            self.call('Input.dispatchMouseEvent',{'type':t,'x':x,'y':y,'button':'left','clickCount':1},timeout=15)
            time.sleep(0.12)

    def click_sel(self, sel):
        r=self.rect(sel)
        if not isinstance(r,dict): return r
        self.click_xy(r['x']+r['w']/2, r['y']+r['h']/2)
        return r

    def click_text(self, regex, tag='button'):
        js=("(()=>{const re=%s;const es=[...document.querySelectorAll(%s)];"
            "const e=es.find(x=>re.test((x.innerText||x.getAttribute('aria-label')||'').trim()));if(!e)return null;"
            "const r=e.getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height,txt:(e.innerText||'').slice(0,80)};})()" % (json.dumps(regex), json.dumps(tag)))
        r=self.ev(js)
        if isinstance(r,dict):
            self.click_xy(r['x']+r['w']/2, r['y']+r['h']/2)
        return r

    def text(self):
        return self.ev("document.body.innerText") or ''

    def close(self):
        try: self.proc.terminate()
        except Exception: pass
        try: self.proc.wait(timeout=5)
        except Exception: pass
