import json, sys, re, urllib.request
ADDR='mn5e9ba20d32@euploading.com'; PW='Px3ed5560cb61bbc04'
op=urllib.request.build_opener(urllib.request.ProxyHandler({}))
def req(method,url,body=None,tok=None):
    h={'Content-Type':'application/json','Accept':'application/json'}
    if tok: h['Authorization']='Bearer '+tok
    r=urllib.request.Request(url, data=(json.dumps(body).encode() if body is not None else None), headers=h, method=method)
    return json.loads(op.open(r,timeout=25).read().decode())
def get(method,url,tok=None):
    h={'Accept':'application/json'}
    if tok: h['Authorization']='Bearer '+tok
    r=urllib.request.Request(url, headers=h, method=method)
    return json.loads(op.open(r,timeout=25).read().decode())
tok=None
try:
    d=req('POST','https://api.mail.tm/token',{'address':ADDR,'password':PW}); tok=d.get('token')
except Exception as e:
    print('login_err',e)
if tok:
    print('TOKEN_OK')
    msgs=get('GET','https://api.mail.tm/messages?page=1',tok)
    hydra=msgs if isinstance(msgs,list) else msgs.get('hydra:member',[])
    print('nmsgs',len(hydra))
    for m in hydra[:5]:
        print('---', m.get('id'), m.get('from',{}).get('address'), m.get('subject'), m.get('createdAt'))
    if hydra:
        mid=hydra[0]['id']
        full=get('GET','https://api.mail.tm/messages/'+mid,tok)
        txt=(full.get('text') or '')+'\n'+(full.get('html') or [''])[0] if isinstance(full.get('html'),list) else (full.get('text') or '')
        print('BODY:', txt[:1200])
        codes=re.findall(r'\b(\d{6})\b', txt)
        print('CODES:', codes[:5])
    open('/root/g/mail_token.txt','w').write(tok)
