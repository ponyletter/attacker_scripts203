#!/usr/bin/env python3
import hashlib,hmac,datetime,urllib.request,urllib.error,ssl,json,base64,sys
AK="AKIAWAF7IJFYZBSNDGNW"; SK="oDI7vj/qikmYgsHxKGvlsQz+7Rc+xpRxEiJ0fITA"
REG="ap-southeast-1"
ctx=ssl.create_default_context()
def _h(k,m): return hmac.new(k,m.encode(),hashlib.sha256).digest()
def call(action,service,target,body=b'{}',path='/',ct='application/x-amz-json-1.1'):
    host='%s.%s.amazonaws.com'%(service,REG)
    now=datetime.datetime.utcnow(); ad=now.strftime('%Y%m%dT%H%M%SZ'); ds=now.strftime('%Y%m%d')
    hd={'host':host,'x-amz-date':ad,'content-type':ct,'x-amz-target':target}
    signed=sorted(hd); ch=''.join('%s:%s\n'%(k,hd[k]) for k in signed); sh=';'.join(signed)
    ph=hashlib.sha256(body).hexdigest(); creq='\n'.join(['POST',path,'',ch,sh,ph])
    scope='%s/%s/%s/aws4_request'%(ds,REG,service)
    sts='\n'.join(['AWS4-HMAC-SHA256',ad,scope,hashlib.sha256(creq.encode()).hexdigest()])
    kD=_h(('AWS4'+SK).encode(),ds);kR=_h(kD,REG);kS=_h(kR,service);kK=_h(kS,'aws4_request')
    sig=hmac.new(kK,sts.encode(),hashlib.sha256).hexdigest()
    hd['Authorization']='AWS4-HMAC-SHA256 Credential=%s/%s, SignedHeaders=%s, Signature=%s'%(AK,scope,sh,sig)
    r=urllib.request.Request('https://%s%s'%(host,path),data=body,method='POST',headers=hd)
    try:
        x=urllib.request.urlopen(r,timeout=45,context=ctx); return x.status,x.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code,e.read().decode('utf-8','replace')
    except Exception as e: return 0,'ERR '+str(e)[:200]
class NoRedir(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a,**k): return None
def reg_get(host,path,auth,accept=None,follow=False):
    hd={'Authorization':'Basic '+auth}
    if accept: hd['Accept']=accept
    r=urllib.request.Request('https://%s%s'%(host,path),headers=hd)
    op=urllib.request.build_opener(NoRedir)
    try:
        x=op.open(r,timeout=60); return x.status,x.read()
    except urllib.error.HTTPError as e:
        if follow and e.code in (301,302,303,307,308):
            loc=e.headers.get('Location')
            if loc:
                try:
                    y=urllib.request.urlopen(urllib.request.Request(loc),timeout=60,context=ctx); return y.status,y.read()
                except Exception as e2: return 0,('ERRredir '+str(e2)[:150]).encode()
        return e.code,e.read()
    except Exception as e: return 0,('ERR '+str(e)).encode()
def main():
    mode=sys.argv[1] if len(sys.argv)>1 else 'list'
    repos=['smartloyalty/loyalty-be','smartloyalty/loyalty-be-mobile','smartloyalty/loyalty-scheduler','smartloyalty/loyalty-consumer','smartloyalty/loyalty-bundler','smartloyalty/grpc-gateway']
    if mode=='list':
        for repo in repos:
            body=json.dumps({'repositoryName':repo,'maxResults':20}).encode()
            sc,t=call('ListImages','ecr','AmazonEC2ContainerRegistry_V20150921.ListImages',body)
            if sc!=200: print(repo,'LIST',sc,t[:150]); continue
            ids=json.loads(t).get('imageIds',[])
            # describe details
            body2=json.dumps({'repositoryName':repo,'imageIds':ids[:20]}).encode()
            sc2,t2=call('DescribeImages','ecr','AmazonEC2ContainerRegistry_V20150921.DescribeImages',body2)
            print('==',repo,'n=',len(ids),'desc',sc2)
            if sc2==200:
                for d in json.loads(t2).get('imageDetails',[]):
                    print(' tag=',d.get('imageTags'),'pushed=',d.get('imagePushedAt'),'size=',d.get('imageSizeInBytes'),'digest=',d.get('imageDigest','')[:25])
            else: print(t2[:200])
        sc,t=call('GetAuthorizationToken','ecr','AmazonEC2ContainerRegistry_V20150921.GetAuthorizationToken',b'{}')
        print('AUTH',sc,t[:120])
    elif mode=='cfg':
        repo=sys.argv[2]; tag=sys.argv[3]
        sc,t=call('GetAuthorizationToken','ecr','AmazonEC2ContainerRegistry_V20150921.GetAuthorizationToken',b'{}')
        if sc!=200: print('AUTHFAIL',sc,t[:200]); return
        tok=json.loads(t)['authorizationData'][0]
        host=tok['proxyEndpoint'].replace('https://','')
        auth=base64.b64decode(tok['authorizationToken']).decode()  # AWS:pass
        acc=base64.b64encode(auth.encode()).decode()
        
        acc=base64.b64encode((auth).encode()).decode()
        man_accept='application/vnd.docker.distribution.manifest.v2+json,application/vnd.oci.image.manifest.v1+json,application/vnd.docker.distribution.manifest.list.v2+json,application/vnd.oci.image.index.v1+json'
        sc,m=reg_get(host,'/v2/%s/manifests/%s'%(repo,tag),acc,man_accept)
        print('MAN',sc)
        if sc!=200: print(m[:200]); return
        mj=json.loads(m)
        if 'manifests' in mj:
            dig=mj['manifests'][0]['digest']
            sc,m=reg_get(host,'/v2/%s/manifests/%s'%(repo,dig),acc,man_accept,follow=True); mj=json.loads(m)
        cfgd=mj['config']['digest']
        sc,cb=reg_get(host,'/v2/%s/blobs/%s'%(repo,cfgd),acc,follow=True)
        print('CFG',sc,'len',len(cb))
        if sc==200:
            cfg=json.loads(cb)
            open('/root/i83553/cfg_%s_%s.json'%(repo.replace('/','_'),tag.replace(':','_')),'w').write(json.dumps(cfg,indent=1))
            c=cfg.get('config',{})
            print('created',cfg.get('created'))
            print('Env:')
            for e in c.get('Env',[]):
                if e.startswith('PATH='): continue
                print('  ',e[:400])
            print('Cmd',c.get('Cmd'),'Entrypoint',c.get('Entrypoint'))
            print('Labels',json.dumps(c.get('Labels',{}))[:500])
            hist=cfg.get('history',[])
            print('HIST n=',len(hist))
            for h in hist[:6]:
                print('  ',h.get('created_by','')[:300])
if __name__=='__main__': main()
