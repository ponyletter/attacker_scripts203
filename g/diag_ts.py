import sys, json, time
sys.path.insert(0,'/root/g')
from cdp import CDP
def log(*a): print(*a, flush=True)
PORT=int(sys.argv[1]) if len(sys.argv)>1 else 9555
C = CDP(port=PORT, prof='/root/g/prof87181_%d'%PORT); v=C.wait_port(60); log('ver',json.dumps(v)[:200] if v else None); C.connect()
# add error hook before nav
C.call('Page.addScriptToEvaluateOnNewDocument',{'source':"window.__errs=[];window.addEventListener('error',e=>window.__errs.push(String(e.message||e)));window.addEventListener('unhandledrejection',e=>window.__errs.push('rej:'+String(e.reason)));"})
C.nav('https://wallet.looptech.io/create-account', wait=12)
log('url', C.ev('location.href'))
res=C.ev("""(()=>{try{return performance.getEntriesByType('resource').map(r=>r.name).filter(n=>/turnstile|cloudflare|challenge/i.test(n));}catch(e){return 'ERR'+e}})()""")
log('RES', json.dumps(res)[:1500])
log('turnstile_obj', C.ev("typeof window.turnstile"))
log('iframes', json.dumps(C.ev("""[...document.querySelectorAll('iframe')].map(f=>f.src||'(nosrc)')""")))
log('scripts', json.dumps(C.ev("""[...document.querySelectorAll('script')].map(s=>s.src).filter(Boolean)""")))
log('errs', json.dumps(C.ev("window.__errs||[]"))[:800])
log('hidden', json.dumps(C.ev("""(()=>{const e=document.querySelector('input[name="cf-turnstile-response"]');return e?{vlen:(e.value||'').length}:null})()""")))
log('html_snip', (C.ev("""(()=>{const w=document.querySelector('[class*=turnstile]');return w?w.outerHTML.slice(0,600):(document.querySelector('input[name=cf-turnstile-response]')||{}).outerHTML||'none'})()""") or '')[:700])
# fill email and click continue
C.fill('input[name=email]','probe87181@example.com')
time.sleep(0.5)
r=C.click_text('^\\s*Continue\\s*$','button'); log('click', json.dumps(r))
for i in range(10):
    time.sleep(3)
    st=C.ev("""(()=>{const el=document.querySelector('input[name="cf-turnstile-response"]');let v=el?el.value:null;let ts=null;try{ts=(window.turnstile&&window.turnstile.getResponse)?window.turnstile.getResponse():null}catch(e){}return {inputLen:(v||'').length,tsLen:(ts||'').length,ifs:[...document.querySelectorAll('iframe')].map(f=>(f.src||'').slice(0,90)),errs:(window.__errs||[]).slice(-3)}})()""")
    log('poll',i,json.dumps(st)[:600])
    if isinstance(st,dict) and (st.get('inputLen',0)>20 or st.get('tsLen',0)>20):
        log('TOKEN', (C.ev("""(()=>{const el=document.querySelector('input[name="cf-turnstile-response"]');return (el&&el.value)||window.turnstile.getResponse()})()""") or '')[:3000]); break
log('url2', C.ev('location.href'))
log('body', (C.text() or '')[:400].replace('\n',' | '))
log('shot', C.shot('/root/g/ts87181.png'))
C.close()
