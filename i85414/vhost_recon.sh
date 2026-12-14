#!/bin/bash
EIP=34.249.137.142
W=/root/i85414; mkdir -p $W
hosts="email.eu.apidog.com mock.eu.apidog.com web-proxy.eu.apidog.com share.eu.apidog.com apihub.eu.apidog.com 5pddteolj6.apihub.eu.apidog.com eu.apidog.io api.eu.apidog.com"
paths="/ /ping /health /api/v1/configs/client /ws /m1/test-1.0-svc/x"
for h in $hosts; do
  ip=$(getent ahosts "$h" | awk '{print $1}' | head -1)
  echo "##### HOST=$h DNS=$ip"
  echo -n "CERT: "
  echo | timeout 8 openssl s_client -connect $EIP:443 -servername "$h" 2>/dev/null | openssl x509 -noout -subject -issuer -ext subjectAltName 2>/dev/null | tr '\n' ' ' | sed 's/  */ /g'
  echo
  i=0
  for p in $paths; do
    i=$((i+1))
    bf=$W/b_${h}_$i; hf=$W/h_${h}_$i; ef=$W/e_${h}_$i
    out=$(timeout 12 curl -sS -k --resolve "$h:443:$EIP" -o "$bf" -D "$hf" -w '%{http_code}|%{size_download}|%{content_type}|%{redirect_url}' "https://$h$p" 2>"$ef")
    rc=$?
    srv=$(grep -i '^server:' "$hf" 2>/dev/null | head -1 | tr -d '\r')
    loc=$(grep -i '^location:' "$hf" 2>/dev/null | head -1 | tr -d '\r')
    title=$(grep -oiE '<title>[^<]*' "$bf" 2>/dev/null | head -1)
    bodypre=$(head -c 120 "$bf" 2>/dev/null | tr '\n' ' ' | tr -cd '[:print:]')
    echo "  [$p] rc=$rc $out ${srv} ${loc} ${title} | ${bodypre}"
  done
done
