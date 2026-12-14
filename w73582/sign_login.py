import base64,json,time,hashlib,subprocess
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.backends import default_backend
priv=serialization.load_pem_private_key(open('/root/w73582/own_ed25519.pem','rb').read(),None,backend=default_backend())
pub=priv.public_key().public_bytes(serialization.Encoding.Raw,serialization.PublicFormat.Raw)
ns=hashlib.sha256(pub).hexdigest()
party="loopdata73582::1220"+ns
msg="Loop Data is requesting permission to access Loop account "+str(int(time.time()*1000))
sig=priv.sign(msg.encode())
variants=[
 ("A_raw_derived", party, base64.b64encode(pub).decode(), base64.b64encode(sig).decode(), msg),
]
sig2=priv.sign(hashlib.sha256(msg.encode()).digest())
variants.append(("B_digest_derived", party, base64.b64encode(pub).decode(), base64.b64encode(sig2).decode(), msg))
party2="::1220"+ns
sig3=priv.sign(msg.encode())
variants.append(("C_nohint", party2, base64.b64encode(pub).decode(), base64.b64encode(sig3).decode(), msg))
for name,pid,pk,sg,m in variants:
    body=json.dumps({"party_id":pid,"public_key":pk,"email":"probe73582@example.invalid","signature":sg,"message":m})
    open('/root/w73582/payload.json','w').write(body)
    out=subprocess.run(['curl','-s','-k','-m','20','--resolve','data.looptech.io:443:135.181.201.116',
        '-D','/root/w73582/hdr.txt','-o','/root/w73582/resp.txt','-w','%{http_code}',
        '-X','POST','-H','Content-Type: application/json','--data-binary','@/root/w73582/payload.json',
        'https://data.looptech.io/api/auth/login'],capture_output=True,text=True)
    print("===",name,"code",out.stdout)
    try:
        hdr=open('/root/w73582/hdr.txt').read()
        for line in hdr.splitlines():
            if line.lower().startswith(('set-cookie','content-type','via','server')): print("   ",line[:200])
    except Exception as e: print(e)
    try: print("   body:",open('/root/w73582/resp.txt').read()[:300])
    except Exception as e: print(e)
    time.sleep(1)
