exec(open('/root/i83171/desc4.py').read().split("REG='ap-southeast-1'")[0])
import json
REG='ap-southeast-1'
for repo in ['smartloyalty/loyalty-be','smartloyalty/loyalty-bundler','smartloyalty/grpc-gateway','smartloyalty/loyalty-consumer','smartloyalty/loyalty-scheduler','smartloyalty/loyalty-be-mobile']:
    body=json.dumps({'repositoryName':repo,'maxResults':8}).encode()
    sc,t=call('ListImages','ecr',REG,'AmazonEC2ContainerRegistry_V20150921.ListImages',body)
    if sc==200:
        d=json.loads(t)
        tags=[]
        for i in d.get('imageIds',[]): tags.append(i.get('imageTag') or i.get('imageDigest','')[:20])
        print(repo,'n=',len(tags),tags[:8])
    else: print(repo,sc,t[:120])
