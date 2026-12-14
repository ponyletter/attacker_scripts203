#!/bin/bash
mkdir -p /root/osint/gh && cd /root/osint/gh
: > ../ghsearch.out
i=0
while IFS= read -r term; do
  [ -z "$term" ] && continue
  i=$((i+1))
  rem=$(gh api rate_limit --jq '.resources.code_search.remaining' 2>/dev/null)
  if [ "${rem:-0}" -lt 1 ]; then echo "rate wait..." >> ../ghsearch.out; sleep 65; fi
  echo "### Q$i $term" >> ../ghsearch.out
  gh api "search/code?q=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$term")&per_page=30" \
     --jq '{total:.total_count,items:[.items[]|{repo:.repository.full_name,path:.path}]}' >> ../ghsearch.out 2>&1
  echo >> ../ghsearch.out
  sleep 2
done < /root/osint/gh_terms.txt
echo DONE >> ../ghsearch.out
