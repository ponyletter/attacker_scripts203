import sys, json, time
sys.path.insert(0,'/root/g')
from cdp import CDP
def log(*a): print(*a, flush=True)
PW=open('/root/g/gacct_pw.txt').read().strip()
def txt(C): return C.text() or ''
def short(C,n=700): return txt(C)[:n].replace('\n',' | ')
def next_btn(C):
    return C.ev("(()=>{const es=[...document.querySelectorAll('button,[role=button]')];const e=es.find(x=>/^\\s*Next\\s*$/i.test((x.innerText||'').trim()));if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2,dis:e.disabled};})()")
def clickR(C,r):
    if isinstance(r,dict): C.click_xy(r['x'],r['y']); return True
    return False
def clickByText(C,re,tag='button,[role=button],a'):
    r=C.ev("""(()=>{const es=[...document.querySelectorAll(%s)];const e=es.find(x=>new RegExp(%s,'i').test((x.innerText||'').replace(/\\s+/g,' ').trim()));if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2,txt:(e.innerText||'').slice(0,50)};})()""" % (json.dumps(tag), json.dumps(re)))
    return clickR(C,r)

C = CDP(port=9333, prof='/root/g/prof'); C.wait_port(60)
cur=C.attach_existing('accounts.google.com'); log('attached', cur[:130]); log('start txt', short(C,300))
# enter code
CODE=open('/root/g/code.txt').read().strip()
r=C.ev("""(()=>{const e=document.querySelector('#code')||document.querySelector('input[type=tel]');if(!e)return null;e.focus();const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2};})()""")
log('code input', r)
if isinstance(r,dict):
    C.call('Input.insertText',{'text':CODE})
time.sleep(0.5); log('code val', C.ev("document.querySelector('#code')?document.querySelector('#code').value:'none'"))
clickR(C,next_btn(C)); time.sleep(8)
for stage in range(6):
    t=txt(C); u=C.ev('location.href') or ''
    log('=== STAGE',stage,'url',u[:110]); log('txt',short(C,800))
    inp=C.ev("""[...document.querySelectorAll('input,select')].map(e=>({id:e.id,name:e.name,type:e.type,aria:e.getAttribute('aria-label'),val:e.value}))""")
    log('inputs', json.dumps(inp,ensure_ascii=False)[:700])
    print('shot', C.shot('/root/g/stage%d.png'%stage), flush=True)
    tl=t.lower()
    if 'phone' in tl and ('verify' in tl or 'number' in tl):
        log('PHONE_GATE'); break
    if 'welcome' in tl: log('SUCCESS_WELCOME'); break
    if 'password' in tl and isinstance(inp,list) and any((x.get('type')=='password') for x in inp):
        n=len([x for x in inp if x.get('type')=='password'])
        log('filling passwords', n)
        for i in range(n):
            C.ev("(()=>{const es=[...document.querySelectorAll('input[type=password]')];es[%d].focus();return 1;})()"%i)
            C.call('Input.insertText',{'text':PW}); time.sleep(0.3)
        time.sleep(0.4); clickR(C,next_btn(C)); time.sleep(8); continue
    if 'review' in tl or 'confirm your' in tl or 'account info' in tl:
        clickR(C,next_btn(C)); time.sleep(8); continue
    if 'i agree' in tl:
        clickByText(C,'i agree'); time.sleep(8); continue
    if 'terms' in tl:
        clickByText(C,'i agree|accept|agree'); time.sleep(8); continue
    if 'couldn' in tl or 'error' in tl or 'wrong' in tl:
        log('ERROR_PAGE'); break
    # fallback next
    if isinstance(next_btn(C),dict):
        log('fallback next'); clickR(C,next_btn(C)); time.sleep(8); continue
    break
C.close()
