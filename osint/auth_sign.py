import requests, json, base64, time, hashlib
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.backends import default_backend
requests.packages.urllib3.disable_warnings()
B="https://mpc.surge.dev"
s=requests.Session()
def b64u(b): return base64.urlsafe_b64encode(b).rstrip(b'=').decode()
def b64u_dec(x): return base64.urlsafe_b64decode(x+'='*(-len(x)%4))
RP="wallet.surge.dev"; ORIGIN="https://wallet.surge.dev"
d=json.load(open("forge_cred_admin.json"))
cred_id=d["cred_id"]; priv=serialization.load_pem_private_key(d["priv_pem"].encode(),None,default_backend())

# 0) confirm our cred now attached to admin
r=s.get(B+"/auth-0/issue_authentication_challenge?user-id=admin",timeout=20)
ch=r.json(); print("our cred present in admin credential_ids:", cred_id in ch["credential_ids"], "count",len(ch["credential_ids"]))
sid=ch["server_id"]; chal=ch["challenge"]

MESSAGE="deadbeef"  # hex, no 0x
setup={"sl-mpc-setup":{"sign":{"n":3,"t":2,"message":MESSAGE}},
       "nonces":{sid:chal},
       "time":time.strftime("%Y-%m-%dT%H:%M:%S.000Z",time.gmtime()),
       "timeout":30}
setup_string=json.dumps(setup,separators=(',',':'))
challenge=hashlib.sha256(setup_string.encode()).digest()
clientData=json.dumps({"type":"webauthn.get","challenge":b64u(challenge),"origin":ORIGIN,"crossOrigin":False},separators=(',',':')).encode()
authData=hashlib.sha256(RP.encode()).digest()+bytes([0x05])+(0).to_bytes(4,'big')  # UP+UV
signature=priv.sign(authData+hashlib.sha256(clientData).digest(),ec.ECDSA(hashes.SHA256()))
assertion={"authenticatorAttachment":"platform","id":cred_id,"rawId":cred_id,
  "response":{"authenticatorData":b64u(authData),"clientDataJSON":b64u(clientData),
              "signature":b64u(signature),"userHandle":b64u(b"admin")},"type":"public-key"}
body={"setup_string":setup_string,"setup":setup,"assertion":json.dumps(assertion),
      "challenge":b64u(challenge),"origin":ORIGIN,"rp_id":RP,"credential_id":cred_id,"sign_count":0}
r=s.post(B+"/auth-0/verify_authentication",json=body,timeout=30)
print("verify_authentication auth-0 ->",r.status_code)
print(r.text[:400])
tok=r.json().get("token") if r.headers.get('content-type','').startswith('application/json') else None
if tok:
    h,p,_=tok.split('.')
    print("TOKEN PAYLOAD:", json.loads(b64u_dec(p)))
    open("sign_token.txt","w").write(tok)
