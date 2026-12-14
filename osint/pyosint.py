import urllib.request, urllib.parse, re, json, time, html, sys

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

TERMS = [
    "0xfc53bc0a0cb6ed39c2002de24d0aa9517c7a42c6",
    "0x03a4380f01136eb2640f90c17e1e319e02bbafbeef2e6e67dc48af53f9827e155b",
    "0x26fb61a864c758ae9fba027a96010480658385b9",
    "SP1ABZHX4VKG0BTQ8NTBJ591W7AK67C33KR76QD27",
    "SP1A27KFY4XERQCCRCARCYD1CC5N7M6688BSYADJ7",
    "SPTXMEW26M54HX1ZXF6VN7QKK4XES1038ERD40T5",
]

def get(url, data=None, headers=None, timeout=25):
    h = {"User-Agent": UA, "Accept": "text/html,application/json,*/*"}
    if headers: h.update(headers)
    req = urllib.request.Request(url, data=data, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except Exception as e:
        return None, "ERR:" + str(e)[:200]

def strip(t):
    t = re.sub(r"<[^>]+>", "", t)
    return html.unescape(t).strip()

def bing(term):
    u = "https://www.bing.com/search?q=" + urllib.parse.quote('"' + term + '"') + "&count=10"
    st, body = get(u)
    if st is None: return st, body
    if "There are no results" in body or "no results for" in body:
        return st, ["NO_RESULTS"]
    out = []
    for m in re.finditer(r'<li class="b_algo".*?</li>', body, re.S):
        blk = m.group(0)
        hm = re.search(r'<h2[^>]*>.*?</h2>', blk, re.S)
        title = strip(hm.group(0)) if hm else ""
        href = re.search(r'href="(https?://[^"]+)"', blk)
        out.append((title[:90], (href.group(1) if href else "")[:120]))
        if len(out) >= 6: break
    if not out:
        # maybe challenge
        return st, ["NO_PARSE len=%d" % len(body)]
    return st, out

def ddg(term):
    u = "https://lite.duckduckgo.com/lite/?q=" + urllib.parse.quote('"' + term + '"')
    st, body = get(u)
    if st is None: return st, body
    if "No results" in body: return st, ["NO_RESULTS"]
    out = []
    for m in re.finditer(r'<a[^>]+class="result-link"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', body, re.S):
        out.append((strip(m.group(2))[:90], m.group(1)[:120]))
        if len(out) >= 6: break
    if not out:
        out = ["NO_PARSE len=%d" % len(body)]
    return st, out

def searchcode(term):
    u = "https://searchcode.com/?q=" + urllib.parse.quote(term)
    st, body = get(u)
    if st is None: return st, body
    n = re.findall(r'(\d[\d,]*)\s*(?:results|Results)', body)
    return st, {"len": len(body), "count_hint": n[:3]}

def gistsearch(term):
    u = "https://gist.github.com/search?q=" + urllib.parse.quote('"' + term + '"')
    st, body = get(u)
    if st is None: return st, body
    n = re.findall(r'([\d,]+)\s+gist results', body) or re.findall(r'([\d,]+)\s+results', body)
    return st, {"len": len(body), "count_hint": n[:3], "login": ("Sign in" in body)}

def gh_commit(term):
    u = "https://api.github.com/search/commits?q=" + urllib.parse.quote(term) + "&per_page=5"
    st, body = get(u, headers={"Accept": "application/vnd.github+json"})
    if st is None: return st, body
    try:
        d = json.loads(body)
        if "items" not in d: return st, {"msg": d.get("message"), "total": d.get("total_count")}
        return st, {"total": d.get("total_count"), "items": [i["html_url"] for i in d["items"][:5]]}
    except Exception as e:
        return st, {"raw": body[:200]}

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "bing"
    for t in TERMS:
        fn = {"bing": bing, "ddg": ddg, "searchcode": searchcode, "gist": gistsearch, "ghc": gh_commit}[mode]
        st, res = fn(t)
        print("===", mode, t[:20], "status=", st)
        print(json.dumps(res, ensure_ascii=False)[:900])
        time.sleep(1.5)
