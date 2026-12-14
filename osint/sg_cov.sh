#!/bin/bash
UA='Mozilla/5.0 (X11; Linux x86_64) Chrome/126.0 Safari/537.36'
mkdir -p /root/osint/sg3; cd /root/osint/sg3
i=0
run(){ i=$((i+1)); curl -sS -m 40 -A "$UA" -G 'https://sourcegraph.com/.api/search/stream' --data-urlencode "q=context:global patternType:literal timeout:20s $1" --data-urlencode 'v=V3' -o "c$i.txt"; echo -n "c$i [$1] "; grep -a -o '"matchCount":[0-9]*' "c$i.txt" | tail -1; sleep 1; }
run 'repo:^github\.com/GraniteProtocol/core-v1$ Testnet'
run 'repo:^github\.com/GraniteProtocol/core-v1$ mnemonic'
run 'repo:^github\.com/Zest-Protocol/zest-audit$ wagon'
run 'repo:^github\.com/BitflowFinance/bitflow$ bitflow'
run 'SP1A27KFY4XERQCCRCARCYD1CC5N7M6688BSYADJ7'
echo DONE
