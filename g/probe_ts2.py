import sys, json, time
sys.path.insert(0,'/root/g')
from cdp import CDP
def log(*a): print(*a, flush=True)
C = CDP(port=9333, prof='/root/g/prof2'); C.wait_port(60); C.connect()
C.nav('https://wallet.looptech.io/create-account', wait=14)
log('url', C.ev('location.href'))
log('TEXT >>>', (C.text() or '')[:900].replace('\n',' | '))
log('controls', json.dumps(C.ev("""[...document.querySelectorAll('input,button,a')].map(e=>({tag:e.tagName,type:e.type,name:e.name,id:e.id,txt:(e.innerText||'').replace(/\\s+/g,' ').trim().slice(0,40),href:(e.href||'').slice(0,50)})).filter(x=>x.txt||x.name).slice(0,30)"""),ensure_ascii=False)[:1200])
for i in range(14):
    st=C.ev("""(()=>{const el=document.querySelector('input[name="cf-turnstile-response"]');let v=el?el.value:null;let ts=null;try{ts=(window.turnstile&&window.turnstile.getResponse)?window.turnstile.getResponse():null;}catch(e){}
      return {inputLen:(v||'').length, tsLen:(ts||'').length, nf:[...document.querySelectorAll('iframe')].length, cf:[...document.querySelectorAll('iframe')].map(f=>f.src||'').filter(s=>s.indexOf('cloudflare')>=0).length};})()""", timeout=30)
    log('poll', i, json.dumps(st,ensure_ascii=False)[:300])
    if isinstance(st,dict) and (st.get('inputLen',0)>50 or st.get('tsLen',0)>50):
        tok=C.ev("""(()=>{const el=document.querySelector('input[name="cf-turnstile-response"]');let v=el?el.value:null;if(!v){try{v=window.turnstile.getResponse()}catch(e){}}return v;})()""", timeout=30)
        open('/root/g/ts_token.txt','w').write(tok or ''); log('TOKEN_OK len', len(tok or '')); break
    time.sleep(4)
print('shot', C.shot('/root/g/ts2.png'), flush=True)
log('final text', (C.text() or '')[:400].replace('\n',' | '))
C.close()
