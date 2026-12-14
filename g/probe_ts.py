import sys, json, time
sys.path.insert(0,'/root/g')
from cdp import CDP
def log(*a): print(*a, flush=True)
C = CDP(port=9333, prof='/root/g/prof2'); C.wait_port(60); C.connect()
C.nav('https://wallet.looptech.io/create-account', wait=12)
for i in range(10):
    st=C.ev("""(()=>{const el=document.querySelector('input[name="cf-turnstile-response"]');let v=el?el.value:null;let ts=null;try{ts=window.turnstile&&window.turnstile.getResponse?window.turnstile.getResponse():null;}catch(e){}
      return {inputLen:(v||'').length, tsLen:(ts||'').length, iframes:[...document.querySelectorAll('iframe')].map(f=>(f.src||'').slice(0,90)).filter(s=>s.indexOf('cloudflare')>=0||s.indexOf('turnstile')>=0), title:document.title};})()""")
    log('poll', i, json.dumps(st,ensure_ascii=False)[:400])
    if isinstance(st,dict) and (st.get('inputLen',0)>50 or st.get('tsLen',0)>50):
        log('TOKEN_OK')
        tok=C.ev("""(()=>{const el=document.querySelector('input[name="cf-turnstile-response"]');let v=el?el.value:null;if(!v){try{v=window.turnstile.getResponse()}catch(e){}}return v;})()""")
        open('/root/g/ts_token.txt','w').write(tok or '')
        log('toklen', len(tok or ''))
        break
    time.sleep(4)
log('TEXT >>>', (C.text() or '')[:800].replace('\n',' | '))
print('shot', C.shot('/root/g/ts.png'), flush=True)
C.close()
