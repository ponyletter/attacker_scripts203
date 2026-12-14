import sys, json, time
sys.path.insert(0,'/root/g')
from cdp import CDP

C = CDP(port=9333, prof='/root/g/prof')
C.wait_port(60); C.connect()
C.nav('https://accounts.google.com/signup/v2/webcreateaccount?flowName=GlifWebSignIn&flowEntry=SignUp&hl=en&lp=1', wait=9)
for i in range(20):
    if C.ev("!!document.querySelector('input[name=firstName]')") is True: break
    time.sleep(1)
C.ev("document.querySelector('input[name=firstName]').focus()"); C.call('Input.insertText', {'text':'James'})
C.ev("document.querySelector('input[name=lastName]').focus()"); C.call('Input.insertText', {'text':'Miller'})
time.sleep(0.5)
r = C.ev("(()=>{const e=[...document.querySelectorAll('button')].find(x=>/^Next$/i.test((x.innerText||'').trim()));const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2};})()")
C.click_xy(r['x'], r['y']); time.sleep(7)
print('url', C.ev('location.href'))
print('comboboxes:', json.dumps(C.ev("""[...document.querySelectorAll('[role=combobox],[role=listbox],select,[jsname=wSASue]')].map(e=>({tag:e.tagName,id:e.id,jsname:e.getAttribute('jsname'),role:e.getAttribute('role'),aria:e.getAttribute('aria-label'),txt:(e.innerText||'').slice(0,50)}))"""), ensure_ascii=False)[:1500])
print('month area html:', (C.ev("(()=>{const e=document.querySelector('#month')||document.querySelector('[aria-label=Month]');return e?e.outerHTML.slice(0,600):'none'})()")))
print('gender html:', (C.ev("(()=>{const e=document.querySelector('[aria-label=\"What\\'s your gender?\"]');return e?e.outerHTML.slice(0,600):'none'})()")))
print('--- try month click ---')
r = C.ev("(()=>{const e=document.querySelector('#month')||document.querySelector('[aria-label=Month]');if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2,tag:e.tagName};})()")
print('month rect', r)
if isinstance(r,dict):
    C.click_xy(r['x'], r['y']); time.sleep(2)
    print('options after open:', json.dumps(C.ev("""[...document.querySelectorAll('[role=option],option')].map(e=>({txt:(e.innerText||'').trim().slice(0,20),val:e.value,jsname:e.getAttribute('jsname')})).slice(0,20)"""), ensure_ascii=False)[:1200])
print('shot', C.shot('/root/g/p3.png'))
C.close()
