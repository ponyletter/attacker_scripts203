import sys, json, time
sys.path.insert(0,'/root/g')
from cdp import CDP

C = CDP(port=9333, prof='/root/g/prof')
C.wait_port(60); C.connect()
print('sid', C.sid)
C.nav('https://accounts.google.com/signup/v2/webcreateaccount?flowName=GlifWebSignIn&flowEntry=SignUp&hl=en&lp=1', wait=9)
for i in range(20):
    if C.ev("!!document.querySelector('input[name=firstName]')") is True: break
    time.sleep(1)
print('buttons:', json.dumps(C.ev("""[...document.querySelectorAll('button,[role=button]')].map(e=>({tag:e.tagName,jsname:e.getAttribute('jsname'),txt:(e.innerText||'').trim().slice(0,40),aria:e.getAttribute('aria-label'),dis:e.disabled,vis:(e.getBoundingClientRect().width>0)})).filter(x=>x.vis)"""), ensure_ascii=False)[:1200])
# focus + insertText
print('focus fn:', C.ev("(()=>{const e=document.querySelector('input[name=firstName]');e.focus();return document.activeElement.name;})()"))
C.call('Input.insertText', {'text':'James'})
print('fn val:', C.ev("document.querySelector('input[name=firstName]').value"))
print('focus ln:', C.ev("(()=>{const e=document.querySelector('input[name=lastName]');e.focus();return document.activeElement.name;})()"))
C.call('Input.insertText', {'text':'Miller'})
print('ln val:', C.ev("document.querySelector('input[name=lastName]').value"))
time.sleep(1)
print('buttons after fill:', json.dumps(C.ev("""[...document.querySelectorAll('button,[role=button]')].map(e=>({txt:(e.innerText||'').trim().slice(0,30),dis:e.disabled,vis:(e.getBoundingClientRect().width>0)})).filter(x=>x.vis)"""), ensure_ascii=False)[:800])
# click Next via real mouse
r = C.ev("(()=>{const e=[...document.querySelectorAll('button,[role=button]')].find(x=>/^Next$/i.test((x.innerText||'').trim()));if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x,y:b.y,w:b.width,h:b.height};})()")
print('next rect', r)
if isinstance(r,dict):
    C.click_xy(r['x']+r['w']/2, r['y']+r['h']/2)
time.sleep(7)
print('url', C.ev('location.href'))
print('=== text ===')
print(C.text()[:1200])
print('=== controls ===')
print(json.dumps(C.ev("""[...document.querySelectorAll('input,select')].map(e=>({tag:e.tagName,id:e.id,name:e.name,type:e.type,aria:e.getAttribute('aria-label'),val:e.value}))"""), ensure_ascii=False)[:1500])
print('shot', C.shot('/root/g/p2b.png'))
C.close()
