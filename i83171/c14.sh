for h in 13.229.121.33 54.179.100.39; do echo "===== $h"; timeout 12 curl -s -m 10 -D - "http://$h/" | head -c 900; echo; done
