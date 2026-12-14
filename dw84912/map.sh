#!/bin/bash
for ip in 185.127.230.22 185.127.230.23 185.127.230.25 185.176.96.151 185.176.96.154; do
  echo "######## $ip"
  for h in $(cat /root/dw84912/hosts.txt); do
    out=$(curl -s -m 6 --noproxy '*' --resolve "$h:443:$ip" -o /tmp/b.$$ -w "%{http_code}|%{size_download}|%{time_total}" "https://$h/" -D /tmp/h.$$ 2>/dev/null)
    srv=$(grep -i '^server:' /tmp/h.$$ | tr -d '\r' | head -1)
    loc=$(grep -i '^location:' /tmp/h.$$ | tr -d '\r' | head -1)
    snippet=$(head -c 80 /tmp/b.$$ | tr '\n' ' ' | tr -s ' ')
    echo "$h -> $out | $srv | $loc | $snippet"
  done
done
