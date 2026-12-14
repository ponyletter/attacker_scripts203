import hashlib,hmac,datetime,urllib.request,urllib.error,ssl,urllib.parse,json
AK="AKIAWAF7IJFYZBSNDGNW"; SK="oDI7vj/qikmYgsHxKGvlsQz+7Rc+xpRxEiJ0fITA"
REG='ap-southeast-1'; HOST='secretsmanager.%s.amazonaws.com'%REG; SVC='secretsmanager'
def _h(k,m): return hmac.new(k,m.encode(),hashlib.sha256).digest()
def call(action,payload=None):
    body=json.dumps(payload or {})
    now=datetime.datetime.utcnow(); ad=now.strftime('%Y%m%dT%H%M%SZ'); ds=now.strftime('%Y%m%d')
    hd={'host':HOST,'x-amz-date':ad,'x-amz-target':'secretsmanager.%s'%action,'content-type':'application/x-amz-json-1.1','x-amz-content-sha256':hashlib.sha256(body.encode()).hexdigest()}
    signed=sorted(hd); ch=''.join('%s:%s\n'%(k,hd[k]) for k in signed)
    creq='\n'.join(['POST','/','',ch,';'.join(signed),hashlib.sha256(body.encode()).hexdigest()])
    scope='%s/%s/%s/aws4_request'%(ds,REG,SVC)
    sts='\n'.join(['AWS4-HMAC-SHA256',ad,scope,hashlib.sha256(creq.encode()).hexdigest()])
    kD=_h(('AWS4'+SK).encode(),ds);kR=_h(kD,REG);kS=_h(kR,SVC);kK=_h(kS,'aws4_request')
    hd['Authorization']='AWS4-HMAC-SHA256 Credential=%s/%s, SignedHeaders=%s, Signature=%s'%(AK,scope,';'.join(signed),hmac.new(kK,sts.encode(),hashlib.sha256).hexdigest())
    r=urllib.request.Request('https://%s/'%HOST,data=body.encode(),method='POST',headers=hd)
    try:
        return urllib.request.urlopen(r,timeout=30,context=ssl.create_default_context()).read().decode()
    except urllib.error.HTTPError as e:
        return 'HTTPERR %s %s'%(e.code,e.read().decode()[:300])
    except Exception as e: return 'ERR '+str(e)[:200]
print(call('ListSecrets',{}))
