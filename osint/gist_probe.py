import urllib.request, urllib.parse, re, html, json

UA = "Mozilla/5.0 (X11; Linux x86_64) Chrome/126.0 Safari/537.36"

def get(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,application/json,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except Exception as e:
        return None, "ERR:" + str(e)[:200]

term = "SP1A27KFY4XERQCCRCARCYD1CC5N7M6688BSYADJ7"
u = "https://gist.github.com/search?q=" + urllib.parse.quote(term)
st, body = get(u)
print("status", st, "len", len(body))
open("/root/osint/gist_zest.html", "w").write(body)
# find gist links (various formats)
links = re.findall(r'href="(/[A-Za-z0-9_-]+/[0-9a-f]{20,})"', body)
print("links", len(links), sorted(set(links))[:40])
# descriptions / snippets around matches
for m in re.finditer(r'<div class="f4[^"]*"[^>]*>(.*?)</div>', body, re.S):
    print("T:", re.sub(r"<[^>]+>", "", m.group(1))[:100])
# titles
for m in re.finditer(r'<a[^>]+class="[^"]*link-overlay[^"]*"[^>]+href="([^"]+)"', body):
    print("L:", m.group(1))
# dump all /gist-ish
allh = sorted(set(re.findall(r'href="([^"]*gist[^"]*)"', body)))
print("ALLH:", allh[:40])
# raw snippets of address occurrences
idx = [m.start() for m in re.finditer("SP1A27KFY", body)]
print("occurrences", len(idx))
for i in idx[:6]:
    print("...", re.sub(r"<[^>]+>", " ", body[max(0,i-200):i+200])[:300].replace("\n", " "))
