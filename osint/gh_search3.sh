#!/bin/bash
mkdir -p /root/osint/gh3 && cd /root/osint/gh3
: > ../ghsearch3.out
cat > /root/osint/gh_terms3.txt <<'EOF'
0xfc53bc0a0cb6ed39c2002de24d0aa9517c7a42c6 fork:true
0x03a4380f01136eb2640f90c17e1e319e02bbafbeef2e6e67dc48af53f9827e155b fork:true
0x26fb61a864c758ae9fba027a96010480658385b9 fork:true
SP1ABZHX4VKG0BTQ8NTBJ591W7AK67C33KR76QD27 fork:true
SPTXMEW26M54HX1ZXF6VN7QKK4XES1038ERD40T5 fork:true
SP2G62YGCCMWS4PAN54ZYT2G9TCJRGBSKQ679M96Q fork:true
SP2EBZVFF99Q97GJXGTRT3Y0M7N6G7XJAKMNVGFK fork:true
"wagon pulse winner raise busy tooth" fork:true
SP3BZKCHK73FFAPVVRSZXMQAVV371ER8MMWD6M06T fork:true
EOF
i=0
while IFS= read -r term; do
  [ -z "$term" ] && continue
  i=$((i+1))
  for try in 1 2 3; do
    rem=$(gh api rate_limit --jq '.resources.code_search.remaining' 2>/dev/null); [ -z "$rem" ] && rem=0
    if [ "$rem" -lt 1 ]; then echo "rate-wait" >> ../ghsearch3.out; sleep 65; else break; fi
  done
  echo "### Q$i $term" >> ../ghsearch3.out
  enc=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$term")
  gh api "search/code?q=$enc&per_page=30" --jq '{total:.total_count,items:[.items[]|{repo:.repository.full_name,path:.path}]}' >> ../ghsearch3.out 2>&1
  echo >> ../ghsearch3.out
  sleep 2
done < /root/osint/gh_terms3.txt
echo DONE >> ../ghsearch3.out
