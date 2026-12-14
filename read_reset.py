import sys,time
sys.path.insert(0,"/root")
from cdp_lib import CDP,page_by_url,pages
t=page_by_url("password/reset")
print("url:",t.get("url"))
c=CDP(t["webSocketDebuggerUrl"])
c.send("Page.enable")
print("TITLE:",c.ev("document.title"))
print("HREF:",c.ev("location.href"))
print("BODY:",(c.ev("document.body.innerText.slice(0,1200)") or ""))
print("INPUTS:",c.ev("Array.from(document.querySelectorAll('input,select,textarea')).map(e=>e.name+':'+e.type).join(' | ')"))
print("FORMS:",c.ev("Array.from(document.querySelectorAll('form')).map(f=>f.action).join(' | ')"))
