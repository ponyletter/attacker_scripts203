import urllib.request, urllib.parse, re, json, time

UA = "Mozilla/5.0 (X11; Linux x86_64) Chrome/126.0 Safari/537.36"

def get(url, timeout=45, headers=None):
    h = {"User-Agent": UA, "Accept": "text/html,application/json,*/*"}
    if headers: h.update(headers)
    req = urllib.request.Request(url, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except Exception as e:
        return None, "ERR:" + str(e)[:160]

def cdx(url, extra=""):
    u = ("https://web.archive.org/cdx/search/cdx?url=" + urllib.parse.quote(url, safe="")
         + "&matchType=prefix&output=json&collapse=urlkey&fl=original,timestamp,statuscode&limit=500" + extra)
    st, body = get(u)
    if st is None:
        print("CDX", url, body); return
    try:
        d = json.loads(body)
    except Exception:
        print("CDX", url, "raw", body[:150]); return
    print("CDX", url, "rows=", max(0, len(d) - 1))
    for row in (d[1:] if d else []):
        print("   ", row)

def cc(prefix):
    st, body = get("https://index.commoncrawl.org/collinfo.json", timeout=30)
    try:
        idxs = json.loads(body)
        idx = idxs[0]["id"]
    except Exception as e:
        print("CC collinfo ERR", body[:120]); return
    u = "https://index.commoncrawl.org/%s-index?url=%s*&output=json&limit=50" % (idx, urllib.parse.quote(prefix, safe=""))
    st, body = get(u)
    print("CC", idx, prefix, "status", st, "len", len(body))
    lines = [l for l in body.splitlines() if l.strip()]
    for l in lines[:15]:
        try:
            j = json.loads(l)
            print("   ", j.get("url", "")[:130], j.get("status"), j.get("timestamp"))
        except Exception:
            print("   raw", l[:130])

def gh_issue(url):
    st, body = get(url, headers={"Accept": "application/vnd.github+json"})
    print("== ", url, "status", st)
    try:
        d = json.loads(body)
        print(" title:", d.get("title"))
        print(" state:", d.get("state"), "body_len:", len(d.get("body") or ""))
        print(" body:", (d.get("body") or "")[:1500].replace("\n", " "))
    except Exception:
        print(body[:300])

if __name__ == "__main__":
    import sys
    m = sys.argv[1]
    if m == "cdx2":
        for p in ["raw.githubusercontent.com/Zest-Protocol/", "raw.githubusercontent.com/BitflowFinance/",
                  "github.com/Zest-Protocol/", "github.com/BitflowFinance/"]:
            cdx(p); time.sleep(1)
        cdx("github.com/GraniteProtocol/core-v1/blob/", "&filter=original:.*(settings|env|secret|Mainnet).*")
        cdx("github.com/GraniteProtocol/config/blob/", "&filter=original:.*(settings|env|secret|Mainnet).*")
        cdx("raw.githubusercontent.com/GraniteProtocol/core-v1/", "&filter=original:.*(settings|env|secret|Mainnet).*")
    elif m == "cc":
        for p in ["raw.githubusercontent.com/GraniteProtocol/", "raw.githubusercontent.com/Zest-Protocol/",
                  "raw.githubusercontent.com/BitflowFinance/"]:
            cc(p); time.sleep(1)
    elif m == "issues":
        for u in [
            "https://api.github.com/repos/aibtcdev/agent-news/issues/383",
            "https://api.github.com/repos/aibtcdev/skills/pulls/346",
            "https://api.github.com/repos/aibtcdev/skills/pulls/339",
            "https://api.github.com/repos/GraniteProtocol/core-v1/issues/69",
        ]:
            gh_issue(u); time.sleep(1)
