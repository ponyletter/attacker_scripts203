#!/bin/bash
IP=135.181.201.116; H=data.looptech.io
F=/root/w73582/b2
q(){ label=$1; url=$2; shift 2
 printf '=== %s %s\n' "$label" "$url"
 curl -s -k -m 15 --resolve "$H:443:$IP" -o "$F" -w '[%{http_code} %{size_download} ct=%{content_type}]\n' "$@" "$url"
 head -c 220 "$F" | tr -d '\000' | tr '\n' ' '; echo; : > "$F"; sleep 0.8; }
B="https://$H"
q nonexistent-api "$B/api/zzz_no_such_route_73582"
q nonexistent-root "https://$IP/zzz_no_such_73582" -H "Host: $H"
q api-root "$B/api"
q health "$B/health"
q healthz "$B/healthz"
q metrics "$B/metrics"
q internal-metrics "https://$IP/internal/metrics" -H "Host: $H"
q internal-health "https://$IP/internal/health" -H "Host: $H"
q api-internal-metrics "$B/api/internal/metrics"
q api-internal-health "$B/api/internal/health"
q api-admin-parties "$B/api/admin/parties"
q api-admin-stats "$B/api/admin/stats"
q api-admin-users "$B/api/admin/users"
q api-exports "$B/api/exports"
q api-stripe-webhook "$B/api/stripe/webhook"
q api-webhooks "$B/api/webhooks/stripe"
q api-billing-webhook "$B/api/billing/webhook"
q openapi "$B/openapi.json"
q swagger-index "$B/swagger/index.html"
q xapikey "$B/api/parties" -H 'X-API-Key: lhk_probe0000000000000000000000000000000000'
q querykey "$B/api/parties?api_key=lhk_probe0000000000000000000000000000000000"
q rawkey "$B/api/parties" -H 'Authorization: lhk_probe0000000000000000000000000000000000'
q emptybearer "$B/api/parties" -H 'Authorization: Bearer '
q bogusbearer "$B/api/livez" -H 'Authorization: Bearer lhk_probe0000000000000000000000000000000000'
q basics "$B/api/parties" -u 'probe:probe'
q cookie "$B/api/parties" -H 'Cookie: session=probe'
q ip-host "https://$IP/api/parties"
q localhost-host "https://$IP/api/parties" -H 'Host: localhost'
