import ssl, urllib.request, urllib.error, json, sys, concurrent.futures
ctx = ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE

def req(url, method="GET", headers=None, data=None, timeout=12, follow=False):
    h={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64)","Accept":"*/*"}
    if headers: h.update(headers)
    r=urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        resp=urllib.request.urlopen(r, timeout=timeout, context=ctx)
        body=resp.read(4000)
        return {"url":url,"method":method,"code":resp.status,"size":len(body),
                "loc":resp.headers.get("Location",""),"server":resp.headers.get("Server",""),
                "ct":resp.headers.get("Content-Type",""),"body":body[:300].decode("utf-8","replace")}
    except urllib.error.HTTPError as e:
        try: body=e.read(4000)
        except: body=b""
        return {"url":url,"method":method,"code":e.code,"size":len(body),
                "loc":e.headers.get("Location",""),"server":e.headers.get("Server",""),
                "ct":e.headers.get("Content-Type",""),"body":body[:300].decode("utf-8","replace")}
    except Exception as e:
        return {"url":url,"method":method,"code":"ERR","size":0,"loc":"","server":type(e).__name__,"ct":"","body":str(e)[:120]}

def vhost_scan(hosts):
    alb="https://alb-skmxa26f8po50m4ifg.cn-hangzhou.alb.aliyuncs.com"
    out=[]
    def go(h):
        r=req(alb+"/", headers={"Host":h}, timeout=12)
        return {"host":h, **{k:r[k] for k in ("code","size","loc","server","ct")}, "body":r["body"][:120]}
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        for x in ex.map(go, hosts): out.append(x)
    return out

def path_scan(base, paths, method="GET"):
    out=[]
    def go(p):
        r=req(base+p, method=method, timeout=12)
        return {"path":p, **{k:r[k] for k in ("code","size","loc","server","ct")}, "body":r["body"][:120]}
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        for x in ex.map(go, paths): out.append(x)
    return out

if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="vhost":
        hosts=json.load(open("hosts.json"))
        print(json.dumps(vhost_scan(hosts),ensure_ascii=False,indent=1))
    elif mode=="path":
        paths=json.load(open(sys.argv[2]))
        base=sys.argv[3] if len(sys.argv)>3 else "https://test.apifox.com"
        m=sys.argv[4] if len(sys.argv)>4 else "GET"
        print(json.dumps(path_scan(base,paths,m),ensure_ascii=False,indent=1))
