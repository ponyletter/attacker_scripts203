#!/bin/bash
mkdir -p /root/osint/gh4 && cd /root/osint/gh4
: > ../ghtokens.out
cat > /root/osint/gh_terms4.txt <<'EOF'
org:GraniteProtocol AKIA
org:GraniteProtocol ghp_
org:GraniteProtocol credentials
org:Zest-Protocol AKIA
org:Zest-Protocol ghp_
org:Zest-Protocol credentials
org:BitflowFinance AKIA
org:BitflowFinance ghp_
org:BitflowFinance credentials
EOF
i=0
while IFS= read -r term; do
  [ -z "$term" ] && continue
  i=$((i+1))
  for try in 1 2 3; do
    rem=$(gh api rate_limit --jq '.resources.code_search.remaining' 2>/dev/null); [ -z "$rem" ] && rem=0
    if [ "$rem" -lt 1 ]; then echo "rate-wait" >> ../ghtokens.out; sleep 65; else break; fi
  done
  echo "### Q$i $term" >> ../ghtokens.out
  enc=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$term")
  gh api "search/code?q=$enc&per_page=20" --jq '{total:.total_count,items:[.items[]|{repo:.repository.full_name,path:.path}]}' >> ../ghtokens.out 2>&1
  echo >> ../ghtokens.out
  sleep 2
done < /root/osint/gh_terms4.txt
echo DONE >> ../ghtokens.out
