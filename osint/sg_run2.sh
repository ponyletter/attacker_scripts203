#!/bin/bash
mkdir -p /root/osint/sg2
cd /root/osint/sg2
UA='Mozilla/5.0 (X11; Linux x86_64) Chrome/126.0 Safari/537.36'
: > log
i=0
while IFS= read -r term; do
  [ -z "$term" ] && continue
  i=$((i+1))
  curl -sS -m 40 -A "$UA" -G 'https://sourcegraph.com/.api/search/stream' \
    --data-urlencode "q=context:global patternType:literal count:30 fork:yes archived:yes timeout:25s $term" \
    --data-urlencode 'v=V3' -o "q$i.txt" -w "q$i code=%{http_code} size=%{size_download} term=$term\n" >> log 2>&1
  sleep 1
done < /root/osint/sg2_terms.txt
echo DONE >> log
