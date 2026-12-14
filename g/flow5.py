import sys, json, time, random, string
sys.path.insert(0,'/root/g')
from cdp import CDP
def log(*a): print(*a, flush=True)
EXIST_EMAIL='mn5e9ba20d32@euploading.com'
PW=open('/root/g/gacct_pw.txt').read().strip()
def txt(C): return C.text() or ''
def short(C,n=600): return txt(C)[:n].replace('\n',' | ')
def next_btn(C):
    return C.ev("(()=>{const es=[...document.querySelectorAll('button,[role=button]')];const e=es.find(x=>/^\\s*Next\\s*$/i.test((x.innerText||'').trim()));if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2,dis:e.disabled};})()")
def clickR(C,r):
    if isinstance(r,dict): C.click_xy(r['x'],r['y']); return True
    return False
def clickByText(C,re,tag='button,[role=button],a'):
    r=C.ev("""(()=>{const es=[...document.querySelectorAll(%s)];const e=es.find(x=>new RegExp(%s,'i').test((x.innerText||'').replace(/\\s+/g,' ').trim()));if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2,txt:(e.innerText||'').slice(0,50)};})()""" % (json.dumps(tag), json.dumps(re)))
    return clickR(C,r)
def fillVisiblePasswords(C,pw):
    n=C.ev("""[...document.querySelectorAll('input[type=password]')].length""")
    log('password fields', n)
    for i in range(n if isinstance(n,int) else 1):
        C.ev("(()=>{const es=[...document.querySelectorAll('input[type=password]')];if(!es[%d])return 0;es[%d].focus();return 1;})()"%(i,i))
        C.call('Input.insertText',{'text':pw}); time.sleep(0.3)
    return C.ev("""[...document.querySelectorAll('input[type=password]')].map(e=>e.value.length)""")

C = CDP(port=9333, prof='/root/g/prof'); C.wait_port(60)
cur=C.attach_existing('accounts.google.com'); log('attached', cur[:120])
log('page txt', short(C,400))
# fill email
r=C.ev("""(()=>{const e=document.querySelector('#identifierId')||document.querySelector('input[type=email]');if(!e)return null;e.focus();const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2};})()""")
log('email input', r)
if isinstance(r,dict):
    C.call('Input.insertText',{'text':EXIST_EMAIL})
time.sleep(0.4)
log('email val', C.ev("document.querySelector('#identifierId')?document.querySelector('#identifierId').value:'none'"))
clickR(C,next_btn(C)); time.sleep(7)
log('=== after email url', C.ev('location.href')[:130])
log('=== after email txt', short(C,800))
log('=== inputs', json.dumps(C.ev("""[...document.querySelectorAll('input')].map(e=>({id:e.id,name:e.name,type:e.type,aria:e.getAttribute('aria-label')}))"""),ensure_ascii=False)[:600])
C.close()
