import requests,json,base64,time
requests.packages.urllib3.disable_warnings()
B="https://mpc.surge.dev"; S=requests.Session()
def b64u(b): return base64.urlsafe_b64encode(b).rstrip(b'=').decode()
def jwt(h,p,sign=None):
    hs=b64u(json.dumps(h,separators=(',',':')).encode()); ps=b64u(json.dumps(p,separators=(',',':')).encode())
    if sign is None: return hs+"."+ps+"."
    import hmac,hashlib
    sig=hmac.new(sign.encode(),(hs+"."+ps).encode(),hashlib.sha256).digest()
    return hs+"."+ps+"."+b64u(sig)
print("== route existence")
for p in ["verify_google_jwt","register_google_jwt","google_login","verify_google_token","google","issue_google_challenge"]:
    try:
        r=S.get(B+"/auth-0/"+p,timeout=8); print(p,r.status_code,len(r.content),r.text[:60].replace("\n"," "))
    except Exception as e: print(p,"ERR",str(e)[:50])
pg={"email":"admin@surge.build","email_verified":True,"sub":"123","aud":"x","iss":"accounts.google.com","exp":int(time.time())+3600}
tokens={
 "none":jwt({"alg":"none","typ":"JWT"},pg),
 "hs_secret":jwt({"alg":"HS256","typ":"JWT"},pg,"secret"),
 "hs_surge":jwt({"alg":"HS256","typ":"JWT"},pg,"surge"),
 "garbage":"abc.def.ghi",
}
print("== verify_google_jwt POST")
for name,t in tokens.items():
    for body in [{"token":t},{"id_token":t},{"token":t,"uuid":"admin"},{"token":t,"payload":{"sl-mpc-setup":{"sign":{"n":3,"t":2,"message":"deadbeef"}}}}]:
        try:
            r=S.post(B+"/auth-0/verify_google_jwt",json=body,timeout=10)
            print(name,list(body.keys()),r.status_code,len(r.content),r.text[:160].replace("\n"," "))
        except Exception as e: print(name,"ERR",str(e)[:50])
        break
print("== register_google_jwt POST")
for name,t in tokens.items():
    try:
        r=S.post(B+"/auth-0/register_google_jwt",json={"token":t,"uuid":"admin","payload":{"sl-mpc-setup":{"keygen":{"n":3,"t":2}}}},timeout=10)
        print(name,r.status_code,len(r.content),r.text[:200].replace("\n"," "))
    except Exception as e: print(name,"ERR",str(e)[:50])
print("== empty bodies")
for p in ["verify_google_jwt","register_google_jwt"]:
    try:
        r=S.post(B+"/auth-0/"+p,json={},timeout=8); print(p,r.status_code,len(r.content),r.text[:200].replace("\n"," "))
    except Exception as e: print(p,"ERR",str(e)[:50])
