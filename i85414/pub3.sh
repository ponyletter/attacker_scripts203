#!/bin/bash
E=34.249.137.142; W=/root/i85414; mkdir -p $W
for h in docs.eu.apidog.com www.eu.apidog.com share.eu.apidog.com apihub.eu.apidog.com; do
 echo "### $h"
 for p in / /ping /api/v1/configs/client /api/v1/ping /raiz5jee8eiph0eeFooV/api/v1/configs/client; do
  bf=$W/p3b; hf=$W/p3h
  out=$(timeout 10 curl -sS -k --resolve $h:443:$E -o "$bf" -D "$hf" -w '%{http_code}|%{size_download}|%{content_type}' "https://$h$p" 2>/dev/null)
  loc=$(grep -i '^location:' "$hf" 2>/dev/null|tr -d '\r'); t=$(grep -oiE '<title>[^<]*' "$bf" 2>/dev/null|head -1)
  # detect docs SSR vs SPA
  docs=$(grep -oiE 'file-assets[^"]{0,40}docs-site|API Documentation' "$bf" 2>/dev/null|head -1)
  bp=$(head -c 70 "$bf" 2>/dev/null|tr '\n' ' '|tr -cd '[:print:]')
  echo "  [$p] $out $loc $t | $docs | $bp"
 done
done
