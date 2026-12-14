#!/bin/bash
IP=185.176.96.154
echo "== proxy test GET external via 8080"
curl -s -o /tmp/p -w "code=%{http_code} size=%{size_download}\n" -m 10 --noproxy '' -x "http://$IP:8080" "http://example.com/" ; head -c 100 /tmp/p; echo
echo "== proxy test GET internal market via 8080"
curl -s -o /tmp/p -w "code=%{http_code} size=%{size_download}\n" -m 10 --noproxy '' -x "http://$IP:8080" "http://192.168.240.97:8080/v1/markets" ; head -c 200 /tmp/p; echo
echo "== CONNECT test"
curl -s -o /tmp/p -w "code=%{http_code} size=%{size_download}\n" -m 10 --noproxy '' -x "http://$IP:8080" "https://example.com/" ; head -c 100 /tmp/p; echo
echo "== host variants"
for h in orderbook.dwellir.com api-hyperliquid-index.n.dwellir.com marly.dwellir.com internal-hyperliquid-test-zenlayer.n.dwellir.com; do printf "%-45s " "$h"; curl -s -o /tmp/p -w "%{http_code} %{size_download}" -m 6 --noproxy '*' -H "Host: $h" "http://$IP:8080/"; echo " | $(head -c 50 /tmp/p|tr '\n' ' ')"; done
echo "== asterisk OPTIONS"
printf 'OPTIONS * HTTP/1.1\r\nHost: x\r\n\r\n' | timeout 6 nc $IP 8080 | head -8
