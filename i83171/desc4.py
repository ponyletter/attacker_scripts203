import hashlib,hmac,datetime,urllib.request,urllib.error,ssl,json
AK="AKIAWAF7IJFYZBSNDGNW"; SK="oDI7vj/qikmYgsHxKGvlsQz+7Rc+xpRxEiJ0fITA"
def h(k,m): return hmac.new(k,m.encode(),hashlib.sha256).digest()
def call(action,service,region,target,body=b'{}',path='/',ct='application/x-amz-json-1.1'):
    host='%s.%s.amazonaws.com'%(service,region)
    now=datetime.datetime.utcnow(); ad=now.strftime('%Y%m%dT%H%M%SZ'); ds=now.strftime('%Y%m%d')
    hd={'host':host,'x-amz-date':ad,'content-type':ct,'x-amz-target':target}
    signed=sorted(hd); ch=''.join('%s:%s\n'%(k,hd[k]) for k in signed); sh=';'.join(signed)
    ph=hashlib.sha256(body).hexdigest(); creq='\n'.join(['POST',path,'',ch,sh,ph])
    scope='%s/%s/%s/aws4_request'%(ds,region,service)
    sts='\n'.join(['AWS4-HMAC-SHA256',ad,scope,hashlib.sha256(creq.encode()).hexdigest()])
    kD=h(('AWS4'+SK).encode(),ds);kR=h(kD,region);kS=h(kR,service);kK=h(kS,'aws4_request')
    sig=hmac.new(kK,sts.encode(),hashlib.sha256).hexdigest()
    hd['Authorization']='AWS4-HMAC-SHA256 Credential=%s/%s, SignedHeaders=%s, Signature=%s'%(AK,scope,sh,sig)
    r=urllib.request.Request('https://%s%s'%(host,path),data=body,method='POST',headers=hd)
    try: x=urllib.request.urlopen(r,timeout=40,context=ssl.create_default_context()); return x.status,x.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code,e.read().decode('utf-8','replace')
    except Exception as e: return 0,'ERR '+str(e)[:200]
REG='ap-southeast-1'
sc,t=call('DescribeRepositories','ecr',REG,'AmazonEC2ContainerRegistry_V20150921.DescribeRepositories')
print('ECR',sc)
if sc==200:
    d=json.loads(t)
    for r in d.get('repositories',[]):
        print('REPO',r.get('repositoryName'),'uri=',r.get('repositoryUri'))
    print('more',d.get('nextToken'))
else: print(t[:300])
sc,t=call('ListClusters','ecs',REG,'AmazonEC2ContainerServiceV20141113.ListClusters')
print('ECS',sc,t[:200])
sc,t=call('ListClusters','eks',REG,'','{}','/clusters','application/json')
print('EKS',sc,t[:200])
