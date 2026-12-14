import urllib.request, urllib.parse, re, html, json, time

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

def get(url, timeout=30, headers=None):
    h = {"User-Agent": UA, "Accept": "text/html,application/json,*/*"}
    if headers: h.update(headers)
    req = urllib.request.Request(url, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except Exception as e:
        return None, "ERR:" + str(e)[:160]

def strip(t):
    return html.unescape(re.sub(r"<[^>]+>", " ", t))

# ---------- 1. all gist hits for Zest deployer ----------
def gist_all(term, pages=3):
    found = {}
    for p in range(1, pages + 1):
        u = "https://gist.github.com/search?q=" + urllib.parse.quote('"' + term + '"') + "&p=%d" % p
        st, body = get(u)
        if st is None:
            print("gist page", p, body); continue
        links = re.findall(r'href="/([A-Za-z0-9_.-]+)/([0-9a-f]{20,})"', body)
        for user, gid in links:
            found[gid] = user
        m = re.search(r'([\d,]+)\s+gist results', body)
        if p == 1: print("gist total hint:", m.group(1) if m else "?")
        time.sleep(0.5)
    print("gist ids:", len(found))
    return found

SECRET_PATTERNS = [
    (r"\b[0-9a-fA-F]{64}\b", "hex64"),
    (r"(?i)(private[_ -]?key|secret[_ -]?key|mnemonic|seed[_ -]?phrase|API[_-]?KEY|password)\s*[:=]\s*['\"]?[^\s'\"<>]{8,}", "assign"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "pem"),
    (r"(?i)(wagon pulse winner raise busy tooth)", "zestmnemonic"),
]

def scan_gists(users):
    for gid, user in users.items():
        st, body = get("https://gist.github.com/%s/%s" % (user, gid))
        if st is None:
            print("GIST", user, gid, "page", body); continue
        # raw files
        raws = sorted(set(re.findall(r'https://gist\.githubusercontent\.com/[^"\\]+/raw/[^"\\]+', body)))
        text = strip(body)
        names = re.findall(r'<strong[^>]*>([^<]+)</strong>', body)[:6]
        hits = []
        for pat, name in SECRET_PATTERNS:
            for m in re.finditer(pat, text):
                s = m.group(0)
                hits.append((name, s[:100]))
        realhits = [h for h in hits if h[0] != "hex64" or not re.fullmatch(r"[0-9a-fA-F]{64}", h[1])]
        print("GIST", user, gid, "raws=%d" % len(raws), "files=", names[:4], "sec_hits=", json.dumps(hits[:6], ensure_ascii=False)[:400])
        # raw content check
        for r in raws[:4]:
            st2, b2 = get(r)
            if st2 == 200:
                for pat, name in SECRET_PATTERNS:
                    for m in re.finditer(pat, b2):
                        if name == "hex64": continue
                        print("   RAWHIT", name, m.group(0)[:120], r[:100])
        time.sleep(0.4)

# ---------- 2. wayback cdx ----------
def cdx(prefix):
    u = ("https://web.archive.org/cdx/search/cdx?url=" + urllib.parse.quote(prefix, safe="")
         + "&matchType=prefix&output=json&collapse=urlkey&fl=original,timestamp,statuscode&limit=200")
    st, body = get(u, timeout=40)
    if st is None:
        print("CDX", prefix, body); return
    try:
        d = json.loads(body)
    except Exception:
        print("CDX", prefix, "raw", body[:200]); return
    print("CDX", prefix, "rows=", len(d) - 1 if d else 0)
    for row in (d[1:20] if d else []):
        print("   ", row)

# ---------- 3. bing site queries ----------
def bingq(q):
    u = "https://www.bing.com/search?q=" + urllib.parse.quote(q) + "&count=10"
    st, body = get(u)
    if st is None:
        print("BING", q, body); return
    if "There are no results" in body:
        print("BING", q, "=> NO_RESULTS"); return
    res = []
    for m in re.finditer(r'<li class="b_algo".*?</li>', body, re.S):
        blk = m.group(0)
        hm = re.search(r'<h2[^>]*>.*?</h2>', blk, re.S)
        href = re.search(r'href="(https?://[^"]+)"', blk)
        if hm: res.append((strip(hm.group(0))[:80], href.group(1)[:90] if href else ""))
        if len(res) >= 6: break
    print("BING", q, "=>", json.dumps(res, ensure_ascii=False)[:700])

if __name__ == "__main__":
    mode = __import__("sys").argv[1]
    if mode == "gists":
        u = gist_all("SP1A27KFY4XERQCCRCARCYD1CC5N7M6688BSYADJ7", 3)
        scan_gists(u)
    elif mode == "cdx":
        for p in ["raw.githubusercontent.com/GraniteProtocol/", "raw.githubusercontent.com/Zest-Protocol/",
                  "raw.githubusercontent.com/BitflowFinance/", "github.com/GraniteProtocol/",
                  "github.com/Zest-Protocol/"]:
            cdx(p); time.sleep(0.5)
    elif mode == "bing":
        qs = [
            'site:pastebin.com "granite.world"',
            'site:pastebin.com "zestprotocol"',
            'site:gist.github.com "SP1A27KFY4XERQCCRCARCYD1CC5N7M6688BSYADJ7"',
            'site:rentry.co ("granite.world" OR "zestprotocol")',
            '"wagon pulse winner raise busy tooth"',
            '"granite.world" mnemonic',
            '"zestprotocol" private key',
            '"granite.world" "private key"',
        ]
        for q in qs:
            bingq(q); time.sleep(1.5)
    elif mode == "sgmore":
        pass
