import sys, json, time
sys.path.insert(0,'/root/g')
from cdp import CDP
def log(*a): print(*a, flush=True)
C = CDP(port=9333, prof='/root/g/prof'); C.wait_port(60)
cur=C.attach_existing('accounts.google.com'); log('attached', cur[:160])
log('TEXT >>>')
log((C.text() or '')[:2000].replace('\n',' | '))
log('BUTTONS/LINKS:', json.dumps(C.ev("""[...document.querySelectorAll('button,[role=button],a')].map(e=>({tag:e.tagName,txt:(e.innerText||'').replace(/\\s+/g,' ').trim().slice(0,60),aria:e.getAttribute('aria-label'),href:(e.href||'').slice(0,60),vis:e.getBoundingClientRect().width>0})).filter(x=>x.txt).slice(0,30)"""),ensure_ascii=False)[:2000])
log('INPUTS:', json.dumps(C.ev("""[...document.querySelectorAll('input')].map(e=>({id:e.id,name:e.name,type:e.type,aria:e.getAttribute('aria-label')}))"""),ensure_ascii=False)[:600])
print('shot', C.shot('/root/g/xflow.png'))
C.close()
