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
time.sleep(0.4)
r = C.ev("(()=>{const e=[...document.querySelectorAll('button')].find(x=>/^Next$/i.test((x.innerText||'').trim()));const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2};})()")
C.click_xy(r['x'], r['y']); time.sleep(8)
# click month combobox and dump options
mr=C.ev("""(()=>{const e=document.querySelector('#month [role=combobox]');const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2,w:b.width}})()""")
log('month cb', mr); C.click_xy(mr['x'],mr['y']); time.sleep(1.5)
log('visible options:', json.dumps(C.ev("""[...document.querySelectorAll('[role=option]')].filter(e=>e.getBoundingClientRect().height>0).map(e=>({t:(e.innerText||'').replace(/\\s+/g,' ').trim().slice(0,25),x:Math.round(e.getBoundingClientRect().x),y:Math.round(e.getBoundingClientRect().y),w:Math.round(e.getBoundingClientRect().width),h:Math.round(e.getBoundingClientRect().height)}))"""),ensure_ascii=False)[:1500])
# click January if visible
jr=C.ev("""(()=>{const es=[...document.querySelectorAll('[role=option]')].filter(e=>e.getBoundingClientRect().height>0);const e=es.find(x=>/^January$/i.test((x.innerText||'').trim()));if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2};})()""")
log('jan rect', jr)
if isinstance(jr,dict): C.click_xy(jr['x'],jr['y'])
time.sleep(1)
log('month now', C.ev("(()=>{const e=document.querySelector('#month');return e?e.innerText.replace(/\\s+/g,' ').slice(0,40):'no'})()"))
# gender click
gr=C.ev("""(()=>{const es=[...document.querySelectorAll('[role=combobox]')];const e=es.find(x=>((x.innerText||'').replace(/\\s+/g,' ').trim())==='Gender');if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2};})()""")
log('gender cb', gr)
if isinstance(gr,dict): C.click_xy(gr['x'],gr['y'])
time.sleep(1.5)
log('gender options:', json.dumps(C.ev("""[...document.querySelectorAll('[role=option]')].filter(e=>e.getBoundingClientRect().height>0).map(e=>({t:(e.innerText||'').replace(/\\s+/g,' ').trim().slice(0,30),y:Math.round(e.getBoundingClientRect().y)})).slice(0,12)"""),ensure_ascii=False)[:1200])
print('shot', C.shot('/root/g/p7.png'))
C.close()
