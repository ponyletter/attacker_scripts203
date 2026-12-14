#!/bin/bash
W=/root/i85414; mkdir -p $W
echo "===== DNS (8.8.8.8) ====="
for h in email.eu.apidog.com mock.eu.apidog.com web-proxy.eu.apidog.com share.eu.apidog.com apihub.eu.apidog.com 5pddteolj6.apihub.eu.apidog.com eu.apidog.io api.eu.apidog.com app.eu.apidog.com docs.eu.apidog.com www.eu.apidog.com; do
  echo -n "$h : "; dig +short @8.8.8.8 $h A | tr '\n' ' '; d=$(dig +short @8.8.8.8 $h CNAME | tr '\n' ' '); [ -n "$d" ] && echo -n "CNAME=$d"; echo
done
echo "===== EMAIL paths (SNI+Host email.eu -> EIP) ====="
E=34.249.137.142
for p in /unsubscribe /track /open /click /preview /template /templates /mail /mailer /api/v1/email /api/v1/mail /api/v1/template /api/v1/email/preview /e/ /t/ /r/ /v1/unsubscribe; do
  bf=$W/eb; hf=$W/eh
  out=$(timeout 10 curl -sS -k --resolve email.eu.apidog.com:443:$E -o "$bf" -D "$hf" -w '%{http_code}|%{size_download}|%{content_type}' "https://email.eu.apidog.com$p" 2>/dev/null)
  srv=$(grep -iE '^(server|location|x-powered):' "$hf" 2>/dev/null|tr -d '\r'|tr '\n' ';')
  t=$(grep -oiE '<title>[^<]*' "$bf" 2>/dev/null|head -1)
  bp=$(head -c 90 "$bf" 2>/dev/null|tr '\n' ' '|tr -cd '[:print:]')
  echo "  [$p] $out |$srv| $t | $bp"
done
echo "===== EU.APIDOG.IO paths ====="
for p in / /help /login /apidog /docs /pages/ /api/v1/configs/client /ping; do
  bf=$W/uib; hf=$W/uih
  out=$(timeout 10 curl -sS -k --resolve eu.apidog.io:443:54.225.169.199 -o "$bf" -D "$hf" -w '%{http_code}|%{size_download}|%{content_type}' "https://eu.apidog.io$p" 2>/dev/null)
  t=$(grep -oiE '<title>[^<]*' "$bf" 2>/dev/null|head -1)
  bp=$(head -c 80 "$bf" 2>/dev/null|tr '\n' ' '|tr -cd '[:print:]')
  echo "  [$p] $out $t | $bp"
done
echo "===== MOCK API Gateway deeper ====="
for p in "/ping" "/" "/m1/1-1-1/x" "/m1/-1-1/x" "/m1/000000-1-1/x" "/m2/1/x" "/api/v1/ping" "/health" "/api" ; do
  bf=$W/mb; hf=$W/mh
  out=$(timeout 12 curl -sS -k -o "$bf" -D "$hf" -w '%{http_code}|%{size_download}|%{content_type}' "https://mock.eu.apidog.com$p" 2>/dev/null)
  srv=$(grep -iE '^(server|x-amz|x-amzn|apigw|x-cache):' "$hf" 2>/dev/null|tr -d '\r'|tr '\n' ';')
  bp=$(head -c 120 "$bf" 2>/dev/null|tr '\n' ' '|tr -cd '[:print:]')
  echo "  [$p] $out |$srv| $bp"
done
