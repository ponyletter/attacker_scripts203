#!/bin/bash
W=/root/i85414; mkdir -p $W
probe(){ h="$1"; shift; for p in "$@"; do
    bf=$W/rb; hf=$W/rh; ef=$W/re
    out=$(timeout 14 curl -sS -k -o "$bf" -D "$hf" -w '%{http_code}|%{size_download}|%{content_type}|%{remote_ip}|%{redirect_url}' "https://$h$p" 2>"$ef")
    rc=$?
    srv=$(grep -iE '^(server|x-amz|x-amzn|x-cache|via|content-type):' "$hf" 2>/dev/null | tr -d '\r' | tr '\n' ';')
    loc=$(grep -i '^location:' "$hf" 2>/dev/null | head -1 | tr -d '\r')
    title=$(grep -oiE '<title>[^<]*' "$bf" 2>/dev/null | head -1)
    bodypre=$(head -c 160 "$bf" 2>/dev/null | tr '\n' ' ' | tr -cd '[:print:]')
    echo "  [$p] rc=$rc $out | $srv $loc $title | $bodypre"
  done; }
echo "=== MOCK (API Gateway) ==="
echo -n "CERT: "; echo | timeout 8 openssl s_client -connect mock.eu.apidog.com:443 -servername mock.eu.apidog.com 2>/dev/null | openssl x509 -noout -subject -issuer -ext subjectAltName 2>/dev/null | tr '\n' ' '|sed 's/  */ /g'; echo
probe mock.eu.apidog.com / /ping /health /api/v1/configs/client /ws /m1/test-1.0-svc/x /mock/x /api/v1/ping
echo "=== EU.APIDOG.IO (NLB us-east-1) ==="
echo -n "CERT: "; echo | timeout 8 openssl s_client -connect eu.apidog.io:443 -servername eu.apidog.io 2>/dev/null | openssl x509 -noout -subject -issuer -ext subjectAltName 2>/dev/null | tr '\n' ' '|sed 's/  */ /g'; echo
probe eu.apidog.io / /ping /health /api/v1/configs/client /ws /m1/test-1.0-svc/x /api/v1/ping
