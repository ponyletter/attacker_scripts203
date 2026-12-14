import urllib.request, urllib.parse, json, sys, time
names = sys.argv[1:]
base = "https://api.eu.apidog.com/api/v1/users?account="
for u in names:
    url = base + urllib.parse.quote(u, safe='')
    try:
        req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read().decode('utf-8','replace'); code = r.status
    except urllib.error.HTTPError as e:
        body = e.read().decode('utf-8','replace'); code = e.code
    except Exception as e:
        body = 'ERR:'+str(e); code = -1
    print(f"{u}\t{code}\t{body}")
    time.sleep(0.15)
