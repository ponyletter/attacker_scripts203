import json, os, sys, time, urllib.request, urllib.error, ssl

KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI1ZmFhMjYyMS1hMjUzLTQ1YTUtOTRjMy0wMDk4YzRlNGE4NzkiLCJpc3MiOiJuOG4iLCJhdWQiOiJwdWJsaWMtYXBpIiwianRpIjoiYjRmYmYyODgtZjQwNi00ZjUxLWIwM2MtZWZhYTU0YmY3ZjNmIiwiaWF0IjoxNzgxMDU5NjE1fQ.9l2hwE5_VHxxlVSSLLHQC3FjEMy-Pog4qxlmD0l2Vsk"
BASE = "https://n8n.smartosc.com/api/v1"
WEB = "https://n8n.smartosc.com"
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36'
ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
HDRS = {'X-N8N-API-KEY': KEY, 'Content-Type': 'application/json', 'Accept': 'application/json', 'User-Agent': UA}

def req(m, p, b=None, timeout=40):
    d = json.dumps(b).encode() if b is not None else None
    r = urllib.request.Request(BASE + p, data=d, method=m, headers=HDRS)
    try:
        x = urllib.request.urlopen(r, timeout=timeout, context=ctx); return x.status, x.read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e: return e.code, e.read().decode('utf-8', 'replace')[:300]
    except Exception as e: return 0, str(e)[:200]

def build(url, headers, hook, m='GET', body=None, verify=False):
    hp = [{'name': k, 'value': v} for k, v in (headers or {}).items()]
    params = {'url': url, 'method': m, 'sendHeaders': True, 'headerParameters': {'parameters': hp},
              'options': {'timeout': 60000, 'allowUnauthorizedCerts': True, 'response': {'response': {'responseFormat': 'text', 'outputPropertyName': 'data'}}}}
    if body is not None:
        params['sendBody'] = True
        params['specifyBody'] = 'json'
        params['jsonBody'] = body
    return {'name': 'i82639-http-' + hook, 'nodes': [
        {'parameters': {'path': hook, 'httpMethod': 'GET', 'responseMode': 'lastNode', 'options': {}},
         'name': 'Hook', 'type': 'n8n-nodes-base.webhook', 'typeVersion': 2, 'webhookId': hook, 'position': [0, 0]},
        {'parameters': params, 'name': 'HTTP', 'type': 'n8n-nodes-base.httpRequest', 'typeVersion': 4.2, 'position': [240, 0]}],
        'connections': {'Hook': {'main': [[{'node': 'HTTP', 'type': 'main', 'index': 0}]]}}, 'settings': {'executionOrder': 'v1'}}

def main():
    spec = json.loads(sys.stdin.read())
    hook = spec.get('hook', 'i82639h')
    widf = '/root/i82639/wf_http_' + hook + '.txt'
    b = build(spec['url'], spec.get('headers'), hook, spec.get('method', 'GET'), spec.get('body'))
    wid = None
    if os.path.exists(widf):
        wid = open(widf).read().strip()
        sc, t = req('PUT', '/workflows/' + wid, b)
        if sc != 200: wid = None
    if not wid:
        sc, t = req('POST', '/workflows', b)
        if sc not in (200, 201): print('POSTFAIL', sc, t[:200]); return
        wid = json.loads(t)['id']; open(widf, 'w').write(wid)
    for i in range(3):
        sc, t = req('POST', '/workflows/%s/activate' % wid, {})
        if sc in (200, 201): break
        time.sleep(2)
    for i in range(2):
        try:
            r = urllib.request.Request(WEB + '/webhook/' + hook, headers={'User-Agent': UA})
            x = urllib.request.urlopen(r, timeout=120, context=ctx)
            print(x.read().decode('utf-8', 'replace')[:20000]); return
        except urllib.error.HTTPError as e:
            print('WH', e.code, e.read().decode('utf-8', 'replace')[:300]); time.sleep(2)
        except Exception as e:
            print('WHERR', str(e)[:150]); time.sleep(2)

if __name__ == '__main__':
    main()
