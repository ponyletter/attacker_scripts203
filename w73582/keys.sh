#!/bin/bash
IP=135.181.201.116; H=data.looptech.io
q(){ echo "=== $1"; shift; curl -s -k -m 15 --resolve "$H:443:$IP" -o /root/w73582/kb -w '[%{http_code}]\n' "$@"; head -c 120 /root/w73582/kb|tr -d '\000'; echo; :>/root/w73582/kb; sleep 0.9; }
q "api/parties none" "https://$H/api/parties"
q "api/parties empty bearer" -H 'Authorization: Bearer ' "https://$H/api/parties"
q "api/parties bogus bearer" -H 'Authorization: Bearer lhk_probe0000000000000000000000000000000000' "https://$H/api/parties"
q "api/parties raw key" -H 'Authorization: lhk_probe0000000000000000000000000000000000' "https://$H/api/parties"
q "api/parties x-api-key" -H 'X-API-Key: lhk_probe0000000000000000000000000000000000' "https://$H/api/parties"
q "api/parties query key" "https://$H/api/parties?api_key=lhk_probe0000000000000000000000000000000000"
q "api/web/parties none" "https://$H/api/web/parties"
q "api/web/parties bogus bearer" -H 'Authorization: Bearer lhk_probe0000000000000000000000000000000000' "https://$H/api/web/parties"
q "api/web/parties raw" -H 'Authorization: lhk_probe0000000000000000000000000000000000' "https://$H/api/web/parties"
