#!/bin/bash
echo "=== gh cli ==="
which gh 2>/dev/null && gh auth status 2>&1 | head -8
echo "=== psbdmp dns ==="
getent hosts psbdmp.ws || echo NX
curl -sS -m 15 -H 'accept: application/dns-json' 'https://cloudflare-dns.com/dns-query?name=psbdmp.ws&type=A' | head -c 300; echo
echo "=== ghhtml rerun ==="
cd /root/osint
python3 /root/osint/ghhtml.py > /root/osint/ghhtml.out 2>&1
echo "ghhtml rc=$? size=$(wc -c < /root/osint/ghhtml.out)"
head -40 /root/osint/ghhtml.out
echo "=== bing control ==="
python3 - <<'PY'
import urllib.request, urllib.parse, re, html
UA="Mozilla/5.0 (X11; Linux x86_64) Chrome/126.0 Safari/537.36"
def bing(q):
    u="https://www.bing.com/search?q="+urllib.parse.quote(q)+"&count=10"
    req=urllib.request.Request(u,headers={"User-Agent":UA,"Accept":"text/html"})
    try:
        b=urllib.request.urlopen(req,timeout=25).read().decode("utf-8","replace")
    except Exception as e:
        print("ERR",e); return
    if "There are no results" in b: print("NO_RESULTS",q); return
    out=[]
    for m in re.finditer(r'<li class="b_algo".*?</li>',b,re.S):
        blk=m.group(0); hm=re.search(r'<h2[^>]*>.*?</h2>',blk,re.S); hr=re.search(r'href="(https?://[^"]+)"',blk)
        if hm: out.append((re.sub('<[^>]+>','',hm.group(0))[:70], hr.group(1)[:90] if hr else ''))
        if len(out)>=5: break
    print("RES",q,"=>",out[:5])
for q in ['"SP1A27KFY4XERQCCRCARCYD1CC5N7M6688BSYADJ7"','"0x8888888199b2df864bf678259607d6d5ebb4e3ce"','site:pastebin.com "0xfc53bc0a"','site:gist.github.com "SP1A27KFY4XERQ"']:
    bing(q)
PY
