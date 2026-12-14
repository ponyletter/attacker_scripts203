#!/bin/bash
mkdir -p /root/osint/gists && cd /root/osint/gists
UA='Mozilla/5.0 (X11; Linux x86_64) Chrome/126.0 Safari/537.36'
for pair in BenItBuhner/4caafc3e857ceff86c46f4249d1f3d4d ClankOS/0fc68e3c60987b21cffa545a995708c0 Iskander-Agent/6a9f569aa1a7418a1a7eec8afccef367 adamzafir/5a6b12aebadfab9a116631c35f9fa9f0 chedger/66aef2ef12543b72a81ebcaab3b43b9e majorML/d0600de677f9ebb86548d63d3052ac46 pamorgan01/f8b281622c97e80a4633558d0c3f95a4 sato820/bf35ec75edf8f6e6f759a22f96c2c6d5 sonic-mast/86c65133baafc5d39e4ef427e350bddb tinyopsstudio/63c0bcd5646c86bd3456cde78cdce348; do
  u="${pair%%/*}"; id="${pair##*/}"; f="${u}_${id}"
  curl -sS -m 25 -A "$UA" "https://gist.github.com/$u/$id" -o "$f.html" -w "page $f code=%{http_code} size=%{size_download}\n"
  # extract raw file links
  grep -oE 'https://gist.githubusercontent.com/[^"]+/raw/[^"]+' "$f.html" | sort -u > "$f.raws"
  n=0
  while IFS= read -r r; do
    n=$((n+1)); curl -sS -m 20 -A "$UA" "$r" -o "$f.body$n" -w "raw $f#$n code=%{http_code} size=%{size_download}\n"
  done < "$f.raws"
  # also API fallback
  if [ ! -s "$f.body1" ]; then curl -sS -m 20 -A "$UA" -H 'Accept: application/vnd.github+json' "https://api.github.com/gists/$id" -o "$f.api" -w "api $f code=%{http_code} size=%{size_download}\n"; fi
  echo "---- $f snippets ----"
  grep -aoiE '.{80}(SP1A27KFY4XERQCCRCARCYD1CC5N7M6688BSYADJ7|private[_ -]?key|mnemonic|secret|seed phrase|BEGIN [A-Z ]*PRIVATE KEY).{120}' "$f".body* "$f.api" 2>/dev/null | head -6
done
echo ALLDONE
