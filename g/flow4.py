import sys, json, time, random, string
sys.path.insert(0,'/root/g')
from cdp import CDP
def log(*a): print(*a, flush=True)
EXIST_EMAIL='mn5e9ba20d32@euploading.com'
PW='Qt'+''.join(random.choice(string.ascii_letters+string.digits) for _ in range(11))+'!7x'
open('/root/g/gacct_pw.txt','w').write(PW)

def txt(C): return C.text() or ''
def short(C,n=700): return txt(C)[:n].replace('\n',' | ')
def next_btn(C):
    return C.ev("(()=>{const es=[...document.querySelectorAll('button,[role=button]')];const e=es.find(x=>/^\\s*Next\\s*$/i.test((x.innerText||'').trim()));if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2,dis:e.disabled};})()")
def clickR(C,r):
    if isinstance(r,dict): C.click_xy(r['x'],r['y']); return True
    return False
def clickOpt(C,label):
    es=C.ev("""(()=>{const es=[...document.querySelectorAll('[role=option]')].filter(e=>e.getBoundingClientRect().height>0);const e=es.find(x=>new RegExp('^'+%s+'$','i').test((x=>x)((x.innerText||'').replace(/\\s+/g,' ').trim())));if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2,txt:e.innerText.trim()};})()""" % json.dumps(label))
    return clickR(C,es)
def clickByText(C,re,tag='button,[role=button],a'):
    r=C.ev("""(()=>{const es=[...document.querySelectorAll(%s)];const e=es.find(x=>new RegExp(%s,'i').test((x.innerText||'').replace(/\\s+/g,' ').trim()));if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2,txt:(e.innerText||'').slice(0,50)};})()""" % (json.dumps(tag), json.dumps(re)))
    return clickR(C,r)

C = CDP(port=9333, prof='/root/g/prof')
C.wait_port(60); C.connect()
log('=== START', time.strftime('%T'), 'pw', PW)
C.nav('https://accounts.google.com/signup/v2/webcreateaccount?flowName=GlifWebSignIn&flowEntry=SignUp&hl=en&lp=1', wait=9)
for i in range(25):
    if C.ev("!!document.querySelector('input[name=firstName]')") is True: break
    time.sleep(1)
C.ev("document.querySelector('input[name=firstName]').focus()"); C.call('Input.insertText', {'text':'James'})
C.ev("document.querySelector('input[name=lastName]').focus()"); C.call('Input.insertText', {'text':'Miller'})
time.sleep(0.5); clickR(C,next_btn(C)); time.sleep(8)
log('P2 url', C.ev('location.href')[:110])
log('P2 txt', short(C,300))
# month
clickR(C, C.ev("""(()=>{const e=document.querySelector('#month [role=combobox]');const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2};})()""")); time.sleep(1.4)
log('month opt', clickOpt(C,'January')); time.sleep(0.6)
C.ev("document.querySelector('#day').focus()"); C.call('Input.insertText',{'text':'15'})
C.ev("document.querySelector('#year').focus()"); C.call('Input.insertText',{'text':'1990'})
clickR(C, C.ev("""(()=>{const es=[...document.querySelectorAll('[role=combobox]')];const e=es.find(x=>((x.innerText||'').replace(/\\s+/g,' ').trim())==='Gender');if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2};})()""")); time.sleep(1.3)
log('gender opt', clickOpt(C,'Rather not say')); time.sleep(0.6)
log('P2 vals', json.dumps(C.ev("""[...document.querySelectorAll('#month,#day,#year')].map(e=>({id:e.id,txt:(e.innerText||'').trim().slice(0,20),val:e.value}))"""),ensure_ascii=False))
clickR(C,next_btn(C)); time.sleep(9)
log('P3 url', C.ev('location.href')[:110]); log('P3 txt', short(C,500))
# use existing email
clickByText(C,'use your existing email'); time.sleep(5)
log('P4 url', C.ev('location.href')[:110]); log('P4 txt', short(C,600))
log('P4 inputs', json.dumps(C.ev("""[...document.querySelectorAll('input')].map(e=>({id:e.id,name:e.name,type:e.type,aria:e.getAttribute('aria-label'),val:e.value}))"""),ensure_ascii=False)[:600])
C.close()
