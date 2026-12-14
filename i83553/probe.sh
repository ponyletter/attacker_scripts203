IP=118.70.67.134
for h in be-sc-wallet.hn.smartosc.com sm-intro.hn.smartosc.com sm-wallet-uat.hn.smartosc.com smartloyalty.hn.smartosc.com; do
  echo "##### $h"
  curl -sk -m 15 --resolve $h:443:$IP -o /dev/null -w "https code=%{http_code} size=%{size_download} server=%header{server}\n" https://$h/ 2>&1
  curl -sk -m 15 --resolve $h:443:$IP -o /dev/null -w "  /health=%{http_code} /api=%{http_code}\n" https://$h/health 2>&1
  curl -sk -m 15 --resolve $h:80:$IP -o /dev/null -w "http code=%{http_code} size=%{size_download}\n" http://$h/ 2>&1
done
