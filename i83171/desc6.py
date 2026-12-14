import hashlib,hmac,datetime,urllib.request,urllib.error,ssl,json
AK="AKIAWAF7IJFYZBSNDGNW"; SK="oDI7vj/qikmYgsHxKGvlsQz+7Rc+xpRxEiJ0fITA"
def h(k,m): return hmac.new(k,m.encode(),hashlib.sha256).digest()
def greq(service,region,path,body=b''):
    host='%s.%s.amazonaws.com'%(service,region)
    now=datetime.datetime.utcnow(); ad=now.strftime('%Y%m%dT%H%M%SZ'); ds=now.strftime('%Y%m%d')
    hd={'host':host,'x-amz-date':ad}
    signed=sorted(hd); ch=''.join('%s:%s\n'%(k,hd[k]) for k in signed); sh=';'.join(signed)
    ph=hashlib.sha256(body).hexdigest(); creq='\n'.join(['GET',path,'',ch,sh,ph])
    scope='%s/%s/%s/aws4_request'%(ds,region,service)
    sts='\n'.join(['AWS4-HMAC-SHA256',ad,scope,hashlib.sha256(creq.encode()).hexdigest()])
    kD=h(('AWS4'+SK).encode(),ds);kR=h(kD,region);kS=h(kR,service);kK=h(kS,'aws4_request')
    sig=hmac.new(kK,sts.encode(),hashlib.sha256).hexdigest()
    hd['Authorization']='AWS4-HMAC-SHA256 Credential=%s/%s, SignedHeaders=%s, Signature=%s'%(AK,scope,sh,sig)
    r=urllib.request.Request('https://%s%s'%(host,path),method='GET',headers=hd)
    try: x=urllib.request.urlopen(r,timeout=30,context=ssl.create_default_context()); return x.status,x.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code,e.read().decode('utf-8','replace')[:300]
    except Exception as e: return 0,str(e)[:200]
print('EKS',greq('eks','ap-southeast-1','/clusters'))
print('ECS-AZ',greq('ecs','ap-southeast-1','/clusters'))
