#!/bin/bash
IP=135.181.201.116; H=data.looptech.io
MODE=${1:-none}
case $MODE in
 none) AUTH=();;
 empty) AUTH=(-H 'Authorization: Bearer ');;
 bogus) AUTH=(-H 'Authorization: Bearer lhk_probe0000000000000000000000000000000000');;
 rawa) AUTH=(-H 'Authorization: invalid');;
esac
F=/root/w73582/body
while IFS=' ' read -r M P; do
  [ -z "$P" ] && continue
  code=$(curl -s -k -m 20 --resolve "$H:443:$IP" -o "$F" -w '%{http_code}' -X "$M" "${AUTH[@]}" "https://$H/api$P")
  sz=$(wc -c < "$F")
  body=$(head -c 160 "$F" | tr -d '\000' | tr '\n' ' ')
  printf '%s %s => %s [%s] %s\n' "$M" "$P" "$code" "$sz" "$body"
  : > "$F"; sleep 0.9
done < /root/w73582/sec_routes.txt
