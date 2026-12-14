import json,urllib.request
BASE="http://127.0.0.1:9231"
pages=json.load(urllib.request.urlopen(BASE+"/json",timeout=10))
for p in pages:
    if p.get("type")=="page":
        print(p.get("id"), "|", p.get("url"))
