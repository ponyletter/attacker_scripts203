import urllib.request, urllib.parse, json, time, sys

UA = "Mozilla/5.0 (X11; Linux x86_64) Chrome/126.0 Safari/537.36"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/vnd.github+json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except Exception as e:
        return None, "ERR:" + str(e)[:160]

QS = [
    '"SP1A27KFY4XERQCCRCARCYD1CC5N7M6688BSYADJ7"',
    '"0xfc53bc0a0cb6ed39c2002de24d0aa9517c7a42c6"',
    '"0x03a4380f01136eb2640f90c17e1e319e02bbafbeef2e6e67dc48af53f9827e155b"',
    '"granite.world" "private key"',
    '"granite.world" mnemonic',
    '"zestprotocol" mnemonic',
    '"sbtc" "private key" granite',
    '"SP3BZKCHK73FFAPVVRSZXMQAVV371ER8MMWD6M06T"',
]
for q in QS:
    u = "https://api.github.com/search/issues?q=" + urllib.parse.quote(q) + "&per_page=5"
    st, body = get(u)
    print("===", q, "status", st)
    try:
        d = json.loads(body)
        print("total", d.get("total_count"), "items", [i["html_url"] for i in d.get("items", [])][:5], "msg", d.get("message"))
    except Exception:
        print(body[:200])
    time.sleep(2)
