#!/bin/bash
IP=135.181.201.116; H=data.looptech.io
q(){ echo "=== GET $1"; curl -s -k -m 20 --resolve "$H:443:$IP" -o /root/w73582/wb -w '[%{http_code} %{size_download} ct=%{content_type}]\n' "https://$H$1"; head -c 300 /root/w73582/wb | tr -d '\000' | tr '\n' ' '; echo; :>/root/w73582/wb; sleep 0.9; }
q /api/web/parties
q /api/web/stats
q /api/web/validators
q /api/web/network-config
q /api/web/plans
q /api/web/livez
q /api/web/parties/DSO::1220b1431ef217342db44d516bb9befde802be7d8899637d290895fa58880f19accc
q /api/web/parties/DSO::1220b1431ef217342db44d516bb9befde802be7d8899637d290895fa58880f19accc/pnl
q /api/web/agent-proxy
q /api/agent-proxy
q /api/web/search?q=CC
q /api/web/tokens/list
q /api/web/svs
q /api/web/realtime/rps
q /api/web/transfers
