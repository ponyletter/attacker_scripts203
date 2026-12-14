import sys, json, time, random, string
sys.path.insert(0,'/root/g')
from cdp import CDP

LOG = open('/root/g/flow.log','a')
def log(*a):
    s=' '.join(str(x) for x in a); print(s, flush=True); LOG.write(s+'\n'); LOG.flush()

def attach():
    C = CDP(port=9333, prof='/root/g/prof')
    C.wait_port(60); C.connect(); return C

def text(C):
    return C.text() or ''

def wait_for(C, needle, timeout=30):
    t0=time.time()
    while time.time()-t0<timeout:
        t=text(C)
        if needle.lower() in t.lower(): return True
        time.sleep(1)
    return False

def next_btn(C):
    return C.ev("(()=>{const es=[...document.querySelectorAll('button,[role=button]')];const e=es.find(x=>/^\\s*Next\\s*$/i.test((x.innerText||'').trim()));if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2,dis:e.disabled};})()")

def click_choice(C, listLabel, choice):
    # open combobox belonging to a listbox with aria-label listLabel
    r = C.ev("""(()=>{const lb=[...document.querySelectorAll('ul[role=listbox]')].find(u=>u.getAttribute('aria-label')===%s);
      if(!lb)return null; let p=lb.parentElement; let cb=null;
      for(let i=0;i<8&&p;i++){ const c=p.querySelector('[role=combobox]'); if(c){cb=c;break;} p=p.parentElement; }
      if(!cb){const all=[...document.querySelectorAll('[role=combobox]')];return null;}
      const b=cb.getBoundingClientRect(); return {x:b.x+b.width/2,y:b.y+b.height/2};})()""" % json.dumps(listLabel))
    if not isinstance(r,dict): return ('nocb',r)
    C.click_xy(r['x'],r['y']); time.sleep(1.2)
    r2 = C.ev("""(()=>{const re=%s;const es=[...document.querySelectorAll('li[role=option],[role=option]')];
      const e=es.find(x=>re.test((x.innerText||'').trim()));if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2,txt:e.innerText.trim()};})()""" % json.dumps('^'+choice+'$'))
    if not isinstance(r2,dict): return ('nooption',r2)
    C.click_xy(r2['x'],r2['y']); time.sleep(0.8)
    return ('ok',r2['txt'])

C = attach()
log('=== FLOW START', time.strftime('%F %T'))
C.nav('https://accounts.google.com/signup/v2/webcreateaccount?flowName=GlifWebSignIn&flowEntry=SignUp&hl=en&lp=1', wait=9)
for i in range(20):
    if C.ev("!!document.querySelector('input[name=firstName]')") is True: break
    time.sleep(1)
C.ev("document.querySelector('input[name=firstName]').focus()"); C.call('Input.insertText', {'text':'James'})
C.ev("document.querySelector('input[name=lastName]').focus()"); C.call('Input.insertText', {'text':'Miller'})
time.sleep(0.6)
r=next_btn(C); log('name next', r)
if isinstance(r,dict): C.click_xy(r['x'],r['y'])
ok=wait_for(C,'birthday',30) or wait_for(C,'Basic information',1)
log('at birthdaygender:', ok, 'url', C.ev('location.href'))
# birthday
log('month:', click_choice(C,'Month','January'))
C.ev("(()=>{const d=document.querySelector('#day');d.focus();return 1})()"); C.call('Input.insertText',{'text':'15'})
C.ev("(()=>{const y=document.querySelector('#year');y.focus();return 1})()"); C.call('Input.insertText',{'text':'1990'})
# gender: free text input
g = C.ev("(()=>{const e=document.querySelector('input[aria-label=\"What\\'s your gender?\"]');if(!e)return null;e.focus();const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2};})()")
log('gender input', g)
if isinstance(g,dict):
    C.click_xy(g['x'],g['y']); time.sleep(0.4)
    C.call('Input.insertText',{'text':'Rather not say'}); time.sleep(1.5)
    r2 = C.ev("""(()=>{const es=[...document.querySelectorAll('[role=option],li')];const e=es.find(x=>/^Rather not say$/i.test((x.innerText||'').trim()));if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2};})()""")
    log('gender option', r2)
    if isinstance(r2,dict): C.click_xy(r2['x'],r2['y'])
log('controls now:', json.dumps(C.ev("""[...document.querySelectorAll('#day,#year,input[aria-label=\"What's your gender?\"]')].map(e=>({id:e.id,aria:e.getAttribute('aria-label'),val:e.value}))"""),ensure_ascii=False))
r=next_btn(C); log('birthday next', r)
if isinstance(r,dict): C.click_xy(r['x'],r['y'])
time.sleep(8)
log('=== after birthday url', C.ev('location.href'))
log('=== page text ===')
log(text(C)[:2000])
log('=== inputs ===')
log(json.dumps(C.ev("""[...document.querySelectorAll('input,button,a')].map(e=>({tag:e.tagName,id:e.id,name:e.name,type:e.type,txt:(e.innerText||'').trim().slice(0,50),aria:e.getAttribute('aria-label'),href:(e.href||'').slice(0,80)})).filter(x=>x.txt||x.id||x.name).slice(0,40)"""),ensure_ascii=False)[:2500])
log('shot', C.shot('/root/g/p4.png'))
log('=== FLOW PAUSE')
C.close()
