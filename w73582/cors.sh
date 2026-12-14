#!/bin/bash
IP=135.181.201.116; H=data.looptech.io
echo "=== GET /api/web/parties headers"
curl -s -k -m 15 --resolve "$H:443:$IP" -D - -o /root/w73582/cb "https://$H/api/web/parties" | grep -iE '^(HTTP/|access-control|ratelimit|rate-limit|x-ratelimit|server|via|content-type|cache-control)'
head -c 400 /root/w73582/cb; echo
echo "=== OPTIONS /api/web/parties"
curl -s -k -m 15 --resolve "$H:443:$IP" -D - -o /dev/null -X OPTIONS -H 'Origin: https://evil.example' -H 'Access-Control-Request-Method: GET' "https://$H/api/web/parties" | grep -iE '^(HTTP/|access-control|allow)'
sleep 1
echo "=== GET /api/web/parties?limit=3 (fields)"
curl -s -k -m 15 --resolve "$H:443:$IP" "https://$H/api/web/parties?limit=3" | head -c 1200; echo
