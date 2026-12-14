import sys, json, time, random, string, urllib.request
sys.path.insert(0,'/root/g')
from cdp import CDP
def log(*a): print(*a, flush=True)

EXIST_EMAIL='mn5e9ba20d32@euploading.com'
PW='Qt'+''.join(random.choice(string.ascii_letters+string.digits) for _ in range(12))+'!7x'
open('/root/g/gacct_pw.txt','w').write(PW)

def txt(C): return C.text() or ''
def wait_for(C, needle, timeout=30):
    t0=time.time()
    while time.time()-t0<timeout:
        if needle.lower() in txt(C).lower(): return True
        time.sleep(1)
    return False
def rectjs(C, expr): return C.ev(expr)
def click_center(C, r):
    if isinstance(r,dict): C.click_xy(r['x'],r['y']); return True
    return False
def next_btn(C):
    return C.ev("(()=>{const es=[...document.querySelectorAll('button,[role=button]')];const e=es.find(x=>/^\\s*Next\\s*$/i.test((x.innerText||'').trim()));if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2,dis:e.disabled};})()")

C = CDP(port=9333, prof='/root/g/prof')
C.wait_port(60); C.connect()
log('=== START', time.strftime('%T'), 'pwlen', len(PW))
C.nav('https://accounts.google.com/signup/v2/webcreateaccount?flowName=GlifWebSignIn&flowEntry=SignUp&hl=en&lp=1', wait=9)
for i in range(20):
    if C.ev("!!document.querySelector('input[name=firstName]')") is True: break
    time.sleep(1)
C.ev("document.querySelector('input[name=firstName]').focus()"); C.call('Input.insertText', {'text':'James'})
C.ev("document.querySelector('input[name=lastName]').focus()"); C.call('Input.insertText', {'text':'Miller'})
time.sleep(0.4); click_center(C, next_btn(C)); time.sleep(8)
log('step2', C.ev('location.href')[:100])
C.ev("(()=>{const e=document.querySelector('#month [role=combobox]');e.focus();return 1})()")
for k in (('ArrowDown',40),('Enter',13)):
    C.call('Input.dispatchKeyEvent',{'type':'keyDown','key':k[0],'code':k[0],'windowsVirtualKeyCode':k[1],'nativeVirtualKeyCode':k[1]})
    C.call('Input.dispatchKeyEvent',{'type':'keyUp','key':k[0],'code':k[0],'windowsVirtualKeyCode':k[1],'nativeVirtualKeyCode':k[1]})
    time.sleep(0.7)
C.ev("document.querySelector('#day').focus()"); C.call('Input.insertText',{'text':'15'})
C.ev("document.querySelector('#year').focus()"); C.call('Input.insertText',{'text':'1990'})
gr=C.ev("""(()=>{const es=[...document.querySelectorAll('[role=combobox]')];const e=es.find(x=>((x.innerText||'').trim())==='Gender');if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2};})()""")
click_center(C,gr); time.sleep(1.2)
go=C.ev("""(()=>{const es=[...document.querySelectorAll('li[role=option]')].filter(e=>e.getBoundingClientRect().width>0);const e=es.find(x=>/^Rather not say$/i.test((x.innerText||'').trim()));if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2};})()""")
click_center(C,go); time.sleep(0.8)
click_center(C,next_btn(C)); time.sleep(9)
log('step3 url', C.ev('location.href')[:120])
log('step3 text', txt(C)[:600].replace('\n',' | '))
# click Use your existing email
r=C.ev("""(()=>{const es=[...document.querySelectorAll('button,[role=button],a')];const e=es.find(x=>/use your existing email/i.test((x.innerText||'').trim()));if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2};})()""")
log('existing email btn', r); click_center(C,r); time.sleep(5)
log('step4 url', C.ev('location.href')[:120])
log('step4 text', txt(C)[:800].replace('\n',' | '))
log('step4 inputs', json.dumps(C.ev("""[...document.querySelectorAll('input')].map(e=>({id:e.id,name:e.name,type:e.type,aria:e.getAttribute('aria-label'),val:e.value}))"""),ensure_ascii=False)[:800])
open('/root/g/state_flow3.json','w').write(json.dumps({'phase':'after_existing_click','url':C.ev('location.href')}))
C.close()
