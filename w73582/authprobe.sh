#!/bin/bash
IP=135.181.201.116; H=data.looptech.io
o(){ echo "=== $*"; curl -s -k -m 15 --resolve "$H:443:$IP" -D - -o /root/w73582/ab "$@" | grep -iE '^(HTTP/|set-cookie|content-type|via|server|www-authenticate)' ; head -c 200 /root/w73582/ab|tr -d '\000'; echo; :>/root/w73582/ab; sleep 0.8; }
o https://$H/api/auth/me
o https://$H/api/auth/challenge
o -X POST https://$H/api/auth/challenge
o https://$H/api/auth/nonce
o https://$H/api/auth/config
o https://$H/api/auth/status
o -X POST -H 'Content-Type: application/json' --data '{}' https://$H/api/auth/login
o -X OPTIONS https://$H/api/auth/login
o https://$H/api/web
o https://$H/api/web/
