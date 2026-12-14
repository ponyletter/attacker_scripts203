import hashlib,hmac,datetime,urllib.request,urllib.error,ssl,xml.etree.ElementTree as ET,re
AK="AKIAWAF7IJFYZBSNDGNW"; SK="oDI7vj/qikmYgsHxKGvlsQz+7Rc+xpRxEiJ0fITA"
def h(k,m): return hmac.new(k,m.encode(),hashlib.sha256).digest()
def call(action,host,version,service,region,extra=''):
    body=('Action=%s&Version=%s%s'%(action,version,extra)).encode()
    now=datetime.datetime.utcnow(); ad=now.strftime('%Y%m%dT%H%M%SZ'); ds=now.strftime('%Y%m%d')
    hd={'host':host,'x-amz-date':ad,'content-type':'application/x-www-form-urlencoded; charset=utf-8'}
    signed=sorted(hd); ch=''.join('%s:%s\n'%(k,hd[k]) for k in signed); sh=';'.join(signed)
    ph=hashlib.sha256(body).hexdigest(); creq='\n'.join(['POST','/','',ch,sh,ph])
    scope='%s/%s/%s/aws4_request'%(ds,region,service)
    sts='\n'.join(['AWS4-HMAC-SHA256',ad,scope,hashlib.sha256(creq.encode()).hexdigest()])
    kD=h(('AWS4'+SK).encode(),ds);kR=h(kD,region);kS=h(kR,service);kK=h(kS,'aws4_request')
    sig=hmac.new(kK,sts.encode(),hashlib.sha256).hexdigest()
    hd['Authorization']='AWS4-HMAC-SHA256 Credential=%s/%s, SignedHeaders=%s, Signature=%s'%(AK,scope,sh,sig)
    r=urllib.request.Request('https://%s/'%host,data=body,method='POST',headers=hd)
    try: x=urllib.request.urlopen(r,timeout=30,context=ssl.create_default_context()); return x.status,x.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code,e.read().decode('utf-8','replace')
    except Exception as e: return 0,'ERR '+str(e)[:160]
regs=['ap-southeast-1','ap-southeast-2']
for reg in regs:
    for act,svc,host,ver in [('DescribeDBInstances','rds','rds.%s.amazonaws.com'%reg,'2014-10-31'),('DescribeDBClusters','rds','rds.%s.amazonaws.com'%reg,'2014-10-31'),('DescribeCacheClusters','elasticache','elasticache.%s.amazonaws.com'%reg,'2015-02-02')]:
        sc,t=call(act,host,ver,svc,reg)
        names=re.findall(r'<DBInstanceIdentifier>([^<]+)</DBInstanceIdentifier>|<DBClusterIdentifier>([^<]+)</DBClusterIdentifier>|<CacheClusterId>([^<]+)</CacheClusterId>',t)
        flat=[x for tup in names for x in tup if x]
        print(reg,act,sc,flat if sc==200 else t[:160].replace('\n',' '))
