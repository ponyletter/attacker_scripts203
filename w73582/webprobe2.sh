#!/bin/bash
IP=135.181.201.116; H=data.looptech.io
A='wallet_1036097ac3c3::12204c89524f2ccea7dfb83dcf1aa6508118f6baddb800020ed45df4f66c189a9f14'
q(){ m=$1; p=$2; shift 2; echo "=== $m $p"; curl -s -k -m 20 --resolve "$H:443:$IP" -o /root/w73582/wb -w '[%{http_code} %{size_download} ct=%{content_type}]\n' -X "$m" "$@" "https://$H$p"; head -c 240 /root/w73582/wb | tr -d '\000' | tr '\n' ' '; echo; :>/root/w73582/wb; sleep 0.9; }
q GET "/api/web/parties/$A"
q GET "/api/web/parties/$A/pnl"
q GET "/api/web/parties/$A/transfers?limit=1"
q GET "/api/web/parties/$A/hosted"
q GET "/api/web/parties/$A/cip56-activity"
q GET "/api/web/parties/$A/counterparties"
q GET "/api/web/parties/$A/markers"
q GET "/api/web/parties/$A/tx?limit=1"
q POST "/api/web/parties/$A/export-pnl" -H 'Content-Type: application/json' --data '{}'
q GET "/api/web/governance/vote-requests"
q GET "/api/web/validators/search?q=Bitgo"
q GET "/api/web/contracts?limit=1"
q GET "/api/web/token-movements?limit=1"
q GET "/api/web/transactions?limit=1"
q GET "/api/web/dev-fund"
q GET "/api/web/sv-locking"
q GET "/api/web/rounds?limit=1"
q GET "/api/web/preapprovals"
q GET "/api/web/parties/$A/private-tags"
q GET "/api/web/agent-proxy/threads/probe73582"
q GET "/api/parties/$A/pnl"
q GET "/api/web/featured-apps"
q GET "/api/web/governance"
q GET "/api/web/me"
q GET "/api/web/auth/me"
