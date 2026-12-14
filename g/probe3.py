import sys, json, time
sys.path.insert(0,'/root/g')
from cdp import CDP
def log(*a): print(*a, flush=True)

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
C.click_xy(r['x'], r['y']); time.sleep(8)
print('url', C.ev('location.href'))
print('all comboboxes:', json.dumps(C.ev("""[...document.querySelectorAll('[role=combobox]')].map(e=>{const b=e.getBoundingClientRect();return {tag:e.tagName,id:e.id,jsname:e.getAttribute('jsname'),aria:e.getAttribute('aria-label'),x:Math.round(b.x),y:Math.round(b.y),w:Math.round(b.width),h:Math.round(b.height),txt:(e.innerText||'').slice(0,30)}})"""),ensure_ascii=False))
print('inputs:', json.dumps(C.ev("""[...document.querySelectorAll('input')].map(e=>{const b=e.getBoundingClientRect();return {id:e.id,name:e.name,type:e.type,aria:e.getAttribute('aria-label'),x:Math.round(b.x),y:Math.round(b.y),w:Math.round(b.width),h:Math.round(b.height),val:e.value}})"""),ensure_ascii=False))
print('month outer:', C.ev("(()=>{const e=document.querySelector('#month');return e?e.outerHTML.slice(0,1400):'none'})()"))
print('gender outer:', C.ev("(()=>{const es=[...document.querySelectorAll('input')];const e=es.find(x=>((x.getAttribute('aria-label')||'').indexOf('gender')>=0));return e?e.outerHTML.slice(0,500):'none'})()"))
# month via keyboard
print('focus combobox:', C.ev("(()=>{const e=document.querySelector('#month [role=combobox]');if(!e)return 'no';e.focus();return document.activeElement===e;})()"))
C.call('Input.dispatchKeyEvent',{'type':'keyDown','key':'ArrowDown','code':'ArrowDown','windowsVirtualKeyCode':40,'nativeVirtualKeyCode':40})
C.call('Input.dispatchKeyEvent',{'type':'keyUp','key':'ArrowDown','code':'ArrowDown','windowsVirtualKeyCode':40,'nativeVirtualKeyCode':40})
time.sleep(1.0)
print('after arrowdown text:', C.ev("(()=>{const e=document.querySelector('#month');return e?e.innerText.slice(0,80):'no';})()"))
print('options visible:', json.dumps(C.ev("""[...document.querySelectorAll('li[role=option]')].filter(e=>e.getBoundingClientRect().width>0).map(e=>({t:e.innerText.trim().slice(0,20),x:Math.round(e.getBoundingClientRect().x),y:Math.round(e.getBoundingClientRect().y)})).slice(0,15)"""),ensure_ascii=False))
C.call('Input.dispatchKeyEvent',{'type':'keyDown','key':'Enter','code':'Enter','windowsVirtualKeyCode':13,'nativeVirtualKeyCode':13})
C.call('Input.dispatchKeyEvent',{'type':'keyUp','key':'Enter','code':'Enter','windowsVirtualKeyCode':13,'nativeVirtualKeyCode':13})
time.sleep(1)
print('month text after enter:', C.ev("(()=>{const e=document.querySelector('#month');return e?e.innerText.slice(0,60):'no';})()"))
print('shot', C.shot('/root/g/p5.png'))
C.close()
