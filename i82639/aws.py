import hashlib,hmac,datetime,urllib.request,urllib.error,ssl,urllib.parse
AK="AKIAWAF7IJFYZBSNDGNW"; SK="oDI7vj/qikmYgsHxKGvlsQz+7Rc+xpRxEiJ0fITA"
REG='ap-southeast-1'; HOST='s3.%s.amazonaws.com'%REG
def _h(k,m): return hmac.new(k,m.encode(),hashlib.sha256).digest()
def req(method,bucket,key='',query='',rng=None):
    path='/'+bucket+('/'+urllib.parse.quote(key,safe='/') if key else '')
    now=datetime.datetime.utcnow(); ad=now.strftime('%Y%m%dT%H%M%SZ'); ds=now.strftime('%Y%m%d')
    hd={'host':HOST,'x-amz-date':ad,'x-amz-content-sha256':hashlib.sha256(b'').hexdigest()}
    if rng: hd['range']=rng
    signed=sorted(hd); ch=''.join('%s:%s\n'%(k,hd[k]) for k in signed); sh=';'.join(signed)
    creq='\n'.join([method,path,query,ch,sh,hashlib.sha256(b'').hexdigest()])
    scope='%s/%s/s3/aws4_request'%(ds,REG)
    sts='\n'.join(['AWS4-HMAC-SHA256',ad,scope,hashlib.sha256(creq.encode()).hexdigest()])
    kD=_h(('AWS4'+SK).encode(),ds);kR=_h(kD,REG);kS=_h(kR,'s3');kK=_h(kS,'aws4_request')
    sig=hmac.new(kK,sts.encode(),hashlib.sha256).hexdigest()
    hd['Authorization']='AWS4-HMAC-SHA256 Credential=%s/%s, SignedHeaders=%s, Signature=%s'%(AK,scope,sh,sig)
    url='https://%s%s%s'%(HOST,path,('?'+query if query else ''))
    r=urllib.request.Request(url,method=method,headers=hd)
    ctx=ssl.create_default_context()
    try:
        return urllib.request.urlopen(r,timeout=60,context=ctx)
    except urllib.error.HTTPError as e:
        return e
def ls(bucket,prefix=''):
    keys=[];tok=''
    while True:
        q='list-type=2&max-keys=1000&prefix='+urllib.parse.quote(prefix,safe='')
        if tok: q+='&continuation-token='+urllib.parse.quote(tok)
        r=req('GET',bucket,query=q); t=r.read().decode('utf-8','replace')
        import re
        for m in re.finditer(r'<Contents>(.*?)</Contents>',t,re.S):
            b=m.group(1)
            k=re.search(r'<Key>(.*?)</Key>',b).group(1)
            s=re.search(r'<Size>(\d+)</Size>',b)
            keys.append((k,int(s.group(1)) if s else 0))
        nt=re.search(r'<NextContinuationToken>(.*?)</NextContinuationToken>',t)
        if nt: tok=nt.group(1)
        else: break
    return keys
if __name__=='__main__':
    import sys
    if sys.argv[1]=='ls': 
        for k,s in ls(sys.argv[2],sys.argv[3] if len(sys.argv)>3 else ''): print(s,k)
def get(bucket,key,out):
    r=req('GET',bucket,key)
    if hasattr(r,'status') and r.status!=200 and getattr(r,'code',0)!=200:
        code=getattr(r,'code','?'); print('ERR',code,key); return False
    n=0
    with open(out,'wb') as f:
        while True:
            c=r.read(1048576)
            if not c: break
            f.write(c); n+=len(c)
    print('OK',n,key); return True

def listbuckets():
    import hashlib,hmac,datetime,urllib.request,urllib.error,ssl
    now=datetime.datetime.utcnow(); ad=now.strftime('%Y%m%dT%H%M%SZ'); ds=now.strftime('%Y%m%d')
    hd={'host':HOST,'x-amz-date':ad,'x-amz-content-sha256':hashlib.sha256(b'').hexdigest()}
    signed=sorted(hd); ch=''.join('%s:%s\n'%(k,hd[k]) for k in signed)
    creq='\n'.join(['GET','/','',ch,';'.join(signed),hashlib.sha256(b'').hexdigest()])
    scope='%s/%s/s3/aws4_request'%(ds,REG)
    sts='\n'.join(['AWS4-HMAC-SHA256',ad,scope,hashlib.sha256(creq.encode()).hexdigest()])
    kD=_h(('AWS4'+SK).encode(),ds);kR=_h(kD,REG);kS=_h(kR,'s3');kK=_h(kS,'aws4_request')
    hd['Authorization']='AWS4-HMAC-SHA256 Credential=%s/%s, SignedHeaders=%s, Signature=%s'%(AK,scope,';'.join(signed),hmac.new(kK,sts.encode(),hashlib.sha256).hexdigest())
    r=urllib.request.Request('https://%s/'%HOST,headers=hd)
    try: t=urllib.request.urlopen(r,timeout=30,context=ssl.create_default_context()).read().decode()
    except urllib.error.HTTPError as e: return 'ERR %s %s'%(e.code,e.read().decode()[:200])
    import re
    return '\n'.join('%s\t%s'%(m.group(2),m.group(1)) for m in re.finditer(r'<Bucket><Name>(.*?)</Name><CreationDate>(.*?)</CreationDate></Bucket>',t))
