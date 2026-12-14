#!/bin/bash
mkdir -p /root/osint/gh2 && cd /root/osint/gh2
: > ../ghsearch2.out
cat > /root/osint/gh_terms2.txt <<'EOF'
024e8daf0693ad298802462873bcb3b29d2cd4eb001c55dd58dea6a004d737770d
02ce1efe968185ca9373fe0fce9e4d1a302d560201b549593830ca54f115318b9c
031ceed24212c17b55088e0d0478e1445bb3714df22cfc2564180150a2a10a9bcd
03431638d7656f2b313776ab8e5fbffb994e0635cb53965d33cdb819384400286f
0368d6742af52b9f7069570da3bdba120f7e760ea31c4bc0e5b96bba7a70f4d317
038fc9219584885958632f230f28ed71759a4df14684006e7185f4ab2e2938c7d2
0392d42b60390f4b1c64c1972bd1bb992cb669dd556c74ef1d8897438d80909ab9
03b5b8b594438c7101bbc5fb25d1b76c4643c713481031f7d06bde1f1668c8112d
03d92e4ee96a6046c1ffb054b776631fc631b987819c98ecd2e97c79bd887fc24a
03e18e1a807e76d307e78e4d8ef579871e4ee7ad6362c69bc3a4d002925bac1f05
03ed8edbcbb26010ae3a992ea1e4fffab3805e1303edbd3c130307b4cbcd38a481
0x13e759035fac8590a471a25e81cf88f231104643
0xe654bd6c3894adb469acb5b7f40b07cebba2d9a1
0xf2ef122c41ec6eaf3c45cda6b99b5a7c621f23f5
0xd65caf7b7e1b422801838aaa892428e68a99dd64
SPZYYJNG83VASG6YXR15R8PK8C8KMQGSPF2HNPS0
SP3BZKCHK73FFAPVVRSZXMQAVV371ER8MMWD6M06T
"wagon pulse winner raise busy tooth"
02d99ad0f0111a7e9aaa2ed22940efec98db0ece9b9475e61e1eec65a6e7f3af69
EOF
i=0
while IFS= read -r term; do
  [ -z "$term" ] && continue
  i=$((i+1))
  for try in 1 2 3; do
    rem=$(gh api rate_limit --jq '.resources.code_search.remaining' 2>/dev/null)
    [ -z "$rem" ] && rem=0
    if [ "$rem" -lt 1 ]; then echo "rate-wait" >> ../ghsearch2.out; sleep 65; else break; fi
  done
  echo "### Q$i $term" >> ../ghsearch2.out
  enc=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$term")
  gh api "search/code?q=$enc&per_page=20" --jq '{total:.total_count,items:[.items[]|{repo:.repository.full_name,path:.path}]}' >> ../ghsearch2.out 2>&1
  echo >> ../ghsearch2.out
  sleep 2
done < /root/osint/gh_terms2.txt
echo DONE >> ../ghsearch2.out
