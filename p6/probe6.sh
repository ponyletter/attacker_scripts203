P=127.0.0.1:40000
B=https://partner.api.surge.build
while read -r name tok; do
  [ -z "$name" ] && continue
  : > /tmp/pb
  out=$(curl -s -m 15 --socks5-hostname "$P" -H "Authorization: Bearer $tok" -o /tmp/pb -w 'code=%{http_code} size=%{size_download}' "$B/api/v1/partner/me" 2>&1)
  body=$(head -c 190 /tmp/pb | tr '\n' ' ')
  printf '%-12s %s | %s\n' "$name" "$out" "$body"
  sleep 3.5
done < /root/p6/toks
