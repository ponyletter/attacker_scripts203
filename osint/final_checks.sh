#!/bin/bash
mkdir -p /root/osint/fin && cd /root/osint/fin
UA='Mozilla/5.0 (X11; Linux x86_64) Chrome/126.0 Safari/537.36'
echo "== jing.js =="
for br in main master; do curl -sSL -m 25 -A "$UA" "https://raw.githubusercontent.com/Rapha-btc/jing-contracts-v3/$br/simulations/_yg-oracle-fee.js" -o jing_$br.js -w "$br code=%{http_code} size=%{size_download}\n"; done
grep -ainE "private|secret|mnemonic|SP1ABZHX|SPTXMEW|SP2G62Y|SP2EBZV|0x[0-9a-fA-F]{64}" jing_*.js 2>/dev/null | head -20
echo "== gist counts =="
python3 - <<'PY'
import urllib.request,urllib.parse,re,time
UA="Mozilla/5.0 (X11; Linux x86_64) Chrome/126.0 Safari/537.36"
terms=["0xfc53bc0a0cb6ed39c2002de24d0aa9517c7a42c6","0x03a4380f01136eb2640f90c17e1e319e02bbafbeef2e6e67dc48af53f9827e155b","0x26fb61a864c758ae9fba027a96010480658385b9","SP1ABZHX4VKG0BTQ8NTBJ591W7AK67C33KR76QD27","STXMEW26M54HX1ZXF6VN7QKK4XES1038ERD40T5","SP2G62YGCCMWS4PAN54ZYT2G9TCJRGBSKQ679M96Q","SP2EBZVFF99Q97GJXGTRT3Y0M7N6G7XJAKMNVGFK","SP3BZKCHK73FFAPVVRSZXMQAVV371ER8MMWD6M06T"]
for t in terms:
  u="https://gist.github.com/search?q="+urllib.parse.quote('"'+t+'"')
  try:
    b=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA}),timeout=25).read().decode("utf-8","replace")
    m=re.search(r'([\d,]+)\s+gist results',b); links=set(re.findall(r'href="/([A-Za-z0-9_.-]+/[0-9a-f]{20,})"',b))
    print(t[:24], "count=", m.group(1) if m else "?", "links=",len(links), sorted(links)[:3])
  except Exception as e: print(t[:24],"ERR",str(e)[:80])
  time.sleep(1)
PY
echo "== issue 69 =="
gh api repos/GraniteProtocol/core-v1/issues/69 --jq '{title:.title,body:(.body|tostring)[0:1200]}' 2>&1 | head -20
